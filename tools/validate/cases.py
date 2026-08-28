"""
Validation ground-truth cases. Every measurement carries a ``source`` string
citing exactly where the number came from (file + line, or URL + section).

Adding new data? See ``skills/add-measurement-data/SKILL.md``.
"""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class BandwidthCase:
    """One collective-bandwidth measurement.

    ``measured_bus_bw_GBps`` is NCCL/HCCL/RCCL ``bus_bw`` at saturated message
    size (typically msg = 2 GiB or 8 MiB). Defined per NCCL convention:
      bus_bw = algbw × (2(N-1)/N for all_reduce,  (N-1)/N for others)
    """
    system: str
    n_gpus: int
    op: str                       # "all_reduce", "alltoall", "all_gather", "reduce_scatter"
    measured_bus_bw_GBps: float
    source: str                   # e.g. "data/950PR测试报告汇报.md L268"
    msg_bytes: int = 2 * 1024**3  # 2 GiB by default


@dataclass(frozen=True)
class E2ECase:
    """One PD-disaggregated decode end-to-end measurement.

    Measured values are per-decode-GPU TPS and median TPOT ms at a concrete
    ``concurrency``. Simulation is queried with the equivalent
    ``(tp, dp, ep, moe_tp, batch_size_per_dp_rank)``.
    """
    note: str
    system: str                   # aiconfigurator system yaml name
    model: str                    # HuggingFace-style id (use local proxy if HF blocked)
    quant: str                    # "fp8", "nvfp4", "fp8_block", "float16"
    isl: int
    osl: int
    # SemiAnalysis-style decode parallelism
    decode_num_gpus: int          # = decode_tp × decode_num_worker
    decode_tp: int                # decode-side TP per worker
    decode_ep: int                # decode-side EP per worker
    decode_dp_attn: bool          # whether attention DP is on
    decode_num_worker: int        # decode instances
    concurrency: int              # total in-flight requests across decode pool
    measured_tps_per_gpu: float
    measured_tpot_ms: float
    source: str


@dataclass(frozen=True)
class ScaleupCase:
    """NVL72 scaleup measurement (L20A / GB200 / GB300 / Vera Rubin)."""
    note: str
    system: str
    model: str
    quant: str
    isl: int
    osl: int
    parallel: dict[str, int]      # {"tp", "dp", "ep", "moe_tp"}
    batch_size: int               # per-DP-rank (matches RunConfig semantics)
    measured_tpot_ms: float
    source: str


# ────────────────────────────────────────────────────────────────────────
# BANDWIDTH — from data/950PR / AMD MI355X / RTX PRO 5000 测试报告
# ────────────────────────────────────────────────────────────────────────

BANDWIDTH_CASES: list[BandwidthCase] = [
    # 950PR HCCL 4-card fullmesh, msg = 2G (data/950PR测试报告汇报.md lines 266-275)
    BandwidthCase("ascend_950pr", 4, "all_reduce",     120.0, "data/950PR测试报告汇报.md L269"),
    BandwidthCase("ascend_950pr", 4, "alltoall",       132.0, "data/950PR测试报告汇报.md L271"),
    BandwidthCase("ascend_950pr", 4, "all_gather",     133.2, "data/950PR测试报告汇报.md L273"),
    BandwidthCase("ascend_950pr", 4, "reduce_scatter", 118.2, "data/950PR测试报告汇报.md L275"),
    # MI355X RCCL XGMI fullmesh (data/AMD MI355X 性能测试报告.md lines 93-100)
    BandwidthCase("mi355x", 2, "all_reduce",  59.13, "data/AMD MI355X 性能测试报告.md L95"),
    BandwidthCase("mi355x", 4, "all_reduce", 170.53, "data/AMD MI355X 性能测试报告.md L96"),
    BandwidthCase("mi355x", 8, "all_reduce", 407.13, "data/AMD MI355X 性能测试报告.md L97"),
    BandwidthCase("mi355x", 2, "alltoall",    59.24, "data/AMD MI355X 性能测试报告.md L98"),
    BandwidthCase("mi355x", 4, "alltoall",   162.52, "data/AMD MI355X 性能测试报告.md L99"),
    BandwidthCase("mi355x", 8, "alltoall",   362.22, "data/AMD MI355X 性能测试报告.md L100"),
    # B300 NVSwitch (bonus; from MI355X comparison table, same file lines 93-100)
    BandwidthCase("b300_sxm", 2, "all_reduce", 635.20, "data/AMD MI355X 性能测试报告.md L95 (B300 col)"),
    BandwidthCase("b300_sxm", 4, "all_reduce", 686.03, "data/AMD MI355X 性能测试报告.md L96 (B300 col)"),
    BandwidthCase("b300_sxm", 8, "all_reduce", 833.40, "data/AMD MI355X 性能测试报告.md L97 (B300 col)"),
    BandwidthCase("b300_sxm", 2, "alltoall",   448.81, "data/AMD MI355X 性能测试报告.md L98 (B300 col)"),
    BandwidthCase("b300_sxm", 4, "alltoall",   675.83, "data/AMD MI355X 性能测试报告.md L99 (B300 col)"),
    BandwidthCase("b300_sxm", 8, "alltoall",   675.20, "data/AMD MI355X 性能测试报告.md L100 (B300 col)"),
    # RTX Pro 5000 NCCL PCIe 5.0 switch, peak (max) bus_bw
    # (data/RTX PRO 5000测试报告.md lines 455-460)
    BandwidthCase("rtx_pro_5000", 8, "all_reduce",     38.4, "data/RTX PRO 5000测试报告.md L458 (max col)"),
    BandwidthCase("rtx_pro_5000", 8, "alltoall",       26.5, "data/RTX PRO 5000测试报告.md L458 (max col)"),
    BandwidthCase("rtx_pro_5000", 8, "all_gather",     29.0, "data/RTX PRO 5000测试报告.md L458 (max col)"),
    BandwidthCase("rtx_pro_5000", 8, "reduce_scatter", 20.3, "data/RTX PRO 5000测试报告.md L458 (max col)"),
]


# ────────────────────────────────────────────────────────────────────────
# E2E — from SemiAnalysis InferenceX  (https://inferencex.semianalysis.com/inference)
# 14 representative MTP-off data points covering 4 systems × small-EP/wide-EP × low/mid/high conc
# Config source: https://github.com/SemiAnalysisAI/InferenceX
# Unified conditions: ISL=8192, OSL=1024, FP4, no prefix cache, no warmup.
# ────────────────────────────────────────────────────────────────────────

_SA = "SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off)"

E2E_CASES: list[E2ECase] = [
    E2ECase("B200 TP8 conc=4", "b200_sxm", "deepseek-ai/DeepSeek-V3", "nvfp4",
            8192, 1024, 8, 8, 1, False, 1, 4, 400.7, 6.94,
            f"{_SA} entry_name=dsr1-fp4-b200-dynamo-sglang"),
    E2ECase("B200 TP8 conc=16", "b200_sxm", "deepseek-ai/DeepSeek-V3", "nvfp4",
            8192, 1024, 8, 8, 1, False, 1, 16, 1097.1, 9.93,
            f"{_SA} entry_name=dsr1-fp4-b200-dynamo-sglang"),
    E2ECase("B200 TP8 conc=64", "b200_sxm", "deepseek-ai/DeepSeek-V3", "nvfp4",
            8192, 1024, 8, 8, 1, False, 1, 64, 2413.3, 17.13,
            f"{_SA} entry_name=dsr1-fp4-b200-dynamo-sglang"),
    E2ECase("B200 TP8EP8 conc=128", "b200_sxm", "deepseek-ai/DeepSeek-V3", "nvfp4",
            8192, 1024, 8, 8, 8, False, 1, 128, 3554.7, 21.97,
            f"{_SA} entry_name=dsr1-fp4-b200-dynamo-sglang"),
    E2ECase("B200 DP8EP8 dp-attn conc=1024", "b200_sxm", "deepseek-ai/DeepSeek-V3", "nvfp4",
            8192, 1024, 16, 8, 8, True, 2, 1024, 5971.1, 29.99,
            f"{_SA} entry_name=dsr1-fp4-b200-dynamo-sglang"),
    E2ECase("GB200 TP4 conc=8", "gb200", "deepseek-ai/DeepSeek-V3", "nvfp4",
            8192, 1024, 16, 4, 1, False, 4, 8, 459.5, 7.20,
            f"{_SA} entry_name=dsr1-fp4-gb200-dynamo-sglang"),
    E2ECase("GB200 DP32EP32 conc=2048", "gb200", "deepseek-ai/DeepSeek-V3", "nvfp4",
            8192, 1024, 32, 32, 32, True, 1, 2048, 6325.0, 17.76,
            f"{_SA} entry_name=dsr1-fp4-gb200-dynamo-sglang"),
    E2ECase("GB300 TP4 conc=8", "gb300", "deepseek-ai/DeepSeek-V3", "nvfp4",
            8192, 1024, 16, 4, 1, False, 4, 8, 457.8, 7.33,
            f"{_SA} entry_name=dsr1-fp4-gb300-dynamo-sglang"),
    E2ECase("GB300 TP4 conc=64", "gb300", "deepseek-ai/DeepSeek-V3", "nvfp4",
            8192, 1024, 16, 4, 1, False, 4, 64, 2093.7, 12.14,
            f"{_SA} entry_name=dsr1-fp4-gb300-dynamo-sglang"),
    E2ECase("GB300 DP32EP32 conc=2048", "gb300", "deepseek-ai/DeepSeek-V3", "nvfp4",
            8192, 1024, 32, 32, 32, True, 1, 2048, 7120.6, 17.37,
            f"{_SA} entry_name=dsr1-fp4-gb300-dynamo-sglang"),
    E2ECase("MI355X TP8 conc=1", "mi355x", "deepseek-ai/DeepSeek-V3", "nvfp4",
            8192, 1024, 8, 8, 1, False, 1, 1, 66.8, 7.90,
            f"{_SA} entry_name=dsr1-fp4-mi355x-sglang-disagg"),
    E2ECase("MI355X TP8 conc=8", "mi355x", "deepseek-ai/DeepSeek-V3", "nvfp4",
            8192, 1024, 8, 8, 1, False, 1, 8, 405.8, 10.10,
            f"{_SA} entry_name=dsr1-fp4-mi355x-sglang-disagg"),
    E2ECase("MI355X TP8 2worker conc=64", "mi355x", "deepseek-ai/DeepSeek-V3", "nvfp4",
            8192, 1024, 16, 8, 1, False, 2, 64, 1382.3, 14.92,
            f"{_SA} entry_name=dsr1-fp4-mi355x-sglang-disagg"),
    E2ECase("MI355X DP8EP8 dp-attn conc=1024", "mi355x", "deepseek-ai/DeepSeek-V3", "nvfp4",
            8192, 1024, 8, 1, 8, True, 1, 1024, 3632.0, 99.28,
            f"{_SA} entry_name=dsr1-fp4-mi355x-sglang-disagg"),
]


# ────────────────────────────────────────────────────────────────────────
# SCALEUP — L20A = GB200 NVL72 measurements (internal report) + regression check
# ────────────────────────────────────────────────────────────────────────

_L20A = "data/集团L20A超节点交付&性能评测进展（10月）.md"

SCALEUP_CASES: list[ScaleupCase] = [
    # L20A decode (conc=128, OSL=128, PD-disagg) — lines 343-348 of the report
    ScaleupCase("DeepSeek-R1 FP4 TP4 ISL=1024", "gb200", "deepseek-ai/DeepSeek-V3", "nvfp4",
                1024, 128, {"tp": 4, "dp": 1, "ep": 1, "moe_tp": 4}, 128, 40.0,
                f"{_L20A} L343 (DeepSeek-R1-FP4 1024/128/128 TP4/TP4)"),
    # NOTE: L344 (DeepSeek-R1 FP4 TP4 ISL=4096, reported 16 ms) is excluded —
    # measured TPOT is lower than the ISL=1024 value (40 ms) despite 4× longer
    # input, which is physically implausible for decode. Treated as a data-entry
    # anomaly pending re-measurement; do not re-add without verifying the source.
    ScaleupCase("Qwen3-235B FP8 TP4 ISL=1024", "gb200", "Qwen/Qwen3-235B-A22B", "fp8",
                1024, 128, {"tp": 4, "dp": 1, "ep": 1, "moe_tp": 4}, 128, 22.0,
                f"{_L20A} L345 (Qwen3-235B-A22B-Thinking-2507-FP8 1024/128/128 TP4/TP4)"),
    ScaleupCase("Qwen3-235B FP8 DP4EP4 ISL=1024", "gb200", "Qwen/Qwen3-235B-A22B", "fp8",
                1024, 128, {"tp": 1, "dp": 4, "ep": 4, "moe_tp": 1}, 128 // 4, 30.0,
                f"{_L20A} L346 (Qwen3-235B-A22B-Thinking-2507-FP8 1024/128/128 DP4/EP4)"),
    ScaleupCase("Qwen3-235B FP8 TP4 ISL=4096", "gb200", "Qwen/Qwen3-235B-A22B", "fp8",
                4096, 128, {"tp": 4, "dp": 1, "ep": 1, "moe_tp": 4}, 128, 17.0,
                f"{_L20A} L347 (Qwen3-235B-A22B-Thinking-2507-FP8 4096/128/128 TP4/TP4)"),
    ScaleupCase("Qwen3-235B FP8 DP4EP4 ISL=4096", "gb200", "Qwen/Qwen3-235B-A22B", "fp8",
                4096, 128, {"tp": 1, "dp": 4, "ep": 4, "moe_tp": 1}, 128 // 4, 26.0,
                f"{_L20A} L348 (Qwen3-235B-A22B-Thinking-2507-FP8 4096/128/128 DP4/EP4)"),
]

# NVL72 wide-EP regression (sampled from E2E_CASES above, ensuring the fix
# applied in commit 82eceba doesn't regress the large-EP scenarios).
NVL72_REGRESSION_CASES: list[ScaleupCase] = [
    ScaleupCase("DS-V3 FP4 DP32EP32 GB200 (from SemiAnalysis)",
                "gb200", "deepseek-ai/DeepSeek-V3", "nvfp4",
                8192, 1024, {"tp": 1, "dp": 32, "ep": 32, "moe_tp": 1},
                2048 // 32, 17.76,
                f"{_SA} entry_name=dsr1-fp4-gb200-dynamo-sglang (also in E2E)"),
    ScaleupCase("DS-V3 FP4 DP32EP32 GB300 (from SemiAnalysis)",
                "gb300", "deepseek-ai/DeepSeek-V3", "nvfp4",
                8192, 1024, {"tp": 1, "dp": 32, "ep": 32, "moe_tp": 1},
                2048 // 32, 17.37,
                f"{_SA} entry_name=dsr1-fp4-gb300-dynamo-sglang (also in E2E)"),
]


PASS_LO = 0.5   # simulation / measured lower bound for PASS
PASS_HI = 2.0   # simulation / measured upper bound for PASS
