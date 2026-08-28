#!/usr/bin/env python3
# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
"""
PixelRefiner breakdown analysis.

Runs :func:`aiconfigurator.sdk.pixelrefiner.simulate` under :mod:`perf_trace` and renders
a Markdown report where every per-op number comes from the analytical roofline
+ NCCL empirical lookups. Golden metric: **super-resolution latency**.

PixelRefiner upscales low-resolution latents (480p) to high-resolution video (1080p)
using 4-step distilled denoising with Window Attention.

Examples:

    python -m tools.pixelrefiner_breakdown.analyze \
        --system rtx_pro_6000 \
        --sr-tag 1080p \
        --num-steps 4 \
        --num-gpus 8 --fsdp 8 --sp 8 \
        --report pixelrefiner_1080p.md

    # Compare different resolutions
    python -m tools.pixelrefiner_breakdown.analyze \
        --system rtx_pro_6000 \
        --sr-tag 1080p 4K \
        --num-gpus 8 --fsdp 8 --sp 8 \
        --report pixelrefiner_comparison.md
"""

from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path

logger = logging.getLogger(__name__)


def _build_and_simulate(cfg):
    """Build PixelRefiner model and run simulation with tracer."""
    from aiconfigurator.sdk.perf_trace import PerfTracer
    from aiconfigurator.sdk.pixelrefiner import (
        PixelRefinerModel,
        PixelRefinerParallelConfig,
        PixelRefinerRuntimeConfig,
        simulate,
    )

    par = PixelRefinerParallelConfig(
        num_gpus=cfg.num_gpus,
        fsdp_degree=cfg.fsdp,
        sp_degree=cfg.sp,
        vae_parallel_degree=cfg.vae_parallel,
    )

    # Map sr-tag to resolution
    if cfg.sr_tag == "720p":
        output_h, output_w = 90, 160
        vae_decode_ms = 5000.0
    elif cfg.sr_tag == "1080p":
        output_h, output_w = 135, 240
        vae_decode_ms = 10000.0
    elif cfg.sr_tag == "4K":
        output_h, output_w = 270, 480
        vae_decode_ms = 40000.0
    else:
        raise ValueError(f"Unknown sr-tag: {cfg.sr_tag}. Use 720p, 1080p, or 4K")

    runtime = PixelRefinerRuntimeConfig(
        input_height=60,  # 480p / 8
        input_width=106,  # 480p / 8
        output_height=output_h,
        output_width=output_w,
        frames=cfg.frames,
        num_inference_steps=cfg.num_steps,
        window_size=cfg.window_size,
        vae_simulation_mode=cfg.vae_mode,
        vae_decode_ms=vae_decode_ms,
        text_encoder_ms=cfg.text_encoder_ms,
        flop_efficiency=cfg.flop_efficiency,
        mem_bw_efficiency=cfg.mem_bw_efficiency,
        parallel=par,
    )

    model = PixelRefinerModel.from_config("Qwen/Qwen-Video-PixelRefiner", runtime)
    result = simulate(model, cfg.system)
    return {
        "config": cfg,
        "runtime": runtime,
        "result": result,
    }


def _per_op_mean(entries):
    """Aggregate tracer entries by op name and compute mean."""
    by_op = {}
    for e in entries:
        key = e.op_name
        if key not in by_op:
            by_op[key] = {"final_ms_sum": 0.0, "count": 0, "representative": None}
        by_op[key]["final_ms_sum"] += e.final_ms
        by_op[key]["count"] += 1
        if by_op[key]["representative"] is None:
            by_op[key]["representative"] = e
    return {
        k: {
            "final_ms_mean": v["final_ms_sum"] / max(1, v["count"]),
            "representative": v["representative"],
        }
        for k, v in by_op.items()
    }


def _render_per_op(run, *, heading_level=2, top_k=0):
    """Render per-op derivation table from tracer entries."""
    entries = run["result"].tracer.entries if run["result"].tracer else []
    if not entries:
        return ""
    by_op = _per_op_mean(entries)
    if not by_op:
        return ""

    lines = [f"{'#' * heading_level} 逐算子推导\n"]
    sorted_ops = sorted(by_op.items(), key=lambda t: -t[1]["final_ms_mean"])
    if top_k > 0:
        sorted_ops = sorted_ops[:top_k]

    for op_name, data in sorted_ops:
        ms = data["final_ms_mean"]
        e = data.get("representative")
        if e is None:
            continue
        layers = e.inputs.get("layers", 1) if e.inputs else 1
        lines.append(f"**`{op_name}`** ({e.op_class or '?'}, {layers} layers) — **{ms:.4f} ms/step**\n")
        if e.inputs:
            inp_str = ", ".join(f"{k}={v}" for k, v in e.inputs.items())
            lines.append(f"- inputs: {inp_str}")
        if e.intermediates:
            inter_str = ", ".join(f"{k}={v:.2f}" if isinstance(v, float) else f"{k}={v}"
                                  for k, v in e.intermediates.items())
            lines.append(f"- intermediates: {inter_str}")
        if e.formula:
            form_str = ", ".join(f"{k}: `{v}`" for k, v in e.formula.items())
            lines.append(f"- formula: {form_str}")
        lines.append("")
    return "\n".join(lines)


def _render_summary(runs):
    """Render execution summary table."""
    lines = ["# 执行总结\n", "| 系统 | SR-Tag | 总延迟 (s) | 每步 (ms) | 显存 (GB) | 策略 |",
             "|------|--------|-----------|----------|----------|------|"]
    for run in runs:
        cfg = run["config"]
        result = run["result"]
        mem_gib = result.memory.total_gib if result.memory else 0
        lines.append(
            f"| {cfg.system} | {cfg.sr_tag} | {result.total_ms/1000:.1f} "
            f"| {result.per_step_ms:.1f} | {mem_gib:.1f} "
            f"| num_gpus={cfg.num_gpus} fsdp={cfg.fsdp} sp={cfg.sp} |"
        )
    lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="PixelRefiner super-resolution breakdown analysis",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--system", nargs="+", required=True, help="System(s)")
    parser.add_argument("--sr-tag", nargs="+", default=["1080p"], help="Super-resolution tag (720p, 1080p, 4K)")
    parser.add_argument("--frames", type=int, default=30, help="Number of frames (latent)")
    parser.add_argument("--num-steps", type=int, default=4, help="Denoising steps (default 4)")
    parser.add_argument("--window-size", type=int, default=64, help="Window Attention size (default 64)")
    parser.add_argument("--num-gpus", type=int, default=1, help="GPU count")
    parser.add_argument("--fsdp", type=int, default=None, help="FSDP degree (default: num_gpus)")
    parser.add_argument("--sp", type=int, default=None, help="Ulysses SP degree (default: 1)")
    parser.add_argument("--vae-parallel", type=int, default=1, help="VAE parallel degree")
    parser.add_argument("--flop-efficiency", type=float, default=0.5, help="Compute efficiency [0,1]")
    parser.add_argument("--mem-bw-efficiency", type=float, default=0.8, help="Memory BW efficiency [0,1]")
    parser.add_argument("--vae-mode", choices=["constant", "roofline"], default="constant",
                        help="VAE simulation mode")
    parser.add_argument("--text-encoder-ms", type=float, default=50.0, help="Text Encoder latency (ms)")
    parser.add_argument("--db-mode", choices=["sol", "empirical"], default="sol", help="Database mode")
    parser.add_argument("--show-per-op", action="store_true", help="Show per-op derivation")
    parser.add_argument("--top-k", type=int, default=0, help="Show top K ops (0=show all)")
    parser.add_argument("--report", type=str, default=None, help="Output markdown report")
    parser.add_argument("--json", type=str, default=None, help="Output JSON file")

    cfg = parser.parse_args()

    if cfg.fsdp is None:
        cfg.fsdp = cfg.num_gpus
    if cfg.sp is None:
        cfg.sp = 1

    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    runs = []
    for system in cfg.system:
        for sr_tag in cfg.sr_tag:
            run_cfg = argparse.Namespace(**vars(cfg))
            run_cfg.system = system
            run_cfg.sr_tag = sr_tag
            logger.info(f"Running PixelRefiner simulation: system={system} sr_tag={sr_tag} "
                       f"frames={cfg.frames} steps={cfg.num_steps} gpus={cfg.num_gpus}")
            try:
                run = _build_and_simulate(run_cfg)
                runs.append(run)
            except Exception as e:
                logger.error(f"Failed for {system}/{sr_tag}: {e}")

    if not runs:
        logger.error("All simulations failed")
        sys.exit(1)

    # Build report
    report_lines = ["# PixelRefiner 超分辨率拆解分析\n"]

    # Command
    report_lines.append("```bash")
    report_lines.append("python -m tools.pixelrefiner_breakdown.analyze " + " ".join(sys.argv[1:]))
    report_lines.append("```\n")

    # Summary
    report_lines.append(_render_summary(runs))

    for run in runs:
        cfg_run = run["config"]
        result = run["result"]
        runtime = run["runtime"]

        # Per-run section
        report_lines.append(f"## 配置: {cfg_run.system} - {cfg_run.sr_tag}\n")
        report_lines.append(f"- **模型**: Qwen/Qwen-Video-PixelRefiner")
        report_lines.append(f"- **系统**: {cfg_run.system}")
        report_lines.append(f"- **输入分辨率**: 480p ({runtime.input_height*8}×{runtime.input_width*8})")
        report_lines.append(f"- **输出分辨率**: {cfg_run.sr_tag} ({runtime.output_height*8}×{runtime.output_width*8})")
        report_lines.append(f"- **Sequence**: {result.output_sequence_length} (output)")
        report_lines.append(f"- **步数**: {result.num_inference_steps}")
        report_lines.append(f"- **窗口大小**: {runtime.window_size}")
        report_lines.append(f"- **并行**: num_gpus={cfg_run.num_gpus} fsdp={cfg_run.fsdp} "
                           f"sp={cfg_run.sp} vae_parallel={cfg_run.vae_parallel}\n")

        # End-to-end latency
        report_lines.append("## 端到端延迟\n")
        report_lines.append("| 组件 | 延迟 (ms) | 占比 |")
        report_lines.append("|------|----------|------|")

        dit_ms = result.per_step_ms * result.num_inference_steps
        for op_name, op_ms in sorted(result.step_breakdown_ms.items(), key=lambda x: -x[1]):
            total_op_ms = op_ms * result.num_inference_steps
            pct = total_op_ms / result.total_ms * 100 if result.total_ms > 0 else 0
            report_lines.append(f"| {op_name} | {total_op_ms:.1f} | {pct:.1f}% |")

        # Communication
        for comm_name, comm_ms in result.comm_breakdown_ms.items():
            total_comm_ms = comm_ms * result.num_inference_steps
            pct = total_comm_ms / result.total_ms * 100 if result.total_ms > 0 else 0
            report_lines.append(f"| {comm_name} | {total_comm_ms:.1f} | {pct:.1f}% |")

        # Constants
        for const_name, const_ms in result.constants_ms.items():
            pct = const_ms / result.total_ms * 100 if result.total_ms > 0 else 0
            report_lines.append(f"| {const_name} | {const_ms:.1f} | {pct:.1f}% |")

        report_lines.append(f"| **总计** | **{result.total_ms:.1f}** | **100%** |")
        report_lines.append("")

        # Memory
        if result.memory:
            mem = result.memory
            report_lines.append("## 显存使用\n")
            report_lines.append(f"| 项目 | 用量 |")
            report_lines.append(f"|------|------|")
            report_lines.append(f"| 权重 (FSDP={cfg_run.fsdp}) | {mem.weight_bytes/1e9:.2f} GB |")
            report_lines.append(f"| 激活 (SP={cfg_run.sp}) | {mem.activation_bytes/1e9:.2f} GB |")
            report_lines.append(f"| 通信缓冲 | {mem.comm_buffer_bytes/1e9:.2f} GB |")
            report_lines.append(f"| VAE 峰值 | {mem.vae_peak_bytes/1e9:.2f} GB |")
            report_lines.append(f"| **总计** | **{mem.total_gib:.2f} GiB** |")
            report_lines.append(f"| 容量 | {mem.capacity_gib:.2f} GiB |")
            report_lines.append(f"| 状态 | {'✅ OK' if mem.fits else '❌ OOM'} |")
            report_lines.append(f"| 余量 | {mem.oom_margin_gib:.2f} GiB |")
            report_lines.append("")

        # Per-op
        if cfg_run.show_per_op:
            report_lines.append(_render_per_op(run, top_k=cfg_run.top_k))

    # Write report
    report = "\n".join(report_lines)
    if cfg.report:
        Path(cfg.report).write_text(report)
        logger.info(f"Report written to {cfg.report}")
    else:
        print(report)

    # Write JSON
    if cfg.json:
        json_data = []
        for run in runs:
            result = run["result"]
            json_data.append({
                "system": run["config"].system,
                "sr_tag": run["config"].sr_tag,
                "total_ms": result.total_ms,
                "per_step_ms": result.per_step_ms,
                "num_steps": result.num_inference_steps,
                "step_breakdown_ms": result.step_breakdown_ms,
                "comm_breakdown_ms": result.comm_breakdown_ms,
                "constants_ms": result.constants_ms,
                "memory_gib": result.memory.total_gib if result.memory else None,
                "output_sequence_length": result.output_sequence_length,
            })
        Path(cfg.json).write_text(json.dumps(json_data, indent=2))
        logger.info(f"JSON written to {cfg.json}")


if __name__ == "__main__":
    main()
