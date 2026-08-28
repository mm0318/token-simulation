# Decode 拆解分析

```bash
python -m tools.decode_breakdown.analyze --system ppu_m890p h20 --model deepseek-ai/DeepSeek-V3 --tp 1 --dp 8 --ep 8 --quant best --db-mode sol empirical --tpot-slo 50 --isl 4000 32000 64000 --osl 200 --report results/llm-decode-DeepSeek-V3-fair-ep8.md
```
# 紧凑汇总

> **模型**:deepseek-ai/DeepSeek-V3  **量化**:`fp8`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20` | `SOL` | 1/8/8 | 39 | **786** | 68.9% | 1.00x | 6 | **126** | 55.8% | 1.00x | 3 | **72** | 61.0% | 1.00x |
| `ppu_m890p` | `SOL` | 1/8/8 | 126 | **2521** | 71.6% | 3.21x | 19 | **383** | 59.0% | 3.05x | 9 | **188** | 56.4% | 2.63x |
| `ppu_m890p` | `EMPIRICAL` | 1/8/8 | 52 | **1040** | 32.4% | 3.05x | 8 | **161** | 27.6% | 2.37x | 4 | **81** | 27.0% | 1.72x |
| `h20` | `EMPIRICAL` | 1/8/8 | 17 | **341** | 32.6% | 1.00x | 3 | **68** | 33.0% | 1.00x | 2 | **47** | 42.0% | 1.00x |

# 执行总结 (decode)

> **模型**:deepseek-ai/DeepSeek-V3  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`fp8` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TPOT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TPOT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TPOT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20` | `SOL` | 39 | 49.6 ms | **786** | 6 | 47.7 ms | **126** | 3 | 41.9 ms | **72** |
| `ppu_m890p` | `SOL` | 126 | 50.0 ms | **2521** | 19 | 49.6 ms | **383** | 9 | 47.8 ms | **188** |
| `ppu_m890p` | `EMPIRICAL` | 52 | 50.0 ms | **1040** | 8 | 49.7 ms | **161** | 4 | 49.4 ms | **81** |
| `h20` | `EMPIRICAL` | 17 | 49.9 ms | **341** | 3 | 44.1 ms | **68** | 2 | 42.5 ms | **47** |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20` | `SOL` | 68.9% | 67.5% | 0% | 55.8% | 71.2% | 0% | 61.0% | 68.3% | 0% |
| `ppu_m890p` | `SOL` | 71.6% | 91.2% | 0% | 59.0% | 94.5% | 0% | 56.4% | 94.6% | 0% |
| `ppu_m890p` | `EMPIRICAL` | 32.4% | 62.5% | 0% | 27.6% | 64.3% | 0% | 27.0% | 64.5% | 0% |
| `h20` | `EMPIRICAL` | 32.6% | 60.0% | 0% | 33.0% | 57.4% | 0% | 42.0% | 49.7% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

