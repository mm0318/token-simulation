#!/usr/bin/env python3
# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
"""
Decode-only breakdown analysis, driven entirely by the SDK's own trace hook.

Runs :meth:`InferenceSession.run_static` in ``static_gen`` mode under
:mod:`aiconfigurator.sdk.perf_trace` and renders a Markdown report where every
per-op number comes from the SDK's :class:`PerfDatabase` query methods. No
separate roofline lives in this file.

Examples:

    # Single run with batch sweep + max-BS OOM search
    python -m tools.decode_breakdown.analyze \
        --system h20 --model Qwen/Qwen3.5-397B-A17B \
        --tp 1 --dp 8 --ep 8 --quant fp8 --db-mode sol \
        --isl 4000 --osl 2000 --batch-sweep 1 32 128 237 \
        --report decode_analysis.md

    # TPOT SLO: find max per-DP-rank batch size meeting the SLO
    python -m tools.decode_breakdown.analyze \
        --system h20 --model Qwen/Qwen3.5-397B-A17B \
        --tp 1 --dp 8 --ep 8 --quant fp8 --db-mode sol \
        --isl 4000 --osl 2000 --tpot-slo 50
"""

from __future__ import annotations

import argparse
import json
import logging
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from tools.breakdown_core import (
    DB_MODE_MAP,
    QUANT_PRESETS,
    RunConfig,
    best_parallel_for_system,
    best_quant_for_system,
    flops_breakdown_by_category,
    flops_breakdown_by_component,
    quant_override_choices,
    render_comm_vs_compute_summary,
    render_cross_system_comparison,
    render_decode_compact_summary,
    render_executive_summary,
    render_multi_isl_overview,
    render_per_isl_detailed_breakdown,
    render_report,
    run_phase,
    tps_from_flops,
)

logger = logging.getLogger(__name__)


def _tpot_for(run) -> float:
    """Extract TPOT (ms per output token) from a PhaseRun summary."""
    df = run.summary.get_summary_df()
    if df is None or df.empty:
        return 0.0
    return float(df.iloc[0]["tpot"])


def _summary_metrics(run) -> dict[str, float]:
    """Pull TPOT, tokens/s/gpu, seq/s etc. from a PhaseRun summary."""
    df = run.summary.get_summary_df()
    if df is None or df.empty:
        return {}
    row = df.iloc[0]
    return {
        "tpot_ms": float(row.get("tpot", 0.0)),
        "tokens_s_gpu": float(row.get("tokens/s/gpu", 0.0)),
        "tokens_s": float(row.get("tokens/s", 0.0)),
        "seq_s": float(row.get("seq/s", 0.0)),
        "seq_s_gpu": float(row.get("seq/s/gpu", 0.0)),
        "tokens_s_user": float(row.get("tokens/s/user", 0.0)),
    }


def _find_max_decode_batch(base_cfg: RunConfig, tpot_slo_ms: float | None, *, hi: int = 4096):
    """Binary-search the largest decode batch (per-DP rank) that satisfies
    both the SDK's OOM check and (optionally) the TPOT SLO.

    Returns ``(max_bs, best_run, limit_reason)`` where ``limit_reason`` is
    why max_bs+1 was rejected: ``"OOM"`` / ``"SLO"`` / ``"search_upper_bound"``
    (search ceiling was never hit by a rejection) / ``"no_fit"`` (bs=1
    already fails).
    """
    lo, best, best_run = 1, 0, None
    limit_reason = "no_fit"
    while lo <= hi:
        mid = (lo + hi) // 2
        try:
            run = run_phase(
                RunConfig(**{**base_cfg.__dict__, "batch_size": mid}),
                phase="decode",
                stride=max(1, base_cfg.osl // 8),
            )
        except Exception as exc:
            logger.debug("batch=%d failed: %s", mid, exc)
            if best > 0:
                limit_reason = "OOM"
            hi = mid - 1
            continue
        if run.oom:
            if best > 0:
                limit_reason = "OOM"
            hi = mid - 1
            continue
        if tpot_slo_ms is not None and _tpot_for(run) > tpot_slo_ms:
            if best > 0:
                limit_reason = "SLO"
            hi = mid - 1
            continue
        best = mid
        best_run = run
        lo = mid + 1
    if best > 0 and limit_reason == "no_fit":
        limit_reason = "search_upper_bound"
    return best, best_run, limit_reason


def main():
    parser = argparse.ArgumentParser(
        description="Decode-only breakdown (driven by SDK perf_trace, no external roofline).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--system", nargs="+", default=["h20"])
    parser.add_argument("--model", default="Qwen/Qwen3.5-397B-A17B")
    parser.add_argument("--isl", nargs="+", type=int, default=[4096])
    parser.add_argument("--osl", type=int, default=1024)
    parser.add_argument(
        "--kv-cache-hit-ratio", type=float, default=0.0,
        help=(
            "KV cache prefix hit ratio in [0, 1). Models the fraction of ISL "
            "that hits an existing prefix cache and therefore skips the "
            "context (prefill) phase. Internally translated to "
            "prefix = floor(isl * hit_ratio) and forwarded to the SDK as "
            "RuntimeConfig.prefix. ONLY affects context phase; decode keeps "
            "the full KV length so generation cost is unchanged. Default 0 "
            "(no prefix cache hit, fully equivalent to prior behavior)."
        ),
    )
    parser.add_argument("--tp", type=int, default=1)
    parser.add_argument("--moe-tp", type=int, default=1)
    parser.add_argument("--dp", type=int, default=1)
    parser.add_argument("--ep", type=int, default=1)
    parser.add_argument(
        "--best-parallel", action="store_true",
        help="Auto-set TP/DP/EP per system: MoE -> tp=1, dp=ep=scaleup_gpus; "
             "Dense -> tp=1 single GPU. Overrides --tp/--dp/--ep.",
    )
    parser.add_argument("--quant", default="fp8",
                        choices=list(QUANT_PRESETS) + ["best"],
                        help="Quant preset baseline. `best` picks the most "
                             "aggressive natively-supported preset per system "
                             "(B300 → nvfp4, H20 → fp8, …). Individual "
                             "dimensions can be overridden with "
                             "--gemm/moe/kvcache/fmha/comm-quant-mode.")
    # Fine-grained per-dimension overrides (aliases of `aiconfigurator cli estimate`).
    parser.add_argument("--gemm-quant-mode",    default=None,
                        choices=quant_override_choices("gemm_quant_mode"))
    parser.add_argument("--moe-quant-mode",     default=None,
                        choices=quant_override_choices("moe_quant_mode"))
    parser.add_argument("--kvcache-quant-mode", default=None,
                        choices=quant_override_choices("kvcache_quant_mode"))
    parser.add_argument("--fmha-quant-mode",    default=None,
                        choices=quant_override_choices("fmha_quant_mode"))
    parser.add_argument("--comm-quant-mode",    default=None,
                        choices=quant_override_choices("comm_quant_mode"))
    parser.add_argument("--db-mode", nargs="+", default=["hybrid"])
    parser.add_argument("--backend", default="sglang", choices=["trtllm", "vllm", "sglang"])
    parser.add_argument("--backend-version", default=None)
    parser.add_argument(
        "--enable-wideep",
        action=argparse.BooleanOptionalAction,
        default=False,
        help=(
            "Force DeepEP alltoall path. For sglang on SM>=100 "
            "(Hopper/Blackwell+) with EP>1, DeepEP is auto-enabled; "
            "this flag forces it on regardless of SM version. "
            "Routes MoE comm through query_moe_alltoall_normal/ll "
            "on sglang and TrtllmWideEPMoEDispatch on trtllm."
        ),
    )
    parser.add_argument("--batch-size", type=int, default=None,
                        help="Per-DP-rank batch size for the primary run. "
                             "Default: 1, OR the SLO-/memory-bounded max batch "
                             "if --tpot-slo or --find-max-batch is set.")
    parser.add_argument("--batch-sweep", type=int, nargs="+", default=None,
                        help="Run decode at each listed batch size and render one "
                             "Per-Op Derivation block per batch.")
    parser.add_argument("--tpot-slo", type=float, default=None,
                        help="TPOT SLO (ms). When set, the tool reports the largest "
                             "per-DP-rank batch that keeps TPOT ≤ SLO and also fits.")
    parser.add_argument("--find-max-batch", action="store_true",
                        help="Also report the OOM-bounded max per-DP-rank batch.")
    parser.add_argument(
        "--show-per-op",
        action="store_true",
        help=(
            "Include the 逐算子推导(Per-Op Derivation) section in each "
            "system's detailed block. OFF by default — that section is very "
            "verbose (one expanded formula sub-section per op). Use "
            "--top-k / --expand-all to control how many ops to expand when ON."
        ),
    )
    parser.add_argument("--top-k", type=int, default=10,
                        help="Top-K expensive ops to fully expand in Per-Op "
                             "Derivation (only used when --show-per-op is set).")
    parser.add_argument("--expand-all", action="store_true",
                        help="Expand every op in Per-Op Derivation "
                             "(only used when --show-per-op is set).")
    parser.add_argument("--stride", type=int, default=32,
                        help="Decode sweep stride (smaller = more accurate, slower).")
    parser.add_argument("--wordy", action="store_true",
                        help="Include verbose per-ISL and per-system detailed "
                             "breakdown sections. Default OFF for faster runs.")
    parser.add_argument("--flops-break-down", dest="flops_break_down",
                        action="store_true",
                        help="在报告中新增按组件/大类的 FLOPs 分解表 + 单卡 TPS 反推表。"
                             "JSON 输出一直携带 flops_breakdown/tps_from_flops 字段。")
    parser.add_argument("--report", default=None)
    parser.add_argument("--json", default=None)
    parser.add_argument("-v", "--verbose", action="store_true")
    args = parser.parse_args()

    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.WARNING)

    for m in args.db_mode:
        if m not in DB_MODE_MAP:
            parser.error(f"unknown --db-mode {m!r}; choose from {list(DB_MODE_MAP)}")

    if not (0.0 <= args.kv_cache_hit_ratio < 1.0):
        parser.error(
            f"--kv-cache-hit-ratio must be in [0, 1), got {args.kv_cache_hit_ratio}"
        )

    import shlex
    cmd = "python -m tools.decode_breakdown.analyze " + " ".join(shlex.quote(a) for a in sys.argv[1:])

    hit_pct_int = int(round(args.kv_cache_hit_ratio * 100))
    title_suffix = f" (KV cache hit={hit_pct_int}%)" if args.kv_cache_hit_ratio > 0 else ""
    hit_note = (
        f"\n> **KV cache hit ratio = {args.kv_cache_hit_ratio:.2f}** "
        f"→ prefix = floor(ISL × {args.kv_cache_hit_ratio:.2f}) tokens(每个 ISL 单独折算);"
        f"仅减少 prefill 计算量,decode KV 长度仍按完整序列计。\n\n"
        if args.kv_cache_hit_ratio > 0 else ""
    )
    sections: list[str] = [
        f"# Decode 拆解分析{title_suffix}\n\n```bash\n{cmd}\n```\n{hit_note}"
    ]
    json_bundle: list[dict] = []

    # master_runs accumulates every primary run across all
    # (db_mode, isl, system, batch) combinations so the top-of-report
    # executive summary / multi-ISL overview / per-ISL detailed breakdown
    # can aggregate across the whole sweep.
    master_runs: list = []

    multi_system = len(args.system) > 1

    # If the user gave --batch-sweep, those are the primary batches to render.
    # Otherwise we fall back to --batch-size; if that's also unset and any SLO
    # flag is on, we'll substitute max_bs per (sys, mode, isl) found below.
    user_set_primary_batch = args.batch_size is not None or args.batch_sweep is not None
    default_primary_bs = 1 if args.batch_size is None else args.batch_size

    failed: list[tuple] = []

    for db_mode in args.db_mode:
        for isl in args.isl:
            # Per (db_mode, isl): collect one primary-batch run per system so
            # we can diff them side-by-side.
            primary_runs: list = []
            primary_batches_per_sys: list[int] = []
            slo_info_per_sys: list[dict | None] = []
            all_per_system_blocks: list[str] = []

            def _run_one_system(sys_name: str):
                """Run a single GPU card's breakdown; returns (sys_name, block, slo_info, primary_run, bs0, sys_failed, err_msg)"""
                # Early skip if the system has no loadable perf database
                try:
                    from aiconfigurator.sdk.perf_database import (
                        get_database as _gd,
                        get_latest_database_version as _glv,
                    )
                    _v = args.backend_version or _glv(sys_name, args.backend)
                    if _gd(sys_name, args.backend, _v) is None:
                        return sys_name, None, None, None, 0, False, "无法加载 perf_database"
                except Exception as exc:
                    return sys_name, None, None, None, 0, False, str(exc)

                effective_quant = (best_quant_for_system(sys_name, args.backend,
                                                          args.backend_version)
                                   if args.quant == "best" else args.quant)
                if effective_quant == "float16":
                    return sys_name, None, None, None, 0, False, "float16_unsupported"

                if args.best_parallel:
                    par = best_parallel_for_system(
                        sys_name, args.model, args.backend, args.backend_version,
                    )
                    eff_tp, eff_dp, eff_ep = par["tp"], par["dp"], par["ep"]
                else:
                    eff_tp, eff_dp, eff_ep = args.tp, args.dp, args.ep

                # Translate hit ratio → prefix (in tokens) for THIS isl.
                # floor() so we never claim more prefix than we have ISL,
                # and the no-hit case (ratio=0) keeps prefix=0 identically.
                prefix_tokens = int(isl * args.kv_cache_hit_ratio)

                base_cfg = RunConfig(
                    system=sys_name, model=args.model,
                    tp=eff_tp, dp=eff_dp, ep=eff_ep, moe_tp=args.moe_tp, pp=1,
                    quant=effective_quant,
                    gemm_quant_mode=args.gemm_quant_mode,
                    moe_quant_mode=args.moe_quant_mode,
                    kvcache_quant_mode=args.kvcache_quant_mode,
                    fmha_quant_mode=args.fmha_quant_mode,
                    comm_quant_mode=args.comm_quant_mode,
                    db_mode=db_mode,
                    backend=args.backend, backend_version=args.backend_version,
                    isl=isl, osl=args.osl, batch_size=default_primary_bs,
                    prefix=prefix_tokens,
                    enable_wideep=args.enable_wideep,
                )

                max_bs = None
                best_run = None
                limit_reason = None
                tpot_slo_ms = args.tpot_slo
                if args.find_max_batch or tpot_slo_ms is not None:
                    try:
                        max_bs, best_run, limit_reason = _find_max_decode_batch(base_cfg, tpot_slo_ms)
                    except ZeroDivisionError:
                        return sys_name, None, None, None, 0, True, f"不支持 {effective_quant.upper()}"

                if args.batch_sweep is not None:
                    batches = args.batch_sweep
                    primary_bs_note = None
                elif user_set_primary_batch:
                    batches = [args.batch_size]
                    primary_bs_note = None
                elif max_bs:
                    batches = [max_bs]
                    primary_bs_note = (
                        f"（用户未指定 `--batch-size`,自动使用 SLO/显存下的 "
                        f"max_bs={max_bs} 作为主体报告 batch;要看 bs=1 请显式加 "
                        f"`--batch-size 1`。）"
                    )
                else:
                    batches = [1]
                    primary_bs_note = None

                sys_block: list[str] = []

                if max_bs is not None:
                    tag = (f"(TPOT ≤ {tpot_slo_ms} ms 约束)" if tpot_slo_ms is not None
                           else "(仅显存约束)")
                    head_level = 2 if multi_system else 1
                    hash_prefix = "#" * head_level
                    sub_prefix = "#" * (head_level + 1)
                    sys_block.append(
                        f"\n{hash_prefix} 最大 batch 与吞吐:"
                        f"`{sys_name}` / `{db_mode}` / ISL={isl}  {tag}\n\n"
                    )
                    if max_bs == 0 or best_run is None:
                        sys_block.append(
                            "**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。\n"
                            f"TPOT SLO = {tpot_slo_ms} ms 可能过紧,或者 batch=1 已经 OOM。\n"
                        )
                        slo_info = None
                    else:
                        metrics = _summary_metrics(best_run)
                        mem = best_run.memory
                        cap = best_run.mem_capacity_gib
                        global_bs = max_bs * args.dp
                        tpot_pass = tpot_slo_ms is None or metrics.get('tpot_ms', 0) <= tpot_slo_ms
                        sys_block.append(
                            f"- **每个 DP rank 最大 batch**:**{max_bs}**\n"
                            f"- **全局 batch**(DP={args.dp} × per-DP):**{global_bs}**\n\n"
                            f"{sub_prefix} 在 max_bs={max_bs} 时的吞吐 / 延时\n\n"
                            f"| 指标 | 数值 |\n|---|---|\n"
                            f"| 实测 TPOT | {metrics.get('tpot_ms', 0):.3f} ms  "
                            f"({'满足' if tpot_pass else '超出'} SLO) |\n"
                            f"| tokens/s/user(单请求吐字速度) | {metrics.get('tokens_s_user', 0):.2f} |\n"
                            f"| **tokens/s/gpu(单卡吞吐)** | **{metrics.get('tokens_s_gpu', 0):.1f}** |\n"
                            f"| tokens/s(整集群 / 单 decode worker) | {metrics.get('tokens_s', 0):.1f} |\n"
                            f"| seq/s(请求速率) | {metrics.get('seq_s', 0):.3f} |\n"
                            f"| seq/s/gpu | {metrics.get('seq_s_gpu', 0):.4f} |\n\n"
                            f"{sub_prefix} 在 max_bs={max_bs} 时的单卡显存\n\n"
                            f"| 组成 | GiB |\n|---|---|\n"
                            f"| 权重 weights     | {mem.get('weights', 0):.2f} |\n"
                            f"| KV cache         | {mem.get('kvcache', 0):.2f} |\n"
                            f"| 激活 activations | {mem.get('activations', 0):.2f} |\n"
                            f"| NCCL / 其他       | {mem.get('nccl', 0) + mem.get('others', 0):.2f} |\n"
                            f"| **合计**          | **{mem.get('total', 0):.2f}** / {cap:.1f} GiB |\n"
                        )
                        slo_info = {
                            "max_bs": max_bs,
                            "tpot_ms": metrics.get('tpot_ms', 0),
                            "tokens_s_gpu": metrics.get('tokens_s_gpu', 0),
                            "limit_reason": limit_reason,
                        }
                else:
                    slo_info = None

                first_run_for_sys = None
                sys_failed = False
                for bs in batches:
                    if best_run is not None and bs == max_bs:
                        run = best_run
                    else:
                        cfg = RunConfig(**{**base_cfg.__dict__, "batch_size": bs})
                        try:
                            run = run_phase(cfg, phase="decode", stride=args.stride)
                        except ZeroDivisionError:
                            return sys_name, None, None, None, 0, True, f"不支持 {effective_quant.upper()}"
                        except Exception as exc:
                            head_level = 2 if multi_system else 1
                            sys_block.append(
                                f"\n{'#' * head_level} 运行失败:{cfg.describe()}\n\n`{exc}`\n"
                            )
                            continue
                    if first_run_for_sys is None:
                        first_run_for_sys = run

                    sys_block.append("\n")
                    if primary_bs_note:
                        sys_block.append(f"> {primary_bs_note}\n\n")
                    sys_block.append(render_report(
                        run,
                        heading_level=2 if multi_system else 1,
                        top_k=args.top_k, expand_all=args.expand_all,
                        show_per_op=args.show_per_op,
                        show_flops_breakdown=args.flops_break_down,
                    ))
                    master_runs.append(run)

                    if args.json:
                        json_bundle.append({
                            "config": run.cfg.__dict__,
                            "summary": run.summary.get_summary_df().to_dict(orient="records"),
                            "memory": run.memory,
                            "oom": run.oom,
                            "flops_breakdown": flops_breakdown_by_component(run.tracer.entries),
                            "flops_by_category": flops_breakdown_by_category(run.tracer.entries),
                            "tps_from_flops": tps_from_flops(run),
                            "trace": [e.to_dict() for e in run.tracer.entries],
                        })

                if sys_failed:
                    return sys_name, None, None, None, 0, True, f"不支持 {effective_quant.upper()}"

                block = "".join(sys_block)
                if multi_system:
                    block = f"\n# 系统 `{sys_name}` 详细拆解\n" + block
                return sys_name, block, slo_info, first_run_for_sys, batches[0] if batches else 0, False, ""

            # 方案 B: Python 内 23 卡并发（ThreadPoolExecutor 因为 SDK 是纯 CPU/内存计算）
            with ThreadPoolExecutor(max_workers=len(args.system)) as pool:
                futures = {pool.submit(_run_one_system, s): s for s in args.system}
                for fut in as_completed(futures):
                    sys_name, block, slo_info, primary_run, bs0, sys_failed, err_msg = fut.result()

                    # Handle unsupported / load-failure cases
                    if err_msg == "无法加载 perf_database" or err_msg.startswith("无法加载"):
                        umbrella = f"\n# 系统 `{sys_name}` 详细拆解\n\n" if multi_system else "\n"
                        all_per_system_blocks.append(umbrella + f"> ⚠️ {err_msg}\n")
                        slo_info_per_sys.append(None)
                        continue
                    if err_msg == "float16_unsupported":
                        reason = "不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行"
                        logger.warning("%s: %s", sys_name, reason)
                        failed.append((RunConfig(
                            system=sys_name, model=args.model,
                            tp=1, dp=1, ep=1, moe_tp=1, pp=1,
                            quant="float16", db_mode=db_mode,
                            backend=args.backend, backend_version=args.backend_version,
                            isl=isl, osl=args.osl, batch_size=1,
                        ), reason))
                        if multi_system:
                            all_per_system_blocks.append(
                                f"\n# 系统 `{sys_name}` 详细拆解\n\n> {reason}\n"
                            )
                        slo_info_per_sys.append(None)
                        continue
                    if sys_failed:
                        logger.warning("%s ISL=%d: %s", sys_name, isl, err_msg)
                        failed.append((RunConfig(
                            system=sys_name, model=args.model,
                            tp=1, dp=1, ep=1, moe_tp=1, pp=1,
                            quant=effective_quant if 'effective_quant' in locals() else args.quant,
                            db_mode=db_mode,
                            backend=args.backend, backend_version=args.backend_version,
                            isl=isl, osl=args.osl, batch_size=1,
                        ), err_msg))
                        if multi_system:
                            all_per_system_blocks.append(
                                f"\n# 系统 `{sys_name}` 详细拆解\n\n> {err_msg}\n"
                            )
                        slo_info_per_sys.append(None)
                        continue

                    if block:
                        all_per_system_blocks.append(block)
                    slo_info_per_sys.append(slo_info)
                    if primary_run is not None:
                        primary_runs.append(primary_run)
                        primary_batches_per_sys.append(bs0)

            # Emit cross-system comparison (if applicable) then per-system blocks.
            if multi_system and len(primary_runs) >= 2:
                sections.append(render_cross_system_comparison(
                    primary_runs, slo_info=slo_info_per_sys,
                ))
            for blk in all_per_system_blocks:
                sections.append(blk)

    # Build top-of-report summary sections that span every run in the sweep.
    summary_sections: list[str] = []
    if master_runs or failed:
        summary_sections.append(render_decode_compact_summary(
            master_runs, heading_level=1, failed=failed,
        ))
        summary_sections.append(render_executive_summary(master_runs, heading_level=1, failed=failed))
        if args.wordy:
            if len({r.cfg.isl for r in master_runs}) > 1 or len({(r.cfg.system, r.cfg.db_mode) for r in master_runs}) > 1:
                summary_sections.append(render_multi_isl_overview(master_runs, heading_level=2))
            summary_sections.append("# 各 ISL 详细拆解\n\n")
            for r in master_runs:
                summary_sections.append(render_per_isl_detailed_breakdown(r, heading_level=2))
                summary_sections.append("\n")
            if len(master_runs) > 1:
                summary_sections.append(render_comm_vs_compute_summary(master_runs, heading_level=2))

    report_md = sections[0] + "".join(summary_sections) + ("".join(sections[1:]) if (args.wordy or args.flops_break_down) else "")
    if args.report:
        Path(args.report).write_text(report_md)
        print(f"Wrote {args.report}  ({len(report_md)} bytes)")
    else:
        sys.stdout.write(report_md)

    if args.json:
        Path(args.json).write_text(json.dumps(json_bundle, indent=2, ensure_ascii=False, default=str))
        print(f"Wrote {args.json}  ({len(json_bundle)} run(s))")


if __name__ == "__main__":
    main()
