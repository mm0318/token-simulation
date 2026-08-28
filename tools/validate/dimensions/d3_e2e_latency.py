# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""D3 — end-to-end latency dimension.

Runs the simulator for each D3 case and compares primary latency metrics:
  - llm_decode: tpot_ms
  - llm_prefill: ttft_ms
  - vl_compound: total_ms (vision_ms + llm_ttft + osl*tpot)
  - video_gen: total_s

Dispatches to category-specific entry points:
  - LLM cases → tools.breakdown_core.run_phase (existing, well-trodden)
  - VL cases → aiconfigurator.cli.api.simulate_vl_latency
  - video_gen → aiconfigurator.sdk.wan.simulate
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field

from tools.validate.loader import Case, load_dim
from tools.validate.metrics import DimensionMetrics, compute_metrics

logger = logging.getLogger(__name__)


@dataclass
class D3RunResult:
    cases: list[dict] = field(default_factory=list)
    metrics: DimensionMetrics | None = None


def _remap_source_parallelism(par: dict, num_gpus: int, num_workers: int) -> tuple[int, int, int, int, int]:
    """Map source-level (decode_tp, decode_ep, dp_attn) parallelism to the
    simulator's (tp, dp, ep, moe_tp, pp). Mirrors the old e2e.py logic so
    JSONL stays close to the raw measurement source.

    - dp_attn=True (Ulysses-style): tp=1, dp=num_gpus/num_workers, ep, moe_tp=1
    - dp_attn=False: tp=decode_tp, dp=1, ep, moe_tp=tp/ep
    """
    src_tp = par.get("tp", 1)
    src_ep = par.get("ep", 1)
    dp_attn = par.get("dp_attn", False)
    pp = par.get("pp", 1)
    if dp_attn:
        tp = 1
        dp = max(1, num_gpus // max(1, num_workers))
        ep = src_ep
        moe_tp = par.get("moe_tp", 1)
    else:
        tp = src_tp
        dp = par.get("dp", 1)
        ep = src_ep
        moe_tp = par.get("moe_tp", (src_tp // src_ep) if src_ep > 0 else 1)
    if moe_tp < 1:
        moe_tp = 1
    return tp, dp, ep, moe_tp, pp


def _simulate_llm(data: dict, *, backend_version: str, db_mode: str) -> dict:
    """Returns {'tpot_ms': ..., 'tps_per_gpu': ...} or {'error': str}."""
    from tools.breakdown_core import RunConfig, _per_isl_metrics, run_phase

    par = data["parallelism"]
    wl = data["workload"]
    num_gpus = data["num_gpus"]
    # num_workers is explicit in workload when > 1; otherwise default 1.
    num_workers = wl.get("num_workers", 1)

    tp, dp, ep, moe_tp, pp = _remap_source_parallelism(par, num_gpus, num_workers)
    enable_wideep = ep > 1

    isl = wl.get("isl")
    osl = wl.get("osl")
    if isl is None or osl is None:
        return {"error": "workload missing isl/osl (non-decodable benchmark entry)"}
    if "concurrency" in wl:
        conc_per_worker = max(1, wl["concurrency"] // max(1, num_workers))
        per_dp_batch = max(1, conc_per_worker // max(dp, 1))
    else:
        per_dp_batch = wl.get("batch_size", 1)

    cfg = RunConfig(
        system=data["system"],
        model=data["model_hf_id"],
        quant=data["dtype"],
        db_mode=db_mode,
        backend=data.get("backend", "sglang"),
        backend_version=backend_version,
        enable_wideep=enable_wideep,
        pp=par.get("pp", 1),
        isl=isl,
        osl=osl,
        batch_size=per_dp_batch,
        tp=tp, dp=dp, ep=ep, moe_tp=moe_tp,
    )
    phase = "decode" if data["category"] == "llm_decode" else "context"
    try:
        run = run_phase(cfg, phase=phase, stride=32)
    except Exception as e:
        return {"error": f"{type(e).__name__}: {str(e)[:100]}"}
    m = _per_isl_metrics(run)
    return {"tpot_ms": m.get("tpot_ms"), "ttft_ms": m.get("ttft_ms"), "tps_per_gpu": m.get("tokens_s_gpu")}


def _simulate_video_gen(data: dict) -> dict:
    """Wan DiT video generation (try/except wraps BOTH parallel-config
    validation and HF config download, since external rows may specify
    configurations that aren't fully supported by our simulator)."""
    from aiconfigurator.sdk.wan import (
        WanParallelConfig,
        WanRuntimeConfig,
        build_model,
        simulate,
    )

    par = data.get("parallelism", {})
    wl = data["workload"]
    try:
        runtime = WanRuntimeConfig(
            frames=wl["frames"],
            height=wl["height"],
            width=wl["width"],
            sample_steps=wl.get("sample_steps"),
            cfg_factor=wl.get("cfg_factor", 1),
            parallel=WanParallelConfig(
                num_gpus=data["num_gpus"],
                fsdp_degree=par.get("fsdp", 1),
                sp_degree=par.get("sp", 1),
                tp_degree=par.get("tp", 1),
                pp_degree=par.get("pp", 1),
                cfg_parallel=par.get("cfg_parallel", False),
            ),
        )
        model = build_model(data["model_hf_id"], runtime)
        result = simulate(model, data["system"])
    except Exception as e:
        # HF download failures (not-cached video models like HunyuanVideo /
        # ConsisID / Wan2.1), parallel-config mismatches (xDiT uses Ring +
        # Ulysses + CFG-parallel which our schema doesn't encode), and
        # simulator errors all land here; skip the row.
        return {"error": f"{type(e).__name__}: {str(e)[:120]}"}
    return {"total_ms": result.total_ms, "per_step_ms": result.per_step_ms,
            "total_s": result.total_ms / 1000.0}


def _simulate_vl(data: dict) -> dict:
    from aiconfigurator.cli.api import simulate_vl_latency

    wl = data["workload"]
    par = data["parallelism"]
    try:
        r = simulate_vl_latency(
            model_path=data["model_hf_id"],
            system=data["system"],
            image_size=tuple(wl.get("image_size", [1024, 1024])),
            num_images=wl.get("num_images", 1),
            isl=wl.get("isl", 1024),
            osl=wl.get("osl", 256),
            batch_size=wl.get("batch_size", 1),
            tp_size=par.get("tp", 1),
            pp_size=par.get("pp", 1),
            vision_tp_degree=par.get("vision_tp", 1),
            vision_fsdp_degree=par.get("vision_fsdp", 1),
            database_mode="EMPIRICAL",
        )
    except Exception as e:
        return {"error": f"{type(e).__name__}: {str(e)[:100]}"}
    return {"total_ms": r.total_ms, "ttft_ms": r.total_ttft_ms,
            "vision_ms": r.vision_ms, "tpot_ms": r.llm_tpot_ms}


# Per category, try each latency key in order and use the first one
# present in the measured dict. D3 is a LATENCY dimension only — tok/s
# belongs in D4 (SLA-gated throughput). Rows that only report tps_per_gpu
# are deliberately skipped here; they are D4 candidates instead.
_PRIMARY_METRIC_FALLBACKS = {
    "llm_decode":  ("tpot_ms",),
    "llm_prefill": ("ttft_ms",),
    "vl_compound": ("total_ms", "ttft_ms", "tpot_ms"),
    "video_gen":   ("total_s", "per_step_ms"),
}


def run(cases: list[Case] | None = None, *, backend_version: str = "simulation",
        db_mode: str = "empirical") -> D3RunResult:
    if cases is None:
        cases, _ = load_dim("D3")

    rows: list[dict] = []
    for case in cases:
        data = case.data
        category = data["category"]
        candidates = _PRIMARY_METRIC_FALLBACKS.get(category)
        if candidates is None:
            rows.append({"id": case.id, "measured": None, "simulated": None,
                         "ratio": None, "note": f"unknown category {category!r}"})
            continue

        primary = None
        measured = None
        for key in candidates:
            if key in data["measured"] and data["measured"][key] is not None:
                primary = key
                measured = data["measured"][key]
                break
        if primary is None:
            rows.append({"id": case.id, "measured": None, "simulated": None,
                         "ratio": None, "note": f"no measured in {candidates} keys"})
            continue

        if category in ("llm_decode", "llm_prefill"):
            sim = _simulate_llm(data, backend_version=backend_version, db_mode=db_mode)
        elif category == "video_gen":
            sim = _simulate_video_gen(data)
        elif category == "vl_compound":
            sim = _simulate_vl(data)
        else:
            sim = {"error": "no simulator for this category"}

        if "error" in sim:
            rows.append({"id": case.id, "category": category,
                         "measured": measured, "simulated": None,
                         "ratio": None, "note": sim["error"]})
            continue

        simulated = sim.get(primary)
        ratio = simulated / measured if (simulated is not None and measured > 0) else None
        rows.append({"id": case.id, "category": category, "metric": primary,
                     "measured": measured, "simulated": simulated,
                     "ratio": ratio, "note": ""})

    pairs = [(r["measured"], r["simulated"]) for r in rows if r["simulated"] is not None]
    metrics = compute_metrics("D3", pairs)
    return D3RunResult(cases=rows, metrics=metrics)
