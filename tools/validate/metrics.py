# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""Accuracy metrics: MAPE / geomean / P50 / P90 / PASS@strict / PASS@loose.

Inputs are paired lists ``(measured, simulated)`` of positive floats. All
metrics handle zero-length input by returning ``None`` (not NaN) so the
report format stays clean.

Thresholds per the approved plan:
  - PASS@strict: ``|ratio - 1| < 0.15``  (±15%)
  - PASS@loose:  ``1/1.5 <= ratio <= 1.5`` (±50%)

The red lines (release gate D4 MAPE ≤ 0.20, PR gate relative regression
> 5%) are evaluated by ``compare.py`` and the CI wrapper — not in this
module, so metric computation stays side-effect-free.
"""

from __future__ import annotations

import math
from dataclasses import dataclass


STRICT_ABS_TOLERANCE = 0.15
LOOSE_RATIO_MIN = 1.0 / 1.5
LOOSE_RATIO_MAX = 1.5


@dataclass
class DimensionMetrics:
    """Quantitative summary of one accuracy dimension."""

    dim: str
    cases: int
    mape: float | None               # mean absolute percentage error
    geomean_ratio: float | None      # exp(mean(ln(sim/measured)))
    p50_ratio: float | None          # median of sim/measured
    p90_ratio: float | None          # 90th percentile
    pass_strict: float | None        # fraction within ±15%
    pass_loose: float | None         # fraction within 1/1.5..1.5

    def to_dict(self) -> dict:
        return {
            "cases": self.cases,
            "mape": _round(self.mape, 4),
            "geomean_ratio": _round(self.geomean_ratio, 4),
            "p50_ratio": _round(self.p50_ratio, 4),
            "p90_ratio": _round(self.p90_ratio, 4),
            "pass_strict": _round(self.pass_strict, 4),
            "pass_loose": _round(self.pass_loose, 4),
        }


def _round(v: float | None, digits: int) -> float | None:
    return None if v is None else round(v, digits)


def _percentile(sorted_vals: list[float], q: float) -> float:
    """Linear-interpolated percentile (q in [0, 1]) on a sorted list."""
    if not sorted_vals:
        raise ValueError("empty input to _percentile")
    if len(sorted_vals) == 1:
        return sorted_vals[0]
    idx = q * (len(sorted_vals) - 1)
    lo = int(idx)
    hi = min(lo + 1, len(sorted_vals) - 1)
    frac = idx - lo
    return sorted_vals[lo] * (1 - frac) + sorted_vals[hi] * frac


def compute_metrics(dim: str, pairs: list[tuple[float, float]]) -> DimensionMetrics:
    """Aggregate metrics across paired (measured, simulated) values.

    Drops non-positive measured values (can't form ratios); simulated=0
    still counts (as full-miss ratio=0). Returns an empty metrics struct
    if no valid pairs remain.
    """
    valid = [(m, s) for m, s in pairs if m > 0 and s is not None and s >= 0]
    n = len(valid)
    if n == 0:
        return DimensionMetrics(dim=dim, cases=0, mape=None, geomean_ratio=None,
                                p50_ratio=None, p90_ratio=None,
                                pass_strict=None, pass_loose=None)

    ratios = [s / m for m, s in valid]
    ape = [abs(s - m) / m for m, s in valid]
    mape = sum(ape) / n

    # geomean over strictly-positive ratios only (sim=0 would blow up log)
    log_ratios = [math.log(r) for r in ratios if r > 0]
    geomean = math.exp(sum(log_ratios) / len(log_ratios)) if log_ratios else None

    sorted_ratios = sorted(ratios)
    p50 = _percentile(sorted_ratios, 0.5)
    p90 = _percentile(sorted_ratios, 0.9)

    pass_strict = sum(1 for r in ratios if abs(r - 1.0) < STRICT_ABS_TOLERANCE) / n
    pass_loose = sum(1 for r in ratios if LOOSE_RATIO_MIN <= r <= LOOSE_RATIO_MAX) / n

    return DimensionMetrics(
        dim=dim, cases=n,
        mape=mape, geomean_ratio=geomean,
        p50_ratio=p50, p90_ratio=p90,
        pass_strict=pass_strict, pass_loose=pass_loose,
    )


def overall_geomean_ratio(per_dim: dict[str, DimensionMetrics]) -> float | None:
    """Weighted-by-cases geometric mean of per-dimension geomean ratios."""
    log_sum = 0.0
    cases_sum = 0
    for m in per_dim.values():
        if m.geomean_ratio is None or m.cases == 0 or m.geomean_ratio <= 0:
            continue
        log_sum += math.log(m.geomean_ratio) * m.cases
        cases_sum += m.cases
    if cases_sum == 0:
        return None
    return math.exp(log_sum / cases_sum)
