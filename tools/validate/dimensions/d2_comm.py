# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""D2 — communication-bandwidth accuracy dimension.

For each case in ``bench/ground_truth/d2_comm/*.jsonl``, queries
``PerfDatabase.query_nccl`` in EMPIRICAL mode, derives NCCL-convention
bus_bw from the returned latency, and compares to the measured value.
Returns per-case ratios + a DimensionMetrics summary.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field

from aiconfigurator.sdk import common
from aiconfigurator.sdk.perf_database import SIMULATION_VERSION, get_database

from tools.validate.loader import Case, load_dim
from tools.validate.metrics import DimensionMetrics, compute_metrics

logger = logging.getLogger(__name__)


_DTYPE_BYTES = {
    "float16": 2,
    "bfloat16": 2,
    "float32": 4,
    "fp8": 1,
    "int8": 1,
}


def _derive_bus_bw_gbs(operation: str, num_gpus: int, latency_ms: float, msg_bytes: int) -> float:
    """NCCL bus_bw from single-call latency, following NCCL-tests convention.

    algbw = bytes / time
    bus_bw = algbw * 2*(N-1)/N    (all_reduce, uses 2 passes)
    bus_bw = algbw * (N-1)/N      (all_gather, reduce_scatter, alltoall)
    """
    if latency_ms <= 0:
        return 0.0
    algbw_gbs = msg_bytes / (latency_ms / 1000.0) / 1e9
    if operation == "all_reduce":
        return algbw_gbs * 2.0 * (num_gpus - 1) / num_gpus
    return algbw_gbs * (num_gpus - 1) / num_gpus


@dataclass
class D2RunResult:
    cases: list[dict] = field(default_factory=list)
    metrics: DimensionMetrics | None = None

    @property
    def pairs(self) -> list[tuple[float, float]]:
        return [(c["measured"], c["simulated"]) for c in self.cases if c["simulated"] is not None]


def run(cases: list[Case] | None = None) -> D2RunResult:
    """Run the D2 runner. When cases is None, loads from bench/ automatically."""
    if cases is None:
        cases, _errors = load_dim("D2")

    rows: list[dict] = []
    for case in cases:
        data = case.data
        system = data["system"]
        num_gpus = data["num_gpus"]
        op = data["operation"]
        dtype = data.get("dtype", "float16")
        msg_bytes = data["message_size_bytes"]
        measured = data["measured_bus_bw_GBs"]

        db = get_database(system, "sglang", SIMULATION_VERSION)
        if db is None:
            rows.append({
                "id": case.id, "measured": measured, "simulated": None,
                "ratio": None, "note": "db_load_failed",
                "source": data.get("source", ""),
            })
            continue

        msg_elem = msg_bytes // _DTYPE_BYTES.get(dtype, 2)
        quant_mode = {
            "float16": common.CommQuantMode.half,
            "bfloat16": common.CommQuantMode.half,  # same element bytes
            "fp8": common.CommQuantMode.fp8,
            "int8": common.CommQuantMode.int8,
        }.get(dtype, common.CommQuantMode.half)

        latency_ms = float(db.query_nccl(
            quant_mode, num_gpus, op, msg_elem,
            database_mode=common.DatabaseMode.EMPIRICAL,
        ))
        simulated = _derive_bus_bw_gbs(op, num_gpus, latency_ms, msg_bytes)
        ratio = simulated / measured if measured > 0 else None
        rows.append({
            "id": case.id, "measured": measured, "simulated": simulated,
            "ratio": ratio, "note": "", "source": data.get("source", ""),
        })

    pairs = [(r["measured"], r["simulated"]) for r in rows if r["simulated"] is not None]
    metrics = compute_metrics("D2", pairs)
    return D2RunResult(cases=rows, metrics=metrics)
