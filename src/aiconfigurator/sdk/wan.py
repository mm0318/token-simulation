# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""Wan DiT (video diffusion transformer) simulation.

Self-contained module implementing end-to-end latency estimation for
Wan2.x image-to-video / text-to-video models via analytical roofline
cost. Kept isolated from the token-LLM pipeline because Wan's workload
shape (bidirectional 3D attention, iterative denoising, temporal two-
expert MoE) has almost no overlap with autoregressive inference.

Design decisions (discussed with user up-front):
  1. Input resolution (frames/H/W) is supplied at runtime via CLI, not
     hard-coded per-model.
  2. Two-expert MoE is modeled as a step split (32 high-noise + 8 low-
     noise for the 40-step default); each step runs exactly one expert,
     so per-video FLOPs equal the full transformer cost times
     sample_steps regardless of which expert is active.
  3. DiT backbone only. VAE encode/decode, T5 text encoder, CLIP image
     encoder are recorded as pre-computed constants (WanConstantModule)
     so A5 can later replace them with measured numbers without changing
     the op topology.
  4. Cost uses an analytical roofline (peak TFLOPS + memory bandwidth,
     one efficiency scalar per op class). Real kernel CSVs are a later
     milestone (A5) that will plug into the same WanAnalyticalOp API.
  5. No generator / deployment templates — simulation only.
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
class WanParallelConfig:
    """Multi-GPU parallelization spec for Wan DiT inference.

    Wan2.x production deployments commonly mix several strategies:
      - FSDP (ZeRO-3): shard weights across ``fsdp_degree`` GPUs; each
        layer triggers a weight all-gather before the forward pass.
      - Ulysses sequence parallel: split the N patch tokens across
        ``sp_degree`` GPUs inside self-attention, with two all-to-all
        collectives per attention layer swapping the sharded axis from
        sequence to heads.
      - Tensor parallel: split the hidden dim across ``tp_degree`` GPUs,
        with one all-reduce per attention block and per FFN.
      - Pipeline parallel: split the ``num_layers`` layers across
        ``pp_degree`` stages, with (pp_degree - 1) P2P activation sends
        per step.
      - CFG parallel: Wan's classifier-free-guidance runs two forwards
        (conditional + unconditional) per step. Setting ``cfg_parallel``
        splits those across two equal GPU groups, effectively halving
        per-step latency at the cost of doubling ``num_gpus``.

    ``num_gpus`` must equal ``fsdp * sp * tp * pp * (2 if cfg_parallel)``.
    The four degrees are composable: e.g. 8 GPUs with ``fsdp=2, sp=4``
    shards weights across 2 ranks and sequence across 4 ranks.
    """

    num_gpus: int = 1
    fsdp_degree: int = 1
    sp_degree: int = 1  # Ulysses sequence parallel
    tp_degree: int = 1
    pp_degree: int = 1
    cfg_parallel: bool = False
    # Number of Wan2.2 experts kept resident on each rank. Default = all.
    # Setting to 1 models a swap-on-boundary scheme (lower memory, higher
    # stall cost — stall not modeled here, document as a limitation).
    num_experts_resident: int | None = None

    def __post_init__(self) -> None:
        for name, val in (
            ("fsdp_degree", self.fsdp_degree),
            ("sp_degree", self.sp_degree),
            ("tp_degree", self.tp_degree),
            ("pp_degree", self.pp_degree),
        ):
            if val < 1:
                raise ValueError(f"{name} must be >= 1, got {val}")
        degrees_product = self.fsdp_degree * self.sp_degree * self.tp_degree * self.pp_degree
        effective = degrees_product * (2 if self.cfg_parallel else 1)
        if effective != self.num_gpus:
            raise ValueError(
                f"num_gpus ({self.num_gpus}) must equal fsdp ({self.fsdp_degree}) * "
                f"sp ({self.sp_degree}) * tp ({self.tp_degree}) * pp ({self.pp_degree})"
                f"{' * 2 for cfg_parallel' if self.cfg_parallel else ''} "
                f"= {effective}."
            )

    @property
    def work_split(self) -> int:
        """Factor by which per-op FLOPs are split across ranks.

        TP and Ulysses SP both split per-op work (along hidden dim and
        sequence dim respectively). FSDP and PP do not reduce per-op
        work — FSDP replicates computation after gathering weights, PP
        splits across layers not within a layer.
        """
        return self.tp_degree * self.sp_degree


# ---------------------------------------------------------------------------
# Runtime / workload configuration
# ---------------------------------------------------------------------------


@dataclass
class WanRuntimeConfig:
    """Per-video workload spec for Wan simulation.

    The config tells the simulator how large a single video generation is
    (frames x height x width), how many denoising iterations to run, and
    how the two experts split the schedule. Defaults reflect the Wan2.2
    canonical workload (81 frames, 40 steps split 32+8).
    """

    frames: int
    height: int
    width: int
    sample_steps: int | None = None  # None -> fall back to WanDitConfig.sample_steps
    step_split_high_low: tuple[int, int] | None = None  # None -> fall back to WanDitConfig default
    batch_size: int = 1
    # CFG multiplier: Wan uses classifier-free guidance (sample_guide_scale > 0)
    # so each denoising step runs 2 forward passes (conditional + null). Set to
    # 1 to skip modeling CFG (useful for ablations / matching published
    # non-CFG numbers). cfg_parallel overrides this to 1 when enabled.
    cfg_factor: int = 1
    # Roofline efficiency in [0, 1]. 0.5 is a reasonable BF16 starting point;
    # A5 should replace with per-op measured values.
    flop_efficiency: float = 0.5
    mem_bw_efficiency: float = 0.8
    # Constant modules (VAE/T5/CLIP): pre-computed single-video latency in ms.
    # Zero means "ignore this stage"; A5 replaces with measurements.
    vae_encode_ms: float = 0.0
    vae_decode_ms: float = 0.0
    text_encoder_ms: float = 0.0
    image_encoder_ms: float = 0.0
    # Parallel strategy (default: single GPU).
    parallel: WanParallelConfig = field(default_factory=WanParallelConfig)

    def patch_token_count(self, dit: common.WanDitConfig) -> int:
        """Return the spatial-temporal token count fed into the DiT backbone.

        VAE latents are (frames/vt, H/vh, W/vw); patchify then divides by
        (pt, ph, pw). The result is the sequence length for the 3D
        self-attention op and the row-count for every per-layer GEMM.
        """
        vt, vh, vw = dit.vae_stride
        pt, ph, pw = dit.patch_size
        t_tokens = max(1, self.frames // vt // pt)
        h_tokens = max(1, self.height // vh // ph)
        w_tokens = max(1, self.width // vw // pw)
        return t_tokens * h_tokens * w_tokens

    def resolved_sample_steps(self, dit: common.WanDitConfig) -> int:
        if self.sample_steps is not None:
            return self.sample_steps
        if dit.sample_steps > 0:
            return dit.sample_steps
        raise ValueError("sample_steps is unspecified in both WanRuntimeConfig and WanDitConfig.")

    def resolved_step_split(self, dit: common.WanDitConfig) -> tuple[int, int]:
        if self.step_split_high_low is not None:
            return self.step_split_high_low
        return dit.step_split_high_low

    def resolved_cfg_factor(self) -> int:
        """CFG factor after accounting for cfg_parallel."""
        return 1 if self.parallel.cfg_parallel else self.cfg_factor


# ---------------------------------------------------------------------------
# System spec loader (lightweight: only peak FLOPS + mem bandwidth)
# ---------------------------------------------------------------------------


def _load_system_spec(system: str) -> dict[str, Any]:
    """Load a systems/<name>.yaml just for the roofline constants.

    The full PerfDatabase machinery requires a backend/version data dir
    that Wan simulation doesn't use; reading the YAML directly avoids
    dragging in the CSV loaders.
    """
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
class WanAnalyticalOp:
    """Abstract base: a single op's FLOPs + memory traffic + layer count.

    latency_ms() combines them via a roofline model using the per-op
    efficiencies carried on WanRuntimeConfig. Subclasses fill in the
    shape-dependent flops() and memory_bytes() computations; layers ties
    the per-layer cost into the per-step aggregate.

    Precision: assumes BF16 weights/activations (2 bytes) which matches
    the reference Wan implementation. Quantized variants are a later
    extension.
    """

    name: str
    layers: int = 1

    def flops(self) -> float:
        raise NotImplementedError

    def memory_bytes(self) -> float:
        raise NotImplementedError

    def _trace_inputs(self) -> dict[str, Any]:
        """Per-subclass trace metadata. Override to provide op-specific fields."""
        return {"name": self.name, "layers": self.layers}

    def _emit_analytical_trace(
        self,
        system_spec: dict[str, Any],
        runtime: WanRuntimeConfig,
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
        # Emit per-layer final_ms (op_scale set by set_current_op handles
        # the layer multiplier, matching the LLM backend convention).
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

    def latency_ms(self, system_spec: dict[str, Any], runtime: WanRuntimeConfig) -> float:
        gpu = system_spec["gpu"]
        peak_flops = float(gpu["float16_tc_flops"])
        mem_bw = float(gpu["mem_bw"])
        compute_s = self.flops() / (peak_flops * runtime.flop_efficiency)
        mem_s = self.memory_bytes() / (mem_bw * runtime.mem_bw_efficiency)
        # Roofline: actual kernel is bounded by whichever is larger.
        return max(compute_s, mem_s) * 1000.0 * self.layers


@dataclass
class WanSelfAttn3D(WanAnalyticalOp):
    """Bidirectional 3D self-attention over patch tokens.

    FLOPs = QKV projection (3 N d^2) + non-causal attention (2 N^2 d)
          + output projection (N d^2)
    Memory reads: Q/K/V/O activation tensors + weight matrices.
    """

    num_tokens: int = 0
    hidden_size: int = 0
    num_heads: int = 0

    def _trace_inputs(self) -> dict[str, Any]:
        return {"num_tokens": self.num_tokens, "hidden_size": self.hidden_size,
                "num_heads": self.num_heads, "layers": self.layers}

    def flops(self) -> float:
        n = self.num_tokens
        d = self.hidden_size
        qkv_out_gemm = 4 * n * d * d  # Q,K,V,O projections
        attn_compute = 2 * n * n * d  # scores + out, non-causal (no 0.5 factor)
        return 2.0 * (qkv_out_gemm + attn_compute)  # 2 = MAC -> FLOP

    def memory_bytes(self) -> float:
        n, d = self.num_tokens, self.hidden_size
        # activations: Q,K,V,O (4) + scores (N*N) — scores often recomputed,
        # but bf16 activations dominate the weights at large N.
        act_bytes = 2 * (4 * n * d + n * n)
        weight_bytes = 2 * (4 * d * d)  # 4 projection weights
        return act_bytes + weight_bytes


@dataclass
class WanCrossAttn(WanAnalyticalOp):
    """Cross-attention from patch tokens to an external embedding sequence.

    Used for both text (kv_len=text_len, kv_dim=text_dim) and image
    (kv_len=image_len, kv_dim=added_kv_proj_dim for Wan I2V) conditioning.
    The Q projection reads hidden_size, the KV projection maps kv_dim to
    hidden_size; the attention itself has sequence N on the query side
    and kv_len on the key/value side.
    """

    num_tokens: int = 0
    hidden_size: int = 0
    kv_len: int = 0
    kv_dim: int = 0

    def _trace_inputs(self) -> dict[str, Any]:
        return {"num_tokens": self.num_tokens, "hidden_size": self.hidden_size,
                "kv_len": self.kv_len, "kv_dim": self.kv_dim, "layers": self.layers}

    def flops(self) -> float:
        n, d, l, c = self.num_tokens, self.hidden_size, self.kv_len, self.kv_dim
        q_proj = n * d * d
        kv_proj = 2 * l * c * d  # K, V from kv_dim -> hidden_size
        attn = 2 * n * l * d  # scores (N,L,d) + out (N,L,d)
        o_proj = n * d * d
        return 2.0 * (q_proj + kv_proj + attn + o_proj)

    def memory_bytes(self) -> float:
        n, d, l, c = self.num_tokens, self.hidden_size, self.kv_len, self.kv_dim
        act_bytes = 2 * (2 * n * d + 2 * l * d + n * l)  # Q, O, K, V, scores
        weight_bytes = 2 * (2 * d * d + 2 * c * d)  # Q/O + K/V projections
        return act_bytes + weight_bytes


@dataclass
class WanFFN(WanAnalyticalOp):
    """Feed-forward block.

    Wan uses a standard GEGLU-like FFN with gate + up + down projections:
    FLOPs ~= 3 * N * hidden * ffn (three MatMuls of shape (N, ffn, hidden)).
    """

    num_tokens: int = 0
    hidden_size: int = 0
    ffn_dim: int = 0

    def _trace_inputs(self) -> dict[str, Any]:
        return {"num_tokens": self.num_tokens, "hidden_size": self.hidden_size,
                "ffn_dim": self.ffn_dim, "layers": self.layers}

    def flops(self) -> float:
        n, d, f = self.num_tokens, self.hidden_size, self.ffn_dim
        return 2.0 * (3 * n * d * f)

    def memory_bytes(self) -> float:
        n, d, f = self.num_tokens, self.hidden_size, self.ffn_dim
        act_bytes = 2 * (n * d + 2 * n * f)
        weight_bytes = 2 * (3 * d * f)
        return act_bytes + weight_bytes


@dataclass
class WanNorms(WanAnalyticalOp):
    """Bundled per-layer normalization + residual adds.

    Memory-bound. Two norms + residuals per block (pre-attn, pre-ffn).
    """

    num_tokens: int = 0
    hidden_size: int = 0

    def _trace_inputs(self) -> dict[str, Any]:
        return {"num_tokens": self.num_tokens, "hidden_size": self.hidden_size,
                "layers": self.layers}

    def flops(self) -> float:
        return 2.0 * (4 * self.num_tokens * self.hidden_size)  # ~4 madds per element

    def memory_bytes(self) -> float:
        return 2 * (6 * self.num_tokens * self.hidden_size)  # read+write 3 times


@dataclass
class WanConstantModule(WanAnalyticalOp):
    """Pre-computed latency (VAE / T5 / CLIP). ms is absolute for one video."""

    ms: float = 0.0

    def _trace_inputs(self) -> dict[str, Any]:
        return {"name": self.name, "ms": self.ms, "layers": self.layers}

    def flops(self) -> float:
        return 0.0

    def memory_bytes(self) -> float:
        return 0.0

    def latency_ms(self, system_spec: dict[str, Any], runtime: WanRuntimeConfig) -> float:
        return self.ms * self.layers


# ---------------------------------------------------------------------------
# Model: assembles the op list for one DiT forward pass
# ---------------------------------------------------------------------------


@dataclass
class WanDitModel:
    """Assembles the per-step op list and exposes the per-video aggregate.

    The model is constructed from a WanDitConfig (architecture) plus a
    WanRuntimeConfig (workload). A "DiT forward pass" covers one full
    denoising step; the simulator multiplies the step cost by
    sample_steps and adds the VAE/T5/CLIP constants once per video.
    """

    dit: common.WanDitConfig
    runtime: WanRuntimeConfig
    model_path: str = ""

    step_ops: list[WanAnalyticalOp] = field(default_factory=list)
    constant_ops: list[WanAnalyticalOp] = field(default_factory=list)
    patch_tokens: int = 0

    def __post_init__(self) -> None:
        n_tokens = self.runtime.patch_token_count(self.dit)
        self.patch_tokens = n_tokens
        d = self.dit.num_attention_heads * self.dit.attention_head_dim

        step_ops: list[WanAnalyticalOp] = [
            WanNorms(
                name="norms_and_residuals",
                layers=self.dit.num_layers,
                num_tokens=n_tokens,
                hidden_size=d,
            ),
            WanSelfAttn3D(
                name="self_attn_3d",
                layers=self.dit.num_layers,
                num_tokens=n_tokens,
                hidden_size=d,
                num_heads=self.dit.num_attention_heads,
            ),
            WanCrossAttn(
                name="cross_attn_text",
                layers=self.dit.num_layers,
                num_tokens=n_tokens,
                hidden_size=d,
                kv_len=512,  # UMT5-XXL text_len default
                kv_dim=self.dit.text_dim,
            ),
            WanFFN(
                name="ffn",
                layers=self.dit.num_layers,
                num_tokens=n_tokens,
                hidden_size=d,
                ffn_dim=self.dit.ffn_dim,
            ),
        ]

        if self.dit.image_dim is not None and self.dit.added_kv_proj_dim is not None:
            # I2V: additional per-layer cross-attention over CLIP image tokens.
            # Wan2.2 I2V uses a 257-token CLIP-H grid (1 CLS + 16x16 patches).
            step_ops.insert(
                3,
                WanCrossAttn(
                    name="cross_attn_image",
                    layers=self.dit.num_layers,
                    num_tokens=n_tokens,
                    hidden_size=d,
                    kv_len=257,
                    kv_dim=self.dit.added_kv_proj_dim,
                ),
            )

        self.step_ops = step_ops
        self.constant_ops = [
            WanConstantModule(name="vae_encode", ms=self.runtime.vae_encode_ms),
            WanConstantModule(name="text_encoder", ms=self.runtime.text_encoder_ms),
            WanConstantModule(name="image_encoder", ms=self.runtime.image_encoder_ms),
            WanConstantModule(name="vae_decode", ms=self.runtime.vae_decode_ms),
        ]


# ---------------------------------------------------------------------------
# Simulator: roofline per op, aggregate to per-step / per-video latency
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# Memory model: weights, cross-attn KV cache, activations
# ---------------------------------------------------------------------------


def _per_layer_weight_elements(dit: common.WanDitConfig) -> int:
    """Parameter count for one DiT transformer layer (single expert).

    Covers: self-attn (QKV+O), cross-attn-text (Q+O+K+V), cross-attn-image
    (Q+O+K+V; I2V only), FFN (3 SwiGLU gates). Approximate; bias terms
    and layer norms are negligible at Wan's dimensions.
    """
    d = dit.num_attention_heads * dit.attention_head_dim
    self_attn = 4 * d * d
    cross_text = 2 * d * d + 2 * dit.text_dim * d
    cross_image = 0
    if dit.image_dim is not None and dit.added_kv_proj_dim is not None:
        cross_image = 2 * d * d + 2 * dit.added_kv_proj_dim * d
    ffn = 3 * d * dit.ffn_dim
    return self_attn + cross_text + cross_image + ffn


def _total_weight_elements(dit: common.WanDitConfig, num_experts_resident: int) -> int:
    """Total DiT weight parameters resident on all ranks combined."""
    per_layer = _per_layer_weight_elements(dit)
    per_expert = per_layer * dit.num_layers
    return per_expert * max(1, num_experts_resident)


@dataclass
class WanMemoryBreakdown:
    """Per-rank memory usage estimate (bytes, plus GiB for display)."""

    weight_bytes: int
    kv_cache_bytes: int
    activation_bytes: int
    total_bytes: int
    total_gib: float
    capacity_bytes: int
    capacity_gib: float
    fits: bool
    oom_margin_gib: float  # capacity - total, negative means OOM


def estimate_memory(
    dit: common.WanDitConfig,
    runtime: WanRuntimeConfig,
    system_spec: dict[str, Any],
) -> WanMemoryBreakdown:
    """Estimate per-rank VRAM use under the current parallel config.

    Modeled components (all bf16 = 2 bytes/element):
      - Weights: sharded by fsdp_degree; TP shards attention/FFN matrices,
        so in the per-rank view we also divide by tp_degree. PP keeps a
        full layer stack per pipeline stage; each stage holds
        num_layers/pp_degree layers.
      - Cross-attn KV cache: text+image K/V computed once, cached across
        sample_steps; per-layer, sharded by pp_degree (stage holds only
        its layers) but NOT by tp/sp/fsdp (each rank in a stage holds a
        full copy of its stage's KV cache for the cross keys/values).
      - Activations: (N, hidden) tensors for residual stream, split by
        sp_degree (sequence shard) and tp_degree (hidden shard).

    VAE/T5/CLIP memory is not included (they run on separate modules at
    different times and VRAM rarely limits them at Wan scale).
    """
    par = runtime.parallel
    n_tokens = runtime.patch_token_count(dit)
    d = dit.num_attention_heads * dit.attention_head_dim
    num_experts = par.num_experts_resident if par.num_experts_resident is not None else dit.num_experts

    # Weight bytes: shard factor = fsdp * tp. PP splits layer-count,
    # which also reduces per-rank weight share.
    total_weight_elems = _total_weight_elements(dit, num_experts)
    weight_shard = par.fsdp_degree * par.tp_degree * par.pp_degree
    weight_bytes = total_weight_elems * 2 // max(1, weight_shard)

    # KV cache bytes: cross-attn text (512 tokens) + image (257 tokens,
    # I2V only). Per layer, one K + one V tensor of (kv_len, d) bf16.
    layers_per_rank = max(1, dit.num_layers // par.pp_degree)
    kv_cache_elems = layers_per_rank * 2 * 512 * d  # text K + V
    if dit.image_dim is not None and dit.added_kv_proj_dim is not None:
        kv_cache_elems += layers_per_rank * 2 * 257 * d
    kv_cache_bytes = kv_cache_elems * 2

    # Activation: residual stream (N, d) bf16, shard by sp_degree and tp_degree.
    n_shard = max(1, n_tokens // par.sp_degree)
    d_shard = max(1, d // par.tp_degree)
    activation_bytes = n_shard * d_shard * 2 * 4  # 4x for Q/K/V/O-like staging

    total_bytes = weight_bytes + kv_cache_bytes + activation_bytes
    capacity = int(system_spec["gpu"]["mem_capacity"])
    return WanMemoryBreakdown(
        weight_bytes=weight_bytes,
        kv_cache_bytes=kv_cache_bytes,
        activation_bytes=activation_bytes,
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
    dit: common.WanDitConfig,
    runtime: WanRuntimeConfig,
    db: perf_database.PerfDatabase,
) -> dict[str, float]:
    """Per-layer, per-forward-pass communication ms, broken out by op.

    Returns a dict keyed by strategy name. Values are zero when the
    corresponding degree is 1. Uses query_nccl in EMPIRICAL mode to pick
    up topology-aware bandwidth scaling from PerfDatabase.
    """
    par = runtime.parallel
    n_tokens = runtime.patch_token_count(dit)
    d = dit.num_attention_heads * dit.attention_head_dim
    mode = common.DatabaseMode.EMPIRICAL
    dtype = common.CommQuantMode.half

    comm: dict[str, float] = {
        "tp_all_reduce": 0.0,
        "sp_alltoall": 0.0,
        "fsdp_all_gather": 0.0,
    }

    if par.tp_degree > 1:
        # One all-reduce per output-projection: self-attn + FFN (always),
        # plus one per cross-attn op present on this layer.
        num_ar = 2  # self-attn + FFN
        if dit.image_dim is not None and dit.added_kv_proj_dim is not None:
            num_ar += 2  # text + image cross-attn
        else:
            num_ar += 1  # text only
        msg_elems = n_tokens * d
        ar_ms = float(db.query_nccl(dtype, par.tp_degree, "all_reduce", msg_elems, database_mode=mode))
        comm["tp_all_reduce"] = ar_ms * num_ar

    if par.sp_degree > 1:
        # Ulysses: 2 all-to-all per self-attn layer (pre- and post-attention).
        # Message size per GPU is N * d / sp_degree elements.
        msg_elems = max(1, n_tokens * d // par.sp_degree)
        aa_ms = float(db.query_nccl(dtype, par.sp_degree, "alltoall", msg_elems, database_mode=mode))
        comm["sp_alltoall"] = aa_ms * 2

    if par.fsdp_degree > 1:
        # FSDP inference: each layer's weights are all-gathered from their
        # fsdp_degree shards before the forward. Message size per layer in
        # elements (post-TP sharding): per_layer_params / tp_degree.
        per_layer_params = _per_layer_weight_elements(dit) // max(1, par.tp_degree)
        ag_ms = float(db.query_nccl(dtype, par.fsdp_degree, "all_gather", per_layer_params, database_mode=mode))
        comm["fsdp_all_gather"] = ag_ms

    return comm


def _pp_boundary_ms(
    dit: common.WanDitConfig,
    runtime: WanRuntimeConfig,
    db: perf_database.PerfDatabase,
) -> float:
    """Per-step P2P activation-handoff cost across pipeline stages.

    Modeled as (pp_degree - 1) point-to-point sends of the full residual
    stream (N, d) bf16. Uses topology "pair" bandwidth via query_p2p.
    """
    par = runtime.parallel
    if par.pp_degree <= 1:
        return 0.0
    n_tokens = runtime.patch_token_count(dit)
    d = dit.num_attention_heads * dit.attention_head_dim
    act_bytes = n_tokens * d * 2
    # p2p_bw from system spec; treat each boundary as a paired transfer.
    intra_bw = float(db.system_spec["node"]["intra_node_bw"])
    p2p_ms_per_boundary = act_bytes / intra_bw * 1000.0
    return p2p_ms_per_boundary * (par.pp_degree - 1)


# ---------------------------------------------------------------------------
# Simulator: roofline per op, aggregate to per-step / per-video latency
# ---------------------------------------------------------------------------


@dataclass
class WanSimulationResult:
    """One simulation output. ms values are per-video unless noted."""

    model_path: str
    system: str
    patch_tokens: int
    sample_steps: int
    step_split_high_low: tuple[int, int]
    per_step_ms: float
    step_breakdown_ms: dict[str, float]  # per-step, per-op
    constants_ms: dict[str, float]  # per-video, one entry per constant op
    total_ms: float
    # New multi-GPU fields (defaults preserve single-GPU output format).
    parallel: WanParallelConfig = field(default_factory=WanParallelConfig)
    comm_breakdown_ms: dict[str, float] = field(default_factory=dict)  # per-step, per-collective
    pp_boundary_ms: float = 0.0  # per-step
    cfg_factor: int = 1
    memory: WanMemoryBreakdown | None = None
    tracer: perf_trace.PerfTracer | None = None

    def summary_lines(self) -> list[str]:
        par = self.parallel
        lines = [
            f"Wan simulation  model={self.model_path}  system={self.system}",
            f"  patch_tokens={self.patch_tokens}  sample_steps={self.sample_steps}  "
            f"split(high/low)={self.step_split_high_low}  cfg_factor={self.cfg_factor}",
        ]
        if par.num_gpus > 1 or par.cfg_parallel:
            lines.append(
                f"  parallel: num_gpus={par.num_gpus}  "
                f"fsdp={par.fsdp_degree}  sp={par.sp_degree}  "
                f"tp={par.tp_degree}  pp={par.pp_degree}  "
                f"cfg_parallel={par.cfg_parallel}"
            )
        if self.memory is not None:
            status = "fits" if self.memory.fits else "OOM"
            lines.append(
                f"  per-rank memory: weights={self.memory.weight_bytes / (1024**3):.1f} GiB  "
                f"kv_cache={self.memory.kv_cache_bytes / (1024**3):.2f} GiB  "
                f"total={self.memory.total_gib:.1f} / {self.memory.capacity_gib:.1f} GiB "
                f"[{status}; margin {self.memory.oom_margin_gib:+.1f} GiB]"
            )
        lines.append(f"  per-step: {self.per_step_ms:.2f} ms")
        for op, ms in self.step_breakdown_ms.items():
            lines.append(f"    {op:<24} {ms:>10.3f} ms/step")
        if any(v > 0 for v in self.comm_breakdown_ms.values()) or self.pp_boundary_ms > 0:
            lines.append("  per-step comm:")
            for name, ms in self.comm_breakdown_ms.items():
                if ms > 0:
                    lines.append(f"    {name:<24} {ms:>10.3f} ms/step")
            if self.pp_boundary_ms > 0:
                lines.append(f"    {'pp_p2p':<24} {self.pp_boundary_ms:>10.3f} ms/step")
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
    model: WanDitModel,
    system: str,
    *,
    tracer: perf_trace.PerfTracer | None = None,
) -> WanSimulationResult:
    """Produce a per-video latency estimate for a Wan DiT model on one system.

    When runtime.parallel is non-trivial (num_gpus > 1 or cfg_parallel),
    per-op compute is scaled by the TP * SP work split, per-layer NCCL
    comm costs are added via PerfDatabase empirical lookup, weight /
    activation / KV memory is checked against system capacity, and the
    per-step total is multiplied by cfg_factor and divided by pp_degree
    (layer-count split). For single-GPU runs (the default) the result
    matches the original A1-A6 roofline exactly.

    When *tracer* is provided (or one is active on the thread-local stack),
    each analytical op and communication op emits a TraceEntry for
    downstream breakdown analysis.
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
        # Per-op compute. Scale flops by the work split (TP+SP reduce per-rank
        # FLOPs); bytes stay the same (each rank reads its shard but weights
        # touched = total / work_split). Memory-bound ops are bounded by the
        # sharded bytes.
        def scaled_latency(op: WanAnalyticalOp) -> float:
            active_tracer.set_current_op(op.name, type(op).__name__, scale=op.layers)
            if isinstance(op, WanConstantModule):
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

        # Communication ops — query_nccl auto-emits traces when tracer is active.
        comm_per_layer = _per_layer_comm_ms(model.dit, model.runtime, db)
        layers_per_rank = max(1, model.dit.num_layers // max(1, par.pp_degree))
        comm_breakdown = {name: ms * layers_per_rank for name, ms in comm_per_layer.items()}

        # PP boundary — manually computed P2P, emit trace explicitly.
        pp_ms = _pp_boundary_ms(model.dit, model.runtime, db)
        if pp_ms > 0:
            active_tracer.set_current_op("pp_boundary", "PPBoundary", scale=1.0)
            n_tokens = model.runtime.patch_token_count(model.dit)
            d = model.dit.num_attention_heads * model.dit.attention_head_dim
            act_bytes = n_tokens * d * 2
            intra_bw = float(system_spec["node"]["intra_node_bw"])
            active_tracer.record(
                query_fn="analytical_pp_boundary",
                mode="ANALYTICAL",
                inputs={"pp_degree": par.pp_degree, "act_bytes": act_bytes,
                        "num_boundaries": par.pp_degree - 1},
                hw={"intra_node_bw": intra_bw},
                formula={"pp_ms": "act_bytes / intra_bw * 1000 * (pp_degree - 1)"},
                intermediates={"per_boundary_ms": act_bytes / intra_bw * 1000.0},
                final_ms=pp_ms,
            )

        # Constant ops (VAE, T5, CLIP).
        constants: dict[str, float] = {}
        for op in model.constant_ops:
            active_tracer.set_current_op(op.name, type(op).__name__, scale=op.layers)
            ms = op.latency_ms(system_spec, model.runtime)
            op._emit_analytical_trace(system_spec, model.runtime, ms, 1)
            constants[op.name] = ms

    per_step_compute = sum(step_breakdown.values())
    per_step_comm = sum(comm_breakdown.values()) + pp_ms
    per_step_ms = per_step_compute + per_step_comm

    cfg_factor = model.runtime.resolved_cfg_factor()
    sample_steps = model.runtime.resolved_sample_steps(model.dit)
    dit_ms = per_step_ms * sample_steps * cfg_factor
    total_ms = dit_ms + sum(constants.values())

    mem = estimate_memory(model.dit, model.runtime, system_spec)

    return WanSimulationResult(
        model_path=model.model_path,
        system=system,
        patch_tokens=model.patch_tokens,
        sample_steps=sample_steps,
        step_split_high_low=model.runtime.resolved_step_split(model.dit),
        per_step_ms=per_step_ms,
        step_breakdown_ms=step_breakdown,
        constants_ms=constants,
        total_ms=total_ms,
        parallel=par,
        comm_breakdown_ms=comm_breakdown,
        pp_boundary_ms=pp_ms,
        cfg_factor=cfg_factor,
        memory=mem,
        tracer=active_tracer if len(active_tracer) > 0 else None,
    )


# ---------------------------------------------------------------------------
# Strategy sweep: enumerate valid configs under a GPU budget and pick winners
# ---------------------------------------------------------------------------


def _enumerate_parallel_configs(
    num_gpus: int,
    cfg_parallel_allowed: bool = True,
) -> list[WanParallelConfig]:
    """Enumerate parallel configs whose degrees multiply to num_gpus.

    Covers pure strategies and all 2-way / 3-way composite splits.
    Filtering to feasible configs (memory fit) is the caller's job.
    """
    configs: list[WanParallelConfig] = []
    # Enumerate factor tuples (fsdp, sp, tp, pp) multiplying to target.
    cfg_options = [False, True] if cfg_parallel_allowed else [False]
    for cfg_par in cfg_options:
        target = num_gpus // 2 if cfg_par else num_gpus
        if cfg_par and num_gpus % 2 != 0:
            continue
        for fsdp in _factors(target):
            rem1 = target // fsdp
            for sp in _factors(rem1):
                rem2 = rem1 // sp
                for tp in _factors(rem2):
                    pp = rem2 // tp
                    if pp < 1:
                        continue
                    configs.append(
                        WanParallelConfig(
                            num_gpus=num_gpus,
                            fsdp_degree=fsdp,
                            sp_degree=sp,
                            tp_degree=tp,
                            pp_degree=pp,
                            cfg_parallel=cfg_par,
                        )
                    )
    # Deduplicate (some mixes produce identical configs across paths).
    seen = set()
    unique = []
    for c in configs:
        key = (c.fsdp_degree, c.sp_degree, c.tp_degree, c.pp_degree, c.cfg_parallel)
        if key not in seen:
            seen.add(key)
            unique.append(c)
    return unique


def _factors(n: int) -> list[int]:
    return [i for i in range(1, n + 1) if n % i == 0]


def sweep_strategies(
    model_path: str,
    system: str,
    frames: int,
    height: int,
    width: int,
    num_gpus: int,
    *,
    sample_steps: int | None = None,
    cfg_factor: int = 1,
    cfg_parallel_allowed: bool = True,
    flop_efficiency: float = 0.5,
    mem_bw_efficiency: float = 0.8,
    vae_encode_ms: float = 0.0,
    vae_decode_ms: float = 0.0,
    text_encoder_ms: float = 0.0,
    image_encoder_ms: float = 0.0,
) -> list[WanSimulationResult]:
    """Run simulate() for every valid parallel config at the given GPU count.

    Returns results sorted ascending by total_ms, with OOM configs filtered
    out. The first entry is the fastest feasible strategy for this workload.
    """
    results: list[WanSimulationResult] = []
    for par in _enumerate_parallel_configs(num_gpus, cfg_parallel_allowed):
        # num_layers must be divisible by pp_degree for a clean split.
        # (Wan2.2 is 40 layers, so valid pp_degree values are divisors of 40.)
        runtime = WanRuntimeConfig(
            frames=frames,
            height=height,
            width=width,
            sample_steps=sample_steps,
            cfg_factor=cfg_factor,
            flop_efficiency=flop_efficiency,
            mem_bw_efficiency=mem_bw_efficiency,
            vae_encode_ms=vae_encode_ms,
            vae_decode_ms=vae_decode_ms,
            text_encoder_ms=text_encoder_ms,
            image_encoder_ms=image_encoder_ms,
            parallel=par,
        )
        model = build_model(model_path, runtime)
        if par.pp_degree > 1 and model.dit.num_layers % par.pp_degree != 0:
            continue
        result = simulate(model, system)
        if result.memory is not None and not result.memory.fits:
            continue
        results.append(result)
    results.sort(key=lambda r: r.total_ms)
    return results


# ---------------------------------------------------------------------------
# Convenience: build a model from a model_path
# ---------------------------------------------------------------------------


def build_model(model_path: str, runtime: WanRuntimeConfig) -> WanDitModel:
    """Load the cached Wan config and build a WanDitModel.

    Routes through get_model_config_from_model_path() so the same
    Diffusers-schema JSON that's shipped in model_configs/ drives the
    simulator. Fails with a clear message if the model is not a WAN_DIT
    family.
    """
    from aiconfigurator.sdk.utils import get_model_config_from_model_path

    info = get_model_config_from_model_path(model_path)
    arch = info["architecture"]
    family = common.ARCHITECTURE_TO_MODEL_FAMILY.get(arch)
    if family != "WAN_DIT":
        raise ValueError(
            f"simulate_wan expects a WAN_DIT-family model, got architecture={arch} "
            f"(family={family}). Use the LLM simulation path for causal-LM models."
        )
    extra = info["extra_params"]
    if not isinstance(extra, common.WanDitConfig):
        raise TypeError(f"expected WanDitConfig in extra_params, got {type(extra).__name__}")
    return WanDitModel(dit=extra, runtime=runtime, model_path=model_path)
