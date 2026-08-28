# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""Compare two accuracy reports (CI-style regression check).

Usage::

    python -m tools.validate.compare bench/reports/baseline.json bench/reports/<sha>.json

Prints a per-dimension table with MAPE delta + verdict. Exit code:
  0 — no dimension regressed by more than PR_REGRESSION_THRESHOLD_REL (5%)
  1 — at least one dimension regressed beyond threshold
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


PR_REGRESSION_THRESHOLD_REL = 0.05  # 5% relative worsening trips the red line


def _relative_delta(new: float | None, old: float | None) -> float | None:
    if new is None or old is None or old == 0:
        return None
    return (new - old) / old


def compare(old: dict, new: dict, threshold: float = PR_REGRESSION_THRESHOLD_REL) -> tuple[list[dict], bool]:
    """Return (rows, any_regression) where rows describe per-dim changes."""
    rows: list[dict] = []
    any_regression = False
    for dim in ("D1", "D2", "D3", "D4", "D5"):
        old_m = old.get(dim, {})
        new_m = new.get(dim, {})
        if old_m.get("skipped") or new_m.get("skipped") \
           or old_m.get("cases", 0) == 0 or new_m.get("cases", 0) == 0:
            rows.append({"dim": dim, "status": "skipped",
                         "old_mape": old_m.get("mape"),
                         "new_mape": new_m.get("mape"),
                         "delta_rel": None})
            continue
        delta = _relative_delta(new_m.get("mape"), old_m.get("mape"))
        # Negative delta means MAPE dropped = improvement.
        if delta is not None and delta > threshold:
            verdict = "REGRESSED"
            any_regression = True
        elif delta is not None and delta < -threshold:
            verdict = "improved"
        else:
            verdict = "stable"
        rows.append({"dim": dim, "status": verdict,
                     "old_mape": old_m["mape"], "new_mape": new_m["mape"],
                     "delta_rel": delta,
                     "old_cases": old_m.get("cases"),
                     "new_cases": new_m.get("cases")})
    return rows, any_regression


def format_table(rows: list[dict], *, baseline_path: str, head_path: str) -> str:
    lines = [
        f"# Accuracy delta: {Path(baseline_path).stem} → {Path(head_path).stem}",
        "",
        "| Dim | Baseline MAPE | Head MAPE | Δ (rel) | Cases | Verdict |",
        "|---|---|---|---|---|---|",
    ]
    for r in rows:
        if r["status"] == "skipped":
            lines.append(f"| {r['dim']} | — | — | — | — | _skipped_ |")
            continue
        d = r["delta_rel"]
        arrow = "↓" if d is not None and d < 0 else ("↑" if d is not None and d > 0 else "=")
        emoji = {"REGRESSED": "❌", "improved": "✅", "stable": "≈"}.get(r["status"], "")
        lines.append(
            f"| {r['dim']} "
            f"| {r['old_mape']:.3f} | {r['new_mape']:.3f} "
            f"| {arrow} {abs(d) * 100:.1f}% "
            f"| {r['old_cases']}→{r['new_cases']} "
            f"| {emoji} {r['status']} |"
        )
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("baseline", help="Path to prior report .json")
    ap.add_argument("head", help="Path to new report .json")
    ap.add_argument("--threshold", type=float, default=PR_REGRESSION_THRESHOLD_REL,
                    help=f"Relative regression threshold (default: {PR_REGRESSION_THRESHOLD_REL})")
    ap.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = ap.parse_args()

    with open(args.baseline) as f:
        old = json.load(f)
    with open(args.head) as f:
        new = json.load(f)

    rows, any_regression = compare(old, new, threshold=args.threshold)
    if args.format == "json":
        print(json.dumps({"rows": rows, "regressed": any_regression}, indent=2))
    else:
        print(format_table(rows, baseline_path=args.baseline, head_path=args.head))

    return 1 if any_regression else 0


if __name__ == "__main__":
    sys.exit(main())
