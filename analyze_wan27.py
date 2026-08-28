#!/usr/bin/env python3
"""Wan 2.7 图像生成模型仿真分析脚本。

类似 hh.py 和 wan.py 的 analyze 脚本，支持：
  - 单模型仿真
  - 多 GPU 对比
  - 不同任务类型对比 (T2I/I2I/T2G)
  - 生成 Markdown 报告

使用示例:
  # 单模型仿真
  python3 analyze_wan27.py --model 7B --task i2i --height 1440 --width 1440 --system h100_sxm

  # 多 GPU 对比
  python3 analyze_wan27.py --model 7B --task i2i --height 1440 --width 1440 --compare-gpus

  # 生成完整报告
  python3 analyze_wan27.py --model 7B --report results/wan27-7b-analysis.md
"""

import argparse
import json
import sys
import os
from datetime import datetime

# 添加项目路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from aiconfigurator.sdk.wan27 import (
    Wan27ModelConfig,
    Wan27RuntimeConfig,
    Wan27ParallelConfig,
    Wan27Model,
    simulate,
)


def parse_args():
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="Wan 2.7 图像生成模型仿真分析",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )

    # 模型配置
    parser.add_argument(
        "--model",
        type=str,
        default="7B",
        choices=["7B", "32B"],
        help="模型大小 (默认: 7B)",
    )
    parser.add_argument(
        "--task",
        type=str,
        default="i2i",
        choices=["t2i", "i2i", "t2g", "ti2g"],
        help="任务类型 (默认: i2i)",
    )
    parser.add_argument(
        "--height",
        type=int,
        default=1440,
        help="输出图像高度 (默认: 1440)",
    )
    parser.add_argument(
        "--width",
        type=int,
        default=1440,
        help="输出图像宽度 (默认: 1440)",
    )
    parser.add_argument(
        "--steps",
        type=int,
        default=None,
        help="推理步数 (默认: T2I=50, I2I=16)",
    )
    parser.add_argument(
        "--text-len",
        type=int,
        default=100,
        help="文本 prompt 长度 (默认: 100)",
    )
    parser.add_argument(
        "--cfg",
        action="store_true",
        default=True,
        help="启用 Classifier-Free Guidance (默认: True)",
    )
    parser.add_argument(
        "--no-cfg",
        action="store_true",
        help="禁用 CFG",
    )
    parser.add_argument(
        "--guide-scale",
        type=float,
        default=None,
        help="CFG guidance scale (默认: T2I=4.0, I2I=1.0)",
    )
    parser.add_argument(
        "--refiner",
        action="store_true",
        help="启用 4 步 Refiner",
    )

    # 硬件配置
    parser.add_argument(
        "--system",
        type=str,
        default="h100_sxm",
        help="目标硬件系统 (默认: h100_sxm)",
    )
    parser.add_argument(
        "--compare-gpus",
        action="store_true",
        help="对比多种 GPU",
    )
    parser.add_argument(
        "--tp-size",
        type=int,
        default=4,
        help="Tensor Parallel 大小 (默认: 4)",
    )

    # 效率参数
    parser.add_argument(
        "--flop-eff",
        type=float,
        default=0.5,
        help="计算效率 [0, 1] (默认: 0.5)",
    )
    parser.add_argument(
        "--mem-eff",
        type=float,
        default=0.8,
        help="内存带宽效率 [0, 1] (默认: 0.8)",
    )
    parser.add_argument(
        "--attn-eff",
        type=float,
        default=0.4,
        help="FlashAttention 效率 [0, 1] (默认: 0.4)",
    )

    # 输出
    parser.add_argument(
        "--report",
        type=str,
        default=None,
        help="输出 Markdown 报告文件路径",
    )
    parser.add_argument(
        "--json",
        dest="json_path",
        type=str,
        default=None,
        help="输出结构化 JSON 文件路径（含 memory、MLLM 算子分解等）",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="显示详细算子级分析",
    )

    return parser.parse_args()


def create_model(args):
    """Create Wan 2.7 model from arguments."""
    # 模型配置
    model_config = Wan27ModelConfig(model_size=args.model)

    # 默认步数
    if args.steps is None:
        steps = 50 if args.task == "t2i" else 16
    else:
        steps = args.steps

    # 默认 guidance scale
    if args.guide_scale is None:
        guide_scale = 4.0 if args.task == "t2i" else 1.0
    else:
        guide_scale = args.guide_scale

    # CFG 开关
    use_cfg = not args.no_cfg

    # 运行时配置
    runtime = Wan27RuntimeConfig(
        task_type=args.task,
        height=args.height,
        width=args.width,
        num_inference_steps=steps,
        text_seq_len=args.text_len,
        use_cfg=use_cfg,
        guide_scale=guide_scale,
        use_refiner=args.refiner,
        flop_efficiency=args.flop_eff,
        mem_bw_efficiency=args.mem_eff,
        flash_attn_efficiency=args.attn_eff,
        parallel=Wan27ParallelConfig(
            num_gpus=args.tp_size,
            tp_size=args.tp_size,
            sp_degree=1,
            cfg_parallel=1,
        ),
    )

    # 创建模型
    model = Wan27Model(
        model_path=f"/path/to/wan2.7-{args.model.lower()}",
        model_config=model_config,
        runtime=runtime,
    )

    return model


def _mllm_op_breakdown(op_latencies: dict) -> dict:
    """对 Wan 2.7 MLLM 算子按类别聚合。

    算子命名规则：step{N}_{cond|uncond}_mllm_{txt|vis}_l{L}_{attn|ffn}
    或 mllm_{txt|vis}_l{L}_{attn|ffn}（非 step 包裹）

    返回：{"mllm_txt_attn": ms, "mllm_txt_ffn": ms, "mllm_vis_attn": ms, "mllm_vis_ffn": ms, "mllm_other": ms}
    """
    groups = {
        "mllm_txt_attn": 0.0,
        "mllm_txt_ffn":  0.0,
        "mllm_vis_attn": 0.0,
        "mllm_vis_ffn":  0.0,
        "mllm_other":    0.0,
    }
    for name, ms in op_latencies.items():
        # 只统计 MLLM 相关算子
        if "mllm_" not in name and not name.startswith("step"):
            continue
        if "mllm_txt" in name and name.endswith("_attn"):
            groups["mllm_txt_attn"] += float(ms)
        elif "mllm_txt" in name and name.endswith("_ffn"):
            groups["mllm_txt_ffn"] += float(ms)
        elif "mllm_vis" in name and name.endswith("_attn"):
            groups["mllm_vis_attn"] += float(ms)
        elif "mllm_vis" in name and name.endswith("_ffn"):
            groups["mllm_vis_ffn"] += float(ms)
        else:
            groups["mllm_other"] += float(ms)
    return {k: round(v, 4) for k, v in groups.items()}


def _get_system_capacity_gib(system_name: str) -> float:
    """读取系统 YAML 中的 GPU 显存容量（GiB）。

    wan27.simulate 目前未估算 total_gib，仅提供 capacity。
    """
    try:
        from aiconfigurator.sdk import perf_database
        db = perf_database.get_database(system_name, "trtllm", perf_database.SIMULATION_VERSION)
        if db is None:
            return 0.0
        gpu_spec = db.system_spec.get("gpu", {})
        cap = gpu_spec.get("mem_capacity") or gpu_spec.get("memory_capacity") or 0
        cap_f = float(cap or 0)
        # mem_capacity 在 YAML 中通常是 bytes 或 GB；>1e10 视为 bytes
        if cap_f > 1e10:
            return cap_f / (1024 ** 3)
        return cap_f  # 已经是 GiB
    except Exception:
        return 0.0


def _estimate_memory_gib(
    model_config,
    runtime,
    tp_size: int,
    dtype_bytes: int = 2,
) -> dict:
    """估算 Wan 2.7 模型单卡峰值显存（fp16）。

    模型结构（按 _build_mllm_ops/_build_vit_ops 推导）：
      - MLLM backbone：按实测，txt_layers 与 vis_layers 表示同一 backbone 在
        文本/图像两种语义下的前向（权重共享）；实际 layer 数 = max(txt, vis)
      - ViT Vision Encoder：vit_depth 层连续注意力块
      - VAE：粗略按经验值 300M 参数
    TP 切分：MLLM 大头按 tp_size 切；ViT/VAE replicate。

    返回单卡峰值显存细分 dict（GiB）。
    """
    cfg = model_config
    dim = cfg.mllm_dim
    mlp = cfg.mllm_mlp_dim
    heads = cfg.mllm_num_heads
    head_dim = dim // heads if heads else 128

    # 实际 MLLM layer 数：txt 与 vis 共享 backbone，取 max
    mllm_layers = max(cfg.mllm_num_layers_txt, cfg.mllm_num_layers_vis)

    # 每层参数量（按 MHA 计算，因为 vis 走 MHA，txt GQA 只省 KV 小头）
    # attn: q(dim²) + k(dim×kv_head_dim) + v(dim×kv_head_dim) + o(dim²)
    kv_dim_vis = dim  # MHA: kv_heads = num_heads
    params_attn = dim * dim + 2 * dim * kv_dim_vis + dim * dim
    # ffn SwiGLU: gate + up + down
    params_ffn = 3 * dim * mlp
    params_per_layer = params_attn + params_ffn
    mllm_params = params_per_layer * mllm_layers

    # ViT (PlusViTDense)
    vit_h = cfg.vit_hidden_size
    vit_i = cfg.vit_intermediate_size
    vit_layer_params = 4 * vit_h * vit_h + 3 * vit_h * vit_i
    vit_params = vit_layer_params * cfg.vit_depth
    vit_params += 3 * vit_h * (cfg.vit_patch_size ** 2)      # patch embed
    vit_params += vit_h * cfg.vit_out_hidden_size             # 投影到 MLLM 空间

    # VAE (ImageVAEMoE f16z48) 粗略经验值
    vae_params = 300_000_000

    tp = max(1, int(tp_size))

    # TP 切分：MLLM 按 tp 平均；ViT/VAE replicate
    weights_bytes = (
        mllm_params / tp * dtype_bytes
        + (vit_params + vae_params) * dtype_bytes
    )

    # 激活：按峰值一层 SwiGLU + Attn 中间活动
    # 用 total_seq_len × dim × 8 个序列级激活（Q/K/V/O/gate/up/down/residual）
    act_peak_bytes = runtime.total_seq_len * dim * 8 * dtype_bytes
    act_bytes = act_peak_bytes / tp

    # Framework overhead (CUDA context + workspace)
    overhead_gib = 1.5

    weights_gib = weights_bytes / (1024 ** 3)
    act_gib = act_bytes / (1024 ** 3)
    total_gib = weights_gib + act_gib + overhead_gib

    return {
        "weights_gib":  round(weights_gib, 3),
        "activation_gib": round(act_gib, 3),
        "overhead_gib": round(overhead_gib, 3),
        "total_gib":    round(total_gib, 3),
        "mllm_params":  int(mllm_params),
        "vit_params":   int(vit_params),
        "vae_params":   int(vae_params),
        "tp_size":      tp,
    }


def run_single_simulation(model, system_name, verbose=False):
    """Run single GPU simulation."""
    model.build_ops()

    if verbose:
        print(f"\n📊 Operator Statistics:")
        vit_ops = [op for op in model.ops if op.name.startswith("vit_")]
        mllm_ops = [op for op in model.ops if "mllm_" in op.name or op.name.startswith("step")]
        vae_ops = [op for op in model.ops if op.name.startswith("vae_")]
        refiner_ops = [op for op in model.ops if op.name.startswith("refiner_")]

        print(f"  Total operators: {len(model.ops)}")
        print(f"    ViT: {len(vit_ops)}")
        print(f"    MLLM: {len(mllm_ops)}")
        print(f"    VAE: {len(vae_ops)}")
        print(f"    Refiner: {len(refiner_ops)}")

    result = simulate(model, system_name)
    return result


def run_gpu_comparison(model, gpu_list):
    """Run multi-GPU comparison."""
    model.build_ops()

    results = {}
    for gpu in gpu_list:
        try:
            result = simulate(model, gpu)
            results[gpu] = result
        except Exception as e:
            print(f"  ⚠️  {gpu}: {str(e)[:60]}")

    return results


def print_single_result(result, verbose=False):
    """Print single simulation result."""
    print(f"\n{'='*80}")
    print(f"Wan 2.7 Simulation Result")
    print(f"{'='*80}")
    print(f"Model: {result.model_config.model_size}")
    print(f"Task: {result.runtime.task_type.upper()}")
    print(f"Resolution: {result.runtime.height}×{result.runtime.width}")
    print(f"Steps: {result.runtime.num_inference_steps}")
    print(f"CFG: {'On' if result.runtime.use_cfg else 'Off'} (×{2 if result.runtime.use_cfg else 1})")
    print(f"Guide Scale: {result.runtime.guide_scale}")
    print(f"Refiner: {'On' if result.runtime.use_refiner else 'Off'}")
    print(f"System: {result.system_name}")
    print(f"")
    print(f"Total Latency: {result.total_latency_ms:.2f} ms ({result.total_latency_ms/1000:.2f} s)")
    print(f"")
    print(f"Component Breakdown:")

    for comp, ms in result.step_breakdown_ms.items():
        pct = (ms / result.total_latency_ms * 100) if result.total_latency_ms > 0 else 0
        print(f"  {comp:15s}: {ms:8.2f} ms ({pct:5.1f}%)")

    print(f"")
    print(f"Sequence Lengths:")
    print(f"  Text:  {result.runtime.text_seq_len}")
    print(f"  Image: {result.runtime.image_seq_len}")
    print(f"  Total: {result.runtime.total_seq_len}")

    if verbose and result.op_latencies:
        print(f"\n📈 Top 20 Slowest Operators:")
        sorted_ops = sorted(result.op_latencies.items(), key=lambda x: x[1], reverse=True)[:20]
        for i, (op_name, op_ms) in enumerate(sorted_ops, 1):
            pct = (op_ms / result.total_latency_ms * 100) if result.total_latency_ms > 0 else 0
            print(f"  {i:2d}. {op_name:50s}: {op_ms:8.2f} ms ({pct:5.1f}%)")


def print_comparison_table(results):
    """Print GPU comparison table."""
    print(f"\n{'='*80}")
    print(f"GPU Comparison Table")
    print(f"{'='*80}")
    print(f"")

    # Header
    print(f"{'GPU':15s} | {'Total (s)':>10s} | {'ViT (s)':>10s} | {'MLLM (s)':>10s} | {'VAE (s)':>10s} | {'Refiner (s)':>10s}")
    print("-" * 100)

    # Data
    for gpu, result in results.items():
        total_s = result.total_latency_ms / 1000
        vit_s = result.step_breakdown_ms["vit"] / 1000
        mllm_s = result.step_breakdown_ms["mllm"] / 1000
        vae_s = (result.step_breakdown_ms["vae_encode"] + result.step_breakdown_ms["vae_decode"]) / 1000
        refiner_s = result.step_breakdown_ms["refiner"] / 1000

        print(f"{gpu:15s} | {total_s:10.2f} | {vit_s:10.2f} | {mllm_s:10.2f} | {vae_s:10.2f} | {refiner_s:10.2f}")

    # Speedup calculation
    if results:
        fastest = min(results.values(), key=lambda r: r.total_latency_ms)
        slowest = max(results.values(), key=lambda r: r.total_latency_ms)
        speedup = slowest.total_latency_ms / fastest.total_latency_ms if fastest.total_latency_ms > 0 else 0

        print(f"\n🚀 Fastest: {min(results.keys(), key=lambda k: results[k].total_latency_ms)}")
        print(f"🐢 Slowest: {max(results.keys(), key=lambda k: results[k].total_latency_ms)}")
        print(f"⚡ Speedup: {speedup:.2f}x")


def generate_report(model, results, args):
    """Generate Markdown report."""
    lines = []

    # Header
    lines.append("# Wan 2.7 图像生成模型仿真分析报告")
    lines.append("")
    lines.append(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"**模型**: Wan 2.7 {args.model}")
    lines.append("")

    # Configuration
    lines.append("## 配置参数")
    lines.append("")
    lines.append("| 参数 | 值 |")
    lines.append("|------|-----|")
    lines.append(f"| 任务类型 | {args.task.upper()} |")
    lines.append(f"| 分辨率 | {args.height}×{args.width} |")
    lines.append(f"| 推理步数 | {model.runtime.num_inference_steps} |")
    lines.append(f"| CFG | {'启用' if model.runtime.use_cfg else '禁用'} |")
    lines.append(f"| Guidance Scale | {model.runtime.guide_scale} |")
    lines.append(f"| Refiner | {'启用' if model.runtime.use_refiner else '禁用'} |")
    lines.append(f"| Tensor Parallel | {args.tp_size} |")
    lines.append(f"| 计算效率 | {args.flop_eff} |")
    lines.append(f"| 内存效率 | {args.mem_eff} |")
    lines.append(f"| Attention 效率 | {args.attn_eff} |")
    lines.append("")

    # Sequence Length
    lines.append("## 序列长度")
    lines.append("")
    lines.append(f"- **Text**: {model.runtime.text_seq_len} tokens")
    lines.append(f"- **Image**: {model.runtime.image_seq_len} tokens")
    lines.append(f"- **Total**: {model.runtime.total_seq_len} tokens")
    lines.append("")

    # Single GPU Result
    if isinstance(results, dict) is False:
        lines.append("## 仿真结果")
        lines.append("")
        lines.append(f"**硬件**: {results.system_name}")
        lines.append(f"**总延迟**: {results.total_latency_ms:.2f} ms ({results.total_latency_ms/1000:.2f} s)")
        lines.append("")

        lines.append("### 组件分解")
        lines.append("")
        lines.append("| 组件 | 延迟 (ms) | 占比 |")
        lines.append("|------|-----------|------|")

        for comp, ms in results.step_breakdown_ms.items():
            pct = (ms / results.total_latency_ms * 100) if results.total_latency_ms > 0 else 0
            lines.append(f"| {comp} | {ms:.2f} | {pct:.1f}% |")

        lines.append("")
    else:
        # Multi-GPU Comparison
        lines.append("## GPU 对比分析")
        lines.append("")
        lines.append("| GPU | 总延迟 (s) | ViT (s) | MLLM (s) | VAE (s) | Refiner (s) |")
        lines.append("|-----|-----------|---------|----------|---------|-------------|")

        for gpu, result in results.items():
            total_s = result.total_latency_ms / 1000
            vit_s = result.step_breakdown_ms["vit"] / 1000
            mllm_s = result.step_breakdown_ms["mllm"] / 1000
            vae_s = (result.step_breakdown_ms["vae_encode"] + result.step_breakdown_ms["vae_decode"]) / 1000
            refiner_s = result.step_breakdown_ms["refiner"] / 1000

            lines.append(f"| {gpu} | {total_s:.2f} | {vit_s:.2f} | {mllm_s:.2f} | {vae_s:.2f} | {refiner_s:.2f} |")

        lines.append("")

        # Operator breakdown for first result
        first_result = list(results.values())[0]
        lines.append("## Top 20 最慢算子")
        lines.append("")
        lines.append("| 排名 | 算子 | 延迟 (ms) | 占比 |")
        lines.append("|------|------|-----------|------|")

        sorted_ops = sorted(first_result.op_latencies.items(), key=lambda x: x[1], reverse=True)[:20]
        for i, (op_name, op_ms) in enumerate(sorted_ops, 1):
            pct = (op_ms / first_result.total_latency_ms * 100) if first_result.total_latency_ms > 0 else 0
            lines.append(f"| {i} | {op_name} | {op_ms:.2f} | {pct:.1f}% |")

        lines.append("")

    # Summary
    lines.append("## 总结")
    lines.append("")
    lines.append("Wan 2.7 作为新一代图像生成模型，采用 ViT + MLLM + VAE 的三阶段架构：")
    lines.append("")
    lines.append("1. **ViT (Vision Encoder)**: 提取输入图像特征，使用 Window/Full Attention 混合模式")
    lines.append("2. **MLLM (DiT Backbone)**: 核心生成模型，Flow Matching 采样，占用主要计算时间")
    lines.append("3. **VAE (Decoder)**: 将 Latent 解码为 RGB 图像")
    lines.append("4. **Refiner (可选)**: 4 步快速精修，提升图像质量")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("*报告由 token-simulation Wan 2.7 分析器生成*")
    lines.append("")

    return "\n".join(lines)


def main():
    """Main entry point."""
    args = parse_args()

    print(f"\n🚀 Wan 2.7 图像生成模型仿真分析")
    print(f"{'='*80}")

    # 创建模型
    model = create_model(args)
    print(f"\n📦 Model: Wan 2.7 {args.model}")
    print(f"📋 Task: {args.task.upper()}")
    print(f"📐 Resolution: {args.height}×{args.width}")

    # 单 GPU 仿真
    if not args.compare_gpus:
        print(f"\n🔧 Running simulation on {args.system}...")
        result = run_single_simulation(model, args.system, verbose=args.verbose)
        print_single_result(result, verbose=args.verbose)

        # 生成报告
        if args.report:
            report = generate_report(model, result, args)
            os.makedirs(os.path.dirname(args.report) if os.path.dirname(args.report) else ".", exist_ok=True)
            with open(args.report, "w") as f:
                f.write(report)
            print(f"\n📄 Report saved to: {args.report}")

        # 结构化 JSON 输出
        if args.json_path:
            os.makedirs(os.path.dirname(args.json_path) if os.path.dirname(args.json_path) else ".", exist_ok=True)
            cap_gib = _get_system_capacity_gib(args.system)
            mem_est = _estimate_memory_gib(
                model.model_config, model.runtime, args.tp_size, dtype_bytes=2,
            )
            # per_step_ms：MLLM 部分的每次前向延迟 = mllm_ms / steps / cfg_factor
            mllm_ms = float(result.step_breakdown_ms.get("mllm", 0) or 0)
            steps = int(model.runtime.num_inference_steps or 0)
            cfg_factor = 2 if model.runtime.use_cfg else 1
            per_step_ms = (mllm_ms / steps / cfg_factor) if (steps > 0 and cfg_factor > 0) else 0.0
            bundle = [{
                "config": {
                    "model":   args.model,
                    "task":    args.task,
                    "height":  args.height,
                    "width":   args.width,
                    "steps":   model.runtime.num_inference_steps,
                    "use_cfg": bool(model.runtime.use_cfg),
                    "use_refiner": bool(model.runtime.use_refiner),
                    "tp_size": args.tp_size,
                    "system":  args.system,
                },
                "result": {
                    "total_ms": float(result.total_latency_ms),
                    "per_step_ms": round(per_step_ms, 4),
                    "cfg_factor":  cfg_factor,
                    "step_breakdown_ms": {k: float(v) for k, v in result.step_breakdown_ms.items()},
                    "mllm_op_breakdown_ms": _mllm_op_breakdown(result.op_latencies),
                    "images_per_gpu_per_s": (
                        1000.0 / result.total_latency_ms / max(1, args.tp_size)
                        if result.total_latency_ms > 0 else 0.0
                    ),
                    "text_seq_len":  model.runtime.text_seq_len,
                    "image_seq_len": model.runtime.image_seq_len,
                    "total_seq_len": model.runtime.total_seq_len,
                },
                "memory": {
                    "total_gib":      mem_est["total_gib"],
                    "capacity_gib":   round(cap_gib, 3),
                    "weights_gib":    mem_est["weights_gib"],
                    "activation_gib": mem_est["activation_gib"],
                    "overhead_gib":   mem_est["overhead_gib"],
                    "mllm_params":    mem_est["mllm_params"],
                    "vit_params":     mem_est["vit_params"],
                    "vae_params":     mem_est["vae_params"],
                },
            }]
            with open(args.json_path, "w") as f:
                json.dump(bundle, f, ensure_ascii=False, indent=2, default=str)
            print(f"\n📦 JSON saved to: {args.json_path}")

    # 多 GPU 对比
    else:
        gpu_list = ["h100_sxm", "b300_sxm", "gb200", "ppu_m890p", "ppu_m890l", "ppu_m530"]
        print(f"\n🔧 Running comparison on {len(gpu_list)} GPUs...")
        results = run_gpu_comparison(model, gpu_list)

        if results:
            print_comparison_table(results)

            # 生成报告
            if args.report:
                report = generate_report(model, results, args)
                os.makedirs(os.path.dirname(args.report) if os.path.dirname(args.report) else ".", exist_ok=True)
                with open(args.report, "w") as f:
                    f.write(report)
                print(f"\n📄 Report saved to: {args.report}")

    print(f"\n✅ Analysis completed!\n")


if __name__ == "__main__":
    main()
