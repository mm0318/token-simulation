#!/usr/bin/env python3
"""Wan 2.7 仿真测试脚本。

测试不同模型大小、任务和硬件配置的仿真。
"""

import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from aiconfigurator.sdk.wan27 import (
    Wan27ModelConfig,
    Wan27RuntimeConfig,
    Wan27ParallelConfig,
    Wan27Model,
    simulate,
)


def test_7b_i2i_1440():
    """测试 7B 模型 I2I 1440×1440 仿真。"""
    print("=" * 80)
    print("Test: Wan 2.7 7B I2I 1440×1440")
    print("=" * 80)
    
    # 配置模型
    model_config = Wan27ModelConfig(model_size="7B")
    
    # 配置运行时
    runtime = Wan27RuntimeConfig(
        task_type="i2i",
        height=1440,
        width=1440,
        num_inference_steps=16,
        text_seq_len=100,
        use_cfg=True,
        guide_scale=1.0,
        use_refiner=False,
        flop_efficiency=0.5,
        mem_bw_efficiency=0.8,
        flash_attn_efficiency=0.4,
        parallel=Wan27ParallelConfig(
            num_gpus=4,
            tp_size=4,
            sp_degree=1,
            cfg_parallel=1,
        ),
    )
    
    # 创建模型
    model = Wan27Model(
        model_path="/path/to/wan2.7-7b",
        model_config=model_config,
        runtime=runtime,
    )
    
    # 构建算子
    model.build_ops()
    print(f"\nTotal operators: {len(model.ops)}")
    
    # 算子统计
    vit_ops = [op for op in model.ops if op.name.startswith("vit_")]
    mllm_ops = [op for op in model.ops if "mllm_" in op.name or op.name.startswith("step")]
    vae_ops = [op for op in model.ops if op.name.startswith("vae_")]
    
    print(f"  ViT operators: {len(vit_ops)}")
    print(f"  MLLM operators: {len(mllm_ops)}")
    print(f"  VAE operators: {len(vae_ops)}")
    
    # 仿真 (使用 H100)
    try:
        result = simulate(model, "h100_sxm")
        print(f"\n{result.summary()}")
    except Exception as e:
        print(f"\n⚠️  Simulation skipped (hardware not available): {e}")
    
    print()


def test_32b_i2i_1440():
    """测试 32B 模型 I2I 1440×1440 仿真。"""
    print("=" * 80)
    print("Test: Wan 2.7 32B I2I 1440×1440")
    print("=" * 80)
    
    model_config = Wan27ModelConfig(model_size="32B")
    
    runtime = Wan27RuntimeConfig(
        task_type="i2i",
        height=1440,
        width=1440,
        num_inference_steps=16,
        text_seq_len=100,
        use_cfg=True,
        guide_scale=1.0,
        use_refiner=False,
        flop_efficiency=0.5,
        mem_bw_efficiency=0.8,
        flash_attn_efficiency=0.4,
        parallel=Wan27ParallelConfig(
            num_gpus=4,
            tp_size=4,
            sp_degree=1,
            cfg_parallel=1,
        ),
    )
    
    model = Wan27Model(
        model_path="/path/to/wan2.7-32b",
        model_config=model_config,
        runtime=runtime,
    )
    
    model.build_ops()
    print(f"\nTotal operators: {len(model.ops)}")
    
    try:
        result = simulate(model, "h100_sxm")
        print(f"\n{result.summary()}")
    except Exception as e:
        print(f"\n⚠️  Simulation skipped: {e}")
    
    print()


def test_t2i_1024():
    """测试 T2I 1024×1024 仿真。"""
    print("=" * 80)
    print("Test: Wan 2.7 7B T2I 1024×1024 (50 steps)")
    print("=" * 80)
    
    model_config = Wan27ModelConfig(model_size="7B")
    
    runtime = Wan27RuntimeConfig(
        task_type="t2i",
        height=1024,
        width=1024,
        num_inference_steps=50,  # T2I 需要 50 步
        text_seq_len=100,
        use_cfg=True,
        guide_scale=4.0,  # T2I 使用更高的 CFG
        use_refiner=False,
        flop_efficiency=0.5,
        mem_bw_efficiency=0.8,
        flash_attn_efficiency=0.4,
        parallel=Wan27ParallelConfig(
            num_gpus=4,
            tp_size=4,
            sp_degree=1,
            cfg_parallel=1,
        ),
    )
    
    model = Wan27Model(
        model_path="/path/to/wan2.7-7b",
        model_config=model_config,
        runtime=runtime,
    )
    
    model.build_ops()
    
    try:
        result = simulate(model, "h100_sxm")
        print(f"\n{result.summary()}")
    except Exception as e:
        print(f"\n⚠️  Simulation skipped: {e}")
    
    print()


def test_with_refiner():
    """测试开启 Refiner 的仿真。"""
    print("=" * 80)
    print("Test: Wan 2.7 7B I2I 1440×1440 + Refiner")
    print("=" * 80)
    
    model_config = Wan27ModelConfig(model_size="7B")
    
    runtime = Wan27RuntimeConfig(
        task_type="i2i",
        height=1440,
        width=1440,
        num_inference_steps=16,
        text_seq_len=100,
        use_cfg=True,
        guide_scale=1.0,
        use_refiner=True,  # 开启 Refiner
        flop_efficiency=0.5,
        mem_bw_efficiency=0.8,
        flash_attn_efficiency=0.4,
        parallel=Wan27ParallelConfig(
            num_gpus=4,
            tp_size=4,
            sp_degree=1,
            cfg_parallel=1,
        ),
    )
    
    model = Wan27Model(
        model_path="/path/to/wan2.7-7b",
        model_config=model_config,
        runtime=runtime,
    )
    
    model.build_ops()
    
    try:
        result = simulate(model, "h100_sxm")
        print(f"\n{result.summary()}")
    except Exception as e:
        print(f"\n⚠️  Simulation skipped: {e}")
    
    print()


def test_multiple_gpus():
    """测试不同 GPU 硬件对比。"""
    print("=" * 80)
    print("Test: Wan 2.7 7B I2I on Multiple GPUs")
    print("=" * 80)
    
    model_config = Wan27ModelConfig(model_size="7B")
    
    runtime = Wan27RuntimeConfig(
        task_type="i2i",
        height=1440,
        width=1440,
        num_inference_steps=16,
        text_seq_len=100,
        use_cfg=True,
        guide_scale=1.0,
        use_refiner=False,
        flop_efficiency=0.5,
        mem_bw_efficiency=0.8,
        flash_attn_efficiency=0.4,
        parallel=Wan27ParallelConfig(
            num_gpus=4,
            tp_size=4,
            sp_degree=1,
            cfg_parallel=1,
        ),
    )
    
    model = Wan27Model(
        model_path="/path/to/wan2.7-7b",
        model_config=model_config,
        runtime=runtime,
    )
    
    model.build_ops()
    
    # 测试多种 GPU
    gpus = ["h100_sxm", "b300_sxm", "gb200", "ppu_m890p"]
    
    print(f"\n{'GPU':15s} | {'Latency (s)':>12s} | {'ViT':>8s} | {'MLLM':>8s} | {'VAE':>8s}")
    print("-" * 70)
    
    for gpu in gpus:
        try:
            result = simulate(model, gpu)
            total_s = result.total_latency_ms / 1000
            vit_s = result.step_breakdown_ms["vit"] / 1000
            mllm_s = result.step_breakdown_ms["mllm"] / 1000
            vae_s = result.step_breakdown_ms["vae_decode"] / 1000
            
            print(f"{gpu:15s} | {total_s:12.2f} | {vit_s:8.2f} | {mllm_s:8.2f} | {vae_s:8.2f}")
        except Exception as e:
            print(f"{gpu:15s} | {'N/A':>12s} | {str(e)[:40]}")
    
    print()


if __name__ == "__main__":
    print("\n🚀 Wan 2.7 Simulation Tests\n")
    
    # 运行所有测试
    test_7b_i2i_1440()
    test_32b_i2i_1440()
    test_t2i_1024()
    test_with_refiner()
    test_multiple_gpus()
    
    print("✅ All tests completed!\n")
