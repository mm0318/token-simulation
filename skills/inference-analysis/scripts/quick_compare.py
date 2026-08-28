#!/usr/bin/env python3
"""
快速对比仿真脚本模板。

对比多系统 × 多 ISL 的 decode 性能，输出汇总表 + JSON。
基于 tools/decode_breakdown/analyze.py，适合快速修改后运行。

用法：
    python skills/inference-analysis/scripts/quick_compare.py
"""

from tools.decode_breakdown.analyze import analyze_decode, print_result, DecodeResult
import json

# ── 修改这里 ──────────────────────────────────────────────────
SYSTEMS = ["gb300", "vera_rubin"]
ISL_LIST = [1024, 10000]
OSL = 1024
QUANT = "nvfp4"       # nvfp4 | fp8 | float16
TP, DP, EP = 1, 64, 64
MODEL = "Qwen/Qwen3.5-397B-A17B"
OUTPUT_FILE = "compare_results.json"
# ──────────────────────────────────────────────────────────────

def main():
    results: list[DecodeResult] = []
    for sys_name in SYSTEMS:
        for isl in ISL_LIST:
            r = analyze_decode(
                system_name=sys_name, model_path=MODEL,
                isl=isl, osl=OSL, tp=TP, dp=DP, ep=EP, quant=QUANT,
            )
            results.append(r)
            print_result(r)

    # 汇总表
    print(f"\n{'='*100}")
    print("SUMMARY")
    print(f"{'='*100}")
    print(f"{'System':<14} {'ISL/OSL':<12} {'Quant':<8} {'LocalBS':>8} {'GlobalBS':>9} "
          f"{'TPOT(ms)':>10} {'tok/s/gpu':>10} {'Mem':>10}")
    print("-" * 100)
    for r in results:
        print(f"{r.system:<14} {r.isl}/{r.osl:<6} {r.quant:<8} {r.max_local_batch:>8} "
              f"{r.max_global_batch:>9} {r.tpot_ms:>10.3f} {r.tokens_s_gpu:>10.1f} "
              f"{r.memory['total']:>9.1f}G")

    # 硬件对比倍数
    if len(SYSTEMS) == 2:
        print(f"\n硬件对比 ({SYSTEMS[1]} / {SYSTEMS[0]}):")
        for isl in ISL_LIST:
            r0 = next(r for r in results if r.system == SYSTEMS[0] and r.isl == isl)
            r1 = next(r for r in results if r.system == SYSTEMS[1] and r.isl == isl)
            ratio = r1.tokens_s_gpu / r0.tokens_s_gpu if r0.tokens_s_gpu > 0 else 0
            print(f"  ISL={isl}: {r1.tokens_s_gpu:.0f} / {r0.tokens_s_gpu:.0f} = {ratio:.2f}x")

    # 导出
    export = [
        {
            "system": r.system, "isl": r.isl, "osl": r.osl, "quant": r.quant,
            "tp": r.tp, "dp": r.dp, "ep": r.ep,
            "max_local_batch": r.max_local_batch, "max_global_batch": r.max_global_batch,
            "tpot_ms": r.tpot_ms, "tokens_s_gpu": r.tokens_s_gpu,
            "memory": r.memory, "category_breakdown": r.category_breakdown,
            "batch_sweep": r.batch_sweep,
        }
        for r in results
    ]
    with open(OUTPUT_FILE, "w") as f:
        json.dump(export, f, indent=2, ensure_ascii=False)
    print(f"\n结果导出到 {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
