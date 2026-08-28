# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""Unit tests for the bench/ JSONL loader + schema validator."""

import json
import tempfile
from pathlib import Path
from unittest.mock import patch

import pytest

from tools.validate.loader import (
    DIMENSIONS,
    _validate_against_schema,
    load_all,
    load_dim,
    load_schema,
)

pytestmark = pytest.mark.unit


class TestSchemaValidator:
    """Minimal-draft-2020-12 validator covers what bench/ schemas need."""

    def test_required_field_missing(self):
        schema = {"type": "object", "required": ["a"], "properties": {"a": {"type": "string"}}}
        errs = _validate_against_schema({}, schema)
        assert any("required field 'a'" in e for e in errs)

    def test_type_mismatch(self):
        schema = {"type": "integer"}
        errs = _validate_against_schema("hello", schema)
        assert errs and "expected type integer" in errs[0]

    def test_enum_rejects_wrong_value(self):
        schema = {"type": "string", "enum": ["a", "b"]}
        errs = _validate_against_schema("c", schema)
        assert any("not in enum" in e for e in errs)

    def test_const_must_match(self):
        schema = {"const": "aggregate_tps / num_gpus"}
        errs = _validate_against_schema("something else", schema)
        assert errs
        errs_ok = _validate_against_schema("aggregate_tps / num_gpus", schema)
        assert not errs_ok

    def test_additional_properties_false(self):
        schema = {"type": "object", "additionalProperties": False, "properties": {"a": {"type": "string"}}}
        errs = _validate_against_schema({"a": "x", "b": "y"}, schema)
        assert any("unexpected field 'b'" in e for e in errs)

    def test_integer_minimum(self):
        schema = {"type": "integer", "minimum": 10}
        assert _validate_against_schema(5, schema)
        assert not _validate_against_schema(10, schema)
        assert not _validate_against_schema(20, schema)

    def test_exclusive_minimum(self):
        schema = {"type": "number", "exclusiveMinimum": 0}
        assert _validate_against_schema(0, schema)
        assert _validate_against_schema(-1, schema)
        assert not _validate_against_schema(0.01, schema)

    def test_pattern(self):
        schema = {"type": "string", "pattern": "^[a-z]+$"}
        assert _validate_against_schema("ABC", schema)
        assert not _validate_against_schema("abc", schema)

    def test_nested_object(self):
        schema = {
            "type": "object",
            "properties": {
                "inner": {"type": "object", "required": ["x"], "properties": {"x": {"type": "integer"}}},
            },
        }
        errs = _validate_against_schema({"inner": {"x": "not_int"}}, schema)
        assert any("inner.x" in e for e in errs)

    def test_boolean_not_integer(self):
        """bool should not satisfy integer schemas (True==1 trap)."""
        schema = {"type": "integer", "minimum": 0}
        errs = _validate_against_schema(True, schema)
        assert errs


class TestSchemaFiles:
    """Every dimension has a schema file that parses and has required fields."""

    @pytest.mark.parametrize("dim", DIMENSIONS)
    def test_schema_loads(self, dim):
        schema = load_schema(dim)
        assert "type" in schema or "properties" in schema or "oneOf" in schema
        assert "$schema" in schema

    def test_d4_per_gpu_convention_is_const(self):
        schema = load_schema("D4")
        field = schema["properties"]["per_gpu_convention"]
        assert field.get("const") == "aggregate_tps / num_gpus"

    def test_d5_per_gpu_convention_is_const(self):
        schema = load_schema("D5")
        field = schema["properties"]["per_gpu_convention"]
        assert field.get("const") == "aggregate_tps / num_gpus"


class TestRepoGroundTruth:
    """The real JSONL files in bench/ all validate cleanly."""

    def test_all_jsonl_valid(self):
        all_cases, errors = load_all()
        assert errors == [], f"validation errors:\n" + "\n".join(str(e) for e in errors)
        total = sum(len(c) for c in all_cases.values())
        assert total > 0, "no ground-truth cases loaded"

    def test_d2_comm_has_cases(self):
        cases, errors = load_dim("D2")
        assert errors == []
        assert len(cases) >= 20, f"expected at least 20 NCCL cases, got {len(cases)}"

    def test_d3_e2e_latency_has_cases(self):
        cases, errors = load_dim("D3")
        assert errors == []
        assert len(cases) >= 14

    def test_d5_scale_up_has_cases(self):
        cases, errors = load_dim("D5")
        assert errors == []
        assert len(cases) >= 2

    def test_unique_ids_across_all_dims(self):
        all_cases, _ = load_all()
        ids_per_dim = {dim: {c.id for c in cases} for dim, cases in all_cases.items()}
        # Within a dimension IDs must be unique (loader enforces this).
        for dim, ids in ids_per_dim.items():
            assert len(ids) == len(all_cases[dim]), f"{dim} has duplicate ids"


class TestLoaderErrorHandling:
    """Loader returns errors for malformed input; valid rows still come through."""

    def test_duplicate_id_within_file(self, tmp_path, monkeypatch):
        # Build a temp bench dir with one bad file and minimal schema.
        bench = tmp_path / "bench"
        (bench / "schemas").mkdir(parents=True)
        (bench / "ground_truth" / "d2_comm").mkdir(parents=True)
        # Minimal schema covering just 'id'.
        (bench / "schemas" / "d2_comm.schema.json").write_text(json.dumps({
            "type": "object", "required": ["id"],
            "properties": {"id": {"type": "string"}},
            "additionalProperties": True,
        }))
        (bench / "ground_truth" / "d2_comm" / "x.jsonl").write_text(
            '{"id": "dup"}\n{"id": "dup"}\n{"id": "ok"}\n'
        )
        monkeypatch.setattr("tools.validate.loader.bench_dir", lambda: bench)
        cases, errors = load_dim("D2")
        ids = [c.id for c in cases]
        assert "dup" in ids and "ok" in ids
        assert any("duplicate id" in e.message for e in errors)

    def test_malformed_json(self, tmp_path, monkeypatch):
        bench = tmp_path / "bench"
        (bench / "schemas").mkdir(parents=True)
        (bench / "ground_truth" / "d2_comm").mkdir(parents=True)
        (bench / "schemas" / "d2_comm.schema.json").write_text(json.dumps({
            "type": "object", "required": ["id"], "properties": {"id": {"type": "string"}},
            "additionalProperties": True,
        }))
        (bench / "ground_truth" / "d2_comm" / "x.jsonl").write_text(
            '{"id": "ok"}\nnot valid json\n{"id": "ok2"}\n'
        )
        monkeypatch.setattr("tools.validate.loader.bench_dir", lambda: bench)
        cases, errors = load_dim("D2")
        assert len(cases) == 2
        assert any("invalid JSON" in e.message for e in errors)
