#!/usr/bin/env python3
"""
批量参数扫描脚本（增强版 v2）：遍历所有 prefill/decode 模型 × GPU × TP/EP/DP × 量化 × ISL × batch_size，
收集 TTFT / TPOT / tok·s⁻¹·gpu⁻¹ 以及详细延迟拆解，输出到 Excel。

增强功能 v2：
- 执行命令时加上 --wordy 参数
- 解析 stdout 中的详细延迟拆解信息
- 在 Excel 结果中新增"分解"列，包含 JSON 格式的延迟拆解数据
- 用户可以统一指定 prefill 和 decode 使用相同的 db-mode（SOL 或 EMPIRICAL）
- （新增）--flops-mode：命令追加 --flops-break-down，Excel 新增 flops_breakdown 列
  存每个算子大类的 JSON：{category: {gflops_step, gflops_tok, pct, op_count}}
  默认开启，可用 --no-flops-mode 关闭；
  注意：TP>1 时 gflops_tok 受 tokens_per_step_per_gpu 未除 TP 影响（见 tools/KNOWN_ISSUES.md #1）

用法:
    cd token-simulation
    python3 tools/batch_all_2.py                        # 全量扫描（默认 32 并发，SOL 模式）
    python3 tools/batch_all_2.py --db-mode empirical    # 使用 EMPIRICAL 模式
    python3 tools/batch_all_2.py --db-mode sol          # 使用 SOL 模式（默认）
    python3 tools/batch_all_2.py --workers 16           # 指定并发数
    python3 tools/batch_all_2.py --phase decode         # 仅 decode
    python3 tools/batch_all_2.py --phase prefill        # 仅 prefill
    python3 tools/batch_all_2.py --gpu h20 gb300        # 仅指定 GPU
    python3 tools/batch_all_2.py --model DeepSeek-V3    # 仅指定模型
    python3 tools/batch_all_2.py --quant fp8 nvfp4      # 仅指定量化
    python3 tools/batch_all_2.py --dry-run              # 仅打印命令不执行
    python3 tools/batch_all_2.py --resume               # 跳过已有结果、续跑
    python3 tools/batch_all_2.py --flops-mode           # 默认即开启；如需关闭使用 --no-flops-mode
    # 单点验证（类似 analyze 直跑，但结果落 Excel）：
    python3 tools/batch_all_2.py --flops-mode --gpu h20 --model DeepSeek-V3 \
        --num-gpus 8 --quant fp8 --isl 4000 --batch-size 39 --phase decode

输出文件: results/batch_sweep_results_wordy_flops.xlsx  （默认开启 --flops-mode）
         results/batch_sweep_results_wordy.xlsx  （--no-flops-mode 时）
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path

# ──────────────────── 全局配置 ────────────────────

# 模型列表（不含 DeepSeek-V4）
MODELS = {
    "DeepSeek-V3":        "deepseek-ai/DeepSeek-V3",
    "GLM5":               "zai-org/GLM-5",
    "MiniMax-M2.5":       "MiniMaxAI/MiniMax-M2.5",
    "Qwen3-235B":         "Qwen/Qwen3-235B-A22B-FP8",
    "Qwen3-32B":          "Qwen/Qwen3-32B-FP8",
    "Qwen3.5-397B":       "Qwen/Qwen3.5-397B-A17B",
}

# MoE 模型（用于确定并行配置）
MOE_MODELS = {"DeepSeek-V3", "GLM5", "MiniMax-M2.5", "Qwen3-235B", "Qwen3.5-397B"}
DENSE_MODELS = {"Qwen3-32B"}

# GPU 系统列表
ALL_GPUS = [
    "h20", "h20_96gb",
    "h200_sxm", "gb300", "gb200", "b300_sxm", "b200_sxm",
    "rtx_pro_6000", "rtx_pro_5000",
    "h100_sxm", "h800_sxm",
    "a100_sxm",
    "mi355x", "mi308x",
    "ascend_950pr",
    "rtx5090", "rtx4090_48gb", "rtx4090",
    "l20",
    "ppu_zw810", "ppu_zw610", "ppu_zw810e",
]

# GPU 显示名称映射（内部标识符 → 面向用户的标准名）
GPU_DISPLAY_NAMES = {
    "ascend_950pr": "Ascend 950PR",
    "a100_sxm": "A100",
    "b200_sxm": "B200",
    "b300_sxm": "B300",
    "gb200": "GB200",
    "gb300": "GB300",
    "h100_sxm": "H100",
    "h20": "H20 141GB",
    "h20_96gb": "H20 96GB",
    "h200_sxm": "H200",
    "h800_sxm": "H800",
    "l20": "L20",
    "mi308x": "MI308X",
    "mi355x": "MI355X",
    "rtx_pro_5000": "RTX Pro5000",
    "rtx_pro_6000": "RTX Pro6000",
    "rtx4090": "RTX 4090",
    "rtx4090_48gb": "RTX 4090 48GB",
    "rtx5090": "RTX 5090",
    "ppu_zw610": "PPU ZW610",
    "ppu_zw810": "PPU ZW810",
    "ppu_zw810e": "PPU ZW810E",
}

def display_gpu(name: str) -> str:
    """将内部 GPU 标识符转换为面向用户的显示名称。"""
    return GPU_DISPLAY_NAMES.get(name, name)

# ──────────────────── 硬件标准目录路径 ────────────────────
SYSTEMS_DIR = Path(__file__).resolve().parent.parent / "src" / "aiconfigurator" / "systems"

# 全局默认 batch_size 列表（每个模型可在 MODEL_SWEEP_SPACE 覆盖）
BATCH_SIZES_DEFAULT = [1, 4, 16, 64, 256]

# ──────────────────── 每模型定制扫描空间 ────────────────────
# 按"推荐运行卡数"派生 TP/DP/EP 组合。
# 字段:
#   num_gpus_list: 推荐总 GPU 数（决定并行组合的笛卡尔积）
#   isls: 扫描的 ISL 列表
#   quants: 扫描的量化预设
#   batch_sizes: 覆盖全局默认 BS（可选）
#   ep_mode: "moe"(EP∈{1,num_gpus}) | "dense"(EP=1)
MODEL_SWEEP_SPACE: dict[str, dict] = {
    # Dense 小模型，单机单卡即可
    # 不扫 float16 — analyze.py 对所有 GPU 硬拒 float16（见 GPU_HARD_REJECT_QUANTS）
    "Qwen3-32B": {
        "num_gpus_list": [1, 2, 4],
        "isls":          [1024, 4096, 8192, 16384, 32768],
        "quants":        ["fp8", "nvfp4"],
        "batch_sizes":   [1, 4, 16, 64, 128, 256, 512, 768, 1024],
        "ep_mode":       "dense",
    },
    # 中型 MoE (235B)，单机 8 卡或双机 16 卡
    "Qwen3-235B": {
        "num_gpus_list": [8, 16],
        "isls":          [4096, 8192, 16384, 32768, 65536],
        "quants":        ["fp8", "nvfp4"],
        "batch_sizes":   [1, 4, 16, 64, 128, 256, 512, 768, 1024],
        "ep_mode":       "moe",
    },
    # 大型 MoE (397B)，首选单机 EP=8
    "Qwen3.5-397B": {
        "num_gpus_list": [8, 16],
        "isls":          [4096, 8192, 16384, 32768, 65536],
        "quants":        ["fp8", "nvfp4"],
        "batch_sizes":   [1, 4, 16, 64, 128, 256, 512, 768, 1024],
        "ep_mode":       "moe",
        # 397B 权重 ： FP8 ≈ 397GB，FP4 ≈ 200GB；小显存卡逻辑不够
        "min_gpu_mem_gib": 48,
    },
    # 超大 MoE (671B)，8卡配置（需高显存GPU如H200/GB200）
    "DeepSeek-V3": {
        "num_gpus_list": [8],
        "isls":          [4096, 8192, 16384, 32768, 65536],
        "quants":        ["fp8", "nvfp4"],
        "batch_sizes":   [1, 4, 16, 64, 128, 256, 512, 768, 1024],
        "ep_mode":       "moe",
        "min_gpu_mem_gib": 48,
    },
    # MiniMax-M2.5 中型 MoE
    "MiniMax-M2.5": {
        "num_gpus_list": [8, 16],
        "isls":          [4096, 8192, 16384, 32768],
        "quants":        ["fp8", "nvfp4"],
        "batch_sizes":   [1, 4, 16, 64, 128, 256, 512, 768, 1024],
        "ep_mode":       "moe",
    },
    # GLM5 中型 MoE
    "GLM5": {
        "num_gpus_list": [8, 16],
        "isls":          [4096, 8192, 16384, 32768],
        "quants":        ["fp8", "nvfp4"],
        "batch_sizes":   [1, 4, 16, 64, 128, 256, 512, 768, 1024],
        "ep_mode":       "moe",
    },
}


def _divisors(n: int) -> list[int]:
    """返回 n 的所有正约数"""
    out = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            out.append(i)
            if i != n // i:
                out.append(n // i)
        i += 1
    return sorted(out)


def generate_parallel_configs(num_gpus: int, ep_mode: str) -> list[dict]:
    """根据总 GPU 数和 ep 模式派生 TP/DP/EP 组合。

    SDK 约束: TP × DP == MOE_TP × EP（默认 MOE_TP=1）
    Dense: EP = 1，仅枚举 TP×DP=num_gpus
    MoE  : EP = num_gpus（=TP×DP），枚举不同 TP/DP 切分
    """
    configs = []
    for tp in _divisors(num_gpus):
        dp = num_gpus // tp
        if ep_mode == "dense":
            configs.append({
                "tp": tp, "dp": dp, "ep": 1,
                "label": f"g{num_gpus}_tp{tp}dp{dp}",
            })
        else:  # moe: EP 必须等于 num_gpus
            ep = num_gpus
            configs.append({
                "tp": tp, "dp": dp, "ep": ep,
                "label": f"g{num_gpus}_tp{tp}dp{dp}ep{ep}",
            })
    return configs

# ──────────────────── 固定参数（将由命令行参数覆盖） ────────────────────
# 注意：DECODE_OSL 已废弃，改用 ISL_OSL_COMBINATIONS
# DECODE_DB_MODE 和 PREFILL_DB_MODE 将在 main() 中根据 --db-mode 参数统一设置
DECODE_DB_MODE = None  # 将在运行时设置
PREFILL_DB_MODE = None  # 将在运行时设置

# 固定的 ISL/OSL 组合列表
# 格式: [(isl, osl), ...]
ISL_OSL_COMBINATIONS = [
    (4096, 512),    # <4K, 512>
    (8192, 512),    # <8K, 512>
    (32768, 4096),  # <32K, 4K>
    (65536, 4096),  # <64K, 4K>
]

# 项目根目录（token-simulation/）
PROJECT_ROOT = str(Path(__file__).resolve().parent.parent)

# ──────────────────── GPU 精度支持映射 ────────────────────
def _load_gpu_quant_support() -> dict[str, set[str]]:
    """从硬件标准目录读取每个 GPU 支持的精度。
    
    返回: {gpu_name: {quant1, quant2, ...}}
    判断逻辑：
      - fp8_tc_flops > 0 → 支持 fp8
      - fp4_tc_flops > 0 或 int4_tc_flops > 0 → 支持 nvfp4
      - float16_tc_flops > 0 → 支持 float16
    """
    import yaml
    
    gpu_quant_map = {}
    
    for yaml_file in SYSTEMS_DIR.glob("*.yaml"):
        gpu_name = yaml_file.stem
        try:
            with open(yaml_file) as f:
                config = yaml.safe_load(f)
            
            gpu_cfg = config.get("gpu", {})
            supported_quants = set()
            
            # 检查 FP8
            if gpu_cfg.get("fp8_tc_flops", 0) > 0:
                supported_quants.add("fp8")
            
            # 检查 FP4/NVFP4
            if gpu_cfg.get("fp4_tc_flops", 0) > 0 or gpu_cfg.get("int4_tc_flops", 0) > 0:
                supported_quants.add("nvfp4")
            
            # 检查 FP16/BF16
            if gpu_cfg.get("float16_tc_flops", 0) > 0:
                supported_quants.add("float16")
            
            gpu_quant_map[gpu_name] = supported_quants
        except Exception as e:
            print(f"[WARN] 读取 {yaml_file} 失败: {e}")
            gpu_quant_map[gpu_name] = set()
    
    return gpu_quant_map

# 全局 GPU 精度支持映射（懒加载）
_GPU_QUANT_MAP: dict[str, set[str]] | None = None

def get_gpu_quant_map() -> dict[str, set[str]]:
    """获取 GPU 精度支持映射（懒加载，只读一次）"""
    global _GPU_QUANT_MAP
    if _GPU_QUANT_MAP is None:
        _GPU_QUANT_MAP = _load_gpu_quant_support()
    return _GPU_QUANT_MAP

# ──────────────────── GPU 专属额外并行配置 ────────────────────
# 某些 GPU 平台是机柜级互联（如 GB200/GB300 NVL72），适合 MoE 大 EP 配置
# 为这类特殊 GPU 追加一组超过单机 8 卡的并行组合（仅对 MoE 模型生效）
GPU_EXTRA_MOE_PARALLEL: dict[str, list[dict]] = {
    # GB200 NVL72 = 72 张 Blackwell（常用 64/36 维度）。
    # 约束: EP = TP × DP
    "gb200": [
        {"tp": 1, "dp": 64, "ep": 64, "label": "g64_tp1dp64ep64"},
        {"tp": 1, "dp": 36, "ep": 36, "label": "g36_tp1dp36ep36"},
        {"tp": 2, "dp": 32, "ep": 64, "label": "g64_tp2dp32ep64"},
        {"tp": 4, "dp": 16, "ep": 64, "label": "g64_tp4dp16ep64"},
    ],
    # GB300 NVL72 同样机柜级互联
    "gb300": [
        {"tp": 1, "dp": 64, "ep": 64, "label": "g64_tp1dp64ep64"},
        {"tp": 1, "dp": 36, "ep": 36, "label": "g36_tp1dp36ep36"},
        {"tp": 2, "dp": 32, "ep": 64, "label": "g64_tp2dp32ep64"},
        {"tp": 4, "dp": 16, "ep": 64, "label": "g64_tp4dp16ep64"},
    ],
}


def get_gpu_extra_parallel(gpu: str, ep_mode: str) -> list[dict]:
    """返回为某 GPU 追加的额外并行配置（仅 MoE）。"""
    if ep_mode != "moe":
        return []
    return GPU_EXTRA_MOE_PARALLEL.get(gpu, [])


# ─────────────────── GPU × 量化充卸兼容性黑名单 ─────────────────
# 通过 probe 验证得出：这些组合在 analyze.py / SDK 内部会被硬拒绝。
# 提前过滤避免麻机子进程启动耗时。
# - analyze.py L277: 所有 GPU 硬拒 float16
# - SDK yaml: ppu_zw610 / ppu_zw810 / ppu_zw810e fp8_tc_flops=0 且无 fp4→ fp8/nvfp4 都拒
GPU_HARD_REJECT_QUANTS: dict[str, set[str]] = {
    # 所有 GPU 都不允许 float16（由 analyze.py 统一拒绝）
    # 这里没必要一个个列，统一由 _ALL_GPUS_REJECT 处理
    "ppu_zw610":   {"fp8", "nvfp4"},
    "ppu_zw810":   {"fp8", "nvfp4"},
    "ppu_zw810e":  {"fp8", "nvfp4"},
}
# 所有 GPU 都不支持的量化（由 analyze.py 硬拒）
_ALL_GPUS_REJECT: set[str] = {"float16"}


def is_quant_supported(gpu: str, quant: str) -> bool:
    """判断某 GPU 是否支持某量化预设。
    
    优先使用硬件标准目录的配置，如果读取失败则使用黑名单兜底。
    返回 False 的组合在 generate_sweep_tasks 会被直接跳过，不产生 FAIL。
    """
    # 浮士底：所有 GPU 都不允许 float16（由 analyze.py 统一拒绝）
    if quant == "float16":
        return False
    
    # 使用硬件标准目录的配置
    gpu_quant_map = get_gpu_quant_map()
    if gpu in gpu_quant_map:
        return quant in gpu_quant_map[gpu]
    
    # 兜底：使用黑名单
    if quant in _ALL_GPUS_REJECT:
        return False
    return quant not in GPU_HARD_REJECT_QUANTS.get(gpu, set())


def get_model_sweep_space(model_name: str) -> dict:
    """返回某模型的定制化扫描空间"""
    if model_name in MODEL_SWEEP_SPACE:
        return MODEL_SWEEP_SPACE[model_name]
    # 兜底: 按 MoE / Dense 给出通用空间
    if model_name in MOE_MODELS:
        return {
            "num_gpus_list": [8],
            "isls":          [4096, 8192, 16384, 32768],
            "quants":        ["fp8", "nvfp4"],
            "batch_sizes":   BATCH_SIZES_DEFAULT,
            "ep_mode":       "moe",
        }
    return {
        "num_gpus_list": [1, 2, 4],
        "isls":          [1024, 4096, 8192, 16384],
        "quants":        ["fp8", "nvfp4", "float16"],
        "batch_sizes":   BATCH_SIZES_DEFAULT,
        "ep_mode":       "dense",
    }


def build_decode_cmd(gpu, model_path, tp, dp, ep, quant, isl, osl, bs, json_path, db_mode,
                     flops_mode: bool = False):
    """构建 decode 分析命令（带 --wordy；flops_mode=True 时追加 --flops-break-down）"""
    cmd = [
        sys.executable, "-m", "tools.decode_breakdown.analyze",
        "--system", gpu,
        "--model", model_path,
        "--tp", str(tp), "--dp", str(dp), "--ep", str(ep),
        "--quant", quant,
        "--db-mode", db_mode,
        "--isl", str(isl), "--osl", str(osl),
        "--batch-size", str(bs),
        "--wordy",  # 输出详细延迟拆解
    ]
    if flops_mode:
        cmd.append("--flops-break-down")  # 输出 FLOPs 大类/组件分解 + per-token
    cmd += ["--json", json_path]
    return cmd


def build_prefill_cmd(gpu, model_path, tp, dp, ep, quant, isl, bs, json_path, db_mode,
                      flops_mode: bool = False):
    """构建 prefill 分析命令（带 --wordy；flops_mode=True 时追加 --flops-break-down）"""
    cmd = [
        sys.executable, "-m", "tools.prefill_breakdown.analyze",
        "--system", gpu,
        "--model", model_path,
        "--tp", str(tp), "--dp", str(dp), "--ep", str(ep),
        "--quant", quant,
        "--db-mode", db_mode,
        "--isl", str(isl),
        "--batch-size", str(bs),
        "--wordy",  # 输出详细延迟拆解
    ]
    if flops_mode:
        cmd.append("--flops-break-down")
    cmd += ["--json", json_path]
    return cmd


def _build_flops_breakdown_json(entry: dict) -> dict:
    """从 analyze JSON 输出的单个 entry 提取 FLOPs 大类分解，组装成 Excel 单元格用的 dict。

    结构: {<category>: {gflops_step, gflops_tok, pct, op_count}}
    - 数据源: entry['flops_by_category']、entry['tps_from_flops']
    - 若未启用 --flops-break-down，这些字段不存在，返回空 dict
    - 注：TP>1 时 tokens_per_step_per_gpu 当前未除 TP（见 tools/KNOWN_ISSUES.md #1）
    """
    flops_by_cat = entry.get("flops_by_category") or {}
    if not flops_by_cat:
        return {}
    tps = entry.get("tps_from_flops") or {}
    tokens_per_step = float(tps.get("tokens_per_step_per_gpu", 0) or 0)
    total_flops = float(tps.get("total_flops_per_step", 0) or 0)
    if total_flops <= 0:
        total_flops = sum(float(v.get("flops_per_step", 0) or 0) for v in flops_by_cat.values())
    out: dict = {}
    for bname, info in flops_by_cat.items():
        fl = float(info.get("flops_per_step", 0) or 0)
        step_gf = fl / 1e9
        tok_gf = (step_gf / tokens_per_step) if tokens_per_step > 0 else 0.0
        pct = (fl / total_flops * 100.0) if total_flops > 0 else 0.0
        out[bname] = {
            "gflops_step": round(step_gf, 4),
            "gflops_tok":  round(tok_gf, 4),
            "pct":         round(pct, 2),
            "op_count":    int(info.get("op_count", 0) or 0),
        }
    return out


def parse_wordy_breakdown(stdout: str) -> list[dict]:
    """解析 --wordy 输出的详细延迟拆解表格。
    
    返回: [
        {
            "component": "Full Attn Compute",
            "latency_ms": 24.077,
            "percentage": 48.5,
            "description": "generation_attention (query_wideep_generation_mla, compute): ..."
        },
        ...
    ]
    """
    breakdown = []
    
    # 匹配延迟拆解表格行
    # 格式: | 组件 | 延迟 (ms) | 占比 | 说明 |
    #      | Full Attn Compute | 24.077 | 48.5% | generation_attention ...
    # 注意：描述字段可能包含 <br> 标签表示换行，需要累积多行
    pattern = r'\|\s*([^|]+?)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)%\s*\|\s*(.*)$'
    
    lines = stdout.split('\n')
    in_breakdown_table = False
    current_line_parts = []
    
    for line in lines:
        # 检测是否进入详细拆解表格
        if '## ISL=' in line:
            in_breakdown_table = True
            current_line_parts = []
            continue
        
        # 检测表格结束（遇到 > 或其他 # 标题）
        if in_breakdown_table and (line.startswith('>') or (line.startswith('#') and '## ISL=' not in line)):
            in_breakdown_table = False
            current_line_parts = []
            continue
        
        # 检测表格分隔行
        if in_breakdown_table and line.strip().startswith('|---'):
            continue
        
        if not in_breakdown_table:
            continue
        
        # 尝试匹配表格行
        match = re.search(pattern, line)
        if match:
            # 如果之前有累积的部分，说明是多行描述，先不处理（应该不会出现）
            if current_line_parts:
                current_line_parts = []
            
            component = match.group(1).strip()
            latency_ms = float(match.group(2))
            percentage = float(match.group(3))
            description = match.group(4).strip()
            
            # 检查是否还有未完成的表格字段（以 | 结尾但没有闭合）
            if description and not description.endswith('|'):
                # 多行描述的开始
                current_line_parts = [component, str(latency_ms), str(percentage), description]
                continue
            
            # 清理描述中的 | 和 Markdown 格式
            description = description.rstrip('|').strip()
            description = re.sub(r'<br>', '\n', description)
            description = re.sub(r'\*\*([^*]+)\*\*', r'\1', description)
            description = re.sub(r'`([^`]+)`', r'\1', description)
            
            # 跳过总计行
            if '总计' in component or '**总计**' in component:
                continue
            
            breakdown.append({
                "component": component,
                "latency_ms": latency_ms,
                "percentage": percentage,
                "description": description
            })
        elif current_line_parts:
            # 这是多行描述的继续部分
            current_line_parts[3] += '\n' + line.strip()
            # 检查是否结束
            if '|' in line:
                # 提取最后的描述部分
                desc = current_line_parts[3]
                if '|' in desc:
                    desc = desc.split('|')[0].strip()
                
                component = current_line_parts[0]
                latency_ms = float(current_line_parts[1])
                percentage = float(current_line_parts[2])
                
                desc = re.sub(r'<br>', '\n', desc)
                desc = re.sub(r'\*\*([^*]+)\*\*', r'\1', desc)
                desc = re.sub(r'`([^`]+)`', r'\1', desc)
                
                if '总计' not in component and '**总计**' not in component:
                    breakdown.append({
                        "component": component,
                        "latency_ms": latency_ms,
                        "percentage": percentage,
                        "description": desc
                    })
                
                current_line_parts = []
    
    return breakdown


def parse_json_result(json_path: str, phase: str = "decode") -> dict | None:
    """从 JSON 输出解析关键指标（线程安全，不输出到 stdout）
    
    Args:
        json_path: JSON 文件路径
        phase: 运行阶段（"prefill" 或 "decode"），影响 tokens/s/gpu 的计算方式
    """
    try:
        with open(json_path) as f:
            data = json.load(f)
        if not data or not isinstance(data, list):
            return None
        entry = data[0]
        if entry.get("oom"):
            return {"oom": True}
        summary = entry.get("summary", [{}])
        if not summary:
            return None
        s = summary[0]
        
        # Prefill 阶段：tokens/s/gpu 应该用 seq/s × ISL / num_gpus（完整 forward 吞吐）
        # Decode 阶段：直接用 SDK 返回的 tokens/s/gpu（逐 token 生成吞吐）
        isl = s.get("isl", 4096)
        seq_s = s.get("seq/s", 0)
        num_gpus = s.get("num_total_gpus", 1)
        
        # 修正：prefill 必须使用 prefill 口径公式
        if phase == "prefill" and seq_s > 0 and isl > 0:
            tokens_s_gpu = (seq_s * isl) / max(num_gpus, 1)
        else:
            tokens_s_gpu = s.get("tokens/s/gpu", 0)
        
        flops_breakdown_json = _build_flops_breakdown_json(entry)
        return {
            "oom": False,
            "ttft_ms": s.get("ttft", 0),
            "tpot_ms": s.get("tpot", 0),
            "tokens_s_gpu": tokens_s_gpu,  # 已经按阶段修正
            "tokens_s": s.get("tokens/s", 0),
            "seq_s": seq_s,
            "seq_s_gpu": s.get("seq/s/gpu", 0),
            "batch_size": s.get("bs", 0),
            "global_bs": s.get("global_bs", 0),
            "concurrency": s.get("concurrency", 0),
            "memory_gib": s.get("memory", 0),
            "parallel_str": s.get("parallel", ""),
            "num_gpus": num_gpus,
            "flops_breakdown": flops_breakdown_json,
        }
    except Exception:
        return None


def run_single(cmd, json_path, timeout=120, phase="decode"):
    """执行单次仿真，返回解析后的指标和延迟拆解（线程安全）
    
    Args:
        cmd: 子进程命令
        json_path: JSON 输出路径
        timeout: 超时秒数
        phase: 运行阶段（"prefill" 或 "decode"），影响 tokens/s/gpu 计算
    """
    try:
        result = subprocess.run(
            cmd, capture_output=True, text=True, timeout=timeout,
            cwd=PROJECT_ROOT,
        )
        if result.returncode != 0:
            stderr_short = (result.stderr or "")[:200]
            if "OOM" in stderr_short or "oom" in stderr_short.lower():
                return {"oom": True}, []
            return {"error_msg": (result.stderr or "")[:500]}, []
        
        metrics = parse_json_result(json_path, phase=phase)
        
        # 解析 --wordy 输出的延迟拆解
        breakdown = parse_wordy_breakdown(result.stdout)
        
        if metrics is None:
            # json 解析失败或 0 run(s)：尝试从 stdout 拡出 "运行失败" 行作为原因
            out = (result.stdout or "") + (result.stderr or "")
            reason = None
            for line in out.splitlines():
                if "运行失败" in line or "should be equal" in line or "AssertionError" in line:
                    reason = line.strip()[:300]
                    break
            return {"error_msg": reason or "empty json / 0 runs"}, breakdown
        return metrics, breakdown
    except subprocess.TimeoutExpired:
        return {"error_msg": "timeout"}, []
    except Exception as exc:
        return {"error_msg": f"exception: {str(exc)[:200]}"}, []


def generate_sweep_tasks(args):
    """生成所有待扫描的任务列表（按每模型定制扫描空间）。

    --isl / --batch-size / --quant / --num-gpus 会全局覆盖每模型的定制空间。
    卡数限制：除 GB200/GB300 外，其他 GPU 不高于 8 卡。
    """
    phases = []
    if args.phase in ("all", "decode"):
        phases.append("decode")
    if args.phase in ("all", "prefill"):
        phases.append("prefill")

    gpus = args.gpu if args.gpu else ALL_GPUS
    model_filter = set(args.model) if args.model else set(MODELS.keys())

    tasks = []
    for phase in phases:
        for model_name, model_path in MODELS.items():
            if model_name not in model_filter:
                continue
            space = get_model_sweep_space(model_name)

            # CLI 覆盖
            num_gpus_list = args.num_gpus if args.num_gpus else space["num_gpus_list"]
            # 如果指定了 --isl，使用固定 ISL/OSL 组合中匹配的 ISL
            if args.isl:
                # 用户指定了 ISL，只使用组合中匹配的
                isls_osls = [(isl, osl) for isl, osl in ISL_OSL_COMBINATIONS if isl in args.isl]
            else:
                # 使用模型定制的 ISL 列表，从固定组合中筛选
                model_isls = space["isls"]
                isls_osls = [(isl, osl) for isl, osl in ISL_OSL_COMBINATIONS if isl in model_isls]
            
            # 如果没有匹配的组合，使用所有固定组合
            if not isls_osls:
                isls_osls = list(ISL_OSL_COMBINATIONS)
            
            bss           = args.batch_size if args.batch_size else space["batch_sizes"]
            quants        = args.quant    if args.quant    else space["quants"]
            ep_mode       = space["ep_mode"]

            # 按卡数派生 TP/DP/EP 组合
            par_configs = []
            for n in num_gpus_list:
                par_configs.extend(generate_parallel_configs(n, ep_mode))

            for par_cfg in par_configs:
                for gpu in gpus:
                    # 卡数限制：除 GB200/GB300 外，其他 GPU 不高于 8 卡
                    num_gpus = par_cfg["tp"] * par_cfg["dp"]
                    if gpu not in ("gb200", "gb300") and num_gpus > 8:
                        continue
                    
                    # 本模型在此 GPU 上的实际并行组合 = 通用派生 + GPU 额外专属配置
                    # (par_configs 已在上面生成;此处判断当前 par_cfg 是否合理已由上层保证)
                    for quant in quants:
                        # 跳过 GPU 不支持的量化预设举训（避免 100% FAIL）
                        if not is_quant_supported(gpu, quant):
                            continue
                        # 遍历 ISL/OSL 组合
                        for isl, osl in isls_osls:
                            for bs in bss:
                                tasks.append({
                                    "phase": phase,
                                    "model_name": model_name,
                                    "model_path": model_path,
                                    "gpu": gpu,
                                    "tp": par_cfg["tp"],
                                    "dp": par_cfg["dp"],
                                    "ep": par_cfg["ep"],
                                    "par_label": par_cfg["label"],
                                    "total_gpus": num_gpus,
                                    "quant": quant,
                                    "isl": isl,
                                    "osl": osl,  # 新增 OSL 字段
                                    "batch_size": bs,
                                })
            
            # ── GPU 专属额外并行配置（仅 MoE，对 gb200/gb300 追加大 EP）──
            for gpu in gpus:
                extra_cfgs = get_gpu_extra_parallel(gpu, ep_mode)
                if not extra_cfgs:
                    continue
                for par_cfg in extra_cfgs:
                    # 额外配置只对 GB200/GB300 生效
                    if gpu not in ("gb200", "gb300"):
                        continue
                    
                    for quant in quants:
                        if not is_quant_supported(gpu, quant):
                            continue
                        # 遍历 ISL/OSL 组合
                        for isl, osl in isls_osls:
                            for bs in bss:
                                tasks.append({
                                    "phase": phase,
                                    "model_name": model_name,
                                    "model_path": model_path,
                                    "gpu": gpu,
                                    "tp": par_cfg["tp"],
                                    "dp": par_cfg["dp"],
                                    "ep": par_cfg["ep"],
                                    "par_label": par_cfg["label"],
                                    "total_gpus": par_cfg["tp"] * par_cfg["dp"],
                                    "quant": quant,
                                    "isl": isl,
                                    "osl": osl,  # 新增 OSL 字段
                                    "batch_size": bs,
                                })
    return tasks


def task_key(task: dict) -> str:
    """生成任务的唯一键"""
    return (
        f"{task['phase']}|{task['model_name']}|{task['gpu']}|"
        f"{task['par_label']}|{task.get('quant','best')}|{task['isl']}|{task['batch_size']}"
    )


# ──────────────────── Excel / CSV 输出 ────────────────────

ALL_HEADERS = [
    "Phase", "Model", "GPU", "TP", "DP", "EP", "Parallel", "Quant",
    "ISL", "OSL", "Batch Size", "Global BS", "Num GPUs",
    "TTFT (ms)", "TPOT (ms)", "tok/s/gpu", "tok/s",
    "seq/s", "seq/s/gpu", "Memory (GiB)", "OOM", "Concurrency",
    "Simulation Success", "Fail Reason", "time_breakdown",
    "flops_breakdown",
]


def _simulation_status(r: dict) -> tuple[str, str]:
    """判定仿真是否成功。

    YES : 有效 metrics（有 tok/s/gpu 且非 OOM / error）
    NO  : OOM / 超时 / 子进程失败 / 解析失败
    """
    if r.get("error"):
        msg = r.get("error_msg", "runtime_error")
        # 常见原因归归类
        if "should be equal" in msg:
            return "NO", "invalid_parallel"
        if "timeout" in msg:
            return "NO", "timeout"
        if "不支持" in msg or "ZeroDivision" in msg:
            return "NO", "quant_unsupported"
        return "NO", msg[:60]
    if r.get("oom"):
        return "NO", "oom"
    tsg = r.get("tokens_s_gpu", "")
    if tsg == "" or tsg is None:
        return "NO", "no_metrics"
    try:
        if float(tsg) <= 0:
            return "NO", "zero_throughput"
    except (TypeError, ValueError):
        return "NO", "parse_error"
    return "YES", ""


def _row_values(r: dict) -> list:
    success, reason = _simulation_status(r)
    # 分解列：JSON 格式的延迟拆解
    breakdown = r.get("breakdown", [])
    breakdown_json = json.dumps(breakdown, ensure_ascii=False, indent=2) if breakdown else ""
    # flops_breakdown 列：JSON 格式的 FLOPs 大类分解（仅 --flops-mode 下有值）
    flops_bd = r.get("flops_breakdown") or {}
    flops_bd_json = json.dumps(flops_bd, ensure_ascii=False, indent=2) if flops_bd else ""

    return [
        r.get("phase", ""), r.get("model_name", ""), display_gpu(r.get("gpu", "")),
        r.get("tp", ""), r.get("dp", ""), r.get("ep", ""),
        r.get("par_label", ""), r.get("quant", ""),
        r.get("isl", ""), r.get("osl", ""), r.get("batch_size", ""), r.get("global_bs", ""),
        r.get("num_gpus", r.get("total_gpus", "")),
        r.get("ttft_ms", ""), r.get("tpot_ms", ""),
        r.get("tokens_s_gpu", ""), r.get("tokens_s", ""),
        r.get("seq_s", ""), r.get("seq_s_gpu", ""),
        r.get("memory_gib", ""),
        "YES" if r.get("oom") else "NO",
        r.get("concurrency", ""),
        success, reason,
        breakdown_json,
        flops_bd_json,
    ]


def write_excel(results: list[dict], output_path: str):
    """将结果写入 Excel（prefill 的 tok/s/gpu 已在 parse_json_result 中修正）"""
    # 如果用户指定 .csv 扩展名，直接走 CSV 输出
    if output_path.endswith(".csv"):
        write_csv(results, output_path)
        return
    try:
        import openpyxl
    except ImportError:
        csv_path = os.path.splitext(output_path)[0] + ".csv"
        print(f"\n[ERROR] 需要安装 openpyxl: pip install openpyxl，降级写入 {csv_path}")
        write_csv(results, csv_path)
        return

    wb = openpyxl.Workbook()

    # Sheet 1: 全部数据
    ws_all = wb.active
    ws_all.title = "All Results"
    ws_all.append(ALL_HEADERS)
    for col_idx, h in enumerate(ALL_HEADERS, 1):
        ws_all.column_dimensions[openpyxl.utils.get_column_letter(col_idx)].width = max(len(h) + 2, 12)
    # 分解列设置更宽
    ws_all.column_dimensions['X'].width = 80
    # flops_breakdown 列（第 25 列 = Y）
    ws_all.column_dimensions['Y'].width = 80
    for r in results:
        ws_all.append(_row_values(r))

    # Sheet 2/3: Decode / Prefill 汇总
    for phase_name in ("decode", "prefill"):
        ws = wb.create_sheet(f"{phase_name.capitalize()} Summary")
        _write_phase_summary(ws, [r for r in results if r.get("phase") == phase_name])

    # Sheet 4+: 按模型分页
    for model_name in MODELS:
        model_results = [r for r in results if r.get("model_name") == model_name]
        if not model_results:
            continue
        ws_m = wb.create_sheet(model_name[:31])
        ws_m.append(ALL_HEADERS)
        ws_m.column_dimensions['X'].width = 80
        ws_m.column_dimensions['Y'].width = 80
        for r in model_results:
            ws_m.append(_row_values(r))

    wb.save(output_path)
    print(f"\n[OK] Excel 已保存: {output_path}")


def _write_phase_summary(ws, results):
    """汇总页：按 GPU×模型×并行×量化×ISL 分组，取 tok/s/gpu 最优的 BS"""
    ws.append(["Phase Summary - 按 GPU × 模型 × 并行 × 量化 × ISL 汇总 (batch_size=最优)"])
    ws.append([])
    headers = ["GPU", "Model", "Parallel", "Quant", "ISL", "Best BS",
               "TTFT (ms)", "TPOT (ms)", "tok/s/gpu", "Memory (GiB)", "OOM"]
    ws.append(headers)

    from collections import defaultdict
    groups = defaultdict(list)
    for r in results:
        if r.get("oom"):
            continue
        key = (r["gpu"], r["model_name"], r["par_label"], r.get("quant", "best"), r["isl"])
        groups[key].append(r)

    for key in sorted(groups.keys()):
        rows = groups[key]
        best = max(rows, key=lambda x: x.get("tokens_s_gpu", 0))
        ws.append([
            best["gpu"], best["model_name"], best["par_label"],
            best.get("quant", ""), best["isl"], best["batch_size"],
            best.get("ttft_ms", ""), best.get("tpot_ms", ""),
            best.get("tokens_s_gpu", ""), best.get("memory_gib", ""), "NO",
        ])


def write_csv(results: list[dict], output_path: str):
    """降级 CSV 输出"""
    import csv
    with open(output_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(ALL_HEADERS)
        for r in results:
            writer.writerow(_row_values(r))
    print(f"\n[OK] CSV 已保存: {output_path}")


# ──────────────────── 缓存 ────────────────────

def _derive_cache_path(output_path: str) -> str:
    """从输出路径派生缓存 JSON 路径（安全处理任意扩展名）"""
    base, ext = os.path.splitext(output_path)
    return f"{base}_cache.json"


def load_existing_results(output_path: str) -> dict[str, dict]:
    """加载已有结果用于续跑"""
    existing = {}
    json_cache = _derive_cache_path(output_path)
    if os.path.exists(json_cache):
        with open(json_cache) as f:
            for r in json.load(f):
                existing[task_key(r)] = r
        print(f"[INFO] 已加载 {len(existing)} 条缓存结果")
    return existing


def save_cache(results: list[dict], output_path: str):
    json_cache = _derive_cache_path(output_path)
    with open(json_cache, "w") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)


# ──────────────────── 主流程 ────────────────────

def main():
    parser = argparse.ArgumentParser(description="批量参数扫描仿真工具 v2（多线程并发 + --wordy 延迟拆解 + 统一 db-mode）")
    parser.add_argument("--db-mode", choices=["sol", "empirical"], default="sol",
                        help="统一设置 prefill 和 decode 的 db-mode（默认 sol）")
    parser.add_argument("--phase", choices=["decode", "prefill", "all"], default="all",
                        help="运行阶段 (默认 all)")
    parser.add_argument("--gpu", nargs="+", help="GPU 列表（默认全部 23 种）")
    parser.add_argument("--model", nargs="+", help="模型短名（默认全部 6 个）")
    parser.add_argument("--num-gpus", nargs="+", type=int, dest="num_gpus",
                        help="全局覆盖模型的推荐卡数列表（默认使用每模型定制值）")
    parser.add_argument("--isl", nargs="+", type=int,
                        help="ISL 列表（默认使用每模型定制值）")
    parser.add_argument("--batch-size", nargs="+", type=int, dest="batch_size",
                        help="batch_size 列表（默认使用每模型定制值）")
    parser.add_argument("--quant", nargs="+",
                        help="量化预设列表（默认使用每模型定制值）。"
                             "可选: best, nvfp4, fp8, fp8_block, float16")
    parser.add_argument("--output", default="",
                        help="输出文件路径（默认：普通模式 results/batch_sweep_results_wordy.xlsx；"
                             "--flops-mode 启用时 results/batch_sweep_results_wordy_flops.xlsx）")
    parser.add_argument("--flops-mode", action=argparse.BooleanOptionalAction,
                        dest="flops_mode", default=True,
                        help="命令追加 --flops-break-down，Excel 新增 flops_breakdown 列"
                             "（存 FLOPs 大类分解 JSON）；默认开启，可用 --no-flops-mode 关闭")
    parser.add_argument("--timeout", type=int, default=120,
                        help="单次超时秒数（默认 120）")
    parser.add_argument("--workers", type=int, default=32,
                        help="并发 worker 数（默认 32）")
    parser.add_argument("--dry-run", action="store_true", help="仅打印命令不执行")
    parser.add_argument("--resume", action="store_true", help="续跑模式")
    parser.add_argument("--save-every", type=int, default=100,
                        help="每 N 次保存中间结果（默认 100）")
    args = parser.parse_args()
    
    # 统一设置 prefill 和 decode 的 db-mode
    global DECODE_DB_MODE, PREFILL_DB_MODE
    DECODE_DB_MODE = args.db_mode
    PREFILL_DB_MODE = args.db_mode

    # 输出路径默认值：普通模式 / flops 模式走不同默认文件，避免互相覆盖
    if not args.output:
        args.output = ("results/batch_sweep_results_wordy_flops.xlsx"
                       if args.flops_mode
                       else "results/batch_sweep_results_wordy.xlsx")

    tasks = generate_sweep_tasks(args)
    total = len(tasks)

    # ── 启动摘要 ──
    print(f"\n{'='*70}")
    print(f"  批量参数扫描（增强版：--wordy 延迟拆解）  {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*70}")
    
    # 打印 GPU 精度支持映射
    gpu_quant_map = get_gpu_quant_map()
    print(f"\n[INFO] GPU 精度支持映射:")
    for gpu in sorted(gpu_quant_map.keys()):
        quants = gpu_quant_map[gpu]
        if quants:
            print(f"  {gpu:20s}: {', '.join(sorted(quants))}")
        else:
            print(f"  {gpu:20s}: [无支持精度]")
    print()
    
    print(f"  阶段:  {args.phase}")
    print(f"  DB模式: {args.db_mode.upper()} (prefill 和 decode 统一)")
    print(f"  模型:  {sorted(set(t['model_name'] for t in tasks))} ({len(set(t['model_name'] for t in tasks))}个)")
    print(f"  GPU:   {len(set(t['gpu'] for t in tasks))} 种")
    print(f"  量化:  {sorted(set(t['quant'] for t in tasks))}")
    print(f"  ISL/OSL 组合: {sorted(set((t['isl'], t.get('osl', 0)) for t in tasks))}")
    print(f"  BS:    {sorted(set(t['batch_size'] for t in tasks))}")
    print(f"  卡数:  {sorted(set(t['total_gpus'] for t in tasks))}")
    print(f"  并行:  {sorted(set(t['par_label'] for t in tasks))}")
    print(f"  总任务: {total}")
    print(f"  并发:  {args.workers} workers")
    print(f"  输出:  {args.output}")
    print(f"{'='*70}\n")

    # ── Dry run ──
    if args.dry_run:
        print("[DRY RUN] 打印前 10 个命令:\n")
        for i, task in enumerate(tasks[:10]):
            builder = build_decode_cmd if task["phase"] == "decode" else build_prefill_cmd
            # decode 需要传 osl，prefill 不需要
            if task["phase"] == "decode":
                cmd = builder(task["gpu"], task["model_path"],
                              task["tp"], task["dp"], task["ep"],
                              task["quant"], task["isl"], task.get("osl", 512), task["batch_size"],
                              "/tmp/test.json", args.db_mode, args.flops_mode)
            else:
                cmd = builder(task["gpu"], task["model_path"],
                              task["tp"], task["dp"], task["ep"],
                              task["quant"], task["isl"], task["batch_size"],
                              "/tmp/test.json", args.db_mode, args.flops_mode)
            print(f"  [{i+1}] {' '.join(cmd)}")
        print(f"\n  ... 共 {total} 个任务")
        return

    # ── 加载缓存 ──
    existing = {}
    results = []
    if args.resume:
        existing = load_existing_results(args.output)
        results = list(existing.values())

    # ── 过滤已完成任务 ──
    pending_tasks = []
    skipped = 0
    for task in tasks:
        if args.resume and task_key(task) in existing:
            skipped += 1
        else:
            pending_tasks.append(task)

    pending_total = len(pending_tasks)
    if skipped:
        print(f"[INFO] 跳过 {skipped} 条已缓存结果，剩余 {pending_total} 条待执行\n")

    if pending_total == 0:
        print("[INFO] 所有任务已完成，无需执行")
        write_excel(results, args.output)
        return

    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    tmp_dir = tempfile.mkdtemp(prefix="batch_sweep_wordy_")

    start_time = time.time()
    completed = 0
    failed = 0
    oom_count = 0
    lock = threading.Lock()

    def _worker(idx_task):
        """并发 worker：执行单个仿真任务，返回 (idx, row, status, detail, dt)"""
        idx, task = idx_task
        json_path = os.path.join(tmp_dir, f"run_{idx}.json")
        builder = build_decode_cmd if task["phase"] == "decode" else build_prefill_cmd
        # decode 需要传 osl，prefill 不需要
        if task["phase"] == "decode":
            cmd = builder(task["gpu"], task["model_path"],
                          task["tp"], task["dp"], task["ep"],
                          task["quant"], task["isl"], task.get("osl", 512), task["batch_size"], json_path,
                          args.db_mode, args.flops_mode)
        else:
            cmd = builder(task["gpu"], task["model_path"],
                          task["tp"], task["dp"], task["ep"],
                          task["quant"], task["isl"], task["batch_size"], json_path,
                          args.db_mode, args.flops_mode)

        t0 = time.time()
        metrics, breakdown = run_single(cmd, json_path, timeout=args.timeout, phase=task["phase"])
        dt = time.time() - t0

        row = {**task}
        if metrics is None:
            row.update({"oom": False, "ttft_ms": "", "tpot_ms": "",
                        "tokens_s_gpu": "", "error": True,
                        "error_msg": "unknown", "breakdown": []})
            status, detail = "FAIL", "unknown"
        elif metrics.get("oom"):
            row.update({"oom": True, "ttft_ms": "", "tpot_ms": "",
                        "tokens_s_gpu": "", "breakdown": []})
            status, detail = "OOM", ""
        elif metrics.get("error_msg"):
            # 子进程非 0 退出 或 0 run(s) — 带上具体原因
            row.update({"oom": False, "ttft_ms": "", "tpot_ms": "",
                        "tokens_s_gpu": "", "error": True,
                        "error_msg": metrics["error_msg"], "breakdown": breakdown})
            status, detail = "FAIL", metrics["error_msg"][:80]
        else:
            # 注意：metrics 里已带 flops_breakdown（由 parse_json_result 填充）；
            # 此处再显式写入 breakdown（延迟拆解）即可
            row.update(metrics)
            row["breakdown"] = breakdown  # 新增：延迟拆解数据
            tsg = metrics.get("tokens_s_gpu", 0)
            tpot = metrics.get("tpot_ms", 0)
            ttft = metrics.get("ttft_ms", 0)
            mem = metrics.get("memory_gib", 0)
            status = "OK"
            detail = (f"tok/s/gpu={tsg:>8.1f}  TPOT={tpot:>7.2f}ms  "
                      f"TTFT={ttft:>7.1f}ms  mem={mem:.1f}G")

        if os.path.exists(json_path):
            os.remove(json_path)

        return idx, row, status, detail, dt

    print(f"[RUN] 启动 {args.workers} 个并发 worker，共 {pending_total} 个任务 ...\n")

    done_count = 0
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        future_map = {
            executor.submit(_worker, (i, task)): i
            for i, task in enumerate(pending_tasks)
        }

        for future in as_completed(future_map):
            try:
                idx, row, status, detail, dt = future.result()
                task = pending_tasks[idx]
            except Exception as exc:
                idx = future_map[future]
                task = pending_tasks[idx]
                row = {**task, "oom": False, "error": True,
                       "ttft_ms": "", "tpot_ms": "", "tokens_s_gpu": "", "breakdown": []}
                status, detail, dt = "ERR", str(exc)[:60], 0

            with lock:
                done_count += 1
                if status == "OK":
                    completed += 1
                elif status == "OOM":
                    oom_count += 1
                else:
                    failed += 1
                results.append(row)

                # ── 进度日志（单行紧凑格式） ──
                elapsed = time.time() - start_time
                speed = done_count / elapsed if elapsed > 0 else 0
                eta = (pending_total - done_count) / speed if speed > 0 else 0
                pct = done_count / pending_total * 100
                tag = (f"{task['phase']:>7s}|{task['model_name']:<15s}|"
                       f"{task['gpu']:<15s}|{task['par_label']:<12s}|"
                       f"{task['quant']:<8s}")
                osl_val = task.get('osl', 0)
                print(f"  [{done_count:>5d}/{pending_total} {pct:5.1f}%] {tag}  "
                      f"ISL={task['isl']:>6} OSL={osl_val:>6} BS={task['batch_size']:>4}  "
                      f"{status:<4s} {detail}  ({dt:.1f}s)  "
                      f"ETA={eta/60:.0f}min")

                # 定期保存
                if done_count % args.save_every == 0:
                    save_cache(results, args.output)
                    print(f"  [SAVE] 中间缓存 ({len(results)} 条)")

    # ── 最终汇总 ──
    elapsed = time.time() - start_time
    print(f"\n{'='*70}")
    print(f"  扫描完成!  {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*70}")
    print(f"  总任务:  {total}")
    print(f"  成功:    {completed}")
    print(f"  OOM:     {oom_count}")
    print(f"  失败:    {failed}")
    print(f"  跳过:    {skipped}")
    print(f"  并发:    {args.workers} workers")
    print(f"  耗时:    {elapsed/60:.1f} 分钟")
    if completed > 0:
        print(f"  速度:    {completed/(elapsed/60):.1f} 次/分钟")
    print(f"{'='*70}")

    write_excel(results, args.output)
    save_cache(results, args.output)

    try:
        import shutil
        shutil.rmtree(tmp_dir, ignore_errors=True)
    except Exception:
        pass


if __name__ == "__main__":
    main()
