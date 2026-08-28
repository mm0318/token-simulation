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

# LLM 模型列表（family=llm）— 本脚本不再测 LLM，保留空字典仅为向下兼容
MODELS: dict[str, str] = {}

# 全部作为 MoE 处理（占位）
MOE_MODELS = set(MODELS.keys())
DENSE_MODELS: set[str] = set()

# ──────────────────── Wan 2.7 / Wan 2.2 / HH 1.0 模型配置 ────────────────────
# Wan 2.7: 使用 analyze_wan27.py（位于项目根目录），本轮仅扫 32B × T2I × 1024 +Refiner
WAN_MODELS: dict[str, dict] = {
    "Wan2.7-32B-T2I-1024": {
        "model": "32B",
        "task":  "t2i",
        "height": 1024,
        "width":  1024,
        "steps":  50,
        "refiner": True,
        # analyze_wan27.py 中 num_gpus = TP × SP × CFG∥，目前仅横扫 TP
        "tp_sizes": [4, 8],
    },
}

# Wan 2.2: 使用 tools.wan_breakdown.analyze（--json 结构化输出），黄金指标 frames/GPU/s
# 策略（参考 wan_breakdown/README.md 约定）：num_gpus 从 1 开始，OOM 时倍增
WAN22_MODELS: dict[str, dict] = {
    "Wan2.2-I2V-A14B-720p": {
        "model":        "Wan-AI/Wan2.2-I2V-A14B",
        "frames":       81,
        "height":       720,
        "width":        1280,
        "sample_steps": 40,
        "cfg_factor":   2,
    },
}

# Wan 2.2 GPU 数扫描（fsdp = num_gpus, sp = 1）
WAN22_NUM_GPUS: list[int] = [1, 2, 4, 8]

# HH 1.0 (Qwen-Video): 使用 tools.hh_breakdown.analyze
# 3 组 (SP, FSDP) 组合 × CFG on/off = 6 组；分辨率统一 480p (848x480)
# 注意：num_gpus = fsdp × sp × (2 if cfg_parallel)；SP=8/FSDP=8 组合折算 num_gpus=64
HH_MODELS: dict[str, dict] = {
    "HH1.0-Qwen-Video": {
        "model":   "Qwen/Qwen-Video",
        "frames":  361,
        "height":  480,
        "width":   848,
        "num_steps": 50,
    },
}

# (sp, fsdp) 组合；HH 约束：num_gpus = max(sp, fsdp) × (2 if cfg_parallel)
# 注：FSDP 与 SP 是正交并行策略，共享同一组 GPU，并非乘积
HH_SP_FSDP_COMBOS: list[tuple[int, int]] = [
    (8, 1),   # SP=8 / FSDP=1 → 8 卡（cfg=on 时 16）
    (1, 8),   # SP=1 / FSDP=8 → 8 卡（cfg=on 时 16）
    (8, 8),   # SP=8 / FSDP=8 → 8 卡（cfg=on 时 16）—双策略正交并用
]
HH_CFG_PARALLEL_OPTIONS: list[bool] = [False, True]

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
    # PPU 1.5 真武系列
    "ppu_m890p", "ppu_m890l", "ppu_m530",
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
    "ppu_m890p": "PPU M890P",
    "ppu_m890l": "PPU M890L",
    "ppu_m530": "PPU M530",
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
    # ──────────── DeepSeek-V4 系列（超大 MoE，需高显存卡）────────────
    "DeepSeek-V4-Flash": {
        "num_gpus_list": [8, 16],
        "isls":          [4096, 8192, 16384, 32768, 65536],
        "quants":        ["fp8", "nvfp4"],
        "batch_sizes":   [1, 4, 16, 64, 128, 256, 512, 768, 1024],
        "ep_mode":       "moe",
        "min_gpu_mem_gib": 48,
    },
    "DeepSeek-V4-Pro": {
        "num_gpus_list": [8, 16],
        "isls":          [4096, 8192, 16384, 32768, 65536],
        "quants":        ["fp8", "nvfp4"],
        "batch_sizes":   [1, 4, 16, 64, 128, 256, 512, 768, 1024],
        "ep_mode":       "moe",
        "min_gpu_mem_gib": 48,
    },
    # ──────────── Qwen3.6 家族 ────────────
    # Plus（原 397B）：大型 MoE
    "Qwen3.6-Plus": {
        "num_gpus_list": [8, 16],
        "isls":          [4096, 8192, 16384, 32768, 65536],
        "quants":        ["fp8", "nvfp4"],
        "batch_sizes":   [1, 4, 16, 64, 128, 256, 512, 768, 1024],
        "ep_mode":       "moe",
        "min_gpu_mem_gib": 48,
    },
    # Flash（原 35B A3B）：中小型 MoE，支持 4 卡起步
    "Qwen3.6-Flash": {
        "num_gpus_list": [4, 8],
        "isls":          [4096, 8192, 16384, 32768, 65536],
        "quants":        ["fp8", "nvfp4"],
        "batch_sizes":   [1, 4, 16, 64, 128, 256, 512, 768, 1024],
        "ep_mode":       "moe",
    },
    # max：顶级 MoE
    "Qwen3.6-Max": {
        "num_gpus_list": [8, 16],
        "isls":          [4096, 8192, 16384, 32768, 65536],
        "quants":        ["fp8", "nvfp4"],
        "batch_sizes":   [1, 4, 16, 64, 128, 256, 512, 768, 1024],
        "ep_mode":       "moe",
        "min_gpu_mem_gib": 48,
    },
    # ──────────── Kimi K2 系列（MoE）────────────
    "Kimi-K2.5": {
        "num_gpus_list": [8, 16],
        "isls":          [4096, 8192, 16384, 32768, 65536],
        "quants":        ["fp8", "nvfp4"],
        "batch_sizes":   [1, 4, 16, 64, 128, 256, 512, 768, 1024],
        "ep_mode":       "moe",
        "min_gpu_mem_gib": 48,
    },
    "Kimi-K2.6": {
        "num_gpus_list": [8, 16],
        "isls":          [4096, 8192, 16384, 32768, 65536],
        "quants":        ["fp8", "nvfp4"],
        "batch_sizes":   [1, 4, 16, 64, 128, 256, 512, 768, 1024],
        "ep_mode":       "moe",
        "min_gpu_mem_gib": 48,
    },
    # ──────────── MiniMax M2.7 ────────────
    "MiniMax-M2.7": {
        "num_gpus_list": [8, 16],
        "isls":          [4096, 8192, 16384, 32768, 65536],
        "quants":        ["fp8", "nvfp4"],
        "batch_sizes":   [1, 4, 16, 64, 128, 256, 512, 768, 1024],
        "ep_mode":       "moe",
        "min_gpu_mem_gib": 48,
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

    过滤规则（MoE / SGLang 非 DeepEP 路径约束）：
      当 tp>1 且 dp>1 同时成立时，operations.py MoEDispatch 会 assert 失败，
      详见 sdk/operations.py:750。因此只保留 tp==1 或 dp==1 的组合。
      （gb200/gb300 的大 EP 额外配置走 WideEP 分支，不经过该函数，不受影响）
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
            # 过滤 SGLang 非 DeepEP 不支持的 tp>1 且 dp>1 组合
            if tp > 1 and dp > 1:
                continue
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


# ──────────── Wan 2.7 / HH 命令构造器与解析器 ────────────
WAN27_SCRIPT = str(Path(__file__).resolve().parent.parent / "analyze_wan27.py")


def build_wan27_cmd(gpu: str, cfg: dict, report_path: str, json_path: str | None = None) -> list[str]:
    """构建 Wan 2.7 单 GPU 仿真命令。优先走 --json，同时兼容 stdout 解析。"""
    cmd = [
        sys.executable, WAN27_SCRIPT,
        "--model", str(cfg["model"]),
        "--task",  str(cfg["task"]),
        "--height", str(cfg["height"]),
        "--width",  str(cfg["width"]),
        "--steps",  str(cfg["steps"]),
        "--tp-size", str(cfg.get("tp_size", 4)),
        "--system", gpu,
        "--report", report_path,
    ]
    if cfg.get("refiner"):
        cmd.append("--refiner")
    if json_path:
        cmd.extend(["--json", json_path])
    return cmd


def parse_wan27_json(json_path: str) -> dict | None:
    """从 analyze_wan27.py --json 输出解析关键指标（优先使用）。"""
    try:
        with open(json_path) as f:
            data = json.load(f)
        if not data or not isinstance(data, list):
            return None
        entry = data[0]
        result = entry.get("result") or {}
        mem = entry.get("memory") or {}
        step_bd = result.get("step_breakdown_ms") or {}
        mllm_bd = result.get("mllm_op_breakdown_ms") or {}
        vae_enc = float(step_bd.get("vae_encode", 0) or 0)
        vae_dec = float(step_bd.get("vae_decode", 0) or 0)
        return {
            "oom": False,
            "total_ms":   float(result.get("total_ms", 0) or 0),
            "per_step_ms": float(result.get("per_step_ms", 0) or 0),
            "vit_ms":     float(step_bd.get("vit", 0) or 0),
            "mllm_ms":    float(step_bd.get("mllm", 0) or 0),
            "vae_ms":     vae_enc + vae_dec,
            "vae_enc_ms": vae_enc,
            "vae_dec_ms": vae_dec,
            "refiner_ms": float(step_bd.get("refiner", 0) or 0),
            "mllm_op_breakdown_ms": mllm_bd,
            "memory_total_gib":    float(mem.get("total_gib", 0) or 0),
            "memory_capacity_gib": float(mem.get("capacity_gib", 0) or 0),
            "images_per_gpu_per_s": float(result.get("images_per_gpu_per_s", 0) or 0),
        }
    except Exception:
        return None


def parse_wan27_stdout(stdout: str) -> dict | None:
    """从 analyze_wan27.py 的 stdout 解析关键指标。

    解析 print_single_result 输出：
      Total Latency: X.XX ms (Y.YY s)
      Component Breakdown:
        vit            :    X.XX ms ( p.p%)
        mllm           :    X.XX ms ( p.p%)
        vae_encode     :    X.XX ms ( p.p%)
        vae_decode     :    X.XX ms ( p.p%)
        refiner        :    X.XX ms ( p.p%)
    """
    if not stdout:
        return None
    total_ms = None
    comps: dict[str, float] = {}
    m = re.search(r'Total Latency:\s*([\d.]+)\s*ms', stdout)
    if m:
        total_ms = float(m.group(1))
    # Component breakdown：按行匹配
    for line in stdout.splitlines():
        cm = re.match(r'\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*:\s*([\d.]+)\s*ms\s*\(\s*[\d.]+%\s*\)', line)
        if cm:
            comps[cm.group(1)] = float(cm.group(2))
    if total_ms is None and not comps:
        return None
    # VAE 总和：encode + decode
    vae_enc = comps.get("vae_encode", 0.0)
    vae_dec = comps.get("vae_decode", 0.0)
    vae_ms = vae_enc + vae_dec
    return {
        "oom": False,
        "total_ms":   total_ms if total_ms is not None else sum(comps.values()),
        "vit_ms":     comps.get("vit", 0.0),
        "mllm_ms":    comps.get("mllm", 0.0),
        "vae_ms":     vae_ms,
        "vae_enc_ms": vae_enc,
        "vae_dec_ms": vae_dec,
        "refiner_ms": comps.get("refiner", 0.0),
    }


def build_wan22_cmd(gpu: str, cfg: dict, num_gpus: int, json_path: str, report_path: str) -> list[str]:
    """构建 Wan 2.2 仿真命令，走 tools.wan_breakdown.analyze，--json 直接写结构化结果。

    num_gpus 策略：fsdp = num_gpus, sp = 1（符合 wan_breakdown/README.md 约定）。
    """
    cmd = [
        sys.executable, "-m", "tools.wan_breakdown.analyze",
        "--system", gpu,
        "--model", str(cfg["model"]),
        "--frames",       str(cfg["frames"]),
        "--height",       str(cfg["height"]),
        "--width",        str(cfg["width"]),
        "--sample-steps", str(cfg["sample_steps"]),
        "--cfg-factor",   str(cfg["cfg_factor"]),
        "--num-gpus",     str(num_gpus),
        "--json",   json_path,
        "--report", report_path,
    ]
    return cmd


def parse_wan22_json(json_path: str) -> dict | None:
    """从 wan_breakdown 输出的 JSON 提取关键指标。黄金指标 frames/GPU/s。"""
    try:
        with open(json_path) as f:
            data = json.load(f)
        if not data or not isinstance(data, list):
            return None
        entry = data[0]
        result = entry.get("result") or {}
        mem = entry.get("memory") or {}
        if not result:
            return None
        step_bd  = result.get("step_breakdown_ms") or {}
        comm_bd  = result.get("comm_breakdown_ms") or {}
        return {
            "oom": False,
            "total_ms":    float(result.get("total_ms", 0) or 0),
            "per_step_ms": float(result.get("per_step_ms", 0) or 0),
            "step_total_ms": float(sum(step_bd.values())) if step_bd else 0.0,
            "comm_total_ms": float(sum(comm_bd.values())) if comm_bd else 0.0,
            "frames_per_gpu_per_s": float(result.get("frames_per_gpu_per_s", 0) or 0),
            "memory_total_gib":    float(mem.get("total_gib", 0) or 0),
            "memory_capacity_gib": float(mem.get("capacity_gib", 0) or 0),
        }
    except Exception:
        return None


def build_hh_cmd(gpu: str, cfg: dict, combo: dict, json_path: str) -> list[str]:
    """构建 HH (Qwen-Video) 仿真命令，--json 直接写结构化结果。

    combo 字段：sp, fsdp, cfg_parallel, num_gpus
    """
    cmd = [
        sys.executable, "-m", "tools.hh_breakdown.analyze",
        "--system", gpu,
        "--model", str(cfg["model"]),
        "--frames", str(cfg["frames"]),
        "--height", str(cfg["height"]),
        "--width",  str(cfg["width"]),
        "--num-steps", str(cfg["num_steps"]),
        "--num-gpus", str(combo["num_gpus"]),
        "--fsdp", str(combo["fsdp"]),
        "--sp",   str(combo["sp"]),
        "--json", json_path,
    ]
    if combo.get("cfg_parallel"):
        cmd.append("--cfg-parallel")
    return cmd


def parse_hh_json(json_path: str) -> dict | None:
    """从 hh_breakdown 输出的 JSON 提取关键指标。黄金指标 videos/GPU/s。"""
    try:
        with open(json_path) as f:
            data = json.load(f)
        if not data or not isinstance(data, list):
            return None
        entry = data[0]
        result = entry.get("result") or {}
        mem = entry.get("memory") or {}
        if not result:
            return None
        step_bd = result.get("step_breakdown_ms") or {}
        comm_bd = result.get("comm_breakdown_ms") or {}
        const_bd = result.get("constants_ms") or {}
        dit_bd = result.get("dit_op_breakdown_ms") or {}
        # DiT = step_breakdown_ms 全和 × steps × cfg_factor
        steps = int(result.get("num_inference_steps", 0) or entry.get("config", {}).get("num_steps", 0) or 0)
        cfg_factor = float(result.get("cfg_factor", 0) or 0)
        dit_ms = sum(step_bd.values()) * steps * cfg_factor if (steps and cfg_factor) else 0.0
        comm_ms = sum(comm_bd.values()) * steps * cfg_factor if (steps and cfg_factor) else 0.0
        vae_enc_ms = float(const_bd.get("vae_encode", 0) or 0)
        vae_dec_ms = float(const_bd.get("vae_decode", 0) or 0)
        return {
            "oom": False,
            "total_ms":    float(result.get("total_ms", 0) or 0),
            "dit_ms":      dit_ms,
            "vae_enc_ms":  vae_enc_ms,
            "vae_dec_ms":  vae_dec_ms,
            "comm_ms":     comm_ms,
            "videos_per_gpu_per_s": float(result.get("videos_per_gpu_per_s", 0) or 0),
            "per_step_ms": float(result.get("per_step_ms", 0) or 0),
            "total_seq_len": int(result.get("total_sequence_length", 0) or 0),
            "dit_op_breakdown_ms": dit_bd,
            "memory_total_gib":    float(mem.get("total_gib", 0) or 0),
            "memory_capacity_gib": float(mem.get("capacity_gib", 0) or 0),
        }
    except Exception:
        return None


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


def run_single_raw(cmd, timeout=120):
    """运行子进程并返回原始 (returncode, stdout, stderr)，不解析 JSON。

    用于 Wan 2.7 / HH 的 stdout/JSON 自定义解析场景。
    """
    try:
        result = subprocess.run(
            cmd, capture_output=True, text=True, timeout=timeout,
            cwd=PROJECT_ROOT,
        )
        return result.returncode, (result.stdout or ""), (result.stderr or "")
    except subprocess.TimeoutExpired:
        return -1, "", "timeout"
    except Exception as exc:
        return -1, "", f"exception: {str(exc)[:200]}"


def run_wan_task(task: dict, tmp_dir: str, idx: int, timeout: int = 600) -> tuple[dict, str]:
    """执行 Wan 2.7 单任务，返回 (metrics_dict, error_or_empty)。优先走 --json 解析。"""
    report_path = os.path.join(tmp_dir, f"wan_{idx}.md")
    json_path   = os.path.join(tmp_dir, f"wan_{idx}.json")
    cmd = build_wan27_cmd(task["gpu"], task["wan_cfg"], report_path, json_path=json_path)
    rc, out, err = run_single_raw(cmd, timeout=timeout)
    if os.path.exists(report_path):
        try:
            os.remove(report_path)
        except Exception:
            pass
    if rc != 0:
        if os.path.exists(json_path):
            try:
                os.remove(json_path)
            except Exception:
                pass
        blob = (err or "")[:300]
        if "OOM" in blob or "oom" in blob.lower():
            return {"oom": True}, ""
        return {"error_msg": blob or "wan_nonzero_exit"}, blob
    # 优先 JSON，失败回退 stdout
    parsed = parse_wan27_json(json_path)
    if os.path.exists(json_path):
        try:
            os.remove(json_path)
        except Exception:
            pass
    if parsed is None:
        parsed = parse_wan27_stdout(out)
    if parsed is None:
        return {"error_msg": "wan_parse_fail"}, "wan_parse_fail"
    return parsed, ""


def run_hh_task(task: dict, tmp_dir: str, idx: int, timeout: int = 600) -> tuple[dict, str]:
    """执行 HH (Qwen-Video) 单任务，返回 (metrics_dict, error_or_empty)。"""
    json_path = os.path.join(tmp_dir, f"hh_{idx}.json")
    cmd = build_hh_cmd(task["gpu"], task["hh_cfg"], task["hh_combo"], json_path)
    rc, out, err = run_single_raw(cmd, timeout=timeout)
    if rc != 0:
        if os.path.exists(json_path):
            try:
                os.remove(json_path)
            except Exception:
                pass
        blob = (err or "")[:300]
        if "OOM" in blob or "oom" in blob.lower():
            return {"oom": True}, ""
        return {"error_msg": blob or "hh_nonzero_exit"}, blob
    parsed = parse_hh_json(json_path)
    if os.path.exists(json_path):
        try:
            os.remove(json_path)
        except Exception:
            pass
    if parsed is None:
        return {"error_msg": "hh_parse_fail"}, "hh_parse_fail"
    return parsed, ""


def run_wan22_task(task: dict, tmp_dir: str, idx: int, timeout: int = 600) -> tuple[dict, str]:
    """执行 Wan 2.2 单任务，返回 (metrics_dict, error_or_empty)。"""
    json_path   = os.path.join(tmp_dir, f"wan22_{idx}.json")
    report_path = os.path.join(tmp_dir, f"wan22_{idx}.md")
    cmd = build_wan22_cmd(task["gpu"], task["wan22_cfg"], task["total_gpus"], json_path, report_path)
    rc, out, err = run_single_raw(cmd, timeout=timeout)
    # 清理辅助报告文件
    if os.path.exists(report_path):
        try:
            os.remove(report_path)
        except Exception:
            pass
    if rc != 0:
        if os.path.exists(json_path):
            try:
                os.remove(json_path)
            except Exception:
                pass
        blob = (err or "")[:300]
        if "OOM" in blob or "oom" in blob.lower():
            return {"oom": True}, ""
        return {"error_msg": blob or "wan22_nonzero_exit"}, blob
    parsed = parse_wan22_json(json_path)
    if os.path.exists(json_path):
        try:
            os.remove(json_path)
        except Exception:
            pass
    if parsed is None:
        return {"error_msg": "wan22_parse_fail"}, "wan22_parse_fail"
    return parsed, ""


def generate_sweep_tasks(args):
    """生成所有待扫描的任务列表，按 family 分段。

    family:
      - llm  : 原有 decode/prefill 逻辑（本脚本默认不开，MODELS 为空）
      - wan  : Wan 2.7 单配置 × GPU。无 quant/BS/ISL/TP 维度
      - wan22: Wan 2.2 × num_gpus 扫描 × GPU。无 quant/BS/ISL 维度
      - hh   : HH (Qwen-Video) × (SP, FSDP) × CFG × GPU。无 quant/BS/ISL 维度

    --isl / --batch-size / --quant / --num-gpus 仅对 family=llm 有效。
    卡数限制（仅 llm/wan）：除 GB200/GB300 外，其他 GPU 不高于 8 卡。
    """
    families = args.family if args.family else ["wan", "wan22", "hh"]
    if isinstance(families, str):
        families = [families]
    family_set = set(families)
    if "all" in family_set:
        family_set = {"wan", "wan22", "hh"}

    phases = []
    if args.phase in ("all", "decode"):
        phases.append("decode")
    if args.phase in ("all", "prefill"):
        phases.append("prefill")

    gpus = args.gpu if args.gpu else ALL_GPUS
    model_filter = set(args.model) if args.model else None

    tasks: list[dict] = []

    # ──────────── family=llm ────────────
    if "llm" in family_set:
        llm_filter = model_filter if model_filter else set(MODELS.keys())
        for phase in phases:
            for model_name, model_path in MODELS.items():
                if model_name not in llm_filter:
                    continue
                space = get_model_sweep_space(model_name)

                # CLI 覆盖
                num_gpus_list = args.num_gpus if args.num_gpus else space["num_gpus_list"]
                if args.isl:
                    isls_osls = [(isl, osl) for isl, osl in ISL_OSL_COMBINATIONS if isl in args.isl]
                else:
                    model_isls = space["isls"]
                    isls_osls = [(isl, osl) for isl, osl in ISL_OSL_COMBINATIONS if isl in model_isls]
                if not isls_osls:
                    isls_osls = list(ISL_OSL_COMBINATIONS)

                bss     = args.batch_size if args.batch_size else space["batch_sizes"]
                quants  = args.quant      if args.quant      else space["quants"]
                ep_mode = space["ep_mode"]

                par_configs = []
                for n in num_gpus_list:
                    par_configs.extend(generate_parallel_configs(n, ep_mode))

                for par_cfg in par_configs:
                    for gpu in gpus:
                        num_gpus = par_cfg["tp"] * par_cfg["dp"]
                        if gpu not in ("gb200", "gb300") and num_gpus > 8:
                            continue
                        for quant in quants:
                            if not is_quant_supported(gpu, quant):
                                continue
                            for isl, osl in isls_osls:
                                for bs in bss:
                                    tasks.append({
                                        "family": "llm",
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
                                        "osl": osl,
                                        "batch_size": bs,
                                    })

                # ── GPU 专属额外并行配置（仅 MoE，对 gb200/gb300 追加大 EP）──
                for gpu in gpus:
                    extra_cfgs = get_gpu_extra_parallel(gpu, ep_mode)
                    if not extra_cfgs or gpu not in ("gb200", "gb300"):
                        continue
                    for par_cfg in extra_cfgs:
                        for quant in quants:
                            if not is_quant_supported(gpu, quant):
                                continue
                            for isl, osl in isls_osls:
                                for bs in bss:
                                    tasks.append({
                                        "family": "llm",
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
                                        "osl": osl,
                                        "batch_size": bs,
                                    })

    # ──────────── family=wan ────────────
    if "wan" in family_set:
        wan_filter = model_filter if model_filter else set(WAN_MODELS.keys())
        for model_name, cfg in WAN_MODELS.items():
            if model_name not in wan_filter:
                continue
            # 支持 tp_sizes 列表 或 单一 tp_size（向后兼容）
            tp_size_list = cfg.get("tp_sizes") or [cfg.get("tp_size", 4)]
            for tp_size in tp_size_list:
                tp_size = int(tp_size)
                # 每个 TP 使用独立 cfg 副本（传递给 build_wan27_cmd）
                sub_cfg = {**cfg, "tp_size": tp_size}
                for gpu in gpus:
                    # Wan 单节点 GPU（仿真），卡数限制 TP<=8
                    if tp_size > 8 and gpu not in ("gb200", "gb300"):
                        continue
                    tasks.append({
                        "family": "wan",
                        "phase": "wan",  # 统一名称
                        "model_name": model_name,
                        "model_path": f"Wan2.7-{cfg['model']}",
                        "gpu": gpu,
                        "wan_cfg": sub_cfg,
                        "total_gpus": tp_size,
                        # 副信息（输出用）
                        "task": cfg["task"],
                        "resolution": f"{cfg['width']}x{cfg['height']}",
                        "steps": cfg["steps"],
                        "refiner": bool(cfg.get("refiner")),
                        "tp_size": tp_size,
                        # 与 LLM 公用的占位字段
                        "quant": "float16",
                        "tp": tp_size, "dp": 1, "ep": 1,
                        "par_label": f"wan_tp{tp_size}",
                        "isl": 0, "osl": 0, "batch_size": 1,
                    })

    # ──────────── family=wan22 ────────────
    if "wan22" in family_set:
        wan22_filter = model_filter if model_filter else set(WAN22_MODELS.keys())
        for model_name, cfg in WAN22_MODELS.items():
            if model_name not in wan22_filter:
                continue
            for num_gpus in WAN22_NUM_GPUS:
                # Wan 2.2 单节点仿真，卡数限制：GB200/GB300 允许 > 8，其他 <= 8
                for gpu in gpus:
                    if num_gpus > 8 and gpu not in ("gb200", "gb300"):
                        continue
                    tasks.append({
                        "family": "wan22",
                        "phase": "wan22",
                        "model_name": model_name,
                        "model_path": cfg["model"],
                        "gpu": gpu,
                        "wan22_cfg": cfg,
                        "total_gpus": num_gpus,
                        # 副信息（输出用）
                        "frames":      cfg["frames"],
                        "resolution":  f"{cfg['width']}x{cfg['height']}",
                        "sample_steps": cfg["sample_steps"],
                        "cfg_factor":   cfg["cfg_factor"],
                        "sp":   1,
                        "fsdp": num_gpus,
                        # 与 LLM 公用的占位字段
                        "quant": "float16",
                        "tp": 1, "dp": 1, "ep": 1,
                        "par_label": f"wan22_g{num_gpus}_fsdp{num_gpus}",
                        "isl": 0, "osl": 0, "batch_size": 1,
                    })

    # ──────────── family=hh ────────────
    if "hh" in family_set:
        hh_filter = model_filter if model_filter else set(HH_MODELS.keys())
        for model_name, cfg in HH_MODELS.items():
            if model_name not in hh_filter:
                continue
            for sp, fsdp in HH_SP_FSDP_COMBOS:
                for cfg_parallel in HH_CFG_PARALLEL_OPTIONS:
                    # HH 约束：FSDP 与 SP 正交并行，num_gpus = max(fsdp, sp)
                    # cfg_parallel 开启时再翻倍
                    num_gpus = max(sp, fsdp) * (2 if cfg_parallel else 1)
                    combo = {
                        "sp": sp,
                        "fsdp": fsdp,
                        "cfg_parallel": cfg_parallel,
                        "num_gpus": num_gpus,
                    }
                    for gpu in gpus:
                        tasks.append({
                            "family": "hh",
                            "phase": "hh",
                            "model_name": model_name,
                            "model_path": cfg["model"],
                            "gpu": gpu,
                            "hh_cfg": cfg,
                            "hh_combo": combo,
                            "total_gpus": num_gpus,
                            # 副信息
                            "resolution": f"{cfg['width']}x{cfg['height']}",
                            "frames": cfg["frames"],
                            "steps": cfg["num_steps"],
                            "sp": sp, "fsdp": fsdp, "cfg_parallel": cfg_parallel,
                            # 与 LLM 公用的占位字段
                            "quant": "float16",
                            "tp": 1, "dp": 1, "ep": 1,
                            "par_label": f"sp{sp}fsdp{fsdp}{'_cfg' if cfg_parallel else ''}",
                            "isl": 0, "osl": 0, "batch_size": 1,
                        })

    return tasks


def task_key(task: dict) -> str:
    """生成任务的唯一键（family 前缀防止与旧缓存冲突）"""
    fam = task.get("family", "llm")
    return (
        f"{fam}|{task['phase']}|{task['model_name']}|{task['gpu']}|"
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

# ─────────── Wan 2.7 / HH 1.0 专用表头 ───────────
# 黄金指标不同于 LLM：
# - Wan 2.7：Total Latency / 组件拆解（ViT / MLLM / VAE / Refiner）
# - HH 1.0 ：videos_per_gpu_per_s / DiT / VAE / Comm
WAN_HEADERS = [
    "Family", "Model", "GPU", "Task", "Resolution", "Steps", "Refiner",
    "TP Size", "Num GPUs",
    "Total Latency (ms)", "ViT (ms)", "MLLM (ms)", "VAE (ms)", "Refiner (ms)",
    "images/GPU/s",  # Wan 2.7 产出为 T2I 图像，与 video frame 不混用
    "time_breakdown",  # JSON: 各组件延迟拆解
    "OOM", "Simulation Success", "Fail Reason",
]

HH_HEADERS = [
    "Family", "Model", "GPU", "Resolution", "Frames", "Steps",
    "SP", "FSDP", "CFG Parallel", "Num GPUs",
    "Total Latency (ms)", "DiT (ms)", "VAE Encode (ms)", "VAE Decode (ms)", "Comm (ms)",
    "Per-Step (ms)", "Total Seq Len", "videos/GPU/s", "frames/GPU/s",
    "time_breakdown",  # JSON: 各阶段延迟拆解
    "OOM", "Simulation Success", "Fail Reason",
]

# Wan 2.2 专用表头（黄金指标 frames/GPU/s）
WAN22_HEADERS = [
    "Family", "Model", "GPU", "Frames", "Resolution", "Sample Steps", "CFG Factor",
    "SP", "FSDP", "Num GPUs",
    "Total Latency (ms)", "Per-Step (ms)",
    "Step Sum (ms)", "Comm Sum (ms)",
    "frames/GPU/s",
    "OOM", "Simulation Success", "Fail Reason",
]

# ─────── 统一合并表头（对齐 SQL 结构） ───────
# 统一语义：
#   - frames_per_gpu_per_s：Wan27 = images/GPU/s（单帧），Wan22 = 原值，HH = videos × frames
#   - cfg_parallel 固定 1.0（不计算开销，只记录 flag）
#   - Wan27 frames = 1（当成单帧视频处理）
UNIFIED_HEADERS = [
    "family", "model", "gpu", "resolution", "frames", "steps",
    "sp", "fsdp", "tp", "cfg_parallel", "num_gpus",
    "total_ms", "per_step_ms", "frames_per_gpu_per_s",
    "memory_total_gib", "memory_capacity_gib",
    "time_breakdown",
    "oom", "simulation_success", "fail_reason",
]


def _pct(x: float, total: float) -> float:
    try:
        return round(float(x) / float(total) * 100.0, 2) if float(total) > 0 else 0.0
    except (TypeError, ValueError, ZeroDivisionError):
        return 0.0


def _unified_row_values(r: dict) -> list:
    """构造统一合并行（对齐 SQL 结构）。

    按 family 分发字段映射：
      - Wan27 frames=1，cfg_parallel=1.0，frames_per_gpu_per_s = images/GPU/s
      - Wan22 frames_per_gpu_per_s 用原值
      - HH    frames_per_gpu_per_s = videos × frames；cfg_parallel=1.0（不计开销）
    """
    success, reason = _simulation_status_nonllm(r)
    family = r.get("family", "")
    total_ms = float(r.get("total_ms", 0) or 0)
    num_gpus = float(r.get("total_gpus", 0) or 0)
    mem_total = float(r.get("memory_total_gib", 0) or 0)
    mem_cap   = float(r.get("memory_capacity_gib", 0) or 0)

    if family == "wan":
        # Wan 2.7 T2I：当单帧视频
        frames = 1
        steps = r.get("steps", "")
        sp, fsdp = 1, 1
        tp = r.get("tp_size", "")
        per_step_ms = round(float(r.get("per_step_ms", 0) or 0), 4)
        fps_gpu = (1000.0 / total_ms / num_gpus) if (total_ms > 0 and num_gpus > 0) else 0.0
        # time_breakdown（与 _wan_row_values 一致，含 MLLM 算子分解）
        vit = float(r.get("vit_ms", 0) or 0)
        mllm = float(r.get("mllm_ms", 0) or 0)
        vae_enc = float(r.get("vae_enc_ms", 0) or 0)
        vae_dec = float(r.get("vae_dec_ms", 0) or 0)
        vae_total = float(r.get("vae_ms", 0) or 0) or (vae_enc + vae_dec)
        refiner = float(r.get("refiner_ms", 0) or 0)
        mllm_bd = r.get("mllm_op_breakdown_ms") or {}
        mllm_ops_json = {
            k: {"ms": round(float(v), 3), "pct": _pct(float(v), total_ms)}
            for k, v in mllm_bd.items() if float(v or 0) > 0
        }
        tb = {
            "total_ms": round(total_ms, 3),
            "vit":     {"ms": round(vit, 3),     "pct": _pct(vit, total_ms)},
            "mllm":    {"ms": round(mllm, 3),    "pct": _pct(mllm, total_ms),
                        "ops": mllm_ops_json},
            "vae":     {"ms": round(vae_total, 3), "pct": _pct(vae_total, total_ms),
                        "encode_ms": round(vae_enc, 3), "decode_ms": round(vae_dec, 3)},
            "refiner": {"ms": round(refiner, 3), "pct": _pct(refiner, total_ms)},
        }

    elif family == "wan22":
        frames = r.get("frames", "")
        steps = r.get("sample_steps", "")
        sp = r.get("sp", 1) or 1
        fsdp = r.get("fsdp", "")
        tp = 1
        per_step_ms = r.get("per_step_ms", "")
        fps_gpu = float(r.get("frames_per_gpu_per_s", 0) or 0)
        step_sum = float(r.get("step_total_ms", 0) or 0)
        comm_sum = float(r.get("comm_total_ms", 0) or 0)
        tb = {
            "total_ms": round(total_ms, 3),
            "per_step_ms": round(float(per_step_ms or 0), 3),
            "step_sum": {"ms": round(step_sum, 3), "pct": _pct(step_sum, total_ms)},
            "comm":     {"ms": round(comm_sum, 3), "pct": _pct(comm_sum, total_ms)},
        }

    elif family == "hh":
        frames = r.get("frames", "")
        steps = r.get("steps", "")
        sp = r.get("sp", "")
        fsdp = r.get("fsdp", "")
        tp = 1
        per_step_ms = r.get("per_step_ms", "")
        videos_gpu = float(r.get("videos_per_gpu_per_s", 0) or 0)
        fps_gpu = videos_gpu * float(frames or 0)
        dit = float(r.get("dit_ms", 0) or 0)
        vae_enc = float(r.get("vae_enc_ms", 0) or 0)
        vae_dec = float(r.get("vae_dec_ms", 0) or 0)
        comm = float(r.get("comm_ms", 0) or 0)
        dit_bd = r.get("dit_op_breakdown_ms") or {}
        dit_ops_json = {
            k: {"ms": round(float(v), 3), "pct": _pct(float(v), total_ms)}
            for k, v in dit_bd.items() if float(v or 0) > 0
        }
        tb = {
            "total_ms": round(total_ms, 3),
            "per_step_ms": round(float(per_step_ms or 0), 3),
            "dit":  {"ms": round(dit, 3),     "pct": _pct(dit, total_ms),
                     "ops": dit_ops_json},
            "vae":  {"ms": round(vae_enc + vae_dec, 3), "pct": _pct(vae_enc + vae_dec, total_ms),
                     "encode_ms": round(vae_enc, 3), "decode_ms": round(vae_dec, 3)},
            "comm": {"ms": round(comm, 3),    "pct": _pct(comm, total_ms)},
        }
    else:
        frames = ""
        steps = ""
        sp = fsdp = tp = ""
        per_step_ms = ""
        fps_gpu = 0.0
        tb = {"total_ms": round(total_ms, 3)}

    tb_json = json.dumps(tb, ensure_ascii=False, separators=(",", ":"))

    return [
        family,
        r.get("model_name", ""),
        display_gpu(r.get("gpu", "")),
        r.get("resolution", ""),
        frames,
        steps,
        sp,
        fsdp,
        tp,
        1.0,  # cfg_parallel 固定 1.0（Q4 C）
        r.get("total_gpus", ""),
        round(total_ms, 3) if total_ms else "",
        per_step_ms,
        round(fps_gpu, 6),
        round(mem_total, 3),
        round(mem_cap, 3),
        tb_json,
        "YES" if r.get("oom") else "NO",
        success, reason,
    ]


def _wan_row_values(r: dict) -> list:
    success, reason = _simulation_status_nonllm(r)
    # images/GPU/s = 1000 / total_ms / num_gpus（Wan 2.7 T2I 一次推理 = 1 张图）
    total_ms = r.get("total_ms", 0) or 0
    num_gpus = r.get("total_gpus", 0) or 0
    try:
        total_ms_f = float(total_ms)
        num_gpus_f = float(num_gpus)
        images_per_gpu_s = (1000.0 / total_ms_f / num_gpus_f) if (total_ms_f > 0 and num_gpus_f > 0) else 0.0
    except (TypeError, ValueError):
        total_ms_f = 0.0
        images_per_gpu_s = 0.0
    # time_breakdown: JSON 格式的拆解，含 MLLM 算子分解
    vit = float(r.get("vit_ms", 0) or 0)
    mllm = float(r.get("mllm_ms", 0) or 0)
    vae_enc = float(r.get("vae_enc_ms", 0) or 0)
    vae_dec = float(r.get("vae_dec_ms", 0) or 0)
    vae_total = float(r.get("vae_ms", 0) or 0) or (vae_enc + vae_dec)
    refiner = float(r.get("refiner_ms", 0) or 0)
    mllm_bd = r.get("mllm_op_breakdown_ms") or {}
    mllm_ops_json = {
        k: {"ms": round(float(v), 3), "pct": _pct(float(v), total_ms_f)}
        for k, v in mllm_bd.items() if float(v or 0) > 0
    }
    tb = {
        "total_ms": round(total_ms_f, 3),
        "vit":     {"ms": round(vit, 3),     "pct": _pct(vit, total_ms_f)},
        "mllm":    {"ms": round(mllm, 3),    "pct": _pct(mllm, total_ms_f),
                    "ops": mllm_ops_json},
        "vae":     {"ms": round(vae_total, 3), "pct": _pct(vae_total, total_ms_f),
                    "encode_ms": round(vae_enc, 3), "decode_ms": round(vae_dec, 3)},
        "refiner": {"ms": round(refiner, 3), "pct": _pct(refiner, total_ms_f)},
    }
    tb_json = json.dumps(tb, ensure_ascii=False, separators=(",", ":"))
    return [
        "wan", r.get("model_name", ""), display_gpu(r.get("gpu", "")),
        r.get("task", ""), r.get("resolution", ""),
        r.get("steps", ""),
        "YES" if r.get("refiner") else "NO",
        r.get("tp_size", ""),
        r.get("total_gpus", ""),
        r.get("total_ms", ""),
        r.get("vit_ms", ""),
        r.get("mllm_ms", ""),
        r.get("vae_ms", ""),
        r.get("refiner_ms", ""),
        round(images_per_gpu_s, 6),
        tb_json,
        "YES" if r.get("oom") else "NO",
        success, reason,
    ]


def _wan22_row_values(r: dict) -> list:
    success, reason = _simulation_status_nonllm(r)
    return [
        "wan22", r.get("model_name", ""), display_gpu(r.get("gpu", "")),
        r.get("frames", ""), r.get("resolution", ""),
        r.get("sample_steps", ""), r.get("cfg_factor", ""),
        r.get("sp", ""), r.get("fsdp", ""),
        r.get("total_gpus", ""),
        r.get("total_ms", ""),
        r.get("per_step_ms", ""),
        r.get("step_total_ms", ""),
        r.get("comm_total_ms", ""),
        r.get("frames_per_gpu_per_s", ""),
        "YES" if r.get("oom") else "NO",
        success, reason,
    ]


def _hh_row_values(r: dict) -> list:
    success, reason = _simulation_status_nonllm(r)
    # frames/GPU/s = videos/GPU/s × frames（视频帧数级吃同类指标统一对比 Wan 2.2）
    videos_per_gpu_s = r.get("videos_per_gpu_per_s", 0) or 0
    frames = r.get("frames", 0) or 0
    try:
        frames_per_gpu_s = float(videos_per_gpu_s) * float(frames)
    except (TypeError, ValueError):
        frames_per_gpu_s = 0.0
    # time_breakdown: JSON 格式的拆解，含 DiT 算子分解
    total_ms = float(r.get("total_ms", 0) or 0)
    dit = float(r.get("dit_ms", 0) or 0)
    vae_enc = float(r.get("vae_enc_ms", 0) or 0)
    vae_dec = float(r.get("vae_dec_ms", 0) or 0)
    comm = float(r.get("comm_ms", 0) or 0)
    per_step = float(r.get("per_step_ms", 0) or 0)
    dit_bd = r.get("dit_op_breakdown_ms") or {}
    dit_ops_json = {
        k: {"ms": round(float(v), 3), "pct": _pct(float(v), total_ms)}
        for k, v in dit_bd.items() if float(v or 0) > 0
    }
    tb = {
        "total_ms": round(total_ms, 3),
        "per_step_ms": round(per_step, 3),
        "dit":  {"ms": round(dit, 3),     "pct": _pct(dit, total_ms),
                 "ops": dit_ops_json},
        "vae":  {"ms": round(vae_enc + vae_dec, 3), "pct": _pct(vae_enc + vae_dec, total_ms),
                 "encode_ms": round(vae_enc, 3), "decode_ms": round(vae_dec, 3)},
        "comm": {"ms": round(comm, 3),    "pct": _pct(comm, total_ms)},
    }
    tb_json = json.dumps(tb, ensure_ascii=False, separators=(",", ":"))
    return [
        "hh", r.get("model_name", ""), display_gpu(r.get("gpu", "")),
        r.get("resolution", ""),
        r.get("frames", ""),
        r.get("steps", ""),
        r.get("sp", ""), r.get("fsdp", ""),
        "YES" if r.get("cfg_parallel") else "NO",
        r.get("total_gpus", ""),
        r.get("total_ms", ""),
        r.get("dit_ms", ""),
        r.get("vae_enc_ms", ""),
        r.get("vae_dec_ms", ""),
        r.get("comm_ms", ""),
        r.get("per_step_ms", ""),
        r.get("total_seq_len", ""),
        r.get("videos_per_gpu_per_s", ""),
        round(frames_per_gpu_s, 6),
        tb_json,
        "YES" if r.get("oom") else "NO",
        success, reason,
    ]


def _simulation_status_nonllm(r: dict) -> tuple[str, str]:
    """Wan / HH 的成功判定：非 OOM / 非 error 且 total_ms > 0。"""
    if r.get("error"):
        msg = r.get("error_msg", "runtime_error") or ""
        if "timeout" in msg:
            return "NO", "timeout"
        return "NO", msg[:60]
    if r.get("oom"):
        return "NO", "oom"
    total_ms = r.get("total_ms", 0)
    try:
        if float(total_ms or 0) <= 0:
            return "NO", "zero_latency"
    except (TypeError, ValueError):
        return "NO", "parse_error"
    return "YES", ""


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

    # 按 family 拆分
    llm_results   = [r for r in results if r.get("family", "llm") == "llm"]
    wan_results   = [r for r in results if r.get("family") == "wan"]
    wan22_results = [r for r in results if r.get("family") == "wan22"]
    hh_results    = [r for r in results if r.get("family") == "hh"]
    nonllm_results = wan_results + wan22_results + hh_results

    # Sheet All: 统一合并（对齐 SQL 结构，第一个 Sheet，仅非 LLM 三家族）
    if nonllm_results:
        ws_unified = wb.active
        ws_unified.title = "All"
        ws_unified.append(UNIFIED_HEADERS)
        for col_idx, h in enumerate(UNIFIED_HEADERS, 1):
            ws_unified.column_dimensions[openpyxl.utils.get_column_letter(col_idx)].width = max(len(h) + 2, 12)
        tb_col_letter = openpyxl.utils.get_column_letter(UNIFIED_HEADERS.index("time_breakdown") + 1)
        ws_unified.column_dimensions[tb_col_letter].width = 120
        for r in nonllm_results:
            ws_unified.append(_unified_row_values(r))
        # LLM 全量作为后续 Sheet
        ws_all = wb.create_sheet("LLM All Results")
    else:
        ws_all = wb.active
        ws_all.title = "LLM All Results"
    ws_all.append(ALL_HEADERS)
    for col_idx, h in enumerate(ALL_HEADERS, 1):
        ws_all.column_dimensions[openpyxl.utils.get_column_letter(col_idx)].width = max(len(h) + 2, 12)
    ws_all.column_dimensions['X'].width = 80  # time_breakdown
    ws_all.column_dimensions['Y'].width = 80  # flops_breakdown
    for r in llm_results:
        ws_all.append(_row_values(r))

    # Sheet 2/3: Decode / Prefill 汇总
    for phase_name in ("decode", "prefill"):
        ws = wb.create_sheet(f"{phase_name.capitalize()} Summary")
        _write_phase_summary(ws, [r for r in llm_results if r.get("phase") == phase_name])

    # Sheet 4+: LLM 按模型分页
    for model_name in MODELS:
        model_results = [r for r in llm_results if r.get("model_name") == model_name]
        if not model_results:
            continue
        ws_m = wb.create_sheet(model_name[:31])
        ws_m.append(ALL_HEADERS)
        ws_m.column_dimensions['X'].width = 80
        ws_m.column_dimensions['Y'].width = 80
        for r in model_results:
            ws_m.append(_row_values(r))

    # Sheet Wan: 专用表头
    if wan_results:
        ws_w = wb.create_sheet("Wan 2.7")
        ws_w.append(WAN_HEADERS)
        for col_idx, h in enumerate(WAN_HEADERS, 1):
            ws_w.column_dimensions[openpyxl.utils.get_column_letter(col_idx)].width = max(len(h) + 2, 12)
        for r in wan_results:
            ws_w.append(_wan_row_values(r))

    # Sheet Wan 2.2: 专用表头
    if wan22_results:
        ws_w22 = wb.create_sheet("Wan 2.2")
        ws_w22.append(WAN22_HEADERS)
        for col_idx, h in enumerate(WAN22_HEADERS, 1):
            ws_w22.column_dimensions[openpyxl.utils.get_column_letter(col_idx)].width = max(len(h) + 2, 12)
        for r in wan22_results:
            ws_w22.append(_wan22_row_values(r))

    # Sheet HH: 专用表头
    if hh_results:
        ws_h = wb.create_sheet("HH 1.0")
        ws_h.append(HH_HEADERS)
        for col_idx, h in enumerate(HH_HEADERS, 1):
            ws_h.column_dimensions[openpyxl.utils.get_column_letter(col_idx)].width = max(len(h) + 2, 12)
        for r in hh_results:
            ws_h.append(_hh_row_values(r))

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
                        help="运行阶段 (默认 all，仅对 family=llm 生效)")
    parser.add_argument("--family", nargs="+",
                        choices=["llm", "wan", "wan22", "hh", "all"], default=None,
                        help="仿真家族：llm / wan / wan22 / hh / all（默认 wan+wan22+hh）")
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
    # 输出路径默认值：本脚本专属路径，避免与其他 batch 脚本缓存互相覆盖
    if not args.output:
        args.output = ("results/wan_hh_flops.xlsx"
                       if args.flops_mode
                       else "results/wan_hh.xlsx")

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
    print(f"  Family:{sorted(set(t.get('family','llm') for t in tasks))}")
    print(f"  DB模式: {args.db_mode.upper()} (prefill 和 decode 统一, 仅 family=llm)")
    print(f"  模型:  {sorted(set(t['model_name'] for t in tasks))} ({len(set(t['model_name'] for t in tasks))}个)")
    print(f"  GPU:   {len(set(t['gpu'] for t in tasks))} 种")
    print(f"  量化:  {sorted(set(t['quant'] for t in tasks))}")
    # ISL/OSL/BS 仅对 llm 家族有意义
    llm_tasks = [t for t in tasks if t.get('family', 'llm') == 'llm']
    if llm_tasks:
        print(f"  ISL/OSL 组合: {sorted(set((t['isl'], t.get('osl', 0)) for t in llm_tasks))}")
        print(f"  BS:    {sorted(set(t['batch_size'] for t in llm_tasks))}")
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
            fam = task.get("family", "llm")
            if fam == "wan":
                cmd = build_wan27_cmd(task["gpu"], task["wan_cfg"], "/tmp/wan_report.md")
            elif fam == "wan22":
                cmd = build_wan22_cmd(task["gpu"], task["wan22_cfg"], task["total_gpus"],
                                      "/tmp/wan22.json", "/tmp/wan22.md")
            elif fam == "hh":
                cmd = build_hh_cmd(task["gpu"], task["hh_cfg"], task["hh_combo"], "/tmp/hh.json")
            else:
                builder = build_decode_cmd if task["phase"] == "decode" else build_prefill_cmd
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
            print(f"  [{i+1}][{fam}] {' '.join(cmd)}")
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
        """并发 worker：执行单个仿真任务，返回 (idx, row, status, detail, dt)。

        按 task['family'] 分派：
          - llm   : decode / prefill JSON 路径
          - wan   : analyze_wan27.py stdout 解析
          - wan22 : tools.wan_breakdown.analyze --json 解析
          - hh    : tools.hh_breakdown.analyze --json 解析
        """
        idx, task = idx_task
        fam = task.get("family", "llm")
        t0 = time.time()

        if fam == "wan":
            metrics, err_tail = run_wan_task(task, tmp_dir, idx, timeout=max(args.timeout, 600))
            dt = time.time() - t0
            row = {**task}
            if metrics.get("oom"):
                row.update({"oom": True, "breakdown": []})
                status, detail = "OOM", ""
            elif metrics.get("error_msg"):
                row.update({"oom": False, "error": True,
                            "error_msg": metrics["error_msg"], "breakdown": []})
                status, detail = "FAIL", metrics["error_msg"][:80]
            else:
                row.update(metrics)  # total_ms / vit_ms / mllm_ms / vae_ms / refiner_ms
                row["breakdown"] = []
                status = "OK"
                detail = (f"total={metrics.get('total_ms', 0):.1f}ms  "
                          f"vit={metrics.get('vit_ms', 0):.1f}  "
                          f"mllm={metrics.get('mllm_ms', 0):.1f}  "
                          f"vae={metrics.get('vae_ms', 0):.1f}  "
                          f"refiner={metrics.get('refiner_ms', 0):.1f}")
            return idx, row, status, detail, dt

        if fam == "wan22":
            metrics, err_tail = run_wan22_task(task, tmp_dir, idx, timeout=max(args.timeout, 600))
            dt = time.time() - t0
            row = {**task}
            if metrics.get("oom"):
                row.update({"oom": True, "breakdown": []})
                status, detail = "OOM", ""
            elif metrics.get("error_msg"):
                row.update({"oom": False, "error": True,
                            "error_msg": metrics["error_msg"], "breakdown": []})
                status, detail = "FAIL", metrics["error_msg"][:80]
            else:
                row.update(metrics)  # total_ms / per_step_ms / step_total_ms / comm_total_ms / frames_per_gpu_per_s
                row["breakdown"] = []
                status = "OK"
                detail = (f"total={metrics.get('total_ms', 0):.1f}ms  "
                          f"step={metrics.get('per_step_ms', 0):.2f}  "
                          f"comm={metrics.get('comm_total_ms', 0):.2f}  "
                          f"f/gpu/s={metrics.get('frames_per_gpu_per_s', 0):.4f}")
            return idx, row, status, detail, dt

        if fam == "hh":
            metrics, err_tail = run_hh_task(task, tmp_dir, idx, timeout=max(args.timeout, 600))
            dt = time.time() - t0
            row = {**task}
            if metrics.get("oom"):
                row.update({"oom": True, "breakdown": []})
                status, detail = "OOM", ""
            elif metrics.get("error_msg"):
                row.update({"oom": False, "error": True,
                            "error_msg": metrics["error_msg"], "breakdown": []})
                status, detail = "FAIL", metrics["error_msg"][:80]
            else:
                row.update(metrics)
                row["breakdown"] = []
                status = "OK"
                detail = (f"total={metrics.get('total_ms', 0):.1f}ms  "
                          f"dit={metrics.get('dit_ms', 0):.1f}  "
                          f"comm={metrics.get('comm_ms', 0):.1f}  "
                          f"v/gpu/s={metrics.get('videos_per_gpu_per_s', 0):.4f}")
            return idx, row, status, detail, dt

        # ── family == llm （原逻辑）──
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
            row.update({"oom": False, "ttft_ms": "", "tpot_ms": "",
                        "tokens_s_gpu": "", "error": True,
                        "error_msg": metrics["error_msg"], "breakdown": breakdown})
            status, detail = "FAIL", metrics["error_msg"][:80]
        else:
            row.update(metrics)
            row["breakdown"] = breakdown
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
                fam = task.get('family', 'llm')
                tag = (f"{fam:<5s}|{task['phase']:>7s}|{task['model_name']:<22s}|"
                       f"{task['gpu']:<15s}|{task['par_label']:<22s}|"
                       f"{task['quant']:<8s}")
                if fam == "llm":
                    osl_val = task.get('osl', 0)
                    axis = (f"ISL={task['isl']:>6} OSL={osl_val:>6} "
                            f"BS={task['batch_size']:>4}")
                elif fam == "wan":
                    axis = (f"task={task.get('task','t2i'):<4s} "
                            f"res={task.get('resolution','')} "
                            f"steps={task.get('steps',0):>3} "
                            f"refiner={'Y' if task.get('refiner') else 'N'}")
                elif fam == "wan22":
                    axis = (f"res={task.get('resolution','')} "
                            f"frames={task.get('frames',0):>3} "
                            f"steps={task.get('sample_steps',0):>3} "
                            f"cfg={task.get('cfg_factor',0)} "
                            f"gpus={task.get('total_gpus',0):>2}")
                else:  # hh
                    axis = (f"sp={task.get('sp',0)} fsdp={task.get('fsdp',0)} "
                            f"cfg={'Y' if task.get('cfg_parallel') else 'N'} "
                            f"gpus={task.get('total_gpus',0):>3}")
                print(f"  [{done_count:>5d}/{pending_total} {pct:5.1f}%] {tag}  "
                      f"{axis}  "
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
