#!/usr/bin/env python3
# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
"""
HH (Qwen-Video) DiT + VAE breakdown analysis.

Runs :func:`aiconfigurator.sdk.qwenvideo.simulate` under :mod:`perf_trace` and renders
a Markdown report where every per-op number comes from the analytical roofline
+ NCCL empirical lookups. Golden metric: **videos/GPU/s**.

Triple-Stream Joint Attention: Video (143K) + Text (2K) + Audio (189) tokens
are concatenated and processed by unified self-attention with Ulysses SP.

Examples:

    python -m tools.hh_breakdown.analyze \
        --system h100_sxm \
        --model Qwen/Qwen-Video \
        --frames 361 --height 480 --width 848 \
        --num-steps 50 \
        --num-gpus 8 --fsdp 2 --sp 4 \
        --show-per-op \
        --report hh_breakdown.md

    # Multi-system comparison
    python -m tools.hh_breakdown.analyze \
        --system h100_sxm h20 rtx_pro_5000 \
        --model Qwen/Qwen-Video \
        --frames 361 --height 480 --width 848 \
        --num-steps 50 \
        --num-gpus 8 --fsdp 2 --sp 4 \
        --report results/hh_comparison.md
"""

from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path

logger = logging.getLogger(__name__)


def _build_and_simulate(cfg):
    """Build Qwen-Video model and run simulation with tracer."""
    from aiconfigurator.sdk.perf_trace import PerfTracer
    from aiconfigurator.sdk.qwenvideo import (
        QwenVideoParallelConfig,
        QwenVideoRuntimeConfig,
        build_model,
        simulate,
    )

    par = QwenVideoParallelConfig(
        num_gpus=cfg.num_gpus,
        fsdp_degree=cfg.fsdp,
        sp_degree=cfg.sp,
        cfg_parallel=cfg.cfg_parallel,
        vae_parallel_degree=cfg.vae_parallel,
    )
    runtime = QwenVideoRuntimeConfig(
        frames=cfg.frames,
        height=cfg.height,
        width=cfg.width,
        sample_aud_length=cfg.sample_aud_length,
        num_inference_steps=cfg.num_steps,
        max_sequence_length=cfg.max_seq_len,
        flop_efficiency=cfg.flop_efficiency,
        mem_bw_efficiency=cfg.mem_bw_efficiency,
        vae_simulation_mode=cfg.vae_simulation_mode,
        vae_encode_ms=cfg.vae_encode_ms,
        vae_decode_ms=cfg.vae_decode_ms,
        vae_tile_overhead_factor=cfg.vae_tile_overhead,
        text_encoder_ms=cfg.text_encoder_ms,
        fsdp_overlap_ratio=cfg.fsdp_overlap,
        parallel=par,
    )
    model = build_model(cfg.model, runtime)
    tracer = PerfTracer()
    result = simulate(model, cfg.system, tracer=tracer)

    return {
        "cfg": cfg,
        "result": result,
        "tracer": result.tracer or tracer,
        "memory": result.memory,
    }


def _per_op_mean(entries):
    """Group tracer entries by op_name, compute mean final_ms."""
    from collections import defaultdict

    by_op = defaultdict(lambda: {"final_ms_sum": 0.0, "count": 0, "representative": None})
    for e in entries:
        key = e.op_name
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
    entries = run["tracer"].entries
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


def _render_magic_numbers(run, *, heading_level=2):
    """Render hardware constants from tracer entries."""
    entries = run["tracer"].entries
    if not entries:
        return ""
    hw_vals = {}
    for e in entries:
        for k, v in e.hw.items():
            hw_vals.setdefault(k, set()).add(v)

    if not hw_vals:
        return ""

    lines = [f"{'#' * heading_level} 硬件常量\n"]
    lines.append("| 常量 | 值 |")
    lines.append("|---|---|")
    for k in sorted(hw_vals.keys()):
        vals = hw_vals[k]
        if len(vals) == 1:
            v = next(iter(vals))
            if isinstance(v, float) and v >= 1e9:
                lines.append(f"| {k} | {v:.3e} |")
            else:
                lines.append(f"| {k} | {v} |")
        else:
            lines.append(f"| {k} | {sorted(vals)} |")
    lines.append("")
    return "\n".join(lines)


def _render_executive_summary(runs, *, heading_level=1):
    """Render multi-system comparison table."""
    if not runs:
        return ""

    lines = [f"{'#' * heading_level} 执行总结\n"]
    lines.append("| 系统 | 总延迟 (s) | 每步 (ms) | 显存 (GB) | 策略 |")
    lines.append("|------|-----------|----------|----------|------|")

    for run in runs:
        cfg = run["cfg"]
        result = run["result"]
        mem = run["memory"]
        par = cfg.describe_parallel()
        lines.append(
            f"| {cfg.system} "
            f"| {result.total_ms/1000:.1f} "
            f"| {result.per_step_ms:.1f} "
            f"| {mem.total_gib:.1f}/{mem.capacity_gib:.1f} "
            f"| {par} |"
        )
    lines.append("")
    return "\n".join(lines)


def _render_config_section(run, *, heading_level=2):
    """Render workload + parallel config."""
    cfg = run["cfg"]
    result = run["result"]
    runtime_cfg = result.total_sequence_length

    lines = [f"{'#' * heading_level} 配置\n"]
    lines.append(f"- **模型**: {cfg.model}")
    lines.append(f"- **系统**: {cfg.system}")
    lines.append(f"- **分辨率**: {cfg.width}x{cfg.height}x{cfg.frames}")
    lines.append(f"- **Sequence**: {runtime_cfg} (video+text+audio)")
    lines.append(f"- **步数**: {cfg.num_steps}")
    lines.append(f"- **并行**: {cfg.describe_parallel()}")
    lines.append("")
    return "\n".join(lines)


def _render_end_to_end(run, *, heading_level=2):
    """Render end-to-end latency breakdown."""
    result = run["result"]

    lines = [f"{'#' * heading_level} 端到端延迟\n"]
    lines.append(f"| 组件 | 延迟 (ms) | 占比 |")
    lines.append("|------|----------|------|")

    # DiT steps
    dit_ms = result.per_step_ms * result.num_inference_steps * result.cfg_factor
    dit_pct = dit_ms / result.total_ms * 100 if result.total_ms > 0 else 0
    lines.append(f"| DiT ({result.num_inference_steps} steps × CFG×{result.cfg_factor}) | {dit_ms:.1f} | {dit_pct:.1f}% |")

    # Per-step breakdown
    for op, ms in result.step_breakdown_ms.items():
        ms_total = ms * result.num_inference_steps * result.cfg_factor
        pct = ms_total / result.total_ms * 100 if result.total_ms > 0 else 0
        lines.append(f"|   {op} | {ms_total:.1f} | {pct:.1f}% |")

    # Communication
    if any(v > 0 for v in result.comm_breakdown_ms.values()):
        for op, ms in result.comm_breakdown_ms.items():
            ms_total = ms * result.num_inference_steps * result.cfg_factor
            pct = ms_total / result.total_ms * 100 if result.total_ms > 0 else 0
            lines.append(f"|   {op} | {ms_total:.1f} | {pct:.1f}% |")

    # Constants
    for op, ms in result.constants_ms.items():
        if ms > 0:
            pct = ms / result.total_ms * 100 if result.total_ms > 0 else 0
            lines.append(f"| {op} | {ms:.1f} | {pct:.1f}% |")

    # Total
    lines.append(f"| **Total** | **{result.total_ms:.1f}** | **100%** |")
    lines.append("")
    return "\n".join(lines)


class QwenVideoRunConfig:
    """Configuration for one Qwen-Video simulation run."""

    def __init__(self, **kwargs):
        self.system = kwargs["system"]
        self.model = kwargs.get("model", "Qwen/Qwen-Video")
        self.frames = kwargs.get("frames", 361)
        self.height = kwargs.get("height", 480)
        self.width = kwargs.get("width", 848)
        self.sample_aud_length = kwargs.get("sample_aud_length", 189)
        self.num_steps = kwargs.get("num_steps", 50)
        self.max_seq_len = kwargs.get("max_seq_len", 2048)
        self.num_gpus = kwargs.get("num_gpus", 1)
        self.fsdp = kwargs.get("fsdp", 1)
        self.sp = kwargs.get("sp", 1)
        self.cfg_parallel = kwargs.get("cfg_parallel", False)
        self.vae_parallel = kwargs.get("vae_parallel", 1)
        self.flop_efficiency = kwargs.get("flop_efficiency", 0.5)
        self.mem_bw_efficiency = kwargs.get("mem_bw_efficiency", 0.8)
        self.vae_simulation_mode = kwargs.get("vae_mode", "constant")
        self.vae_encode_ms = kwargs.get("vae_encode_ms", 150.0)
        self.vae_decode_ms = kwargs.get("vae_decode_ms", 350.0)
        self.vae_tile_overhead = kwargs.get("vae_tile_overhead", 1.15)
        self.text_encoder_ms = kwargs.get("text_encoder_ms", 50.0)
        self.fsdp_overlap = kwargs.get("fsdp_overlap", 0.85)

    def describe(self) -> str:
        return (f"system={self.system} model={self.model} "
                f"{self.width}x{self.height}x{self.frames} "
                f"steps={self.num_steps} gpus={self.num_gpus} "
                f"fsdp={self.fsdp} sp={self.sp} cfg_par={self.cfg_parallel}")

    def describe_parallel(self) -> str:
        return (f"num_gpus={self.num_gpus} fsdp={self.fsdp} sp={self.sp} "
                f"cfg_parallel={self.cfg_parallel}")


def main():
    parser = argparse.ArgumentParser(
        description="HH (Qwen-Video) DiT + VAE breakdown analysis",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--system", nargs="+", required=True, help="System(s)")
    parser.add_argument("--model", default="Qwen/Qwen-Video", help="Model path")
    parser.add_argument("--frames", type=int, default=361, help="Number of frames")
    parser.add_argument("--height", type=int, default=480, help="Video height")
    parser.add_argument("--width", type=int, default=848, help="Video width")
    parser.add_argument("--sample-aud-length", type=int, default=189, help="Audio latent seq length")
    parser.add_argument("--num-steps", type=int, default=50, help="Denoising steps")
    parser.add_argument("--max-seq-len", type=int, default=2048, help="Max prompt seq length")
    parser.add_argument("--num-gpus", type=int, default=1, help="GPU count")
    parser.add_argument("--fsdp", type=int, default=None, help="FSDP degree (default: num_gpus)")
    parser.add_argument("--sp", type=int, default=None, help="Ulysses SP degree (default: 1)")
    parser.add_argument("--cfg-parallel", action="store_true", help="Enable CFG parallel")
    parser.add_argument("--vae-parallel", type=int, default=1, help="VAE parallel degree (tile distribution)")
    parser.add_argument("--flop-efficiency", type=float, default=0.5, help="Compute efficiency [0,1]")
    parser.add_argument("--mem-bw-efficiency", type=float, default=0.8, help="Memory BW efficiency [0,1]")
    parser.add_argument("--vae-encode-ms", type=float, default=150.0, help="VAE encode latency (ms, constant mode)")
    parser.add_argument("--vae-decode-ms", type=float, default=350.0, help="VAE decode latency (ms, constant mode)")
    parser.add_argument("--vae-mode", choices=["constant", "roofline"], default="constant",
                        help="VAE simulation mode: constant (default) or roofline")
    parser.add_argument("--vae-tile-overhead", type=float, default=1.15, help="VAE tile overhead factor")
    parser.add_argument("--text-encoder-ms", type=float, default=50.0, help="Text Encoder latency (ms)")
    parser.add_argument("--fsdp-overlap", type=float, default=0.85, help="FSDP comm/compute overlap ratio")
    parser.add_argument("--show-per-op", action="store_true", help="Show per-op derivation")
    parser.add_argument("--top-k", type=int, default=0, help="Show top-K ops only")
    parser.add_argument("--report", type=str, default=None, help="Output markdown path")
    parser.add_argument("--json", type=str, default=None, help="Output JSON path")
    args = parser.parse_args()

    # Auto-set defaults
    if args.fsdp is None:
        args.fsdp = args.num_gpus
    if args.sp is None:
        args.sp = 1

    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    import shlex
    cmd = "python -m tools.hh_breakdown.analyze " + " ".join(shlex.quote(a) for a in sys.argv[1:])

    runs = []
    sections = []
    json_bundle = []

    sections.append(f"# HH (Qwen-Video) 拆解分析\n\n```bash\n{cmd}\n```\n\n")

    for sys_name in args.system:
        cfg = QwenVideoRunConfig(
            system=sys_name,
            model=args.model,
            frames=args.frames,
            height=args.height,
            width=args.width,
            sample_aud_length=args.sample_aud_length,
            num_steps=args.num_steps,
            max_seq_len=args.max_seq_len,
            num_gpus=args.num_gpus,
            fsdp=args.fsdp,
            sp=args.sp,
            cfg_parallel=args.cfg_parallel,
            flop_efficiency=args.flop_efficiency,
            mem_bw_efficiency=args.mem_bw_efficiency,
            vae_mode=args.vae_mode,
            vae_encode_ms=args.vae_encode_ms,
            vae_decode_ms=args.vae_decode_ms,
            vae_tile_overhead=args.vae_tile_overhead,
            text_encoder_ms=args.text_encoder_ms,
            fsdp_overlap=args.fsdp_overlap,
        )
        logger.info("Running Qwen-Video simulation: %s", cfg.describe())
        try:
            run = _build_and_simulate(cfg)
        except Exception as exc:
            logger.error("Failed for %s: %s", sys_name, exc)
            sections.append(f"\n## 运行失败: `{sys_name}`\n\n`{exc}`\n")
            continue

        runs.append(run)

    # Executive summary (multi-system)
    summary_sections = []
    if runs:
        summary_sections.append(_render_executive_summary(runs, heading_level=1))

    # Per-system detailed breakdown
    per_system = []
    multi_system = len(args.system) > 1
    for run in runs:
        blk = []
        head = 2 if multi_system else 1
        if multi_system:
            blk.append(f"\n# 系统 `{run['cfg'].system}` 详细拆解\n")
        blk.append(_render_config_section(run, heading_level=head + 1))
        blk.append(_render_end_to_end(run, heading_level=head + 1))
        if args.show_per_op:
            blk.append(_render_per_op(run, heading_level=head + 1, top_k=args.top_k))
        blk.append(_render_magic_numbers(run, heading_level=head + 1))
        per_system.append("".join(blk))

        if args.json:
            # 按 op_class 聚合 DiT 算子延迟（排除 VAE/Comm/TextEnc 类别）
            dit_op_breakdown_ms = {}
            try:
                steps = run["result"].num_inference_steps
                cfg_f = run["result"].cfg_factor
                for e in run["tracer"].entries:
                    cls = e.op_class or "unknown"
                    name = e.op_name or ""
                    # 排除非 DiT 类别
                    lname = name.lower()
                    if any(tag in lname for tag in ("vae", "comm", "text_encoder", "text_enc")):
                        continue
                    dit_op_breakdown_ms[cls] = dit_op_breakdown_ms.get(cls, 0.0) + float(e.final_ms) * steps * cfg_f
                dit_op_breakdown_ms = {k: round(v, 4) for k, v in dit_op_breakdown_ms.items()}
            except Exception:
                dit_op_breakdown_ms = {}

            mem = run.get("memory")
            mem_dict = {
                "total_gib":    float(getattr(mem, "total_gib", 0) or 0) if mem is not None else 0.0,
                "capacity_gib": float(getattr(mem, "capacity_gib", 0) or 0) if mem is not None else 0.0,
            }

            json_bundle.append({
                "config": vars(run["cfg"]),
                "result": {
                    "total_ms": run["result"].total_ms,
                    "per_step_ms": run["result"].per_step_ms,
                    "step_breakdown_ms": run["result"].step_breakdown_ms,
                    "constants_ms": run["result"].constants_ms,
                    "comm_breakdown_ms": run["result"].comm_breakdown_ms,
                    "cfg_factor": run["result"].cfg_factor,
                    "num_inference_steps": run["result"].num_inference_steps,
                    "total_sequence_length": run["result"].total_sequence_length,
                    "dit_op_breakdown_ms": dit_op_breakdown_ms,
                    "videos_per_gpu_per_s": 1 / (run["result"].total_ms / 1000.0) / max(1, run["cfg"].num_gpus),
                },
                "memory": mem_dict,
                "trace": [e.to_dict() for e in run["tracer"].entries],
            })

    report_md = sections[0] + "".join(summary_sections) + "".join(per_system)

    if args.report:
        Path(args.report).write_text(report_md)
        print(f"Wrote {args.report}  ({len(report_md)} bytes)")
    else:
        sys.stdout.write(report_md)

    if args.json:
        Path(args.json).write_text(
            json.dumps(json_bundle, indent=2, ensure_ascii=False, default=str)
        )
        print(f"Wrote {args.json}  ({len(json_bundle)} run(s))")


if __name__ == "__main__":
    main()
