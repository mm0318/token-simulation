# Prefill 拆解分析

```bash
python -m tools.prefill_breakdown.analyze --system b200_sxm --model Qwen/Qwen3.5-397B-A17B --best-parallel --quant fp8 --db-mode empirical --isl 4000 --report results/custom0/llm-prefill-Qwen3.5-397B-A17B.md
```
# 紧凑汇总

> **模型**:Qwen/Qwen3.5-397B-A17B  **量化**:`fp8`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k TTFT | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `b200_sxm` | `EMPIRICAL` | 1/8/8 | 1 | 124ms | **32251** | 54.3% | — |

# 执行总结 (prefill)

> **模型**:Qwen/Qwen3.5-397B-A17B  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`fp8` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TTFT | ISL=4000 tok/s/gpu |
| --- | --- | --- | --- | --- |
| `b200_sxm` | `EMPIRICAL` | 1 | 124.0 ms | **32251** |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% |
| --- | --- | --- | --- | --- |
| `b200_sxm` | `EMPIRICAL` | 54.3% | 15.9% | 65% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

