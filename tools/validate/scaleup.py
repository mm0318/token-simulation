"""
Part 3: NVL72 scaleup accuracy (L20A = GB200; GB300 / Vera Rubin via regression).

Usage
-----
::

    PYTHONPATH=. python -m tools.validate.scaleup
    PYTHONPATH=. python -m tools.validate.scaleup --report data/validation_scaleup.md

    # Silicon comparison (needs `git lfs pull` first to fetch the perf tables;
    # otherwise the LFS stubs are treated as absent and fall through to empirical)
    PYTHONPATH=. python -m tools.validate.scaleup --backend-version 0.5.9 --db-mode hybrid
"""
from __future__ import annotations
import argparse
import sys

from tools.breakdown_core import RunConfig, run_phase, _per_isl_metrics
from tools.validate.cases import SCALEUP_CASES, NVL72_REGRESSION_CASES, PASS_LO, PASS_HI


def _simulate(c, *, backend_version: str, db_mode: str) -> tuple[float | None, str | None]:
    enable_wideep = c.parallel["ep"] > 1
    cfg = RunConfig(
        system=c.system, model=c.model, quant=c.quant, db_mode=db_mode,
        backend="sglang", backend_version=backend_version,
        enable_wideep=enable_wideep, pp=1,
        isl=c.isl, osl=c.osl, batch_size=c.batch_size,
        tp=c.parallel["tp"], dp=c.parallel["dp"],
        ep=c.parallel["ep"], moe_tp=c.parallel["moe_tp"],
    )
    try:
        run = run_phase(cfg, phase="decode", stride=32)
    except Exception as e:
        return None, f"{type(e).__name__}: {str(e)[:80]}"
    return _per_isl_metrics(run)["tpot_ms"], None


def run_cases(cases, *, backend_version: str = "simulation",
              db_mode: str = "empirical") -> tuple[int, int, list[dict]]:
    n_pass = 0
    rows: list[dict] = []
    for c in cases:
        sim_tpot, err = _simulate(c, backend_version=backend_version, db_mode=db_mode)
        if err:
            rows.append({"note": c.note, "source": c.source,
                         "measured": c.measured_tpot_ms, "sim": None,
                         "ratio": None, "verdict": "SIM_FAIL", "err": err})
            continue
        ratio = sim_tpot / c.measured_tpot_ms if c.measured_tpot_ms > 0 else 0.0
        verdict = "PASS" if PASS_LO <= ratio <= PASS_HI else "FAIL"
        if verdict == "PASS":
            n_pass += 1
        rows.append({"note": c.note, "source": c.source,
                     "measured": c.measured_tpot_ms, "sim": sim_tpot,
                     "ratio": ratio, "verdict": verdict, "err": None})
    return n_pass, len(cases), rows


def _closer_to_one(a: float | None, b: float | None) -> str:
    if a is None or b is None:
        return "—"
    ea, eb = abs(a - 1.0), abs(b - 1.0)
    if abs(ea - eb) < 0.01:
        return "≈"
    return "HYB" if eb < ea else "EMP"


def format_comparison_table(rows_emp: list[dict], rows_hyb: list[dict],
                            *, md: bool = False) -> str:
    """Side-by-side EMP vs HYB comparison for Part 3 (joined by case note)."""
    by_hyb = {r["note"]: r for r in rows_hyb}
    if md:
        out = [
            "| 用例 | 实测 TPOT | EMP 仿真 | EMP 比值 | EMP 判定 "
            "| HYB 仿真 | HYB 比值 | HYB 判定 | 更贴近 | 数据来源 |",
            "|---|---|---|---|---|---|---|---|---|---|",
        ]
        for re in rows_emp:
            rh = by_hyb.get(re["note"], {})
            se = f"{re['sim']:.2f} ms" if re.get("sim") is not None else "—"
            sh = f"{rh['sim']:.2f} ms" if rh.get("sim") is not None else "—"
            ratio_e = re.get("ratio")
            ratio_h = rh.get("ratio")
            out.append(
                f"| {re['note']} | {re['measured']:.2f} ms | {se} | "
                f"{f'{ratio_e:.2f}×' if ratio_e else '—'} | **{re['verdict']}** | "
                f"{sh} | {f'{ratio_h:.2f}×' if ratio_h else '—'} | "
                f"**{rh.get('verdict', '—')}** | {_closer_to_one(ratio_e, ratio_h)} | "
                f"{re['source']} |"
            )
        return "\n".join(out)
    lines = [f"{'note':54s} {'meas':>7s} {'EMP':>7s} {'r_emp':>7s} "
             f"{'HYB':>7s} {'r_hyb':>7s} {'closer':>7s}  verdict (EMP/HYB)",
             "-" * 112]
    for re in rows_emp:
        rh = by_hyb.get(re["note"], {})
        se = f"{re['sim']:.2f}" if re.get("sim") is not None else "-"
        sh = f"{rh['sim']:.2f}" if rh.get("sim") is not None else "-"
        ratio_e = re.get("ratio")
        ratio_h = rh.get("ratio")
        lines.append(
            f"{re['note']:54s} {re['measured']:>7.2f} {se:>7s} "
            f"{(f'{ratio_e:.2f}x' if ratio_e else '-'):>7s} "
            f"{sh:>7s} {(f'{ratio_h:.2f}x' if ratio_h else '-'):>7s} "
            f"{_closer_to_one(ratio_e, ratio_h):>7s}  "
            f"{re['verdict']}/{rh.get('verdict', '-')}"
        )
    return "\n".join(lines)


def format_table(rows: list[dict], *, md: bool = False) -> str:
    if md:
        out = ["| 用例 | 实测 TPOT | 仿真 TPOT | 比值 | 判定 | 数据来源 |",
               "|---|---|---|---|---|---|"]
        for r in rows:
            if r["sim"] is None:
                out.append(f"| {r['note']} | {r['measured']:.2f} ms | — | — | {r['verdict']} | {r['source']} |")
            else:
                out.append(f"| {r['note']} | {r['measured']:.2f} ms | {r['sim']:.2f} ms | "
                           f"{r['ratio']:.2f}× | **{r['verdict']}** | {r['source']} |")
        return "\n".join(out)
    lines = [f"{'note':58s} {'meas':>8s} {'sim':>8s} {'ratio':>8s} {'verdict':>8s}",
             "-" * 100]
    for r in rows:
        if r["sim"] is None:
            lines.append(f"{r['note']:58s} {r['measured']:>8.2f} {'-':>8s} {'-':>8s} {r['verdict']:>8s}")
        else:
            lines.append(f"{r['note']:58s} {r['measured']:>8.2f} {r['sim']:>8.2f} "
                         f"{r['ratio']:>7.2f}x {r['verdict']:>8s}")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--report", default=None, help="Write markdown table to this path.")
    ap.add_argument("--backend-version", default="simulation",
                    help="PerfDatabase version. 'simulation' = sim-only. '0.5.9' = silicon (needs LFS pull).")
    ap.add_argument("--db-mode", default="empirical", choices=["silicon", "hybrid", "empirical", "sol"],
                    help="Query mode. 'empirical' = SOL+empirical. 'hybrid' pairs with a real version.")
    args = ap.parse_args()
    bv, dm = args.backend_version, args.db_mode

    print(f"=== L20A (GB200 NVL72) measurements [backend={bv}, db_mode={dm}] ===")
    n1, t1, rows1 = run_cases(SCALEUP_CASES, backend_version=bv, db_mode=dm)
    print(format_table(rows1))
    print(f"L20A: {n1}/{t1} PASS")

    print("\n=== NVL72 wide-EP regression (Part 2 SemiAnalysis cases) ===")
    n2, t2, rows2 = run_cases(NVL72_REGRESSION_CASES, backend_version=bv, db_mode=dm)
    print(format_table(rows2))
    print(f"Regression: {n2}/{t2} PASS")

    total_pass = n1 + n2
    total = t1 + t2
    print(f"\nPart 3 scaleup: {total_pass}/{total} PASS overall")

    if args.report:
        with open(args.report, "w", encoding="utf-8") as f:
            f.write("# Part 3：NVL72 scaleup 精度\n\n")
            f.write(f"**L20A：{n1}/{t1} PASS** | **NVL72 回归：{n2}/{t2} PASS** | "
                    f"合计 {total_pass}/{total}  \n")
            f.write(f"后端：`sglang/{bv}` &nbsp;|&nbsp; db_mode：`{dm.upper()}`\n\n")
            f.write("## L20A (GB200 NVL72) 实测\n\n")
            f.write(format_table(rows1, md=True) + "\n\n")
            f.write("## NVL72 wide-EP 回归（抽自 Part 2 SemiAnalysis）\n\n")
            f.write(format_table(rows2, md=True) + "\n")
        print(f"Wrote {args.report}")
    return 0 if total_pass == total else 1


if __name__ == "__main__":
    sys.exit(main())
