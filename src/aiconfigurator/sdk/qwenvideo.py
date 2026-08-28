# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""Qwen-Video (HH) DiT + VAE simulation.

Self-contained module implementing end-to-end latency estimation for
Qwen-Video image-to-video / text-to-video models via analytical roofline
cost. Qwen-Video differs from Wan in several key aspects:

  1. **Triple-Stream Joint Attention**: Video, Text, and Audio streams
     are concatenated into a single joint sequence (~145K tokens for
     848x480x361), then processed by unified self-attention. This is
     fundamentally different from Wan's separate self-attn + cross-attn.

  2. **Ulysses Sequence Parallel is mandatory**: The 145K token sequence
     cannot fit on a single GPU's memory. Ulysses SP shards the sequence
     across sp_degree GPUs, with async all-to-all collectives before/after
     attention.

  3. **FSDP for parameter sharding**: 60 transformer layers are sharded
     across fsdp_degree GPUs (ZeRO-3 style all-gather before each layer).

  4. **VAE with 3D Causal Convolutions**: Spatial 8x8 compression, temporal
     4x compression. Supports tile parallel for large resolutions.

  5. **CFG Parallel**: Conditional and unconditional branches can run on
     separate GPU groups, halving per-step latency.

Design decisions:
  1. All communication costs use ``query_nccl()`` from PerfDatabase to get
     NCCL empirical measurements, automatically adapting to NVLink/PCIe/IB
     topologies (no hardcoded bandwidth assumptions).
  2. VAE encode/decode are modeled as constant modules (measured latency),
     since they contribute <3% of total latency.
  3. Text encoder (Qwen2.5-VL) and audio VAE decode are excluded (run
     once, negligible impact vs 50 denoising steps).
  4. Cost uses analytical roofline (peak TFLOPS + memory bandwidth, one
     efficiency scalar per op class).
"""

from __future__ import annotations

import logging
import os
from dataclasses import dataclass, field
from typing import Any

import yaml

from aiconfigurator.sdk import common, perf_database, perf_trace

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Parallel / multi-GPU configuration
# ---------------------------------------------------------------------------


@dataclass
class QwenVideoParallelConfig:
    """Multi-GPU parallelization spec for Qwen-Video inference.

    Qwen-Video production deployments mix several strategies:
      - FSDP (ZeRO-3): shard weights across ``fsdp_degree`` GPUs; each
        layer triggers a weight all-gather before the forward pass.
      - Ulysses sequence parallel: split the joint sequence tokens across
        ``sp_degree`` GPUs inside attention, with two all-to-all
        collectives per attention layer swapping the sharded axis from
        sequence to heads. **Mandatory** for large resolutions (145K tokens).
      - CFG parallel: classifier-free-guidance runs two forwards
        (conditional + unconditional) per step. Setting ``cfg_parallel``
        splits those across two equal GPU groups, halving per-step latency.

    ``num_gpus`` must equal ``fsdp * sp * (2 if cfg_parallel)``.
    """

    num_gpus: int = 1
    fsdp_degree: int = 1
    sp_degree: int = 1  # Ulysses sequence parallel (mandatory for large seq)
    cfg_parallel: bool = False
    # VAE parallel: spatial tile parallelism for VAE encode/decode
    vae_parallel_degree: int = 1

    def __post_init__(self) -> None:
        for name, val in (
            ("fsdp_degree", self.fsdp_degree),
            ("sp_degree", self.sp_degree),
            ("vae_parallel_degree", self.vae_parallel_degree),
        ):
            if val < 1:
                raise ValueError(f"{name} must be >= 1, got {val}")
        # FSDP and SP are orthogonal - they operate on the same GPU set
        # FSDP shards weights, SP shards sequence - both use all num_gpus
        base_gpus = max(self.fsdp_degree, self.sp_degree)
        effective = base_gpus * (2 if self.cfg_parallel else 1)
        if effective != self.num_gpus:
            raise ValueError(
                f"num_gpus ({self.num_gpus}) must equal max(fsdp ({self.fsdp_degree}), "
                f"sp ({self.sp_degree}))"
                f"{' * 2 for cfg_parallel' if self.cfg_parallel else ''} "
                f"= {effective}."
            )

    @property
    def work_split(self) -> int:
        """Factor by which per-op FLOPs are split across ranks.

        Ulysses SP splits per-op work (along sequence dim). FSDP does not
        reduce per-op work — it replicates computation after gathering weights.
        """
        return self.sp_degree


# ---------------------------------------------------------------------------
# Runtime / workload configuration
# ---------------------------------------------------------------------------


@dataclass
class QwenVideoRuntimeConfig:
    """Per-video workload spec for Qwen-Video simulation.

    The config tells the simulator how large a single video generation is
    (frames x height x width + audio length), how many denoising iterations
    to run, and parallel strategies.

    Default workload: 848x480 resolution, 361 frames (~15s @24fps), 50 steps.
    """

    frames: int
    height: int
    width: int
    sample_aud_length: int = 189  # audio latent sequence length
    num_inference_steps: int = 50
    # CFG multiplier: Qwen-Video uses true_cfg_scale (sample_guide_scale)
    # so each denoising step runs 2 forward passes (conditional + null).
    cfg_factor: int = 2
    # Max prompt sequence length (text encoder output)
    max_sequence_length: int = 2048
    # Roofline efficiency in [0, 1]
    flop_efficiency: float = 0.5
    mem_bw_efficiency: float = 0.8
    # VAE simulation mode: "constant" (default) or "roofline"
    vae_simulation_mode: str = "constant"
    # Constant modules (VAE/Text Encoder): pre-computed single-video latency in ms.
    # Zero means "ignore this stage"; can be replaced with measurements.
    vae_encode_ms: float = 150.0
    vae_decode_ms: float = 350.0
    text_encoder_ms: float = 50.0  # Qwen2.5-VL prompt encoding
    # VAE tile overhead factor (default 1.15 = 15% extra for tile management)
    vae_tile_overhead_factor: float = 1.15
    # FSDP overlap ratio (default 0.85 = 85% overlap of comm with compute)
    fsdp_overlap_ratio: float = 0.85
    # Parallel strategy (default: single GPU).
    parallel: QwenVideoParallelConfig = field(default_factory=QwenVideoParallelConfig)

    def compute_sequence_lengths(self) -> tuple[int, int, int]:
        """Compute (S_img, S_txt, S_aud) sequence lengths.

        VAE compression: H/8, W/8, F/4 (temporal_downsample=[False,True,True])
        Patch packing: 2x2 spatial patches
        """
        # VAE latent dimensions
        h_latent = self.height // 8
        w_latent = self.width // 8
        f_latent = self.frames // 4  # temporal downsample: 2^2 = 4

        # Patch packing (2x2)
        h_patch = h_latent // 2
        w_patch = w_latent // 2

        # Sequence lengths
        s_img = f_latent * h_patch * w_patch
        s_txt = self.max_sequence_length
        s_aud = self.sample_aud_length

        return s_img, s_txt, s_aud

    @property
    def total_sequence_length(self) -> int:
        """Total joint sequence length (video + text + audio)."""
        s_img, s_txt, s_aud = self.compute_sequence_lengths()
        return s_img + s_txt + s_aud

    def resolved_cfg_factor(self) -> int:
        """CFG factor after accounting for cfg_parallel."""
        return 1 if self.parallel.cfg_parallel else self.cfg_factor


# ---------------------------------------------------------------------------
# System spec loader
# ---------------------------------------------------------------------------


def _load_system_spec(system: str) -> dict[str, Any]:
    """Load a systems/<name>.yaml for roofline constants."""
    for systems_root in perf_database.get_systems_paths():
        path = os.path.join(systems_root, f"{system}.yaml")
        if not os.path.isfile(path):
            continue
        with open(path) as f:
            return yaml.safe_load(f)
    raise FileNotFoundError(
        f"system spec '{system}.yaml' not found in {perf_database.get_systems_paths()}"
    )


# ---------------------------------------------------------------------------
# Analytical op base + concrete ops
# ---------------------------------------------------------------------------


@dataclass
class QwenVideoAnalyticalOp:
    """Abstract base: a single op's FLOPs + memory traffic + layer count.

    latency_ms() combines them via a roofline model using the per-op
    efficiencies carried on QwenVideoRuntimeConfig.
    """

    name: str
    layers: int = 1

    def flops(self) -> float:
        raise NotImplementedError

    def memory_bytes(self) -> float:
        raise NotImplementedError

    def _trace_inputs(self) -> dict[str, Any]:
        return {"name": self.name, "layers": self.layers}

    def _emit_analytical_trace(
        self,
        system_spec: dict[str, Any],
        runtime: QwenVideoRuntimeConfig,
        final_ms: float,
        work_split: int,
    ) -> None:
        tracer = perf_trace.get_active()
        if tracer is None:
            return
        gpu = system_spec["gpu"]
        peak_flops = float(gpu["float16_tc_flops"])
        mem_bw = float(gpu["mem_bw"])
        flops = self.flops()
        mem_bytes = self.memory_bytes()
        compute_ms = flops / max(1, work_split) / (peak_flops * runtime.flop_efficiency) * 1000.0
        mem_ms = mem_bytes / max(1, work_split) / (mem_bw * runtime.mem_bw_efficiency) * 1000.0
        per_layer_ms = final_ms / max(1, self.layers)
        tracer.record(
            query_fn=f"analytical_{type(self).__name__}",
            mode="ANALYTICAL",
            inputs=self._trace_inputs(),
            hw={"peak_flops": peak_flops, "mem_bw": mem_bw,
                "flop_efficiency": runtime.flop_efficiency,
                "mem_bw_efficiency": runtime.mem_bw_efficiency,
                "work_split": work_split},
            formula={"compute_ms": "flops / work_split / (peak_flops * eff) * 1000",
                     "mem_ms": "bytes / work_split / (mem_bw * eff) * 1000",
                     "total_ms": "max(compute_ms, mem_ms) * layers"},
            intermediates={"compute_ms": compute_ms, "mem_ms": mem_ms,
                           "bound": "compute" if compute_ms >= mem_ms else "memory",
                           "flops": flops, "memory_bytes": mem_bytes,
                           "per_layer_ms": max(compute_ms, mem_ms)},
            final_ms=per_layer_ms,
        )

    def latency_ms(self, system_spec: dict[str, Any], runtime: QwenVideoRuntimeConfig) -> float:
        gpu = system_spec["gpu"]
        peak_flops = float(gpu["float16_tc_flops"])
        mem_bw = float(gpu["mem_bw"])
        compute_s = self.flops() / (peak_flops * runtime.flop_efficiency)
        mem_s = self.memory_bytes() / (mem_bw * runtime.mem_bw_efficiency)
        return max(compute_s, mem_s) * 1000.0 * self.layers


@dataclass
class QwenVideoTripleStreamAttn(QwenVideoAnalyticalOp):
    """Triple-Stream Joint Attention over [text, video, audio] tokens.

    FLOPs = QKV projection (9 N d^2 for 3 streams)
          + Ulysses All-To-All (2 per layer, modeled separately as comm)
          + FlashAttention compute (2 N^2 d, non-causal bidirectional)
          + Output projection (3 N d^2 for 3 streams)

    N = total joint sequence length (S_txt + S_img + S_aud)
    d = hidden_size = num_attention_heads * attention_head_dim

    Memory reads: Q/K/V/O activation tensors + weight matrices.
    """

    num_tokens: int = 0  # N = S_txt + S_img + S_aud
    hidden_size: int = 0  # d
    num_heads: int = 0

    def _trace_inputs(self) -> dict[str, Any]:
        return {"num_tokens": self.num_tokens, "hidden_size": self.hidden_size,
                "num_heads": self.num_heads, "layers": self.layers}

    def flops(self) -> float:
        n = self.num_tokens
        d = self.hidden_size
        # QKV projection: 3 streams × 3 (Q,K,V) × N×d×d
        qkv_proj = 9 * n * d * d
        # FlashAttention: QK^T + PV = 2 × N^2 × d
        attn_compute = 2 * n * n * d
        # Output projection: 3 streams × N×d×d
        out_proj = 3 * n * d * d
        return 2.0 * (qkv_proj + attn_compute + out_proj)

    def memory_bytes(self) -> float:
        n, d = self.num_tokens, self.hidden_size
        # Activations: Q,K,V,O for 3 streams + attention scores
        act_bytes = 2 * (9 * n * d + n * n)  # bf16 = 2 bytes
        # Weights: 12 projection matrices (3 streams × 4 each)
        weight_bytes = 2 * (12 * d * d)
        return act_bytes + weight_bytes


@dataclass
class QwenVideoFFN(QwenVideoAnalyticalOp):
    """Feed-forward block for 3 streams (video/text/audio).

    Each stream: GELU(dim→4dim) + Linear(4dim→dim)
    FLOPs = 3 streams × 2 MatMuls × N × d × 4d
    """

    num_tokens: int = 0
    hidden_size: int = 0

    def _trace_inputs(self) -> dict[str, Any]:
        return {"num_tokens": self.num_tokens, "hidden_size": self.hidden_size,
                "layers": self.layers}

    def flops(self) -> float:
        n, d = self.num_tokens, self.hidden_size
        # 3 streams × 2 MatMuls (up + down) × N × d × 4d
        return 2.0 * (3 * 2 * n * d * 4 * d)

    def memory_bytes(self) -> float:
        n, d = self.num_tokens, self.hidden_size
        # Activations: input + intermediate (4d) for 3 streams
        act_bytes = 2 * (3 * (n * d + 2 * n * 4 * d))
        # Weights: 3 streams × 2 matrices (d→4d, 4d→d)
        weight_bytes = 2 * (3 * 2 * d * 4 * d)
        return act_bytes + weight_bytes


@dataclass
class QwenVideoModulation(QwenVideoAnalyticalOp):
    """Modulation: SiLU + Linear(dim → 6*dim) per stream.

    Each transformer block has:
    - 3 streams (img/txt/aud) × 2 mods (norm1/norm2) = 6 modulation ops
    - Each: SiLU (element-wise) + Linear(d → 6d)

    FLOPs dominated by Linear: 6 × N × d × 6d
    """

    num_tokens: int = 0
    hidden_size: int = 0

    def _trace_inputs(self) -> dict[str, Any]:
        return {"num_tokens": self.num_tokens, "hidden_size": self.hidden_size,
                "layers": self.layers}

    def flops(self) -> float:
        n, d = self.num_tokens, self.hidden_size
        # 6 modulation ops (3 streams × 2) × Linear(d→6d)
        # SiLU is element-wise, negligible
        return 2.0 * (6 * n * d * 6 * d)

    def memory_bytes(self) -> float:
        n, d = self.num_tokens, self.hidden_size
        # Activations: input + output (6d) for 6 mods
        act_bytes = 2 * (6 * (n * d + n * 6 * d))
        # Weights: 6 matrices (d→6d)
        weight_bytes = 2 * (6 * d * 6 * d)
        return act_bytes + weight_bytes


@dataclass
class QwenVideoNorms(QwenVideoAnalyticalOp):
    """Bundled per-layer normalization + residual adds.

    Memory-bound. Three norms + residuals per block (img/txt/aud streams,
    pre-attn and pre-ffn).
    """

    num_tokens: int = 0
    hidden_size: int = 0

    def _trace_inputs(self) -> dict[str, Any]:
        return {"num_tokens": self.num_tokens, "hidden_size": self.hidden_size,
                "layers": self.layers}

    def flops(self) -> float:
        # ~4 madds per element × 3 streams × 2 (attn+ffn)
        return 2.0 * (4 * self.num_tokens * self.hidden_size * 3 * 2)

    def memory_bytes(self) -> float:
        # Read+write 3 times × 3 streams × 2 stages
        return 2 * (6 * self.num_tokens * self.hidden_size * 3 * 2)


@dataclass
class QwenVideoInputProjection(QwenVideoAnalyticalOp):
    """Input projection: Linear(in_ch→hidden) for video/audio/text streams.

    Runs once before transformer blocks.
    - img_in: S_img × in_ch × hidden
    - txt_in: S_txt × joint_attention_dim × hidden
    - aud_in: S_aud × audio_in_dim × hidden
    """

    s_img: int = 0
    s_txt: int = 0
    s_aud: int = 0
    in_channels: int = 64
    joint_attention_dim: int = 3584
    audio_in_dim: int = 128
    hidden_size: int = 3072

    def _trace_inputs(self) -> dict[str, Any]:
        return {"s_img": self.s_img, "s_txt": self.s_txt, "s_aud": self.s_aud,
                "hidden_size": self.hidden_size, "layers": self.layers}

    def flops(self) -> float:
        return 2.0 * (
            self.s_img * self.in_channels * self.hidden_size +
            self.s_txt * self.joint_attention_dim * self.hidden_size +
            self.s_aud * self.audio_in_dim * self.hidden_size
        )

    def memory_bytes(self) -> float:
        act_bytes = 2 * (
            self.s_img * self.in_channels +
            self.s_txt * self.joint_attention_dim +
            self.s_aud * self.audio_in_dim +
            (self.s_img + self.s_txt + self.s_aud) * self.hidden_size
        )
        weight_bytes = 2 * (
            self.in_channels * self.hidden_size +
            self.joint_attention_dim * self.hidden_size +
            self.audio_in_dim * self.hidden_size
        )
        return act_bytes + weight_bytes


@dataclass
class QwenVideoOutputProjection(QwenVideoAnalyticalOp):
    """Output projection: norm_out + Linear(hidden→patch²×out_ch).

    Runs once after transformer blocks.
    - proj_out: S_img × hidden × (patch_size² × out_ch)
    - aud_proj_out: S_aud × hidden × audio_out_dim
    """

    s_img: int = 0
    s_aud: int = 0
    hidden_size: int = 3072
    out_channels: int = 16
    patch_size: int = 2
    audio_out_dim: int = 128

    def _trace_inputs(self) -> dict[str, Any]:
        return {"s_img": self.s_img, "s_aud": self.s_aud,
                "hidden_size": self.hidden_size, "layers": self.layers}

    def flops(self) -> float:
        out_dim = self.patch_size * self.patch_size * self.out_channels
        return 2.0 * (
            self.s_img * self.hidden_size * out_dim +
            self.s_aud * self.hidden_size * self.audio_out_dim
        )

    def memory_bytes(self) -> float:
        out_dim = self.patch_size * self.patch_size * self.out_channels
        act_bytes = 2 * (
            self.s_img * self.hidden_size +
            self.s_aud * self.hidden_size +
            self.s_img * out_dim +
            self.s_aud * self.audio_out_dim
        )
        weight_bytes = 2 * (
            self.hidden_size * out_dim +
            self.hidden_size * self.audio_out_dim
        )
        return act_bytes + weight_bytes


@dataclass
class QwenVideoConstantModule(QwenVideoAnalyticalOp):
    """Pre-computed latency (VAE encode/decode, Text Encoder). ms is absolute for one video."""

    ms: float = 0.0

    def _trace_inputs(self) -> dict[str, Any]:
        return {"name": self.name, "ms": self.ms, "layers": self.layers}

    def flops(self) -> float:
        return 0.0

    def memory_bytes(self) -> float:
        return 0.0

    def latency_ms(self, system_spec: dict[str, Any], runtime: QwenVideoRuntimeConfig) -> float:
        # Apply VAE tile overhead factor only for VAE ops
        if "vae" in self.name.lower():
            return self.ms * self.layers * runtime.vae_tile_overhead_factor
        return self.ms * self.layers


@dataclass
class QwenVideoVAEConv3d(QwenVideoAnalyticalOp):
    """VAE 3D Causal Convolution layer (Encoder or Decoder).

    FLOPs = 2 × T × H × W × Cin × Cout × Kt × Kh × Kw
    Memory = 2 × (input + output) tensors (bf16)

    VAE Encoder structure:
      - conv_in: 3→128, kernel=3x3x3
      - 4 blocks with dim_mult [1,2,4,4]: 128→256→512→512
      - mid conv: 512→512
      - conv_out: 512→32 (2*z_dim)

    VAE Decoder structure:
      - conv_in: 16→512, kernel=3x3x3
      - 4 blocks with dim_mult [4,4,2,1]: 512→512→256→128
      - mid conv: 128→128
      - conv_out: 128→3, kernel=3x3x3
    """

    t: int = 0  # temporal dimension
    h: int = 0  # height
    w: int = 0  # width
    cin: int = 0  # input channels
    cout: int = 0  # output channels
    kt: int = 3  # kernel temporal
    kh: int = 3  # kernel height
    kw: int = 3  # kernel width

    def _trace_inputs(self) -> dict[str, Any]:
        return {"t": self.t, "h": self.h, "w": self.w,
                "cin": self.cin, "cout": self.cout,
                "kernel": f"{self.kt}x{self.kh}x{self.kw}",
                "layers": self.layers}

    def flops(self) -> float:
        return 2.0 * (self.t * self.h * self.w * self.cin * self.cout *
                      self.kt * self.kh * self.kw)

    def memory_bytes(self) -> float:
        # Input + output (bf16 = 2 bytes)
        return 2 * (self.t * self.h * self.w * self.cin +
                    self.t * self.h * self.w * self.cout)


# ---------------------------------------------------------------------------
# Model: assembles the op list for one DiT forward pass
# ---------------------------------------------------------------------------


@dataclass
class QwenVideoDiTModel:
    """Assembles the per-step op list for Qwen-Video DiT.

    The model is constructed from architecture parameters plus a
    QwenVideoRuntimeConfig (workload). A "DiT forward pass" covers one full
    denoising step; the simulator multiplies the step cost by
    num_inference_steps and adds the VAE constants once per video.
    """

    runtime: QwenVideoRuntimeConfig
    model_path: str = ""

    # Architecture parameters (from HF config.json)
    num_layers: int = 60
    num_attention_heads: int = 24
    attention_head_dim: int = 128
    in_channels: int = 64
    out_channels: int = 16
    joint_attention_dim: int = 3584
    audio_in_dim: int = 128
    audio_out_dim: int = 128
    patch_size: int = 2

    step_ops: list[QwenVideoAnalyticalOp] = field(default_factory=list)
    constant_ops: list[QwenVideoAnalyticalOp] = field(default_factory=list)

    @property
    def hidden_size(self) -> int:
        return self.num_attention_heads * self.attention_head_dim

    def __post_init__(self) -> None:
        s_img, s_txt, s_aud = self.runtime.compute_sequence_lengths()
        n_tokens = s_img + s_txt + s_aud
        d = self.hidden_size

        # Per-step ops (one denoising step = one forward through 60 layers)
        step_ops: list[QwenVideoAnalyticalOp] = [
            QwenVideoModulation(
                name="modulation",
                layers=self.num_layers,
                num_tokens=n_tokens,
                hidden_size=d,
            ),
            QwenVideoTripleStreamAttn(
                name="triple_stream_attn",
                layers=self.num_layers,
                num_tokens=n_tokens,
                hidden_size=d,
                num_heads=self.num_attention_heads,
            ),
            QwenVideoFFN(
                name="ffn_3streams",
                layers=self.num_layers,
                num_tokens=n_tokens,
                hidden_size=d,
            ),
            QwenVideoNorms(
                name="norms_and_residuals",
                layers=self.num_layers,
                num_tokens=n_tokens,
                hidden_size=d,
            ),
        ]

        self.step_ops = step_ops
        # Constant ops (VAE encode/decode, Text Encoder)
        if self.runtime.vae_simulation_mode == "roofline":
            # Build detailed VAE Conv3d ops
            self.constant_ops = self._build_vae_roofline_ops(self.runtime)
        else:
            # Use constant latency
            self.constant_ops = [
                QwenVideoConstantModule(name="vae_encode", ms=self.runtime.vae_encode_ms),
                QwenVideoConstantModule(name="vae_decode", ms=self.runtime.vae_decode_ms),
            ]
        # Text Encoder (always constant)
        if self.runtime.text_encoder_ms > 0:
            self.constant_ops.append(
                QwenVideoConstantModule(name="text_encoder", ms=self.runtime.text_encoder_ms)
            )

    def _build_vae_roofline_ops(self, runtime: QwenVideoRuntimeConfig) -> list[QwenVideoAnalyticalOp]:
        """Build VAE Conv3d ops for roofline simulation with tile parallel.

        VAE Tile Parallel Strategy:
          - Tile size: 256x256 (spatial), stride: 192x192 (25% overlap)
          - Each tile processed independently, then blended
          - Peak memory = max single tile memory (not full frame)
          - Speedup ≈ num_vae_parallel_gpus (if tiles distributed evenly)

        VAE Encoder:
          Input: (F, H, W, 3) → Latent: (F/4, H/8, W/8, 16)
        """
        ops = []
        f, h, w = runtime.frames, runtime.height, runtime.width
        f_latent = f // 4
        h_latent = h // 8
        w_latent = w // 8

        # VAE Tile parameters (from DiffSynth-Engine defaults)
        tile_h, tile_w = 256, 256  # sample space
        stride_h, stride_w = 192, 192
        tile_latent_h = tile_h // 8
        tile_latent_w = tile_w // 8
        tile_latent_stride_h = stride_h // 8
        tile_latent_stride_w = stride_w // 8

        # Number of tiles
        num_tiles_h = (h_latent + tile_latent_stride_h - 1) // tile_latent_stride_h
        num_tiles_w = (w_latent + tile_latent_stride_w - 1) // tile_latent_stride_w
        num_tiles = num_tiles_h * num_tiles_w

        # VAE parallel degree (spatial tile distribution)
        vae_par = runtime.parallel.vae_parallel_degree
        # Use ceiling division: some ranks may process one more tile
        tiles_per_rank = (num_tiles + vae_par - 1) // vae_par

        # === Encoder (per-tile processing) ===
        # Each rank processes tiles_per_rank tiles sequentially
        for tile_idx in range(tiles_per_rank):
            # conv_in: 3→128
            ops.append(QwenVideoVAEConv3d(
                name=f"vae_enc_t{tile_idx}_conv_in",
                t=f, h=tile_h, w=tile_w, cin=3, cout=128, layers=1
            ))
            # Block 0: 128→128
            for i in range(2):
                ops.append(QwenVideoVAEConv3d(
                    name=f"vae_enc_t{tile_idx}_b0_res{i}",
                    t=f, h=tile_h, w=tile_w, cin=128, cout=128, layers=1
                ))
            # Block 1: 128→256
            ops.append(QwenVideoVAEConv3d(
                name=f"vae_enc_t{tile_idx}_b1_down",
                t=f, h=tile_h, w=tile_w, cin=128, cout=256, layers=1
            ))
            for i in range(2):
                ops.append(QwenVideoVAEConv3d(
                    name=f"vae_enc_t{tile_idx}_b1_res{i}",
                    t=f//2, h=tile_h//2, w=tile_w//2, cin=256, cout=256, layers=1
                ))
            # Block 2: 256→512
            ops.append(QwenVideoVAEConv3d(
                name=f"vae_enc_t{tile_idx}_b2_down",
                t=f//2, h=tile_h//2, w=tile_w//2, cin=256, cout=512, layers=1
            ))
            for i in range(2):
                ops.append(QwenVideoVAEConv3d(
                    name=f"vae_enc_t{tile_idx}_b2_res{i}",
                    t=f//4, h=tile_h//4, w=tile_w//4, cin=512, cout=512, layers=1
                ))
            # Block 3: 512→512
            for i in range(2):
                ops.append(QwenVideoVAEConv3d(
                    name=f"vae_enc_t{tile_idx}_b3_res{i}",
                    t=f//4, h=tile_h//4, w=tile_w//4, cin=512, cout=512, layers=1
                ))
            # Mid
            ops.append(QwenVideoVAEConv3d(
                name=f"vae_enc_t{tile_idx}_mid",
                t=f//4, h=tile_h//4, w=tile_w//4, cin=512, cout=512, layers=1
            ))
            # conv_out: 512→32
            ops.append(QwenVideoVAEConv3d(
                name=f"vae_enc_t{tile_idx}_conv_out",
                t=f//4, h=tile_h//4, w=tile_w//4, cin=512, cout=32, layers=1
            ))

        # === Decoder (per-tile processing) ===
        for tile_idx in range(tiles_per_rank):
            # conv_in: 16→512
            ops.append(QwenVideoVAEConv3d(
                name=f"vae_dec_t{tile_idx}_conv_in",
                t=f_latent, h=tile_latent_h, w=tile_latent_w, cin=16, cout=512, layers=1
            ))
            # Block 0: 512→512
            for i in range(2):
                ops.append(QwenVideoVAEConv3d(
                    name=f"vae_dec_t{tile_idx}_b0_res{i}",
                    t=f_latent, h=tile_latent_h, w=tile_latent_w, cin=512, cout=512, layers=1
                ))
            # Block 1: 512→256
            ops.append(QwenVideoVAEConv3d(
                name=f"vae_dec_t{tile_idx}_b1_up",
                t=f_latent, h=tile_latent_h, w=tile_latent_w, cin=512, cout=256, layers=1
            ))
            for i in range(2):
                ops.append(QwenVideoVAEConv3d(
                    name=f"vae_dec_t{tile_idx}_b1_res{i}",
                    t=f_latent*2, h=tile_latent_h*2, w=tile_latent_w*2, cin=256, cout=256, layers=1
                ))
            # Block 2: 256→128
            ops.append(QwenVideoVAEConv3d(
                name=f"vae_dec_t{tile_idx}_b2_up",
                t=f_latent*2, h=tile_latent_h*2, w=tile_latent_w*2, cin=256, cout=128, layers=1
            ))
            for i in range(2):
                ops.append(QwenVideoVAEConv3d(
                    name=f"vae_dec_t{tile_idx}_b2_res{i}",
                    t=f_latent*4, h=tile_latent_h*4, w=tile_latent_w*4, cin=128, cout=128, layers=1
                ))
            # Block 3: 128→128
            for i in range(2):
                ops.append(QwenVideoVAEConv3d(
                    name=f"vae_dec_t{tile_idx}_b3_res{i}",
                    t=f, h=tile_h, w=tile_w, cin=128, cout=128, layers=1
                ))
            # Mid
            ops.append(QwenVideoVAEConv3d(
                name=f"vae_dec_t{tile_idx}_mid",
                t=f, h=tile_h, w=tile_w, cin=128, cout=128, layers=1
            ))
            # conv_out: 128→3
            ops.append(QwenVideoVAEConv3d(
                name=f"vae_dec_t{tile_idx}_conv_out",
                t=f, h=tile_h, w=tile_w, cin=128, cout=3, layers=1
            ))

        return ops


# ---------------------------------------------------------------------------
# Memory model: weights, activations, comm buffer
# ---------------------------------------------------------------------------


def _per_layer_weight_elements(
    num_layers: int,
    hidden_size: int,
    joint_attention_dim: int,
    audio_in_dim: int,
) -> int:
    """Parameter count for one DiT transformer layer.

    Covers: modulation (3×6d²), self-attn QKV+O (3×4d²),
    FFN (3×8d²), norms negligible.
    """
    d = hidden_size
    modulation = 3 * 6 * d * d  # 3 streams × Linear(d→6d)
    attn_qkv = 3 * 4 * d * d  # 3 streams × Q,K,V,O
    ffn = 3 * 2 * d * 4 * d  # 3 streams × up+down
    return modulation + attn_qkv + ffn


def _total_weight_elements(
    num_layers: int,
    hidden_size: int,
    joint_attention_dim: int,
    audio_in_dim: int,
) -> int:
    """Total DiT weight parameters."""
    per_layer = _per_layer_weight_elements(num_layers, hidden_size, joint_attention_dim, audio_in_dim)
    return per_layer * num_layers


@dataclass
class QwenVideoMemoryBreakdown:
    """Per-rank memory usage estimate (bytes, plus GiB for display)."""

    weight_bytes: int
    activation_bytes: int
    comm_buffer_bytes: int
    total_bytes: int
    total_gib: float
    capacity_bytes: int
    capacity_gib: float
    fits: bool
    oom_margin_gib: float


def estimate_memory(
    num_layers: int,
    hidden_size: int,
    joint_attention_dim: int,
    audio_in_dim: int,
    runtime: QwenVideoRuntimeConfig,
    system_spec: dict[str, Any],
) -> QwenVideoMemoryBreakdown:
    """Estimate per-rank VRAM use under the current parallel config.

    Modeled components (all bf16 = 2 bytes/element):
      - Weights: sharded by fsdp_degree
      - Activations: (N, hidden) tensors, split by sp_degree
      - Comm buffer: FSDP all-gather one layer's weights
      - VAE: max single tile activation (if vae_simulation_mode=roofline)
    """
    par = runtime.parallel
    n_tokens = runtime.total_sequence_length
    d = hidden_size

    # Weight bytes: sharded by fsdp_degree
    total_weight_elems = _total_weight_elements(num_layers, d, joint_attention_dim, audio_in_dim)
    weight_bytes = total_weight_elems * 2 // max(1, par.fsdp_degree)

    # Activation: residual stream (N, d) bf16, shard by sp_degree
    n_shard = max(1, n_tokens // par.sp_degree)
    activation_bytes = n_shard * d * 2 * 6  # 6x for Q/K/V/O/modulation staging

    # Communication buffer: FSDP all-gather one full layer's weights
    per_layer_elems = _per_layer_weight_elements(num_layers, d, joint_attention_dim, audio_in_dim)
    comm_buffer_bytes = per_layer_elems * 2

    # VAE peak memory (tile-based)
    vae_peak_bytes = 0
    if runtime.vae_simulation_mode == "roofline":
        # VAE tile size: 256x256 sample, 32x32 latent
        tile_h, tile_w = 256, 256
        tile_latent_h = tile_h // 8
        tile_latent_w = tile_w // 8
        f = runtime.frames
        f_latent = f // 4

        # Peak VAE memory: max tile activation during forward
        # Encoder peak: mid block 512 channels, tile 32x32, temporal f/4
        vae_enc_peak = f_latent * tile_latent_h * tile_latent_w * 512 * 2 * 4  # 4x for intermediates
        # Decoder peak: block 0 512 channels, tile 32x32, temporal f/4
        vae_dec_peak = f_latent * tile_latent_h * tile_latent_w * 512 * 2 * 4
        vae_peak_bytes = max(vae_enc_peak, vae_dec_peak)

        # VAE parallel reduces peak by distributing tiles
        vae_peak_bytes = vae_peak_bytes // max(1, par.vae_parallel_degree)

    total_bytes = weight_bytes + activation_bytes + comm_buffer_bytes + vae_peak_bytes
    capacity = int(system_spec["gpu"]["mem_capacity"])
    return QwenVideoMemoryBreakdown(
        weight_bytes=weight_bytes,
        activation_bytes=activation_bytes,
        comm_buffer_bytes=comm_buffer_bytes,
        total_bytes=total_bytes,
        total_gib=total_bytes / (1024 ** 3),
        capacity_bytes=capacity,
        capacity_gib=capacity / (1024 ** 3),
        fits=total_bytes <= capacity,
        oom_margin_gib=(capacity - total_bytes) / (1024 ** 3),
    )


# ---------------------------------------------------------------------------
# Communication cost model (via PerfDatabase NCCL empirical values)
# ---------------------------------------------------------------------------


def _per_layer_comm_ms(
    num_layers: int,
    hidden_size: int,
    runtime: QwenVideoRuntimeConfig,
    db: perf_database.PerfDatabase,
) -> dict[str, float]:
    """Per-layer, per-forward-pass communication ms, broken out by op.

    Returns a dict keyed by strategy name. Values are zero when the
    corresponding degree is 1. Uses query_nccl in EMPIRICAL mode.
    """
    par = runtime.parallel
    n_tokens = runtime.total_sequence_length
    d = hidden_size
    mode = common.DatabaseMode.EMPIRICAL
    dtype = common.CommQuantMode.half

    comm: dict[str, float] = {
        "sp_alltoall": 0.0,
        "fsdp_all_gather": 0.0,
    }

    if par.sp_degree > 1:
        # Ulysses: 2 all-to-all per attention layer (pre- and post-attention).
        msg_elems = max(1, n_tokens * d // par.sp_degree)
        aa_ms = float(db.query_nccl(dtype, par.sp_degree, "alltoall", msg_elems, database_mode=mode))
        comm["sp_alltoall"] = aa_ms * 2

    if par.fsdp_degree > 1:
        # FSDP inference: each layer's weights are all-gathered from their
        # fsdp_degree shards before the forward.
        per_layer_elems = _per_layer_weight_elements(
            num_layers, d, runtime.max_sequence_length, runtime.sample_aud_length
        ) // num_layers  # get per-layer from total
        ag_ms = float(db.query_nccl(dtype, par.fsdp_degree, "all_gather", per_layer_elems, database_mode=mode))
        comm["fsdp_all_gather"] = ag_ms

    return comm


# ---------------------------------------------------------------------------
# Simulator: roofline per op, aggregate to per-step / per-video latency
# ---------------------------------------------------------------------------


@dataclass
class QwenVideoSimulationResult:
    """One simulation output. ms values are per-video unless noted."""

    model_path: str
    system: str
    total_sequence_length: int
    num_inference_steps: int
    per_step_ms: float
    step_breakdown_ms: dict[str, float]  # per-step, per-op
    constants_ms: dict[str, float]  # per-video, one entry per constant op
    total_ms: float
    parallel: QwenVideoParallelConfig = field(default_factory=QwenVideoParallelConfig)
    comm_breakdown_ms: dict[str, float] = field(default_factory=dict)  # per-step, per-collective
    cfg_factor: int = 1
    memory: QwenVideoMemoryBreakdown | None = None
    tracer: perf_trace.PerfTracer | None = None

    def summary_lines(self) -> list[str]:
        par = self.parallel
        lines = [
            f"Qwen-Video simulation  model={self.model_path}  system={self.system}",
            f"  total_seq_len={self.total_sequence_length}  steps={self.num_inference_steps}  "
            f"cfg_factor={self.cfg_factor}",
        ]
        if par.num_gpus > 1 or par.cfg_parallel:
            lines.append(
                f"  parallel: num_gpus={par.num_gpus}  "
                f"fsdp={par.fsdp_degree}  sp={par.sp_degree}  "
                f"cfg_parallel={par.cfg_parallel}  vae_par={par.vae_parallel_degree}"
            )
        if self.memory is not None:
            status = "fits" if self.memory.fits else "OOM"
            lines.append(
                f"  per-rank memory: weights={self.memory.weight_bytes / (1024**3):.1f} GiB  "
                f"activations={self.memory.activation_bytes / (1024**3):.1f} GiB  "
                f"total={self.memory.total_gib:.1f} / {self.memory.capacity_gib:.1f} GiB "
                f"[{status}; margin {self.memory.oom_margin_gib:+.1f} GiB]"
            )
        lines.append(f"  per-step: {self.per_step_ms:.2f} ms")
        for op, ms in self.step_breakdown_ms.items():
            lines.append(f"    {op:<24} {ms:>10.3f} ms/step")
        if any(v > 0 for v in self.comm_breakdown_ms.values()):
            lines.append("  per-step comm:")
            for name, ms in self.comm_breakdown_ms.items():
                if ms > 0:
                    lines.append(f"    {name:<24} {ms:>10.3f} ms/step")
        if any(v > 0 for v in self.constants_ms.values()):
            lines.append("  per-video constants:")
            for name, ms in self.constants_ms.items():
                if ms > 0:
                    lines.append(f"    {name:<24} {ms:>10.3f} ms/video")
        lines.append(
            f"  per-video total: {self.total_ms:.1f} ms  ({self.total_ms / 1000.0:.2f} s)"
        )
        return lines


def simulate(
    model: QwenVideoDiTModel,
    system: str,
    *,
    tracer: perf_trace.PerfTracer | None = None,
) -> QwenVideoSimulationResult:
    """Produce a per-video latency estimate for Qwen-Video on one system.

    When runtime.parallel is non-trivial (num_gpus > 1 or cfg_parallel),
    per-op compute is scaled by the SP work split, per-layer NCCL comm
    costs are added via PerfDatabase empirical lookup, weight / activation
    memory is checked against system capacity.
    """
    db = perf_database.get_database(system, "trtllm", perf_database.SIMULATION_VERSION)
    if db is None:
        raise FileNotFoundError(
            f"no systems/{system}.yaml found in {perf_database.get_systems_paths()}"
        )
    system_spec = db.system_spec
    par = model.runtime.parallel
    work_split = par.work_split

    with perf_trace.trace(tracer, databases=[db]) as active_tracer:
        # Per-op compute. Scale flops by the work split (SP reduces per-rank FLOPs).
        def scaled_latency(op: QwenVideoAnalyticalOp) -> float:
            active_tracer.set_current_op(op.name, type(op).__name__, scale=op.layers)
            if isinstance(op, QwenVideoConstantModule):
                ms = op.latency_ms(system_spec, model.runtime)
                op._emit_analytical_trace(system_spec, model.runtime, ms, 1)
                return ms
            gpu = system_spec["gpu"]
            peak = float(gpu["float16_tc_flops"])
            mem_bw = float(gpu["mem_bw"])
            compute_s = op.flops() / max(1, work_split) / (peak * model.runtime.flop_efficiency)
            mem_s = op.memory_bytes() / max(1, work_split) / (mem_bw * model.runtime.mem_bw_efficiency)
            ms = max(compute_s, mem_s) * 1000.0 * op.layers
            op._emit_analytical_trace(system_spec, model.runtime, ms, work_split)
            return ms

        step_breakdown = {op.name: scaled_latency(op) for op in model.step_ops}

        # Communication ops
        comm_per_layer = _per_layer_comm_ms(
            model.num_layers, model.hidden_size, model.runtime, db
        )
        layers_per_rank = max(1, model.num_layers // 1)  # No PP in current design
        comm_breakdown = {name: ms * layers_per_rank for name, ms in comm_per_layer.items()}

        # Apply FSDP overlap ratio (default 85%)
        if par.fsdp_degree > 1:
            fsdp_non_overlap = 1.0 - model.runtime.fsdp_overlap_ratio
            comm_breakdown["fsdp_all_gather"] *= fsdp_non_overlap

        # Constant ops (VAE encode/decode)
        constants: dict[str, float] = {}
        for op in model.constant_ops:
            active_tracer.set_current_op(op.name, type(op).__name__, scale=op.layers)
            ms = op.latency_ms(system_spec, model.runtime)
            op._emit_analytical_trace(system_spec, model.runtime, ms, 1)
            constants[op.name] = ms

    per_step_compute = sum(step_breakdown.values())
    per_step_comm = sum(comm_breakdown.values())
    per_step_ms = per_step_compute + per_step_comm

    cfg_factor = model.runtime.resolved_cfg_factor()
    dit_ms = per_step_ms * model.runtime.num_inference_steps * cfg_factor
    total_ms = dit_ms + sum(constants.values())

    mem = estimate_memory(
        model.num_layers,
        model.hidden_size,
        model.joint_attention_dim,
        model.audio_in_dim,
        model.runtime,
        system_spec,
    )

    return QwenVideoSimulationResult(
        model_path=model.model_path,
        system=system,
        total_sequence_length=model.runtime.total_sequence_length,
        num_inference_steps=model.runtime.num_inference_steps,
        per_step_ms=per_step_ms,
        step_breakdown_ms=step_breakdown,
        constants_ms=constants,
        total_ms=total_ms,
        parallel=par,
        comm_breakdown_ms=comm_breakdown,
        cfg_factor=cfg_factor,
        memory=mem,
        tracer=active_tracer if len(active_tracer) > 0 else None,
    )


# ---------------------------------------------------------------------------
# Convenience: build a model
# ---------------------------------------------------------------------------


def build_model(
    model_path: str,
    runtime: QwenVideoRuntimeConfig,
) -> QwenVideoDiTModel:
    """Build a QwenVideoDiTModel from model path and runtime config.

    Currently uses hardcoded architecture parameters from Qwen-Video base model.
    Later: load from HF config.json.
    """
    return QwenVideoDiTModel(
        runtime=runtime,
        model_path=model_path,
        num_layers=60,
        num_attention_heads=24,
        attention_head_dim=128,
        in_channels=64,
        out_channels=16,
        joint_attention_dim=3584,
        audio_in_dim=128,
        audio_out_dim=128,
        patch_size=2,
    )
