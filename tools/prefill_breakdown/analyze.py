#!/usr/bin/env python3
# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
"""
Prefill-only breakdown analysis, driven entirely by the SDK's own trace hook.

This tool runs :meth:`InferenceSession.run_static` in ``static_ctx`` mode under
:mod:`aiconfigurator.sdk.perf_trace`, then renders a Markdown report whose
Per-Op Derivation section is produced directly from the SDK's trace entries —
same formulas, same hardware constants, same intermediate values, same silicon
/ empirical / SOL dispatch that :command:`aiconfigurator cli estimate` uses.
There is no parallel roofline implementation in this file.

Examples:

    # Single run, markdown report, SOL derivation of every op
    python -m tools.prefill_breakdown.analyze \
        --system h20 --model Qwen/Qwen3.5-397B-A17B \
        --tp 8 --dp 1 --ep 8 --quant fp8 --db-mode sol \
        --isl 4096 --ttft-slo 1 \
        --report prefill_analysis.md

    # Multi-system / multi-db-mode comparison in one run
    python -m tools.prefill_breakdown.analyze \
        --system h20 b300_sxm \
        --db-mode hybrid sol \
        --model Qwen/Qwen3.5-397B-A17B \
        --tp 8 --dp 1 --ep 8 --quant fp8 \
        --isl 4096 8192 \
        --report prefill_compare.md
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
    render_executive_summary,
    render_multi_isl_overview,
    render_per_isl_detailed_breakdown,
    render_prefill_compact_summary,
    render_report,
    run_phase,
    tps_from_flops,
)

logger = logging.getLogger(__name__)


def _bisect_max_prefill_batch(cfg: RunConfig, ttft_slo_ms: float | None, *, hi: int = 64):
    """Binary-search the largest prefill batch size that fits in memory and
    (optionally) satisfies the TTFT SLO.

    Uses the SDK's own OOM check (``summary.check_oom()``) and summary's real
    TTFT for the SLO check; no custom roofline.

    Returns:
        ``(max_bs, best_run)``. ``best_run`` is the :class:`PhaseRun` at the
        winning batch, or ``None`` if nothing fit. Callers use it to render
        achieved TTFT / memory without an extra re-run.
    """
    lo, best, best_run = 1, 0, None
    limit_reason = "no_fit"
    while lo <= hi:
        mid = (lo + hi) // 2
        try:
            run = run_phase(RunConfig(**{**cfg.__dict__, "batch_size": mid}), phase="prefill")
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
        if ttft_slo_ms is not None:
            df = run.summary.get_summary_df()
            ttft = float(df.iloc[0]["ttft"]) if df is not None and not df.empty else 0.0
            if ttft > ttft_slo_ms:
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


def _summary_metrics(run) -> dict[str, float]:
    """Pull TTFT, tokens/s/gpu, seq/s etc. from a PhaseRun summary."""
    df = run.summary.get_summary_df()
    if df is None or df.empty:
        return {}
    row = df.iloc[0]
    return {
        "ttft_ms":      float(row.get("ttft", 0.0)),
        "tokens_s_gpu": float(row.get("tokens/s/gpu", 0.0)),
        "tokens_s":     float(row.get("tokens/s", 0.0)),
        "seq_s":        float(row.get("seq/s", 0.0)),
        "seq_s_gpu":    float(row.get("seq/s/gpu", 0.0)),
    }


def main():
    parser = argparse.ArgumentParser(
        description="Prefill-only breakdown (driven by SDK perf_trace, no external roofline).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--system", nargs="+", default=["gb300"],
                        help="System name(s). Multiple = comparison report.")
    parser.add_argument("--model", default="Qwen/Qwen3.5-397B-A17B",
                        help="HuggingFace model path or local path with config.json.")
    parser.add_argument("--isl", nargs="+", type=int, default=[4096],
                        help="Input sequence length(s). Multiple = one section per ISL.")
    parser.add_argument("--osl", type=int, default=1,
                        help="OSL for the model config (prefill reports TTFT only; osl=1 is typical).")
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
                             "dimensions can be overridden with the "
                             "--gemm/moe/kvcache/fmha/comm-quant-mode flags below. "
                             "See tools.breakdown_core.QUANT_PRESETS.")
    # Fine-grained per-dimension overrides (aliases of `aiconfigurator cli estimate`).
    parser.add_argument("--gemm-quant-mode",    default=None,
                        choices=quant_override_choices("gemm_quant_mode"),
                        help="Override GEMM quant mode (takes precedence over --quant preset).")
    parser.add_argument("--moe-quant-mode",     default=None,
                        choices=quant_override_choices("moe_quant_mode"),
                        help="Override MoE quant mode.")
    parser.add_argument("--kvcache-quant-mode", default=None,
                        choices=quant_override_choices("kvcache_quant_mode"),
                        help="Override KV cache quant mode.")
    parser.add_argument("--fmha-quant-mode",    default=None,
                        choices=quant_override_choices("fmha_quant_mode"),
                        help="Override FMHA quant mode.")
    parser.add_argument("--comm-quant-mode",    default=None,
                        choices=quant_override_choices("comm_quant_mode"),
                        help="Override communication quant mode.")
    parser.add_argument("--db-mode", nargs="+", default=["hybrid"],
                        help="One or more of: silicon, hybrid, empirical, sol.")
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
                        help="Prefill batch size. Default: 1, OR the SLO-/memory-"
                             "bounded max batch if --ttft-slo is set and the user "
                             "did not specify --batch-size explicitly.")
    parser.add_argument("--ttft-slo", type=float, default=None,
                        help="TTFT SLO in seconds. When set, the tool reports the "
                             "largest batch size that keeps TTFT ≤ SLO, plus achieved "
                             "TTFT / throughput / memory at that batch.")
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
                        help="Top-K expensive ops to fully expand in Per-Op Derivation "
                             "(only used when --show-per-op is set). Default 10.")
    parser.add_argument("--expand-all", action="store_true",
                        help="Expand every op in Per-Op Derivation "
                             "(only used when --show-per-op is set).")
    parser.add_argument("--wordy", action="store_true",
                        help="Include verbose per-ISL and per-system detailed "
                             "breakdown sections. Default OFF for faster runs.")
    parser.add_argument("--flops-break-down", dest="flops_break_down",
                        action="store_true",
                        help="在报告中新增按组件/大类的 FLOPs 分解表 + 单卡 TPS 反推表。"
                             "JSON 输出一直携带 flops_breakdown/tps_from_flops 字段。")
    parser.add_argument("--report", default=None,
                        help="Write Markdown report to this path (default: stdout).")
    parser.add_argument("--json", default=None,
                        help="Also dump raw trace entries + summary as JSON to this path.")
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
    cmd = "python -m tools.prefill_breakdown.analyze " + " ".join(shlex.quote(a) for a in sys.argv[1:])

    hit_pct_int = int(round(args.kv_cache_hit_ratio * 100))
    title_suffix = f" (KV cache hit={hit_pct_int}%)" if args.kv_cache_hit_ratio > 0 else ""
    hit_note = (
        f"\n> **KV cache hit ratio = {args.kv_cache_hit_ratio:.2f}** "
        f"→ prefix = floor(ISL × {args.kv_cache_hit_ratio:.2f}) tokens(每个 ISL 单独折算);"
        f"prefill 实际只对 ISL−prefix 的尾部计算,decode KV 长度仍按完整序列计。\n\n"
        if args.kv_cache_hit_ratio > 0 else ""
    )
    sections: list[str] = [
        f"# Prefill 拆解分析{title_suffix}\n\n```bash\n{cmd}\n```\n{hit_note}"
    ]
    json_bundle: list[dict] = []

    # Accumulates every primary run across the (db_mode, isl, system) sweep so
    # the top-of-report summary sections can aggregate across them.
    master_runs: list = []
    failed: list[tuple] = []

    multi_system = len(args.system) > 1
    user_set_primary_batch = args.batch_size is not None
    default_primary_bs = args.batch_size if args.batch_size is not None else 1

    for db_mode in args.db_mode:
        for isl in args.isl:
            primary_runs: list = []
            slo_info_per_sys: list[dict | None] = []
            all_per_system_blocks: list[str] = []

            def _run_one_system(sys_name: str):
                """Run a single GPU card's prefill breakdown; returns (sys_name, block, slo_info, primary_run, sys_failed, err_msg)"""
                # Skip un-loadable systems gracefully.
                try:
                    from aiconfigurator.sdk.perf_database import (
                        get_database as _gd,
                        get_latest_database_version as _glv,
                    )
                    _v = args.backend_version or _glv(sys_name, args.backend)
                    if _gd(sys_name, args.backend, _v) is None:
                        return sys_name, None, None, None, False, "无法加载 perf_database"
                except Exception as exc:
                    return sys_name, None, None, None, False, str(exc)

                effective_quant = (best_quant_for_system(sys_name, args.backend,
                                                          args.backend_version)
                                   if args.quant == "best" else args.quant)
                if effective_quant == "float16":
                    return sys_name, None, None, None, False, "float16_unsupported"

                if args.best_parallel:
                    par = best_parallel_for_system(
                        sys_name, args.model, args.backend, args.backend_version,
                    )
                    eff_tp, eff_dp, eff_ep = par["tp"], par["dp"], par["ep"]
                else:
                    eff_tp, eff_dp, eff_ep = args.tp, args.dp, args.ep
                # Translate hit ratio → prefix (in tokens) for THIS isl.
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
                ttft_slo_ms = args.ttft_slo * 1000.0 if args.ttft_slo is not None else None
                if ttft_slo_ms is not None:
                    try:
                        max_bs, best_run, limit_reason = _bisect_max_prefill_batch(base_cfg, ttft_slo_ms)
                    except ZeroDivisionError:
                        return sys_name, None, None, None, True, f"不支持 {effective_quant.upper()}"

                primary_bs_note = None
                if user_set_primary_batch:
                    primary_bs = args.batch_size
                elif max_bs:
                    primary_bs = max_bs
                    primary_bs_note = (
                        f"（用户未指定 `--batch-size`,自动使用 SLO/显存下的 "
                        f"max_bs={max_bs} 作为主体报告 batch;要看 bs=1 请显式加 "
                        f"`--batch-size 1`。）"
                    )
                else:
                    primary_bs = 1

                sys_block: list[str] = []
                head_level = 2 if multi_system else 1
                hash_prefix = "#" * head_level
                sub_prefix = "#" * (head_level + 1)

                if max_bs is not None:
                    sys_block.append(
                        f"\n{hash_prefix} TTFT SLO 扫描:"
                        f"`{sys_name}` / `{db_mode}` / ISL={isl}  "
                        f"(目标 TTFT ≤ {args.ttft_slo}s = {ttft_slo_ms:.0f} ms)\n\n"
                    )
                    if max_bs == 0 or best_run is None:
                        sys_block.append(
                            "**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。\n"
                            f"TTFT SLO = {ttft_slo_ms:.0f} ms 可能过紧,或者 batch=1 已经 OOM。\n"
                        )
                        slo_info = None
                    else:
                        metrics = _summary_metrics(best_run)
                        mem = best_run.memory
                        cap = best_run.mem_capacity_gib
                        ttft_pass = metrics.get('ttft_ms', 0) <= ttft_slo_ms
                        num_gpus = args.tp * args.dp * args.moe_tp
                        seq_s = metrics.get('seq_s', 0)
                        prefill_tokens_s = seq_s * isl
                        prefill_tokens_s_gpu = prefill_tokens_s / max(num_gpus, 1)
                        sys_block.append(
                            f"- **最大 prefill batch size**:**{max_bs}**\n\n"
                            f"{sub_prefix} 在 max_bs={max_bs} 时的吞吐 / 延时\n\n"
                            f"| 指标 | 数值 |\n|---|---|\n"
                            f"| 实测 TTFT | {metrics.get('ttft_ms', 0):.3f} ms  "
                            f"({'满足' if ttft_pass else '超出'} SLO) |\n"
                            f"| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | "
                            f"**{prefill_tokens_s_gpu:.1f}** |\n"
                            f"| prefill tokens/s(单 prefill worker) | {prefill_tokens_s:.1f} |\n"
                            f"| seq/s(请求速率) | {seq_s:.3f} |\n"
                            f"| seq/s/gpu | {metrics.get('seq_s_gpu', 0):.4f} |\n"
                            f"| tokens/s/gpu(SDK 口径,仅首 token) | {metrics.get('tokens_s_gpu', 0):.3f} |\n\n"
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
                            "tpot_ms": metrics.get('ttft_ms', 0),
                            "tokens_s_gpu": prefill_tokens_s_gpu,
                            "limit_reason": limit_reason,
                        }
                else:
                    slo_info = None

                if best_run is not None and primary_bs == max_bs:
                    run = best_run
                else:
                    cfg = RunConfig(**{**base_cfg.__dict__, "batch_size": primary_bs})
                    try:
                        run = run_phase(cfg, phase="prefill")
                    except ZeroDivisionError:
                        return sys_name, None, None, None, True, f"不支持 {effective_quant.upper()}"
                    except Exception as exc:
                        sys_block.append(
                            f"\n{hash_prefix} 运行失败:{cfg.describe()}\n\n`{exc}`\n"
                        )
                        block = "".join(sys_block)
                        if multi_system:
                            block = f"\n# 系统 `{sys_name}` 详细拆解\n" + block
                        return sys_name, block, None, None, False, ""

                sys_block.append("\n")
                if primary_bs_note:
                    sys_block.append(f"> {primary_bs_note}\n\n")
                sys_block.append(render_report(
                    run,
                    heading_level=head_level,
                    top_k=args.top_k, expand_all=args.expand_all,
                    show_per_op=args.show_per_op,
                    show_flops_breakdown=args.flops_break_down,
                ))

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

                block = "".join(sys_block)
                if multi_system:
                    block = f"\n# 系统 `{sys_name}` 详细拆解\n" + block
                return sys_name, block, slo_info, run, False, ""

            # 方案 B: Python 内 23 卡并发
            with ThreadPoolExecutor(max_workers=len(args.system)) as pool:
                futures = {pool.submit(_run_one_system, s): s for s in args.system}
                for fut in as_completed(futures):
                    sys_name, block, slo_info, primary_run, sys_failed, err_msg = fut.result()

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
                            tp=args.tp, dp=args.dp, ep=args.ep, moe_tp=args.moe_tp, pp=1,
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
                        # base_cfg 是 _run_one_system 内部局部变量，此处不可见，
                        # 参照 float16_unsupported 分支构造一个代表性 RunConfig。
                        failed.append((RunConfig(
                            system=sys_name, model=args.model,
                            tp=args.tp, dp=args.dp, ep=args.ep, moe_tp=args.moe_tp, pp=1,
                            quant=(args.quant if args.quant != "best" else "fp8"),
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
                        master_runs.append(primary_run)

            # Emit comparison block + per-system blocks.
            if multi_system and len(primary_runs) >= 2:
                sections.append(render_cross_system_comparison(
                    primary_runs, slo_info=slo_info_per_sys,
                ))
            for blk in all_per_system_blocks:
                sections.append(blk)

    # Build top-of-report summary sections that span every run in the sweep.
    summary_sections: list[str] = []
    if master_runs or failed:
        summary_sections.append(render_prefill_compact_summary(
            master_runs, heading_level=1, failed=failed,
        ))
        summary_sections.append(render_executive_summary(master_runs, heading_level=1, failed=failed))
        if args.wordy:
            if (len({r.cfg.isl for r in master_runs}) > 1
                    or len({(r.cfg.system, r.cfg.db_mode) for r in master_runs}) > 1):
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
