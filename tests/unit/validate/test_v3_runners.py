# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""Unit tests for V3 runners (D1 per-op + D4 throughput)."""

import json
from pathlib import Path

import pytest

pytestmark = pytest.mark.unit


class TestD1PerOpRunner:
    def test_shape_filter_list_match(self):
        from tools.validate.dimensions.d1_per_op import _row_matches

        assert _row_matches({"m": "4096", "n": "4096", "k": "4096"},
                            {"m": [4096, 8192], "n_eq_m": True, "k": [4096]})
        assert not _row_matches({"m": "2048", "n": "2048", "k": "4096"},
                                {"m": [4096, 8192]})

    def test_shape_filter_n_eq_m(self):
        from tools.validate.dimensions.d1_per_op import _row_matches

        # n == m enforced
        assert _row_matches({"m": "4096", "n": "4096"}, {"n_eq_m": True})
        assert not _row_matches({"m": "4096", "n": "8192"}, {"n_eq_m": True})

    def test_shape_filter_empty_matches_all(self):
        from tools.validate.dimensions.d1_per_op import _row_matches

        assert _row_matches({"m": "4096"}, {})

    def test_runs_on_real_silicon_csv(self):
        """D1 against the shipped silicon CSVs produces a non-empty metric."""
        from tools.validate.dimensions.d1_per_op import run

        result = run(max_samples_per_rule=10)
        # B200 + H200 rules × up to 10 samples each → expect >= 2 samples.
        assert result.metrics.cases >= 2
        # Simulator lives within ±60% of silicon for typical GEMM shapes.
        assert result.metrics.mape < 0.60


class TestD4ThroughputRunner:
    def test_find_max_batch_monotonic_sweep(self):
        """With a stub simulator, runner picks the largest batch under SLA."""
        from tools.validate.dimensions.d4_throughput import _find_max_batch_under_sla

        # Stub: monkey-patch _simulate_one_batch to return linear-in-batch tpot.
        import tools.validate.dimensions.d4_throughput as mod

        original = mod._simulate_one_batch

        def stub(data, per_dp_batch, **kwargs):
            # tpot grows linearly: 1 ms per batch token
            return float(per_dp_batch), float(per_dp_batch) * 100.0, None

        mod._simulate_one_batch = stub
        try:
            case = {"parallelism": {}, "workload": {}, "num_gpus": 1,
                    "model_hf_id": "x", "system": "y", "dtype": "fp8"}
            best_batch, best_metric, best_tps, _ = _find_max_batch_under_sla(
                case, sla_ms=10.0, sweep=[1, 2, 4, 8, 16, 32],
                backend_version="simulation", db_mode="empirical", phase="decode",
            )
            # Largest batch where tpot <= 10: batch=8 (tpot=8).
            assert best_batch == 8
            assert best_metric == 8.0
            assert best_tps == 800.0
        finally:
            mod._simulate_one_batch = original

    def test_sla_too_tight_returns_none(self):
        """When no batch satisfies the SLA, best_batch is None."""
        from tools.validate.dimensions.d4_throughput import _find_max_batch_under_sla
        import tools.validate.dimensions.d4_throughput as mod

        original = mod._simulate_one_batch
        mod._simulate_one_batch = lambda d, b, **kw: (100.0, 10.0, None)  # always 100ms
        try:
            case = {"parallelism": {}, "workload": {}, "num_gpus": 1,
                    "model_hf_id": "x", "system": "y", "dtype": "fp8"}
            best_batch, *_ = _find_max_batch_under_sla(
                case, sla_ms=10.0, sweep=[1, 2, 4],
                backend_version="simulation", db_mode="empirical", phase="decode",
            )
            assert best_batch is None
        finally:
            mod._simulate_one_batch = original

    def test_schema_requires_per_gpu_convention(self):
        """D4 schema must refuse rows that omit the per_gpu_convention field."""
        from tools.validate.loader import _validate_against_schema, load_schema

        schema = load_schema("D4")
        row_ok = {
            "id": "test.x", "phase": "decode", "model_hf_id": "x", "system": "y",
            "num_gpus": 8, "parallelism": {"tp": 8}, "dtype": "fp8",
            "workload": {"isl": 1024, "osl": 128},
            "sla": {"tpot_ms_max": 50.0},
            "measured": {"max_tps_per_gpu": 100.0},
            "per_gpu_convention": "aggregate_tps / num_gpus",
            "source": "test",
        }
        assert _validate_against_schema(row_ok, schema) == []

        row_missing = {k: v for k, v in row_ok.items() if k != "per_gpu_convention"}
        errs = _validate_against_schema(row_missing, schema)
        assert any("per_gpu_convention" in e for e in errs)


class TestBaselineWithV3:
    """After V3, baseline.json has D1 and D4 populated."""

    def test_d1_d4_present(self):
        baseline = Path("/home/user/aiconfigurator/bench/reports/baseline.json")
        with open(baseline) as f:
            report = json.load(f)
        assert report["D1"].get("cases", 0) > 0, "D1 must have cases after V3"
        assert report["D4"].get("cases", 0) > 0, "D4 must have cases after V3"
