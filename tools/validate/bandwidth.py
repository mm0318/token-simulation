"""
Part 1: bandwidth/comm accuracy.

Compares ``query_nccl(EMPIRICAL)`` at saturated message size to measured
NCCL/HCCL/RCCL bus_bw in ``data/*测试报告*.md``.

Usage
-----
::

    PYTHONPATH=. python -m tools.validate.bandwidth                # stdout table
    PYTHONPATH=. python -m tools.validate.bandwidth --report data/validation_bandwidth.md
"""
from __future__ import annotations
import argparse
import sys

from aiconfigurator.sdk import common
from aiconfigurator.sdk.perf_database import get_database, SIMULATION_VERSION
from tools.validate.cases import BANDWIDTH_CASES, PASS_LO, PASS_HI


def _derive_bus_bw(op: str, n_gpus: int, latency_ms: float, msg_bytes: int) -> float:
    """NCCL-convention bus_bw derivation from per-call latency."""
    if latency_ms <= 0:
        return 0.0
    algbw = msg_bytes / (latency_ms / 1000.0) / 1e9   # GB/s
    if op == "all_reduce":
        return algbw * 2.0 * (n_gpus - 1) / n_gpus
    return algbw * (n_gpus - 1) / n_gpus


def run() -> tuple[int, int, list[dict]]:
    """Run all BANDWIDTH_CASES. Returns (n_pass, n_total, rows)."""
    rows: list[dict] = []
    n_pass = 0
    for c in BANDWIDTH_CASES:
        db = get_database(c.system, "sglang", SIMULATION_VERSION)
        if db is None:
            rows.append({
                "system": c.system, "n": c.n_gpus, "op": c.op,
                "measured": c.measured_bus_bw_GBps, "sim_emp": None, "sim_sol": None,
                "ratio": None, "verdict": "DB_LOAD_FAIL", "source": c.source,
            })
            continue
        msg_elem = c.msg_bytes // 2  # half = 2 B / elem
        sol = float(db.query_nccl(common.CommQuantMode.half, c.n_gpus, c.op, msg_elem,
                                  database_mode=common.DatabaseMode.SOL))
        emp = float(db.query_nccl(common.CommQuantMode.half, c.n_gpus, c.op, msg_elem,
                                  database_mode=common.DatabaseMode.EMPIRICAL))
        sim_sol = _derive_bus_bw(c.op, c.n_gpus, sol, c.msg_bytes)
        sim_emp = _derive_bus_bw(c.op, c.n_gpus, emp, c.msg_bytes)
        ratio = sim_emp / c.measured_bus_bw_GBps if c.measured_bus_bw_GBps > 0 else 0.0
        verdict = "PASS" if PASS_LO <= ratio <= PASS_HI else "FAIL"
        if verdict == "PASS":
            n_pass += 1
        rows.append({
            "system": c.system, "n": c.n_gpus, "op": c.op,
            "measured": c.measured_bus_bw_GBps, "sim_sol": sim_sol, "sim_emp": sim_emp,
            "ratio": ratio, "verdict": verdict, "source": c.source,
        })
    return n_pass, len(BANDWIDTH_CASES), rows


def format_table(rows: list[dict], *, md: bool = False) -> str:
    if md:
        out = ["| 系统 | 卡数 | 算子 | 实测 (GB/s) | 仿真 EMP | 比值 | 仿真 SOL | 判定 | 数据来源 |",
               "|---|---|---|---|---|---|---|---|---|"]
        for r in rows:
            ratio = f"{r['ratio']:.2f}×" if r.get("ratio") is not None else "—"
            sim_emp = f"{r['sim_emp']:.2f}" if r.get("sim_emp") is not None else "—"
            sim_sol = f"{r['sim_sol']:.2f}" if r.get("sim_sol") is not None else "—"
            out.append(
                f"| {r['system']} | {r['n']} | {r['op']} | {r['measured']:.2f} | "
                f"{sim_emp} | {ratio} | {sim_sol} | **{r['verdict']}** | {r['source']} |"
            )
        return "\n".join(out)
    else:
        lines = [f"{'system':16s} {'n':>3s} {'op':16s} {'meas':>8s} {'sim_emp':>8s} {'ratio':>8s} {'sim_sol':>8s} {'verdict':>8s}",
                 "-" * 95]
        for r in rows:
            ratio = f"{r['ratio']:.2f}x" if r.get("ratio") is not None else "-"
            sim_emp = f"{r['sim_emp']:.2f}" if r.get("sim_emp") is not None else "-"
            sim_sol = f"{r['sim_sol']:.2f}" if r.get("sim_sol") is not None else "-"
            lines.append(
                f"{r['system']:16s} {r['n']:>3d} {r['op']:16s} {r['measured']:>8.2f} "
                f"{sim_emp:>8s} {ratio:>8s} {sim_sol:>8s} {r['verdict']:>8s}"
            )
        return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--report", default=None, help="Write a markdown-formatted table to this path.")
    args = ap.parse_args()

    n_pass, n_total, rows = run()
    print(format_table(rows))
    print(f"\nPart 1 bandwidth: {n_pass}/{n_total} PASS")

    if args.report:
        with open(args.report, "w", encoding="utf-8") as f:
            f.write("# Part 1：带宽 / 通信精度\n\n")
            f.write(f"**{n_pass}/{n_total} PASS**（|sim/meas| ∈ [{PASS_LO}, {PASS_HI}]）\n\n")
            f.write(format_table(rows, md=True))
            f.write("\n")
        print(f"Wrote {args.report}")
    return 0 if n_pass == n_total else 1


if __name__ == "__main__":
    sys.exit(main())
