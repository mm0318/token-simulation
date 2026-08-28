# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""Qwen-Video PixelRefiner simulation.

PixelRefiner is a post-processing super-resolution module that upscales
low-resolution latents (e.g., 480p) to high-resolution video (e.g., 1080p).

Key characteristics:
  1. **Latent Upscaler**: CNN-based 2x spatial upsampler
  2. **PixelRefiner DiT**: 60-layer Transformer with Window Attention
  3. **4-step distilled denoising**: vs 50 steps in main pipeline
  4. **No CFG**: cfg_factor=1 (conditional only)
  5. **Window Attention**: reduces O(N²) to O(N·W²) for memory efficiency

Design decisions:
  1. Window Attention modeled with configurable window size (default 64)
  2. All communication uses query_nccl() for NCCL empirical measurements
  3. VAE decode at high resolution uses tile parallelism
  4. Cost uses analytical roofline (peak TFLOPS + memory bandwidth)
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from typing import Any

from aiconfigurator.sdk import common, perf_database, perf_trace

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Parallel configuration
# ---------------------------------------------------------------------------


@dataclass
class PixelRefinerParallelConfig:
    """Multi-GPU parallelization spec for PixelRefiner inference.

    Same orthogonal strategy as main Qwen-Video:
      - FSDP: shard weights across fsdp_degree GPUs
      - Ulysses SP: shard sequence across sp_degree GPUs
      - VAE Parallel: tile parallelism for VAE decode

    num_gpus must equal max(fsdp_degree, sp_degree).
    """

    num_gpus: int = 1
    fsdp_degree: int = 1
    sp_degree: int = 1
    vae_parallel_degree: int = 1

    def __post_init__(self) -> None:
        for name, val in (
            ("fsdp_degree", self.fsdp_degree),
            ("sp_degree", self.sp_degree),
            ("vae_parallel_degree", self.vae_parallel_degree),
        ):
            if val < 1:
                raise ValueError(f"{name} must be >= 1, got {val}")
        # FSDP and SP are orthogonal
        base_gpus = max(self.fsdp_degree, self.sp_degree)
        if base_gpus != self.num_gpus:
            raise ValueError(
                f"num_gpus ({self.num_gpus}) must equal max(fsdp ({self.fsdp_degree}), "
                f"sp ({self.sp_degree})) = {base_gpus}."
            )


# ---------------------------------------------------------------------------
# Runtime configuration
# ---------------------------------------------------------------------------


@dataclass
class PixelRefinerRuntimeConfig:
    """Per-workload spec for PixelRefiner simulation.

    Args:
        input_height: Input latent height (e.g., 60 for 480p)
        input_width: Input latent width (e.g., 106 for 480p)
        output_height: Output height after upscaling (e.g., 135 for 1080p)
        output_width: Output width after upscaling (e.g., 240 for 1080p)
        frames: Number of frames (temporal dimension)
        num_inference_steps: Denoising steps (typically 4 for distilled model)
        window_size: Window Attention size (default 64 in latent space)
        vae_simulation_mode: "constant" or "roofline"
        vae_decode_ms: VAE decode latency (constant mode)
        text_encoder_ms: Text encoder latency (one-time, negligible)
        flop_efficiency: Compute efficiency [0, 1]
        mem_bw_efficiency: Memory BW efficiency [0, 1]
        parallel: Multi-GPU parallel config
    """

    input_height: int = 60  # 480p / 8
    input_width: int = 106  # 480p / 8
    output_height: int = 135  # 1080p / 8
    output_width: int = 240  # 1080p / 8
    frames: int = 30  # 121 frames / 4
    num_inference_steps: int = 4
    window_size: int = 64
    vae_simulation_mode: str = "constant"
    vae_decode_ms: float = 10000.0  # 10s for 1080p
    text_encoder_ms: float = 50.0
    flop_efficiency: float = 0.5
    mem_bw_efficiency: float = 0.8
    parallel: PixelRefinerParallelConfig = field(
        default_factory=PixelRefinerParallelConfig
    )

    @property
    def input_sequence_length(self) -> int:
        """Input sequence length before upscaling."""
        return self.frames * self.input_height * self.input_width

    @property
    def output_sequence_length(self) -> int:
        """Output sequence length after upscaling."""
        return self.frames * self.output_height * self.output_width


# ---------------------------------------------------------------------------
# Model configuration (from DiffSynth-Engine)
# ---------------------------------------------------------------------------


@dataclass
class PixelRefinerModelConfig:
    """PixelRefiner DiT model architecture.

    Based on QwenVideoPixelRefinerTransformer3DModel from DiffSynth-Engine.
    """

    num_layers: int = 60
    hidden_size: int = 3072
    num_heads: int = 24
    head_dim: int = 128
    ffn_dim: int = 12288  # 4 * hidden_size
    joint_attention_dim: int = 2048  # text embedding dim
    in_channels: int = 64  # packed latent channels
    out_channels: int = 64

    @property
    def attention_head_dim(self) -> int:
        return self.head_dim


# ---------------------------------------------------------------------------
# Analytical operators
# ---------------------------------------------------------------------------


@dataclass
class PixelRefinerAnalyticalOp:
    """Base class for PixelRefiner roofline operators."""

    name: str
    flop_count: float = 0.0
    memory_bytes: float = 0.0
    comm_bytes: float = 0.0
    layers: int = 1

    def compute_ms(self, peak_flops: float, efficiency: float) -> float:
        """Compute latency from FLOPs and peak FLOPS.
        
        Args:
            peak_flops: Peak FLOPS (not TFLOPS), e.g., 468e12
            efficiency: Compute efficiency [0, 1]
        """
        if peak_flops <= 0 or efficiency <= 0:
            return 0.0
        return (self.flop_count / peak_flops / efficiency) * 1000

    def memory_ms(self, peak_bw: float, efficiency: float) -> float:
        """Compute latency from memory access and peak BW.
        
        Args:
            peak_bw: Peak bandwidth in bytes/s (not GB/s), e.g., 1597e9
            efficiency: Memory BW efficiency [0, 1]
        """
        if peak_bw <= 0 or efficiency <= 0:
            return 0.0
        return (self.memory_bytes / peak_bw / efficiency) * 1000

    def _emit_analytical_trace(
        self,
        system_spec: dict[str, Any],
        runtime: PixelRefinerRuntimeConfig,
        final_ms: float,
        work_split: int = 1,
    ) -> None:
        """Emit trace to active perf tracer."""
        tracer = perf_trace.get_active()
        if tracer is None:
            return
        gpu = system_spec["gpu"]
        peak_flops = float(gpu["float16_tc_flops"])
        mem_bw = float(gpu["mem_bw"])
        compute_ms = self.flop_count / max(1, work_split) / (peak_flops * runtime.flop_efficiency) * 1000.0
        mem_ms = self.memory_bytes / max(1, work_split) / (mem_bw * runtime.mem_bw_efficiency) * 1000.0
        per_layer_ms = final_ms / max(1, self.layers)
        tracer.record(
            query_fn=f"analytical_{type(self).__name__}",
            mode="ANALYTICAL",
            inputs={"name": self.name, "layers": self.layers},
            hw={"peak_flops": peak_flops, "mem_bw": mem_bw,
                "flop_efficiency": runtime.flop_efficiency,
                "mem_bw_efficiency": runtime.mem_bw_efficiency,
                "work_split": work_split},
            formula={"compute_ms": "flops / work_split / (peak_flops * eff) * 1000",
                     "mem_ms": "bytes / work_split / (mem_bw * eff) * 1000",
                     "total_ms": "max(compute_ms, mem_ms) * layers"},
            intermediates={"compute_ms": compute_ms, "mem_ms": mem_ms,
                           "bound": "compute" if compute_ms >= mem_ms else "memory",
                           "flops": self.flop_count, "memory_bytes": self.memory_bytes,
                           "per_layer_ms": max(compute_ms, mem_ms)},
            final_ms=per_layer_ms,
        )


@dataclass
class PixelRefinerMatMul(PixelRefinerAnalyticalOp):
    """General matrix multiplication (QKV, FFN, etc.)."""

    m: int = 0
    n: int = 0
    k: int = 0

    def __post_init__(self):
        self.flop_count = 2 * self.m * self.n * self.k
        self.memory_bytes = 2 * (self.m * self.k + self.k * self.n + self.m * self.n)


@dataclass
class PixelRefinerWindowAttention(PixelRefinerAnalyticalOp):
    """Window Attention with reduced complexity.

    Full attention: O(N²) where N = sequence_length
    Window attention: O(N · W²) where W = window_size

    FLOPs = 2 · num_heads · N · (W_h · W_w) · head_dim
    """

    seq_length: int = 0
    num_heads: int = 24
    head_dim: int = 128
    window_h: int = 64
    window_w: int = 64
    height: int = 135
    width: int = 240

    def __post_init__(self):
        # Number of tokens per window
        window_size = self.window_h * self.window_w
        # Total FLOPs: 2 · h · N · W² · d
        self.flop_count = 2 * self.num_heads * self.seq_length * window_size * self.head_dim
        # Memory: Q, K, V, attention matrix (N × W²)
        self.memory_bytes = 2 * (
            self.seq_length * self.num_heads * self.head_dim  # Q
            + self.seq_length * self.num_heads * self.head_dim  # K
            + self.seq_length * self.num_heads * self.head_dim  # V
            + self.seq_length * window_size  # Attention scores
        )


@dataclass
class PixelRefinerLatentUpscale(PixelRefinerAnalyticalOp):
    """Latent Upscaler Conv2d operations.

    2x spatial upsampling using transposed convolutions.
    FLOPs = 2 · H · W · Cin · Cout · Kh · Kw
    """

    in_channels: int = 16
    out_channels: int = 16
    height: int = 60
    width: int = 106
    kernel_h: int = 3
    kernel_w: int = 3
    frames: int = 30

    def __post_init__(self):
        # 3D Conv: FLOPs per frame
        flops_per_frame = 2 * self.height * self.width * self.in_channels * self.out_channels * self.kernel_h * self.kernel_w
        self.flop_count = flops_per_frame * self.frames
        # Memory: input + output + weights
        self.memory_bytes = 2 * (
            self.frames * self.height * self.width * self.in_channels  # input
            + self.frames * (self.height * 2) * (self.width * 2) * self.out_channels  # output (2x)
            + self.in_channels * self.out_channels * self.kernel_h * self.kernel_w  # weights
        )


# ---------------------------------------------------------------------------
# Model building
# ---------------------------------------------------------------------------


def _build_upscaler_ops(runtime: PixelRefinerRuntimeConfig) -> list[PixelRefinerAnalyticalOp]:
    """Build Latent Upscaler Conv2d ops."""
    ops = []
    # Simplified model: 3 Conv2d layers for 2x upscale
    for i in range(3):
        ops.append(PixelRefinerLatentUpscale(
            name=f"upscaler_conv{i}",
            in_channels=16,
            out_channels=16,
            height=runtime.input_height,
            width=runtime.input_width,
            frames=runtime.frames,
        ))
    return ops


def _build_pixelrefiner_dit_ops(
    model: PixelRefinerModelConfig,
    runtime: PixelRefinerRuntimeConfig,
) -> list[PixelRefinerAnalyticalOp]:
    """Build PixelRefiner DiT operators per layer.

    Same architecture as main DiT but uses Window Attention.
    """
    ops = []
    n_tokens = runtime.output_sequence_length
    d = model.hidden_size
    sp = runtime.parallel.sp_degree

    for layer_idx in range(model.num_layers):
        # Window Attention
        ops.append(PixelRefinerWindowAttention(
            name=f"window_attn_l{layer_idx}",
            seq_length=n_tokens // sp,
            num_heads=model.num_heads,
            head_dim=model.head_dim,
            window_h=runtime.window_size,
            window_w=runtime.window_size,
            height=runtime.output_height,
            width=runtime.output_width,
        ))

        # FFN (2 MatMul: d→4d→d)
        ops.append(PixelRefinerMatMul(
            name=f"ffn_up_l{layer_idx}",
            m=n_tokens // sp,
            n=model.ffn_dim,
            k=d,
        ))
        ops.append(PixelRefinerMatMul(
            name=f"ffn_down_l{layer_idx}",
            m=n_tokens // sp,
            n=d,
            k=model.ffn_dim,
        ))

    return ops


@dataclass
class PixelRefinerModel:
    """Complete PixelRefiner model (upscaler + DiT)."""

    model_path: str
    model_config: PixelRefinerModelConfig
    runtime: PixelRefinerRuntimeConfig
    upscaler_ops: list[PixelRefinerAnalyticalOp] = field(default_factory=list)
    dit_ops: list[PixelRefinerAnalyticalOp] = field(default_factory=list)

    @classmethod
    def from_config(
        cls,
        model_path: str,
        runtime: PixelRefinerRuntimeConfig,
    ) -> PixelRefinerModel:
        """Build PixelRefiner model from config."""
        model_config = PixelRefinerModelConfig()
        upscaler_ops = _build_upscaler_ops(runtime)
        dit_ops = _build_pixelrefiner_dit_ops(model_config, runtime)
        return cls(
            model_path=model_path,
            model_config=model_config,
            runtime=runtime,
            upscaler_ops=upscaler_ops,
            dit_ops=dit_ops,
        )


# ---------------------------------------------------------------------------
# Memory estimation
# ---------------------------------------------------------------------------


@dataclass
class PixelRefinerMemoryBreakdown:
    """Per-GPU VRAM breakdown for PixelRefiner."""

    weight_bytes: int = 0
    activation_bytes: int = 0
    comm_buffer_bytes: int = 0
    vae_peak_bytes: int = 0
    total_bytes: int = 0
    total_gib: float = 0.0
    capacity_bytes: int = 0
    capacity_gib: float = 0.0
    fits: bool = True
    oom_margin_gib: float = 0.0


def _total_weight_elements(
    num_layers: int,
    hidden_size: int,
    joint_attention_dim: int,
) -> int:
    """Estimate total parameter count for PixelRefiner DiT."""
    # Per layer: QKV (3×d²), projection (d²), FFN (2×d×4d), modulation (6×d×d)
    per_layer = (
        3 * hidden_size * hidden_size  # QKV
        + hidden_size * hidden_size  # output projection
        + 2 * hidden_size * 4 * hidden_size  # FFN
        + 6 * hidden_size * hidden_size  # modulation
    )
    total = num_layers * per_layer
    # Additional: embeddings, norm, etc. (~10% overhead)
    return int(total * 1.1)


def estimate_memory(
    model_config: PixelRefinerModelConfig,
    runtime: PixelRefinerRuntimeConfig,
    system_spec: dict[str, Any],
) -> PixelRefinerMemoryBreakdown:
    """Estimate per-rank VRAM use."""
    par = runtime.parallel
    n_tokens = runtime.output_sequence_length
    d = model_config.hidden_size

    # Weight bytes: sharded by FSDP
    total_weight_elems = _total_weight_elements(
        model_config.num_layers, d, model_config.joint_attention_dim
    )
    weight_bytes = total_weight_elems * 2 // max(1, par.fsdp_degree)

    # Activation: residual stream (N, d), sharded by SP
    n_shard = max(1, n_tokens // par.sp_degree)
    activation_bytes = n_shard * d * 2 * 6  # 6x for staging

    # Comm buffer: FSDP all-gather one layer
    per_layer_elems = _total_weight_elements(1, d, model_config.joint_attention_dim)
    comm_buffer_bytes = per_layer_elems * 2

    # VAE peak memory (tile-based, high resolution)
    vae_peak_bytes = 0
    if runtime.vae_simulation_mode == "roofline":
        # VAE decode 1080p: more tiles than 480p
        tile_h, tile_w = 256, 256
        tile_latent_h = tile_h // 8
        tile_latent_w = tile_w // 8
        f = runtime.frames
        f_latent = f // 4

        # Peak: mid block 512 channels
        vae_peak_bytes = f_latent * tile_latent_h * tile_latent_w * 512 * 2 * 4
        vae_peak_bytes = vae_peak_bytes // max(1, par.vae_parallel_degree)

    total_bytes = weight_bytes + activation_bytes + comm_buffer_bytes + vae_peak_bytes
    capacity = int(system_spec["gpu"]["mem_capacity"])

    return PixelRefinerMemoryBreakdown(
        weight_bytes=weight_bytes,
        activation_bytes=activation_bytes,
        comm_buffer_bytes=comm_buffer_bytes,
        vae_peak_bytes=vae_peak_bytes,
        total_bytes=total_bytes,
        total_gib=total_bytes / (1024 ** 3),
        capacity_bytes=capacity,
        capacity_gib=capacity / (1024 ** 3),
        fits=total_bytes <= capacity,
        oom_margin_gib=(capacity - total_bytes) / (1024 ** 3),
    )


# ---------------------------------------------------------------------------
# Simulation
# ---------------------------------------------------------------------------


@dataclass
class PixelRefinerSimulationResult:
    """One simulation output."""

    model_path: str
    system: str
    input_sequence_length: int
    output_sequence_length: int
    num_inference_steps: int
    per_step_ms: float
    step_breakdown_ms: dict[str, float]
    constants_ms: dict[str, float]
    total_ms: float
    parallel: PixelRefinerParallelConfig = field(default_factory=PixelRefinerParallelConfig)
    comm_breakdown_ms: dict[str, float] = field(default_factory=dict)
    memory: PixelRefinerMemoryBreakdown | None = None
    tracer: perf_trace.PerfTracer | None = None


def simulate(
    model: PixelRefinerModel,
    system: str,
) -> PixelRefinerSimulationResult:
    """Run PixelRefiner simulation.

    Args:
        model: Built PixelRefinerModel
        system: System name (e.g., 'rtx_pro_6000')

    Returns:
        PixelRefinerSimulationResult with latency and memory breakdown
    """
    runtime = model.runtime
    par = runtime.parallel

    # Get database and system spec
    db = perf_database.get_database(system, "trtllm", perf_database.SIMULATION_VERSION)
    if db is None:
        raise FileNotFoundError(
            f"no systems/{system}.yaml found in {perf_database.get_systems_paths()}"
        )
    system_spec = db.system_spec

    # Get hardware constants from system spec
    gpu_spec = system_spec["gpu"]
    peak_tflops = float(gpu_spec["float16_tc_flops"])
    peak_bw = float(gpu_spec["mem_bw"])

    # -----------------------------------------------------------------------
    # Latent Upscaler
    # -----------------------------------------------------------------------
    for op in model.upscaler_ops:
        compute = op.compute_ms(peak_tflops, runtime.flop_efficiency)
        memory = op.memory_ms(peak_bw, runtime.mem_bw_efficiency)
        # Use max(compute, memory) as latency

    # -----------------------------------------------------------------------
    # PixelRefiner DiT (per-layer)
    # -----------------------------------------------------------------------
    per_step_breakdown: dict[str, float] = {}
    per_step_comm: dict[str, float] = {}

    # Collect unique op classes
    op_classes = {}
    for op in model.dit_ops:
        op_class = op.__class__.__name__
        if op_class not in op_classes:
            op_classes[op_class] = []
        op_classes[op_class].append(op)

    # Calculate latency for each op class
    work_split = par.sp_degree
    
    # Group by op name prefix (e.g., 'window_attn', 'ffn_up', 'ffn_down')
    # instead of class name, to avoid merging different ops
    op_groups = {}
    for op in model.dit_ops:
        # Extract prefix: 'window_attn_l0' -> 'window_attn'
        prefix = op.name.rsplit('_l', 1)[0]
        if prefix not in op_groups:
            op_groups[prefix] = []
        op_groups[prefix].append(op)
    
    for prefix, ops in op_groups.items():
        total_ms = 0.0
        for op in ops:
            compute = op.compute_ms(peak_tflops, runtime.flop_efficiency)
            memory = op.memory_ms(peak_bw, runtime.mem_bw_efficiency)
            total_ms += max(compute, memory) * op.layers
        per_step_breakdown[prefix] = total_ms

    # Communication: Ulysses SP all-to-all
    if par.sp_degree > 1:
        n_tokens = runtime.output_sequence_length
        d = model.model_config.hidden_size
        msg_elems = max(1, n_tokens * d // par.sp_degree)
        dtype = common.CommQuantMode.half
        aa_ms = float(db.query_nccl(dtype, par.sp_degree, "alltoall", msg_elems))
        per_step_comm["sp_alltoall"] = aa_ms * 2  # 2 all-to-all per attention

    # FSDP all-gather
    if par.fsdp_degree > 1:
        per_layer_elems = _total_weight_elements(
            1, model.model_config.hidden_size, model.model_config.joint_attention_dim
        )
        dtype = common.CommQuantMode.half
        ag_ms = float(db.query_nccl(dtype, par.fsdp_degree, "all_gather", per_layer_elems))
        per_step_comm["fsdp_all_gather"] = ag_ms

    # -----------------------------------------------------------------------
    # Constants (Text Encoder, VAE)
    # -----------------------------------------------------------------------
    constants_ms: dict[str, float] = {}
    constants_ms["text_encoder"] = runtime.text_encoder_ms

    if runtime.vae_simulation_mode == "constant":
        constants_ms["vae_decode"] = runtime.vae_decode_ms

    # -----------------------------------------------------------------------
    # Total latency
    # -----------------------------------------------------------------------
    per_step_ms = sum(per_step_breakdown.values()) + sum(per_step_comm.values())
    dit_total_ms = per_step_ms * runtime.num_inference_steps  # No CFG (factor=1)
    constants_total_ms = sum(constants_ms.values())
    total_ms = dit_total_ms + constants_total_ms

    # Memory estimation
    memory = estimate_memory(model.model_config, runtime, system_spec)

    return PixelRefinerSimulationResult(
        model_path=model.model_path,
        system=system,
        input_sequence_length=runtime.input_sequence_length,
        output_sequence_length=runtime.output_sequence_length,
        num_inference_steps=runtime.num_inference_steps,
        per_step_ms=per_step_ms,
        step_breakdown_ms=per_step_breakdown,
        constants_ms=constants_ms,
        total_ms=total_ms,
        parallel=par,
        comm_breakdown_ms=per_step_comm,
        memory=memory,
    )
