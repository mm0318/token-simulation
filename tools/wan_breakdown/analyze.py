#!/usr/bin/env python3
# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
"""
WAN DiT (video diffusion) breakdown analysis.

Runs :func:`aiconfigurator.sdk.wan.simulate` under :mod:`perf_trace` and renders
a Markdown report where every per-op number comes from the analytical roofline
+ NCCL empirical lookups. Golden metric: **frames/GPU/s**.

Examples:

    python -m tools.wan_breakdown.analyze \
        --system h100_sxm \
        --model Wan-AI/Wan2.2-I2V-A14B \
        --frames 81 --height 720 --width 1280 \
        --sample-steps 40 --cfg-factor 2 \
        --num-gpus 8 \
        --show-per-op \
        --report wan_breakdown.md
"""

from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path

from tools.breakdown_core import (
    WanRun,
    WanRunConfig,
    _per_op_mean,
    render_wan_component_table,
    render_wan_config_section,
    render_wan_end_to_end,
    render_wan_executive_summary,
)

logger = logging.getLogger(__name__)


def _build_and_simulate(cfg: WanRunConfig):
    """Build model and run simulation with tracer."""
    from aiconfigurator.sdk.perf_trace import PerfTracer
    from aiconfigurator.sdk.wan import (
        WanParallelConfig,
        WanRuntimeConfig,
        build_model,
        simulate,
    )

    par = WanParallelConfig(
        num_gpus=cfg.num_gpus,
        fsdp_degree=cfg.fsdp,
        sp_degree=cfg.sp,
        tp_degree=cfg.tp,
        pp_degree=cfg.pp,
        cfg_parallel=cfg.cfg_parallel,
    )
    runtime = WanRuntimeConfig(
        frames=cfg.frames,
        height=cfg.height,
        width=cfg.width,
        sample_steps=cfg.sample_steps,
        cfg_factor=cfg.cfg_factor,
        flop_efficiency=cfg.flop_efficiency,
        mem_bw_efficiency=cfg.mem_bw_efficiency,
        parallel=par,
    )
    model = build_model(cfg.model, runtime)
    tracer = PerfTracer()
    result = simulate(model, cfg.system, tracer=tracer)

    return WanRun(
        cfg=cfg,
        result=result,
        tracer=result.tracer or tracer,
        memory=result.memory,
    )


def _render_per_op(run: WanRun, *, heading_level: int = 2, top_k: int = 0) -> str:
    """Render per-op derivation table from WAN tracer entries."""
    entries = run.tracer.entries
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
            for entry in entries:
                if entry.op_name == op_name:
                    e = entry
                    break
        if e is None:
            continue
        lines.append(f"**`{op_name}`** ({e.op_class or '?'}) — **{ms:.4f} ms/step**\n")
        if e.inputs:
            inp_str = ", ".join(f"{k}={v}" for k, v in e.inputs.items())
            lines.append(f"- inputs: {inp_str}")
        if e.intermediates:
            inter_str = ", ".join(f"{k}={v}" for k, v in e.intermediates.items())
            lines.append(f"- intermediates: {inter_str}")
        if e.formula:
            form_str = ", ".join(f"{k}: `{v}`" for k, v in e.formula.items())
            lines.append(f"- formula: {form_str}")
        lines.append("")
    return "\n".join(lines)


def _render_magic_numbers(run: WanRun, *, heading_level: int = 2) -> str:
    """Render hardware constants from tracer entries."""
    entries = run.tracer.entries
    if not entries:
        return ""
    hw_vals: dict[str, set] = {}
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


def main():
    parser = argparse.ArgumentParser(
        description="WAN DiT video-generation breakdown analysis",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--system", nargs="+", required=True, help="System(s)")
    parser.add_argument("--model", required=True, help="WAN model path (HF)")
    parser.add_argument("--frames", type=int, default=81)
    parser.add_argument("--height", type=int, default=720)
    parser.add_argument("--width", type=int, default=1280)
    parser.add_argument("--sample-steps", type=int, default=40)
    parser.add_argument("--cfg-factor", type=int, default=1)
    parser.add_argument("--num-gpus", type=int, default=1,
                        help="GPU count; auto-sets --fsdp to this value")
    parser.add_argument("--sp", type=int, default=None)
    parser.add_argument("--fsdp", type=int, default=None)
    parser.add_argument("--tp", type=int, default=1)
    parser.add_argument("--pp", type=int, default=1)
    parser.add_argument("--cfg-parallel", action="store_true")
    parser.add_argument("--flop-efficiency", type=float, default=0.5)
    parser.add_argument("--mem-bw-efficiency", type=float, default=0.8)
    parser.add_argument("--show-per-op", action="store_true", help="Show per-op derivation")
    parser.add_argument("--top-k", type=int, default=0, help="Show top-K ops only")
    parser.add_argument("--report", type=str, default=None, help="Output markdown path")
    parser.add_argument("--json", type=str, default=None, help="Output JSON path")
    args = parser.parse_args()

    # --num-gpus shorthand: auto-sets --fsdp unless explicitly overridden
    if args.fsdp is None:
        args.fsdp = args.num_gpus
    if args.sp is None:
        args.sp = 1

    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    import shlex
    cmd = "python -m tools.wan_breakdown.analyze " + " ".join(shlex.quote(a) for a in sys.argv[1:])

    runs: list[WanRun] = []
    sections: list[str] = []
    json_bundle: list[dict] = []

    sections.append(f"# WAN DiT 拆解分析\n\n```bash\n{cmd}\n```\n\n")

    for sys_name in args.system:
        cfg = WanRunConfig(
            system=sys_name,
            model=args.model,
            frames=args.frames,
            height=args.height,
            width=args.width,
            sample_steps=args.sample_steps,
            cfg_factor=args.cfg_factor,
            num_gpus=args.num_gpus,
            sp=args.sp,
            fsdp=args.fsdp,
            tp=args.tp,
            pp=args.pp,
            cfg_parallel=args.cfg_parallel,
            flop_efficiency=args.flop_efficiency,
            mem_bw_efficiency=args.mem_bw_efficiency,
        )
        logger.info("Running WAN simulation: %s", cfg.describe())
        try:
            run = _build_and_simulate(cfg)
        except Exception as exc:
            logger.error("Failed for %s: %s", sys_name, exc)
            sections.append(f"\n## 运行失败: `{sys_name}`\n\n`{exc}`\n")
            continue

        runs.append(run)

    # Executive summary (multi-system)
    summary_sections: list[str] = []
    if runs:
        summary_sections.append(render_wan_executive_summary(runs, heading_level=1))

    # Per-system detailed breakdown
    per_system: list[str] = []
    multi_system = len(args.system) > 1
    for run in runs:
        blk: list[str] = []
        head = 2 if multi_system else 1
        if multi_system:
            blk.append(f"\n# 系统 `{run.cfg.system}` 详细拆解\n")
        blk.append(render_wan_config_section(run, heading_level=head + 1))
        blk.append(render_wan_end_to_end(run, heading_level=head + 1))
        blk.append(render_wan_component_table(run, heading_level=head + 1))
        if args.show_per_op:
            blk.append(_render_per_op(run, heading_level=head + 1, top_k=args.top_k))
        blk.append(_render_magic_numbers(run, heading_level=head + 1))
        per_system.append("".join(blk))

        if args.json:
            mem = run.memory
            mem_dict = {
                "total_gib":    float(getattr(mem, "total_gib", 0) or 0) if mem is not None else 0.0,
                "capacity_gib": float(getattr(mem, "capacity_gib", 0) or 0) if mem is not None else 0.0,
            }
            json_bundle.append({
                "config": cfg.__dict__,
                "result": {
                    "total_ms": run.result.total_ms,
                    "per_step_ms": run.result.per_step_ms,
                    "step_breakdown_ms": run.result.step_breakdown_ms,
                    "constants_ms": run.result.constants_ms,
                    "comm_breakdown_ms": run.result.comm_breakdown_ms,
                    "pp_boundary_ms": run.result.pp_boundary_ms,
                    "frames_per_gpu_per_s": run.cfg.frames / (run.result.total_ms / 1000.0) / max(1, run.cfg.num_gpus),
                },
                "memory": mem_dict,
                "trace": [e.to_dict() for e in run.tracer.entries],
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
