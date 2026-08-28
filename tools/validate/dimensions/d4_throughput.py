# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""D4 — SLA-constrained throughput dimension (GOLDEN KPI).

For each case in ``bench/ground_truth/d4_e2e_throughput/*.jsonl``, sweeps
batch_size candidates, simulates each, and reports the maximum per-GPU
token throughput subject to the SLA (``tpot_ms_max`` for decode /
``ttft_ms_max`` for prefill). Compares against ``measured.max_tps_per_gpu``.

Per-GPU convention: ``aggregate_tps / num_gpus``. The schema enforces
this via a const field, so the runner trusts whatever ``measured`` has.
Breakdown_core's ``_per_isl_metrics`` already returns ``tokens_s_gpu``
under the same convention; no aggregate-vs-per-gpu ambiguity here.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field

from tools.validate.dimensions.d3_e2e_latency import _remap_source_parallelism
from tools.validate.loader import Case, load_dim
from tools.validate.metrics import DimensionMetrics, compute_metrics

logger = logging.getLogger(__name__)

# Batch sizes to sweep (powers of 2 plus a few in-between to land close
# to the SLA frontier without too many simulator invocations).
_DEFAULT_SWEEP = [1, 2, 4, 8, 16, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1024, 1536, 2048]


@dataclass
class D4RunResult:
    cases: list[dict] = field(default_factory=list)
    metrics: DimensionMetrics | None = None


def _simulate_one_batch(data: dict, per_dp_batch: int, *, backend_version: str,
                        db_mode: str, phase: str) -> tuple[float | None, float | None, str | None]:
    """Run the simulator at a specific per-DP batch size.

    Returns (tpot_ms, tokens_s_gpu, error_str). For prefill, tpot_ms is
    overloaded to ttft_ms (first-token latency).
    """
    from tools.breakdown_core import RunConfig, _per_isl_metrics, run_phase

    par = data["parallelism"]
    wl = data["workload"]
    num_gpus = data["num_gpus"]
    num_workers = wl.get("num_workers", 1)
    tp, dp, ep, moe_tp, pp = _remap_source_parallelism(par, num_gpus, num_workers)

    cfg = RunConfig(
        system=data["system"],
        model=data["model_hf_id"],
        quant=data["dtype"],
        db_mode=db_mode,
        backend=data.get("backend", "sglang"),
        backend_version=backend_version,
        enable_wideep=ep > 1,
        pp=pp,
        isl=wl["isl"], osl=wl["osl"], batch_size=per_dp_batch,
        tp=tp, dp=dp, ep=ep, moe_tp=moe_tp,
    )
    try:
        run = run_phase(cfg, phase="decode" if phase == "decode" else "context", stride=32)
    except Exception as e:
        return None, None, f"{type(e).__name__}: {str(e)[:80]}"
    m = _per_isl_metrics(run)
    metric_ms = m.get("tpot_ms") if phase == "decode" else m.get("ttft_ms")
    return metric_ms, m.get("tokens_s_gpu"), None


def _find_max_batch_under_sla(data: dict, sla_ms: float, sweep: list[int],
                              *, backend_version: str, db_mode: str, phase: str
                              ) -> tuple[int | None, float | None, float | None, list[dict]]:
    """Sweep batch sizes, return the largest batch whose sim metric <= sla.

    Returns (best_batch, best_metric_ms, best_tps_per_gpu, trace).
    """
    trace: list[dict] = []
    best_batch = None
    best_metric = None
    best_tps = None
    for b in sweep:
        metric_ms, tps, err = _simulate_one_batch(
            data, b, backend_version=backend_version, db_mode=db_mode, phase=phase,
        )
        trace.append({"batch": b, "metric_ms": metric_ms, "tps": tps, "err": err})
        if err or metric_ms is None:
            continue
        if metric_ms <= sla_ms:
            # Keep updating — we want the LARGEST batch that still fits.
            best_batch = b
            best_metric = metric_ms
            best_tps = tps
    return best_batch, best_metric, best_tps, trace


def run(cases: list[Case] | None = None, *, backend_version: str = "simulation",
        db_mode: str = "empirical", sweep: list[int] | None = None) -> D4RunResult:
    if cases is None:
        cases, _ = load_dim("D4")
    sweep = sweep or _DEFAULT_SWEEP

    rows: list[dict] = []
    for case in cases:
        data = case.data
        phase = data["phase"]
        sla = data["sla"]
        sla_ms = sla.get("tpot_ms_max") if phase == "decode" else sla.get("ttft_ms_max")
        measured = data["measured"].get("max_tps_per_gpu")

        if sla_ms is None or measured is None:
            rows.append({"id": case.id, "measured": measured, "simulated": None,
                         "ratio": None, "note": "missing sla or measured field"})
            continue

        best_batch, best_metric, best_tps, trace = _find_max_batch_under_sla(
            data, sla_ms, sweep,
            backend_version=backend_version, db_mode=db_mode, phase=phase,
        )
        if best_tps is None:
            rows.append({"id": case.id, "measured": measured, "simulated": None,
                         "ratio": None, "note": "no batch satisfies SLA in sweep"})
            continue
        ratio = best_tps / measured if measured > 0 else None
        rows.append({
            "id": case.id,
            "measured": measured,
            "simulated": best_tps,
            "ratio": ratio,
            "best_batch": best_batch,
            "best_metric_ms": best_metric,
            "sla_ms": sla_ms,
            "phase": phase,
            "note": "",
        })

    pairs = [(r["measured"], r["simulated"]) for r in rows
             if r["simulated"] is not None and r["measured"] is not None]
    metrics = compute_metrics("D4", pairs)
    return D4RunResult(cases=rows, metrics=metrics)
