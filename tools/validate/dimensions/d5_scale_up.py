# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""D5 — NVL72 / wide-EP scale-up dimension.

Restricted to LLM decode cases at num_gpus >= 16 (schema enforced). Uses
``tools.breakdown_core.run_phase`` like D3 but reports tpot as the
primary metric and also compares tps_per_gpu when measured.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from tools.validate.loader import Case, load_dim
from tools.validate.metrics import DimensionMetrics, compute_metrics


@dataclass
class D5RunResult:
    cases: list[dict] = field(default_factory=list)
    metrics: DimensionMetrics | None = None


def run(cases: list[Case] | None = None, *, backend_version: str = "simulation",
        db_mode: str = "empirical") -> D5RunResult:
    if cases is None:
        cases, _ = load_dim("D5")

    from tools.breakdown_core import RunConfig, _per_isl_metrics, run_phase

    rows: list[dict] = []
    for case in cases:
        data = case.data
        par = data["parallelism"]
        tp = par.get("tp", 1)
        dp = par.get("dp", 1)
        ep = par.get("ep", 1)
        moe_tp = par.get("moe_tp", (tp // ep) if ep > 0 else 1)
        if moe_tp < 1:
            moe_tp = 1

        wl = data.get("workload", {})
        isl = wl.get("isl", 1024)
        osl = wl.get("osl", 128)
        # For concurrency-driven measurements, derive per-DP batch;
        # otherwise trust the explicit batch_size.
        if "concurrency" in wl:
            per_dp_batch = max(1, wl["concurrency"] // max(dp, 1))
        else:
            per_dp_batch = wl.get("batch_size", 1)

        cfg = RunConfig(
            system=data["system"],
            model=data["model_hf_id"],
            quant=data["dtype"],
            db_mode=db_mode,
            backend=data.get("backend", "sglang"),
            backend_version=backend_version,
            enable_wideep=ep > 1,
            pp=par.get("pp", 1),
            isl=isl, osl=osl, batch_size=per_dp_batch,
            tp=tp, dp=dp, ep=ep, moe_tp=moe_tp,
        )
        try:
            run = run_phase(cfg, phase="decode", stride=32)
        except Exception as e:
            rows.append({"id": case.id, "measured": data["measured"].get("tpot_ms"),
                         "simulated": None, "ratio": None,
                         "note": f"{type(e).__name__}: {str(e)[:100]}"})
            continue
        m = _per_isl_metrics(run)
        sim_tpot = m.get("tpot_ms")
        meas_tpot = data["measured"].get("tpot_ms")
        ratio = sim_tpot / meas_tpot if (sim_tpot and meas_tpot and meas_tpot > 0) else None
        rows.append({"id": case.id, "metric": "tpot_ms",
                     "measured": meas_tpot, "simulated": sim_tpot,
                     "ratio": ratio, "note": ""})

    pairs = [(r["measured"], r["simulated"]) for r in rows
             if r["simulated"] is not None and r["measured"] is not None]
    metrics = compute_metrics("D5", pairs)
    return D5RunResult(cases=rows, metrics=metrics)
