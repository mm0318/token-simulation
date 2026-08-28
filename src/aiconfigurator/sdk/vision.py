# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""Vision-tower simulation for VL-style multimodal models (e.g. Qwen3-VL).

Models the Vision Transformer (ViT) encoder + patch merger that sits in
front of the LLM in a VL model. The LLM side continues to flow through
the existing token-LLM simulator via ``cli_estimate()``; this module is
the preamble cost added to TTFT.

Design mirrors ``sdk/wan.py`` but is intentionally standalone (no import
from wan.py) so both domains stay independent:

  - Analytical roofline cost per op (peak TFLOPS + memory bandwidth,
    per-op efficiency scalars).
  - Multi-GPU via ``VisionParallelConfig`` with TP + FSDP degrees; SP
    and PP are deliberately not modeled — ViT patch counts for typical
    images (≤ 4K tokens) make SP communication dominate, and 27-layer
    ViT towers don't benefit from PP at the 8-GPU scale we target.
  - Communication costs via ``PerfDatabase.query_nccl`` in EMPIRICAL
    mode, same path as Wan, to pick up topology-aware scaling.
  - Memory estimate (weights, activations) vs system mem_capacity.

The module is designed so that an A5-style collector (real measured
kernel CSVs) can later plug into ``VisionAnalyticalOp.latency_ms`` by
swapping in a PerfDatabase-backed lookup without changing the model
topology.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from typing import Any

from aiconfigurator.sdk import common, perf_database, perf_trace

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Parallel configuration (TP + FSDP only)
# ---------------------------------------------------------------------------


@dataclass
class VisionParallelConfig:
    """Multi-GPU spec for the vision tower.

    Supported strategies:
      - TP: split ViT hidden dim across ``tp_degree`` GPUs; 1 all-reduce
        after self-attn output projection + 1 after the FFN down
        projection per layer.
      - FSDP: shard ViT weights across ``fsdp_degree`` GPUs; per-layer
        all-gather of the layer's weight shard before the forward pass.

    ``num_gpus == tp_degree * fsdp_degree``. Skip SP / PP — see module
    docstring for rationale.
    """

    num_gpus: int = 1
    tp_degree: int = 1
    fsdp_degree: int = 1

    def __post_init__(self) -> None:
        for name, val in (("tp_degree", self.tp_degree), ("fsdp_degree", self.fsdp_degree)):
            if val < 1:
                raise ValueError(f"{name} must be >= 1, got {val}")
        product = self.tp_degree * self.fsdp_degree
        if product != self.num_gpus:
            raise ValueError(
                f"num_gpus ({self.num_gpus}) must equal tp ({self.tp_degree}) * "
                f"fsdp ({self.fsdp_degree}) = {product}."
            )


# ---------------------------------------------------------------------------
# Runtime / workload configuration
# ---------------------------------------------------------------------------


@dataclass
class VisionRuntimeConfig:
    """Per-request workload spec for the vision tower.

    ``image_size`` is ``(H, W)`` pixels. ``num_images`` tokenizes N
    images concatenated into the same forward (common for multi-image
    chat); batch_size is the user-request batch and stacks on top.
    """

    image_size: tuple[int, int] = (1024, 1024)
    num_images: int = 1
    batch_size: int = 1
    # Roofline efficiency; ViT kernels (Flash Attn variants) typically hit
    # a high fraction of peak on modern GPUs at these shapes.
    flop_efficiency: float = 0.5
    mem_bw_efficiency: float = 0.8
    parallel: VisionParallelConfig = field(default_factory=VisionParallelConfig)

    def patch_token_count(self, vision: common.VisionTowerConfig) -> int:
        """Raw ViT-layer sequence length (before spatial merge).

        Spatial merge happens AT THE END via the merger MLP, so all
        ``num_hidden_layers`` ViT blocks process the unmerged patch
        count. The merger output is the separate "visual tokens fed to
        the LLM" — see ``visual_tokens_for_llm()``.
        """
        h, w = self.image_size
        p = vision.patch_size
        per_image = max(1, h // p) * max(1, w // p)
        return per_image * max(1, self.num_images) * max(1, self.batch_size)

    def visual_tokens_for_llm(self, vision: common.VisionTowerConfig) -> int:
        """Token count after the merger, actually injected into the LLM."""
        merge = max(1, vision.spatial_merge_size)
        return max(1, self.patch_token_count(vision) // (merge * merge))


# ---------------------------------------------------------------------------
# Analytical op base + concrete ops
# ---------------------------------------------------------------------------


@dataclass
class VisionAnalyticalOp:
    """Shared base: FLOPs + memory traffic + layer count."""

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
        runtime: VisionRuntimeConfig,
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

    def latency_ms(self, system_spec: dict[str, Any], runtime: VisionRuntimeConfig) -> float:
        gpu = system_spec["gpu"]
        peak = float(gpu["float16_tc_flops"])
        mem_bw = float(gpu["mem_bw"])
        # TP splits per-op FLOPs and on-rank bytes.
        work_split = max(1, runtime.parallel.tp_degree)
        compute_s = self.flops() / work_split / (peak * runtime.flop_efficiency)
        mem_s = self.memory_bytes() / work_split / (mem_bw * runtime.mem_bw_efficiency)
        return max(compute_s, mem_s) * 1000.0 * self.layers


@dataclass
class ViTPatchEmbed(VisionAnalyticalOp):
    """Conv patch embedding: (C, H, W) → (N, hidden).

    Approximated as a single GEMM of shape (N, patch_size² × C, hidden),
    since patchified conv with non-overlapping patches is equivalent.
    """

    num_tokens: int = 0
    hidden_size: int = 0
    patch_pixels: int = 0  # patch_size * patch_size * in_channels

    def _trace_inputs(self) -> dict[str, Any]:
        return {"num_tokens": self.num_tokens, "hidden_size": self.hidden_size,
                "patch_pixels": self.patch_pixels, "layers": self.layers}

    def flops(self) -> float:
        return 2.0 * self.num_tokens * self.patch_pixels * self.hidden_size

    def memory_bytes(self) -> float:
        return 2 * (self.num_tokens * self.patch_pixels + self.num_tokens * self.hidden_size)


@dataclass
class ViTSelfAttn(VisionAnalyticalOp):
    """Bidirectional self-attention over ViT patch tokens."""

    num_tokens: int = 0
    hidden_size: int = 0
    num_heads: int = 0

    def _trace_inputs(self) -> dict[str, Any]:
        return {"num_tokens": self.num_tokens, "hidden_size": self.hidden_size,
                "num_heads": self.num_heads, "layers": self.layers}

    def flops(self) -> float:
        n = self.num_tokens
        d = self.hidden_size
        qkv_out_gemm = 4 * n * d * d  # Q, K, V, output projections
        attn_compute = 2 * n * n * d
        return 2.0 * (qkv_out_gemm + attn_compute)

    def memory_bytes(self) -> float:
        n, d = self.num_tokens, self.hidden_size
        act_bytes = 2 * (4 * n * d + n * n)
        weight_bytes = 2 * (4 * d * d)
        return act_bytes + weight_bytes


@dataclass
class ViTFFN(VisionAnalyticalOp):
    """Standard 2-GEMM MLP (no gating, unlike SwiGLU)."""

    num_tokens: int = 0
    hidden_size: int = 0
    intermediate_size: int = 0

    def _trace_inputs(self) -> dict[str, Any]:
        return {"num_tokens": self.num_tokens, "hidden_size": self.hidden_size,
                "intermediate_size": self.intermediate_size, "layers": self.layers}

    def flops(self) -> float:
        n, d, f = self.num_tokens, self.hidden_size, self.intermediate_size
        return 2.0 * (2 * n * d * f)

    def memory_bytes(self) -> float:
        n, d, f = self.num_tokens, self.hidden_size, self.intermediate_size
        act_bytes = 2 * (n * d + n * f)
        weight_bytes = 2 * (2 * d * f)
        return act_bytes + weight_bytes


@dataclass
class ViTNorm(VisionAnalyticalOp):
    """Per-layer LayerNorm + residuals (2 per block, memory-bound)."""

    num_tokens: int = 0
    hidden_size: int = 0

    def _trace_inputs(self) -> dict[str, Any]:
        return {"num_tokens": self.num_tokens, "hidden_size": self.hidden_size,
                "layers": self.layers}

    def flops(self) -> float:
        return 2.0 * (4 * self.num_tokens * self.hidden_size)

    def memory_bytes(self) -> float:
        return 2 * (6 * self.num_tokens * self.hidden_size)


@dataclass
class VisionMergerMLP(VisionAnalyticalOp):
    """Patch merger: compresses (N, hidden) → (N / spatial_merge², out_hidden).

    Modeled as a 2-layer MLP. DeepStack instances run this independently
    per extracted ViT layer.
    """

    num_tokens_in: int = 0
    hidden_size: int = 0
    out_hidden_size: int = 0
    spatial_merge_size: int = 1

    def _trace_inputs(self) -> dict[str, Any]:
        return {"num_tokens_in": self.num_tokens_in, "num_tokens_out": self.num_tokens_out,
                "hidden_size": self.hidden_size, "out_hidden_size": self.out_hidden_size,
                "spatial_merge_size": self.spatial_merge_size, "layers": self.layers}

    @property
    def num_tokens_out(self) -> int:
        m = max(1, self.spatial_merge_size)
        return max(1, self.num_tokens_in // (m * m))

    def flops(self) -> float:
        # First linear: merge spatial window → hidden_size * spatial_merge²
        # Second linear: hidden_size * spatial_merge² → out_hidden_size
        n_out = self.num_tokens_out
        m = max(1, self.spatial_merge_size)
        expanded = self.hidden_size * m * m
        up = n_out * expanded * expanded
        down = n_out * expanded * self.out_hidden_size
        return 2.0 * (up + down)

    def memory_bytes(self) -> float:
        n_out = self.num_tokens_out
        m = max(1, self.spatial_merge_size)
        expanded = self.hidden_size * m * m
        act_bytes = 2 * (n_out * expanded + n_out * self.out_hidden_size)
        weight_bytes = 2 * (expanded * expanded + expanded * self.out_hidden_size)
        return act_bytes + weight_bytes


# ---------------------------------------------------------------------------
# Model: assembles ops for one image batch forward pass
# ---------------------------------------------------------------------------


@dataclass
class VisionTowerModel:
    vision: common.VisionTowerConfig
    runtime: VisionRuntimeConfig
    model_path: str = ""

    step_ops: list[VisionAnalyticalOp] = field(default_factory=list)
    patch_tokens: int = 0
    llm_tokens: int = 0

    def __post_init__(self) -> None:
        n_tokens = self.runtime.patch_token_count(self.vision)
        self.patch_tokens = n_tokens
        self.llm_tokens = self.runtime.visual_tokens_for_llm(self.vision)

        d = self.vision.hidden_size
        out_d = self.vision.out_hidden_size or d
        p = self.vision.patch_size
        patch_pixels = p * p * self.vision.in_channels

        ops: list[VisionAnalyticalOp] = [
            ViTPatchEmbed(
                name="patch_embed",
                layers=1,
                num_tokens=n_tokens,
                hidden_size=d,
                patch_pixels=patch_pixels,
            ),
            ViTNorm(
                name="norms_and_residuals",
                layers=self.vision.num_hidden_layers,
                num_tokens=n_tokens,
                hidden_size=d,
            ),
            ViTSelfAttn(
                name="self_attn",
                layers=self.vision.num_hidden_layers,
                num_tokens=n_tokens,
                hidden_size=d,
                num_heads=self.vision.num_attention_heads,
            ),
            ViTFFN(
                name="ffn",
                layers=self.vision.num_hidden_layers,
                num_tokens=n_tokens,
                hidden_size=d,
                intermediate_size=self.vision.intermediate_size,
            ),
        ]

        # Main merger (once at end)
        ops.append(
            VisionMergerMLP(
                name="merger",
                layers=1,
                num_tokens_in=n_tokens,
                hidden_size=d,
                out_hidden_size=out_d,
                spatial_merge_size=self.vision.spatial_merge_size,
            )
        )

        # DeepStack: one extra merger per indexed ViT layer. The residual
        # add into the LLM's first N layers is dominated by the merger
        # cost; treat the add as negligible.
        for i, _layer_idx in enumerate(self.vision.deepstack_visual_indexes):
            ops.append(
                VisionMergerMLP(
                    name=f"deepstack_merger_{i}",
                    layers=1,
                    num_tokens_in=n_tokens,
                    hidden_size=d,
                    out_hidden_size=out_d,
                    spatial_merge_size=self.vision.spatial_merge_size,
                )
            )

        self.step_ops = ops


# ---------------------------------------------------------------------------
# Memory model
# ---------------------------------------------------------------------------


def _vision_weight_elements(vision: common.VisionTowerConfig) -> int:
    """Approximate parameter count for the ViT tower + mergers."""
    d = vision.hidden_size
    per_layer = 4 * d * d + 2 * d * vision.intermediate_size  # attn + FFN
    vit_core = per_layer * vision.num_hidden_layers
    # Patch embed (small): patch² × channels × hidden
    patch_emb = vision.patch_size * vision.patch_size * vision.in_channels * d
    # Mergers: 1 main + N deepstack. Each = expanded_d → expanded_d → out_hidden.
    out_d = vision.out_hidden_size or d
    m = max(1, vision.spatial_merge_size)
    expanded = d * m * m
    per_merger = expanded * expanded + expanded * out_d
    num_mergers = 1 + len(vision.deepstack_visual_indexes)
    return vit_core + patch_emb + per_merger * num_mergers


@dataclass
class VisionMemoryBreakdown:
    weight_bytes: int
    activation_bytes: int
    total_bytes: int
    total_gib: float
    capacity_bytes: int
    capacity_gib: float
    fits: bool
    oom_margin_gib: float


def estimate_vision_memory(
    vision: common.VisionTowerConfig,
    runtime: VisionRuntimeConfig,
    system_spec: dict[str, Any],
) -> VisionMemoryBreakdown:
    par = runtime.parallel
    weight_elems = _vision_weight_elements(vision)
    weight_bytes = weight_elems * 2 // max(1, par.fsdp_degree * par.tp_degree)

    n_tokens = runtime.patch_token_count(vision)
    d_shard = max(1, vision.hidden_size // par.tp_degree)
    activation_bytes = n_tokens * d_shard * 2 * 4  # 4x for Q/K/V/out staging

    total_bytes = weight_bytes + activation_bytes
    capacity = int(system_spec["gpu"]["mem_capacity"])
    return VisionMemoryBreakdown(
        weight_bytes=weight_bytes,
        activation_bytes=activation_bytes,
        total_bytes=total_bytes,
        total_gib=total_bytes / (1024 ** 3),
        capacity_bytes=capacity,
        capacity_gib=capacity / (1024 ** 3),
        fits=total_bytes <= capacity,
        oom_margin_gib=(capacity - total_bytes) / (1024 ** 3),
    )


# ---------------------------------------------------------------------------
# Communication cost (TP all-reduce, FSDP all-gather)
# ---------------------------------------------------------------------------


def _per_layer_vision_comm_ms(
    vision: common.VisionTowerConfig,
    runtime: VisionRuntimeConfig,
    db: perf_database.PerfDatabase,
) -> dict[str, float]:
    par = runtime.parallel
    n_tokens = runtime.patch_token_count(vision)
    d = vision.hidden_size
    mode = common.DatabaseMode.EMPIRICAL
    dtype = common.CommQuantMode.half

    comm: dict[str, float] = {"tp_all_reduce": 0.0, "fsdp_all_gather": 0.0}

    if par.tp_degree > 1:
        # One all-reduce after self-attn output, one after FFN down.
        msg_elems = n_tokens * d
        ar_ms = float(db.query_nccl(dtype, par.tp_degree, "all_reduce", msg_elems, database_mode=mode))
        comm["tp_all_reduce"] = ar_ms * 2  # attn + FFN

    if par.fsdp_degree > 1:
        per_layer_params = (4 * d * d + 2 * d * vision.intermediate_size) // max(1, par.tp_degree)
        ag_ms = float(db.query_nccl(dtype, par.fsdp_degree, "all_gather", per_layer_params, database_mode=mode))
        comm["fsdp_all_gather"] = ag_ms

    return comm


# ---------------------------------------------------------------------------
# Simulator
# ---------------------------------------------------------------------------


@dataclass
class VisionSimulationResult:
    model_path: str
    system: str
    patch_tokens: int
    llm_tokens: int
    vision_ms: float  # per-request ViT + merger total
    op_breakdown_ms: dict[str, float]
    comm_breakdown_ms: dict[str, float]
    parallel: VisionParallelConfig
    memory: VisionMemoryBreakdown | None = None
    tracer: perf_trace.PerfTracer | None = None

    def summary_lines(self) -> list[str]:
        par = self.parallel
        lines = [
            f"Vision tower  model={self.model_path}  system={self.system}",
            f"  patch_tokens={self.patch_tokens}  visual_tokens_for_llm={self.llm_tokens}",
        ]
        if par.num_gpus > 1:
            lines.append(
                f"  parallel: num_gpus={par.num_gpus}  tp={par.tp_degree}  fsdp={par.fsdp_degree}"
            )
        if self.memory is not None:
            status = "fits" if self.memory.fits else "OOM"
            lines.append(
                f"  per-rank memory: weights={self.memory.weight_bytes / (1024**3):.2f} GiB  "
                f"total={self.memory.total_gib:.2f} / {self.memory.capacity_gib:.1f} GiB "
                f"[{status}]"
            )
        lines.append(f"  vision latency: {self.vision_ms:.2f} ms")
        for op, ms in self.op_breakdown_ms.items():
            lines.append(f"    {op:<24} {ms:>9.3f} ms")
        if any(v > 0 for v in self.comm_breakdown_ms.values()):
            lines.append("  per-layer comm (x num_layers):")
            for name, ms in self.comm_breakdown_ms.items():
                if ms > 0:
                    lines.append(f"    {name:<24} {ms:>9.3f} ms total")
        return lines


def simulate_vision(
    model: VisionTowerModel,
    system: str,
    *,
    tracer: perf_trace.PerfTracer | None = None,
) -> VisionSimulationResult:
    """Estimate ViT tower + merger latency for one request.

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
    work_split = max(1, model.runtime.parallel.tp_degree)

    with perf_trace.trace(tracer, databases=[db]) as active_tracer:
        op_breakdown: dict[str, float] = {}
        for op in model.step_ops:
            active_tracer.set_current_op(op.name, type(op).__name__, scale=op.layers)
            ms = op.latency_ms(system_spec, model.runtime)
            op._emit_analytical_trace(system_spec, model.runtime, ms, work_split)
            op_breakdown[op.name] = ms

        # Comm ops — query_nccl auto-emits traces when tracer is active.
        comm_per_layer = _per_layer_vision_comm_ms(model.vision, model.runtime, db)
        comm_breakdown = {
            name: ms * model.vision.num_hidden_layers for name, ms in comm_per_layer.items()
        }

    vision_ms = sum(op_breakdown.values()) + sum(comm_breakdown.values())
    mem = estimate_vision_memory(model.vision, model.runtime, system_spec)

    return VisionSimulationResult(
        model_path=model.model_path,
        system=system,
        patch_tokens=model.patch_tokens,
        llm_tokens=model.llm_tokens,
        vision_ms=vision_ms,
        op_breakdown_ms=op_breakdown,
        comm_breakdown_ms=comm_breakdown,
        parallel=model.runtime.parallel,
        memory=mem,
        tracer=active_tracer if len(active_tracer) > 0 else None,
    )


# ---------------------------------------------------------------------------
# Convenience: build from a model_path
# ---------------------------------------------------------------------------


def build_vision_model(model_path: str, runtime: VisionRuntimeConfig) -> VisionTowerModel:
    """Load the cached VL config and build a VisionTowerModel."""
    from aiconfigurator.sdk.utils import get_model_config_from_model_path

    info = get_model_config_from_model_path(model_path)
    vision = info.get("vision")
    if vision is None:
        raise ValueError(
            f"{model_path} has no vision_config. build_vision_model requires a VL-family "
            "model (e.g. Qwen3VLForConditionalGeneration)."
        )
    if not isinstance(vision, common.VisionTowerConfig):
        raise TypeError(
            f"expected VisionTowerConfig in parsed info['vision'], got {type(vision).__name__}"
        )
    return VisionTowerModel(vision=vision, runtime=runtime, model_path=model_path)
