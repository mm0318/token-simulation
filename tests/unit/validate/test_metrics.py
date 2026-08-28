# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""Unit tests for accuracy metrics (MAPE / geomean / PASS thresholds)."""

import math

import pytest

from tools.validate.metrics import (
    LOOSE_RATIO_MAX,
    LOOSE_RATIO_MIN,
    STRICT_ABS_TOLERANCE,
    compute_metrics,
    overall_geomean_ratio,
)

pytestmark = pytest.mark.unit


class TestComputeMetrics:
    def test_perfect_match(self):
        m = compute_metrics("D2", [(100.0, 100.0), (200.0, 200.0)])
        assert m.cases == 2
        assert m.mape == 0.0
        assert m.geomean_ratio == pytest.approx(1.0)
        assert m.pass_strict == 1.0
        assert m.pass_loose == 1.0

    def test_pure_overshoot(self):
        # All simulated values are 20% above measured.
        m = compute_metrics("D2", [(100.0, 120.0)] * 10)
        assert m.mape == pytest.approx(0.2)
        assert m.geomean_ratio == pytest.approx(1.2)
        # ±15% strict: 0.2 > 0.15 → fail all
        assert m.pass_strict == 0.0
        # ±50% loose: 1.2 in [0.667, 1.5] → pass all
        assert m.pass_loose == 1.0

    def test_strict_threshold_boundary(self):
        # Strictly beyond ±15%: fail
        m_miss = compute_metrics("D2", [(100.0, 116.0)])
        assert m_miss.pass_strict == 0.0
        # Well within ±15%: pass
        m_just = compute_metrics("D2", [(100.0, 114.0)])
        assert m_just.pass_strict == 1.0

    def test_loose_threshold_boundary(self):
        # 1.5x is allowed (<=)
        m_in = compute_metrics("D2", [(100.0, 150.0)])
        assert m_in.pass_loose == 1.0
        m_out = compute_metrics("D2", [(100.0, 151.0)])
        assert m_out.pass_loose == 0.0
        # 1/1.5 is allowed
        m_in_low = compute_metrics("D2", [(100.0, 100.0 / 1.5)])
        assert m_in_low.pass_loose == 1.0

    def test_empty_input(self):
        m = compute_metrics("D2", [])
        assert m.cases == 0
        assert m.mape is None
        assert m.geomean_ratio is None

    def test_drops_zero_measured(self):
        m = compute_metrics("D2", [(0.0, 5.0), (10.0, 11.0)])
        assert m.cases == 1

    def test_geomean_handles_asymmetric(self):
        """sim=0.5x and sim=2x cancel in geomean but not in MAPE."""
        m = compute_metrics("D2", [(100.0, 50.0), (100.0, 200.0)])
        assert m.geomean_ratio == pytest.approx(1.0, rel=1e-6)
        # MAPE: (0.5 + 1.0) / 2 = 0.75
        assert m.mape == pytest.approx(0.75)

    def test_percentiles(self):
        # 10 cases at ratios 1.0, 1.1, 1.2, ..., 1.9
        pairs = [(100.0, 100.0 + 10 * i) for i in range(10)]
        m = compute_metrics("D2", pairs)
        # p50 is interpolated between r=1.4 and r=1.5 → ~1.45
        assert m.p50_ratio == pytest.approx(1.45, rel=0.01)
        assert m.p90_ratio > m.p50_ratio

    def test_thresholds_match_design(self):
        """Sanity: module-level constants are the approved plan thresholds."""
        assert STRICT_ABS_TOLERANCE == 0.15
        assert LOOSE_RATIO_MIN == pytest.approx(1.0 / 1.5)
        assert LOOSE_RATIO_MAX == 1.5


class TestOverallGeomean:
    def test_weighted_by_cases(self):
        # Dim A: 10 cases, geomean=1.1. Dim B: 1 case, geomean=2.0.
        from tools.validate.metrics import DimensionMetrics

        per_dim = {
            "A": DimensionMetrics("A", 10, 0.1, 1.1, 1.1, 1.15, 1.0, 1.0),
            "B": DimensionMetrics("B", 1, 1.0, 2.0, 2.0, 2.0, 0.0, 0.0),
        }
        g = overall_geomean_ratio(per_dim)
        # Weighted average: (10*ln(1.1) + 1*ln(2.0)) / 11 → exp → ~1.158
        expected = math.exp((10 * math.log(1.1) + 1 * math.log(2.0)) / 11)
        assert g == pytest.approx(expected)

    def test_skips_empty_dims(self):
        from tools.validate.metrics import DimensionMetrics

        per_dim = {
            "A": DimensionMetrics("A", 0, None, None, None, None, None, None),
            "B": DimensionMetrics("B", 5, 0.0, 1.0, 1.0, 1.0, 1.0, 1.0),
        }
        g = overall_geomean_ratio(per_dim)
        assert g == pytest.approx(1.0)
