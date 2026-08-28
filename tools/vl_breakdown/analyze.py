#!/usr/bin/env python3
# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
"""
VL (vision-language) breakdown analysis.

Combines an analytical vision-tower simulation (``sdk/vision.py``) with a
full LLM agg-mode simulation (``sdk/inference_session``) under a **shared
tracer** so the report shows vision + LLM ops side-by-side with correct
proportions.

Golden metrics: **tokens/GPU/s** + **total_ms**, with vision vs LLM split.

Examples:

    python -m tools.vl_breakdown.analyze \
        --system a100_sxm \
        --model Qwen/Qwen2.5-VL-7B-Instruct \
        --image-size 1024 1024 --num-images 1 \
        --isl 1024 --osl 256 \
        --show-per-op \
        --report vl_breakdown.md
"""

from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path

from tools.breakdown_core import (
    DB_MODE_MAP,
    QUANT_PRESETS,
    VLRun,
    VLRunConfig,
    _per_op_mean,
    render_vl_component_table,
    render_vl_config_section,
    render_vl_end_to_end,
    render_vl_executive_summary,
    render_vl_stage_summary,
    resolve_quant,
)

logger = logging.getLogger(__name__)


def _build_and_simulate(cfg: VLRunConfig):
    """Build vision + LLM simulation with shared tracer."""
    from aiconfigurator.sdk import common, config as sdk_config, models, perf_trace
    from aiconfigurator.sdk.backends.factory import get_backend
    from aiconfigurator.sdk.inference_session import InferenceSession
    from aiconfigurator.sdk.perf_database import get_database, get_latest_database_version
    from aiconfigurator.sdk.perf_trace import PerfTracer
    from aiconfigurator.sdk.vision import (
        VisionParallelConfig,
        VisionRuntimeConfig,
        build_vision_model,
        simulate_vision,
    )

    tracer = PerfTracer()

    # ① Vision stage
    vision_num_gpus = cfg.vision_tp * cfg.vision_fsdp
    vision_runtime = VisionRuntimeConfig(
        image_size=cfg.image_size,
        num_images=cfg.num_images,
        batch_size=cfg.batch_size,
        parallel=VisionParallelConfig(
            num_gpus=vision_num_gpus,
            tp_degree=cfg.vision_tp,
            fsdp_degree=cfg.vision_fsdp,
        ),
    )
    vision_model = build_vision_model(cfg.model, vision_runtime)
    vision_result = simulate_vision(vision_model, cfg.system, tracer=tracer)

    # ② LLM agg stage — augment ISL with visual tokens
    effective_isl = cfg.isl + vision_result.llm_tokens

    version = get_latest_database_version(cfg.system, cfg.backend)
    db = get_database(cfg.system, cfg.backend, version)
    db_mode = DB_MODE_MAP.get(cfg.db_mode, common.DatabaseMode.HYBRID)
    db.set_default_database_mode(db_mode)

    quant_resolved = resolve_quant(cfg.quant, {})
    mc = sdk_config.ModelConfig(
        tp_size=cfg.tp, pp_size=cfg.pp,
        attention_dp_size=cfg.dp,
        moe_tp_size=cfg.moe_tp, moe_ep_size=cfg.ep,
        **quant_resolved,
    )
    model_obj = models.get_model(cfg.model, mc, cfg.backend)
    backend = get_backend(cfg.backend)
    session = InferenceSession(model=model_obj, database=db, backend=backend)
    rc = sdk_config.RuntimeConfig(
        batch_size=cfg.batch_size,
        isl=effective_isl,
        osl=cfg.osl,
    )

    with perf_trace.trace(tracer, databases=[db]):
        summary = session.run_static(runtime_config=rc, mode="static_ctx")

    # Extract LLM TTFT from summary
    df = summary.get_summary_df()
    llm_ttft_ms = 0.0
    if df is not None and not df.empty:
        llm_ttft_ms = float(df.iloc[0].get("ttft", 0.0))

    vision_ms = vision_result.vision_ms
    total_ms = vision_ms + llm_ttft_ms

    return VLRun(
        cfg=cfg,
        vl_result=vision_result,
        tracer=tracer,
        vision_ms=vision_ms,
        llm_ms=llm_ttft_ms,
        total_ms=total_ms,
    )


def _render_per_op(run: VLRun, *, heading_level: int = 2, top_k: int = 0) -> str:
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
        e = None
        for entry in entries:
            if entry.op_name == op_name:
                e = entry
                break
        if e is None:
            continue
        lines.append(f"**`{op_name}`** ({e.op_class or '?'}) — **{ms:.4f} ms**\n")
        if e.inputs:
            inp_str = ", ".join(f"{k}={v}" for k, v in e.inputs.items())
            lines.append(f"- inputs: {inp_str}")
        if e.intermediates:
            inter_str = ", ".join(f"{k}={v}" for k, v in e.intermediates.items())
            lines.append(f"- intermediates: {inter_str}")
        lines.append("")
    return "\n".join(lines)


def _render_magic_numbers(run: VLRun, *, heading_level: int = 2) -> str:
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
        description="VL (vision-language) breakdown analysis",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--system", nargs="+", required=True)
    parser.add_argument("--model", required=True, help="VL model path (HF)")
    parser.add_argument("--image-size", nargs=2, type=int, default=[1024, 1024],
                        metavar=("H", "W"))
    parser.add_argument("--num-images", type=int, default=1)
    parser.add_argument("--isl", nargs="+", type=int, default=[1024],
                        help="Text ISL(s) to sweep")
    parser.add_argument("--osl", type=int, default=256)
    parser.add_argument("--batch-size", type=int, default=1)
    parser.add_argument("--num-gpus", type=int, default=None,
                        help="Shorthand: sets --tp and --vision-tp to this value")
    parser.add_argument("--tp", type=int, default=None)
    parser.add_argument("--pp", type=int, default=1)
    parser.add_argument("--dp", type=int, default=1)
    parser.add_argument("--ep", type=int, default=1)
    parser.add_argument("--moe-tp", type=int, default=1)
    parser.add_argument("--vision-tp", type=int, default=None)
    parser.add_argument("--vision-fsdp", type=int, default=1)
    parser.add_argument("--quant", default="fp8", choices=sorted(QUANT_PRESETS.keys()))
    parser.add_argument("--db-mode", nargs="+", default=["empirical"],
                        choices=sorted(DB_MODE_MAP.keys()))
    parser.add_argument("--backend", default="sglang")
    parser.add_argument("--show-per-op", action="store_true")
    parser.add_argument("--top-k", type=int, default=0)
    parser.add_argument("--report", type=str, default=None)
    parser.add_argument("--json", type=str, default=None)
    args = parser.parse_args()

    # --num-gpus shorthand: sets tp and vision_tp unless explicitly overridden
    if args.num_gpus is not None:
        if args.tp is None:
            args.tp = args.num_gpus
        if args.vision_tp is None:
            args.vision_tp = args.num_gpus
    if args.tp is None:
        args.tp = 1
    if args.vision_tp is None:
        args.vision_tp = 1

    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    import shlex
    cmd = "python -m tools.vl_breakdown.analyze " + " ".join(shlex.quote(a) for a in sys.argv[1:])

    runs: list[VLRun] = []
    failed: list[tuple[VLRunConfig, str]] = []
    sections: list[str] = [f"# VL 拆解分析\n\n```bash\n{cmd}\n```\n\n"]
    json_bundle: list[dict] = []

    for sys_name in args.system:
        for db_mode in args.db_mode:
            for isl in args.isl:
                cfg = VLRunConfig(
                    system=sys_name,
                    model=args.model,
                    image_size=tuple(args.image_size),
                    num_images=args.num_images,
                    isl=isl,
                    osl=args.osl,
                    batch_size=args.batch_size,
                    tp=args.tp,
                    pp=args.pp,
                    dp=args.dp,
                    ep=args.ep,
                    moe_tp=args.moe_tp,
                    vision_tp=args.vision_tp,
                    vision_fsdp=args.vision_fsdp,
                    quant=args.quant,
                    db_mode=db_mode,
                    backend=args.backend,
                )
                logger.info("Running VL simulation: %s", cfg.describe())
                try:
                    run = _build_and_simulate(cfg)
                except ZeroDivisionError:
                    reason = f"不支持 {args.quant.upper()}"
                    logger.warning("%s ISL=%d: %s", sys_name, isl, reason)
                    failed.append((cfg, reason))
                    continue
                except Exception as exc:
                    logger.error("Failed for %s ISL=%d: %s", sys_name, isl, exc)
                    failed.append((cfg, str(exc)))
                    continue

                runs.append(run)

    # Executive summary
    summary_sections: list[str] = []
    if runs or failed:
        summary_sections.append(render_vl_executive_summary(
            runs, heading_level=1, failed=failed,
        ))

    # Per-run detailed breakdown
    per_run_blocks: list[str] = []
    multi_system = len(args.system) > 1
    for run in runs:
        blk: list[str] = []
        head = 2 if multi_system else 1
        if multi_system:
            blk.append(f"\n# 系统 `{run.cfg.system}` 详细拆解\n")
        blk.append(render_vl_config_section(run, heading_level=head + 1))
        blk.append(render_vl_end_to_end(run, heading_level=head + 1))
        blk.append(render_vl_stage_summary(run, heading_level=head + 1))
        blk.append(render_vl_component_table(run, heading_level=head + 1))
        if args.show_per_op:
            blk.append(_render_per_op(run, heading_level=head + 1, top_k=args.top_k))
        blk.append(_render_magic_numbers(run, heading_level=head + 1))
        per_run_blocks.append("".join(blk))

        if args.json:
            num_gpus = max(1, run.cfg.tp * run.cfg.pp * run.cfg.dp)
            total_tokens = run.cfg.batch_size * run.cfg.osl
            total_s = run.total_ms / 1000.0
            tsg = total_tokens / max(total_s, 1e-9) / num_gpus
            json_bundle.append({
                "config": {k: v for k, v in run.cfg.__dict__.items()},
                "result": {
                    "vision_ms": run.vision_ms,
                    "llm_ms": run.llm_ms,
                    "total_ms": run.total_ms,
                    "tokens_per_gpu_per_s": tsg,
                    "visual_tokens_for_llm": run.vl_result.llm_tokens,
                },
                "trace": [e.to_dict() for e in run.tracer.entries],
            })

    report_md = sections[0] + "".join(summary_sections) + "".join(per_run_blocks)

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
