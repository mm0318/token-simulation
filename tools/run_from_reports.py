#!/usr/bin/env python3
"""
从 MD 报告提取配置并重新运行 batch_all_2.py

功能：
1. 解析 results/ 目录下的 prefill 和 decode MD 报告
2. 从紧凑汇总表中提取模型、GPU、ISL、BS 等配置
3. 分别以 SOL 和 EMPIRICAL 模式运行 batch_all_2.py
4. 生成两个 Excel 文件：sol_results.xlsx 和 empirical_results.xlsx

用法:
    cd token-simulation
    python3 tools/run_from_reports.py [--dry-run]  # --dry-run 只显示配置，不执行
"""

import re
import subprocess
import sys
import argparse
import json
from pathlib import Path
from datetime import datetime

# ──────────────────── 配置 ────────────────────

RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"

# 要解析的 MD 报告（prefill 和 decode）
PREFILL_REPORTS = [
    "llm-prefill-DeepSeek-V3.md",
    "llm-prefill-GLM5.md",
    "llm-prefill-MiniMax-M2.5.md",
    "llm-prefill-Qwen3-235B-A22B-FP8.md",
    "llm-prefill-Qwen3-32B.md",
    "llm-prefill-Qwen3.5-397B-A17B.md",
]

DECODE_REPORTS = [
    "llm-decode-DeepSeek-V3.md",
    "llm-decode-GLM5.md",
    "llm-decode-MiniMax-M2.5.md",
    "llm-decode-Qwen3-235B-A22B-FP8.md",
    "llm-decode-Qwen3-32B.md",
    "llm-decode-Qwen3.5-397B-A17B.md",
]


def extract_config_from_md(md_path: Path, phase: str | None = None) -> list[dict]:
    """从 MD 报告的紧凑汇总表中提取每一行的具体配置。
    
    Args:
        md_path: MD 文件路径
        phase: 可选的相位标识（prefill / decode），若为 None 则从文件名自动推断
    
    返回: [
        {
            "phase": str,
            "model_path": str,
            "gpu": str,
            "db_mode": str,
            "tp": int,
            "dp": int,
            "ep": int,
            "quant": str,
            "isl": int,
            "batch_size": int,
        },
        ...
    ]
    """
    # 自动推断 phase
    if phase is None:
        fname = md_path.name.lower()
        if "prefill" in fname:
            phase = "prefill"
        elif "decode" in fname:
            phase = "decode"
        else:
            phase = "unknown"
    if not md_path.exists():
        print(f"  ⚠️  文件不存在: {md_path.name}")
        return []
    
    content = md_path.read_text(encoding='utf-8')
    
    # 提取模型路径
    model_match = re.search(r'--model ([^\s]+)', content)
    if not model_match:
        print(f"  ⚠️  无法提取模型路径: {md_path.name}")
        return []
    
    model_path = model_match.group(1)
    
    # 提取量化（从 "**量化**:`fp8`" 或 "量化:`fp8`"）
    quant_match = re.search(r'\*\*量化\**\*?:`?([^`\s]+)`?', content)
    base_quant = quant_match.group(1).strip() if quant_match else 'fp8'
    
    # 提取紧凑汇总表
    compact_match = re.search(
        r'# 紧凑汇总.*?\n(.*?)\n# ',
        content,
        re.DOTALL
    )
    
    if not compact_match:
        print(f"  ⚠️  无法找到紧凑汇总表: {md_path.name}")
        return []
    
    table_text = compact_match.group(1)
    lines = table_text.strip().split('\n')
    
    # 解析表头提取 ISL（跳过模型/量化行）
    # lines[0]: > **模型**:... **量化**:...
    # lines[1]: (空行)
    # lines[2]: | 卡型 | 模式 | ...
    # lines[3]: | --- | --- | ...
    # lines[4+]: 数据行
    header_line = None
    for line in lines:
        if line.strip().startswith('| 卡型'):
            header_line = line
            break
    
    header_isls = []
    fields_per_isl = 5  # 默认 prefill（5 列：BS/TTFT/tok/s/gpu/MFU/vs）
    if header_line:
        # 只匹配 ISL=Xk BS（每组的第一个字段）
        isl_matches = re.findall(r'ISL=(\d+)k BS', header_line)
        header_isls = [int(isl_k) * 1000 for isl_k in isl_matches]
        # 从表头动态推断每个 ISL 组的列数：
        # 表头格式: | 卡型 | 模式 | 并行 | <每 ISL 一组列> |
        # 非空 cell 数 = 3(固定) + len(isls) * fields_per_isl
        non_empty = [c for c in (x.strip() for x in header_line.split('|')) if c]
        if header_isls:
            fields_per_isl = max(1, (len(non_empty) - 3) // len(header_isls))
    
    configs = []
    
    # 解析表格每一行（从表头后开始）
    data_start = False
    for line in lines:
        # 跳过表头和分隔线
        if not line.strip():
            continue
        if line.strip().startswith('| 卡型'):
            data_start = True
            continue
        # 跳过分隔线（支持 |--- 和 | --- 两种格式）
        if line.strip().startswith('|---') or line.strip().startswith('| -'):
            continue
        if not data_start:
            continue
        
        # 提取 GPU
        gpu_match = re.search(r'\| `([^`]+)`', line)
        if not gpu_match:
            continue
        gpu = gpu_match.group(1)
        
        # 提取模式 (SOL/EMPIRICAL)
        # 格式: | `h20` | `SOL` | ...
        mode_match = re.search(r'\| `[^`]+` \| `([^`]+)` \|', line)
        if not mode_match:
            continue
        db_mode = mode_match.group(1).strip()
        
        # 提取并行配置 (TP/DP/EP)
        parallel_match = re.search(r'\|\s*(\d+)/(\d+)/(\d+)\s*\|', line)
        if not parallel_match:
            continue
        tp = int(parallel_match.group(1))
        dp = int(parallel_match.group(2))
        ep = int(parallel_match.group(3))
        
        # 提取每个 ISL 对应的 BS
        # 将行按 | 分割，找到 BS 值
        cells = [c.strip() for c in line.split('|')]
        
        for idx, isl in enumerate(header_isls):
            # BS 在每组的第一个位置；每组列数不同：
            # prefill: BS/TTFT/tok/s/gpu/MFU/vs H20 = 5 列/ISL
            # decode : BS/tok/s/gpu/MFU/vs H20 = 4 列/ISL
            # fields_per_isl 从表头动态推断
            bs_idx = 4 + idx * fields_per_isl
            if bs_idx < len(cells):
                bs_cell = cells[bs_idx]
                # 提取 BS（纯数字）
                if re.match(r'^\d+$', bs_cell):
                    bs = int(bs_cell)
                    configs.append({
                        "phase": phase,
                        "model_path": model_path,
                        "gpu": gpu,
                        "db_mode": db_mode,
                        "tp": tp,
                        "dp": dp,
                        "ep": ep,
                        "quant": base_quant,
                        "isl": isl,
                        "batch_size": bs,
                    })
    
    return configs


def run_batch_all_2(db_mode: str, output_file: str, configs: list[dict]):
    """运行 batch_all_2.py"""
    
    # 合并所有配置（逐行结构：每个config是一个单独的实验点）
    all_gpus = set()
    all_isls = set()
    all_bs = set()
    all_quants = set()
    models = set()
    
    for config in configs:
        if config is None:
            continue
        all_gpus.add(config["gpu"])
        all_isls.add(config["isl"])
        all_bs.add(config["batch_size"])
        all_quants.add(config["quant"])
        # 从 model_path 提取模型短名
        model_name = config["model_path"].split('/')[-1]
        models.add(model_name)
    
    if not all_gpus:
        print("  ⚠️  没有提取到任何配置")
        return
    
    if not all_bs:
        # 如果没有提取到 BS，使用默认值
        all_bs = {1, 4, 16, 64, 128, 256, 512, 768, 1024}
    
    # 构建命令
    cmd = [
        sys.executable, "tools/batch_all_2.py",
        "--model"] + list(models) + [
        "--gpu"] + sorted(all_gpus) + [
        "--isl"] + [str(x) for x in sorted(all_isls)] + [
        "--batch-size"] + [str(x) for x in sorted(all_bs)] + [
        "--quant"] + sorted(all_quants) + [
        "--db-mode", db_mode,
        "--workers", "32",
        "--output", f"results/{output_file}",
    ]
    
    print(f"\n{'='*100}")
    print(f"🚀 运行 {db_mode.upper()} 模式")
    print(f"{'='*100}")
    print(f"  模型: {', '.join(models)}")
    print(f"  GPU: {len(all_gpus)} 种")
    print(f"  ISL: {sorted(all_isls)}")
    print(f"  BS: {sorted(all_bs)}")
    print(f"  Quant: {sorted(all_quants)}")
    print(f"  输出: results/{output_file}")
    print(f"\n  命令:")
    print(f"  {' '.join(cmd)}")
    print()
    
    # 执行
    try:
        result = subprocess.run(cmd, check=True)
        print(f"\n✅ {db_mode.upper()} 模式完成！")
    except subprocess.CalledProcessError as e:
        print(f"\n❌ {db_mode.upper()} 模式失败: {e}")


def main():
    parser = argparse.ArgumentParser(description="从 MD 报告提取配置并运行 batch_all_2.py")
    parser.add_argument("--dry-run", action="store_true", help="只显示配置，不执行")
    args = parser.parse_args()
    
    print("=" * 100)
    print("从 MD 报告提取配置并重新运行 batch_all_2.py")
    print("=" * 100)
    print()
    
    # 提取 Prefill 配置
    print("📄 提取 Prefill 配置...")
    prefill_configs = []
    for md_file in PREFILL_REPORTS:
        md_path = RESULTS_DIR / md_file
        print(f"\n  解析: {md_file}")
        configs = extract_config_from_md(md_path)
        if configs:
            prefill_configs.extend(configs)
            print(f"    ✅ 提取了 {len(configs)} 个配置")
        else:
            print(f"    ⚠️  跳过")
    
    print()
    
    # 提取 Decode 配置
    print("📄 提取 Decode 配置...")
    decode_configs = []
    for md_file in DECODE_REPORTS:
        md_path = RESULTS_DIR / md_file
        print(f"\n  解析: {md_file}")
        configs = extract_config_from_md(md_path)
        if configs:
            decode_configs.extend(configs)
            print(f"    ✅ 提取了 {len(configs)} 个配置")
        else:
            print(f"    ⚠️  跳过")
    
    print()
    print("=" * 100)
    print("📊 配置汇总")
    print("=" * 100)
    
    # 合并所有配置
    all_configs = prefill_configs + decode_configs
    
    if not all_configs:
        print("❌ 没有提取到任何配置")
        return
    
    # 统计
    models = set(c["model_path"].split('/')[-1] for c in all_configs)
    gpus = set(c["gpu"] for c in all_configs)
    db_modes = set(c["db_mode"] for c in all_configs)
    
    print(f"\n🎯 总配置数: {len(all_configs)}")
    print(f"\n📦 模型 ({len(models)}): {', '.join(sorted(models))}")
    print(f"🖥️  GPU ({len(gpus)}): {', '.join(sorted(gpus))}")
    print(f"🔧 模式: {', '.join(sorted(db_modes))}")
    
    # 显示前 5 个配置示例
    print(f"\n📋 配置示例（前 5 个）:")
    for i, cfg in enumerate(all_configs[:5], 1):
        print(f"  {i}. 模型={cfg['model_path'].split('/')[-1]}, GPU={cfg['gpu']}, "
              f"模式={cfg['db_mode']}, TP={cfg['tp']}/DP={cfg['dp']}/EP={cfg['ep']}, "
              f"ISL={cfg['isl']}, BS={cfg['batch_size']}, Quant={cfg['quant']}")
    
    if args.dry_run:
        print()
        print("=" * 100)
        print("🔍 Dry Run 模式 - 生成的命令")
        print("=" * 100)
        
        # 从 all_configs 中提取唯一值
        unique_models = set(c["model_path"].split('/')[-1] for c in all_configs)
        unique_gpus = set(c["gpu"] for c in all_configs)
        unique_isls = set(c["isl"] for c in all_configs)
        unique_bs = set(c["batch_size"] for c in all_configs)
        unique_quants = set(c["quant"] for c in all_configs)
        
        for db_mode in ["sol", "empirical"]:
            output_file = f"batch_{db_mode}_results.xlsx"
            cmd = (
                f"python3 tools/batch_all_2.py "
                f"--model {' '.join(sorted(unique_models))} "
                f"--gpu {' '.join(sorted(unique_gpus))} "
                f"--isl {' '.join(str(x) for x in sorted(unique_isls))} "
                f"--batch-size {' '.join(str(x) for x in sorted(unique_bs))} "
                f"--quant {' '.join(sorted(unique_quants))} "
                f"--db-mode {db_mode} "
                f"--workers 32 "
                f"--output results/{output_file}"
            )
            print(f"\n{'='*100}")
            print(f"{db_mode.upper()} 模式:")
            print(f"{'='*100}")
            print(cmd)
            print()
        
        # 将提取的配置写入 JSON 文件
        config_file = RESULTS_DIR / "extracted_configs.json"
        print(f"\n💾 保存提取的配置到: {config_file}")
        
        # 统计信息
        summary = {
            "total_configs": len(all_configs),
            "prefill_configs": len(prefill_configs),
            "decode_configs": len(decode_configs),
            "models": sorted(unique_models),
            "gpus": sorted(unique_gpus),
            "isls": sorted(unique_isls),
            "batch_sizes": sorted(unique_bs),
            "quants": sorted(unique_quants),
            "db_modes": sorted(set(c["db_mode"] for c in all_configs)),
            "generated_at": datetime.now().isoformat(),
        }
        
        # 写入文件
        output_data = {
            "summary": summary,
            "configs": all_configs,
        }
        
        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(output_data, f, ensure_ascii=False, indent=2)
        
        print(f"✅ 成功保存 {len(all_configs)} 个配置")
        print(f"   - Prefill: {len(prefill_configs)} 个")
        print(f"   - Decode: {len(decode_configs)} 个")
        print()
        print("💡 提示: 使用 --dry-run 预览，去掉 --dry-run 实际执行")
        return
    
    print()
    
    # 运行 SOL 模式
    run_batch_all_2(
        db_mode="sol",
        output_file="batch_sol_results.xlsx",
        configs=all_configs,
    )
    
    # 运行 EMPIRICAL 模式
    run_batch_all_2(
        db_mode="empirical",
        output_file="batch_empirical_results.xlsx",
        configs=all_configs,
    )
    
    print()
    print("=" * 100)
    print("✅ 全部完成！")
    print("=" * 100)
    print()
    print("输出文件:")
    print(f"  SOL 模式:        results/batch_sol_results.xlsx")
    print(f"  EMPIRICAL 模式:  results/batch_empirical_results.xlsx")
    print()


if __name__ == "__main__":
    main()
