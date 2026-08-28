# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
"""
Shared trace-based breakdown rendering for prefill_breakdown and decode_breakdown.

Consumes :class:`aiconfigurator.sdk.perf_trace.PerfTracer` entries produced by the
SDK during ``session.run_static(...)`` and renders them into Markdown sections.
Every derivation (formulas, intermediate values, silicon hits / fallbacks, final
latency) comes from the SDK itself — there is no parallel roofline implementation
in this file.

Design contract:

- Tools call :func:`run_with_trace` to run the SDK with a tracer attached.
- Tools pass the resulting :class:`aiconfigurator.sdk.perf_trace.PerfTracer` to
  :func:`render_per_op_derivation` / :func:`render_category_table` /
  :func:`render_magic_numbers_table` to produce report sections.
- Tools are responsible for higher-level structure (CLI flags, multi-system
  sweeps, SLO comparison, batch sweep, MFU roll-up). The trace entries suffice
  for every per-op breakdown question.
"""

from __future__ import annotations

from collections import OrderedDict, defaultdict
from collections.abc import Iterable
from contextlib import contextmanager
from dataclasses import dataclass, field
from typing import Any

from aiconfigurator.sdk import common, config as sdk_config, models, perf_trace
from aiconfigurator.sdk.backends.factory import get_backend
from aiconfigurator.sdk.inference_session import InferenceSession
from aiconfigurator.sdk.inference_summary import InferenceSummary
from aiconfigurator.sdk.perf_database import get_database, get_latest_database_version
from aiconfigurator.sdk.perf_trace import PerfTracer, TraceEntry


# ── Quant presets (kept in sync with task.py / breakdown tools) ──────
QUANT_PRESETS: dict[str, dict[str, str]] = {
    "nvfp4": {
        "gemm_quant_mode": "nvfp4", "moe_quant_mode": "nvfp4",
        "kvcache_quant_mode": "fp8", "fmha_quant_mode": "fp8", "comm_quant_mode": "fp8",
    },
    "fp8": {
        "gemm_quant_mode": "fp8", "moe_quant_mode": "fp8",
        "kvcache_quant_mode": "fp8", "fmha_quant_mode": "fp8", "comm_quant_mode": "fp8",
    },
    "fp8_block": {
        "gemm_quant_mode": "fp8_block", "moe_quant_mode": "fp8_block",
        "kvcache_quant_mode": "fp8", "fmha_quant_mode": "fp8", "comm_quant_mode": "fp8",
    },
    "float16": {
        "gemm_quant_mode": "float16", "moe_quant_mode": "float16",
        "kvcache_quant_mode": "float16", "fmha_quant_mode": "float16", "comm_quant_mode": "half",
    },
}


DB_MODE_MAP: dict[str, common.DatabaseMode] = {
    "silicon": common.DatabaseMode.SILICON,
    "hybrid":  common.DatabaseMode.HYBRID,
    "empirical": common.DatabaseMode.EMPIRICAL,
    "sol":     common.DatabaseMode.SOL,
}


def best_quant_for_system(system_name: str, backend: str = "trtllm",
                          version: str | None = None) -> str:
    """Pick the most aggressive native quant preset this GPU supports.

    Priority (lowest precision wins when a native TC FLOPS entry exists in
    the system YAML): ``nvfp4`` → ``fp8`` → ``float16``. This matches what a
    serious user would pick per card: you'd run B300 at FP4 but keep H20 at
    FP8 because H20 has no FP4 tensor cores.

    The choice only affects gemm+moe quant dimensions — KV cache / FMHA /
    comm quants stay tied to whichever preset is returned, per
    :data:`QUANT_PRESETS`.
    """
    try:
        v = version or get_latest_database_version(system_name, backend)
        db = get_database(system_name, backend, v)
        if db is None:
            return "fp8"
        gpu = db.system_spec.get("gpu", {})
        if "fp4_tc_flops" in gpu:
            return "nvfp4"
        if "fp8_tc_flops" in gpu:
            return "fp8"
        return "float16"
    except Exception:
        return "fp8"


def best_parallel_for_system(
    system_name: str, model_path: str, backend: str = "sglang",
    version: str | None = None,
) -> dict[str, int]:
    """Auto-determine TP/DP/EP for a system + model.

    MoE: tp=1, dp=ep=scaleup_gpus (num_gpus_per_rack if present, else num_gpus_per_node).
    Dense: tp=1, dp=1, ep=1 (single GPU).

    Uses local pattern matching first to avoid HuggingFace network access.
    Falls back to SDK's check_is_moe only for unknown models.
    """
    try:
        v = version or get_latest_database_version(system_name, backend)
        db = get_database(system_name, backend, v)
        spec = db.system_spec if db else {}
    except Exception:
        spec = {}

    is_moe = _local_check_is_moe(model_path)
    if is_moe is None:
        # Unknown model — try SDK (may require network)
        try:
            from aiconfigurator.sdk.models import check_is_moe
            is_moe = check_is_moe(model_path)
        except Exception:
            is_moe = False  # default to Dense on failure

    if is_moe:
        node_spec = spec.get("node", {})
        n_per_rack = node_spec.get("num_gpus_per_rack", 0)
        n_per_node = node_spec.get("num_gpus_per_node", 8)
        scaleup = n_per_rack if n_per_rack > 0 else n_per_node
        return {"tp": 1, "dp": scaleup, "ep": scaleup}
    else:
        return {"tp": 1, "dp": 1, "ep": 1}


def _local_check_is_moe(model_path: str) -> bool | None:
    """Determine MoE status from model name patterns without network access.

    Returns True (MoE), False (Dense), or None (unknown — needs SDK).
    Known MoE families: DeepSeek-V2/V3/V4, MiniMax-M, models with '-AxxB' suffix
    (e.g. Qwen3-235B-A22B, Qwen3.5-397B-A17B).
    """
    import re

    name = model_path.rsplit("/", 1)[-1] if "/" in model_path else model_path

    # DeepSeek V2/V3/V4 are all MoE
    if re.search(r"DeepSeek-V[234]", name):
        return True
    # MiniMax-M series are MoE
    if "MiniMax-M" in name:
        return True
    # '-AxxB' suffix indicates active params (MoE), e.g. Qwen3-235B-A22B
    if re.search(r"-A\d+B", name):
        return True
    # Known Dense models
    if re.search(r"Qwen[23](?:\.5)?-(?:7|14|32|72)B", name):
        return False
    if "GLM" in name:
        return False
    if "Llama" in name:
        return False
    # Unknown — let SDK handle
    return None


_QUANT_ENUMS = {
    "gemm_quant_mode":    common.GEMMQuantMode,
    "moe_quant_mode":     common.MoEQuantMode,
    "kvcache_quant_mode": common.KVCacheQuantMode,
    "fmha_quant_mode":    common.FMHAQuantMode,
    "comm_quant_mode":    common.CommQuantMode,
}


def resolve_quant(preset: str, overrides: dict[str, str | None] | None = None) -> dict[str, Any]:
    """Map a preset name into ModelConfig quant mode objects.

    Each entry in ``overrides`` (key matches ``_QUANT_ENUMS``) replaces the
    preset's value for that dimension. ``None`` values are ignored so callers
    can pass e.g. ``argparse`` attributes unconditionally.

    Raises ``ValueError`` if an override string is not a valid enum name for
    its dimension.
    """
    if preset not in QUANT_PRESETS:
        raise ValueError(f"unknown quant preset {preset!r}; choose from {list(QUANT_PRESETS)}")
    merged = dict(QUANT_PRESETS[preset])
    if overrides:
        for key, val in overrides.items():
            if val is None:
                continue
            if key not in _QUANT_ENUMS:
                raise ValueError(f"unknown quant override key {key!r}")
            merged[key] = val

    resolved = {}
    for key, enum_cls in _QUANT_ENUMS.items():
        name = merged[key]
        if not hasattr(enum_cls, name):
            valid = sorted(m.name for m in enum_cls)
            raise ValueError(
                f"invalid value {name!r} for --{key.replace('_', '-')}; "
                f"valid values: {valid}"
            )
        resolved[key] = getattr(enum_cls, name)
    return resolved


def quant_override_choices(key: str) -> list[str]:
    """Return the list of valid string names for a given quant dimension."""
    return sorted(m.name for m in _QUANT_ENUMS[key])


@dataclass
class RunConfig:
    """Minimal self-describing configuration for one breakdown run.

    A "run" is a single (system, model, parallelism, quant, db_mode, isl/osl,
    batch) point. The report title and config table render directly from this.

    The ``quant`` field picks a :data:`QUANT_PRESETS` baseline; per-dimension
    overrides (``gemm_quant_mode`` / ``moe_quant_mode`` / …) replace individual
    entries when non-None, matching the semantics of
    ``aiconfigurator cli estimate``'s fine-grained flags.
    """
    system: str
    model: str
    tp: int
    dp: int
    ep: int
    moe_tp: int = 1
    pp: int = 1
    quant: str = "fp8"
    # Per-dimension overrides (string names; see tools.breakdown_core._QUANT_ENUMS).
    gemm_quant_mode: str | None = None
    moe_quant_mode: str | None = None
    kvcache_quant_mode: str | None = None
    fmha_quant_mode: str | None = None
    comm_quant_mode: str | None = None
    db_mode: str = "hybrid"
    backend: str = "sglang"
    backend_version: str | None = None
    isl: int = 4096
    osl: int = 2048
    batch_size: int = 1   # prefill: usually 1; decode: per-DP-rank local batch
    # KV cache prefix length (in tokens). Models the portion of ISL that hits
    # an existing prefix cache and therefore skips context-phase computation.
    # Equivalent semantics: prefix = floor(isl * kv_cache_hit_ratio).
    # Generation phase is intentionally unaffected (KV length stays full),
    # matching the SDK's existing physical model.
    prefix: int = 0
    # Enable wide-EP path. Default OFF to match SGLang's own default
    # (`--moe-a2a-backend=none`). Turn ON only for large-scale EP deployments
    # where ep_size == tp_size (typically DeepSeek-V3/V3.2/R1 with EP>=8 or
    # multi-node). For Qwen3/Qwen3.5/Qwen3-Next single-node the SGLang
    # community uses NCCL all_gather+reduce_scatter; turning DeepEP on for
    # those configs models a path SGLang does not actually take.
    # On trtllm: picks the WideEP MoE compute kernel. No effect on vllm /
    # non-MoE models.
    enable_wideep: bool = False

    def quant_overrides(self) -> dict[str, str | None]:
        """Return the override dict for :func:`resolve_quant`."""
        return {
            "gemm_quant_mode": self.gemm_quant_mode,
            "moe_quant_mode": self.moe_quant_mode,
            "kvcache_quant_mode": self.kvcache_quant_mode,
            "fmha_quant_mode": self.fmha_quant_mode,
            "comm_quant_mode": self.comm_quant_mode,
        }

    def effective_quant_str(self) -> str:
        """Human-readable quant fingerprint for the report header."""
        resolved = resolve_quant(self.quant, self.quant_overrides())
        parts = [f"gemm={resolved['gemm_quant_mode'].name}"]
        parts.append(f"moe={resolved['moe_quant_mode'].name}")
        parts.append(f"kv={resolved['kvcache_quant_mode'].name}")
        parts.append(f"fmha={resolved['fmha_quant_mode'].name}")
        parts.append(f"comm={resolved['comm_quant_mode'].name}")
        return f"preset={self.quant}[" + ", ".join(parts) + "]"

    def describe(self) -> str:
        prefix_part = f" prefix={self.prefix}" if self.prefix else ""
        return (
            f"system={self.system}, model={self.model}, "
            f"TP={self.tp} DP={self.dp} EP={self.ep} MoETP={self.moe_tp} PP={self.pp}, "
            f"{self.effective_quant_str()}, db_mode={self.db_mode}, "
            f"ISL={self.isl} OSL={self.osl}{prefix_part} BS={self.batch_size}, "
            f"backend={self.backend} version={self.backend_version or 'latest'}"
        )


@dataclass
class PhaseRun:
    """Result bundle for one phase of one :class:`RunConfig`.

    Fields:
        phase: ``"prefill"`` (``static_ctx``) or ``"decode"`` (``static_gen``).
        cfg: the :class:`RunConfig` that was run.
        summary: raw :class:`InferenceSummary` from the SDK.
        tracer: :class:`PerfTracer` that captured every op's derivation during
            the run.
        memory: memory breakdown dict from ``backend._get_memory_usage``.
        mem_capacity_gib: GPU memory capacity from system spec.
        oom: whether ``summary.check_oom()`` tripped.
    """
    phase: str
    cfg: RunConfig
    summary: InferenceSummary
    tracer: PerfTracer
    memory: dict[str, float]
    mem_capacity_gib: float
    oom: bool


# ────────────────────────────────────────────────────────────────────────
# Running the SDK under trace
# ────────────────────────────────────────────────────────────────────────


def _build_session(cfg: RunConfig) -> tuple[Any, InferenceSession, common.DatabaseMode]:
    """Build (database, session, dispatched_db_mode) for cfg."""
    version = cfg.backend_version or get_latest_database_version(cfg.system, cfg.backend)
    db = get_database(cfg.system, cfg.backend, version)
    db_mode = DB_MODE_MAP[cfg.db_mode]
    db.set_default_database_mode(db_mode)

    # Auto-enable DeepEP alltoall for sglang with EP>1.
    # Real sglang deployments default to DeepEP; the naive NCCL all_gather
    # path scales poorly with EP (volume ∝ EP) while alltoall does not.
    auto_deepep = cfg.backend == "sglang" and cfg.ep > 1
    use_deepep = cfg.enable_wideep or auto_deepep

    mc = sdk_config.ModelConfig(
        tp_size=cfg.tp, pp_size=cfg.pp, attention_dp_size=cfg.dp,
        moe_tp_size=cfg.moe_tp, moe_ep_size=cfg.ep,
        enable_wideep=use_deepep,
        moe_backend=("deepep_moe" if use_deepep else None),
        **resolve_quant(cfg.quant, cfg.quant_overrides()),
    )
    model = models.get_model(cfg.model, mc, cfg.backend)
    backend = get_backend(cfg.backend)
    session = InferenceSession(model=model, database=db, backend=backend)
    return db, session, db_mode


def run_phase(cfg: RunConfig, phase: str, *, stride: int = 32) -> PhaseRun:
    """Run one phase (prefill or decode) of *cfg* with tracing enabled.

    Args:
        cfg: run configuration.
        phase: ``"prefill"`` maps to ``static_ctx``; ``"decode"`` to
            ``static_gen``.
        stride: decode sweep stride (smaller = more accurate, slower).

    Returns:
        :class:`PhaseRun` bundle with summary, tracer, memory breakdown, OOM
        flag and capacity.
    """
    if phase not in ("prefill", "decode"):
        raise ValueError(f"phase must be 'prefill' or 'decode', got {phase!r}")

    db, session, _ = _build_session(cfg)
    # Pass through prefix so SDK's context phase uses effective_isl = isl - prefix.
    # Generation phase intentionally still sees the full ISL (KV length unchanged).
    rc = sdk_config.RuntimeConfig(
        batch_size=cfg.batch_size, isl=cfg.isl, osl=cfg.osl, prefix=cfg.prefix,
    )
    mode = "static_ctx" if phase == "prefill" else "static_gen"

    with perf_trace.trace(databases=[db]) as tracer:
        summary = session.run_static(runtime_config=rc, mode=mode, stride=stride)

    # Memory usage (backend-specific).
    model = session._model
    backend = session._backend
    if phase == "prefill":
        memory = backend._get_memory_usage(
            model, db, cfg.batch_size, 1, cfg.isl, 1,
            num_tokens=cfg.batch_size * cfg.isl,
        )
    else:
        memory = backend._get_memory_usage(
            model, db, cfg.batch_size, 1, cfg.isl, cfg.osl,
            num_tokens=cfg.batch_size,
            max_seq_len=cfg.isl + cfg.osl,
        )

    return PhaseRun(
        phase=phase, cfg=cfg, summary=summary, tracer=tracer,
        memory=memory,
        mem_capacity_gib=db.system_spec["gpu"]["mem_capacity"] / (1 << 30),
        oom=bool(summary.check_oom()),
    )


# ────────────────────────────────────────────────────────────────────────
# Grouping and aggregation of trace entries
# ────────────────────────────────────────────────────────────────────────


def group_by_op(entries: Iterable[TraceEntry]) -> "OrderedDict[tuple[str, str], list[TraceEntry]]":
    """Group trace entries by ``(op_name, query_fn)`` preserving first-seen order.

    Same op at the same call site produces multiple entries when a simulation
    repeats steps (decode stride, context layer counts bake-in etc.). Grouping
    lets the report collapse them into a single section with ``×N`` multiplicity.
    """
    groups: OrderedDict[tuple[str, str], list[TraceEntry]] = OrderedDict()
    for e in entries:
        key = (e.op_name or "<unknown>", e.query_fn)
        groups.setdefault(key, []).append(e)
    return groups


def _overlap_group_totals(
    entries: Iterable[TraceEntry],
) -> dict[str, dict[str, Any]]:
    """Compute per-OverlapOp totals for each parallel group.

    Walks the trace entries and folds them by ``overlap_parent`` +
    ``overlap_group`` into per-group per-op means (``sum/count × op_scale``
    = per-step contribution). Returns::

        {
          overlap_parent_name: {
              "a_ms": <Σ per-step ms of group_a ops>,
              "b_ms": <Σ per-step ms of group_b ops>,
              "max_ms": max(a_ms, b_ms),
              "loser": "a" | "b",          # the smaller-total group
              "loser_op_names": set(...),  # op_names whose contribution
                                           # is hidden behind max() and
                                           # therefore excluded from bucket
                                           # totals; aggregators filter them.
          }
        }

    Ops without an ``overlap_parent`` tag are ignored. Identical structure is
    assumed across stride samples (same set of inner op_names in each group);
    that's how :class:`aiconfigurator.sdk.operations.OverlapOp` works today.
    """
    # Collect per (parent, group, op_name) sum/count/scale.
    from collections import defaultdict as _dd
    buckets: dict[tuple[str, str, str], dict[str, Any]] = {}
    for e in entries:
        if not e.overlap_parent or e.overlap_group not in ("a", "b"):
            continue
        key = (e.overlap_parent, e.overlap_group, e.op_name or "")
        cur = buckets.setdefault(key, {
            "sum": 0.0, "count": 0,
            "scale": float(getattr(e, "op_scale", 1.0) or 1.0),
        })
        cur["sum"] += float(e.final_ms)
        cur["count"] += 1
    # Roll up per (parent, group) into a per-step ms total.
    per_parent_group: dict[tuple[str, str], float] = _dd(float)
    per_parent_group_ops: dict[tuple[str, str], set[str]] = _dd(set)
    for (parent, group, op_name), v in buckets.items():
        per_step = (v["sum"] / v["count"]) * v["scale"] if v["count"] else 0.0
        per_parent_group[(parent, group)] += per_step
        per_parent_group_ops[(parent, group)].add(op_name)
    parents = {p for (p, _) in per_parent_group}
    out: dict[str, dict[str, Any]] = {}
    for parent in parents:
        a_ms = per_parent_group.get((parent, "a"), 0.0)
        b_ms = per_parent_group.get((parent, "b"), 0.0)
        loser = "b" if b_ms < a_ms else "a"
        out[parent] = {
            "a_ms": a_ms,
            "b_ms": b_ms,
            "max_ms": max(a_ms, b_ms),
            "loser": loser,
            "loser_op_names": set(per_parent_group_ops.get((parent, loser), ())),
            "loser_ms": per_parent_group.get((parent, loser), 0.0),
        }
    return out


def _overlap_loser_op_names(entries: Iterable[TraceEntry]) -> set[str]:
    """Return the set of op_names whose contribution is hidden behind
    :class:`OverlapOp` ``max()`` aggregation.

    Aggregators strip these op_names from the trace before summing so that
    Σ buckets ≈ SDK TPOT. Per-op derivation lists keep them so the reader
    can still inspect what the overlapped path costs.
    """
    loser: set[str] = set()
    for info in _overlap_group_totals(entries).values():
        loser.update(info["loser_op_names"])
    return loser


def _strip_overlap_losers(entries: Iterable[TraceEntry]) -> list[TraceEntry]:
    """Drop entries whose op_name belongs to the loser group of any OverlapOp."""
    losers = _overlap_loser_op_names(entries)
    if not losers:
        # Fast path: avoid a copy when no OverlapOp is present.
        return entries if isinstance(entries, list) else list(entries)
    return [e for e in entries if (e.op_name or "") not in losers]


def _per_op_mean(entries: Iterable[TraceEntry]) -> dict[str, dict[str, Any]]:
    """Collapse duplicate trace entries for the same op into one per-step value.

    Three reconciliation steps are needed to make Σ per-op-mean ≈ SDK's TPOT:

    1. **OverlapOp max-fold**: when two op groups run in parallel, the SDK's
       ``OverlapOp.query()`` returns ``max(Σa, Σb)``. Summing the naive trace
       double-counts the parallel path by ``min(Σa, Σb)``. We drop entries
       whose op_name belongs to the loser group of any OverlapOp before
       averaging; the reader can still see loser-group ops in the
       ``group_by_op`` per-op derivation view.

    2. **Stride-sample averaging**: the SDK's decode loop samples latency at
       stride intervals; s-dependent ops (attention) emit one entry per
       sample, while ``@lru_cache``'d ops emit once total. Averaging per
       ``op_name`` (``Σ entries.final_ms / count``) gives the per-kernel-call
       latency regardless of stride schedule.

    3. **op_scale multiplication**: each tracer entry records the
       ``database.query_*`` result (one kernel call), NOT the outer
       ``Operation.query()`` result (one call × layer count via
       ``_scale_factor``). The backend loop now tags each entry with
       ``op_scale``, and this function multiplies the mean by it so the
       returned value is the op's total per-step contribution across all
       model layers sharing that shape.

    Result for each op: ``final_ms_mean = (mean across samples) × op_scale``.
    """
    entries = _strip_overlap_losers(entries)
    agg: dict[str, dict[str, Any]] = {}
    for e in entries:
        key = e.op_name or ""
        cur = agg.setdefault(key, {
            "final_ms_sum": 0.0, "sol_math_sum": 0.0, "sol_mem_sum": 0.0,
            "count": 0, "op_class": e.op_class or "Other",
            "op_scale": float(getattr(e, "op_scale", 1.0) or 1.0),
        })
        cur["final_ms_sum"] += e.final_ms
        cur["sol_math_sum"] += float(e.intermediates.get("sol_math_ms", 0.0) or 0.0)
        cur["sol_mem_sum"] += float(e.intermediates.get("sol_mem_ms", 0.0) or 0.0)
        cur["count"] += 1
    for v in agg.values():
        n = v["count"]
        scale = v["op_scale"]
        v["final_ms_mean"] = (v["final_ms_sum"] / n) * scale
        v["sol_math_mean"] = (v["sol_math_sum"] / n) * scale
        v["sol_mem_mean"] = (v["sol_mem_sum"] / n) * scale
    return agg


def sum_latency_by_category(entries: Iterable[TraceEntry]) -> dict[str, float]:
    """Sum per-step latency by coarse op_class bucket.

    Per-op average is used (see :func:`_per_op_mean`) so the total reconciles
    with SDK's TPOT: ``Σ category_ms ≈ TPOT`` regardless of the stride sampling
    schedule.
    """
    totals: dict[str, float] = defaultdict(float)
    for op_name, v in _per_op_mean(entries).items():
        bucket = _op_class_to_bucket(v["op_class"])
        totals[bucket] += v["final_ms_mean"]
    return dict(totals)


def _op_class_to_bucket(op_class: str) -> str:
    """Map an Operation class name to a human-facing category bucket."""
    oc = op_class.lower()
    if "gemm" in oc:
        return "GEMM"
    if "moe" in oc and "dispatch" in oc:
        return "MoE Communication"
    if "moe" in oc:
        return "MoE Compute"
    if "allreduce" in oc or "nccl" in oc or "p2p" in oc:
        return "Communication"
    if "attention" in oc or "mla" in oc or "dsa" in oc:
        return "Attention"
    if "gdn" in oc or "mamba" in oc:
        return "Linear Attention"
    if "elementwise" in oc or "norm" in oc or "embedding" in oc:
        return "Elementwise / Norm"
    return "Other"


# ────────────────────────────────────────────────────────────────────────
# Logical component classifier — Qwen3.5 hybrid (GDN + Full) layout.
# For other models (DeepSeek MLA, plain Llama, …) the classifier falls
# back to coarser buckets via _op_class_to_bucket.
# ────────────────────────────────────────────────────────────────────────

# Ordered component list controls the row order in the per-ISL detail table.
COMPONENT_ORDER = [
    "GDN Attn Compute", "GDN Attn AllReduce",
    "GDN MoE AlltoAll", "GDN MoE Compute", "GDN Router + Norm", "GDN Shared Expert",
    "Full Attn Compute", "Full Attn AllReduce",
    "Full MoE AlltoAll", "Full MoE Compute", "Full Router + Norm", "Full Shared Expert",
    "Logits + Other",
]


def classify_op_component(op_name: str, op_class: str | None = None) -> str:
    """Map an op_name to one of the fine-grained Qwen3.5-style components.

    Returns one of :data:`COMPONENT_ORDER`. Falls back to coarse
    :func:`_op_class_to_bucket` labels for model architectures that don't
    use the GDN/Full naming (these labels are prefixed with ``"* "`` so the
    report can still render them consistently).
    """
    n = (op_name or "").lower()
    if not n:
        return "* " + _op_class_to_bucket(op_class or "Other")

    is_gdn = "_gdn_" in n or n.endswith("_gdn")
    is_full = ("_full_" in n) or ("full_attn" in n)
    # Attention/projection ops without an explicit gdn/full prefix (like
    # generation_qkv_gemm / generation_attention / generation_proj_gemm)
    # belong to the Full attention layers in Qwen3.5.
    if not is_gdn and not is_full and any(k in n for k in
                                           ("qkv_gemm", "attention", "proj_gemm", "attn_norm")):
        is_full = True

    def side(gdn_label: str, full_label: str) -> str:
        if is_gdn:
            return gdn_label
        if is_full:
            return full_label
        return "* " + _op_class_to_bucket(op_class or "Other")

    # MoE All-to-All / dispatch
    if "moe_pre_dispatch" in n or "moe_post_dispatch" in n or "moe_dispatch" in n:
        return side("GDN MoE AlltoAll", "Full MoE AlltoAll")
    # MoE compute (the "_moe" tail or "_moe_compute")
    if n.endswith("_moe") or "_moe_compute" in n:
        return side("GDN MoE Compute", "Full MoE Compute")
    # TP AllReduce tail
    if n.endswith("_ar"):
        return side("GDN Attn AllReduce", "Full Attn AllReduce")
    # Router / FFN norm
    if "router_gemm" in n or "ffn_norm" in n:
        return side("GDN Router + Norm", "Full Router + Norm")
    # Shared expert dense FFN
    if "shared_up_gemm" in n or "shared_down_gemm" in n or "shared_relu2" in n or "shared_gate" in n:
        return side("GDN Shared Expert", "Full Shared Expert")
    # Attention compute (inside each layer)
    if is_gdn and any(k in n for k in
                      ("in_proj", "conv1d", "recurrence", "scan", "out_proj", "gdn_norm")):
        return "GDN Attn Compute"
    if is_full and any(k in n for k in
                       ("attn_norm", "qkv_gemm", "attention", "proj_gemm")):
        return "Full Attn Compute"
    # Logits / embedding / PP-wire
    if "logits_gemm" in n or "embedding" in n or n.endswith("_p2p"):
        return "Logits + Other"
    return "* " + _op_class_to_bucket(op_class or "Other")


def total_final_ms(entries: Iterable[TraceEntry]) -> float:
    return float(sum(e.final_ms for e in entries))


# ────────────────────────────────────────────────────────────────────────
# MFU derived from trace (no separate roofline)
# ────────────────────────────────────────────────────────────────────────


def mfu_from_trace(entries: Iterable[TraceEntry]) -> dict[str, float]:
    """Compute per-step MFU / MBU from tracer intermediates.

    Uses :func:`_per_op_mean` so the totals match SDK's TPOT:
    ``total_final_ms ≈ TPOT`` (per-step total latency), not
    ``Σ raw trace entries`` which over-counts sampled ops.

    Returns ``{total_final_ms, total_sol_math_ms, total_sol_mem_ms, mfu, mbu}``.
    """
    total_final = 0.0
    total_sol_math = 0.0
    total_sol_mem = 0.0
    for _, v in _per_op_mean(entries).items():
        total_final += v["final_ms_mean"]
        total_sol_math += v["sol_math_mean"]
        total_sol_mem += v["sol_mem_mean"]
    mfu = (total_sol_math / total_final) if total_final > 0 else 0.0
    mbu = (total_sol_mem / total_final) if total_final > 0 else 0.0
    return {
        "total_final_ms": total_final,
        "total_sol_math_ms": total_sol_math,
        "total_sol_mem_ms": total_sol_mem,
        "mfu": mfu,
        "mbu": mbu,
    }


# ─────────────────────────────────────────────────────────────────────
# FLOPs breakdown (reconstructs math FLOPs from sol_math_ms × tc_flops)
# ─────────────────────────────────────────────────────────────────────


def _extract_tc_flops(hw: dict[str, Any] | None) -> float:
    """Return the TensorCore peak FLOPS the SDK actually used for this op.

    The SDK stores the *selected* peak under keys like ``tc_flops_fp8`` or
    ``tc_flops_float16`` (prefix ``tc_flops_``), while ``<precision>_tc_flops``
    keys (``float16_tc_flops``, ``fp8_tc_flops`` …) only enumerate all the
    hardware options. See e.g. ``perf_database.query_gemm`` which references
    ``tc_flops_<quant.name>``.

    Comm / memory / elementwise ops have no ``tc_flops_*`` key and return 0.
    """
    if not hw:
        return 0.0
    # Primary: SDK-selected peak (exactly one key per op).
    for key, val in hw.items():
        if isinstance(key, str) and key.startswith("tc_flops_"):
            try:
                tc = float(val or 0.0)
            except (TypeError, ValueError):
                continue
            if tc > 0.0:
                return tc
    # Fallback: plain ``tc_flops`` (older entries).
    try:
        return float(hw.get("tc_flops", 0.0) or 0.0)
    except (TypeError, ValueError):
        return 0.0


def _entry_math_flops(entry: TraceEntry, sol_math_ms_per_step: float) -> float:
    """Derive math FLOPs per step for one op from its per-step sol_math_ms.

    Uses the SDK identity ``sol_math_ms = flops / tc_flops / 1000``
    (see :mod:`aiconfigurator.sdk.perf_database.query_gemm`), i.e.
    ``flops = sol_math_ms / 1000 * tc_flops``.

    Ops lacking a ``tc_flops_*`` key (communications, elementwise, etc.) return 0.
    """
    tc = _extract_tc_flops(entry.hw)
    if tc <= 0.0 or sol_math_ms_per_step <= 0.0:
        return 0.0
    return (sol_math_ms_per_step / 1000.0) * tc


def flops_breakdown_by_component(
    entries: Iterable[TraceEntry],
    *,
    classifier: "ComponentClassifier | None" = None,
) -> dict[str, dict[str, Any]]:
    """Aggregate per-component math FLOPs / latency for one run.

    Mirrors :func:`_group_entries_by_component` but also accumulates
    ``math_flops`` via :func:`_entry_math_flops`. Only compute ops with a
    positive ``hw.tc_flops`` contribute FLOPs; the rest are bucketed into
    ``"non-compute"`` and keep their ``final_ms`` share so the overall ms
    matches the end-to-end MFU row.

    Returns ``{component -> {flops_per_step, final_ms, sol_math_ms,
    tflops_effective, tflops_theoretical_weighted, ops: [...]}}``.
    """
    _classify = classifier or classify_op_component
    by_op = _per_op_mean(entries)
    rep_by_op: dict[str, TraceEntry] = {}
    for e in entries:
        key = e.op_name or ""
        rep_by_op.setdefault(key, e)

    buckets: dict[str, dict[str, Any]] = {}
    for op_name, data in by_op.items():
        rep = rep_by_op.get(op_name)
        if rep is None:
            continue
        sol_math_ms = float(data["sol_math_mean"])
        final_ms = float(data["final_ms_mean"])
        tc = _extract_tc_flops(rep.hw)
        flops = _entry_math_flops(rep, sol_math_ms)
        component = _classify(rep.op_name or "", rep.op_class) if tc > 0 else "non-compute"

        slot = buckets.setdefault(component, {
            "flops_per_step": 0.0,
            "final_ms": 0.0,
            "sol_math_ms": 0.0,
            "ops": [],
        })
        slot["flops_per_step"] += flops
        slot["final_ms"] += final_ms
        slot["sol_math_ms"] += sol_math_ms
        slot["ops"].append({
            "op_name": op_name,
            "op_class": rep.op_class,
            "flops": flops,
            "final_ms": final_ms,
            "sol_math_ms": sol_math_ms,
            "tc_flops": tc,
        })

    # Derived per-component metrics.
    for slot in buckets.values():
        fm = slot["final_ms"]
        sm = slot["sol_math_ms"]
        fl = slot["flops_per_step"]
        # Effective TFLOPS = flops / final_s / 1e12 = flops / final_ms / 1e9.
        slot["tflops_effective"] = (fl / fm / 1e9) if fm > 0 else 0.0
        # Theoretical (flops-weighted) tc_flops = flops / sol_math_s / 1e12.
        slot["tflops_theoretical_weighted"] = (fl / sm / 1e9) if sm > 0 else 0.0
        slot["mfu"] = (sm / fm) if fm > 0 else 0.0
    return buckets


def flops_breakdown_by_category(
    entries: Iterable[TraceEntry],
) -> dict[str, dict[str, Any]]:
    """Coarse category-level FLOPs summary aligned with sum_latency_by_category."""
    by_op = _per_op_mean(entries)
    rep_by_op: dict[str, TraceEntry] = {}
    for e in entries:
        rep_by_op.setdefault(e.op_name or "", e)
    totals: dict[str, dict[str, Any]] = {}
    for op_name, data in by_op.items():
        rep = rep_by_op.get(op_name)
        if rep is None:
            continue
        bucket = _op_class_to_bucket(rep.op_class or "Other")
        flops = _entry_math_flops(rep, float(data["sol_math_mean"]))
        slot = totals.setdefault(bucket, {"flops_per_step": 0.0, "op_count": 0})
        slot["flops_per_step"] += flops
        slot["op_count"] += 1
    return totals


def _lookup_peak_tc_flops(cfg: RunConfig) -> tuple[float, str]:
    """Read baseline peak tc_flops (FLOPS) from system_spec for cfg.quant.

    Returns ``(flops_per_second, quant_key_used)``. Falls back to 0.0 on error.
    """
    try:
        version = cfg.backend_version or get_latest_database_version(cfg.system, cfg.backend)
        db = get_database(cfg.system, cfg.backend, version)
        if db is None:
            return 0.0, ""
        spec = db.system_spec
    except Exception:
        return 0.0, ""

    resolved = resolve_quant(cfg.quant, cfg.quant_overrides())
    gemm_name = str(resolved["gemm_quant_mode"].name).lower()
    if "fp4" in gemm_name:
        field, key = "fp4_tc_flops", "fp4"
    elif "fp8" in gemm_name:
        field, key = "fp8_tc_flops", "fp8"
    elif "int8" in gemm_name:
        field, key = "int8_tc_flops", "int8"
    else:
        field, key = "float16_tc_flops", "bf16/fp16"
    val = _get_spec_field(spec, f"gpu.{field}")
    if val is None:
        val = _get_spec_field(spec, "gpu.float16_tc_flops")
        if val is not None:
            key = "bf16/fp16 (fallback)"
    return float(val or 0.0), key


def tps_from_flops(run: PhaseRun) -> dict[str, Any]:
    """Derive per-GPU TPS from FLOPs breakdown and compare to simulated TPS.

    Identity under SOL: ``tps_theoretical == tps_simulated`` (both reduce to
    ``tokens_per_step / final_ms_per_step * 1000``). Any delta highlights
    OverlapOp folding or communications that carry final_ms but no FLOPs.
    """
    mfu_agg = mfu_from_trace(run.tracer.entries)
    breakdown = flops_breakdown_by_component(run.tracer.entries)
    total_flops = sum(float(v["flops_per_step"]) for v in breakdown.values())
    total_sol_math = float(mfu_agg["total_sol_math_ms"])  # ms
    total_final = float(mfu_agg["total_final_ms"])         # ms

    bs = int(run.cfg.batch_size)
    isl = int(run.cfg.isl)
    if run.phase == "prefill":
        tokens_per_step = bs * isl
    else:
        tokens_per_step = bs

    flops_per_token = (total_flops / tokens_per_step) if tokens_per_step > 0 else 0.0
    peak_weighted = (total_flops / (total_sol_math / 1000.0)) if total_sol_math > 0 else 0.0
    peak_baseline, peak_baseline_key = _lookup_peak_tc_flops(run.cfg)
    mfu = float(mfu_agg["mfu"])
    tps_theoretical = (peak_weighted * mfu / flops_per_token) if flops_per_token > 0 else 0.0

    summary_df = run.summary.get_summary_df()
    srow = summary_df.iloc[0] if summary_df is not None and not summary_df.empty else None
    if run.phase == "prefill":
        seq_s = float(srow["seq/s"]) if srow is not None and "seq/s" in srow.index else 0.0
        num_gpus = max(1, run.cfg.tp * run.cfg.dp * run.cfg.moe_tp)
        tps_sim = seq_s * isl / num_gpus
    else:
        tps_sim = float(srow["tokens/s/gpu"]) if srow is not None and "tokens/s/gpu" in srow.index else 0.0

    delta_pct = ((tps_theoretical - tps_sim) / tps_sim * 100.0) if tps_sim > 0 else 0.0
    return {
        "phase": run.phase,
        "total_flops_per_step": total_flops,
        "total_final_ms": total_final,
        "total_sol_math_ms": total_sol_math,
        "tokens_per_step_per_gpu": tokens_per_step,
        "flops_per_token_per_gpu": flops_per_token,
        "peak_weighted": peak_weighted,
        "peak_baseline": peak_baseline,
        "peak_baseline_key": peak_baseline_key,
        "discount_mfu": mfu,
        "tps_theoretical": tps_theoretical,
        "tps_simulated": tps_sim,
        "delta_pct": delta_pct,
    }


# ────────────────────────────────────────────────────────────────────────
# Markdown renderers (each returns a string section ready to join)
# ────────────────────────────────────────────────────────────────────────


def _h(level: int, num: int | None, title: str) -> str:
    """Render a heading at the given level.

    Single-system reports use level=1 (flat ``#`` with numbers, e.g. ``# 1. 配置``)
    per the user's preferred style. Multi-system comparison reports use
    level=2 per-system content so there's a visible umbrella (``# 系统 h20 详细拆解``
    with ``## 1. 配置`` inside).
    """
    prefix = f"{num}. " if num is not None else ""
    return f"{'#' * level} {prefix}{title}"


# Backwards-compat alias so external callers keep working.
def _numbered(num: int | None, title: str) -> str:
    return _h(1, num, title)


def _hw_spec_table_for_cfg(cfg: RunConfig) -> str:
    """Render a compact 'key hardware spec' table for this run's system.

    Pulls from the loaded ``PerfDatabase.system_spec`` YAML so the numbers
    always match what the simulation actually saw.
    """
    try:
        version = cfg.backend_version or get_latest_database_version(cfg.system, cfg.backend)
        db = get_database(cfg.system, cfg.backend, version)
        if db is None:
            return ""
        spec = db.system_spec
    except Exception:
        return ""

    rows = []
    for dotted, label, unit in _HW_FIELDS_COMPARE:
        v = _get_spec_field(spec, dotted)
        if v is None:
            continue
        rows.append(f"| {label} | {_fmt_spec(v, unit)} |")
    if not rows:
        return ""
    return (
        "| 指标 | 值 |\n"
        "|---|---|\n"
        + "\n".join(rows) + "\n"
    )


def render_config_section(cfg: RunConfig, *, num: int | None = None,
                          heading_level: int = 1) -> str:
    resolved = resolve_quant(cfg.quant, cfg.quant_overrides())
    quant_table = (
        "| 维度 | 量化模式 |\n|---|---|\n"
        f"| gemm    | `{resolved['gemm_quant_mode'].name}` |\n"
        f"| moe     | `{resolved['moe_quant_mode'].name}` |\n"
        f"| kvcache | `{resolved['kvcache_quant_mode'].name}` |\n"
        f"| fmha    | `{resolved['fmha_quant_mode'].name}` |\n"
        f"| comm    | `{resolved['comm_quant_mode'].name}` |\n"
    )
    hw_table = _hw_spec_table_for_cfg(cfg)
    hw_block = (
        f"\n{_h(heading_level + 1, None, '关键硬件规格(来自 system YAML)')}\n\n{hw_table}\n"
        if hw_table else ""
    )
    if cfg.prefix > 0 and cfg.isl > 0:
        hit_pct = cfg.prefix / cfg.isl * 100
        prefix_line = (
            f"- **KV cache prefix(命中复用)**:prefix={cfg.prefix} tokens "
            f"(≈ {hit_pct:.1f}% of ISL,prefill 实际只需为 ISL−prefix={cfg.isl - cfg.prefix} 个 token 算 context;"
            f"decode 阶段 KV 长度仍按完整序列计)\n"
        )
    else:
        prefix_line = ""
    return (
        f"{_h(heading_level, num, '配置')}\n\n"
        f"- **系统**:`{cfg.system}`\n"
        f"- **模型**:`{cfg.model}`\n"
        f"- **并行度**:TP={cfg.tp}, DP={cfg.dp}, EP={cfg.ep}, "
        f"MoE-TP={cfg.moe_tp}, PP={cfg.pp}  → 单 worker 用 **{cfg.tp * cfg.dp * cfg.moe_tp} 张** GPU\n"
        f"- **shape**:ISL={cfg.isl}, OSL={cfg.osl}, BS={cfg.batch_size}\n"
        f"{prefix_line}"
        f"- **数据库模式**:`{cfg.db_mode.upper()}`\n"
        f"- **后端**:`{cfg.backend}`(版本 `{cfg.backend_version or 'latest'}`)\n"
        f"{hw_block}\n"
        f"{_h(heading_level + 1, None, '量化配置')}\n\n"
        f"预设 baseline:`{cfg.quant}`,生效模式:\n\n{quant_table}"
    )


def render_end_to_end(run: PhaseRun, *, num: int | None = None,
                      heading_level: int = 1) -> str:
    summary_df = run.summary.get_summary_df()
    row = summary_df.iloc[0] if summary_df is not None and not summary_df.empty else None
    ttft = float(row["ttft"]) if row is not None and "ttft" in row.index else 0.0
    tpot = float(row["tpot"]) if row is not None and "tpot" in row.index else 0.0
    tsg = float(row["tokens/s/gpu"]) if row is not None and "tokens/s/gpu" in row.index else 0.0
    mfu = mfu_from_trace(run.tracer.entries)

    m = run.memory
    cap = run.mem_capacity_gib

    phase_cn = "prefill" if run.phase == "prefill" else "decode"

    # For prefill the "phase latency" is TTFT; for decode it's TPOT (per-step
    # average). Σ trace mean below is computed per-op-mean to match TPOT and
    # break down TPOT by component.
    if run.phase == "prefill":
        phase_row = f"| TTFT(单请求 prefill) | {ttft:.3f} ms |\n"
    else:
        phase_row = (f"| 单 decode step 延时(= TPOT) | **{tpot:.3f} ms** |\n"
                     f"| └─ Σ trace 每步均值(= TPOT, 应一致) | {mfu['total_final_ms']:.3f} ms |\n")

    return (
        f"{_h(heading_level, num, f'端到端({phase_cn})')}\n\n"
        f"| 指标 | 数值 |\n"
        f"|---|---|\n"
        f"{phase_row}"
        f"| TPOT(decode 平均每 token) | {tpot:.3f} ms |\n"
        f"| tokens/s/gpu | {tsg:.1f} |\n"
        f"| Σ sol_math(SDK 屋顶线 compute,每步) | {mfu['total_sol_math_ms']:.3f} ms |\n"
        f"| Σ sol_mem(SDK 屋顶线 memory,每步)  | {mfu['total_sol_mem_ms']:.3f} ms |\n"
        f"| MFU(Σ sol_math / 每步实测) | {mfu['mfu'] * 100:.2f}% |\n"
        f"| MBU(Σ sol_mem / 每步实测)  | {mfu['mbu'] * 100:.2f}% |\n\n"
        f"{_h(heading_level + 1, None, '显存占用(单卡)')}\n\n"
        f"| 组成 | GiB |\n"
        f"|---|---|\n"
        f"| 权重 weights      | {m.get('weights', 0):.2f} |\n"
        f"| KV cache          | {m.get('kvcache', 0):.2f} |\n"
        f"| 激活 activations  | {m.get('activations', 0):.2f} |\n"
        f"| NCCL / 其他        | {m.get('nccl', 0) + m.get('others', 0):.2f} |\n"
        f"| **合计**           | **{m.get('total', 0):.2f}** / {cap:.1f}  "
        f"({'❌ OOM(超了)' if run.oom else '✅ 装得下'}) |\n"
    )


def render_category_table(run: PhaseRun, *, num: int | None = None,
                          heading_level: int = 1) -> str:
    totals = sum_latency_by_category(run.tracer.entries)
    grand = sum(totals.values()) or 1.0
    lines = [
        f"{_h(heading_level, num, '大类耗时汇总')}\n",
        "| 算子大类 | Σ ms | 占比 | 算子数 |",
        "|---|---|---|---|",
    ]
    # Also collect counts per bucket for context.
    counts: dict[str, int] = defaultdict(int)
    for e in run.tracer.entries:
        counts[_op_class_to_bucket(e.op_class or "Other")] += 1
    for cat, ms in sorted(totals.items(), key=lambda kv: -kv[1]):
        pct = ms / grand * 100
        lines.append(f"| {_CATEGORY_CN.get(cat, cat)} | {ms:.3f} | {pct:.1f}% | {counts[cat]} |")
    lines.append(f"| **合计** | **{grand:.3f}** | 100.0% | {len(run.tracer.entries)} |")
    return "\n".join(lines) + "\n"


_CATEGORY_CN = {
    "GEMM":               "GEMM",
    "MoE Compute":        "MoE 计算",
    "MoE Communication":  "MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)",
    "Communication":      "通信(AllReduce/P2P/NCCL)",
    "Attention":          "Attention",
    "Linear Attention":   "线性 Attention(GDN/Mamba)",
    "Elementwise / Norm": "Elementwise / Norm",
    "Other":              "其他",
}


def _fmt_flops_gf(flops: float) -> str:
    """Format raw FLOPs as GFLOPs with adaptive precision."""
    gf = flops / 1e9
    if gf >= 100:
        return f"{gf:,.1f}"
    if gf >= 1:
        return f"{gf:,.3f}"
    if gf > 0:
        return f"{gf:.4f}"
    return "0"


def render_flops_breakdown(run: PhaseRun, *, num: int | None = None,
                           heading_level: int = 1) -> str:
    """Render the FLOPs-breakdown section: per-component + per-category + TPS.

    This is the opt-in body for ``--flops-break-down``. Three tables:

    1. Per-component FLOPs (uses :func:`classify_op_component`)
    2. Per-category FLOPs aggregate (coarse buckets)
    3. TPS derivation from FLOPs vs. simulated TPS (math identity under SOL)
    """
    comp = flops_breakdown_by_component(run.tracer.entries)
    cat = flops_breakdown_by_category(run.tracer.entries)
    tps = tps_from_flops(run)
    total_flops = sum(float(v["flops_per_step"]) for v in comp.values()) or 0.0
    total_final_ms = sum(float(v["final_ms"]) for v in comp.values()) or 0.0
    total_sol_math_ms = sum(float(v["sol_math_ms"]) for v in comp.values()) or 0.0
    tokens_per_step = float(tps.get("tokens_per_step_per_gpu", 0) or 0)

    out: list[str] = [f"{_h(heading_level, num, 'FLOPs 分解 & 单卡 TPS 反推')}\n\n"]
    out.append(
        "基于 SDK 恒等式 `sol_math_ms = flops / tc_flops / 1000` 反推每个 op 的 FLOPs"
        "(只对有 `hw.tc_flops` 的 compute op 有效;通信/逐元素等归入 `non-compute` 不算 FLOPs)。\n\n"
    )
    out.append(
        f"> **每 token FLOPs 换算**:当前配置 `tokens_per_step_per_gpu = {int(tokens_per_step)}` "
        f"({'bs × ISL (prefill)' if run.phase == 'prefill' else 'bs (decode)'});"
        "  `GFLOPs/tok = GFLOPs/step ÷ tokens_per_step`。\n"
        "> **TP 变化时**:trace 已按单卡视角采样(m/n/k 里已含 1/TP 切分),"
        "直接重跑 `--tp N` 即可得到对应单卡值;粗估公式(GEMM/Attention compute 部分) "
        "`flops_per_tok(TP=N) ≈ flops_per_tok(TP=1) / N`(MoE 受 EP 影响单独处理)。\n\n"
    )

    # Table 1 — per-component.
    out.append(f"{_h(heading_level + 1, None, '按组件分解(主表)')}\n\n")
    out.append("| 组件 | GFLOPs/step | GFLOPs/tok | 占比 | 实测 TFLOPS | 理论 TFLOPS | 组件内 MFU | 耗时 ms | 算子数 |\n")
    out.append("|---|---|---|---|---|---|---|---|---|\n")
    rows = sorted(comp.items(), key=lambda kv: -float(kv[1]["flops_per_step"]))
    for name, v in rows:
        fl = float(v["flops_per_step"])
        pct = (fl / total_flops * 100.0) if total_flops > 0 else 0.0
        eff = float(v.get("tflops_effective", 0.0))
        theo = float(v.get("tflops_theoretical_weighted", 0.0))
        mfu_c = float(v.get("mfu", 0.0)) * 100.0
        fm = float(v["final_ms"])
        nops = len(v.get("ops", []))
        eff_s = f"{eff:.2f}" if eff > 0 else "—"
        theo_s = f"{theo:.2f}" if theo > 0 else "—"
        mfu_s = f"{mfu_c:.2f}%" if fl > 0 else "—"
        flops_per_tok_gf = (fl / tokens_per_step / 1e9) if tokens_per_step > 0 else 0.0
        tok_s = f"{flops_per_tok_gf:.4f}" if fl > 0 else "—"
        out.append(
            f"| {name} | {_fmt_flops_gf(fl)} | {tok_s} | {pct:.1f}% | {eff_s} | {theo_s} | {mfu_s} | {fm:.3f} | {nops} |\n"
        )
    mfu_total = (total_sol_math_ms / total_final_ms * 100.0) if total_final_ms > 0 else 0.0
    eff_total = (total_flops / total_final_ms / 1e9) if total_final_ms > 0 else 0.0
    total_tok_gf = (total_flops / tokens_per_step / 1e9) if tokens_per_step > 0 else 0.0
    out.append(
        f"| **合计** | **{_fmt_flops_gf(total_flops)}** | **{total_tok_gf:.4f}** | 100.0% | **{eff_total:.2f}** | — | **{mfu_total:.2f}%** | **{total_final_ms:.3f}** | — |\n\n"
    )

    # Table 2 — per-category.
    out.append(f"{_h(heading_level + 1, None, '按大类汇总')}\n\n")
    out.append("| 算子大类 | GFLOPs/step | GFLOPs/tok | 占比 | 算子数 |\n|---|---|---|---|---|\n")
    cat_total = sum(float(v["flops_per_step"]) for v in cat.values()) or 0.0
    for bname, v in sorted(cat.items(), key=lambda kv: -float(kv[1]["flops_per_step"])):
        fl = float(v["flops_per_step"])
        pct = (fl / cat_total * 100.0) if cat_total > 0 else 0.0
        flops_per_tok_gf = (fl / tokens_per_step / 1e9) if tokens_per_step > 0 else 0.0
        tok_s = f"{flops_per_tok_gf:.4f}" if fl > 0 else "—"
        out.append(
            f"| {_CATEGORY_CN.get(bname, bname)} | {_fmt_flops_gf(fl)} | {tok_s} | {pct:.1f}% | {v['op_count']} |\n"
        )
    cat_tok_gf = (cat_total / tokens_per_step / 1e9) if tokens_per_step > 0 else 0.0
    out.append(f"| **合计** | **{_fmt_flops_gf(cat_total)}** | **{cat_tok_gf:.4f}** | 100.0% | — |\n\n")

    # Table 3 — TPS derivation.
    out.append(f"{_h(heading_level + 1, None, '单卡 TPS 反推与仿真对比')}\n\n")
    phase_cn = "prefill (bs × ISL)" if run.phase == "prefill" else "decode (bs)"
    peak_w_tflops = tps["peak_weighted"] / 1e12
    peak_b_tflops = tps["peak_baseline"] / 1e12
    flops_per_tok_gf = tps["flops_per_token_per_gpu"] / 1e9
    out.append("| 指标 | 数值 | 公式/来源 |\n|---|---|---|\n")
    out.append(f"| 每步单卡 FLOPs | {_fmt_flops_gf(tps['total_flops_per_step'])} GFLOPs | Σ 主表 |\n")
    out.append(f"| 每步单卡 tokens | {tps['tokens_per_step_per_gpu']} | {phase_cn} |\n")
    out.append(f"| 每 token 单卡 FLOPs | {flops_per_tok_gf:.4f} GFLOPs/tok | 每步 FLOPs / 每步 tokens |\n")
    out.append(f"| 单卡峰值(compute 加权) | {peak_w_tflops:.2f} TFLOPS | Σ flops / Σ sol_math_s |\n")
    pb_key = tps.get("peak_baseline_key") or ""
    out.append(f"| 单卡峰值(quant baseline `{pb_key}`) | {peak_b_tflops:.2f} TFLOPS | system_spec.gpu.*_tc_flops |\n")
    out.append(f"| 折扣系数(MFU) | {tps['discount_mfu'] * 100.0:.2f}% | mfu_from_trace |\n")
    out.append(f"| 理论单卡 TPS | {tps['tps_theoretical']:.2f} tok/s/gpu | peak × MFU / flops_per_token |\n")
    src_cn = "seq/s × ISL / num_gpus" if run.phase == "prefill" else "summary.tokens/s/gpu"
    out.append(f"| 仿真单卡 TPS | {tps['tps_simulated']:.2f} tok/s/gpu | {src_cn} |\n")
    out.append(f"| 误差 | {tps['delta_pct']:+.2f}% | (theoretical - simulated) / simulated |\n\n")
    out.append(
        "> SOL 模式下理论与仿真 TPS 数学恒等(`(peak×MFU)/flops_per_token ≡ tokens_per_step/final_ms×1000`);"
        " 误差来自 OverlapOp 折叠或通信等 op 有 `final_ms` 但无 FLOPs。\n"
    )
    return "".join(out)


def render_per_op_derivation(run: PhaseRun, *, num: int | None = None,
                             heading_level: int = 1,
                             top_k: int = 10, expand_all: bool = False) -> str:
    """Render the per-op derivation section — the authoritative breakdown.

    Each unique ``(op_name, query_fn)`` group gets a small section showing the
    SDK's exact formula text, hardware constants, input values, intermediate
    values, silicon hit / fallback, and final latency. The group multiplicity
    ``×N`` is noted when an op was queried more than once (e.g. decode stride
    samples).
    """
    groups = group_by_op(run.tracer.entries)

    # Pick top-K by per-step contribution (mean × op_scale) so the ranking
    # reflects actual TPOT contribution, not just stride-sample multiplicity.
    scored = []
    for key, entries in groups.items():
        total = sum(e.final_ms for e in entries)
        mean_single = total / len(entries)
        scale = float(getattr(entries[0], "op_scale", 1.0) or 1.0)
        per_step = mean_single * scale
        scored.append((key, entries, total, per_step))
    scored.sort(key=lambda t: -t[3])
    shown = scored if expand_all else scored[:top_k]

    out = [f"{_h(heading_level, num, '逐算子推导(Per-Op Derivation)')}\n\n"]
    out.append(
        "下面每个小节展示 SDK 内部**实际用**的公式、代入的变量值、命中的分支"
        "(SOL / EMPIRICAL / SILICON / HYBRID),以及模拟最终累加到延时字典的"
        "`final_ms`。事实来源:`src/aiconfigurator/sdk/perf_database.py` 的 "
        "`query_*` 函数,trace schema 见 `src/aiconfigurator/sdk/perf_trace.py`。\n\n"
    )
    if not expand_all and len(scored) > top_k:
        out.append(f"*(按每步对 TPOT 的贡献排序,展开前 {top_k} 个最贵的算子;"
                   f"另有 {len(scored) - top_k} 个算子未展开,需要全展开请加 `--expand-all`。)*\n\n")

    for (op_name, query_fn), entries, total_ms, per_step_ms in shown:
        e = entries[0]
        multiplicity = len(entries)
        op_scale = float(getattr(e, "op_scale", 1.0) or 1.0)
        mean_single_ms = total_ms / multiplicity
        out.append(
            f"{'#' * (heading_level + 1)} "
            f"`{op_name}`  →  `{query_fn}`\n\n"
        )
        out.append(
            f"- tracer 采样:**×{multiplicity} 次调用**,每次 final ≈ **{mean_single_ms:.6f} ms**\n"
            f"- op 层复用系数(_scale_factor):**×{op_scale:g} 层共享同 shape**  \n"
            f"- **每个 decode step 对 TPOT 的贡献** = 单次 final × 层数 = "
            f"**{per_step_ms:.4f} ms**\n"
            f"- 走的 mode:`{e.mode}`"
        )
        if e.silicon_hit is not None:
            hit_cn = "命中" if e.silicon_hit else "未命中"
            out.append(f",  silicon_hit=`{e.silicon_hit}`({hit_cn})")
        if e.fallback:
            out.append(f",  回退路径=`{e.fallback}`")
        if e.notes:
            out.append(f",  备注:*{e.notes}*")
        out.append("\n\n")

        # Inputs table.
        if e.inputs:
            out.append("**输入变量**(来自本次调用 shape/batch/并行度等)\n\n| 名称 | 值 |\n|---|---|\n")
            for k, v in e.inputs.items():
                out.append(f"| `{k}` | `{_fmt_val(v)}` |\n")
            out.append("\n")

        # Hardware constants table.
        if e.hw:
            out.append("**硬件常量** *(直接来自 `system_spec` YAML,不做任何换算)*\n\n| 名称 | 值 |\n|---|---|\n")
            for k, v in e.hw.items():
                out.append(f"| `{k}` | `{_fmt_val(v)}` |\n")
            out.append("\n")

        # Step-by-step computation: show each formula row with symbolic form,
        # substituted values, and numeric result.
        if e.formula:
            out.append(
                "**计算过程**(每步展示:符号公式 → 代入数值 → 结果)\n\n"
                "| 量 | 符号公式 | 代入数值 | 结果 |\n|---|---|---|---|\n"
            )
            lookup = _substitution_lookup(e)
            for step_name, symbolic in e.formula.items():
                substituted = _substitute_formula(symbolic, lookup)
                # Pull the numeric result from the tracer's intermediates. For
                # empirical_ms / silicon_ms which are branch-specific, fall back
                # to final_ms when that was the branch actually taken so the
                # user sees the number they care about.
                result_val = e.intermediates.get(step_name)
                if result_val is None:
                    if step_name == "empirical_ms" and e.mode == "EMPIRICAL":
                        result_val = e.final_ms
                    elif step_name == "empirical_ms" and e.fallback:
                        result_val = e.final_ms  # HYBRID fallback to empirical
                    elif step_name == "silicon_ms" and e.mode in ("SILICON", "HYBRID") and e.silicon_hit:
                        result_val = e.final_ms
                result_str = f"**{_fmt_val(result_val)}**" if result_val is not None else "—"
                out.append(f"| `{step_name}` | {symbolic} | {substituted} | {result_str} |\n")
            out.append("\n")

        out.append(
            f"**Final(单次调用)**= `{e.final_ms:.6f} ms`;  "
            f"每步贡献 = 单次 × {op_scale:g} 层 = **{per_step_ms:.4f} ms**"
        )
        if e.intermediates.get("bound"):
            out.append(f"  (瓶颈类型:`{e.intermediates['bound']}`)")
        scale = e.intermediates.get("scale_factor")
        if scale is not None and scale != 1.0:
            out.append(f",用了 empirical scale_factor = `{scale:.4g}`")
        out.append("\n\n")

    return "".join(out)


def render_magic_numbers(run: PhaseRun, *, num: int | None = None,
                         heading_level: int = 1) -> str:
    """List every magic-number constant the trace exposed in this run.

    Hardware constants come straight from the system YAML; scale factors come
    from the SDK's :func:`get_empirical` implementations. This grounds the
    report in the exact numbers the SDK is using.
    """
    # Collect unique (key, value, source) tuples across all entries.
    hw_seen: OrderedDict[str, Any] = OrderedDict()
    scale_seen: OrderedDict[str, Any] = OrderedDict()
    for e in run.tracer.entries:
        for k, v in e.hw.items():
            hw_seen.setdefault(k, v)
        sf = e.intermediates.get("scale_factor")
        if sf is not None and sf != 1.0:
            scale_seen.setdefault(f"{e.query_fn}/{e.op_name}/{e.mode}", sf)

    out = [f"{_h(heading_level, num, '魔数常量汇总(Magic Number Reference)')}\n\n"]
    out.append(f"{_h(heading_level + 1, None, '硬件常量(来自 system YAML)')}\n\n"
               "| 名称 | 值 |\n|---|---|\n")
    for k, v in hw_seen.items():
        out.append(f"| `{k}` | `{_fmt_val(v)}` |\n")
    out.append(f"\n{_h(heading_level + 1, None, '经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)')}\n\n")
    if scale_seen:
        out.append("| 触发点 | scale | 含义 |\n|---|---|---|\n")
        for k, v in scale_seen.items():
            out.append(f"| `{k}` | `{_fmt_val(v)}` | `final = sol_time / scale` |\n")
    else:
        out.append("*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*\n")
    out.append("\n")
    return "".join(out)


_HW_FIELDS_COMPARE: list[tuple[str, str, str]] = [
    # (yaml dotted path, label, unit/formatter hint)
    ("gpu.mem_capacity",        "HBM 容量",           "GiB"),
    ("gpu.mem_bw",              "HBM 带宽",           "TB/s"),
    ("gpu.float16_tc_flops",    "BF16/FP16 TFLOPS",   "TFLOPS"),
    ("gpu.fp8_tc_flops",        "FP8 TFLOPS",         "TFLOPS"),
    ("gpu.fp4_tc_flops",        "FP4 TFLOPS",         "TFLOPS"),
    ("gpu.power",               "TDP",                "W"),
    ("gpu.sm_version",          "SM 架构版本",         "raw"),
    ("node.num_gpus_per_node",  "每节点 GPU 数",       "raw"),
    ("node.intra_node_bw",      "节点内单 GPU 带宽",    "GB/s"),
    ("node.inter_node_bw",      "节点间单 GPU 带宽",    "GB/s"),
    ("node.interconnect_topology", "互联拓扑",         "raw"),
    ("node.pcie_bw",            "PCIe 带宽",           "GB/s"),
]


def _get_spec_field(spec: dict, dotted: str):
    cur = spec
    for part in dotted.split("."):
        if not isinstance(cur, dict) or part not in cur:
            return None
        cur = cur[part]
    return cur


def _fmt_spec(val, unit: str) -> str:
    if val is None:
        return "—"
    if unit == "TFLOPS":
        return f"{float(val) / 1e12:.0f} TFLOPS"
    if unit == "TB/s":
        return f"{float(val) / 1e12:.1f} TB/s"
    if unit == "GB/s":
        return f"{float(val) / 1e9:.0f} GB/s"
    if unit == "GiB":
        return f"{float(val) / (1 << 30):.0f} GiB"
    if unit == "W":
        return f"{val} W"
    return str(val)


def _ratio_str(a: float, b: float) -> str:
    """b / a as a human-readable ratio with ×."""
    if a is None or b is None:
        return "—"
    try:
        if a == 0:
            return "—"
        r = float(b) / float(a)
    except (TypeError, ValueError):
        return "—"
    return f"{r:.2f}×"


def _diagnose_category(cat_name: str, entries: list[TraceEntry]) -> dict:
    """Summarise a category's dominant hardware bottleneck across its entries.

    Returns ``{total_ms, total_sol_math, total_sol_mem, total_final,
    dominant_bound, representative_hw}``. The "dominant bound" is the most
    common value of ``intermediates.bound`` across entries in the category,
    weighted by ``final_ms`` — so a few large mem-bound ops dominate a
    category's label, not many tiny overhead-bound ones.
    """
    total_ms = 0.0
    sol_math = 0.0
    sol_mem = 0.0
    bound_weight: dict[str, float] = defaultdict(float)
    hw_any: dict = {}
    for e in entries:
        total_ms += e.final_ms
        sol_math += float(e.intermediates.get("sol_math_ms", 0.0) or 0.0)
        sol_mem += float(e.intermediates.get("sol_mem_ms", 0.0) or 0.0)
        b = str(e.intermediates.get("bound", "unknown"))
        bound_weight[b] += e.final_ms
        # Keep the representative hw from the heaviest op we've seen.
        if e.hw and (not hw_any or e.final_ms > hw_any.get("_weight", 0)):
            hw_any = dict(e.hw)
            hw_any["_weight"] = e.final_ms
    hw_any.pop("_weight", None)
    dominant_bound = max(bound_weight.items(), key=lambda kv: kv[1])[0] if bound_weight else "unknown"
    return {
        "total_ms": total_ms,
        "sol_math": sol_math,
        "sol_mem": sol_mem,
        "dominant_bound": dominant_bound,
        "hw": hw_any,
    }


def _category_entries(entries: list[TraceEntry]) -> dict[str, list[TraceEntry]]:
    by_cat: dict[str, list[TraceEntry]] = defaultdict(list)
    for e in entries:
        by_cat[_op_class_to_bucket(e.op_class or "Other")].append(e)
    return by_cat


ComponentClassifier = type(classify_op_component)  # Callable[[str, str|None], str]


def _group_entries_by_component(
    entries: list[TraceEntry],
    *,
    classifier: ComponentClassifier | None = None,
) -> dict[str, list[tuple[TraceEntry, float]]]:
    """Group trace entries by logical component with per-step-scaled ms.

    Returns ``{component -> [(representative_entry, per_step_ms), ...]}`` where
    ``per_step_ms = mean(final_ms) × op_scale`` (i.e. what the op contributes
    to TPOT across all its layers).

    *classifier* defaults to :func:`classify_op_component` (LLM / Qwen3.5).
    """
    from collections import defaultdict as _dd

    _classify = classifier or classify_op_component

    by_op = _per_op_mean(entries)
    rep_by_op: dict[str, TraceEntry] = {}
    for e in entries:
        key = e.op_name or ""
        rep_by_op[key] = e

    buckets: dict[str, list[tuple[TraceEntry, float]]] = _dd(list)
    for op_name, data in by_op.items():
        e = rep_by_op.get(op_name)
        if e is None:
            continue
        component = _classify(e.op_name or "", e.op_class)
        buckets[component].append((e, data["final_ms_mean"]))
    return dict(buckets)


def _describe_component_ops(op_entries: list[tuple[TraceEntry, float]]) -> str:
    """Render the "说明" column for a component.

    One compact line per constituent op: op_name + key SDK-grounded formula
    inputs + bound flag + per-call × layer count = per-step ms. Uses ``<br>``
    for intra-cell line breaks which both GitHub and pandoc render cleanly.
    """
    lines: list[str] = []
    for e, per_step in sorted(op_entries, key=lambda t: -t[1]):
        scale = float(getattr(e, "op_scale", 1.0) or 1.0)
        single = per_step / scale if scale > 0 else per_step
        inp = e.inputs
        bound = e.intermediates.get("bound") or "?"

        # Compact formula-like snippet per op type.
        snippet = ""
        if {"m", "n", "k"} <= inp.keys():
            snippet = f"GEMM {inp['m']}×{inp['n']}×{inp['k']} ({inp.get('quant_mode', '?')})"
        elif "num_tokens" in inp and "hidden_size" in inp and "inter_size" in inp:
            snippet = (f"MoE tok={inp['num_tokens']}·topk={inp.get('topk', '?')}, "
                       f"H={inp['hidden_size']}, I={inp['inter_size']}, "
                       f"E={inp.get('num_experts', '?')}/EP={inp.get('moe_ep_size', '?')}")
        elif {"bytes_dispatch", "bytes_combine"} <= inp.keys():
            # MoE alltoall (dispatch + combine) — query_moe_alltoall_normal/ll
            n_inter = int(inp.get("node_num", 1) or 1)
            scope = "intra" if n_inter <= 1 else f"intra+inter×{n_inter}"
            bw_intra = e.hw.get("alltoall_bw_intra_Bps") or 0
            bw_inter = e.hw.get("inter_bw_Bps") or 0
            bw_str = (f"{_fmt_compact(bw_intra)}B/s"
                      if n_inter <= 1
                      else f"{_fmt_compact(bw_intra)}B/s ∥ {_fmt_compact(bw_inter)}B/s")
            snippet = (f"MoE-AllToAll tok={inp['num_tokens']}·topk={inp.get('topk', '?')}, "
                       f"H={inp['hidden_size']}, "
                       f"D+C={_fmt_compact(inp['bytes_dispatch'])}+"
                       f"{_fmt_compact(inp['bytes_combine'])}B, "
                       f"{scope} on bw={bw_str}")
        elif "message_size_elems" in inp:
            data_b = e.intermediates.get("data_bytes", 0) or 0
            snippet = (f"{inp.get('operation', 'comm')} {inp.get('num_gpus', '?')}-way, "
                       f"{_fmt_compact(data_b)}B on bw="
                       f"{_fmt_compact(e.hw.get('p2p_bw_Bps') or e.hw.get('effective_bw_Bps') or 0)}B/s")
        elif "b" in inp and "s" in inp:
            snippet = (f"attn b={inp['b']} s={inp['s']} "
                       f"n={inp.get('n', '?')}/n_kv={inp.get('n_kv', '?')} "
                       f"h={inp.get('head_size', '?')}")
        elif "mem_bytes" in inp:
            snippet = f"mem-op {_fmt_compact(inp['mem_bytes'])}B"
        elif "batch_size" in inp and inp.get("kernel_source"):
            snippet = f"{inp['kernel_source']} bs={inp['batch_size']}, s={inp.get('seq_len')}"
        else:
            snippet = ", ".join(f"{k}={_fmt_compact(v)}" for k, v in list(inp.items())[:3])

        scale_note = ""
        sf = e.intermediates.get("scale_factor", 1.0)
        if sf not in (None, 1.0):
            scale_note = f", empirical ÷{sf:.2g}"

        lines.append(
            f"`{e.op_name}` ({e.query_fn}, {bound}{scale_note}): {snippet}  "
            f"→ 单次 **{single:.4f} ms** × {int(scale) if scale.is_integer() else scale:g} 层 "
            f"= **{per_step:.3f} ms**"
        )
    return "<br>".join(lines) if lines else "—"


def _per_isl_metrics(run: PhaseRun) -> dict[str, Any]:
    """One-row summary for the overview / executive tables."""
    df = run.summary.get_summary_df()
    row = df.iloc[0] if df is not None and not df.empty else None
    ttft = float(row.get("ttft", 0.0)) if row is not None else 0.0
    tpot = float(row.get("tpot", 0.0)) if row is not None else 0.0
    seq_s = float(row.get("seq/s", 0.0)) if row is not None else 0.0
    tsg_raw = float(row.get("tokens/s/gpu", 0.0)) if row is not None else 0.0
    mfu = mfu_from_trace(run.tracer.entries)

    # Prefill: SDK's tokens_s_gpu for static_ctx counts only the first token,
    # which is misleading; use ISL-tokens-per-second-per-GPU instead.
    cfg = run.cfg
    num_gpus = cfg.tp * cfg.dp * cfg.moe_tp
    if run.phase == "prefill":
        tokens_s_gpu = seq_s * cfg.isl / max(num_gpus, 1)
    else:
        tokens_s_gpu = tsg_raw

    # Comm vs compute share from the component classifier.
    buckets = _group_entries_by_component(run.tracer.entries)
    comm_ms = sum(sum(ms for _, ms in v) for k, v in buckets.items()
                  if "AlltoAll" in k or "AllReduce" in k)
    total_ms = sum(sum(ms for _, ms in v) for v in buckets.values())
    return {
        "isl": cfg.isl,
        "system": cfg.system,
        "db_mode": cfg.db_mode,
        "batch_size": cfg.batch_size,
        "quant": cfg.quant,
        "ttft_ms": ttft,
        "tpot_ms": tpot,
        "tokens_s_gpu": tokens_s_gpu,
        "tokens_s_gpu_raw": tsg_raw,
        "mfu": mfu["mfu"],
        "mbu": mfu["mbu"],
        "comm_ratio": comm_ms / total_ms if total_ms > 0 else 0.0,
        "mem_total_gib": run.memory.get("total", 0),
        "mem_cap_gib": run.mem_capacity_gib,
        "oom": run.oom,
    }


def render_multi_isl_overview(runs: list[PhaseRun], *,
                              heading_level: int = 2) -> str:
    """Per-ISL × (system, db_mode) overview table.

    One row per ISL; one column group per (system, db_mode).
    Compact: BS + latency + tok/s/gpu only.
    """
    if not runs:
        return ""
    metrics = [_per_isl_metrics(r) for r in runs]
    isl_values = sorted(set(m["isl"] for m in metrics))
    combos = []
    seen: set[tuple[str, str]] = set()
    for m in metrics:
        key = (m["system"], m["db_mode"])
        if key not in seen:
            seen.add(key)
            combos.append(key)

    phase = runs[0].phase
    lat_label = "TTFT" if phase == "prefill" else "TPOT"
    lat_key = "ttft_ms" if phase == "prefill" else "tpot_ms"

    header_top = ["ISL"]
    header_sub = ["---"]
    for sys_name, db in combos:
        prefix = f"`{sys_name}` ({db.upper()})"
        header_top += [f"{prefix} BS", f"{prefix} {lat_label} ms",
                       f"{prefix} tok/s/gpu"]
        header_sub += ["---", "---", "---"]
    lines = [f"{'#' * heading_level} 各 ISL × 卡型/模式 总览\n"]
    lines.append("| " + " | ".join(header_top) + " |")
    lines.append("| " + " | ".join(header_sub) + " |")
    for isl in isl_values:
        row = [str(isl)]
        for sys_name, db in combos:
            m = next((x for x in metrics if x["isl"] == isl
                      and x["system"] == sys_name and x["db_mode"] == db), None)
            if m is None:
                row += ["—"] * 3
            else:
                row += [
                    str(m["batch_size"]),
                    f"{m[lat_key]:.1f}",
                    f"**{m['tokens_s_gpu']:.0f}**",
                ]
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines) + "\n"


def render_executive_summary(runs: list[PhaseRun], *,
                             heading_level: int = 1,
                             failed: list[tuple[RunConfig, str]] | None = None,
                             ) -> str:
    """Executive summary with two tables:
    1. Compact tok/s/gpu table (easy to scan across configs)
    2. Detailed table with TPOT/TTFT, MFU, MBU, comm%
    Failed entries (e.g. PPU systems without FP8) are shown inline.
    """
    if not runs and not failed:
        return ""
    metrics = [_per_isl_metrics(r) for r in runs]
    isl_values = sorted(set(m["isl"] for m in metrics))
    if failed:
        for cfg, _ in failed:
            if cfg.isl not in isl_values:
                isl_values.append(cfg.isl)
        isl_values = sorted(set(isl_values))
    combos = []
    seen: set[tuple[str, str]] = set()
    for m in metrics:
        key = (m["system"], m["db_mode"])
        if key not in seen:
            seen.add(key)
            combos.append(key)

    cfg0 = runs[0].cfg if runs else (failed[0][0] if failed else None)
    if cfg0 is None:
        return ""
    phase = runs[0].phase if runs else "decode"
    phase_cn = "prefill" if phase == "prefill" else "decode"
    lat_label = "TTFT" if phase == "prefill" else "TPOT"
    lat_key = "ttft_ms" if phase == "prefill" else "tpot_ms"

    lines = [f"{'#' * heading_level} 执行总结 ({phase_cn})\n"]
    lines.append(
        f"> **模型**:{cfg0.model}  **并行**:TP={cfg0.tp} DP={cfg0.dp} "
        f"EP={cfg0.ep} MoE-TP={cfg0.moe_tp}  **量化 baseline**:`{cfg0.quant}` "
        f"(per-system 实际见下面的 `preset` 行)\n"
    )

    # ── Table 1: compact tok/s/gpu ──
    hdr1 = ["卡型", "模式"]
    for isl in isl_values:
        hdr1 += [f"ISL={isl} BS", f"ISL={isl} {lat_label}",
                 f"ISL={isl} tok/s/gpu"]
    lines.append("| " + " | ".join(hdr1) + " |")
    lines.append("| " + " | ".join(["---"] * len(hdr1)) + " |")
    for sys_name, db in combos:
        row = [f"`{sys_name}`", f"`{db.upper()}`"]
        for isl in isl_values:
            m = next((x for x in metrics if x["isl"] == isl
                      and x["system"] == sys_name and x["db_mode"] == db), None)
            if m is None:
                row += ["—"] * 3
            else:
                row += [
                    str(m["batch_size"]),
                    f"{m[lat_key]:.1f} ms",
                    f"**{m['tokens_s_gpu']:.0f}**",
                ]
        lines.append("| " + " | ".join(row) + " |")
    if failed:
        failed_sys_seen: set[str] = set()
        for cfg, reason in failed:
            if cfg.system in failed_sys_seen:
                continue
            failed_sys_seen.add(cfg.system)
            if (cfg.system, cfg.db_mode) in seen:
                continue
            row = [f"`{cfg.system}`", f"`{cfg.db_mode.upper()}`"]
            row += [f"**{reason}**"] + ["—"] * (len(isl_values) * 3 - 1)
            lines.append("| " + " | ".join(row) + " |")
    lines.append("")

    # ── Table 2: detailed metrics ──
    lines.append(f"{'#' * (heading_level + 1)} 详细指标\n")
    hdr2 = ["卡型", "模式"]
    for isl in isl_values:
        hdr2 += [f"ISL={isl} MFU", f"ISL={isl} MBU", f"ISL={isl} comm%"]
    lines.append("| " + " | ".join(hdr2) + " |")
    lines.append("| " + " | ".join(["---"] * len(hdr2)) + " |")
    for sys_name, db in combos:
        row = [f"`{sys_name}`", f"`{db.upper()}`"]
        for isl in isl_values:
            m = next((x for x in metrics if x["isl"] == isl
                      and x["system"] == sys_name and x["db_mode"] == db), None)
            if m is None:
                row += ["—"] * 3
            else:
                row += [
                    f"{m['mfu'] * 100:.1f}%",
                    f"{m['mbu'] * 100:.1f}%",
                    f"{m['comm_ratio'] * 100:.0f}%",
                ]
        lines.append("| " + " | ".join(row) + " |")
    lines.append("")
    lines.append("> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)\n"
                 "> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)\n"
                 "> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。\n")
    return "\n".join(lines) + "\n"


def render_decode_compact_summary(
    runs: list[PhaseRun],
    *,
    heading_level: int = 1,
    failed: list[tuple[RunConfig, str]] | None = None,
) -> str:
    """Compact decode summary: one row per system with BS, tok/s/gpu, MFU, vs H20 per ISL."""
    if not runs and not failed:
        return ""
    metrics = [_per_isl_metrics(r) for r in runs]
    isl_values = sorted(set(m["isl"] for m in metrics))
    if failed:
        for cfg, _ in failed:
            if cfg.isl not in isl_values:
                isl_values.append(cfg.isl)
        isl_values = sorted(set(isl_values))

    combos: list[tuple[str, str]] = []
    seen: set[tuple[str, str]] = set()
    for m in metrics:
        key = (m["system"], m["db_mode"])
        if key not in seen:
            seen.add(key)
            combos.append(key)

    h20_by_isl: dict[tuple[int, str], float] = {}
    for m in metrics:
        if m["system"] == "h20":
            h20_by_isl[(m["isl"], m["db_mode"])] = m["tokens_s_gpu"]

    cfg0 = runs[0].cfg if runs else (failed[0][0] if failed else None)
    if cfg0 is None:
        return ""

    def _isl_label(isl: int) -> str:
        if isl >= 1000 and isl % 1000 == 0:
            return f"{isl // 1000}k"
        return str(isl)

    lines = [f"{'#' * heading_level} 紧凑汇总\n"]
    lines.append(f"> **模型**:{cfg0.model}  **量化**:`{cfg0.quant}`\n")

    hdr = ["卡型", "模式", "并行(TP/DP/EP)"]
    for isl in isl_values:
        label = _isl_label(isl)
        hdr += [f"ISL={label} BS", f"ISL={label} tok/s/gpu",
                f"ISL={label} MFU", f"ISL={label} vs H20"]
    lines.append("| " + " | ".join(hdr) + " |")
    lines.append("| " + " | ".join(["---"] * len(hdr)) + " |")

    for sys_name, db in combos:
        sys_metrics = [m for m in metrics if m["system"] == sys_name and m["db_mode"] == db]
        if sys_metrics:
            first = next(r for r in runs if r.cfg.system == sys_name and r.cfg.db_mode == db)
            par_str = f"{first.cfg.tp}/{first.cfg.dp}/{first.cfg.ep}"
        else:
            par_str = "—"
        row = [f"`{sys_name}`", f"`{db.upper()}`", par_str]
        for isl in isl_values:
            m = next((x for x in sys_metrics if x["isl"] == isl), None)
            if m is None:
                row += ["—"] * 4
            else:
                tsg = m["tokens_s_gpu"]
                h20_ref = h20_by_isl.get((isl, db))
                vs_h20 = f"{tsg / h20_ref:.2f}x" if h20_ref else "—"
                row += [
                    str(m["batch_size"]),
                    f"**{tsg:.0f}**",
                    f"{m['mfu'] * 100:.1f}%",
                    vs_h20,
                ]
        lines.append("| " + " | ".join(row) + " |")

    if failed:
        failed_sys_seen: set[str] = set()
        for cfg, reason in failed:
            if cfg.system in failed_sys_seen:
                continue
            failed_sys_seen.add(cfg.system)
            if (cfg.system, cfg.db_mode) in seen:
                continue
            row = [f"`{cfg.system}`", f"`{cfg.db_mode.upper()}`", "—"]
            row += [f"**{reason}**"] + ["—"] * (len(isl_values) * 4 - 1)
            lines.append("| " + " | ".join(row) + " |")

    lines.append("")
    return "\n".join(lines) + "\n"


def render_prefill_compact_summary(
    runs: list[PhaseRun],
    *,
    heading_level: int = 1,
    failed: list[tuple[RunConfig, str]] | None = None,
) -> str:
    """Compact prefill summary: one row per system with BS, TTFT, tok/s/gpu, MFU, vs H20 per ISL."""
    if not runs and not failed:
        return ""
    metrics = [_per_isl_metrics(r) for r in runs]
    isl_values = sorted(set(m["isl"] for m in metrics))
    if failed:
        for cfg, _ in failed:
            if cfg.isl not in isl_values:
                isl_values.append(cfg.isl)
        isl_values = sorted(set(isl_values))

    combos: list[tuple[str, str]] = []
    seen: set[tuple[str, str]] = set()
    for m in metrics:
        key = (m["system"], m["db_mode"])
        if key not in seen:
            seen.add(key)
            combos.append(key)

    h20_by_isl: dict[tuple[int, str], float] = {}
    for m in metrics:
        if m["system"] == "h20":
            h20_by_isl[(m["isl"], m["db_mode"])] = m["tokens_s_gpu"]

    cfg0 = runs[0].cfg if runs else (failed[0][0] if failed else None)
    if cfg0 is None:
        return ""

    def _isl_label(isl: int) -> str:
        if isl >= 1000 and isl % 1000 == 0:
            return f"{isl // 1000}k"
        return str(isl)

    lines = [f"{'#' * heading_level} 紧凑汇总\n"]
    lines.append(f"> **模型**:{cfg0.model}  **量化**:`{cfg0.quant}`\n")

    hdr = ["卡型", "模式", "并行(TP/DP/EP)"]
    for isl in isl_values:
        label = _isl_label(isl)
        hdr += [f"ISL={label} BS", f"ISL={label} TTFT",
                f"ISL={label} tok/s/gpu", f"ISL={label} MFU",
                f"ISL={label} vs H20"]
    lines.append("| " + " | ".join(hdr) + " |")
    lines.append("| " + " | ".join(["---"] * len(hdr)) + " |")

    for sys_name, db in combos:
        sys_metrics = [m for m in metrics if m["system"] == sys_name and m["db_mode"] == db]
        if sys_metrics:
            first = next(r for r in runs if r.cfg.system == sys_name and r.cfg.db_mode == db)
            par_str = f"{first.cfg.tp}/{first.cfg.dp}/{first.cfg.ep}"
        else:
            par_str = "—"
        row = [f"`{sys_name}`", f"`{db.upper()}`", par_str]
        for isl in isl_values:
            m = next((x for x in sys_metrics if x["isl"] == isl), None)
            if m is None:
                row += ["—"] * 5
            else:
                tsg = m["tokens_s_gpu"]
                ttft = m["ttft_ms"]
                h20_ref = h20_by_isl.get((isl, db))
                vs_h20 = f"{tsg / h20_ref:.2f}x" if h20_ref else "—"
                if ttft >= 1000:
                    ttft_str = f"{ttft / 1000:.2f}s"
                else:
                    ttft_str = f"{ttft:.0f}ms"
                row += [
                    str(m["batch_size"]),
                    ttft_str,
                    f"**{tsg:.0f}**",
                    f"{m['mfu'] * 100:.1f}%",
                    vs_h20,
                ]
        lines.append("| " + " | ".join(row) + " |")

    if failed:
        failed_sys_seen: set[str] = set()
        for cfg, reason in failed:
            if cfg.system in failed_sys_seen:
                continue
            failed_sys_seen.add(cfg.system)
            if (cfg.system, cfg.db_mode) in seen:
                continue
            row = [f"`{cfg.system}`", f"`{cfg.db_mode.upper()}`", "—"]
            row += [f"**{reason}**"] + ["—"] * (len(isl_values) * 5 - 1)
            lines.append("| " + " | ".join(row) + " |")

    lines.append("")
    return "\n".join(lines) + "\n"


def render_comm_vs_compute_summary(runs: list[PhaseRun], *,
                                   heading_level: int = 2) -> str:
    """Per-system per-ISL comm vs compute latency table (like the
    '通信 vs 计算汇总' block in the reference report)."""
    if not runs:
        return ""
    from collections import defaultdict as _dd
    data = _dd(list)  # key: (system, db_mode) -> list of (isl, comm, compute, total)
    for r in runs:
        buckets = _group_entries_by_component(r.tracer.entries)
        comm_ms = sum(sum(ms for _, ms in v) for k, v in buckets.items()
                      if "AlltoAll" in k or "AllReduce" in k or "Communication" in k or "Comm" in k)
        total_ms = sum(sum(ms for _, ms in v) for v in buckets.values())
        compute_ms = total_ms - comm_ms
        key = (r.cfg.system, r.cfg.db_mode)
        data[key].append((r.cfg.isl, comm_ms, compute_ms, total_ms))

    lines = [f"{'#' * heading_level} 通信 vs 计算汇总\n"]
    for (sys_name, db), rows in data.items():
        lines.append(f"\n**`{sys_name}` ({db.upper()})**:\n")
        lines.append("| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |")
        lines.append("|---|---|---|---|---|---|")
        for isl, comm, compute, total in sorted(rows):
            if total == 0:
                continue
            ratio = comm / compute if compute > 0 else float("inf")
            lines.append(
                f"| {isl} | {comm:.2f} | {comm/total*100:.1f}% | {compute:.2f} "
                f"| {compute/total*100:.1f}% | {ratio:.2f}× |"
            )
    lines.append("")
    return "\n".join(lines) + "\n"


def render_per_isl_detailed_breakdown(run: PhaseRun, *,
                                      heading_level: int = 2) -> str:
    """For one (system, db_mode, ISL, BS) run, render a component-level
    breakdown table that mirrors the style in the user-provided report:

      | 组件 | 延迟 (ms) | 占比 | 说明 |

    Where "说明" lists each constituent op (from the SDK tracer) with its
    per-call ms, layer count, and total per-step contribution.
    """
    buckets = _group_entries_by_component(run.tracer.entries)
    total = sum(sum(ms for _, ms in items) for items in buckets.values())
    if total == 0:
        return ""

    cfg = run.cfg
    df = run.summary.get_summary_df()
    row = df.iloc[0] if df is not None and not df.empty else None
    ttft_or_tpot_ms = 0.0
    if row is not None:
        ttft_or_tpot_ms = float(row.get("ttft", 0.0)) if run.phase == "prefill" else float(row.get("tpot", 0.0))
    latency_label = "TTFT" if run.phase == "prefill" else "TPOT"

    heading = (f"{'#' * heading_level} ISL={cfg.isl}, `{cfg.system}` "
               f"({cfg.db_mode.upper()}), BS={cfg.batch_size}, "
               f"{latency_label}={ttft_or_tpot_ms:.1f} ms")

    lines = [heading, ""]
    lines.append("| 组件 | 延迟 (ms) | 占比 | 说明 |")
    lines.append("|---|---|---|---|")

    # Compute comm/compute aggregates for the footer note.
    comm_ms = 0.0
    compute_ms = 0.0

    def _is_comm(comp: str) -> bool:
        return ("AlltoAll" in comp) or ("AllReduce" in comp) or ("Communication" in comp) or ("Comm" in comp)

    # Emit in the canonical order; unknown components (prefixed "* ") last.
    ordered_components = [c for c in COMPONENT_ORDER if c in buckets]
    extra = sorted(c for c in buckets if c not in COMPONENT_ORDER)
    for component in ordered_components + extra:
        items = buckets[component]
        comp_ms = sum(ms for _, ms in items)
        pct = comp_ms / total * 100 if total > 0 else 0.0
        if _is_comm(component):
            comm_ms += comp_ms
        else:
            compute_ms += comp_ms
        desc = _describe_component_ops(items)
        lines.append(f"| {component} | {comp_ms:.3f} | {pct:.1f}% | {desc} |")
    lines.append(f"| **总计** | **{total:.3f}** | **100%** | |")
    lines.append("")
    if total > 0:
        ratio = comm_ms / compute_ms if compute_ms > 0 else float("inf")
        lines.append(
            f"> 通信合计:{comm_ms:.2f} ms({comm_ms/total*100:.1f}%)  — "
            f"计算合计:{compute_ms:.2f} ms({compute_ms/total*100:.1f}%)  — "
            f"通信/计算 = {ratio:.2f}×"
        )
    # OverlapOp 折叠说明:显示每个并行 op 的 max(a, b) 选择,以及被 max 遮蔽
    # (即未计入上表) 的 loser-group 成员及其合计耗时。读者据此理解 parallel
    # 路径的"影子成本"而不让其污染 Σ 总计。
    overlap_info = _overlap_group_totals(run.tracer.entries)
    if overlap_info:
        lines.append("")
        lines.append("> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):")
        for parent, info in sorted(overlap_info.items()):
            a_ms = info["a_ms"]
            b_ms = info["b_ms"]
            loser = info["loser"]
            loser_ms = info["loser_ms"]
            loser_ops = ", ".join(sorted(info["loser_op_names"])) or "(无)"
            lines.append(
                f"> - `{parent}`: group_a={a_ms:.3f} ms, group_b={b_ms:.3f} ms "
                f"→ 计入 max = {info['max_ms']:.3f} ms;"
                f"被遮蔽的 group_{loser}({loser_ms:.3f} ms)未计入上表,成员: {loser_ops}"
            )
    lines.append("")
    return "\n".join(lines)


def render_cross_system_comparison(
    runs: list[PhaseRun], *, num: int | None = None,
    slo_info: list[dict] | None = None,
) -> str:
    """Render a multi-system comparison block.

    Takes one :class:`PhaseRun` per system (same phase / ISL / batch / quant /
    db_mode otherwise — the caller is responsible for that invariant) and
    emits a level-1 "对比总览" section with:

    - Hardware spec table (HBM bw/cap, tc_flops at FP8/FP16, interconnect BWs,
      topology), with pairwise ratios against the first system so readers see
      "h200 vs h20: mem_bw 1.0×, FP8 flops 6.7×".
    - End-to-end metrics table (Σ final_ms, TTFT/TPOT, MFU, MBU, Σ sol_math,
      Σ sol_mem, memory total) side-by-side.
    - Category latency table side-by-side with delta ms + ratio.
    - 瓶颈与根因 narrative: for the two or three categories with the largest
      cross-system delta, explain which hardware axis (mem_bw / tc_flops /
      intra_node_bw / inter_node_bw) the gap most plausibly tracks, using the
      dominant-bound flag the SDK already tagged on each trace entry.

    ``slo_info`` is an optional list aligned with ``runs``; each entry is a
    dict like ``{"max_bs": 237, "tpot_ms": 44.6, "tokens_s_gpu": 5318.4}``
    or ``None``. When present, a "SLO / max-batch 对比" sub-table is added.
    """
    if len(runs) < 2:
        return ""

    out: list[str] = [f"{_h(1, num, '系统对比总览')}\n\n"]

    systems = [r.cfg.system for r in runs]
    base = runs[0]
    base_sys = base.cfg.system

    # ── 1.1 Hardware specs ───────────────────────────────────────────
    db_cache: dict[str, dict] = {
        r.cfg.system: get_database(
            r.cfg.system, r.cfg.backend,
            r.cfg.backend_version or get_latest_database_version(r.cfg.system, r.cfg.backend),
        ).system_spec
        for r in runs
    }
    out.append(f"{_h(2, None, '硬件规格对比')}\n\n")
    header = "| 指标 | " + " | ".join(systems) + " | 对比(vs " + base_sys + ") |\n"
    sep = "|---|" + "---|" * len(systems) + "---|\n"
    out.append(header)
    out.append(sep)
    for dotted, label, unit in _HW_FIELDS_COMPARE:
        vals = [_get_spec_field(db_cache[s], dotted) for s in systems]
        cells = [_fmt_spec(v, unit) for v in vals]
        # Ratio column vs base
        if unit in ("TFLOPS", "TB/s", "GB/s", "GiB", "W"):
            ratios = [_ratio_str(vals[0], v) for v in vals[1:]]
            ratio_cell = ", ".join(f"{sys}={r}" for sys, r in zip(systems[1:], ratios))
        else:
            ratio_cell = "—"
        out.append(f"| {label} | " + " | ".join(cells) + f" | {ratio_cell} |\n")
    out.append("\n")

    # ── 1.2 End-to-end ──────────────────────────────────────────────
    out.append(f"{_h(2, None, '端到端对比')}\n\n")
    out.append("| 指标 | " + " | ".join(systems) + f" | 对比(vs {base_sys}) |\n")
    out.append(sep)

    def _e2e_row(label: str, values: list[float], unit: str, higher_is_better: bool) -> str:
        cells = [f"{v:{'.2f' if unit in ('%', 'GiB') else '.3f'}}{'' if unit=='' else ' '+unit}" for v in values]
        ratios = []
        for v in values[1:]:
            r = _ratio_str(values[0], v)
            # Keep just the raw ratio; interpretation depends on metric. We
            # annotate direction inline.
            ratios.append(r)
        arrow = "越高越好" if higher_is_better else "越低越好"
        ratio_cell = ", ".join(f"{s}={r}" for s, r in zip(systems[1:], ratios)) + f"  ({arrow})"
        return f"| {label} | " + " | ".join(cells) + f" | {ratio_cell} |\n"

    # Pull metrics per run.
    per = []
    for r in runs:
        mfu = mfu_from_trace(r.tracer.entries)
        df = r.summary.get_summary_df()
        row = df.iloc[0] if df is not None and not df.empty else None
        per.append({
            "ttft_ms": float(row["ttft"]) if row is not None and "ttft" in row.index else 0.0,
            "tpot_ms": float(row["tpot"]) if row is not None and "tpot" in row.index else 0.0,
            "tokens_s_gpu": float(row["tokens/s/gpu"]) if row is not None and "tokens/s/gpu" in row.index else 0.0,
            "total_final_ms": mfu["total_final_ms"],
            "total_sol_math_ms": mfu["total_sol_math_ms"],
            "total_sol_mem_ms": mfu["total_sol_mem_ms"],
            "mfu": mfu["mfu"] * 100,
            "mbu": mfu["mbu"] * 100,
            "mem_total_gib": r.memory.get("total", 0.0),
            "mem_cap_gib": r.mem_capacity_gib,
            "oom": r.oom,
        })
    # Quant preset per system — differs when the user passes `--quant best`
    # so each card runs at its own native max precision.
    quants = [r.cfg.quant for r in runs]
    iso_quant = all(q == quants[0] for q in quants)
    out.append(
        "| 量化预设(preset) | " + " | ".join(f"`{q}`" for q in quants)
        + (" | — |" if iso_quant else " | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |")
        + "\n"
    )

    # Local/global batch size per system — when batches differ (e.g. each
    # system's own SLO max_bs), this row is the single most important signal
    # that the downstream comparison is NOT iso-workload.
    local_bs = [r.cfg.batch_size for r in runs]
    global_bs = [r.cfg.batch_size * r.cfg.dp for r in runs]
    iso = all(b == local_bs[0] for b in local_bs)
    out.append(
        "| **local batch(per-DP)** | " + " | ".join(f"**{b}**" for b in local_bs) +
        (" | — |" if iso else " | ⚠️ batch 不同,下面数值非 iso-workload |") + "\n"
    )
    out.append(
        "| global batch(DP×per-DP) | " + " | ".join(f"{b}" for b in global_bs)
        + " | — |\n"
    )
    if base.phase == "prefill":
        out.append(_e2e_row("TTFT", [p["ttft_ms"] for p in per], "ms", higher_is_better=False))
        out.append(_e2e_row("TPOT(此处 osl=1 无意义)",
                            [p["tpot_ms"] for p in per], "ms", False))
    else:
        out.append(_e2e_row("单 decode step 延时(= TPOT)",
                            [p["tpot_ms"] for p in per], "ms", False))
    out.append(_e2e_row("tokens/s/gpu",         [p["tokens_s_gpu"] for p in per], "", True))
    out.append(_e2e_row("Σ sol_math(SDK 口径)", [p["total_sol_math_ms"] for p in per], "ms", False))
    out.append(_e2e_row("Σ sol_mem(SDK 口径)",  [p["total_sol_mem_ms"] for p in per], "ms", False))
    out.append(_e2e_row("MFU",                  [p["mfu"] for p in per], "%", True))
    out.append(_e2e_row("MBU",                  [p["mbu"] for p in per], "%", True))
    out.append(
        "| 显存合计 / 容量 | " +
        " | ".join(
            f"{p['mem_total_gib']:.1f} / {p['mem_cap_gib']:.0f} GiB "
            f"({'❌ OOM' if p['oom'] else '✅'})" for p in per
        ) + " | — |\n\n"
    )

    if slo_info and any(s is not None for s in slo_info):
        out.append(f"{_h(2, None, 'SLO / max-batch 对比')}\n\n")
        out.append("| 指标 | " + " | ".join(systems) + " |\n")
        out.append("|---|" + "---|" * len(systems) + "\n")
        def _slo_cell(s):
            if s is None:
                return "—"
            return (f"max_bs={s.get('max_bs','—')}  "
                    f"TPOT={s.get('tpot_ms',0):.2f}ms  "
                    f"tok/s/gpu={s.get('tokens_s_gpu',0):.1f}")
        out.append("| SLO 下最大 batch / 实测 | " +
                   " | ".join(_slo_cell(s) for s in slo_info) + " |\n\n")

    # ── 1.3 Category breakdown side-by-side ─────────────────────────
    out.append(f"{_h(2, None, '大类耗时对比')}\n\n")
    cat_totals_per_sys = [sum_latency_by_category(r.tracer.entries) for r in runs]
    all_cats = sorted(
        {c for t in cat_totals_per_sys for c in t},
        key=lambda c: -max(t.get(c, 0) for t in cat_totals_per_sys),
    )
    out.append("| 算子大类 | " + " | ".join(systems) + f" | 差值(vs {base_sys}) | 比率 |\n")
    out.append("|---|" + "---|" * len(systems) + "---|---|\n")
    for cat in all_cats:
        vals = [t.get(cat, 0.0) for t in cat_totals_per_sys]
        delta = vals[1] - vals[0] if len(vals) >= 2 else 0.0
        sign = "+" if delta > 0 else ""
        ratio = _ratio_str(vals[0], vals[1]) if len(vals) >= 2 else "—"
        cells = [f"{v:.3f} ms" for v in vals]
        out.append(
            f"| {_CATEGORY_CN.get(cat, cat)} | " + " | ".join(cells)
            + f" | {sign}{delta:.3f} ms | {ratio} |\n"
        )
    out.append("\n")

    # ── 1.4 Bottleneck + root cause (throughput-focused) ────────────
    out.append(f"{_h(2, None, '瓶颈与根因')}\n\n")

    # Per-system category diagnostics.
    per_sys_cat_diag: list[dict[str, dict]] = []
    for r in runs:
        by_cat = _category_entries(r.tracer.entries)
        per_sys_cat_diag.append({c: _diagnose_category(c, es) for c, es in by_cat.items()})

    def _spec(dotted, d):
        v = _get_spec_field(d, dotted)
        return float(v) if isinstance(v, (int, float)) else None

    def _axis_for_bound(bound: str, spec_a: dict, spec_b: dict) -> tuple[str, float | None, float | None, str | None]:
        """Return (axis_label, value_a, value_b, topology_note or None)."""
        if bound == "compute":
            a = _spec("gpu.fp8_tc_flops", spec_a) or _spec("gpu.float16_tc_flops", spec_a)
            b = _spec("gpu.fp8_tc_flops", spec_b) or _spec("gpu.float16_tc_flops", spec_b)
            return "tc_flops", a, b, None
        if bound == "memory":
            return "mem_bw", _spec("gpu.mem_bw", spec_a), _spec("gpu.mem_bw", spec_b), None
        if bound == "comm":
            top_a = _get_spec_field(spec_a, "node.interconnect_topology") or "?"
            top_b = _get_spec_field(spec_b, "node.interconnect_topology") or "?"
            note = (f"拓扑:`{base_sys}`={top_a},`{other}`={top_b}"
                    if top_a != top_b else None)
            return ("intra_node_bw",
                    _spec("node.intra_node_bw", spec_a),
                    _spec("node.intra_node_bw", spec_b),
                    note)
        return "unknown", None, None, None

    if len(runs) < 2:
        out.append("*(只有一个系统,没有可对比的基准。)*\n")
        return "".join(out)

    # ── Pivot: compare throughput per GPU under (implicit) SLO / memory
    # constraints, then explain why the slower card is slower. ─────────
    other = runs[1].cfg.system
    spec_a = db_cache[base_sys]
    spec_b = db_cache[other]
    slo_a = (slo_info[0] if slo_info and len(slo_info) > 0 else None) or {}
    slo_b = (slo_info[1] if slo_info and len(slo_info) > 1 else None) or {}

    tsg_a = per[0]["tokens_s_gpu"] or 1e-9
    tsg_b = per[1]["tokens_s_gpu"] or 1e-9
    # Identify the slower card (lower tok/s/gpu) → that's the one whose
    # throughput we're trying to explain.
    if tsg_a <= tsg_b:
        loser_sys, winner_sys = base_sys, other
        loser_idx, winner_idx = 0, 1
    else:
        loser_sys, winner_sys = other, base_sys
        loser_idx, winner_idx = 1, 0
    loser_per = per[loser_idx]
    winner_per = per[winner_idx]
    loser_slo = slo_a if loser_idx == 0 else slo_b
    winner_slo = slo_b if loser_idx == 0 else slo_a
    loser_spec = spec_a if loser_idx == 0 else spec_b
    winner_spec = spec_b if loser_idx == 0 else spec_a
    loser_run = runs[loser_idx]
    winner_run = runs[winner_idx]

    # Phase-aware labels: prefill talks about TTFT SLO, decode about TPOT SLO.
    is_prefill = base.phase == "prefill"
    slo_label = "TTFT" if is_prefill else "TPOT"
    loser_latency_ms = (loser_per.get("ttft_ms", 0) if is_prefill
                        else loser_per.get("tpot_ms", 0))

    out.append(
        f"**问题**:在 {slo_label} SLO 约束下,`{loser_sys}` 单卡吞吐"
        f"(tokens/s/gpu)= **{loser_per['tokens_s_gpu']:.1f}**,"
        f"`{winner_sys}` = **{winner_per['tokens_s_gpu']:.1f}**,后者高 "
        f"**{winner_per['tokens_s_gpu'] / max(loser_per['tokens_s_gpu'], 1e-9):.2f}×**。"
        f"问:为什么 `{loser_sys}` 吞吐更低?\n\n"
    )

    # Step 1: What limits each card's max batch?
    out.append(f"### 第一步:`{loser_sys}` 的 max batch 受什么限制?\n\n")
    limit = loser_slo.get("limit_reason")
    max_bs_loser = loser_run.cfg.batch_size
    loser_mem = loser_run.memory
    loser_cap = loser_run.mem_capacity_gib
    kv_gib = loser_mem.get("kvcache", 0)
    weights_gib = loser_mem.get("weights", 0)
    mem_total = loser_mem.get("total", 0)
    if limit == "OOM":
        out.append(
            f"- **显存限制**:`{loser_sys}` 在 bs={max_bs_loser} 时已经占用 "
            f"**{mem_total:.1f} / {loser_cap:.0f} GiB**,再加 batch 会 OOM。\n"
            f"  - weights = {weights_gib:.2f} GiB,KV cache = {kv_gib:.2f} GiB,占合计 "
            f"{(kv_gib + weights_gib) / max(mem_total, 1e-9) * 100:.0f}%\n"
            f"  - HBM 容量差异:`{loser_sys}` = {loser_cap:.0f} GiB,"
            f"`{winner_sys}` = {winner_run.mem_capacity_gib:.0f} GiB\n"
        )
    elif limit == "SLO":
        out.append(
            f"- **{slo_label} SLO 限制**:在 bs={max_bs_loser} 时 {slo_label} 已 = "
            f"**{loser_latency_ms:.2f} ms**,逼近 SLO,再加 batch 会超标。"
            f"  此时显存只占 {mem_total:.1f} / {loser_cap:.0f} GiB,HBM 还有富余 → "
            f"**瓶颈不在显存,而在延时**。\n"
        )
    elif limit == "search_upper_bound":
        out.append(f"- 没有触发 OOM 也没有触发 SLO,max batch 撞到搜索上界。\n")
    else:
        out.append(f"- limit_reason = `{limit}`\n")
    out.append("\n")

    # Step 2: Per-category latency breakdown at each card's own max_bs.
    # Show which category dominates — that's where the hw comparison matters.
    out.append(f"### 第二步:在各自 max_bs 上,哪个 stage 占了 `{loser_sys}` 的 {slo_label}?\n\n")
    loser_totals = sum_latency_by_category(runs[loser_idx].tracer.entries)
    winner_totals = sum_latency_by_category(runs[winner_idx].tracer.entries)
    loser_grand = sum(loser_totals.values()) or 1.0
    winner_grand = sum(winner_totals.values()) or 1.0
    # Sort by loser's share — we care about where loser spends its time.
    ranked_stages = sorted(loser_totals.items(), key=lambda kv: -kv[1])
    out.append(
        f"| 算子大类 | `{loser_sys}` ms(占比) | `{winner_sys}` ms(占比) |\n"
        f"|---|---|---|\n"
    )
    for cat, ms in ranked_stages:
        if ms < loser_grand * 0.01:
            continue
        w_ms = winner_totals.get(cat, 0)
        out.append(
            f"| {_CATEGORY_CN.get(cat, cat)} | {ms:.3f}  ({ms/loser_grand*100:.1f}%) "
            f"| {w_ms:.3f}  ({w_ms/winner_grand*100:.1f}%) |\n"
        )
    out.append("\n")

    # Step 3: Root cause — for each dominant stage on the loser, identify the
    # hardware axis and show the ratio. Explain how lifting that axis would
    # give loser more batch headroom / lower TPOT.
    out.append(f"### 第三步:根因 —— 哪个硬件轴让 `{loser_sys}` 受限?\n\n")
    # For the top-2 stages on loser, diagnose.
    loser_diag = per_sys_cat_diag[loser_idx]
    winner_diag = per_sys_cat_diag[winner_idx]
    cause_lines = []
    for cat, ms in ranked_stages[:3]:
        if ms < loser_grand * 0.05:
            continue
        bound = loser_diag.get(cat, {}).get("dominant_bound") or "unknown"
        axis_label, va, vb, topo_note = _axis_for_bound(bound, loser_spec, winner_spec)
        loser_val = va if loser_idx == 0 else vb
        winner_val = vb if loser_idx == 0 else va
        if not loser_val or not winner_val:
            cause_lines.append(
                f"- **{_CATEGORY_CN.get(cat, cat)}**(`{loser_sys}` 耗 {ms:.2f} ms,"
                f"占 {ms/loser_grand*100:.0f}%):主导性质 `{bound}`,无法定位硬件轴"
            )
            continue
        ratio = winner_val / loser_val
        # Counterfactual: if loser had the winner's axis value, this stage's
        # latency would shrink by ~ratio → freeing up SLO budget for more bs.
        proj_ms = ms / ratio if ratio > 0 else ms
        saved = ms - proj_ms
        cause_lines.append(
            f"- **{_CATEGORY_CN.get(cat, cat)}**(`{loser_sys}` 耗 **{ms:.2f} ms**,"
            f"占 {ms/loser_grand*100:.0f}%):主导性质 `{bound}` → 关键轴是 **`{axis_label}`**。"
            f"  `{loser_sys}` 此轴 = {_fmt_compact(loser_val)},`{winner_sys}` = "
            f"{_fmt_compact(winner_val)}(差 **{ratio:.2f}×**)。"
            f"  若 `{loser_sys}` 拥有 `{winner_sys}` 的 {axis_label},这段延时会降到 "
            f"≈ {proj_ms:.2f} ms(省 {saved:.2f} ms),{slo_label} 放松后 max batch 才能拉大。"
            + (f"  {topo_note}" if topo_note else "")
        )
    out.extend(line + "\n" for line in cause_lines)
    out.append("\n")

    if per[0]["oom"] != per[1]["oom"]:
        which = base_sys if per[0]["oom"] else other
        out.append(f"> ⚠️ **`{which}` 上 OOM**,另一个系统装得下 —— 通常源于 HBM 容量差异,"
                   f"对比表的 HBM 容量 行直接解释。\n\n")

    return "".join(out)


def render_report(run: PhaseRun, *, start_num: int = 1,
                  heading_level: int = 1,
                  top_k: int = 10, expand_all: bool = False,
                  show_per_op: bool = False,
                  show_flops_breakdown: bool = False) -> str:
    """Compose the full per-phase Markdown report.

    Sections are flat unnumbered ``#`` (or ``##`` under multi-system
    umbrellas). Numbering was previously ordinal but has been removed — the
    heading text alone is clearer than "1. 配置" / "2. 端到端" / ...

    ``start_num`` is kept as a no-op parameter for API compatibility.

    The "逐算子推导(Per-Op Derivation)" block is verbose (one expanded
    formula sub-section per op) and is opt-in via ``show_per_op=True``.
    When False (default), ``top_k`` / ``expand_all`` are ignored.

    ``show_flops_breakdown=True`` appends the FLOPs breakdown + per-GPU TPS
    derivation section right after the category table.
    """
    del start_num  # unused
    sections = [
        render_config_section(run.cfg, heading_level=heading_level), "\n",
        render_end_to_end(run, heading_level=heading_level), "\n",
        render_category_table(run, heading_level=heading_level), "\n",
    ]
    if show_flops_breakdown:
        sections.append(render_flops_breakdown(run, heading_level=heading_level))
        sections.append("\n")
    if show_per_op:
        sections.append(
            render_per_op_derivation(run, heading_level=heading_level,
                                     top_k=top_k, expand_all=expand_all),
        )
    sections.append(render_magic_numbers(run, heading_level=heading_level))
    return "".join(sections)


# ────────────────────────────────────────────────────────────────────────
# Helpers
# ────────────────────────────────────────────────────────────────────────


def _fmt_compact(v: Any) -> str:
    """Formatter for inline-substituted formula RHS — compact, readable."""
    if isinstance(v, bool):
        return str(v)
    if isinstance(v, int):
        return f"{v:,}"
    if isinstance(v, float):
        if v == 0:
            return "0"
        a = abs(v)
        if a >= 1e12 or a < 1e-3:
            return f"{v:.3e}"
        if a >= 1e6:
            return f"{v:.3e}"
        if a >= 1000:
            return f"{v:,.3f}".rstrip("0").rstrip(".")
        return f"{v:.4g}"
    return str(v)


# Shorthand -> full key mapping used during formula substitution.
_FORMULA_ALIASES: dict[str, str] = {
    "quant.memory":       "quant_memory_bytes_per_elem",
    "quant.compute":      "quant_compute_factor",
    "dtype.memory":       "dtype_memory_bytes_per_elem",
    # Attention uses 'h' for head_size in several formulas
    "h":                  "head_size",
    # Alias for kvcache.mem shorthand — resolved via kvcache_quant_mode's
    # .value.memory, which we emit into inputs as quant_kv_memory when present.
    "kvcache.mem":        "kvcache_memory_bytes_per_elem",
    "kvcache.memory":     "kvcache_memory_bytes_per_elem",
    "fmha_quant.memory":  "fmha_memory_bytes_per_elem",
    "fmha_quant.compute": "fmha_compute_factor",
    "moe.mem":            "moe_memory_bytes_per_elem",
}

# Names that should never be substituted (they're labels, not values).
_SUBST_PROTECTED = {
    "max", "min", "if", "else", "is", "and", "or", "not", "None",
    "True", "False", "sum", "len", "int", "float",
    "causal", "mask", "halved", "ring", "passes", "baked",
    "sol_math_ms", "sol_mem_ms", "sol_time_ms", "empirical_ms", "silicon_ms",
    # trace intermediate metadata tokens that appear in formula commentary
    "bound", "scale_factor", "data_bytes", "ops", "bytes",
}


def _substitution_lookup(entry: TraceEntry) -> dict[str, Any]:
    """Build a flat name->value map for raw formula inputs.

    Only raw inputs and hardware constants are substitutable — intermediates
    (``sol_math_ms`` etc.) live in the "result" column instead, not inside
    the substituted formula string.
    """
    lookup: dict[str, Any] = {}
    for src in (entry.hw, entry.inputs):
        lookup.update({str(k): v for k, v in src.items()})
    for shorthand, full in _FORMULA_ALIASES.items():
        if full in lookup:
            lookup[shorthand] = lookup[full]
    return lookup


def _substitute_formula(formula: str, lookup: dict[str, Any]) -> str:
    """Replace identifiers in ``formula`` with their formatted values.

    Uses a word-boundary-aware regex so ``"16b"`` is NOT treated as a reference
    to ``b``. Dotted identifiers like ``quant.memory`` are also supported.
    Operators are padded with spaces before substitution so the resulting
    ``**value**`` markdown markers don't collide with adjacent multiplications.
    """
    import re

    # Pad binary operators with spaces so adjacent bold markers don't collide.
    # Only affects single '*', '/', '+' surrounded by alphanumeric characters.
    prepped = re.sub(r"\s*([*/+])\s*", r" \1 ", formula)

    pat = re.compile(
        r"(?<![A-Za-z0-9_.])"
        r"[A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)?"
        r"(?![A-Za-z0-9_.])"
    )

    def repl(m):
        name = m.group(0)
        if name in _SUBST_PROTECTED:
            return name
        if name in lookup:
            return f"**{_fmt_compact(lookup[name])}**"
        return name

    out = pat.sub(repl, prepped)
    # Replace standalone '*' (multiplication) with middle-dot; leave '**bold**'
    # markers intact by only matching asterisks not adjacent to another.
    out = re.sub(r"(?<!\*)\*(?!\*)", "·", out)
    return out


def _fmt_val(v: Any) -> str:
    if isinstance(v, float):
        if v == 0.0:
            return "0"
        if abs(v) >= 1e12:
            return f"{v:.3e}"
        if abs(v) >= 1_000_000:
            return f"{v / 1e6:.2f}M"
        if abs(v) >= 1_000:
            return f"{v:.2f}"
        if abs(v) >= 1:
            return f"{v:.4f}"
        return f"{v:.6g}"
    if isinstance(v, bool):
        return str(v)
    if isinstance(v, int):
        return f"{v:,}"
    return str(v)


# ════════════════════════════════════════════════════════════════════════
# WAN (video-generation DiT) breakdown support
# ════════════════════════════════════════════════════════════════════════


COMPONENT_ORDER_WAN = [
    "Self-Attention 3D",
    "Cross-Attention (Text)",
    "Cross-Attention (Image)",
    "FFN",
    "Norms & Residuals",
    "TP AllReduce",
    "SP AlltoAll (Ulysses)",
    "FSDP AllGather",
    "PP Boundary",
    "VAE Encode",
    "VAE Decode",
    "Text Encoder",
    "Image Encoder",
]


def classify_wan_component(op_name: str, op_class: str | None = None) -> str:
    n = (op_name or "").lower()
    oc = (op_class or "").lower()
    if "self_attn_3d" in n or "selfattn3d" in oc.lower():
        return "Self-Attention 3D"
    if "cross_attn" in n:
        if "image" in n:
            return "Cross-Attention (Image)"
        return "Cross-Attention (Text)"
    if "ffn" in n and "wanffn" in oc.lower():
        return "FFN"
    if "norm" in n:
        return "Norms & Residuals"
    if "vae_encode" in n:
        return "VAE Encode"
    if "vae_decode" in n:
        return "VAE Decode"
    if "text_encoder" in n or "t5" in n:
        return "Text Encoder"
    if "image_encoder" in n or "clip" in n:
        return "Image Encoder"
    if "pp_boundary" in n:
        return "PP Boundary"
    if "tp_all_reduce" in n or "all_reduce" in oc.lower():
        return "TP AllReduce"
    if "sp_alltoall" in n or "alltoall" in oc.lower():
        return "SP AlltoAll (Ulysses)"
    if "fsdp_all_gather" in n or "all_gather" in oc.lower():
        return "FSDP AllGather"
    if "allreduce" in n:
        return "TP AllReduce"
    if "alltoall" in n:
        return "SP AlltoAll (Ulysses)"
    if "all_gather" in n:
        return "FSDP AllGather"
    if oc and "constant" in oc.lower():
        name_l = n
        if "vae" in name_l and "encode" in name_l:
            return "VAE Encode"
        if "vae" in name_l and "decode" in name_l:
            return "VAE Decode"
        if "t5" in name_l or "text" in name_l:
            return "Text Encoder"
        if "clip" in name_l or "image_enc" in name_l:
            return "Image Encoder"
    return "* " + _op_class_to_bucket(op_class or "Other")


@dataclass
class WanRunConfig:
    system: str
    model: str
    frames: int
    height: int
    width: int
    sample_steps: int
    cfg_factor: int = 1
    num_gpus: int = 1
    sp: int = 1
    fsdp: int = 1
    tp: int = 1
    pp: int = 1
    cfg_parallel: bool = False
    flop_efficiency: float = 0.5
    mem_bw_efficiency: float = 0.8
    db_mode: str = "empirical"

    def describe(self) -> str:
        return (
            f"system={self.system}, model={self.model}, "
            f"{self.frames}f×{self.height}×{self.width}, "
            f"steps={self.sample_steps}, cfg={self.cfg_factor}, "
            f"gpus={self.num_gpus} (SP={self.sp} FSDP={self.fsdp} TP={self.tp} PP={self.pp})"
        )


@dataclass
class WanRun:
    cfg: WanRunConfig
    result: Any  # WanSimulationResult
    tracer: PerfTracer
    memory: Any = None  # WanMemoryBreakdown | None


def render_wan_config_section(run: WanRun, *, heading_level: int = 2) -> str:
    cfg = run.cfg
    res = run.result
    lines = [f"{'#' * heading_level} 配置\n"]
    lines.append("| 项目 | 值 |")
    lines.append("|---|---|")
    lines.append(f"| 模型 | `{cfg.model}` |")
    lines.append(f"| 系统 | `{cfg.system}` |")
    lines.append(f"| 分辨率 | {cfg.height}×{cfg.width} |")
    lines.append(f"| 帧数 | {cfg.frames} |")
    lines.append(f"| 去噪步数 | {cfg.sample_steps} |")
    lines.append(f"| CFG 倍数 | {cfg.cfg_factor} |")
    lines.append(f"| Patch Tokens | {res.patch_tokens:,} |")
    lines.append(f"| GPU 数 | {cfg.num_gpus} |")
    lines.append(f"| 并行策略 | SP={cfg.sp} FSDP={cfg.fsdp} TP={cfg.tp} PP={cfg.pp} CFG∥={cfg.cfg_parallel} |")
    lines.append(f"| 计算效率 | {cfg.flop_efficiency:.0%} |")
    lines.append(f"| 带宽效率 | {cfg.mem_bw_efficiency:.0%} |")
    if run.memory is not None:
        mem = run.memory
        status = "fits" if mem.fits else "**OOM**"
        lines.append(f"| 显存 | {mem.total_gib:.1f} / {mem.capacity_gib:.1f} GiB ({status}) |")
    lines.append("")
    return "\n".join(lines)


def render_wan_end_to_end(run: WanRun, *, heading_level: int = 2) -> str:
    cfg = run.cfg
    res = run.result
    lines = [f"{'#' * heading_level} 端到端指标\n"]
    total_s = res.total_ms / 1000.0
    frames_per_gpu_per_s = cfg.frames / total_s / max(1, cfg.num_gpus)
    lines.append("| 指标 | 值 |")
    lines.append("|---|---|")
    lines.append(f"| **frames/GPU/s** | **{frames_per_gpu_per_s:.4f}** |")
    lines.append(f"| 总延迟 | {res.total_ms:.1f} ms ({total_s:.2f} s) |")
    lines.append(f"| 每步延迟 | {res.per_step_ms:.2f} ms |")
    lines.append(f"| DiT 延迟 (步数×cfg) | {res.per_step_ms * cfg.sample_steps * cfg.cfg_factor:.1f} ms |")
    if res.constants_ms:
        for name, ms in res.constants_ms.items():
            if ms > 0:
                lines.append(f"| {name} | {ms:.1f} ms |")
    lines.append("")
    return "\n".join(lines)


def render_wan_executive_summary(runs: list[WanRun], *, heading_level: int = 1) -> str:
    if not runs:
        return ""

    def _fps(run: WanRun) -> float:
        return run.cfg.frames / (run.result.total_ms / 1000.0) / max(1, run.cfg.num_gpus)

    h20_fps = next((_fps(r) for r in runs if r.cfg.system == "h20"), None)

    lines = [f"{'#' * heading_level} 执行总结\n"]
    lines.append("| 系统 | 分辨率 | 帧数 | 步数 | total (s) | per_step (ms) | frames/GPU/s | vs H20 | 显存 |")
    lines.append("|---|---|---|---|---|---|---|---|---|")
    for run in runs:
        cfg = run.cfg
        res = run.result
        total_s = res.total_ms / 1000.0
        fps_gpu = _fps(run)
        norm = f"{fps_gpu / h20_fps:.2f}x" if h20_fps else "—"
        mem_str = "—"
        if run.memory is not None:
            mem_str = f"{run.memory.total_gib:.1f}/{run.memory.capacity_gib:.1f} GiB"
        lines.append(
            f"| `{cfg.system}` | {cfg.height}×{cfg.width} | {cfg.frames} | "
            f"{cfg.sample_steps} | {total_s:.2f} | {res.per_step_ms:.2f} | "
            f"**{fps_gpu:.4f}** | {norm} | {mem_str} |"
        )
    lines.append("")
    return "\n".join(lines)


def render_wan_component_table(
    run: WanRun,
    *,
    heading_level: int = 2,
    heading: str | None = None,
) -> str:
    buckets = _group_entries_by_component(
        run.tracer.entries, classifier=classify_wan_component,
    )
    total = sum(sum(ms for _, ms in items) for items in buckets.values())
    if total == 0:
        return ""

    if heading is None:
        heading = f"{'#' * heading_level} 每步耗时大类汇总"
    lines = [heading, ""]
    lines.append("| 组件 | 延迟 (ms) | 占比 | 说明 |")
    lines.append("|---|---|---|---|")

    comm_ms = 0.0
    compute_ms = 0.0

    def _is_comm(comp: str) -> bool:
        return any(k in comp for k in ("AllReduce", "AlltoAll", "AllGather", "PP Boundary", "Communication", "Comm"))

    ordered = [c for c in COMPONENT_ORDER_WAN if c in buckets]
    extra = sorted(c for c in buckets if c not in COMPONENT_ORDER_WAN)
    for component in ordered + extra:
        items = buckets[component]
        comp_ms = sum(ms for _, ms in items)
        pct = comp_ms / total * 100 if total > 0 else 0.0
        if _is_comm(component):
            comm_ms += comp_ms
        else:
            compute_ms += comp_ms
        desc = _describe_component_ops(items)
        lines.append(f"| {component} | {comp_ms:.3f} | {pct:.1f}% | {desc} |")
    lines.append(f"| **总计** | **{total:.3f}** | **100%** | |")
    lines.append("")
    if total > 0:
        ratio = comm_ms / compute_ms if compute_ms > 0 else float("inf")
        lines.append(
            f"> 通信合计:{comm_ms:.2f} ms({comm_ms/total*100:.1f}%)  — "
            f"计算合计:{compute_ms:.2f} ms({compute_ms/total*100:.1f}%)  — "
            f"通信/计算 = {ratio:.2f}×"
        )
    lines.append("")
    return "\n".join(lines)


# ════════════════════════════════════════════════════════════════════════
# VL (vision-language) breakdown support
# ════════════════════════════════════════════════════════════════════════


COMPONENT_ORDER_VL = [
    "Vision Patch Embed",
    "Vision Self-Attention",
    "Vision FFN",
    "Vision Norm",
    "Vision Merger",
    "Vision Comm (TP)",
    "Vision Comm (FSDP)",
    "LLM Attention",
    "LLM MoE Compute",
    "LLM MoE AlltoAll",
    "LLM Comm (TP)",
    "LLM Other",
    "Logits",
]


def classify_vl_component(op_name: str, op_class: str | None = None) -> str:
    n = (op_name or "").lower()
    oc = (op_class or "").lower()
    if "vitpatch" in oc or "patch_embed" in n:
        return "Vision Patch Embed"
    if "vitselfattn" in oc or ("self_attn" in n and "vit" in oc):
        return "Vision Self-Attention"
    if "vitffn" in oc or ("ffn" in n and "vit" in oc):
        return "Vision FFN"
    if "vitnorm" in oc or ("norm" in n and "vit" in oc):
        return "Vision Norm"
    if "merger" in oc or "merger" in n:
        return "Vision Merger"
    if ("tp_all_reduce" in n or "all_reduce" in n) and any(
        k in oc for k in ("vit", "vision", "patch", "merger")
    ):
        return "Vision Comm (TP)"
    if ("fsdp_all_gather" in n or "all_gather" in n) and any(
        k in oc for k in ("vit", "vision", "patch", "merger")
    ):
        return "Vision Comm (FSDP)"
    # Vision ops can also be detected by analytical_ prefix from vision tracer
    if "analytical_vit" in n or "analytical_vision" in n:
        if "attn" in n:
            return "Vision Self-Attention"
        if "ffn" in n:
            return "Vision FFN"
        if "norm" in n:
            return "Vision Norm"
        if "patch" in n:
            return "Vision Patch Embed"
        if "merger" in n:
            return "Vision Merger"
    # LLM ops
    if "logits" in n or "embedding" in n:
        return "Logits"
    if "moe_pre_dispatch" in n or "moe_post_dispatch" in n or "moe_dispatch" in n:
        return "LLM MoE AlltoAll"
    if n.endswith("_moe") or "_moe_compute" in n:
        return "LLM MoE Compute"
    if n.endswith("_ar") or "allreduce" in n:
        return "LLM Comm (TP)"
    if any(k in n for k in ("qkv_gemm", "attention", "proj_gemm", "attn_norm",
                             "in_proj", "conv1d", "recurrence", "out_proj")):
        return "LLM Attention"
    if "router_gemm" in n or "ffn_norm" in n or "shared_" in n:
        return "LLM MoE Compute"
    if "nccl" in oc or "p2p" in oc:
        return "LLM Comm (TP)"
    return "LLM Other"


@dataclass
class VLRunConfig:
    system: str
    model: str
    image_size: tuple[int, int] = (1024, 1024)
    num_images: int = 1
    isl: int = 1024
    osl: int = 256
    batch_size: int = 1
    tp: int = 1
    pp: int = 1
    dp: int = 1
    ep: int = 1
    moe_tp: int = 1
    vision_tp: int = 1
    vision_fsdp: int = 1
    quant: str = "fp8"
    db_mode: str = "hybrid"
    backend: str = "sglang"

    def describe(self) -> str:
        return (
            f"system={self.system}, model={self.model}, "
            f"img={self.image_size[0]}×{self.image_size[1]}×{self.num_images}, "
            f"ISL={self.isl} OSL={self.osl} BS={self.batch_size}, "
            f"TP={self.tp} DP={self.dp} EP={self.ep}"
        )


@dataclass
class VLRun:
    cfg: VLRunConfig
    vl_result: Any  # VLEstimateResult or similar combined result
    tracer: PerfTracer
    vision_ms: float = 0.0
    llm_ms: float = 0.0
    total_ms: float = 0.0


def render_vl_config_section(run: VLRun, *, heading_level: int = 2) -> str:
    cfg = run.cfg
    lines = [f"{'#' * heading_level} 配置\n"]
    lines.append("| 项目 | 值 |")
    lines.append("|---|---|")
    lines.append(f"| 模型 | `{cfg.model}` |")
    lines.append(f"| 系统 | `{cfg.system}` |")
    lines.append(f"| 图像尺寸 | {cfg.image_size[0]}×{cfg.image_size[1]} |")
    lines.append(f"| 图像数 | {cfg.num_images} |")
    lines.append(f"| ISL (文本) | {cfg.isl} |")
    lines.append(f"| OSL | {cfg.osl} |")
    lines.append(f"| Batch Size | {cfg.batch_size} |")
    lines.append(f"| LLM 并行 | TP={cfg.tp} DP={cfg.dp} EP={cfg.ep} PP={cfg.pp} |")
    lines.append(f"| Vision 并行 | TP={cfg.vision_tp} FSDP={cfg.vision_fsdp} |")
    lines.append(f"| 量化 | {cfg.quant} |")
    lines.append(f"| 模式 | {cfg.db_mode} |")
    lines.append("")
    return "\n".join(lines)


def render_vl_end_to_end(run: VLRun, *, heading_level: int = 2) -> str:
    cfg = run.cfg
    lines = [f"{'#' * heading_level} 端到端指标\n"]
    num_gpus = max(1, cfg.tp * cfg.pp * cfg.dp)
    total_tokens = cfg.batch_size * cfg.osl
    total_s = run.total_ms / 1000.0
    tokens_per_gpu_per_s = total_tokens / max(total_s, 1e-9) / num_gpus
    lines.append("| 指标 | 值 |")
    lines.append("|---|---|")
    lines.append(f"| **tokens/GPU/s** | **{tokens_per_gpu_per_s:.1f}** |")
    lines.append(f"| **total_ms** | **{run.total_ms:.1f} ms** |")
    lines.append(f"| vision_ms | {run.vision_ms:.2f} ms |")
    lines.append(f"| llm_ms | {run.llm_ms:.2f} ms |")
    vision_pct = run.vision_ms / run.total_ms * 100 if run.total_ms > 0 else 0
    llm_pct = run.llm_ms / run.total_ms * 100 if run.total_ms > 0 else 0
    lines.append(f"| Vision 占比 | {vision_pct:.1f}% |")
    lines.append(f"| LLM 占比 | {llm_pct:.1f}% |")
    lines.append("")
    return "\n".join(lines)


def render_vl_stage_summary(run: VLRun, *, heading_level: int = 2) -> str:
    lines = [f"{'#' * heading_level} Vision vs LLM 阶段拆分\n"]
    total = run.total_ms
    if total <= 0:
        return ""
    bar_width = 40

    vision_frac = run.vision_ms / total
    llm_frac = run.llm_ms / total
    v_bar = "█" * int(vision_frac * bar_width)
    l_bar = "█" * int(llm_frac * bar_width)

    lines.append(f"```")
    lines.append(f"Vision [{v_bar:<{bar_width}}] {run.vision_ms:.1f} ms ({vision_frac*100:.1f}%)")
    lines.append(f"LLM    [{l_bar:<{bar_width}}] {run.llm_ms:.1f} ms ({llm_frac*100:.1f}%)")
    lines.append(f"Total  {'─' * bar_width}  {total:.1f} ms")
    lines.append(f"```")
    lines.append("")
    return "\n".join(lines)


def render_vl_executive_summary(
    runs: list[VLRun],
    *,
    heading_level: int = 1,
    failed: list[tuple[VLRunConfig, str]] | None = None,
) -> str:
    if not runs and not failed:
        return ""

    def _tsg(run: VLRun) -> float:
        num_gpus = max(1, run.cfg.tp * run.cfg.pp * run.cfg.dp)
        return run.cfg.batch_size * run.cfg.osl / max(run.total_ms / 1000.0, 1e-9) / num_gpus

    h20_tsg = next((_tsg(r) for r in runs if r.cfg.system == "h20"), None)

    lines = [f"{'#' * heading_level} 执行总结\n"]
    lines.append("| 系统 | ISL | 模式 | total_ms | vision_ms | llm_ms | tokens/GPU/s | vs H20 |")
    lines.append("|---|---|---|---|---|---|---|---|")
    for run in runs:
        tsg = _tsg(run)
        norm = f"{tsg / h20_tsg:.2f}x" if h20_tsg else "—"
        lines.append(
            f"| `{run.cfg.system}` | {run.cfg.isl} | {run.cfg.db_mode} | "
            f"{run.total_ms:.1f} | {run.vision_ms:.1f} | {run.llm_ms:.1f} | "
            f"**{tsg:.1f}** | {norm} |"
        )
    for cfg, reason in (failed or []):
        lines.append(
            f"| `{cfg.system}` | {cfg.isl} | {cfg.db_mode} | "
            f"— | — | — | **{reason}** | — |"
        )
    lines.append("")
    return "\n".join(lines)


def render_vl_component_table(
    run: VLRun,
    *,
    heading_level: int = 2,
    heading: str | None = None,
) -> str:
    buckets = _group_entries_by_component(
        run.tracer.entries, classifier=classify_vl_component,
    )
    total = sum(sum(ms for _, ms in items) for items in buckets.values())
    if total == 0:
        return ""

    if heading is None:
        heading = f"{'#' * heading_level} 大类耗时"
    lines = [heading, ""]
    lines.append("| 组件 | 延迟 (ms) | 占比 | 说明 |")
    lines.append("|---|---|---|---|")

    vision_ms = 0.0
    llm_ms = 0.0

    ordered = [c for c in COMPONENT_ORDER_VL if c in buckets]
    extra = sorted(c for c in buckets if c not in COMPONENT_ORDER_VL)
    for component in ordered + extra:
        items = buckets[component]
        comp_ms = sum(ms for _, ms in items)
        pct = comp_ms / total * 100 if total > 0 else 0.0
        if component.startswith("Vision"):
            vision_ms += comp_ms
        else:
            llm_ms += comp_ms
        desc = _describe_component_ops(items)
        lines.append(f"| {component} | {comp_ms:.3f} | {pct:.1f}% | {desc} |")
    lines.append(f"| **总计** | **{total:.3f}** | **100%** | |")
    lines.append("")
    if total > 0:
        lines.append(
            f"> Vision 合计:{vision_ms:.2f} ms({vision_ms/total*100:.1f}%)  — "
            f"LLM 合计:{llm_ms:.2f} ms({llm_ms/total*100:.1f}%)"
        )
    lines.append("")
    return "\n".join(lines)
