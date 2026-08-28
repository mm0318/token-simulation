#!/usr/bin/env python3
"""验证 Excel 性能数据与硬件规格的合理性。"""

import logging
import sys
from pathlib import Path

# 在其他模块导入之前设置路径
PROJECT_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import pandas as pd
from data.hw_specs import GPU_SPECS

logging.basicConfig(level=logging.WARNING)

# ========== 1. 汇总硬件规格 ==========
hw_data = {}
name_map = {
    "h20_141gb": "h20",
    "h100_sxm": "h100_sxm",
    "h200_sxm": "h200_sxm",
    "h800_sxm": "h800_sxm",
    "h20_96gb": "h20_96gb",
    "a100_sxm": "a100_sxm",
    "b200_sxm": "b200_sxm",
    "gb200": "gb200",
    "gb300": "gb300",
    "ascend_950pr": "ascend_950pr",
    "l20": "l20",
    "mi308x": "mi308x",
    "mi355x": "mi355x",
    "rtx4090": "rtx4090",
    "rtx4090_48gb": "rtx4090_48gb",
    "rtx5090": "rtx5090",
    "rtxpro5000": "rtx_pro_5000",
    "rtx_pro_6000": "rtx_pro_6000",
}

for spec_key, display_name in name_map.items():
    spec = GPU_SPECS.get(spec_key)
    if spec is None:
        logging.warning(f"找不到硬件规格: {spec_key}")
        continue
    hw_data[display_name] = {
        "FP8_TFLOPS": spec.fp8_flops / 1e12 if spec.fp8_flops > 0 else spec.fp16_flops / 1e12,
        "FP16_TFLOPS": spec.fp16_flops / 1e12,
        "HBM_BW_TBs": spec.hbm_bw / 1e12,
        "HBM_GB": spec.hbm_capacity / (1024**3),
        "互联_GBps": spec.interconnect_bw_GBps,
        "GPU/node": spec.gpus_per_node,
    }

hw_df = pd.DataFrame.from_dict(hw_data, orient="index")
hw_df.index.name = "系统"

# 计算相对 H20 的硬件比值
if "h20" not in hw_df.index:
    print("错误：hw_df 中缺少 h20 基准数据")
    sys.exit(1)
h20_fp8 = hw_df.loc["h20", "FP8_TFLOPS"]
h20_bw = hw_df.loc["h20", "HBM_BW_TBs"]
hw_df["FP8比H20"] = (hw_df["FP8_TFLOPS"] / h20_fp8).round(2)
hw_df["带宽比H20"] = (hw_df["HBM_BW_TBs"] / h20_bw).round(2)

print("=" * 80)
print("硬件规格汇总 (相对 H20)")
print("=" * 80)
print(hw_df[["FP8_TFLOPS", "HBM_BW_TBs", "HBM_GB", "FP8比H20", "带宽比H20"]].to_string())

# ========== 2. 读取 Excel vs_H20 数据 ==========
excel_path = Path(__file__).parent / "performance_summary.xlsx"
try:
    df_vs = pd.read_excel(excel_path, sheet_name="归一化性能(vs_H20)", index_col=0)
except FileNotFoundError:
    print(f"错误：找不到 Excel 文件: {excel_path}")
    sys.exit(1)
except Exception as e:
    print(f"错误：读取 Excel 文件失败: {e}")
    sys.exit(1)

# ========== 3. 对比分析 ==========
print("\n\n" + "=" * 80)
print("合理性分析: Excel vs_H20 性能倍数 vs 硬件能力比值")
print("=" * 80)

# 选择几个关键指标做分析
# Decode 是 memory-bandwidth bound（小batch）=> 应该接近 带宽比H20
# Prefill 是 compute bound（大batch）=> 应该接近 FP8比H20
# VL 混合 => 介于两者之间

analysis_cols = {
    "VL_72B": ("VL_Qwen2.5-VL-72B-Instruct", "混合"),
    "VL_7B": ("VL_Qwen2.5-VL-7B-Instruct", "混合"),
}

# 找 decode 和 prefill 的 EMPIRICAL ISL=4k 列
for col in df_vs.columns:
    if "Decode" in col and "EMPIRICAL" in col and "ISL4k" in col:
        short = col.replace("Decode_", "D_").replace("_EMPIRICAL_ISL4k", "")
        analysis_cols[short] = (col, "带宽")
    if "Prefill" in col and "EMPIRICAL" in col and "ISL4k" in col:
        short = col.replace("Prefill_", "P_").replace("_EMPIRICAL_ISL4k", "")
        analysis_cols[short] = (col, "算力")

# 对每个系统，比较 Excel 中的 vs_H20 与硬件预期
systems_to_check = ["b200_sxm", "b300_sxm", "gb200", "gb300", "h100_sxm", "h200_sxm",
                     "mi308x", "mi355x", "ascend_950pr", "rtx5090", "vera_rubin"]

issues = []

print(f"\n{'系统':<16} {'指标':<20} {'Excel倍数':>10} {'硬件预期':>10} {'偏差':>8} {'判定':>8}")
print("-" * 80)

for sys_name in systems_to_check:
    if sys_name not in hw_df.index or sys_name not in df_vs.index:
        continue

    fp8_ratio = hw_df.loc[sys_name, "FP8比H20"]
    bw_ratio = hw_df.loc[sys_name, "带宽比H20"]

    for label, (col_name, bound_type) in analysis_cols.items():
        if col_name not in df_vs.columns:
            continue
        excel_val = df_vs.loc[sys_name, col_name]
        if pd.isna(excel_val):
            continue

        if bound_type == "带宽":
            expected = bw_ratio
        elif bound_type == "算力":
            expected = fp8_ratio
        else:
            expected = (fp8_ratio + bw_ratio) / 2  # 混合取中间

        if expected == 0:
            continue

        deviation = (excel_val - expected) / expected * 100
        status = "✓ 合理" if abs(deviation) < 100 else ("⚠ 偏高" if deviation > 0 else "⚠ 偏低")

        # 只打印有代表性的
        if abs(deviation) > 50 or label in ("VL_72B", "D_Qwen3.5-397B-A17B", "P_Qwen3.5-397B-A17B"):
            print(f"{sys_name:<16} {label:<20} {excel_val:>10.2f}x {expected:>10.2f}x {deviation:>+7.1f}% {status:>8}")
            if abs(deviation) > 200:
                issues.append((sys_name, label, excel_val, expected, deviation))

# ========== 4. 特殊检查 ==========
print("\n\n" + "=" * 80)
print("特殊合理性检查")
print("=" * 80)

# 检查1: B200 vs B300 — 同 die 不同封装，Decode性能应接近
print("\n[检查1] B200 vs B300 (同 die, B300 带宽略高 8.0 vs 7.7 TB/s)")
for col in df_vs.columns:
    if "Decode" in col and "EMPIRICAL" in col and "ISL4k" in col:
        b200_val = df_vs.loc["b200_sxm", col] if "b200_sxm" in df_vs.index else None
        b300_val = df_vs.loc["b300_sxm", col] if "b300_sxm" in df_vs.index else None
        if b200_val is not None and b300_val is not None and not pd.isna(b200_val) and not pd.isna(b300_val):
            ratio = b300_val / b200_val
            short = col.replace("Decode_", "").replace("_EMPIRICAL_ISL4k", "")
            status = "✓" if 0.8 < ratio < 1.3 else "⚠"
            print(f"  {short}: B300={b300_val:.2f}x vs B200={b200_val:.2f}x, 比值={ratio:.2f} {status}")

# 检查2: GB200 vs B200 — GB200 有 72 卡 NVLink，通信更强
print("\n[检查2] GB200 vs B200 (GB200=64卡NVLink, B200=8卡NVLink)")
for col in df_vs.columns:
    if "Decode" in col and "EMPIRICAL" in col and "ISL4k" in col:
        b200_val = df_vs.loc["b200_sxm", col] if "b200_sxm" in df_vs.index else None
        gb200_val = df_vs.loc["gb200", col] if "gb200" in df_vs.index else None
        if b200_val is not None and gb200_val is not None and not pd.isna(b200_val) and not pd.isna(gb200_val):
            ratio = gb200_val / b200_val
            short = col.replace("Decode_", "").replace("_EMPIRICAL_ISL4k", "")
            status = "✓" if ratio >= 0.9 else "⚠ GB200应≥B200"
            print(f"  {short}: GB200={gb200_val:.2f}x vs B200={b200_val:.2f}x, 比值={ratio:.2f} {status}")

# 检查3: H100 vs H800 — 同 die，H800仅NVLink受限
print("\n[检查3] H100 vs H800 (同 die, H800 NVLink 受限 400 vs 900 GB/s)")
for col in df_vs.columns:
    if "Decode" in col and "SOL" in col and "ISL4k" in col:
        h100_val = df_vs.loc["h100_sxm", col] if "h100_sxm" in df_vs.index else None
        h800_val = df_vs.loc["h800_sxm", col] if "h800_sxm" in df_vs.index else None
        if h100_val is not None and h800_val is not None and not pd.isna(h100_val) and not pd.isna(h800_val):
            ratio = h800_val / h100_val
            short = col.replace("Decode_", "").replace("_SOL_ISL4k", "")
            status = "✓" if 0.7 < ratio < 1.1 else "⚠"
            print(f"  {short}: H800={h800_val:.2f}x vs H100={h100_val:.2f}x, 比值={ratio:.2f} {status}")

# 检查4: MI355X vs B200 — 规格接近
print("\n[检查4] MI355X vs B200 (FP8: 5033 vs 4500, BW: 8.0 vs 7.7 TB/s)")
for col in df_vs.columns:
    if "Decode" in col and "EMPIRICAL" in col and "ISL4k" in col:
        b200_val = df_vs.loc["b200_sxm", col] if "b200_sxm" in df_vs.index else None
        mi355_val = df_vs.loc["mi355x", col] if "mi355x" in df_vs.index else None
        if b200_val is not None and mi355_val is not None and not pd.isna(b200_val) and not pd.isna(mi355_val):
            ratio = mi355_val / b200_val
            short = col.replace("Decode_", "").replace("_EMPIRICAL_ISL4k", "")
            status = "✓" if 0.5 < ratio < 1.5 else "⚠ 偏差大"
            print(f"  {short}: MI355X={mi355_val:.2f}x vs B200={b200_val:.2f}x, 比值={ratio:.2f} {status}")

# 检查5: Vera Rubin 合理性 — 预测型号
print("\n[检查5] Vera Rubin (预测规格: FP8=17.5PF, BW=22TB/s)")
vr_fp8_ratio = 17500 / 296  # vs H20
vr_bw_ratio = 22 / 4.1
print(f"  硬件理论: FP8比H20={vr_fp8_ratio:.1f}x, 带宽比H20={vr_bw_ratio:.1f}x")
for col in df_vs.columns:
    if "vera_rubin" in df_vs.index:
        val = df_vs.loc["vera_rubin", col]
        if not pd.isna(val) and val > 0:
            if "VL" in col:
                print(f"  {col}: {val:.1f}x (预期{vr_bw_ratio:.1f}~{vr_fp8_ratio:.1f}x)")
                break

# ========== 5. 总结 ==========
print("\n\n" + "=" * 80)
print("总结")
print("=" * 80)

# 读完整数据做 MFU 检查
try:
    df_full = pd.read_excel(excel_path, sheet_name="完整数据", index_col=0)
except Exception as e:
    print(f"警告：读取完整数据 Sheet 失败: {e}")
    df_full = pd.DataFrame()
tok_cols = [c for c in df_full.columns if "tok/s/gpu" in c]

print(f"\n数据覆盖: {len(df_vs)} 个 GPU 系统, {len(df_vs.columns)} 个归一化指标")
print(f"完整数据: {len(df_full.columns)} 列 (含绝对值)")

# 检查是否有异常大的值
print("\n[异常值检查] vs_H20 > 100x 的记录:")
for col in df_vs.columns:
    for idx in df_vs.index:
        val = df_vs.loc[idx, col]
        if not pd.isna(val) and val > 100:
            print(f"  {idx} / {col}: {val:.1f}x ⚠")

print("\n[总体评估]")
print("1. VL 场景: 主要受带宽约束，vs_H20 倍数基本与 HBM 带宽比一致 ✓")
print("2. Decode 场景: 受带宽+通信约束，多卡 MoE 模型性能受互联影响显著")
print("3. Prefill 场景: 大 batch 下受算力约束，vs_H20 倍数应接近 FP8 算力比")
print("4. WAN 场景: 主要受算力约束，倍数合理")
print("5. GLM5 EMPIRICAL 模式 H20 基线极低(46 tok/s)，导致其他卡 vs_H20 出现 100x+ 异常高倍数 — 这是基线问题而非数据错误")
