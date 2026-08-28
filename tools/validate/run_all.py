# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""One-command driver for the 5-dimension accuracy evaluation.

Writes ``bench/reports/<git-sha>.json`` and ``<git-sha>.md`` with the
per-dimension metrics (MAPE / geomean / P50/P90 / PASS@strict / PASS@loose),
plus an ``overall`` block and a ``worst_10`` list. Exit code is non-zero
when the release gate fails (D4 MAPE > 0.20 by default).

Usage::

    python -m tools.validate.run_all                      # write <sha>.json+md
    python -m tools.validate.run_all --dims D2,D3         # subset
    python -m tools.validate.run_all --tag baseline       # writes baseline.json
    python -m tools.validate.run_all --backend-version 0.5.9 --db-mode hybrid

The old part-1/part-2/part-3 runners (tools/validate/{bandwidth,e2e,scaleup}.py)
still exist during the migration window and continue to import
``tools.validate.cases``. V5 deletes them.
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import logging
import subprocess
import sys
import time
from pathlib import Path

from tools.validate.loader import DIMENSIONS
from tools.validate.metrics import DimensionMetrics, overall_geomean_ratio

logger = logging.getLogger(__name__)

RELEASE_GATE_D4_MAPE_MAX = 0.20

# Runner registry. D1 + D4 land in V3; gracefully no-op here until then.
_RUNNERS = {}


def _register_runners() -> None:
    global _RUNNERS
    from tools.validate.dimensions import d2_comm, d3_e2e_latency, d5_scale_up

    _RUNNERS = {
        "D2": d2_comm.run,
        "D3": d3_e2e_latency.run,
        "D5": d5_scale_up.run,
    }
    # D1 / D4 runners land in V3; until then they return empty results.
    try:
        from tools.validate.dimensions import d1_per_op  # noqa: F401
        _RUNNERS["D1"] = d1_per_op.run  # type: ignore[attr-defined]
    except ImportError:
        pass
    try:
        from tools.validate.dimensions import d4_throughput  # noqa: F401
        _RUNNERS["D4"] = d4_throughput.run  # type: ignore[attr-defined]
    except ImportError:
        pass


def _git_sha() -> str:
    try:
        return subprocess.check_output(
            ["git", "-C", str(Path(__file__).resolve().parent.parent.parent),
             "rev-parse", "--short", "HEAD"],
            stderr=subprocess.DEVNULL, timeout=2,
        ).decode().strip()
    except Exception:
        return "unknown"


def _reports_dir() -> Path:
    return Path(__file__).resolve().parent.parent.parent / "bench" / "reports"


def _collect_worst(per_dim_results: dict) -> list[dict]:
    """Top-10 cases by |ratio - 1|, across dimensions."""
    all_rows = []
    for dim, result in per_dim_results.items():
        for row in result.cases:
            if row.get("ratio") is None:
                continue
            all_rows.append({
                "dim": dim, "id": row["id"],
                "measured": row["measured"], "simulated": row["simulated"],
                "ratio": row["ratio"],
            })
    all_rows.sort(key=lambda r: abs(r["ratio"] - 1.0), reverse=True)
    return all_rows[:10]


def build_report(per_dim_results: dict, per_dim_metrics: dict[str, DimensionMetrics],
                 *, sha: str, tag: str = "") -> dict:
    overall = {
        "geomean_ratio": overall_geomean_ratio(per_dim_metrics),
        "total_cases": sum(m.cases for m in per_dim_metrics.values()),
    }
    report = {
        "commit": sha,
        "tag": tag,
        "timestamp_unix": int(time.time()),
        "overall": overall,
        "worst_10": _collect_worst(per_dim_results),
    }
    for dim in DIMENSIONS:
        if dim in per_dim_metrics:
            report[dim] = per_dim_metrics[dim].to_dict()
        else:
            report[dim] = {"cases": 0, "mape": None, "skipped": True}
    return report


def format_markdown(report: dict) -> str:
    lines = [
        f"# Bench accuracy report — commit {report['commit']}",
        "",
        f"- **Overall cases**: {report['overall']['total_cases']}",
        f"- **Overall geomean ratio**: {_fmt(report['overall']['geomean_ratio'])}",
        "",
        "## Per-dimension metrics",
        "",
        "| Dim | Cases | MAPE | Geomean | P50 | P90 | PASS@±15% | PASS@±50% |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for dim in DIMENSIONS:
        m = report.get(dim, {})
        if m.get("skipped"):
            lines.append(f"| {dim} | _skipped_ | | | | | | |")
            continue
        lines.append(
            f"| {dim} | {m.get('cases', 0)} "
            f"| {_fmt(m.get('mape'))} | {_fmt(m.get('geomean_ratio'))} "
            f"| {_fmt(m.get('p50_ratio'))} | {_fmt(m.get('p90_ratio'))} "
            f"| {_pct(m.get('pass_strict'))} | {_pct(m.get('pass_loose'))} |"
        )
    lines += ["", "## Worst 10 cases (largest |ratio − 1|)", ""]
    if report["worst_10"]:
        lines.append("| Rank | Dim | Case | Measured | Simulated | Ratio |")
        lines.append("|---|---|---|---|---|---|")
        for i, row in enumerate(report["worst_10"], start=1):
            lines.append(
                f"| {i} | {row['dim']} | `{row['id']}` "
                f"| {row['measured']:.3f} | {row['simulated']:.3f} | {row['ratio']:.2f}× |"
            )
    else:
        lines.append("_(no cases)_")
    lines.append("")
    return "\n".join(lines)


def _fmt(v):
    return "—" if v is None else f"{v:.3f}"


def _pct(v):
    return "—" if v is None else f"{v * 100:.1f}%"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dims", default=",".join(DIMENSIONS),
                    help="Comma-separated dims to run. Default: all.")
    ap.add_argument("--tag", default="",
                    help="If set, also write <tag>.json (e.g. 'baseline').")
    ap.add_argument("--out-dir", default=None,
                    help="Override output directory (default: bench/reports/).")
    ap.add_argument("--backend-version", default="simulation",
                    help="PerfDatabase version for D3/D5 LLM simulations.")
    ap.add_argument("--db-mode", default="empirical",
                    choices=["silicon", "hybrid", "empirical", "sol"])
    ap.add_argument("--no-exit-gate", action="store_true",
                    help="Always exit 0 regardless of D4 MAPE release gate.")
    args = ap.parse_args()

    _register_runners()
    dims = [d.strip().upper() for d in args.dims.split(",") if d.strip()]
    dims = [d for d in dims if d in DIMENSIONS]

    per_dim_results = {}
    per_dim_metrics: dict[str, DimensionMetrics] = {}
    for dim in dims:
        if dim not in _RUNNERS:
            print(f"  [skip] {dim}: runner not yet implemented (lands in V3)")
            continue
        print(f"  [{dim}] running...", flush=True)
        runner = _RUNNERS[dim]
        # D3 / D5 runners accept backend_version + db_mode kwargs.
        if dim in ("D3", "D5"):
            result = runner(backend_version=args.backend_version, db_mode=args.db_mode)
        else:
            result = runner()
        per_dim_results[dim] = result
        per_dim_metrics[dim] = result.metrics
        m = result.metrics
        if m and m.cases:
            print(f"  [{dim}] {m.cases:>4} cases  MAPE={m.mape:.3f}  "
                  f"strict={m.pass_strict:.1%}  loose={m.pass_loose:.1%}")
        else:
            print(f"  [{dim}] (no cases)")

    sha = _git_sha()
    report = build_report(per_dim_results, per_dim_metrics, sha=sha, tag=args.tag)

    out_dir = Path(args.out_dir) if args.out_dir else _reports_dir()
    out_dir.mkdir(parents=True, exist_ok=True)

    json_path = out_dir / f"{sha}.json"
    md_path = out_dir / f"{sha}.md"
    json_path.write_text(json.dumps(report, indent=2, ensure_ascii=False))
    md_path.write_text(format_markdown(report))
    print(f"\nWrote {json_path.relative_to(Path.cwd()) if json_path.is_relative_to(Path.cwd()) else json_path}")

    if args.tag:
        tag_json = out_dir / f"{args.tag}.json"
        tag_md = out_dir / f"{args.tag}.md"
        tag_json.write_text(json.dumps(report, indent=2, ensure_ascii=False))
        tag_md.write_text(format_markdown(report))
        print(f"Wrote {tag_json}")

    # Release gate
    d4 = report.get("D4", {})
    if d4.get("cases") and d4.get("mape") is not None and not args.no_exit_gate:
        if d4["mape"] > RELEASE_GATE_D4_MAPE_MAX:
            print(f"\n❌ RELEASE GATE FAIL: D4 MAPE {d4['mape']:.3f} > {RELEASE_GATE_D4_MAPE_MAX}")
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
