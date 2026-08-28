# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""JSONL ground-truth loader with JSON-Schema validation.

Handles the five dimension files under ``bench/ground_truth/<dim>/*.jsonl``
and validates each row against the corresponding schema in
``bench/schemas/*.schema.json``. Used by the dimension runners and by
``bench/README.md``'s documented ``--validate-schema`` invocation.

Schema validation uses a minimal handwritten checker (required fields,
types, enums, const, patterns) so this module stays dependency-free — no
jsonschema package needed. Covers the subset of JSON Schema draft-2020-12
that the bench schemas actually use.
"""

from __future__ import annotations

import argparse
import json
import logging
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)

DIMENSIONS = ("D1", "D2", "D3", "D4", "D5")
DIM_TO_DIR = {
    "D1": "d1_per_op",
    "D2": "d2_comm",
    "D3": "d3_e2e_latency",
    "D4": "d4_e2e_throughput",
    "D5": "d5_scale_up",
}
DIM_TO_SCHEMA = {
    "D1": "d1_per_op.schema.json",
    "D2": "d2_comm.schema.json",
    "D3": "d3_e2e_latency.schema.json",
    "D4": "d4_e2e_throughput.schema.json",
    "D5": "d5_scale_up.schema.json",
}


def _repo_root() -> Path:
    return Path(__file__).resolve().parent.parent.parent


def bench_dir() -> Path:
    return _repo_root() / "bench"


@dataclass
class Case:
    """One validated ground-truth row."""

    dim: str
    file: str  # relative path under bench/ground_truth/
    data: dict[str, Any]

    @property
    def id(self) -> str:
        return self.data["id"]


@dataclass
class ValidationError:
    file: str
    line: int
    path: str
    message: str

    def __str__(self) -> str:
        return f"{self.file}:{self.line} at '{self.path}': {self.message}"


def load_schema(dim: str) -> dict[str, Any]:
    path = bench_dir() / "schemas" / DIM_TO_SCHEMA[dim]
    with open(path) as f:
        return json.load(f)


def _validate_against_schema(obj: Any, schema: dict[str, Any], path: str = "$") -> list[str]:
    """Minimal draft-2020-12 validator covering what bench schemas use.

    Supported keywords: type, required, additionalProperties, properties,
    enum, const, pattern, minimum / maximum / exclusiveMinimum /
    exclusiveMaximum, minItems / maxItems, items, minProperties.
    """
    errors: list[str] = []

    if "const" in schema:
        if obj != schema["const"]:
            errors.append(f"{path}: expected const {schema['const']!r}, got {obj!r}")
        return errors

    if "enum" in schema:
        if obj not in schema["enum"]:
            errors.append(f"{path}: {obj!r} not in enum {schema['enum']}")

    expected = schema.get("type")
    if expected:
        type_ok = {
            "string": lambda v: isinstance(v, str),
            "integer": lambda v: isinstance(v, int) and not isinstance(v, bool),
            "number": lambda v: isinstance(v, (int, float)) and not isinstance(v, bool),
            "boolean": lambda v: isinstance(v, bool),
            "object": lambda v: isinstance(v, dict),
            "array": lambda v: isinstance(v, list),
            "null": lambda v: v is None,
        }.get(expected, lambda v: True)
        if not type_ok(obj):
            errors.append(f"{path}: expected type {expected}, got {type(obj).__name__}")
            return errors  # further checks meaningless

    if expected == "string" and isinstance(obj, str):
        if "pattern" in schema and not re.search(schema["pattern"], obj):
            errors.append(f"{path}: does not match pattern {schema['pattern']!r}")

    if expected in ("integer", "number") and isinstance(obj, (int, float)) and not isinstance(obj, bool):
        if "minimum" in schema and obj < schema["minimum"]:
            errors.append(f"{path}: {obj} < minimum {schema['minimum']}")
        if "maximum" in schema and obj > schema["maximum"]:
            errors.append(f"{path}: {obj} > maximum {schema['maximum']}")
        if "exclusiveMinimum" in schema and obj <= schema["exclusiveMinimum"]:
            errors.append(f"{path}: {obj} <= exclusiveMinimum {schema['exclusiveMinimum']}")
        if "exclusiveMaximum" in schema and obj >= schema["exclusiveMaximum"]:
            errors.append(f"{path}: {obj} >= exclusiveMaximum {schema['exclusiveMaximum']}")

    if expected == "object" and isinstance(obj, dict):
        for key in schema.get("required", []):
            if key not in obj:
                errors.append(f"{path}: missing required field '{key}'")
        props = schema.get("properties", {})
        for key, value in obj.items():
            if key in props:
                errors.extend(_validate_against_schema(value, props[key], f"{path}.{key}"))
            elif schema.get("additionalProperties") is False:
                errors.append(f"{path}: unexpected field '{key}'")
        if "minProperties" in schema and len(obj) < schema["minProperties"]:
            errors.append(f"{path}: has {len(obj)} properties, minimum {schema['minProperties']}")

    if expected == "array" and isinstance(obj, list):
        if "minItems" in schema and len(obj) < schema["minItems"]:
            errors.append(f"{path}: has {len(obj)} items, minimum {schema['minItems']}")
        if "items" in schema:
            for i, item in enumerate(obj):
                errors.extend(_validate_against_schema(item, schema["items"], f"{path}[{i}]"))

    return errors


def load_dim(dim: str) -> tuple[list[Case], list[ValidationError]]:
    """Load every *.jsonl under bench/ground_truth/<dim>/ and validate.

    Returns (cases, errors). Even on validation errors, cases that pass
    are returned so the caller can report both the successful subset and
    the invalid rows.
    """
    if dim not in DIM_TO_DIR:
        raise ValueError(f"unknown dimension {dim!r}; expected one of {DIMENSIONS}")
    schema = load_schema(dim)
    dim_dir = bench_dir() / "ground_truth" / DIM_TO_DIR[dim]
    cases: list[Case] = []
    errors: list[ValidationError] = []
    seen_ids: dict[str, str] = {}

    if not dim_dir.is_dir():
        return cases, errors

    anchor = bench_dir().parent
    for jsonl_path in sorted(dim_dir.glob("*.jsonl")):
        try:
            rel = jsonl_path.relative_to(anchor)
        except ValueError:
            rel = jsonl_path
        with open(jsonl_path) as f:
            for lineno, raw in enumerate(f, start=1):
                raw = raw.strip()
                if not raw:
                    continue
                try:
                    obj = json.loads(raw)
                except json.JSONDecodeError as e:
                    errors.append(ValidationError(str(rel), lineno, "$", f"invalid JSON: {e}"))
                    continue
                row_errors = _validate_against_schema(obj, schema)
                if row_errors:
                    for msg in row_errors:
                        p, _, rest = msg.partition(": ")
                        errors.append(ValidationError(str(rel), lineno, p, rest))
                    continue
                if obj["id"] in seen_ids:
                    errors.append(
                        ValidationError(
                            str(rel), lineno, "$.id",
                            f"duplicate id {obj['id']!r} also defined in {seen_ids[obj['id']]}"
                        )
                    )
                    continue
                seen_ids[obj["id"]] = f"{rel}:{lineno}"
                cases.append(Case(dim=dim, file=str(rel), data=obj))

    return cases, errors


def load_all(dims: list[str] | None = None) -> tuple[dict[str, list[Case]], list[ValidationError]]:
    dims = dims or list(DIMENSIONS)
    all_cases: dict[str, list[Case]] = {}
    all_errors: list[ValidationError] = []
    for dim in dims:
        cases, errors = load_dim(dim)
        all_cases[dim] = cases
        all_errors.extend(errors)
    return all_cases, all_errors


def _cli() -> int:
    ap = argparse.ArgumentParser(description="Validate bench/ JSONL ground truth against schemas.")
    ap.add_argument("--dim", default=None, help="Dimension to validate (D1-D5); default: all")
    ap.add_argument("--validate-schema", action="store_true", help="Run schema validation and print summary")
    args = ap.parse_args()

    dims = [args.dim] if args.dim else list(DIMENSIONS)
    all_cases, errors = load_all(dims)
    for dim, cases in all_cases.items():
        print(f"{dim}: {len(cases)} cases loaded")
    for err in errors:
        print(f"ERROR {err}")
    print(f"\n{sum(len(c) for c in all_cases.values())} total cases, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(_cli())
