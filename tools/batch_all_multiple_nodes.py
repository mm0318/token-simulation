#!/usr/bin/env python3
"""
多机任务分配脚本：将 batch_all_2.py 的任务划分到 4 台机器

按模型切分任务，每台机器负责一部分模型的所有测试。
生成每台机器的执行命令。

用法:
    python3 tools/batch_all_multiple_nodes.py
    
输出:
    - 每台机器的执行命令
    - 任务分配概览
"""

# ──────────────────── 模型列表（与 batch_all_2.py 保持一致） ────────────────────

MODELS = {
    "DeepSeek-V3":        "deepseek-ai/DeepSeek-V3",
    "GLM5":               "zai-org/GLM-5",
    "MiniMax-M2.5":       "MiniMaxAI/MiniMax-M2.5",
    "Qwen3-235B":         "Qwen/Qwen3-235B-A22B-FP8",
    "Qwen3-32B":          "Qwen/Qwen3-32B-FP8",
    "Qwen3.5-397B":       "Qwen/Qwen3.5-397B-A17B",
}

# ──────────────────── 任务分配配置 ────────────────────

# 4 台机器的任务分配（按模型切分）
MACHINE_ASSIGNMENTS = {
    "machine1": [
        "DeepSeek-V3",      # 超大 MoE (671B)
    ],
    "machine2": [
        "Qwen3.5-397B",     # 大型 MoE (397B)
    ],
    "machine3": [
        "Qwen3-235B",       # 中型 MoE (235B)
        "GLM5",             # 中型 MoE
    ],
    "machine4": [
        "MiniMax-M2.5",     # 中型 MoE
        "Qwen3-32B",        # Dense 小模型
    ],
}

# 公共参数配置
COMMON_PARAMS = {
    "gpus": "h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw810 ppu_zw610 ppu_zw810e vera_rubin",
    "quant": "fp8 nvfp4",
    "db_mode": "sol",  # 或 "empirical"
    "workers": 32,
}


def generate_machine_commands():
    """为每台机器生成执行命令"""
    
    print("=" * 100)
    print("多机任务分配方案")
    print("=" * 100)
    print()
    
    total_tasks_estimate = 0
    
    for machine_name, models in MACHINE_ASSIGNMENTS.items():
        print(f"🖥️  {machine_name.upper()}")
        print("-" * 100)
        print(f"   负责模型: {', '.join(models)}")
        print()
        
        # 构建 --model 参数
        model_arg = " ".join(models)
        
        # 生成命令
        cmd = (
            f"python3 tools/batch_all_2.py "
            f"--model {model_arg} "
            f"--gpu {COMMON_PARAMS['gpus']} "
            f"--quant {COMMON_PARAMS['quant']} "
            f"--db-mode {COMMON_PARAMS['db_mode']} "
            f"--workers {COMMON_PARAMS['workers']} "
            f"--output results/batch_{machine_name}_results.xlsx"
        )
        
        print(f"   执行命令:")
        print(f"   {cmd}")
        print()
        
        # 估算任务数
        model_count = len(models)
        gpu_count = len(COMMON_PARAMS['gpus'].split())
        quant_count = len(COMMON_PARAMS['quant'].split())
        phases = 2  # prefill + decode
        
        # 粗略估算（实际任务数会因模型配置而异）
        est_tasks = model_count * gpu_count * quant_count * phases * 10  # 假设平均 10 个 ISL×BS 组合
        total_tasks_estimate += est_tasks
        
        print(f"   估算任务数: ~{est_tasks} 个")
        print()
        print("=" * 100)
        print()
    
    # 执行顺序建议
    print("📋 执行建议")
    print("=" * 100)
    print()
    print("1. 在每台机器上:")
    print("   cd /path/to/token-simulation")
    print("   <执行对应机器的命令>")
    print()
    print("2. 建议使用 screen 或 tmux 后台运行:")
    print("   screen -S batch_run")
    print("   <执行命令>")
    print("   # 按 Ctrl+A, D 脱离 screen")
    print()
    print("3. 查看进度:")
    print("   screen -r batch_run")
    print()
    print("4. 所有机器完成后，合并结果（可选）:")
    print("   python3 tools/merge_results.py results/*_results.xlsx")
    print()
    
    # 快速复制命令
    print("=" * 100)
    print("快速复制 - 各机器命令")
    print("=" * 100)
    print()
    
    for machine_name, models in MACHINE_ASSIGNMENTS.items():
        model_arg = " ".join(models)
        cmd = (
            f"python3 tools/batch_all_2.py "
            f"--model {model_arg} "
            f"--gpu {COMMON_PARAMS['gpus']} "
            f"--quant {COMMON_PARAMS['quant']} "
            f"--db-mode {COMMON_PARAMS['db_mode']} "
            f"--workers {COMMON_PARAMS['workers']} "
            f"--output results/batch_{machine_name}_results.xlsx"
        )
        print(f"# {machine_name}")
        print(cmd)
        print()


if __name__ == "__main__":
    generate_machine_commands()
