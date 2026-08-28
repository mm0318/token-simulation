# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""D1 — per-op kernel precision dimension.

Each JSONL row in ``bench/ground_truth/d1_per_op/*.jsonl`` is a **sampling
rule** over a silicon-measured kernel CSV in
``src/aiconfigurator/systems/data/``. The CSV is the ground truth; this
runner:

  1. Reads the CSV and filters rows by ``shape_filter`` (e.g. m in
     [4096, 8192], n == m, k in [4096, 8192]).
  2. For each matching row, calls the simulator in EMPIRICAL mode for
     the same shape.
  3. Computes ratio = sim / measured and aggregates.

No raw measured numbers are duplicated in bench/ — we'd just drift from
the CSV. The tolerance fields on the sampling rule are informational,
reported alongside the MAPE.
"""

from __future__ import annotations

import csv
import logging
from dataclasses import dataclass, field
from pathlib import Path

from aiconfigurator.sdk import common
from aiconfigurator.sdk.perf_database import SIMULATION_VERSION, get_database

from tools.validate.loader import Case, load_dim
from tools.validate.metrics import DimensionMetrics, compute_metrics

logger = logging.getLogger(__name__)


def _repo_root() -> Path:
    return Path(__file__).resolve().parent.parent.parent.parent


@dataclass
class D1RunResult:
    cases: list[dict] = field(default_factory=list)
    metrics: DimensionMetrics | None = None


def _row_matches(row: dict, shape_filter: dict) -> bool:
    """All filter keys must match. Each key's value is a list (IN) or scalar (==).
    Special keys: 'n_eq_m' (bool) forces n == m; 'k_eq_n' same for k == n.
    """
    if shape_filter.get("n_eq_m") and int(row.get("n", 0)) != int(row.get("m", 0)):
        return False
    if shape_filter.get("k_eq_n") and int(row.get("k", 0)) != int(row.get("n", 0)):
        return False
    for key, want in shape_filter.items():
        if key in ("n_eq_m", "k_eq_n"):
            continue
        if key not in row:
            continue
        val = row[key]
        try:
            val = int(val)
        except (TypeError, ValueError):
            pass
        if isinstance(want, list):
            if val not in want:
                return False
        else:
            if val != want:
                return False
    return True


_DTYPE_TO_GEMM_QUANT = {
    "float16": common.GEMMQuantMode.float16,
    "bfloat16": common.GEMMQuantMode.float16,  # same bytes for our purposes
    "fp8": common.GEMMQuantMode.fp8,
    "fp8_block": common.GEMMQuantMode.fp8_block,
    "fp8_static": common.GEMMQuantMode.fp8_static,
    "nvfp4": common.GEMMQuantMode.nvfp4,
}


def _query_sim(db, op: str, row: dict, dtype: str) -> float | None:
    """Call the appropriate simulator query for this op."""
    quant = _DTYPE_TO_GEMM_QUANT.get(dtype)
    if op == "gemm":
        if quant is None:
            return None
        m = int(row["m"])
        n = int(row["n"])
        k = int(row["k"])
        return float(db.query_gemm(m, n, k, quant, database_mode=common.DatabaseMode.EMPIRICAL))
    # Other ops (attention, MoE, mla_bmm, etc.) land in V3.1; for V3 we
    # scope to gemm since it's the bulk of per-op kernels and has the
    # most thoroughly-tested simulator path.
    return None


def _run_rule(case: Case, max_samples: int) -> list[dict]:
    """Apply one sampling rule to its silicon CSV and compare sim vs measured."""
    data = case.data
    csv_path = _repo_root() / data["silicon_source"]
    if not csv_path.is_file():
        return [{"id": case.id, "measured": None, "simulated": None,
                 "ratio": None, "note": f"silicon csv not found: {csv_path}"}]
    db = get_database(data["system"], data["backend"], SIMULATION_VERSION)
    if db is None:
        return [{"id": case.id, "measured": None, "simulated": None,
                 "ratio": None, "note": f"sim db load failed for {data['system']}"}]

    shape_filter = data.get("shape_filter", {})
    dtype = data["dtype"]
    op = data["op"]
    rows_out: list[dict] = []
    with open(csv_path) as f:
        reader = csv.DictReader(f)
        matched = 0
        for row in reader:
            if not _row_matches(row, shape_filter):
                continue
            # Filter by dtype column in CSV.
            row_dtype = row.get("gemm_dtype") or row.get("dtype")
            if row_dtype and row_dtype.lower() != dtype.lower():
                continue
            try:
                measured_ms = float(row["latency"])
            except (KeyError, ValueError):
                continue
            if measured_ms <= 0:
                continue
            simulated_ms = _query_sim(db, op, row, dtype)
            ratio = simulated_ms / measured_ms if simulated_ms is not None else None
            rows_out.append({
                "id": f"{case.id}[m={row.get('m')} n={row.get('n')} k={row.get('k')}]",
                "rule": case.id,
                "measured": measured_ms,
                "simulated": simulated_ms,
                "ratio": ratio,
                "note": "",
            })
            matched += 1
            if matched >= max_samples:
                break
    if not rows_out:
        return [{"id": case.id, "measured": None, "simulated": None,
                 "ratio": None, "note": "no rows matched shape_filter"}]
    return rows_out


def run(cases: list[Case] | None = None, *, max_samples_per_rule: int = 50) -> D1RunResult:
    if cases is None:
        cases, _ = load_dim("D1")

    all_rows: list[dict] = []
    for case in cases:
        all_rows.extend(_run_rule(case, max_samples_per_rule))

    pairs = [(r["measured"], r["simulated"]) for r in all_rows
             if r["simulated"] is not None and r["measured"] is not None]
    metrics = compute_metrics("D1", pairs)
    return D1RunResult(cases=all_rows, metrics=metrics)
