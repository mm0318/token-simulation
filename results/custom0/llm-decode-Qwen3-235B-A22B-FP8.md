# Decode 拆解分析

```bash
python -m tools.decode_breakdown.analyze --system b200_sxm --model Qwen/Qwen3-235B-A22B-FP8 --best-parallel --quant best --db-mode sol empirical --tpot-slo 50 --isl 4000 32000 64000 --osl 200 --report results/custom0/llm-decode-Qwen3-235B-A22B-FP8.md
```
# 紧凑汇总

> **模型**:Qwen/Qwen3-235B-A22B-FP8  **量化**:`nvfp4`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `b200_sxm` | `SOL` | 1/8/8 | 414 | **12632** | 36.9% | — | 54 | **1928** | 21.0% | — | 27 | **978** | 19.6% | — |
| `b200_sxm` | `EMPIRICAL` | 1/8/8 | 414 | **8283** | 24.2% | — | 54 | **1325** | 14.4% | — | 27 | **675** | 13.5% | — |

# 执行总结 (decode)

> **模型**:Qwen/Qwen3-235B-A22B-FP8  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`nvfp4` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TPOT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TPOT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TPOT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `b200_sxm` | `SOL` | 414 | 32.8 ms | **12632** | 54 | 28.0 ms | **1928** | 27 | 27.6 ms | **978** |
| `b200_sxm` | `EMPIRICAL` | 414 | 50.0 ms | **8283** | 54 | 40.8 ms | **1325** | 27 | 40.0 ms | **675** |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `b200_sxm` | `SOL` | 36.9% | 72.9% | 0% | 21.0% | 84.2% | 0% | 19.6% | 85.2% | 0% |
| `b200_sxm` | `EMPIRICAL` | 24.2% | 47.8% | 0% | 14.4% | 57.9% | 0% | 13.5% | 58.8% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

