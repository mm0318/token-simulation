# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""Unit tests for dimension runners and run_all / compare."""

import json
import pytest

pytestmark = pytest.mark.unit


class TestD2CommRunner:
    def test_runs_on_real_jsonl(self):
        from tools.validate.dimensions.d2_comm import run

        result = run()
        # Sanity bound: loose enough to absorb new topology/dtype coverage in V4
        # (GB200 NVL72 + multinode + fp32 measurements). Actual regression
        # protection is provided by bench/reports/ diff, not this test.
        assert result.metrics.cases >= 20
        assert result.metrics.mape < 2.0, f"D2 MAPE suspiciously high: {result.metrics.mape:.3f}"

    def test_derive_bus_bw_all_reduce(self):
        from tools.validate.dimensions.d2_comm import _derive_bus_bw_gbs

        # 1 GiB all_reduce at 100 ms on 4 GPUs:
        # algbw = 1073741824 / 0.1 / 1e9 ≈ 10.74 GB/s
        # bus_bw = algbw * 2 * 3/4 = 16.11 GB/s
        bw = _derive_bus_bw_gbs("all_reduce", 4, 100.0, 1073741824)
        assert 16 < bw < 17

    def test_derive_bus_bw_alltoall(self):
        from tools.validate.dimensions.d2_comm import _derive_bus_bw_gbs

        # 1 GiB alltoall on 8 GPUs: bus_bw = algbw * 7/8
        bw = _derive_bus_bw_gbs("alltoall", 8, 100.0, 1073741824)
        assert 9 < bw < 10


class TestD3E2ELatencyRunner:
    def test_dp_attn_remapping(self):
        from tools.validate.dimensions.d3_e2e_latency import _remap_source_parallelism

        # SemiAnalysis DP-attn case: num_gpus=16, 2 workers, tp_source=8, ep=8.
        # Old mapping: tp=1, dp=8, ep=8, moe_tp=1.
        par = {"tp": 8, "dp": 1, "ep": 8, "dp_attn": True}
        tp, dp, ep, moe_tp, pp = _remap_source_parallelism(par, num_gpus=16, num_workers=2)
        assert (tp, dp, ep, moe_tp) == (1, 8, 8, 1)

    def test_non_dp_attn_preserves_tp(self):
        from tools.validate.dimensions.d3_e2e_latency import _remap_source_parallelism

        # TP8 non-dp-attn: tp=8, dp=1, ep=8, moe_tp=tp/ep=1.
        par = {"tp": 8, "dp": 1, "ep": 8, "dp_attn": False}
        tp, dp, ep, moe_tp, pp = _remap_source_parallelism(par, num_gpus=8, num_workers=1)
        assert (tp, dp, ep, moe_tp) == (8, 1, 8, 1)

    def test_moe_tp_floor_one(self):
        from tools.validate.dimensions.d3_e2e_latency import _remap_source_parallelism

        # ep > tp would give moe_tp < 1; must floor to 1.
        par = {"tp": 1, "dp": 1, "ep": 8, "dp_attn": False}
        tp, dp, ep, moe_tp, pp = _remap_source_parallelism(par, num_gpus=8, num_workers=1)
        assert moe_tp == 1


class TestRunAllReport:
    def test_build_report_shape(self, tmp_path):
        from tools.validate.metrics import DimensionMetrics
        from tools.validate.run_all import build_report

        class FakeResult:
            def __init__(self, cases): self.cases = cases

        pd_metrics = {
            "D2": DimensionMetrics("D2", 20, 0.073, 1.007, 0.99, 1.11, 0.95, 1.0),
            "D3": DimensionMetrics("D3", 19, 0.387, 1.114, 1.19, 1.76, 0.16, 0.68),
        }
        results = {
            "D2": FakeResult([{"id": "x", "ratio": 1.4, "measured": 10, "simulated": 14}]),
            "D3": FakeResult([{"id": "y", "ratio": 2.47, "measured": 10, "simulated": 24.7}]),
        }
        report = build_report(results, pd_metrics, sha="abc123")
        assert report["commit"] == "abc123"
        assert report["D2"]["mape"] == pytest.approx(0.073)
        assert report["overall"]["total_cases"] == 39
        # D1 skipped (not in pd_metrics) → marked skipped
        assert report["D1"].get("skipped")
        # worst_10 sorted by |ratio - 1|
        assert report["worst_10"][0]["id"] == "y"  # 2.47 wins over 1.4

    def test_format_markdown_handles_skipped(self):
        from tools.validate.run_all import format_markdown

        report = {
            "commit": "abc", "overall": {"geomean_ratio": 1.1, "total_cases": 20},
            "D1": {"skipped": True, "cases": 0, "mape": None},
            "D2": {"cases": 20, "mape": 0.07, "geomean_ratio": 1.01,
                   "p50_ratio": 1.0, "p90_ratio": 1.1,
                   "pass_strict": 0.95, "pass_loose": 1.0},
            "D3": {"skipped": True, "cases": 0, "mape": None},
            "D4": {"skipped": True, "cases": 0, "mape": None},
            "D5": {"skipped": True, "cases": 0, "mape": None},
            "worst_10": [],
        }
        md = format_markdown(report)
        assert "Bench accuracy report" in md
        assert "_skipped_" in md
        assert "0.070" in md


class TestCompare:
    def test_self_comparison_is_stable(self):
        from tools.validate.compare import compare

        report = {
            "D2": {"cases": 20, "mape": 0.073},
            "D3": {"cases": 19, "mape": 0.387},
            "D5": {"cases": 2, "mape": 0.772},
        }
        rows, regressed = compare(report, report)
        assert not regressed
        for row in rows:
            if row["status"] not in ("skipped",):
                assert row["status"] == "stable"

    def test_regression_above_threshold(self):
        from tools.validate.compare import compare

        old = {"D2": {"cases": 20, "mape": 0.10}}
        new = {"D2": {"cases": 20, "mape": 0.11}}  # +10% relative
        rows, regressed = compare(old, new, threshold=0.05)
        assert regressed
        d2 = [r for r in rows if r["dim"] == "D2"][0]
        assert d2["status"] == "REGRESSED"

    def test_improvement_not_flagged(self):
        from tools.validate.compare import compare

        old = {"D2": {"cases": 20, "mape": 0.20}}
        new = {"D2": {"cases": 20, "mape": 0.15}}  # -25% relative
        rows, regressed = compare(old, new, threshold=0.05)
        assert not regressed
        d2 = [r for r in rows if r["dim"] == "D2"][0]
        assert d2["status"] == "improved"

    def test_small_delta_is_stable(self):
        from tools.validate.compare import compare

        old = {"D2": {"cases": 20, "mape": 0.10}}
        new = {"D2": {"cases": 20, "mape": 0.102}}  # +2% relative
        rows, regressed = compare(old, new, threshold=0.05)
        assert not regressed
        d2 = [r for r in rows if r["dim"] == "D2"][0]
        assert d2["status"] == "stable"


class TestBaselineReport:
    def test_baseline_json_present_and_valid(self):
        from pathlib import Path

        baseline_path = Path("/home/user/aiconfigurator/bench/reports/baseline.json")
        assert baseline_path.exists(), "V2 must produce bench/reports/baseline.json"
        with open(baseline_path) as f:
            report = json.load(f)
        assert "commit" in report
        assert "overall" in report
        assert report["D2"]["cases"] > 0, "baseline must have at least D2 cases"
