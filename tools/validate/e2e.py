"""
Part 2: PD-disaggregated decode end-to-end accuracy.

Compares sim TPOT and tok/s/gpu to measured values from SemiAnalysis InferenceX.

Usage
-----
::

    PYTHONPATH=. python -m tools.validate.e2e
    PYTHONPATH=. python -m tools.validate.e2e --report data/validation_e2e.md

    # Use silicon data where available (requires `git lfs pull` first to
    # fetch the actual CSV files; without LFS pull they are stubs).
    PYTHONPATH=. python -m tools.validate.e2e --backend-version 0.5.9 --db-mode hybrid
"""
from __future__ import annotations
import argparse
import sys

from tools.breakdown_core import RunConfig, run_phase, _per_isl_metrics
from tools.validate.cases import E2E_CASES, PASS_LO, PASS_HI


def _map_to_runconfig(c) -> tuple[dict, int, bool]:
    """SemiAnalysis (decode_tp / ep / dp_attn / num_worker) → RunConfig kwargs."""
    if c.decode_dp_attn:
        tp, dp = 1, c.decode_num_gpus // c.decode_num_worker
        ep, moe_tp = c.decode_ep, 1
    else:
        tp = c.decode_tp
        dp = 1
        ep = c.decode_ep
        moe_tp = (c.decode_tp // c.decode_ep) if c.decode_ep > 0 else 1
        if moe_tp < 1:
            moe_tp = 1
    conc_per_worker = c.concurrency // max(c.decode_num_worker, 1)
    per_dp_batch = max(1, conc_per_worker // max(dp, 1))
    enable_wideep = c.decode_ep > 1
    return {"tp": tp, "dp": dp, "ep": ep, "moe_tp": moe_tp}, per_dp_batch, enable_wideep


def _simulate(c, *, backend_version: str, db_mode: str) -> tuple[float | None, float | None, str | None]:
    parallel, per_dp_batch, enable_wideep = _map_to_runconfig(c)
    cfg = RunConfig(
        system=c.system, model=c.model, quant=c.quant, db_mode=db_mode,
        backend="sglang", backend_version=backend_version,
        enable_wideep=enable_wideep, pp=1,
        isl=c.isl, osl=c.osl, batch_size=per_dp_batch,
        **parallel,
    )
    try:
        run = run_phase(cfg, phase="decode", stride=32)
    except Exception as e:
        return None, None, f"{type(e).__name__}: {str(e)[:80]}"
    m = _per_isl_metrics(run)
    return m["tpot_ms"], m["tokens_s_gpu"], None


def run(backend_version: str = "simulation", db_mode: str = "empirical") -> tuple[int, int, list[dict]]:
    rows: list[dict] = []
    n_pass = 0
    for c in E2E_CASES:
        sim_tpot, sim_tps, err = _simulate(c, backend_version=backend_version, db_mode=db_mode)
        if err:
            rows.append({"note": c.note, "source": c.source,
                         "measured_tps": c.measured_tps_per_gpu, "sim_tps": None,
                         "measured_tpot": c.measured_tpot_ms, "sim_tpot": None,
                         "tpot_ratio": None, "verdict": "SIM_FAIL", "err": err})
            continue
        tpot_ratio = sim_tpot / c.measured_tpot_ms if c.measured_tpot_ms > 0 else 0.0
        verdict = "PASS" if PASS_LO <= tpot_ratio <= PASS_HI else "FAIL"
        if verdict == "PASS":
            n_pass += 1
        rows.append({
            "note": c.note, "source": c.source,
            "measured_tps": c.measured_tps_per_gpu, "sim_tps": sim_tps,
            "measured_tpot": c.measured_tpot_ms, "sim_tpot": sim_tpot,
            "tpot_ratio": tpot_ratio, "verdict": verdict, "err": None,
        })
    return n_pass, len(E2E_CASES), rows


def _closer_to_one(a: float | None, b: float | None) -> str:
    """Return which of two ratios lands closer to 1.0 ("EMP"/"HYB"/"≈"/"—")."""
    if a is None or b is None:
        return "—"
    ea, eb = abs(a - 1.0), abs(b - 1.0)
    if abs(ea - eb) < 0.01:
        return "≈"
    return "HYB" if eb < ea else "EMP"


def format_comparison_table(rows_emp: list[dict], rows_hyb: list[dict],
                            *, md: bool = False) -> str:
    """Side-by-side empirical vs hybrid for Part 2 (joined by case note).

    EMP is the ``rows_emp`` run (backend=simulation, db_mode=empirical).
    HYB is the ``rows_hyb`` run (backend=<silicon version>, db_mode=hybrid).
    The ``better`` column flags which mode lands closer to 1.0× on TPOT.
    """
    by_hyb = {r["note"]: r for r in rows_hyb}
    if md:
        out = [
            "| 用例 | 实测 TPOT | EMP 仿真 | EMP 比值 | EMP 判定 "
            "| HYB 仿真 | HYB 比值 | HYB 判定 | 更贴近 | 数据来源 |",
            "|---|---|---|---|---|---|---|---|---|---|",
        ]
        for re in rows_emp:
            rh = by_hyb.get(re["note"], {})
            se = f"{re['sim_tpot']:.2f} ms" if re.get("sim_tpot") is not None else "—"
            sh = f"{rh['sim_tpot']:.2f} ms" if rh.get("sim_tpot") is not None else "—"
            ratio_e = re.get("tpot_ratio")
            ratio_h = rh.get("tpot_ratio")
            out.append(
                f"| {re['note']} | {re['measured_tpot']:.2f} ms | {se} | "
                f"{f'{ratio_e:.2f}×' if ratio_e else '—'} | **{re['verdict']}** | "
                f"{sh} | {f'{ratio_h:.2f}×' if ratio_h else '—'} | "
                f"**{rh.get('verdict', '—')}** | {_closer_to_one(ratio_e, ratio_h)} | "
                f"{re['source']} |"
            )
        return "\n".join(out)
    lines = [f"{'note':38s} {'meas':>8s} {'EMP':>8s} {'r_emp':>7s} "
             f"{'HYB':>8s} {'r_hyb':>7s} {'closer':>7s}  verdict (EMP/HYB)",
             "-" * 105]
    for re in rows_emp:
        rh = by_hyb.get(re["note"], {})
        se = f"{re['sim_tpot']:.2f}" if re.get("sim_tpot") is not None else "-"
        sh = f"{rh['sim_tpot']:.2f}" if rh.get("sim_tpot") is not None else "-"
        ratio_e = re.get("tpot_ratio")
        ratio_h = rh.get("tpot_ratio")
        lines.append(
            f"{re['note']:38s} {re['measured_tpot']:>8.2f} {se:>8s} "
            f"{(f'{ratio_e:.2f}x' if ratio_e else '-'):>7s} "
            f"{sh:>8s} {(f'{ratio_h:.2f}x' if ratio_h else '-'):>7s} "
            f"{_closer_to_one(ratio_e, ratio_h):>7s}  "
            f"{re['verdict']}/{rh.get('verdict', '-')}"
        )
    return "\n".join(lines)


def format_table(rows: list[dict], *, md: bool = False) -> str:
    if md:
        out = ["| 用例 | 实测 TPOT | 仿真 TPOT | 比值 | 实测 TPS/GPU | 仿真 TPS/GPU | 判定 | 数据来源 |",
               "|---|---|---|---|---|---|---|---|"]
        for r in rows:
            if r["sim_tpot"] is None:
                out.append(f"| {r['note']} | {r['measured_tpot']:.2f} ms | — | — | {r['measured_tps']:.1f} | — | {r['verdict']} | {r['source']} |")
            else:
                out.append(
                    f"| {r['note']} | {r['measured_tpot']:.2f} ms | {r['sim_tpot']:.2f} ms | "
                    f"{r['tpot_ratio']:.2f}× | {r['measured_tps']:.1f} | {r['sim_tps']:.1f} | "
                    f"**{r['verdict']}** | {r['source']} |"
                )
        return "\n".join(out)
    lines = [f"{'note':40s} {'meas_tpot':>10s} {'sim_tpot':>10s} {'ratio':>8s} {'meas_tps':>9s} {'sim_tps':>9s} {'verdict':>8s}",
             "-" * 105]
    for r in rows:
        if r["sim_tpot"] is None:
            lines.append(f"{r['note']:40s} {r['measured_tpot']:>10.2f}ms{'-':>8s}{'-':>8s} {r['measured_tps']:>9.1f} {'-':>9s} {r['verdict']:>8s}")
        else:
            lines.append(
                f"{r['note']:40s} {r['measured_tpot']:>10.2f} {r['sim_tpot']:>10.2f} "
                f"{r['tpot_ratio']:>7.2f}x {r['measured_tps']:>9.1f} {r['sim_tps']:>9.1f} "
                f"{r['verdict']:>8s}"
            )
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--report", default=None, help="Write markdown table to this path.")
    ap.add_argument("--backend-version", default="simulation",
                    help="PerfDatabase version. 'simulation' (default) = sim-only, no silicon tables. "
                         "Pass e.g. '0.5.9' to use silicon tables where available (requires git lfs pull).")
    ap.add_argument("--db-mode", default="empirical", choices=["silicon", "hybrid", "empirical", "sol"],
                    help="Query mode. 'empirical' (default) = SOL + empirical scaling. "
                         "'hybrid' = silicon when available else empirical (pair with --backend-version 0.5.9).")
    args = ap.parse_args()
    n_pass, n_total, rows = run(backend_version=args.backend_version, db_mode=args.db_mode)
    print(format_table(rows))
    print(f"\nPart 2 E2E decode: {n_pass}/{n_total} PASS "
          f"(backend={args.backend_version}, db_mode={args.db_mode})")
    if args.report:
        with open(args.report, "w", encoding="utf-8") as f:
            f.write("# Part 2：端到端 decode 精度\n\n")
            f.write(f"**{n_pass}/{n_total} PASS**（|sim_tpot/meas_tpot| ∈ [{PASS_LO}, {PASS_HI}]）  \n")
            f.write(f"后端：`sglang/{args.backend_version}` &nbsp;|&nbsp; db_mode：`{args.db_mode.upper()}`\n\n")
            f.write(format_table(rows, md=True))
            f.write("\n")
        print(f"Wrote {args.report}")
    return 0 if n_pass == n_total else 1


if __name__ == "__main__":
    sys.exit(main())
