# Decode 拆解分析

```bash
python -m tools.decode_breakdown.analyze --system b200_sxm --model Qwen/Qwen3.5-397B-A17B --best-parallel --quant best --db-mode sol empirical --tpot-slo 50 --isl 4000 32000 64000 --osl 200 --report results/custom0/llm-decode-Qwen3-297B-A22B-FP8.md
```
# 紧凑汇总

> **模型**:Qwen/Qwen3.5-397B-A17B  **量化**:`nvfp4`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `b200_sxm` | `SOL` | 1/8/8 | 593 | **18035** | 33.2% | — | 77 | **5473** | 26.6% | — | 38 | **3012** | 25.3% | — |
| `b200_sxm` | `EMPIRICAL` | 1/8/8 | 593 | **13005** | 24.0% | — | 77 | **3579** | 17.4% | — | 38 | **1933** | 16.3% | — |

# 执行总结 (decode)

> **模型**:Qwen/Qwen3.5-397B-A17B  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`nvfp4` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TPOT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TPOT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TPOT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `b200_sxm` | `SOL` | 593 | 32.9 ms | **18035** | 77 | 14.1 ms | **5473** | 38 | 12.6 ms | **3012** |
| `b200_sxm` | `EMPIRICAL` | 593 | 45.6 ms | **13005** | 77 | 21.5 ms | **3579** | 38 | 19.7 ms | **1933** |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `b200_sxm` | `SOL` | 33.2% | 73.6% | 25% | 26.6% | 77.7% | 22% | 25.3% | 78.1% | 22% |
| `b200_sxm` | `EMPIRICAL` | 24.0% | 53.1% | 36% | 17.4% | 50.8% | 29% | 16.3% | 50.1% | 28% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

