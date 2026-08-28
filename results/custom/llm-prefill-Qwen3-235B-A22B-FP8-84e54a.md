# Prefill 拆解分析 (KV cache hit=50%)

```bash
python -m tools.prefill_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e vera_rubin --model Qwen/Qwen3-235B-A22B-FP8 --best-parallel --quant best --db-mode sol empirical --ttft-slo 5 --isl 4000 32000 64000 --kv-cache-hit-ratio 0.5 --wordy --report results/custom/llm-prefill-Qwen3-235B-A22B-FP8-84e54a.md
```

> **KV cache hit ratio = 0.50** → prefix = floor(ISL × 0.50) tokens(每个 ISL 单独折算);prefill 实际只对 ISL−prefix 的尾部计算,decode KV 长度仍按完整序列计。

# 紧凑汇总

> **模型**:Qwen/Qwen3-235B-A22B-FP8  **量化**:`fp8`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k TTFT | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k TTFT | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k TTFT | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20_96gb` | `SOL` | 1/8/8 | 12 | 4.77s | **10060** | 99.1% | 1.00x | 1 | 6.68s | **4792** | 99.3% | 1.00x | 1 | 21.35s | **3000** | 99.4% | 1.00x |
| `rtx5090` | `SOL` | 1/8/8 | 6 | 3.20s | **7506** | 98.6% | 0.75x | 1 | 5.50s | **5820** | 98.7% | 1.21x | 1 | 13.82s | **4632** | 98.7% | 1.54x |
| `ascend_950pr` | `SOL` | 1/4/4 | 19 | 4.94s | **15375** | 96.6% | 1.53x | 1 | 3.38s | **9480** | 97.0% | 1.98x | 1 | 9.71s | **6592** | 97.3% | 2.20x |
| `b300_sxm` | `SOL` | 1/8/8 | 64 | 2.33s | **109878** | 95.0% | 10.92x | 9 | 4.69s | **61396** | 95.7% | 12.81x | 3 | 4.70s | **40808** | 96.4% | 13.60x |
| `h100_sxm` | `SOL` | 1/8/8 | 31 | 3.23s | **38412** | 95.9% | 3.82x | 3 | 4.07s | **23592** | 96.4% | 4.92x | 1 | 3.91s | **16368** | 96.8% | 5.46x |
| `mi355x` | `SOL` | 1/8/8 | 64 | 4.02s | **63628** | 97.2% | 6.33x | 7 | 4.96s | **45160** | 97.4% | 9.42x | 2 | 3.78s | **33904** | 97.7% | 11.30x |
| `h800_sxm` | `SOL` | 1/8/8 | 30 | 4.94s | **24315** | 97.5% | 2.42x | 2 | 3.68s | **17396** | 97.7% | 3.63x | 1 | 4.87s | **13128** | 97.9% | 4.38x |
| `h20` | `SOL` | 1/8/8 | 12 | 4.77s | **10060** | 99.1% | 1.00x | 1 | 6.68s | **4792** | 99.3% | 1.00x | 1 | 21.35s | **3000** | 99.4% | 1.00x |
| `l20` | `SOL` | 1/8/8 | 4 | 4.40s | **3637** | 98.6% | 0.36x | 1 | 10.96s | **2920** | 98.6% | 0.61x | 1 | 26.87s | **2384** | 98.7% | 0.79x |
| `rtx4090_48gb` | `SOL` | 1/8/8 | 5 | 4.73s | **4232** | 98.6% | 0.42x | 1 | 9.13s | **3508** | 98.6% | 0.73x | 1 | 21.83s | **2928** | 98.7% | 0.98x |
| `rtx4090` | `SOL` | 1/8/8 | 1 | 947ms | **4225** | 98.6% | 0.42x | 1 | 9.13s | **3508** | 98.6% | 0.73x | 1 | 21.83s | **2928** | 98.7% | 0.98x |
| `rtx_pro_5000` | `SOL` | 1/8/8 | 8 | 4.59s | **6976** | 98.2% | 0.69x | 1 | 6.47s | **4944** | 98.4% | 1.03x | 1 | 17.25s | **3712** | 98.5% | 1.24x |
| `mi308x` | `SOL` | 1/8/8 | 15 | 4.71s | **12749** | 99.2% | 1.27x | 1 | 5.06s | **6324** | 99.3% | 1.32x | 1 | 15.94s | **4016** | 99.4% | 1.34x |
| `rtx_pro_6000` | `SOL` | 1/8/8 | 9 | 4.70s | **7660** | 98.4% | 0.76x | 1 | 5.21s | **6140** | 98.4% | 1.28x | 1 | 12.79s | **5008** | 98.5% | 1.67x |
| `vera_rubin` | `SOL` | 1/64/64 | 64 | 990ms | **258576** | 95.8% | 25.70x | 25 | 4.57s | **175118** | 96.2% | 36.54x | 9 | 4.51s | **127820** | 96.6% | 42.61x |
| `gb300` | `SOL` | 1/64/64 | 64 | 2.25s | **113646** | 94.8% | 11.30x | 10 | 4.89s | **65504** | 95.6% | 13.67x | 3 | 4.35s | **44126** | 96.2% | 14.71x |
| `gb200` | `SOL` | 1/64/64 | 64 | 2.43s | **105310** | 95.3% | 10.47x | 9 | 4.60s | **62644** | 95.9% | 13.07x | 3 | 4.48s | **42810** | 96.4% | 14.27x |
| `h200_sxm` | `SOL` | 1/8/8 | 48 | 4.94s | **38888** | 97.2% | 3.87x | 3 | 4.04s | **23768** | 97.5% | 4.96x | 1 | 3.89s | **16456** | 97.8% | 5.49x |
| `b200_sxm` | `SOL` | 1/8/8 | 64 | 2.52s | **101722** | 95.4% | 10.11x | 9 | 4.90s | **58764** | 96.0% | 12.26x | 3 | 4.84s | **39632** | 96.6% | 13.21x |
| `h20` | `EMPIRICAL` | 1/8/8 | 8 | 4.48s | **7142** | 72.4% | 1.00x | 1 | 10.31s | **3104** | 69.5% | 1.00x | 1 | 33.93s | **1888** | 67.5% | 1.00x |
| `ascend_950pr` | `EMPIRICAL` | 1/4/4 | 10 | 4.68s | **8556** | 53.5% | 1.20x | 1 | 5.90s | **5424** | 54.2% | 1.75x | 1 | 16.72s | **3824** | 54.9% | 2.03x |
| `h20_96gb` | `EMPIRICAL` | 1/8/8 | 8 | 4.48s | **7142** | 72.4% | 1.00x | 1 | 10.31s | **3104** | 69.5% | 1.00x | 1 | 33.93s | **1888** | 67.5% | 1.00x |
| `mi308x` | `EMPIRICAL` | 1/8/8 | 10 | 4.56s | **8772** | 69.6% | 1.23x | 1 | 7.90s | **4052** | 67.6% | 1.31x | 1 | 25.50s | **2512** | 66.1% | 1.33x |
| `h100_sxm` | `EMPIRICAL` | 1/8/8 | 29 | 4.94s | **23460** | 58.7% | 3.29x | 2 | 4.48s | **14300** | 58.8% | 4.61x | 1 | 6.47s | **9896** | 59.0% | 5.24x |
| `rtx4090_48gb` | `EMPIRICAL` | 1/8/8 | 2 | 3.56s | **2248** | 52.3% | 0.31x | 1 | 16.82s | **1904** | 52.6% | 0.61x | 1 | 39.59s | **1616** | 52.9% | 0.86x |
| `gb200` | `EMPIRICAL` | 1/64/64 | 64 | 4.30s | **59500** | 53.6% | 8.33x | 5 | 4.42s | **36224** | 54.4% | 11.67x | 1 | 2.56s | **24994** | 55.0% | 13.24x |
| `rtx_pro_5000` | `EMPIRICAL` | 1/8/8 | 4 | 4.29s | **3730** | 52.3% | 0.52x | 1 | 11.71s | **2732** | 52.9% | 0.88x | 1 | 30.60s | **2088** | 53.4% | 1.11x |
| `h200_sxm` | `EMPIRICAL` | 1/8/8 | 29 | 4.90s | **23678** | 59.3% | 3.32x | 2 | 4.45s | **14380** | 59.4% | 4.63x | 1 | 6.44s | **9928** | 59.4% | 5.26x |
| `gb300` | `EMPIRICAL` | 1/64/64 | 64 | 4.08s | **62751** | 52.0% | 8.79x | 5 | 4.28s | **37403** | 53.0% | 12.05x | 1 | 2.50s | **25550** | 53.9% | 13.53x |
| `h800_sxm` | `EMPIRICAL` | 1/8/8 | 17 | 4.95s | **13724** | 54.9% | 1.92x | 1 | 3.21s | **9976** | 55.3% | 3.21x | 1 | 8.40s | **7616** | 55.7% | 4.03x |
| `l20` | `EMPIRICAL` | 1/8/8 | 2 | 4.09s | **1954** | 52.9% | 0.27x | 1 | 19.96s | **1604** | 53.2% | 0.52x | 1 | 48.15s | **1328** | 53.5% | 0.70x |
| `b300_sxm` | `EMPIRICAL` | 1/8/8 | 64 | 4.19s | **61140** | 52.5% | 8.56x | 5 | 4.54s | **35268** | 53.6% | 11.36x | 1 | 2.70s | **23736** | 54.4% | 12.57x |
| `vera_rubin` | `EMPIRICAL` | 1/64/64 | 64 | 1.85s | **138288** | 51.0% | 19.36x | 15 | 4.94s | **97118** | 51.8% | 31.29x | 5 | 4.42s | **72331** | 52.5% | 38.31x |
| `rtx4090` | `EMPIRICAL` | 1/8/8 | 1 | 1.78s | **2242** | 52.3% | 0.31x | 1 | 16.82s | **1904** | 52.6% | 0.61x | 1 | 39.59s | **1616** | 52.9% | 0.86x |
| `b200_sxm` | `EMPIRICAL` | 1/8/8 | 64 | 4.42s | **57910** | 54.1% | 8.11x | 5 | 4.68s | **34168** | 54.9% | 11.01x | 1 | 2.75s | **23232** | 55.5% | 12.31x |
| `rtx_pro_6000` | `EMPIRICAL` | 1/8/8 | 4 | 4.01s | **3992** | 51.1% | 0.56x | 1 | 9.73s | **3288** | 51.5% | 1.06x | 1 | 23.40s | **2736** | 51.9% | 1.45x |
| `mi355x` | `EMPIRICAL` | 1/8/8 | 42 | 4.92s | **34157** | 52.0% | 4.78x | 3 | 3.84s | **24984** | 52.5% | 8.05x | 1 | 3.35s | **19120** | 53.1% | 10.13x |
| `rtx5090` | `EMPIRICAL` | 1/8/8 | 4 | 4.07s | **3934** | 51.5% | 0.55x | 1 | 10.18s | **3144** | 51.9% | 1.01x | 1 | 25.06s | **2552** | 52.4% | 1.35x |
| `ppu_zw810e` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | — | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |

# 执行总结 (prefill)

> **模型**:Qwen/Qwen3-235B-A22B-FP8  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`fp8` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TTFT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TTFT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TTFT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20_96gb` | `SOL` | 12 | 4771.6 ms | **10060** | 1 | 6678.1 ms | **4792** | 1 | 21346.2 ms | **3000** |
| `rtx5090` | `SOL` | 6 | 3197.4 ms | **7506** | 1 | 5497.5 ms | **5820** | 1 | 13816.0 ms | **4632** |
| `ascend_950pr` | `SOL` | 19 | 4943.0 ms | **15375** | 1 | 3376.1 ms | **9480** | 1 | 9707.2 ms | **6592** |
| `b300_sxm` | `SOL` | 64 | 2329.8 ms | **109878** | 9 | 4690.7 ms | **61396** | 3 | 4704.8 ms | **40808** |
| `h100_sxm` | `SOL` | 31 | 3228.2 ms | **38412** | 3 | 4069.4 ms | **23592** | 1 | 3909.5 ms | **16368** |
| `mi355x` | `SOL` | 64 | 4023.4 ms | **63628** | 7 | 4960.1 ms | **45160** | 2 | 3775.2 ms | **33904** |
| `h800_sxm` | `SOL` | 30 | 4935.2 ms | **24315** | 2 | 3678.9 ms | **17396** | 1 | 4874.3 ms | **13128** |
| `h20` | `SOL` | 12 | 4771.6 ms | **10060** | 1 | 6678.1 ms | **4792** | 1 | 21346.2 ms | **3000** |
| `l20` | `SOL` | 4 | 4399.4 ms | **3637** | 1 | 10961.9 ms | **2920** | 1 | 26870.8 ms | **2384** |
| `rtx4090_48gb` | `SOL` | 5 | 4725.7 ms | **4232** | 1 | 9125.7 ms | **3508** | 1 | 21828.1 ms | **2928** |
| `rtx4090` | `SOL` | 1 | 946.7 ms | **4225** | 1 | 9125.7 ms | **3508** | 1 | 21828.1 ms | **2928** |
| `rtx_pro_5000` | `SOL` | 8 | 4586.9 ms | **6976** | 1 | 6472.0 ms | **4944** | 1 | 17251.0 ms | **3712** |
| `mi308x` | `SOL` | 15 | 4706.2 ms | **12749** | 1 | 5060.0 ms | **6324** | 1 | 15944.7 ms | **4016** |
| `rtx_pro_6000` | `SOL` | 9 | 4699.6 ms | **7660** | 1 | 5212.6 ms | **6140** | 1 | 12788.8 ms | **5008** |
| `vera_rubin` | `SOL` | 64 | 990.0 ms | **258576** | 25 | 4568.4 ms | **175118** | 9 | 4506.3 ms | **127820** |
| `gb300` | `SOL` | 64 | 2252.6 ms | **113646** | 10 | 4885.2 ms | **65504** | 3 | 4351.2 ms | **44126** |
| `gb200` | `SOL` | 64 | 2430.9 ms | **105310** | 9 | 4597.5 ms | **62644** | 3 | 4485.0 ms | **42810** |
| `h200_sxm` | `SOL` | 48 | 4937.2 ms | **38888** | 3 | 4039.2 ms | **23768** | 1 | 3889.4 ms | **16456** |
| `b200_sxm` | `SOL` | 64 | 2516.7 ms | **101722** | 9 | 4900.9 ms | **58764** | 3 | 4844.9 ms | **39632** |
| `h20` | `EMPIRICAL` | 8 | 4480.8 ms | **7142** | 1 | 10308.2 ms | **3104** | 1 | 33928.1 ms | **1888** |
| `ascend_950pr` | `EMPIRICAL` | 10 | 4675.2 ms | **8556** | 1 | 5897.9 ms | **5424** | 1 | 16716.0 ms | **3824** |
| `h20_96gb` | `EMPIRICAL` | 8 | 4480.8 ms | **7142** | 1 | 10308.2 ms | **3104** | 1 | 33928.1 ms | **1888** |
| `mi308x` | `EMPIRICAL` | 10 | 4560.0 ms | **8772** | 1 | 7898.2 ms | **4052** | 1 | 25499.2 ms | **2512** |
| `h100_sxm` | `EMPIRICAL` | 29 | 4944.6 ms | **23460** | 2 | 4475.7 ms | **14300** | 1 | 6469.0 ms | **9896** |
| `rtx4090_48gb` | `EMPIRICAL` | 2 | 3558.6 ms | **2248** | 1 | 16817.5 ms | **1904** | 1 | 39591.4 ms | **1616** |
| `gb200` | `EMPIRICAL` | 64 | 4302.5 ms | **59500** | 5 | 4417.0 ms | **36224** | 1 | 2560.6 ms | **24994** |
| `rtx_pro_5000` | `EMPIRICAL` | 4 | 4288.8 ms | **3730** | 1 | 11711.3 ms | **2732** | 1 | 30595.9 ms | **2088** |
| `h200_sxm` | `EMPIRICAL` | 29 | 4899.0 ms | **23678** | 2 | 4450.6 ms | **14380** | 1 | 6443.9 ms | **9928** |
| `gb300` | `EMPIRICAL` | 64 | 4079.6 ms | **62751** | 5 | 4277.7 ms | **37403** | 1 | 2504.9 ms | **25550** |
| `h800_sxm` | `EMPIRICAL` | 17 | 4954.8 ms | **13724** | 1 | 3207.5 ms | **9976** | 1 | 8399.2 ms | **7616** |
| `l20` | `EMPIRICAL` | 2 | 4093.3 ms | **1954** | 1 | 19957.3 ms | **1604** | 1 | 48154.7 ms | **1328** |
| `b300_sxm` | `EMPIRICAL` | 64 | 4187.1 ms | **61140** | 5 | 4536.5 ms | **35268** | 1 | 2696.1 ms | **23736** |
| `vera_rubin` | `EMPIRICAL` | 64 | 1851.2 ms | **138288** | 15 | 4942.5 ms | **97118** | 5 | 4424.1 ms | **72331** |
| `rtx4090` | `EMPIRICAL` | 1 | 1783.6 ms | **2242** | 1 | 16817.5 ms | **1904** | 1 | 39591.4 ms | **1616** |
| `b200_sxm` | `EMPIRICAL` | 64 | 4420.6 ms | **57910** | 5 | 4682.5 ms | **34168** | 1 | 2754.4 ms | **23232** |
| `rtx_pro_6000` | `EMPIRICAL` | 4 | 4007.7 ms | **3992** | 1 | 9732.1 ms | **3288** | 1 | 23398.7 ms | **2736** |
| `mi355x` | `EMPIRICAL` | 42 | 4918.5 ms | **34157** | 3 | 3842.2 ms | **24984** | 1 | 3348.0 ms | **19120** |
| `rtx5090` | `EMPIRICAL` | 4 | 4067.1 ms | **3934** | 1 | 10183.5 ms | **3144** | 1 | 25063.8 ms | **2552** |
| `ppu_zw810e` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20_96gb` | `SOL` | 99.1% | 3.0% | 0% | 99.3% | 2.4% | 0% | 99.4% | 1.9% | 0% |
| `rtx5090` | `SOL` | 98.6% | 3.5% | 0% | 98.7% | 3.2% | 0% | 98.7% | 2.9% | 0% |
| `ascend_950pr` | `SOL` | 96.6% | 7.9% | 0% | 97.0% | 7.6% | 0% | 97.3% | 6.2% | 0% |
| `b300_sxm` | `SOL` | 95.0% | 11.0% | 0% | 95.7% | 9.3% | 0% | 96.4% | 8.0% | 0% |
| `h100_sxm` | `SOL` | 95.9% | 12.5% | 0% | 96.4% | 11.1% | 0% | 96.8% | 9.9% | 0% |
| `mi355x` | `SOL` | 97.2% | 6.1% | 0% | 97.4% | 5.6% | 0% | 97.7% | 5.2% | 0% |
| `h800_sxm` | `SOL` | 97.5% | 7.7% | 0% | 97.7% | 7.3% | 0% | 97.9% | 6.7% | 0% |
| `h20` | `SOL` | 99.1% | 3.0% | 0% | 99.3% | 2.4% | 0% | 99.4% | 1.9% | 0% |
| `l20` | `SOL` | 98.6% | 5.2% | 0% | 98.6% | 4.5% | 0% | 98.7% | 4.1% | 0% |
| `rtx4090_48gb` | `SOL` | 98.6% | 5.0% | 0% | 98.6% | 4.5% | 0% | 98.7% | 4.1% | 0% |
| `rtx4090` | `SOL` | 98.6% | 8.0% | 0% | 98.6% | 4.5% | 0% | 98.7% | 4.1% | 0% |
| `rtx_pro_5000` | `SOL` | 98.2% | 4.3% | 0% | 98.4% | 3.9% | 0% | 98.5% | 3.4% | 0% |
| `mi308x` | `SOL` | 99.2% | 2.8% | 0% | 99.3% | 2.4% | 0% | 99.4% | 1.9% | 0% |
| `rtx_pro_6000` | `SOL` | 98.4% | 3.8% | 0% | 98.4% | 3.7% | 0% | 98.5% | 3.3% | 0% |
| `vera_rubin` | `SOL` | 95.8% | 9.0% | 0% | 96.2% | 8.1% | 0% | 96.6% | 7.4% | 0% |
| `gb300` | `SOL` | 94.8% | 11.2% | 0% | 95.6% | 9.6% | 0% | 96.2% | 8.3% | 0% |
| `gb200` | `SOL` | 95.3% | 10.3% | 0% | 95.9% | 9.0% | 0% | 96.4% | 7.8% | 0% |
| `h200_sxm` | `SOL` | 97.2% | 8.7% | 0% | 97.5% | 7.8% | 0% | 97.8% | 7.0% | 0% |
| `b200_sxm` | `SOL` | 95.4% | 10.1% | 0% | 96.0% | 8.7% | 0% | 96.6% | 7.5% | 0% |
| `h20` | `EMPIRICAL` | 72.4% | 2.2% | 0% | 69.5% | 1.7% | 0% | 67.5% | 1.3% | 0% |
| `ascend_950pr` | `EMPIRICAL` | 53.5% | 4.6% | 0% | 54.2% | 4.2% | 0% | 54.9% | 3.5% | 0% |
| `h20_96gb` | `EMPIRICAL` | 72.4% | 2.2% | 0% | 69.5% | 1.7% | 0% | 67.5% | 1.3% | 0% |
| `mi308x` | `EMPIRICAL` | 69.6% | 2.0% | 0% | 67.6% | 1.6% | 0% | 66.1% | 1.3% | 0% |
| `h100_sxm` | `EMPIRICAL` | 58.7% | 7.7% | 0% | 58.8% | 6.9% | 0% | 59.0% | 6.0% | 0% |
| `rtx4090_48gb` | `EMPIRICAL` | 52.3% | 3.2% | 0% | 52.6% | 2.4% | 0% | 52.9% | 2.2% | 0% |
| `gb200` | `EMPIRICAL` | 53.6% | 5.8% | 0% | 54.4% | 5.1% | 0% | 55.0% | 4.5% | 0% |
| `rtx_pro_5000` | `EMPIRICAL` | 52.3% | 2.4% | 0% | 52.9% | 2.1% | 0% | 53.4% | 1.9% | 0% |
| `h200_sxm` | `EMPIRICAL` | 59.3% | 5.4% | 0% | 59.4% | 4.8% | 0% | 59.4% | 4.3% | 0% |
| `gb300` | `EMPIRICAL` | 52.0% | 6.1% | 0% | 53.0% | 5.4% | 0% | 53.9% | 4.7% | 0% |
| `h800_sxm` | `EMPIRICAL` | 54.9% | 4.4% | 0% | 55.3% | 4.3% | 0% | 55.7% | 3.8% | 0% |
| `l20` | `EMPIRICAL` | 52.9% | 3.3% | 0% | 53.2% | 2.4% | 0% | 53.5% | 2.2% | 0% |
| `b300_sxm` | `EMPIRICAL` | 52.5% | 6.1% | 0% | 53.6% | 5.3% | 0% | 54.4% | 4.7% | 0% |
| `vera_rubin` | `EMPIRICAL` | 51.0% | 4.8% | 0% | 51.8% | 4.4% | 0% | 52.5% | 4.0% | 0% |
| `rtx4090` | `EMPIRICAL` | 52.3% | 4.2% | 0% | 52.6% | 2.4% | 0% | 52.9% | 2.2% | 0% |
| `b200_sxm` | `EMPIRICAL` | 54.1% | 5.7% | 0% | 54.9% | 5.0% | 0% | 55.5% | 4.4% | 0% |
| `rtx_pro_6000` | `EMPIRICAL` | 51.1% | 2.2% | 0% | 51.5% | 1.9% | 0% | 51.9% | 1.8% | 0% |
| `mi355x` | `EMPIRICAL` | 52.0% | 3.3% | 0% | 52.5% | 3.1% | 0% | 53.1% | 2.9% | 0% |
| `rtx5090` | `EMPIRICAL` | 51.5% | 1.9% | 0% | 51.9% | 1.7% | 0% | 52.4% | 1.5% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `h20_96gb` (SOL) BS | `h20_96gb` (SOL) TTFT ms | `h20_96gb` (SOL) tok/s/gpu | `rtx5090` (SOL) BS | `rtx5090` (SOL) TTFT ms | `rtx5090` (SOL) tok/s/gpu | `ascend_950pr` (SOL) BS | `ascend_950pr` (SOL) TTFT ms | `ascend_950pr` (SOL) tok/s/gpu | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TTFT ms | `b300_sxm` (SOL) tok/s/gpu | `h100_sxm` (SOL) BS | `h100_sxm` (SOL) TTFT ms | `h100_sxm` (SOL) tok/s/gpu | `mi355x` (SOL) BS | `mi355x` (SOL) TTFT ms | `mi355x` (SOL) tok/s/gpu | `h800_sxm` (SOL) BS | `h800_sxm` (SOL) TTFT ms | `h800_sxm` (SOL) tok/s/gpu | `h20` (SOL) BS | `h20` (SOL) TTFT ms | `h20` (SOL) tok/s/gpu | `l20` (SOL) BS | `l20` (SOL) TTFT ms | `l20` (SOL) tok/s/gpu | `rtx4090_48gb` (SOL) BS | `rtx4090_48gb` (SOL) TTFT ms | `rtx4090_48gb` (SOL) tok/s/gpu | `rtx4090` (SOL) BS | `rtx4090` (SOL) TTFT ms | `rtx4090` (SOL) tok/s/gpu | `rtx_pro_5000` (SOL) BS | `rtx_pro_5000` (SOL) TTFT ms | `rtx_pro_5000` (SOL) tok/s/gpu | `mi308x` (SOL) BS | `mi308x` (SOL) TTFT ms | `mi308x` (SOL) tok/s/gpu | `rtx_pro_6000` (SOL) BS | `rtx_pro_6000` (SOL) TTFT ms | `rtx_pro_6000` (SOL) tok/s/gpu | `vera_rubin` (SOL) BS | `vera_rubin` (SOL) TTFT ms | `vera_rubin` (SOL) tok/s/gpu | `gb300` (SOL) BS | `gb300` (SOL) TTFT ms | `gb300` (SOL) tok/s/gpu | `gb200` (SOL) BS | `gb200` (SOL) TTFT ms | `gb200` (SOL) tok/s/gpu | `h200_sxm` (SOL) BS | `h200_sxm` (SOL) TTFT ms | `h200_sxm` (SOL) tok/s/gpu | `b200_sxm` (SOL) BS | `b200_sxm` (SOL) TTFT ms | `b200_sxm` (SOL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TTFT ms | `h20` (EMPIRICAL) tok/s/gpu | `ascend_950pr` (EMPIRICAL) BS | `ascend_950pr` (EMPIRICAL) TTFT ms | `ascend_950pr` (EMPIRICAL) tok/s/gpu | `h20_96gb` (EMPIRICAL) BS | `h20_96gb` (EMPIRICAL) TTFT ms | `h20_96gb` (EMPIRICAL) tok/s/gpu | `mi308x` (EMPIRICAL) BS | `mi308x` (EMPIRICAL) TTFT ms | `mi308x` (EMPIRICAL) tok/s/gpu | `h100_sxm` (EMPIRICAL) BS | `h100_sxm` (EMPIRICAL) TTFT ms | `h100_sxm` (EMPIRICAL) tok/s/gpu | `rtx4090_48gb` (EMPIRICAL) BS | `rtx4090_48gb` (EMPIRICAL) TTFT ms | `rtx4090_48gb` (EMPIRICAL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TTFT ms | `gb200` (EMPIRICAL) tok/s/gpu | `rtx_pro_5000` (EMPIRICAL) BS | `rtx_pro_5000` (EMPIRICAL) TTFT ms | `rtx_pro_5000` (EMPIRICAL) tok/s/gpu | `h200_sxm` (EMPIRICAL) BS | `h200_sxm` (EMPIRICAL) TTFT ms | `h200_sxm` (EMPIRICAL) tok/s/gpu | `gb300` (EMPIRICAL) BS | `gb300` (EMPIRICAL) TTFT ms | `gb300` (EMPIRICAL) tok/s/gpu | `h800_sxm` (EMPIRICAL) BS | `h800_sxm` (EMPIRICAL) TTFT ms | `h800_sxm` (EMPIRICAL) tok/s/gpu | `l20` (EMPIRICAL) BS | `l20` (EMPIRICAL) TTFT ms | `l20` (EMPIRICAL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TTFT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `vera_rubin` (EMPIRICAL) BS | `vera_rubin` (EMPIRICAL) TTFT ms | `vera_rubin` (EMPIRICAL) tok/s/gpu | `rtx4090` (EMPIRICAL) BS | `rtx4090` (EMPIRICAL) TTFT ms | `rtx4090` (EMPIRICAL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TTFT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu | `rtx_pro_6000` (EMPIRICAL) BS | `rtx_pro_6000` (EMPIRICAL) TTFT ms | `rtx_pro_6000` (EMPIRICAL) tok/s/gpu | `mi355x` (EMPIRICAL) BS | `mi355x` (EMPIRICAL) TTFT ms | `mi355x` (EMPIRICAL) tok/s/gpu | `rtx5090` (EMPIRICAL) BS | `rtx5090` (EMPIRICAL) TTFT ms | `rtx5090` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 12 | 4771.6 | **10060** | 6 | 3197.4 | **7506** | 19 | 4943.0 | **15375** | 64 | 2329.8 | **109878** | 31 | 3228.2 | **38412** | 64 | 4023.4 | **63628** | 30 | 4935.2 | **24315** | 12 | 4771.6 | **10060** | 4 | 4399.4 | **3637** | 5 | 4725.7 | **4232** | 1 | 946.7 | **4225** | 8 | 4586.9 | **6976** | 15 | 4706.2 | **12749** | 9 | 4699.6 | **7660** | 64 | 990.0 | **258576** | 64 | 2252.6 | **113646** | 64 | 2430.9 | **105310** | 48 | 4937.2 | **38888** | 64 | 2516.7 | **101722** | 8 | 4480.8 | **7142** | 10 | 4675.2 | **8556** | 8 | 4480.8 | **7142** | 10 | 4560.0 | **8772** | 29 | 4944.6 | **23460** | 2 | 3558.6 | **2248** | 64 | 4302.5 | **59500** | 4 | 4288.8 | **3730** | 29 | 4899.0 | **23678** | 64 | 4079.6 | **62751** | 17 | 4954.8 | **13724** | 2 | 4093.3 | **1954** | 64 | 4187.1 | **61140** | 64 | 1851.2 | **138288** | 1 | 1783.6 | **2242** | 64 | 4420.6 | **57910** | 4 | 4007.7 | **3992** | 42 | 4918.5 | **34157** | 4 | 4067.1 | **3934** |
| 32000 | 1 | 6678.1 | **4792** | 1 | 5497.5 | **5820** | 1 | 3376.1 | **9480** | 9 | 4690.7 | **61396** | 3 | 4069.4 | **23592** | 7 | 4960.1 | **45160** | 2 | 3678.9 | **17396** | 1 | 6678.1 | **4792** | 1 | 10961.9 | **2920** | 1 | 9125.7 | **3508** | 1 | 9125.7 | **3508** | 1 | 6472.0 | **4944** | 1 | 5060.0 | **6324** | 1 | 5212.6 | **6140** | 25 | 4568.4 | **175118** | 10 | 4885.2 | **65504** | 9 | 4597.5 | **62644** | 3 | 4039.2 | **23768** | 9 | 4900.9 | **58764** | 1 | 10308.2 | **3104** | 1 | 5897.9 | **5424** | 1 | 10308.2 | **3104** | 1 | 7898.2 | **4052** | 2 | 4475.7 | **14300** | 1 | 16817.5 | **1904** | 5 | 4417.0 | **36224** | 1 | 11711.3 | **2732** | 2 | 4450.6 | **14380** | 5 | 4277.7 | **37403** | 1 | 3207.5 | **9976** | 1 | 19957.3 | **1604** | 5 | 4536.5 | **35268** | 15 | 4942.5 | **97118** | 1 | 16817.5 | **1904** | 5 | 4682.5 | **34168** | 1 | 9732.1 | **3288** | 3 | 3842.2 | **24984** | 1 | 10183.5 | **3144** |
| 64000 | 1 | 21346.2 | **3000** | 1 | 13816.0 | **4632** | 1 | 9707.2 | **6592** | 3 | 4704.8 | **40808** | 1 | 3909.5 | **16368** | 2 | 3775.2 | **33904** | 1 | 4874.3 | **13128** | 1 | 21346.2 | **3000** | 1 | 26870.8 | **2384** | 1 | 21828.1 | **2928** | 1 | 21828.1 | **2928** | 1 | 17251.0 | **3712** | 1 | 15944.7 | **4016** | 1 | 12788.8 | **5008** | 9 | 4506.3 | **127820** | 3 | 4351.2 | **44126** | 3 | 4485.0 | **42810** | 1 | 3889.4 | **16456** | 3 | 4844.9 | **39632** | 1 | 33928.1 | **1888** | 1 | 16716.0 | **3824** | 1 | 33928.1 | **1888** | 1 | 25499.2 | **2512** | 1 | 6469.0 | **9896** | 1 | 39591.4 | **1616** | 1 | 2560.6 | **24994** | 1 | 30595.9 | **2088** | 1 | 6443.9 | **9928** | 1 | 2504.9 | **25550** | 1 | 8399.2 | **7616** | 1 | 48154.7 | **1328** | 1 | 2696.1 | **23736** | 5 | 4424.1 | **72331** | 1 | 39591.4 | **1616** | 1 | 2754.4 | **23232** | 1 | 23398.7 | **2736** | 1 | 3348.0 | **19120** | 1 | 25063.8 | **2552** |
# 各 ISL 详细拆解

## ISL=4000, `h20_96gb` (SOL), BS=12, TTFT=4771.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1236.739 | 29.6% | `context_qkv_gemm` (query_gemm, compute): GEMM 24000×9216×4096 (fp8)  → 单次 **6.1214 ms** × 94 层 = **575.413 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 24000×4096×8192 (fp8)  → 单次 **5.4413 ms** × 94 层 = **511.478 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **1.5941 ms** × 94 层 = **149.847 ms** |
| Logits + Other | 0.048 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0480 ms** × 1 层 = **0.048 ms** |
| * Elementwise / Norm | 36.061 | 0.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 94 层 = **18.030 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 94 层 = **18.030 ms** |
| * GEMM | 15.984 | 0.4% | `context_router_gemm` (query_gemm, compute): GEMM 24000×128×4096 (float16)  → 单次 **0.1700 ms** × 94 层 = **15.984 ms** |
| * MoE Communication | 581.681 | 13.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=24000·topk=8, H=4096, D+C=786,432,000+1,572,864,000B, intra on bw=450,000,000,000B/s  → 单次 **6.1881 ms** × 94 层 = **581.681 ms** |
| * MoE Compute | 2301.653 | 55.2% | `context_moe` (query_moe, compute): MoE tok=192000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **24.4857 ms** × 94 层 = **2301.653 ms** |
| **总计** | **4172.165** | **100%** | |

> 通信合计:581.68 ms(13.9%)  — 计算合计:3590.48 ms(86.1%)  — 通信/计算 = 0.16×

## ISL=4000, `rtx5090` (SOL), BS=6, TTFT=3197.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 122.329 | 4.0% | `context_qkv_gemm` (query_gemm, compute): GEMM 12000×9216×4096 (nvfp4)  → 单次 **0.5399 ms** × 94 层 = **50.752 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 12000×4096×8192 (nvfp4)  → 单次 **0.4799 ms** × 94 层 = **45.113 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.2815 ms** × 94 层 = **26.465 ms** |
| Logits + Other | 0.055 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0546 ms** × 1 层 = **0.055 ms** |
| * Elementwise / Norm | 41.069 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2185 ms** × 94 层 = **20.535 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2185 ms** × 94 层 = **20.535 ms** |
| * GEMM | 5.349 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 12000×128×4096 (float16)  → 单次 **0.0569 ms** × 94 层 = **5.349 ms** |
| * MoE Communication | 2719.696 | 88.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=12000·topk=8, H=4096, D+C=393,216,000+786,432,000B, intra on bw=48,000,000,000B/s  → 单次 **28.9329 ms** × 94 层 = **2719.696 ms** |
| * MoE Compute | 203.006 | 6.6% | `context_moe` (query_moe, compute): MoE tok=96000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **2.1596 ms** × 94 层 = **203.006 ms** |
| **总计** | **3091.505** | **100%** | |

> 通信合计:2719.70 ms(88.0%)  — 计算合计:371.81 ms(12.0%)  — 通信/计算 = 7.31×

## ISL=4000, `ascend_950pr` (SOL), BS=19, TTFT=4943.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 406.155 | 8.8% | `context_qkv_gemm` (query_gemm, compute): GEMM 38000×9216×4096 (nvfp4)  → 单次 **1.7931 ms** × 94 层 = **168.548 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 38000×4096×8192 (nvfp4)  → 单次 **1.5938 ms** × 94 层 = **149.821 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.9339 ms** × 94 层 = **87.786 ms** |
| Logits + Other | 0.195 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 311,296,000B  → 单次 **0.1946 ms** × 1 层 = **0.195 ms** |
| * Elementwise / Norm | 146.309 | 3.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,245,184,000B  → 单次 **0.7782 ms** × 94 层 = **73.155 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,245,184,000B  → 单次 **0.7782 ms** × 94 层 = **73.155 ms** |
| * GEMM | 18.922 | 0.4% | `context_router_gemm` (query_gemm, memory): GEMM 38000×128×4096 (float16)  → 单次 **0.2013 ms** × 94 层 = **18.922 ms** |
| * MoE Communication | 3346.088 | 72.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=38000·topk=8, H=4096, D+C=1,245,184,000+2,490,368,000B, intra on bw=1.500e+11B/s  → 单次 **35.5967 ms** × 94 层 = **3346.088 ms** |
| * MoE Compute | 674.192 | 14.7% | `context_moe` (query_moe, compute): MoE tok=152000·topk=8, H=4096, I=1536, E=128/EP=4  → 单次 **7.1723 ms** × 94 层 = **674.192 ms** |
| **总计** | **4591.861** | **100%** | |

> 通信合计:3346.09 ms(72.9%)  — 计算合计:1245.77 ms(27.1%)  — 通信/计算 = 2.69×

## ISL=4000, `b300_sxm` (SOL), BS=64, TTFT=2329.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 183.299 | 8.6% | `context_qkv_gemm` (query_gemm, compute): GEMM 128000×9216×4096 (nvfp4)  → 单次 **0.7363 ms** × 94 层 = **69.210 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×4096×8192 (nvfp4)  → 单次 **0.6545 ms** × 94 层 = **61.520 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.5592 ms** × 94 层 = **52.569 ms** |
| Logits + Other | 0.131 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.1311 ms** × 1 层 = **0.131 ms** |
| * Elementwise / Norm | 98.566 | 4.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **0.5243 ms** × 94 层 = **49.283 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **0.5243 ms** × 94 层 = **49.283 ms** |
| * GEMM | 12.718 | 0.6% | `context_router_gemm` (query_gemm, memory): GEMM 128000×128×4096 (float16)  → 单次 **0.1353 ms** × 94 层 = **12.718 ms** |
| * MoE Communication | 1548.016 | 73.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=4096, D+C=4,194,304,000+8,388,608,000B, intra on bw=900,000,000,000B/s  → 单次 **16.4683 ms** × 94 层 = **1548.016 ms** |
| * MoE Compute | 276.841 | 13.1% | `context_moe` (query_moe, compute): MoE tok=1024000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **2.9451 ms** × 94 层 = **276.841 ms** |
| **总计** | **2119.572** | **100%** | |

> 通信合计:1548.02 ms(73.0%)  — 计算合计:571.56 ms(27.0%)  — 通信/计算 = 2.71×

## ISL=4000, `h100_sxm` (SOL), BS=31, TTFT=3228.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 478.106 | 16.0% | `context_qkv_gemm` (query_gemm, compute): GEMM 62000×9216×4096 (fp8)  → 单次 **2.3665 ms** × 94 层 = **222.447 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 62000×4096×8192 (fp8)  → 单次 **2.1035 ms** × 94 层 = **197.730 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.6163 ms** × 94 层 = **57.929 ms** |
| Logits + Other | 0.152 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 507,904,000B  → 单次 **0.1516 ms** × 1 层 = **0.152 ms** |
| * Elementwise / Norm | 114.013 | 3.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,031,616,000B  → 单次 **0.6065 ms** × 94 层 = **57.007 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,031,616,000B  → 单次 **0.6065 ms** × 94 层 = **57.007 ms** |
| * GEMM | 14.726 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 62000×128×4096 (float16)  → 单次 **0.1567 ms** × 94 层 = **14.726 ms** |
| * MoE Communication | 1499.699 | 50.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=62000·topk=8, H=4096, D+C=2,031,616,000+4,063,232,000B, intra on bw=450,000,000,000B/s  → 单次 **15.9542 ms** × 94 层 = **1499.699 ms** |
| * MoE Compute | 889.786 | 29.7% | `context_moe` (query_moe, compute): MoE tok=496000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **9.4658 ms** × 94 层 = **889.786 ms** |
| **总计** | **2996.482** | **100%** | |

> 通信合计:1499.70 ms(50.0%)  — 计算合计:1496.78 ms(50.0%)  — 通信/计算 = 1.00×

## ISL=4000, `mi355x` (SOL), BS=64, TTFT=4023.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 217.461 | 5.7% | `context_qkv_gemm` (query_gemm, compute): GEMM 128000×9216×4096 (nvfp4)  → 单次 **0.9600 ms** × 94 层 = **90.243 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×4096×8192 (nvfp4)  → 单次 **0.8534 ms** × 94 层 = **80.216 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.5000 ms** × 94 层 = **47.002 ms** |
| Logits + Other | 0.131 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.1311 ms** × 1 层 = **0.131 ms** |
| * Elementwise / Norm | 98.566 | 2.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **0.5243 ms** × 94 层 = **49.283 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **0.5243 ms** × 94 层 = **49.283 ms** |
| * GEMM | 12.718 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 128000×128×4096 (float16)  → 单次 **0.1353 ms** × 94 层 = **12.718 ms** |
| * MoE Communication | 3145.518 | 82.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=4096, D+C=4,194,304,000+8,388,608,000B, intra on bw=5.375e+11B/s  → 单次 **33.4630 ms** × 94 层 = **3145.518 ms** |
| * MoE Compute | 360.972 | 9.4% | `context_moe` (query_moe, compute): MoE tok=1024000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **3.8401 ms** × 94 层 = **360.972 ms** |
| **总计** | **3835.365** | **100%** | |

> 通信合计:3145.52 ms(82.0%)  — 计算合计:689.85 ms(18.0%)  — 通信/计算 = 4.56×

## ISL=4000, `h800_sxm` (SOL), BS=30, TTFT=4935.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 462.449 | 9.8% | `context_qkv_gemm` (query_gemm, compute): GEMM 60000×9216×4096 (fp8)  → 单次 **2.2890 ms** × 94 层 = **215.162 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 60000×4096×8192 (fp8)  → 单次 **2.0346 ms** × 94 层 = **191.255 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.5961 ms** × 94 层 = **56.032 ms** |
| Logits + Other | 0.147 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 491,520,000B  → 单次 **0.1467 ms** × 1 层 = **0.147 ms** |
| * Elementwise / Norm | 110.335 | 2.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,966,080,000B  → 单次 **0.5869 ms** × 94 层 = **55.168 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,966,080,000B  → 单次 **0.5869 ms** × 94 层 = **55.168 ms** |
| * GEMM | 14.252 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 60000×128×4096 (float16)  → 单次 **0.1516 ms** × 94 层 = **14.252 ms** |
| * MoE Communication | 3263.260 | 69.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=60000·topk=8, H=4096, D+C=1,966,080,000+3,932,160,000B, intra on bw=200,000,000,000B/s  → 单次 **34.7155 ms** × 94 层 = **3263.260 ms** |
| * MoE Compute | 860.648 | 18.3% | `context_moe` (query_moe, compute): MoE tok=480000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **9.1558 ms** × 94 层 = **860.648 ms** |
| **总计** | **4711.092** | **100%** | |

> 通信合计:3263.26 ms(69.3%)  — 计算合计:1447.83 ms(30.7%)  — 通信/计算 = 2.25×

## ISL=4000, `h20` (SOL), BS=12, TTFT=4771.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1236.739 | 29.6% | `context_qkv_gemm` (query_gemm, compute): GEMM 24000×9216×4096 (fp8)  → 单次 **6.1214 ms** × 94 层 = **575.413 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 24000×4096×8192 (fp8)  → 单次 **5.4413 ms** × 94 层 = **511.478 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **1.5941 ms** × 94 层 = **149.847 ms** |
| Logits + Other | 0.048 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0480 ms** × 1 层 = **0.048 ms** |
| * Elementwise / Norm | 36.061 | 0.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 94 层 = **18.030 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 94 层 = **18.030 ms** |
| * GEMM | 15.984 | 0.4% | `context_router_gemm` (query_gemm, compute): GEMM 24000×128×4096 (float16)  → 单次 **0.1700 ms** × 94 层 = **15.984 ms** |
| * MoE Communication | 581.681 | 13.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=24000·topk=8, H=4096, D+C=786,432,000+1,572,864,000B, intra on bw=450,000,000,000B/s  → 单次 **6.1881 ms** × 94 层 = **581.681 ms** |
| * MoE Compute | 2301.653 | 55.2% | `context_moe` (query_moe, compute): MoE tok=192000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **24.4857 ms** × 94 层 = **2301.653 ms** |
| **总计** | **4172.165** | **100%** | |

> 通信合计:581.68 ms(13.9%)  — 计算合计:3590.48 ms(86.1%)  — 通信/计算 = 0.16×

## ISL=4000, `l20` (SOL), BS=4, TTFT=4399.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 255.283 | 6.0% | `context_qkv_gemm` (query_gemm, compute): GEMM 8000×9216×4096 (fp8)  → 单次 **1.2636 ms** × 94 层 = **118.774 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 8000×4096×8192 (fp8)  → 单次 **1.1232 ms** × 94 层 = **105.577 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.3291 ms** × 94 层 = **30.932 ms** |
| Logits + Other | 0.076 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 65,536,000B  → 单次 **0.0759 ms** × 1 层 = **0.076 ms** |
| * Elementwise / Norm | 57.041 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.3034 ms** × 94 层 = **28.520 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.3034 ms** × 94 层 = **28.520 ms** |
| * GEMM | 7.467 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 8000×128×4096 (float16)  → 单次 **0.0794 ms** × 94 层 = **7.467 ms** |
| * MoE Communication | 3480.685 | 81.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=8000·topk=8, H=4096, D+C=262,144,000+524,288,000B, intra on bw=25,000,000,000B/s  → 单次 **37.0286 ms** × 94 层 = **3480.685 ms** |
| * MoE Compute | 475.097 | 11.1% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **5.0542 ms** × 94 层 = **475.097 ms** |
| **总计** | **4275.649** | **100%** | |

> 通信合计:3480.69 ms(81.4%)  — 计算合计:794.96 ms(18.6%)  — 通信/计算 = 4.38×

## ISL=4000, `rtx4090_48gb` (SOL), BS=5, TTFT=4725.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 230.759 | 5.0% | `context_qkv_gemm` (query_gemm, compute): GEMM 10000×9216×4096 (fp8)  → 单次 **1.1422 ms** × 94 层 = **107.364 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 10000×4096×8192 (fp8)  → 单次 **1.0153 ms** × 94 层 = **95.435 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.2974 ms** × 94 层 = **27.960 ms** |
| Logits + Other | 0.081 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 81,920,000B  → 单次 **0.0813 ms** × 1 层 = **0.081 ms** |
| * Elementwise / Norm | 61.115 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 327,680,000B  → 单次 **0.3251 ms** × 94 层 = **30.557 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 327,680,000B  → 单次 **0.3251 ms** × 94 层 = **30.557 ms** |
| * GEMM | 7.976 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 10000×128×4096 (float16)  → 单次 **0.0848 ms** × 94 层 = **7.976 ms** |
| * MoE Communication | 3884.475 | 84.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=10000·topk=8, H=4096, D+C=327,680,000+655,360,000B, intra on bw=28,000,000,000B/s  → 单次 **41.3242 ms** × 94 层 = **3884.475 ms** |
| * MoE Compute | 429.456 | 9.3% | `context_moe` (query_moe, compute): MoE tok=80000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **4.5687 ms** × 94 层 = **429.456 ms** |
| **总计** | **4613.862** | **100%** | |

> 通信合计:3884.47 ms(84.2%)  — 计算合计:729.39 ms(15.8%)  — 通信/计算 = 5.33×

## ISL=4000, `rtx4090` (SOL), BS=1, TTFT=946.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 46.152 | 5.0% | `context_qkv_gemm` (query_gemm, compute): GEMM 2000×9216×4096 (fp8)  → 单次 **0.2284 ms** × 94 层 = **21.473 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 2000×4096×8192 (fp8)  → 单次 **0.2031 ms** × 94 层 = **19.087 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.0595 ms** × 94 层 = **5.593 ms** |
| Logits + Other | 0.016 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 16,384,000B  → 单次 **0.0163 ms** × 1 层 = **0.016 ms** |
| * Elementwise / Norm | 12.223 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 65,536,000B  → 单次 **0.0650 ms** × 94 层 = **6.111 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 65,536,000B  → 单次 **0.0650 ms** × 94 层 = **6.111 ms** |
| * GEMM | 1.673 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 2000×128×4096 (float16)  → 单次 **0.0178 ms** × 94 层 = **1.673 ms** |
| * MoE Communication | 778.399 | 84.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=2000·topk=8, H=4096, D+C=65,536,000+131,072,000B, intra on bw=28,000,000,000B/s  → 单次 **8.2808 ms** × 94 层 = **778.399 ms** |
| * MoE Compute | 85.891 | 9.3% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.9137 ms** × 94 层 = **85.891 ms** |
| **总计** | **924.355** | **100%** | |

> 通信合计:778.40 ms(84.2%)  — 计算合计:145.96 ms(15.8%)  — 通信/计算 = 5.33×

## ISL=4000, `rtx_pro_5000` (SOL), BS=8, TTFT=4586.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 249.199 | 5.7% | `context_qkv_gemm` (query_gemm, compute): GEMM 16000×9216×4096 (nvfp4)  → 单次 **1.1001 ms** × 94 层 = **103.414 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×4096×8192 (nvfp4)  → 单次 **0.9779 ms** × 94 层 = **91.923 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.5730 ms** × 94 层 = **53.862 ms** |
| Logits + Other | 0.098 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 131,072,000B  → 单次 **0.0975 ms** × 1 层 = **0.098 ms** |
| * Elementwise / Norm | 73.338 | 1.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.3901 ms** × 94 层 = **36.669 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.3901 ms** × 94 层 = **36.669 ms** |
| * GEMM | 9.527 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 16000×128×4096 (float16)  → 单次 **0.1014 ms** × 94 层 = **9.527 ms** |
| * MoE Communication | 3625.635 | 82.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=48,000,000,000B/s  → 单次 **38.5706 ms** × 94 层 = **3625.635 ms** |
| * MoE Compute | 413.655 | 9.5% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **4.4006 ms** × 94 层 = **413.655 ms** |
| **总计** | **4371.451** | **100%** | |

> 通信合计:3625.64 ms(82.9%)  — 计算合计:745.82 ms(17.1%)  — 通信/计算 = 4.86×

## ISL=4000, `mi308x` (SOL), BS=15, TTFT=4706.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1127.077 | 27.1% | `context_qkv_gemm` (query_gemm, compute): GEMM 30000×9216×4096 (fp8)  → 单次 **5.5786 ms** × 94 层 = **524.391 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 30000×4096×8192 (fp8)  → 单次 **4.9588 ms** × 94 层 = **466.126 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **1.4528 ms** × 94 层 = **136.560 ms** |
| Logits + Other | 0.046 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 245,760,000B  → 单次 **0.0464 ms** × 1 层 = **0.046 ms** |
| * Elementwise / Norm | 34.870 | 0.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 983,040,000B  → 单次 **0.1855 ms** × 94 层 = **17.435 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 983,040,000B  → 单次 **0.1855 ms** × 94 层 = **17.435 ms** |
| * GEMM | 14.566 | 0.4% | `context_router_gemm` (query_gemm, compute): GEMM 30000×128×4096 (float16)  → 单次 **0.1550 ms** × 94 层 = **14.566 ms** |
| * MoE Communication | 885.864 | 21.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=30000·topk=8, H=4096, D+C=983,040,000+1,966,080,000B, intra on bw=4.480e+11B/s  → 单次 **9.4241 ms** × 94 层 = **885.864 ms** |
| * MoE Compute | 2097.565 | 50.4% | `context_moe` (query_moe, compute): MoE tok=240000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **22.3145 ms** × 94 层 = **2097.565 ms** |
| **总计** | **4159.989** | **100%** | |

> 通信合计:885.86 ms(21.3%)  — 计算合计:3274.13 ms(78.7%)  — 通信/计算 = 0.27×

## ISL=4000, `rtx_pro_6000` (SOL), BS=9, TTFT=4699.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 153.911 | 3.4% | `context_qkv_gemm` (query_gemm, compute): GEMM 18000×9216×4096 (nvfp4)  → 单次 **0.6795 ms** × 94 层 = **63.871 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 18000×4096×8192 (nvfp4)  → 单次 **0.6040 ms** × 94 层 = **56.774 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.3539 ms** × 94 层 = **33.266 ms** |
| Logits + Other | 0.092 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 147,456,000B  → 单次 **0.0923 ms** × 1 层 = **0.092 ms** |
| * Elementwise / Norm | 69.435 | 1.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.3693 ms** × 94 层 = **34.717 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.3693 ms** × 94 层 = **34.717 ms** |
| * GEMM | 9.012 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 18000×128×4096 (float16)  → 单次 **0.0959 ms** × 94 层 = **9.012 ms** |
| * MoE Communication | 4078.605 | 89.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=18000·topk=8, H=4096, D+C=589,824,000+1,179,648,000B, intra on bw=48,000,000,000B/s  → 单次 **43.3894 ms** × 94 层 = **4078.605 ms** |
| * MoE Compute | 255.483 | 5.6% | `context_moe` (query_moe, compute): MoE tok=144000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **2.7179 ms** × 94 层 = **255.483 ms** |
| **总计** | **4566.539** | **100%** | |

> 通信合计:4078.60 ms(89.3%)  — 计算合计:487.93 ms(10.7%)  — 通信/计算 = 8.36×

## ISL=4000, `vera_rubin` (SOL), BS=64, TTFT=990.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 47.834 | 5.1% | `context_qkv_gemm` (query_gemm, compute): GEMM 128000×9216×4096 (nvfp4)  → 单次 **0.1933 ms** × 94 层 = **18.168 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×4096×8192 (nvfp4)  → 单次 **0.1718 ms** × 94 层 = **16.149 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.1438 ms** × 94 层 = **13.518 ms** |
| Logits + Other | 0.048 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.0477 ms** × 1 层 = **0.048 ms** |
| * Elementwise / Norm | 35.842 | 3.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **0.1907 ms** × 94 层 = **17.921 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **0.1907 ms** × 94 层 = **17.921 ms** |
| * GEMM | 4.625 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 128000×128×4096 (float16)  → 单次 **0.0492 ms** × 94 层 = **4.625 ms** |
| * MoE Communication | 774.948 | 82.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=4096, D+C=4,194,304,000+8,388,608,000B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **8.2441 ms** × 94 层 = **774.948 ms** |
| * MoE Compute | 72.671 | 7.8% | `context_moe` (query_moe, compute): MoE tok=8192000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.7731 ms** × 94 层 = **72.671 ms** |
| **总计** | **935.968** | **100%** | |

> 通信合计:774.95 ms(82.8%)  — 计算合计:161.02 ms(17.2%)  — 通信/计算 = 4.81×

## ISL=4000, `gb300` (SOL), BS=64, TTFT=2252.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 161.701 | 7.8% | `context_qkv_gemm` (query_gemm, compute): GEMM 128000×9216×4096 (nvfp4)  → 单次 **0.6442 ms** × 94 层 = **60.559 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×4096×8192 (nvfp4)  → 单次 **0.5727 ms** × 94 层 = **53.830 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.5033 ms** × 94 层 = **47.312 ms** |
| Logits + Other | 0.131 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.1311 ms** × 1 层 = **0.131 ms** |
| * Elementwise / Norm | 98.566 | 4.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **0.5243 ms** × 94 层 = **49.283 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **0.5243 ms** × 94 层 = **49.283 ms** |
| * GEMM | 12.718 | 0.6% | `context_router_gemm` (query_gemm, memory): GEMM 128000×128×4096 (float16)  → 单次 **0.1353 ms** × 94 层 = **12.718 ms** |
| * MoE Communication | 1548.016 | 75.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=4096, D+C=4,194,304,000+8,388,608,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **16.4683 ms** × 94 层 = **1548.016 ms** |
| * MoE Compute | 242.236 | 11.7% | `context_moe` (query_moe, compute): MoE tok=8192000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **2.5770 ms** × 94 层 = **242.236 ms** |
| **总计** | **2063.368** | **100%** | |

> 通信合计:1548.02 ms(75.0%)  — 计算合计:515.35 ms(25.0%)  — 通信/计算 = 3.00×

## ISL=4000, `gb200` (SOL), BS=64, TTFT=2430.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 218.896 | 9.8% | `context_qkv_gemm` (query_gemm, compute): GEMM 128000×9216×4096 (nvfp4)  → 单次 **0.9664 ms** × 94 层 = **90.839 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×4096×8192 (nvfp4)  → 单次 **0.8590 ms** × 94 层 = **80.745 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.5033 ms** × 94 层 = **47.312 ms** |
| Logits + Other | 0.131 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.1311 ms** × 1 层 = **0.131 ms** |
| * Elementwise / Norm | 98.566 | 4.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **0.5243 ms** × 94 层 = **49.283 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **0.5243 ms** × 94 层 = **49.283 ms** |
| * GEMM | 12.718 | 0.6% | `context_router_gemm` (query_gemm, memory): GEMM 128000×128×4096 (float16)  → 单次 **0.1353 ms** × 94 层 = **12.718 ms** |
| * MoE Communication | 1548.016 | 69.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=4096, D+C=4,194,304,000+8,388,608,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **16.4683 ms** × 94 层 = **1548.016 ms** |
| * MoE Compute | 363.354 | 16.2% | `context_moe` (query_moe, compute): MoE tok=8192000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **3.8655 ms** × 94 层 = **363.354 ms** |
| **总计** | **2241.681** | **100%** | |

> 通信合计:1548.02 ms(69.1%)  — 计算合计:693.67 ms(30.9%)  — 通信/计算 = 2.23×

## ISL=4000, `h200_sxm` (SOL), BS=48, TTFT=4937.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 740.293 | 16.2% | `context_qkv_gemm` (query_gemm, compute): GEMM 96000×9216×4096 (fp8)  → 单次 **3.6642 ms** × 94 层 = **344.433 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 96000×4096×8192 (fp8)  → 单次 **3.2571 ms** × 94 层 = **306.163 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.9542 ms** × 94 层 = **89.696 ms** |
| Logits + Other | 0.164 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1638 ms** × 1 层 = **0.164 ms** |
| * Elementwise / Norm | 123.208 | 2.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.6554 ms** × 94 层 = **61.604 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.6554 ms** × 94 层 = **61.604 ms** |
| * GEMM | 15.903 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 96000×128×4096 (float16)  → 单次 **0.1692 ms** × 94 层 = **15.903 ms** |
| * MoE Communication | 2321.083 | 50.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=96000·topk=8, H=4096, D+C=3,145,728,000+6,291,456,000B, intra on bw=450,000,000,000B/s  → 单次 **24.6924 ms** × 94 层 = **2321.083 ms** |
| * MoE Compute | 1377.733 | 30.1% | `context_moe` (query_moe, compute): MoE tok=768000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **14.6567 ms** × 94 层 = **1377.733 ms** |
| **总计** | **4578.384** | **100%** | |

> 通信合计:2321.08 ms(50.7%)  — 计算合计:2257.30 ms(49.3%)  — 通信/计算 = 1.03×

## ISL=4000, `b200_sxm` (SOL), BS=64, TTFT=2516.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 243.218 | 10.5% | `context_qkv_gemm` (query_gemm, compute): GEMM 128000×9216×4096 (nvfp4)  → 单次 **1.0737 ms** × 94 层 = **100.932 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×4096×8192 (nvfp4)  → 单次 **0.9544 ms** × 94 层 = **89.717 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.5592 ms** × 94 层 = **52.569 ms** |
| Logits + Other | 0.131 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.1311 ms** × 1 层 = **0.131 ms** |
| * Elementwise / Norm | 98.566 | 4.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **0.5243 ms** × 94 层 = **49.283 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **0.5243 ms** × 94 层 = **49.283 ms** |
| * GEMM | 12.718 | 0.6% | `context_router_gemm` (query_gemm, memory): GEMM 128000×128×4096 (float16)  → 单次 **0.1353 ms** × 94 层 = **12.718 ms** |
| * MoE Communication | 1548.016 | 67.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=4096, D+C=4,194,304,000+8,388,608,000B, intra on bw=900,000,000,000B/s  → 单次 **16.4683 ms** × 94 层 = **1548.016 ms** |
| * MoE Compute | 403.727 | 17.5% | `context_moe` (query_moe, compute): MoE tok=1024000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **4.2950 ms** × 94 层 = **403.727 ms** |
| **总计** | **2306.375** | **100%** | |

> 通信合计:1548.02 ms(67.1%)  — 计算合计:758.36 ms(32.9%)  — 通信/计算 = 2.04×

## ISL=32000, `gb200` (SOL), BS=9, TTFT=4597.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 618.838 | 21.4% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **4.5298 ms** × 94 层 = **425.806 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 144000×9216×4096 (nvfp4)  → 单次 **1.0872 ms** × 94 层 = **102.193 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 144000×4096×8192 (nvfp4)  → 单次 **0.9664 ms** × 94 层 = **90.839 ms** |
| Logits + Other | 0.147 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.1475 ms** × 1 层 = **0.147 ms** |
| * Elementwise / Norm | 110.887 | 3.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 4,718,592,000B  → 单次 **0.5898 ms** × 94 层 = **55.443 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 4,718,592,000B  → 单次 **0.5898 ms** × 94 层 = **55.443 ms** |
| * GEMM | 14.306 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 144000×128×4096 (float16)  → 单次 **0.1522 ms** × 94 层 = **14.306 ms** |
| * MoE Communication | 1741.283 | 60.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=144000·topk=8, H=4096, D+C=4,718,592,000+9,437,184,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **18.5243 ms** × 94 层 = **1741.283 ms** |
| * MoE Compute | 408.774 | 14.1% | `context_moe` (query_moe, compute): MoE tok=9216000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **4.3487 ms** × 94 层 = **408.774 ms** |
| **总计** | **2894.235** | **100%** | |

> 通信合计:1741.28 ms(60.2%)  — 计算合计:1152.95 ms(39.8%)  — 通信/计算 = 1.51×

## ISL=32000, `h20_96gb` (SOL), BS=1, TTFT=6678.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1523.779 | 43.8% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **8.5020 ms** × 94 层 = **799.185 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×9216×4096 (fp8)  → 单次 **4.0809 ms** × 94 层 = **383.609 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×4096×8192 (fp8)  → 单次 **3.6275 ms** × 94 层 = **340.986 ms** |
| Logits + Other | 0.032 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 131,072,000B  → 单次 **0.0320 ms** × 1 层 = **0.032 ms** |
| * Elementwise / Norm | 24.041 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.1279 ms** × 94 层 = **12.020 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.1279 ms** × 94 层 = **12.020 ms** |
| * GEMM | 10.656 | 0.3% | `context_router_gemm` (query_gemm, compute): GEMM 16000×128×4096 (float16)  → 单次 **0.1134 ms** × 94 层 = **10.656 ms** |
| * MoE Communication | 388.414 | 11.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=450,000,000,000B/s  → 单次 **4.1321 ms** × 94 层 = **388.414 ms** |
| * MoE Compute | 1534.435 | 44.1% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **16.3238 ms** × 94 层 = **1534.435 ms** |
| **总计** | **3481.357** | **100%** | |

> 通信合计:388.41 ms(11.2%)  — 计算合计:3092.94 ms(88.8%)  — 通信/计算 = 0.13×

## ISL=32000, `b300_sxm` (SOL), BS=9, TTFT=4690.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 620.190 | 22.2% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **5.0332 ms** × 94 层 = **473.118 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 144000×9216×4096 (nvfp4)  → 单次 **0.8283 ms** × 94 层 = **77.862 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 144000×4096×8192 (nvfp4)  → 单次 **0.7363 ms** × 94 层 = **69.210 ms** |
| Logits + Other | 0.147 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.1475 ms** × 1 层 = **0.147 ms** |
| * Elementwise / Norm | 110.887 | 4.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 4,718,592,000B  → 单次 **0.5898 ms** × 94 层 = **55.443 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 4,718,592,000B  → 单次 **0.5898 ms** × 94 层 = **55.443 ms** |
| * GEMM | 14.306 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 144000×128×4096 (float16)  → 单次 **0.1522 ms** × 94 层 = **14.306 ms** |
| * MoE Communication | 1741.283 | 62.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=144000·topk=8, H=4096, D+C=4,718,592,000+9,437,184,000B, intra on bw=900,000,000,000B/s  → 单次 **18.5243 ms** × 94 层 = **1741.283 ms** |
| * MoE Compute | 311.446 | 11.1% | `context_moe` (query_moe, compute): MoE tok=1152000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **3.3133 ms** × 94 层 = **311.446 ms** |
| **总计** | **2798.259** | **100%** | |

> 通信合计:1741.28 ms(62.2%)  — 计算合计:1056.98 ms(37.8%)  — 通信/计算 = 1.65×

## ISL=32000, `gb300` (SOL), BS=10, TTFT=4885.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 616.104 | 20.6% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **5.0332 ms** × 94 层 = **473.118 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 160000×9216×4096 (nvfp4)  → 单次 **0.8053 ms** × 94 层 = **75.699 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 160000×4096×8192 (nvfp4)  → 单次 **0.7158 ms** × 94 层 = **67.288 ms** |
| Logits + Other | 0.164 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.1638 ms** × 1 层 = **0.164 ms** |
| * Elementwise / Norm | 123.208 | 4.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **0.6554 ms** × 94 层 = **61.604 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **0.6554 ms** × 94 层 = **61.604 ms** |
| * GEMM | 15.895 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 160000×128×4096 (float16)  → 单次 **0.1691 ms** × 94 层 = **15.895 ms** |
| * MoE Communication | 1934.549 | 64.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=160000·topk=8, H=4096, D+C=5,242,880,000+10,485,760,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **20.5803 ms** × 94 层 = **1934.549 ms** |
| * MoE Compute | 302.795 | 10.1% | `context_moe` (query_moe, compute): MoE tok=10240000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **3.2212 ms** × 94 层 = **302.795 ms** |
| **总计** | **2992.715** | **100%** | |

> 通信合计:1934.55 ms(64.6%)  — 计算合计:1058.17 ms(35.4%)  — 通信/计算 = 1.83×

## ISL=32000, `h20` (SOL), BS=1, TTFT=6678.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1523.779 | 43.8% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **8.5020 ms** × 94 层 = **799.185 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×9216×4096 (fp8)  → 单次 **4.0809 ms** × 94 层 = **383.609 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×4096×8192 (fp8)  → 单次 **3.6275 ms** × 94 层 = **340.986 ms** |
| Logits + Other | 0.032 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 131,072,000B  → 单次 **0.0320 ms** × 1 层 = **0.032 ms** |
| * Elementwise / Norm | 24.041 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.1279 ms** × 94 层 = **12.020 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.1279 ms** × 94 层 = **12.020 ms** |
| * GEMM | 10.656 | 0.3% | `context_router_gemm` (query_gemm, compute): GEMM 16000×128×4096 (float16)  → 单次 **0.1134 ms** × 94 层 = **10.656 ms** |
| * MoE Communication | 388.414 | 11.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=450,000,000,000B/s  → 单次 **4.1321 ms** × 94 层 = **388.414 ms** |
| * MoE Compute | 1534.435 | 44.1% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **16.3238 ms** × 94 层 = **1534.435 ms** |
| **总计** | **3481.357** | **100%** | |

> 通信合计:388.41 ms(11.2%)  — 计算合计:3092.94 ms(88.8%)  — 通信/计算 = 0.13×

## ISL=32000, `h100_sxm` (SOL), BS=3, TTFT=4069.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 684.083 | 26.0% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **3.8169 ms** × 94 层 = **358.785 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 48000×9216×4096 (fp8)  → 单次 **1.8321 ms** × 94 层 = **172.217 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 48000×4096×8192 (fp8)  → 单次 **1.6285 ms** × 94 层 = **153.081 ms** |
| Logits + Other | 0.117 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1174 ms** × 1 层 = **0.117 ms** |
| * Elementwise / Norm | 88.268 | 3.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 94 层 = **44.134 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 94 层 = **44.134 ms** |
| * GEMM | 11.408 | 0.4% | `context_router_gemm` (query_gemm, memory): GEMM 48000×128×4096 (float16)  → 单次 **0.1214 ms** × 94 层 = **11.408 ms** |
| * MoE Communication | 1161.482 | 44.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=48000·topk=8, H=4096, D+C=1,572,864,000+3,145,728,000B, intra on bw=450,000,000,000B/s  → 单次 **12.3562 ms** × 94 层 = **1161.482 ms** |
| * MoE Compute | 688.867 | 26.2% | `context_moe` (query_moe, compute): MoE tok=384000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **7.3284 ms** × 94 层 = **688.867 ms** |
| **总计** | **2634.225** | **100%** | |

> 通信合计:1161.48 ms(44.1%)  — 计算合计:1472.74 ms(55.9%)  — 通信/计算 = 0.79×

## ISL=32000, `b200_sxm` (SOL), BS=9, TTFT=4900.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 687.598 | 22.9% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **5.0332 ms** × 94 层 = **473.118 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 144000×9216×4096 (nvfp4)  → 单次 **1.2080 ms** × 94 层 = **113.548 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 144000×4096×8192 (nvfp4)  → 单次 **1.0737 ms** × 94 层 = **100.932 ms** |
| Logits + Other | 0.147 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.1475 ms** × 1 层 = **0.147 ms** |
| * Elementwise / Norm | 110.887 | 3.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 4,718,592,000B  → 单次 **0.5898 ms** × 94 层 = **55.443 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 4,718,592,000B  → 单次 **0.5898 ms** × 94 层 = **55.443 ms** |
| * GEMM | 14.306 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 144000×128×4096 (float16)  → 单次 **0.1522 ms** × 94 层 = **14.306 ms** |
| * MoE Communication | 1741.283 | 57.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=144000·topk=8, H=4096, D+C=4,718,592,000+9,437,184,000B, intra on bw=900,000,000,000B/s  → 单次 **18.5243 ms** × 94 层 = **1741.283 ms** |
| * MoE Compute | 454.193 | 15.1% | `context_moe` (query_moe, compute): MoE tok=1152000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **4.8318 ms** × 94 层 = **454.193 ms** |
| **总计** | **3008.414** | **100%** | |

> 通信合计:1741.28 ms(57.9%)  — 计算合计:1267.13 ms(42.1%)  — 通信/计算 = 1.37×

## ISL=32000, `ascend_950pr` (SOL), BS=1, TTFT=3376.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 429.749 | 19.6% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **3.1457 ms** × 94 层 = **295.699 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×9216×4096 (nvfp4)  → 单次 **0.7550 ms** × 94 层 = **70.968 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×4096×8192 (nvfp4)  → 单次 **0.6711 ms** × 94 层 = **63.082 ms** |
| Logits + Other | 0.082 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 131,072,000B  → 单次 **0.0819 ms** × 1 层 = **0.082 ms** |
| * Elementwise / Norm | 61.604 | 2.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.3277 ms** × 94 层 = **30.802 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.3277 ms** × 94 层 = **30.802 ms** |
| * GEMM | 8.003 | 0.4% | `context_router_gemm` (query_gemm, memory): GEMM 16000×128×4096 (float16)  → 单次 **0.0851 ms** × 94 层 = **8.003 ms** |
| * MoE Communication | 1409.968 | 64.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=1.500e+11B/s  → 单次 **14.9997 ms** × 94 层 = **1409.968 ms** |
| * MoE Compute | 283.870 | 12.9% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=4096, I=1536, E=128/EP=4  → 单次 **3.0199 ms** × 94 层 = **283.870 ms** |
| **总计** | **2193.276** | **100%** | |

> 通信合计:1409.97 ms(64.3%)  — 计算合计:783.31 ms(35.7%)  — 通信/计算 = 1.80×

## ISL=32000, `h200_sxm` (SOL), BS=3, TTFT=4039.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 684.083 | 26.3% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **3.8169 ms** × 94 层 = **358.785 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 48000×9216×4096 (fp8)  → 单次 **1.8321 ms** × 94 层 = **172.217 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 48000×4096×8192 (fp8)  → 单次 **1.6285 ms** × 94 层 = **153.081 ms** |
| Logits + Other | 0.082 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0819 ms** × 1 层 = **0.082 ms** |
| * Elementwise / Norm | 61.604 | 2.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.3277 ms** × 94 层 = **30.802 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.3277 ms** × 94 层 = **30.802 ms** |
| * GEMM | 7.962 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 48000×128×4096 (float16)  → 单次 **0.0847 ms** × 94 层 = **7.962 ms** |
| * MoE Communication | 1161.482 | 44.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=48000·topk=8, H=4096, D+C=1,572,864,000+3,145,728,000B, intra on bw=450,000,000,000B/s  → 单次 **12.3562 ms** × 94 层 = **1161.482 ms** |
| * MoE Compute | 688.867 | 26.5% | `context_moe` (query_moe, compute): MoE tok=384000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **7.3284 ms** × 94 层 = **688.867 ms** |
| **总计** | **2604.079** | **100%** | |

> 通信合计:1161.48 ms(44.6%)  — 计算合计:1442.60 ms(55.4%)  — 通信/计算 = 0.81×

## ISL=32000, `vera_rubin` (SOL), BS=25, TTFT=4568.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 445.181 | 13.8% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **3.5951 ms** × 94 层 = **337.941 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 400000×9216×4096 (nvfp4)  → 单次 **0.6040 ms** × 94 层 = **56.774 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 400000×4096×8192 (nvfp4)  → 单次 **0.5369 ms** × 94 层 = **50.466 ms** |
| Logits + Other | 0.149 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 3,276,800,000B  → 单次 **0.1489 ms** × 1 层 = **0.149 ms** |
| * Elementwise / Norm | 112.007 | 3.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 13,107,200,000B  → 单次 **0.5958 ms** × 94 层 = **56.003 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 13,107,200,000B  → 单次 **0.5958 ms** × 94 层 = **56.003 ms** |
| * GEMM | 14.443 | 0.4% | `context_router_gemm` (query_gemm, memory): GEMM 400000×128×4096 (float16)  → 单次 **0.1536 ms** × 94 层 = **14.443 ms** |
| * MoE Communication | 2417.717 | 75.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=400000·topk=8, H=4096, D+C=13,107,200,000+26,214,400,000B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **25.7204 ms** × 94 层 = **2417.717 ms** |
| * MoE Compute | 227.096 | 7.1% | `context_moe` (query_moe, compute): MoE tok=25600000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **2.4159 ms** × 94 层 = **227.096 ms** |
| **总计** | **3216.593** | **100%** | |

> 通信合计:2417.72 ms(75.2%)  — 计算合计:798.88 ms(24.8%)  — 通信/计算 = 3.03×

## ISL=32000, `mi355x` (SOL), BS=7, TTFT=4960.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 478.162 | 13.1% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **3.5001 ms** × 94 层 = **329.011 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 112000×9216×4096 (nvfp4)  → 单次 **0.8400 ms** × 94 层 = **78.963 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 112000×4096×8192 (nvfp4)  → 单次 **0.7467 ms** × 94 层 = **70.189 ms** |
| Logits + Other | 0.115 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 86.245 | 2.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 94 层 = **43.123 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 94 层 = **43.123 ms** |
| * GEMM | 11.130 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 112000×128×4096 (float16)  → 单次 **0.1184 ms** × 94 层 = **11.130 ms** |
| * MoE Communication | 2752.563 | 75.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=112000·topk=8, H=4096, D+C=3,670,016,000+7,340,032,000B, intra on bw=5.375e+11B/s  → 单次 **29.2826 ms** × 94 层 = **2752.563 ms** |
| * MoE Compute | 315.850 | 8.7% | `context_moe` (query_moe, compute): MoE tok=896000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **3.3601 ms** × 94 层 = **315.850 ms** |
| **总计** | **3644.066** | **100%** | |

> 通信合计:2752.56 ms(75.5%)  — 计算合计:891.50 ms(24.5%)  — 通信/计算 = 3.09×

## ISL=32000, `rtx_pro_5000` (SOL), BS=1, TTFT=6472.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 626.228 | 13.2% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **4.5839 ms** × 94 层 = **430.891 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×9216×4096 (nvfp4)  → 单次 **1.1001 ms** × 94 层 = **103.414 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×4096×8192 (nvfp4)  → 单次 **0.9779 ms** × 94 层 = **91.923 ms** |
| Logits + Other | 0.098 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 131,072,000B  → 单次 **0.0975 ms** × 1 层 = **0.098 ms** |
| * Elementwise / Norm | 73.338 | 1.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.3901 ms** × 94 层 = **36.669 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.3901 ms** × 94 层 = **36.669 ms** |
| * GEMM | 9.527 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 16000×128×4096 (float16)  → 单次 **0.1014 ms** × 94 层 = **9.527 ms** |
| * MoE Communication | 3625.635 | 76.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=48,000,000,000B/s  → 单次 **38.5706 ms** × 94 层 = **3625.635 ms** |
| * MoE Compute | 413.655 | 8.7% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **4.4006 ms** × 94 层 = **413.655 ms** |
| **总计** | **4748.480** | **100%** | |

> 通信合计:3625.64 ms(76.4%)  — 计算合计:1122.84 ms(23.6%)  — 通信/计算 = 3.23×

## ISL=32000, `h800_sxm` (SOL), BS=2, TTFT=3678.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 455.825 | 16.7% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **2.5433 ms** × 94 层 = **239.069 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (fp8)  → 单次 **1.2208 ms** × 94 层 = **114.753 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (fp8)  → 单次 **1.0851 ms** × 94 层 = **102.003 ms** |
| Logits + Other | 0.078 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.0783 ms** × 1 层 = **0.078 ms** |
| * Elementwise / Norm | 58.845 | 2.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.3130 ms** × 94 层 = **29.423 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.3130 ms** × 94 层 = **29.423 ms** |
| * GEMM | 7.615 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 32000×128×4096 (float16)  → 单次 **0.0810 ms** × 94 层 = **7.615 ms** |
| * MoE Communication | 1741.283 | 64.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=200,000,000,000B/s  → 单次 **18.5243 ms** × 94 层 = **1741.283 ms** |
| * MoE Compute | 459.012 | 16.9% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **4.8831 ms** × 94 层 = **459.012 ms** |
| **总计** | **2722.659** | **100%** | |

> 通信合计:1741.28 ms(64.0%)  — 计算合计:981.38 ms(36.0%)  — 通信/计算 = 1.77×

## ISL=32000, `rtx4090_48gb` (SOL), BS=1, TTFT=9125.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 682.359 | 8.9% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **3.8072 ms** × 94 层 = **357.881 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×9216×4096 (fp8)  → 单次 **1.8275 ms** × 94 层 = **171.782 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×4096×8192 (fp8)  → 单次 **1.6244 ms** × 94 层 = **152.696 ms** |
| Logits + Other | 0.130 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 131,072,000B  → 单次 **0.1300 ms** × 1 层 = **0.130 ms** |
| * Elementwise / Norm | 97.784 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.5201 ms** × 94 层 = **48.892 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.5201 ms** × 94 层 = **48.892 ms** |
| * GEMM | 12.703 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 16000×128×4096 (float16)  → 单次 **0.1351 ms** × 94 层 = **12.703 ms** |
| * MoE Communication | 6214.032 | 80.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=28,000,000,000B/s  → 单次 **66.1067 ms** × 94 层 = **6214.032 ms** |
| * MoE Compute | 687.130 | 8.9% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **7.3099 ms** × 94 层 = **687.130 ms** |
| **总计** | **7694.137** | **100%** | |

> 通信合计:6214.03 ms(80.8%)  — 计算合计:1480.11 ms(19.2%)  — 通信/计算 = 4.20×

## ISL=32000, `rtx_pro_6000` (SOL), BS=1, TTFT=5212.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 343.799 | 8.1% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **2.5166 ms** × 94 层 = **236.559 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×9216×4096 (nvfp4)  → 单次 **0.6040 ms** × 94 层 = **56.774 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×4096×8192 (nvfp4)  → 单次 **0.5369 ms** × 94 层 = **50.466 ms** |
| Logits + Other | 0.082 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 131,072,000B  → 单次 **0.0821 ms** × 1 层 = **0.082 ms** |
| * Elementwise / Norm | 61.720 | 1.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.3283 ms** × 94 层 = **30.860 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.3283 ms** × 94 层 = **30.860 ms** |
| * GEMM | 8.018 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 16000×128×4096 (float16)  → 单次 **0.0853 ms** × 94 层 = **8.018 ms** |
| * MoE Communication | 3625.635 | 85.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=48,000,000,000B/s  → 单次 **38.5706 ms** × 94 层 = **3625.635 ms** |
| * MoE Compute | 227.096 | 5.3% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **2.4159 ms** × 94 层 = **227.096 ms** |
| **总计** | **4266.350** | **100%** | |

> 通信合计:3625.64 ms(85.0%)  — 计算合计:640.71 ms(15.0%)  — 通信/计算 = 5.66×

## ISL=32000, `rtx5090` (SOL), BS=1, TTFT=5497.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 410.109 | 9.4% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **3.0031 ms** × 94 层 = **282.290 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×9216×4096 (nvfp4)  → 单次 **0.7199 ms** × 94 层 = **67.669 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×4096×8192 (nvfp4)  → 单次 **0.6399 ms** × 94 层 = **60.150 ms** |
| Logits + Other | 0.073 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 131,072,000B  → 单次 **0.0728 ms** × 1 层 = **0.073 ms** |
| * Elementwise / Norm | 54.759 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.2913 ms** × 94 层 = **27.379 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.2913 ms** × 94 层 = **27.379 ms** |
| * GEMM | 7.114 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 16000×128×4096 (float16)  → 单次 **0.0757 ms** × 94 层 = **7.114 ms** |
| * MoE Communication | 3625.635 | 83.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=48,000,000,000B/s  → 单次 **38.5706 ms** × 94 层 = **3625.635 ms** |
| * MoE Compute | 270.675 | 6.2% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **2.8795 ms** × 94 层 = **270.675 ms** |
| **总计** | **4368.365** | **100%** | |

> 通信合计:3625.64 ms(83.0%)  — 计算合计:742.73 ms(17.0%)  — 通信/计算 = 4.88×

## ISL=32000, `l20` (SOL), BS=1, TTFT=10961.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 943.596 | 10.5% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **5.2648 ms** × 94 层 = **494.894 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×9216×4096 (fp8)  → 单次 **2.5271 ms** × 94 层 = **237.549 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×4096×8192 (fp8)  → 单次 **2.2463 ms** × 94 层 = **211.154 ms** |
| Logits + Other | 0.152 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 131,072,000B  → 单次 **0.1517 ms** × 1 层 = **0.152 ms** |
| * Elementwise / Norm | 114.081 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.6068 ms** × 94 层 = **57.041 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.6068 ms** × 94 层 = **57.041 ms** |
| * GEMM | 14.820 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 16000×128×4096 (float16)  → 单次 **0.1577 ms** × 94 层 = **14.820 ms** |
| * MoE Communication | 6959.490 | 77.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=25,000,000,000B/s  → 单次 **74.0371 ms** × 94 层 = **6959.490 ms** |
| * MoE Compute | 950.194 | 10.6% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **10.1084 ms** × 94 层 = **950.194 ms** |
| **总计** | **8982.333** | **100%** | |

> 通信合计:6959.49 ms(77.5%)  — 计算合计:2022.84 ms(22.5%)  — 通信/计算 = 3.44×

## ISL=32000, `mi308x` (SOL), BS=1, TTFT=5060.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1110.933 | 40.7% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **6.1985 ms** × 94 层 = **582.657 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×9216×4096 (fp8)  → 单次 **2.9753 ms** × 94 层 = **279.675 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×4096×8192 (fp8)  → 单次 **2.6447 ms** × 94 层 = **248.600 ms** |
| Logits + Other | 0.025 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 131,072,000B  → 单次 **0.0247 ms** × 1 层 = **0.025 ms** |
| * Elementwise / Norm | 18.597 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.0989 ms** × 94 层 = **9.299 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.0989 ms** × 94 层 = **9.299 ms** |
| * GEMM | 7.769 | 0.3% | `context_router_gemm` (query_gemm, compute): GEMM 16000×128×4096 (float16)  → 单次 **0.0826 ms** × 94 层 = **7.769 ms** |
| * MoE Communication | 473.338 | 17.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=4.480e+11B/s  → 单次 **5.0355 ms** × 94 层 = **473.338 ms** |
| * MoE Compute | 1118.701 | 41.0% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **11.9011 ms** × 94 层 = **1118.701 ms** |
| **总计** | **2729.363** | **100%** | |

> 通信合计:473.34 ms(17.3%)  — 计算合计:2256.03 ms(82.7%)  — 通信/计算 = 0.21×

## ISL=32000, `rtx4090` (SOL), BS=1, TTFT=9125.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 682.359 | 8.9% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **3.8072 ms** × 94 层 = **357.881 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×9216×4096 (fp8)  → 单次 **1.8275 ms** × 94 层 = **171.782 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×4096×8192 (fp8)  → 单次 **1.6244 ms** × 94 层 = **152.696 ms** |
| Logits + Other | 0.130 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 131,072,000B  → 单次 **0.1300 ms** × 1 层 = **0.130 ms** |
| * Elementwise / Norm | 97.784 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.5201 ms** × 94 层 = **48.892 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.5201 ms** × 94 层 = **48.892 ms** |
| * GEMM | 12.703 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 16000×128×4096 (float16)  → 单次 **0.1351 ms** × 94 层 = **12.703 ms** |
| * MoE Communication | 6214.032 | 80.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=28,000,000,000B/s  → 单次 **66.1067 ms** × 94 层 = **6214.032 ms** |
| * MoE Compute | 687.130 | 8.9% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **7.3099 ms** × 94 层 = **687.130 ms** |
| **总计** | **7694.137** | **100%** | |

> 通信合计:6214.03 ms(80.8%)  — 计算合计:1480.11 ms(19.2%)  — 通信/计算 = 4.20×

## ISL=64000, `h20` (SOL), BS=1, TTFT=21346.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4645.929 | 54.3% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **34.0079 ms** × 94 层 = **3196.740 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (fp8)  → 单次 **8.1619 ms** × 94 层 = **767.218 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (fp8)  → 单次 **7.2550 ms** × 94 层 = **681.971 ms** |
| Logits + Other | 0.064 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.0639 ms** × 1 层 = **0.064 ms** |
| * Elementwise / Norm | 48.081 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.2558 ms** × 94 层 = **24.041 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.2558 ms** × 94 层 = **24.041 ms** |
| * GEMM | 21.312 | 0.2% | `context_router_gemm` (query_gemm, compute): GEMM 32000×128×4096 (float16)  → 单次 **0.2267 ms** × 94 层 = **21.312 ms** |
| * MoE Communication | 774.948 | 9.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=450,000,000,000B/s  → 单次 **8.2441 ms** × 94 层 = **774.948 ms** |
| * MoE Compute | 3068.870 | 35.9% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **32.6476 ms** × 94 层 = **3068.870 ms** |
| **总计** | **8559.203** | **100%** | |

> 通信合计:774.95 ms(9.1%)  — 计算合计:7784.26 ms(90.9%)  — 通信/计算 = 0.10×

## ISL=64000, `h20_96gb` (SOL), BS=1, TTFT=21346.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4645.929 | 54.3% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **34.0079 ms** × 94 层 = **3196.740 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (fp8)  → 单次 **8.1619 ms** × 94 层 = **767.218 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (fp8)  → 单次 **7.2550 ms** × 94 层 = **681.971 ms** |
| Logits + Other | 0.064 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.0639 ms** × 1 层 = **0.064 ms** |
| * Elementwise / Norm | 48.081 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.2558 ms** × 94 层 = **24.041 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.2558 ms** × 94 层 = **24.041 ms** |
| * GEMM | 21.312 | 0.2% | `context_router_gemm` (query_gemm, compute): GEMM 32000×128×4096 (float16)  → 单次 **0.2267 ms** × 94 层 = **21.312 ms** |
| * MoE Communication | 774.948 | 9.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=450,000,000,000B/s  → 单次 **8.2441 ms** × 94 层 = **774.948 ms** |
| * MoE Compute | 3068.870 | 35.9% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **32.6476 ms** × 94 层 = **3068.870 ms** |
| **总计** | **8559.203** | **100%** | |

> 通信合计:774.95 ms(9.1%)  — 计算合计:7784.26 ms(90.9%)  — 通信/计算 = 0.10×

## ISL=64000, `gb200` (SOL), BS=3, TTFT=4485.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 696.429 | 31.5% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **6.0398 ms** × 94 层 = **567.741 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 96000×9216×4096 (nvfp4)  → 单次 **0.7248 ms** × 94 层 = **68.129 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 96000×4096×8192 (nvfp4)  → 单次 **0.6442 ms** × 94 层 = **60.559 ms** |
| Logits + Other | 0.098 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 1 层 = **0.098 ms** |
| * Elementwise / Norm | 73.925 | 3.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 94 层 = **36.962 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 94 层 = **36.962 ms** |
| * GEMM | 9.542 | 0.4% | `context_router_gemm` (query_gemm, memory): GEMM 96000×128×4096 (float16)  → 单次 **0.1015 ms** × 94 层 = **9.542 ms** |
| * MoE Communication | 1161.482 | 52.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=96000·topk=8, H=4096, D+C=3,145,728,000+6,291,456,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **12.3562 ms** × 94 层 = **1161.482 ms** |
| * MoE Compute | 272.516 | 12.3% | `context_moe` (query_moe, compute): MoE tok=6144000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **2.8991 ms** × 94 层 = **272.516 ms** |
| **总计** | **2213.991** | **100%** | |

> 通信合计:1161.48 ms(52.5%)  — 计算合计:1052.51 ms(47.5%)  — 通信/计算 = 1.10×

## ISL=64000, `b200_sxm` (SOL), BS=3, TTFT=4844.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 773.810 | 33.3% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **6.7109 ms** × 94 层 = **630.823 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 96000×9216×4096 (nvfp4)  → 单次 **0.8053 ms** × 94 层 = **75.699 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 96000×4096×8192 (nvfp4)  → 单次 **0.7158 ms** × 94 层 = **67.288 ms** |
| Logits + Other | 0.098 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 1 层 = **0.098 ms** |
| * Elementwise / Norm | 73.925 | 3.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 94 层 = **36.962 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 94 层 = **36.962 ms** |
| * GEMM | 9.542 | 0.4% | `context_router_gemm` (query_gemm, memory): GEMM 96000×128×4096 (float16)  → 单次 **0.1015 ms** × 94 层 = **9.542 ms** |
| * MoE Communication | 1161.482 | 50.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=96000·topk=8, H=4096, D+C=3,145,728,000+6,291,456,000B, intra on bw=900,000,000,000B/s  → 单次 **12.3562 ms** × 94 层 = **1161.482 ms** |
| * MoE Compute | 302.795 | 13.0% | `context_moe` (query_moe, compute): MoE tok=768000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **3.2212 ms** × 94 层 = **302.795 ms** |
| **总计** | **2321.651** | **100%** | |

> 通信合计:1161.48 ms(50.0%)  — 计算合计:1160.17 ms(50.0%)  — 通信/计算 = 1.00×

## ISL=64000, `b300_sxm` (SOL), BS=3, TTFT=4704.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 728.871 | 33.4% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **6.7109 ms** × 94 层 = **630.823 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 96000×9216×4096 (nvfp4)  → 单次 **0.5522 ms** × 94 层 = **51.908 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 96000×4096×8192 (nvfp4)  → 单次 **0.4909 ms** × 94 层 = **46.140 ms** |
| Logits + Other | 0.098 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 1 层 = **0.098 ms** |
| * Elementwise / Norm | 73.925 | 3.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 94 层 = **36.962 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 94 层 = **36.962 ms** |
| * GEMM | 9.542 | 0.4% | `context_router_gemm` (query_gemm, memory): GEMM 96000×128×4096 (float16)  → 单次 **0.1015 ms** × 94 层 = **9.542 ms** |
| * MoE Communication | 1161.482 | 53.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=96000·topk=8, H=4096, D+C=3,145,728,000+6,291,456,000B, intra on bw=900,000,000,000B/s  → 单次 **12.3562 ms** × 94 层 = **1161.482 ms** |
| * MoE Compute | 207.631 | 9.5% | `context_moe` (query_moe, compute): MoE tok=768000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **2.2088 ms** × 94 层 = **207.631 ms** |
| **总计** | **2181.549** | **100%** | |

> 通信合计:1161.48 ms(53.2%)  — 计算合计:1020.07 ms(46.8%)  — 通信/计算 = 1.14×

## ISL=64000, `gb300` (SOL), BS=3, TTFT=4351.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 653.533 | 31.4% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **6.0398 ms** × 94 层 = **567.741 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 96000×9216×4096 (nvfp4)  → 单次 **0.4832 ms** × 94 层 = **45.419 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 96000×4096×8192 (nvfp4)  → 单次 **0.4295 ms** × 94 层 = **40.373 ms** |
| Logits + Other | 0.098 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 1 层 = **0.098 ms** |
| * Elementwise / Norm | 73.925 | 3.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 94 层 = **36.962 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 94 层 = **36.962 ms** |
| * GEMM | 9.542 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 96000×128×4096 (float16)  → 单次 **0.1015 ms** × 94 层 = **9.542 ms** |
| * MoE Communication | 1161.482 | 55.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=96000·topk=8, H=4096, D+C=3,145,728,000+6,291,456,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **12.3562 ms** × 94 层 = **1161.482 ms** |
| * MoE Compute | 181.677 | 8.7% | `context_moe` (query_moe, compute): MoE tok=6144000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **1.9327 ms** × 94 层 = **181.677 ms** |
| **总计** | **2080.256** | **100%** | |

> 通信合计:1161.48 ms(55.8%)  — 计算合计:918.77 ms(44.2%)  — 通信/计算 = 1.26×

## ISL=64000, `h100_sxm` (SOL), BS=1, TTFT=3909.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 695.245 | 34.8% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **5.0891 ms** × 94 层 = **478.380 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (fp8)  → 单次 **1.2214 ms** × 94 层 = **114.811 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (fp8)  → 单次 **1.0857 ms** × 94 层 = **102.054 ms** |
| Logits + Other | 0.078 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.0783 ms** × 1 层 = **0.078 ms** |
| * Elementwise / Norm | 58.845 | 2.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.3130 ms** × 94 层 = **29.423 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.3130 ms** × 94 层 = **29.423 ms** |
| * GEMM | 7.615 | 0.4% | `context_router_gemm` (query_gemm, memory): GEMM 32000×128×4096 (float16)  → 单次 **0.0810 ms** × 94 层 = **7.615 ms** |
| * MoE Communication | 774.948 | 38.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=450,000,000,000B/s  → 单次 **8.2441 ms** × 94 层 = **774.948 ms** |
| * MoE Compute | 459.244 | 23.0% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **4.8856 ms** × 94 层 = **459.244 ms** |
| **总计** | **1995.976** | **100%** | |

> 通信合计:774.95 ms(38.8%)  — 计算合计:1221.03 ms(61.2%)  — 通信/计算 = 0.63×

## ISL=64000, `h200_sxm` (SOL), BS=1, TTFT=3889.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 695.245 | 35.2% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **5.0891 ms** × 94 层 = **478.380 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (fp8)  → 单次 **1.2214 ms** × 94 层 = **114.811 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (fp8)  → 单次 **1.0857 ms** × 94 层 = **102.054 ms** |
| Logits + Other | 0.055 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.0546 ms** × 1 层 = **0.055 ms** |
| * Elementwise / Norm | 41.069 | 2.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.2185 ms** × 94 层 = **20.535 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.2185 ms** × 94 层 = **20.535 ms** |
| * GEMM | 5.315 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 32000×128×4096 (float16)  → 单次 **0.0565 ms** × 94 层 = **5.315 ms** |
| * MoE Communication | 774.948 | 39.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=450,000,000,000B/s  → 单次 **8.2441 ms** × 94 层 = **774.948 ms** |
| * MoE Compute | 459.244 | 23.2% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **4.8856 ms** × 94 层 = **459.244 ms** |
| **总计** | **1975.876** | **100%** | |

> 通信合计:774.95 ms(39.2%)  — 计算合计:1200.93 ms(60.8%)  — 通信/计算 = 0.65×

## ISL=64000, `h800_sxm` (SOL), BS=1, TTFT=4874.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 694.894 | 23.5% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **5.0866 ms** × 94 层 = **478.138 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (fp8)  → 单次 **1.2208 ms** × 94 层 = **114.753 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (fp8)  → 单次 **1.0851 ms** × 94 层 = **102.003 ms** |
| Logits + Other | 0.078 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.0783 ms** × 1 层 = **0.078 ms** |
| * Elementwise / Norm | 58.845 | 2.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.3130 ms** × 94 层 = **29.423 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.3130 ms** × 94 层 = **29.423 ms** |
| * GEMM | 7.615 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 32000×128×4096 (float16)  → 单次 **0.0810 ms** × 94 层 = **7.615 ms** |
| * MoE Communication | 1741.283 | 58.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=200,000,000,000B/s  → 单次 **18.5243 ms** × 94 层 = **1741.283 ms** |
| * MoE Compute | 459.012 | 15.5% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **4.8831 ms** × 94 层 = **459.012 ms** |
| **总计** | **2961.728** | **100%** | |

> 通信合计:1741.28 ms(58.8%)  — 计算合计:1220.45 ms(41.2%)  — 通信/计算 = 1.43×

## ISL=64000, `l20` (SOL), BS=1, TTFT=26870.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2876.977 | 15.2% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **21.0593 ms** × 94 层 = **1979.572 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (fp8)  → 单次 **5.0542 ms** × 94 层 = **475.097 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (fp8)  → 单次 **4.4926 ms** × 94 层 = **422.308 ms** |
| Logits + Other | 0.303 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.3034 ms** × 1 层 = **0.303 ms** |
| * Elementwise / Norm | 228.162 | 1.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **1.2136 ms** × 94 层 = **114.081 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **1.2136 ms** × 94 层 = **114.081 ms** |
| * GEMM | 29.526 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 32000×128×4096 (float16)  → 单次 **0.3141 ms** × 94 层 = **29.526 ms** |
| * MoE Communication | 13917.100 | 73.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=25,000,000,000B/s  → 单次 **148.0543 ms** × 94 层 = **13917.100 ms** |
| * MoE Compute | 1900.388 | 10.0% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **20.2169 ms** × 94 层 = **1900.388 ms** |
| **总计** | **18952.457** | **100%** | |

> 通信合计:13917.10 ms(73.4%)  — 计算合计:5035.36 ms(26.6%)  — 通信/计算 = 2.76×

## ISL=64000, `vera_rubin` (SOL), BS=9, TTFT=4506.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 563.848 | 22.0% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **5.1770 ms** × 94 层 = **486.635 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 288000×9216×4096 (nvfp4)  → 单次 **0.4349 ms** × 94 层 = **40.877 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 288000×4096×8192 (nvfp4)  → 单次 **0.3865 ms** × 94 层 = **36.335 ms** |
| Logits + Other | 0.107 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 2,359,296,000B  → 单次 **0.1072 ms** × 1 层 = **0.107 ms** |
| * Elementwise / Norm | 80.645 | 3.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 9,437,184,000B  → 单次 **0.4290 ms** × 94 层 = **40.323 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 9,437,184,000B  → 单次 **0.4290 ms** × 94 层 = **40.323 ms** |
| * GEMM | 10.400 | 0.4% | `context_router_gemm` (query_gemm, memory): GEMM 288000×128×4096 (float16)  → 单次 **0.1106 ms** × 94 层 = **10.400 ms** |
| * MoE Communication | 1741.283 | 68.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=288000·topk=8, H=4096, D+C=9,437,184,000+18,874,368,000B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **18.5243 ms** × 94 层 = **1741.283 ms** |
| * MoE Compute | 163.509 | 6.4% | `context_moe` (query_moe, compute): MoE tok=18432000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **1.7395 ms** × 94 层 = **163.509 ms** |
| **总计** | **2559.792** | **100%** | |

> 通信合计:1741.28 ms(68.0%)  — 计算合计:818.51 ms(32.0%)  — 通信/计算 = 2.13×

## ISL=64000, `mi355x` (SOL), BS=2, TTFT=3775.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 461.242 | 20.3% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **4.0001 ms** × 94 层 = **376.012 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×9216×4096 (nvfp4)  → 单次 **0.4800 ms** × 94 层 = **45.121 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×4096×8192 (nvfp4)  → 单次 **0.4267 ms** × 94 层 = **40.108 ms** |
| Logits + Other | 0.066 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.0655 ms** × 1 层 = **0.066 ms** |
| * Elementwise / Norm | 49.283 | 2.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.2621 ms** × 94 层 = **24.642 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.2621 ms** × 94 层 = **24.642 ms** |
| * GEMM | 6.365 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 64000×128×4096 (float16)  → 单次 **0.0677 ms** × 94 层 = **6.365 ms** |
| * MoE Communication | 1573.699 | 69.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=5.375e+11B/s  → 单次 **16.7415 ms** × 94 层 = **1573.699 ms** |
| * MoE Compute | 180.486 | 7.9% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **1.9201 ms** × 94 层 = **180.486 ms** |
| **总计** | **2271.140** | **100%** | |

> 通信合计:1573.70 ms(69.3%)  — 计算合计:697.44 ms(30.7%)  — 通信/计算 = 2.26×

## ISL=64000, `rtx4090_48gb` (SOL), BS=1, TTFT=21828.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2080.477 | 12.9% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **15.2289 ms** × 94 层 = **1431.521 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (fp8)  → 单次 **3.6549 ms** × 94 层 = **343.565 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (fp8)  → 单次 **3.2488 ms** × 94 层 = **305.391 ms** |
| Logits + Other | 0.260 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.2601 ms** × 1 层 = **0.260 ms** |
| * Elementwise / Norm | 195.568 | 1.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **1.0403 ms** × 94 层 = **97.784 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **1.0403 ms** × 94 层 = **97.784 ms** |
| * GEMM | 25.308 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 32000×128×4096 (float16)  → 单次 **0.2692 ms** × 94 层 = **25.308 ms** |
| * MoE Communication | 12426.184 | 77.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=28,000,000,000B/s  → 单次 **132.1934 ms** × 94 层 = **12426.184 ms** |
| * MoE Compute | 1374.260 | 8.5% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **14.6198 ms** × 94 层 = **1374.260 ms** |
| **总计** | **16102.056** | **100%** | |

> 通信合计:12426.18 ms(77.2%)  — 计算合计:3675.87 ms(22.8%)  — 通信/计算 = 3.38×

## ISL=64000, `ascend_950pr` (SOL), BS=1, TTFT=9707.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1450.894 | 29.2% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **12.5829 ms** × 94 层 = **1182.794 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (nvfp4)  → 单次 **1.5099 ms** × 94 层 = **141.935 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (nvfp4)  → 单次 **1.3422 ms** × 94 层 = **126.165 ms** |
| Logits + Other | 0.164 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.1638 ms** × 1 层 = **0.164 ms** |
| * Elementwise / Norm | 123.208 | 2.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.6554 ms** × 94 层 = **61.604 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.6554 ms** × 94 层 = **61.604 ms** |
| * GEMM | 15.944 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 32000×128×4096 (float16)  → 单次 **0.1696 ms** × 94 层 = **15.944 ms** |
| * MoE Communication | 2818.056 | 56.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=1.500e+11B/s  → 单次 **29.9793 ms** × 94 层 = **2818.056 ms** |
| * MoE Compute | 567.741 | 11.4% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=4  → 单次 **6.0398 ms** × 94 层 = **567.741 ms** |
| **总计** | **4976.006** | **100%** | |

> 通信合计:2818.06 ms(56.6%)  — 计算合计:2157.95 ms(43.4%)  — 通信/计算 = 1.31×

## ISL=64000, `rtx_pro_5000` (SOL), BS=1, TTFT=17251.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2114.235 | 20.4% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **18.3358 ms** × 94 层 = **1723.561 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (nvfp4)  → 单次 **2.2003 ms** × 94 层 = **206.827 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (nvfp4)  → 单次 **1.9558 ms** × 94 层 = **183.847 ms** |
| Logits + Other | 0.195 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.1950 ms** × 1 层 = **0.195 ms** |
| * Elementwise / Norm | 146.676 | 1.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.7802 ms** × 94 层 = **73.338 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.7802 ms** × 94 层 = **73.338 ms** |
| * GEMM | 18.981 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 32000×128×4096 (float16)  → 单次 **0.2019 ms** × 94 层 = **18.981 ms** |
| * MoE Communication | 7249.391 | 70.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=48,000,000,000B/s  → 单次 **77.1212 ms** × 94 层 = **7249.391 ms** |
| * MoE Compute | 827.309 | 8.0% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **8.8012 ms** × 94 层 = **827.309 ms** |
| **总计** | **10356.787** | **100%** | |

> 通信合计:7249.39 ms(70.0%)  — 计算合计:3107.40 ms(30.0%)  — 通信/计算 = 2.33×

## ISL=64000, `mi308x` (SOL), BS=1, TTFT=15944.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3387.180 | 51.1% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **24.7939 ms** × 94 层 = **2330.628 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (fp8)  → 单次 **5.9505 ms** × 94 层 = **559.351 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (fp8)  → 单次 **5.2894 ms** × 94 层 = **497.201 ms** |
| Logits + Other | 0.049 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.0495 ms** × 1 层 = **0.049 ms** |
| * Elementwise / Norm | 37.195 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.1978 ms** × 94 层 = **18.597 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.1978 ms** × 94 层 = **18.597 ms** |
| * GEMM | 15.538 | 0.2% | `context_router_gemm` (query_gemm, compute): GEMM 32000×128×4096 (float16)  → 单次 **0.1653 ms** × 94 层 = **15.538 ms** |
| * MoE Communication | 944.796 | 14.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=4.480e+11B/s  → 单次 **10.0510 ms** × 94 层 = **944.796 ms** |
| * MoE Compute | 2237.403 | 33.8% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **23.8022 ms** × 94 层 = **2237.403 ms** |
| **总计** | **6622.160** | **100%** | |

> 通信合计:944.80 ms(14.3%)  — 计算合计:5677.36 ms(85.7%)  — 通信/计算 = 0.17×

## ISL=64000, `rtx_pro_6000` (SOL), BS=1, TTFT=12788.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1160.715 | 12.9% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **10.0663 ms** × 94 层 = **946.235 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (nvfp4)  → 单次 **1.2080 ms** × 94 层 = **113.548 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (nvfp4)  → 单次 **1.0737 ms** × 94 层 = **100.932 ms** |
| Logits + Other | 0.164 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.1641 ms** × 1 层 = **0.164 ms** |
| * Elementwise / Norm | 123.439 | 1.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.6566 ms** × 94 层 = **61.720 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.6566 ms** × 94 层 = **61.720 ms** |
| * GEMM | 15.974 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 32000×128×4096 (float16)  → 单次 **0.1699 ms** × 94 层 = **15.974 ms** |
| * MoE Communication | 7249.391 | 80.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=48,000,000,000B/s  → 单次 **77.1212 ms** × 94 层 = **7249.391 ms** |
| * MoE Compute | 454.193 | 5.0% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **4.8318 ms** × 94 层 = **454.193 ms** |
| **总计** | **9003.876** | **100%** | |

> 通信合计:7249.39 ms(80.5%)  — 计算合计:1754.49 ms(19.5%)  — 通信/计算 = 4.13×

## ISL=64000, `rtx5090` (SOL), BS=1, TTFT=13816.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1384.797 | 14.9% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **12.0123 ms** × 94 层 = **1129.159 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (nvfp4)  → 单次 **1.4398 ms** × 94 层 = **135.338 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (nvfp4)  → 单次 **1.2798 ms** × 94 层 = **120.300 ms** |
| Logits + Other | 0.146 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.1456 ms** × 1 层 = **0.146 ms** |
| * Elementwise / Norm | 109.518 | 1.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.5825 ms** × 94 层 = **54.759 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.5825 ms** × 94 层 = **54.759 ms** |
| * GEMM | 14.172 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 32000×128×4096 (float16)  → 单次 **0.1508 ms** × 94 层 = **14.172 ms** |
| * MoE Communication | 7249.391 | 78.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=48,000,000,000B/s  → 单次 **77.1212 ms** × 94 层 = **7249.391 ms** |
| * MoE Compute | 541.350 | 5.8% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **5.7590 ms** × 94 层 = **541.350 ms** |
| **总计** | **9299.373** | **100%** | |

> 通信合计:7249.39 ms(78.0%)  — 计算合计:2049.98 ms(22.0%)  — 通信/计算 = 3.54×

## ISL=64000, `rtx4090` (SOL), BS=1, TTFT=21828.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2080.477 | 12.9% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **15.2289 ms** × 94 层 = **1431.521 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (fp8)  → 单次 **3.6549 ms** × 94 层 = **343.565 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (fp8)  → 单次 **3.2488 ms** × 94 层 = **305.391 ms** |
| Logits + Other | 0.260 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.2601 ms** × 1 层 = **0.260 ms** |
| * Elementwise / Norm | 195.568 | 1.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **1.0403 ms** × 94 层 = **97.784 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **1.0403 ms** × 94 层 = **97.784 ms** |
| * GEMM | 25.308 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 32000×128×4096 (float16)  → 单次 **0.2692 ms** × 94 层 = **25.308 ms** |
| * MoE Communication | 12426.184 | 77.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=28,000,000,000B/s  → 单次 **132.1934 ms** × 94 层 = **12426.184 ms** |
| * MoE Compute | 1374.260 | 8.5% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **14.6198 ms** × 94 层 = **1374.260 ms** |
| **总计** | **16102.056** | **100%** | |

> 通信合计:12426.18 ms(77.2%)  — 计算合计:3675.87 ms(22.8%)  — 通信/计算 = 3.38×

## ISL=4000, `h20` (EMPIRICAL), BS=8, TTFT=4480.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1072.466 | 28.1% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×9216×4096 (fp8)  → 单次 **5.1012 ms** × 94 层 = **479.511 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×8192 (fp8)  → 单次 **4.5344 ms** × 94 层 = **426.232 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.2e-05): mem-op 512B  → 单次 **1.7736 ms** × 94 层 = **166.723 ms** |
| Logits + Other | 0.043 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 131,072,000B  → 单次 **0.0430 ms** × 1 层 = **0.043 ms** |
| * Elementwise / Norm | 30.615 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1628 ms** × 94 层 = **15.307 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1628 ms** × 94 层 = **15.307 ms** |
| * GEMM | 13.320 | 0.3% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×128×4096 (float16)  → 单次 **0.1417 ms** × 94 层 = **13.320 ms** |
| * MoE Communication | 776.828 | 20.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=450,000,000,000B/s  → 单次 **8.2641 ms** × 94 层 = **776.828 ms** |
| * MoE Compute | 1918.044 | 50.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **20.4047 ms** × 94 层 = **1918.044 ms** |
| **总计** | **3811.315** | **100%** | |

> 通信合计:776.83 ms(20.4%)  — 计算合计:3034.49 ms(79.6%)  — 通信/计算 = 0.26×

## ISL=4000, `ascend_950pr` (EMPIRICAL), BS=10, TTFT=4675.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 286.684 | 6.6% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 20000×9216×4096 (nvfp4)  → 单次 **1.1796 ms** × 94 层 = **110.887 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 20000×4096×8192 (nvfp4)  → 单次 **1.0486 ms** × 94 层 = **98.566 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00011): mem-op 512B  → 单次 **0.8216 ms** × 94 层 = **77.231 ms** |
| Logits + Other | 0.131 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 163,840,000B  → 单次 **0.1310 ms** × 1 层 = **0.131 ms** |
| * Elementwise / Norm | 96.820 | 2.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 655,360,000B  → 单次 **0.5150 ms** × 94 层 = **48.410 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 655,360,000B  → 单次 **0.5150 ms** × 94 层 = **48.410 ms** |
| * GEMM | 12.485 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 20000×128×4096 (float16)  → 单次 **0.1328 ms** × 94 层 = **12.485 ms** |
| * MoE Communication | 3523.979 | 80.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=20000·topk=8, H=4096, D+C=655,360,000+1,310,720,000B, intra on bw=1.500e+11B/s  → 单次 **37.4891 ms** × 94 层 = **3523.979 ms** |
| * MoE Compute | 443.548 | 10.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=80000·topk=8, H=4096, I=1536, E=128/EP=4  → 单次 **4.7186 ms** × 94 层 = **443.548 ms** |
| **总计** | **4363.647** | **100%** | |

> 通信合计:3523.98 ms(80.8%)  — 计算合计:839.67 ms(19.2%)  — 通信/计算 = 4.20×

## ISL=4000, `h20_96gb` (EMPIRICAL), BS=8, TTFT=4480.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1072.466 | 28.1% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×9216×4096 (fp8)  → 单次 **5.1012 ms** × 94 层 = **479.511 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×8192 (fp8)  → 单次 **4.5344 ms** × 94 层 = **426.232 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.2e-05): mem-op 512B  → 单次 **1.7736 ms** × 94 层 = **166.723 ms** |
| Logits + Other | 0.043 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 131,072,000B  → 单次 **0.0430 ms** × 1 层 = **0.043 ms** |
| * Elementwise / Norm | 30.615 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1628 ms** × 94 层 = **15.307 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1628 ms** × 94 层 = **15.307 ms** |
| * GEMM | 13.320 | 0.3% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×128×4096 (float16)  → 单次 **0.1417 ms** × 94 层 = **13.320 ms** |
| * MoE Communication | 776.828 | 20.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=450,000,000,000B/s  → 单次 **8.2641 ms** × 94 层 = **776.828 ms** |
| * MoE Compute | 1918.044 | 50.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **20.4047 ms** × 94 层 = **1918.044 ms** |
| **总计** | **3811.315** | **100%** | |

> 通信合计:776.83 ms(20.4%)  — 计算合计:3034.49 ms(79.6%)  — 通信/计算 = 0.26×

## ISL=4000, `mi308x` (EMPIRICAL), BS=10, TTFT=4560.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 977.390 | 24.7% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 20000×9216×4096 (fp8)  → 单次 **4.6489 ms** × 94 层 = **436.993 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 20000×4096×8192 (fp8)  → 单次 **4.1323 ms** × 94 层 = **388.438 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷3.2e-05): mem-op 512B  → 单次 **1.6166 ms** × 94 层 = **151.959 ms** |
| Logits + Other | 0.042 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 163,840,000B  → 单次 **0.0416 ms** × 1 层 = **0.042 ms** |
| * Elementwise / Norm | 29.622 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 655,360,000B  → 单次 **0.1576 ms** × 94 层 = **14.811 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 655,360,000B  → 单次 **0.1576 ms** × 94 层 = **14.811 ms** |
| * GEMM | 12.139 | 0.3% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 20000×128×4096 (float16)  → 单次 **0.1291 ms** × 94 层 = **12.139 ms** |
| * MoE Communication | 1182.405 | 29.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=20000·topk=8, H=4096, D+C=655,360,000+1,310,720,000B, intra on bw=4.480e+11B/s  → 单次 **12.5788 ms** × 94 层 = **1182.405 ms** |
| * MoE Compute | 1747.971 | 44.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=160000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **18.5954 ms** × 94 层 = **1747.971 ms** |
| **总计** | **3949.569** | **100%** | |

> 通信合计:1182.40 ms(29.9%)  — 计算合计:2767.16 ms(70.1%)  — 通信/计算 = 0.43×

## ISL=4000, `h100_sxm` (EMPIRICAL), BS=29, TTFT=4944.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 581.881 | 12.7% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 58000×9216×4096 (fp8)  → 单次 **2.7672 ms** × 94 层 = **260.119 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 58000×4096×8192 (fp8)  → 单次 **2.4598 ms** × 94 层 = **231.217 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷5.1e-05): mem-op 512B  → 单次 **0.9632 ms** × 94 层 = **90.545 ms** |
| Logits + Other | 0.180 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 475,136,000B  → 单次 **0.1803 ms** × 1 层 = **0.180 ms** |
| * Elementwise / Norm | 133.886 | 2.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,900,544,000B  → 单次 **0.7122 ms** × 94 层 = **66.943 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,900,544,000B  → 单次 **0.7122 ms** × 94 层 = **66.943 ms** |
| * GEMM | 17.223 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 58000×128×4096 (float16)  → 单次 **0.1832 ms** × 94 层 = **17.223 ms** |
| * MoE Communication | 2806.131 | 61.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=58000·topk=8, H=4096, D+C=1,900,544,000+3,801,088,000B, intra on bw=450,000,000,000B/s  → 单次 **29.8525 ms** × 94 层 = **2806.131 ms** |
| * MoE Compute | 1040.476 | 22.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=464000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **11.0689 ms** × 94 层 = **1040.476 ms** |
| **总计** | **4579.776** | **100%** | |

> 通信合计:2806.13 ms(61.3%)  — 计算合计:1773.65 ms(38.7%)  — 通信/计算 = 1.58×

## ISL=4000, `rtx4090_48gb` (EMPIRICAL), BS=2, TTFT=3558.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 120.265 | 3.5% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×9216×4096 (fp8)  → 单次 **0.5711 ms** × 94 层 = **53.682 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×8192 (fp8)  → 单次 **0.5076 ms** × 94 层 = **47.717 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00017): mem-op 512B  → 单次 **0.2007 ms** × 94 层 = **18.866 ms** |
| Logits + Other | 0.044 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 32,768,000B  → 单次 **0.0436 ms** × 1 层 = **0.044 ms** |
| * Elementwise / Norm | 31.121 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 131,072,000B  → 单次 **0.1655 ms** × 94 层 = **15.561 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 131,072,000B  → 单次 **0.1655 ms** × 94 层 = **15.561 ms** |
| * GEMM | 4.531 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4000×128×4096 (float16)  → 单次 **0.0482 ms** × 94 层 = **4.531 ms** |
| * MoE Communication | 3109.836 | 89.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=4000·topk=8, H=4096, D+C=131,072,000+262,144,000B, intra on bw=28,000,000,000B/s  → 单次 **33.0834 ms** × 94 层 = **3109.836 ms** |
| * MoE Compute | 214.728 | 6.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **2.2843 ms** × 94 层 = **214.728 ms** |
| **总计** | **3480.526** | **100%** | |

> 通信合计:3109.84 ms(89.3%)  — 计算合计:370.69 ms(10.7%)  — 通信/计算 = 8.39×

## ISL=4000, `gb200` (EMPIRICAL), BS=64, TTFT=4302.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 293.559 | 7.4% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×9216×4096 (nvfp4)  → 单次 **1.2080 ms** × 94 层 = **113.548 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×4096×8192 (nvfp4)  → 单次 **1.0737 ms** × 94 层 = **100.932 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **0.8413 ms** × 94 层 = **79.079 ms** |
| Logits + Other | 0.167 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.1668 ms** × 1 层 = **0.167 ms** |
| * Elementwise / Norm | 123.772 | 3.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 4,194,304,000B  → 单次 **0.6584 ms** × 94 层 = **61.886 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 4,194,304,000B  → 单次 **0.6584 ms** × 94 层 = **61.886 ms** |
| * GEMM | 15.898 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 128000×128×4096 (float16)  → 单次 **0.1691 ms** × 94 层 = **15.898 ms** |
| * MoE Communication | 3096.031 | 77.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=128000·topk=8, H=4096, D+C=4,194,304,000+8,388,608,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **32.9365 ms** × 94 层 = **3096.031 ms** |
| * MoE Compute | 454.193 | 11.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=8192000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **4.8318 ms** × 94 层 = **454.193 ms** |
| **总计** | **3983.619** | **100%** | |

> 通信合计:3096.03 ms(77.7%)  — 计算合计:887.59 ms(22.3%)  — 通信/计算 = 3.49×

## ISL=4000, `rtx_pro_5000` (EMPIRICAL), BS=4, TTFT=4288.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 167.196 | 4.1% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×9216×4096 (nvfp4)  → 单次 **0.6876 ms** × 94 层 = **64.634 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×4096×8192 (nvfp4)  → 单次 **0.6112 ms** × 94 层 = **57.452 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00013): mem-op 512B  → 单次 **0.4799 ms** × 94 层 = **45.111 ms** |
| Logits + Other | 0.064 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 65,536,000B  → 单次 **0.0640 ms** × 1 层 = **0.064 ms** |
| * Elementwise / Norm | 46.400 | 1.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.2468 ms** × 94 层 = **23.200 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.2468 ms** × 94 层 = **23.200 ms** |
| * GEMM | 6.000 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8000×128×4096 (float16)  → 单次 **0.0638 ms** × 94 层 = **6.000 ms** |
| * MoE Communication | 3627.515 | 88.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=8000·topk=8, H=4096, D+C=262,144,000+524,288,000B, intra on bw=48,000,000,000B/s  → 单次 **38.5906 ms** × 94 层 = **3627.515 ms** |
| * MoE Compute | 258.534 | 6.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **2.7504 ms** × 94 层 = **258.534 ms** |
| **总计** | **4105.710** | **100%** | |

> 通信合计:3627.52 ms(88.4%)  — 计算合计:478.19 ms(11.6%)  — 通信/计算 = 7.59×

## ISL=4000, `h200_sxm` (EMPIRICAL), BS=29, TTFT=4899.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 581.881 | 12.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 58000×9216×4096 (fp8)  → 单次 **2.7672 ms** × 94 层 = **260.119 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 58000×4096×8192 (fp8)  → 单次 **2.4598 ms** × 94 层 = **231.217 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷3.6e-05): mem-op 512B  → 单次 **0.9632 ms** × 94 层 = **90.545 ms** |
| Logits + Other | 0.127 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 475,136,000B  → 单次 **0.1267 ms** × 1 层 = **0.127 ms** |
| * Elementwise / Norm | 93.611 | 2.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,900,544,000B  → 单次 **0.4979 ms** × 94 层 = **46.806 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,900,544,000B  → 单次 **0.4979 ms** × 94 层 = **46.806 ms** |
| * GEMM | 12.020 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 58000×128×4096 (float16)  → 单次 **0.1279 ms** × 94 层 = **12.020 ms** |
| * MoE Communication | 2806.131 | 61.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=58000·topk=8, H=4096, D+C=1,900,544,000+3,801,088,000B, intra on bw=450,000,000,000B/s  → 单次 **29.8525 ms** × 94 层 = **2806.131 ms** |
| * MoE Compute | 1040.476 | 22.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=464000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **11.0689 ms** × 94 层 = **1040.476 ms** |
| **总计** | **4534.245** | **100%** | |

> 通信合计:2806.13 ms(61.9%)  — 计算合计:1728.11 ms(38.1%)  — 通信/计算 = 1.62×

## ISL=4000, `gb300` (EMPIRICAL), BS=64, TTFT=4079.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 222.065 | 5.9% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **0.8413 ms** × 94 层 = **79.079 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×9216×4096 (nvfp4)  → 单次 **0.8053 ms** × 94 层 = **75.699 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×4096×8192 (nvfp4)  → 单次 **0.7158 ms** × 94 层 = **67.288 ms** |
| Logits + Other | 0.167 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.1668 ms** × 1 层 = **0.167 ms** |
| * Elementwise / Norm | 123.772 | 3.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 4,194,304,000B  → 单次 **0.6584 ms** × 94 层 = **61.886 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 4,194,304,000B  → 单次 **0.6584 ms** × 94 层 = **61.886 ms** |
| * GEMM | 15.898 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 128000×128×4096 (float16)  → 单次 **0.1691 ms** × 94 层 = **15.898 ms** |
| * MoE Communication | 3096.031 | 82.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=128000·topk=8, H=4096, D+C=4,194,304,000+8,388,608,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **32.9365 ms** × 94 层 = **3096.031 ms** |
| * MoE Compute | 302.795 | 8.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=8192000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **3.2212 ms** × 94 层 = **302.795 ms** |
| **总计** | **3760.728** | **100%** | |

> 通信合计:3096.03 ms(82.3%)  — 计算合计:664.70 ms(17.7%)  — 通信/计算 = 4.66×

## ISL=4000, `h800_sxm` (EMPIRICAL), BS=17, TTFT=4954.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 341.024 | 7.2% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 34000×9216×4096 (fp8)  → 单次 **1.6213 ms** × 94 层 = **152.406 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 34000×4096×8192 (fp8)  → 单次 **1.4412 ms** × 94 层 = **135.472 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷5.1e-05): mem-op 512B  → 单次 **0.5654 ms** × 94 层 = **53.145 ms** |
| Logits + Other | 0.107 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 278,528,000B  → 单次 **0.1069 ms** × 1 层 = **0.107 ms** |
| * Elementwise / Norm | 78.718 | 1.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,114,112,000B  → 单次 **0.4187 ms** × 94 层 = **39.359 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,114,112,000B  → 单次 **0.4187 ms** × 94 层 = **39.359 ms** |
| * GEMM | 10.111 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 34000×128×4096 (float16)  → 单次 **0.1076 ms** × 94 层 = **10.111 ms** |
| * MoE Communication | 3699.990 | 78.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=34000·topk=8, H=4096, D+C=1,114,112,000+2,228,224,000B, intra on bw=200,000,000,000B/s  → 单次 **39.3616 ms** × 94 层 = **3699.990 ms** |
| * MoE Compute | 609.626 | 12.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=272000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **6.4854 ms** × 94 层 = **609.626 ms** |
| **总计** | **4739.576** | **100%** | |

> 通信合计:3699.99 ms(78.1%)  — 计算合计:1039.59 ms(21.9%)  — 通信/计算 = 3.56×

## ISL=4000, `l20` (EMPIRICAL), BS=2, TTFT=4093.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 166.222 | 4.2% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×9216×4096 (fp8)  → 单次 **0.7897 ms** × 94 层 = **74.234 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×8192 (fp8)  → 单次 **0.7020 ms** × 94 层 = **65.986 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.0002): mem-op 512B  → 单次 **0.2766 ms** × 94 层 = **26.002 ms** |
| Logits + Other | 0.050 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 32,768,000B  → 单次 **0.0504 ms** × 1 层 = **0.050 ms** |
| * Elementwise / Norm | 36.214 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 131,072,000B  → 单次 **0.1926 ms** × 94 层 = **18.107 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 131,072,000B  → 单次 **0.1926 ms** × 94 层 = **18.107 ms** |
| * GEMM | 4.738 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4000×128×4096 (float16)  → 单次 **0.0504 ms** × 94 层 = **4.738 ms** |
| * MoE Communication | 3482.565 | 87.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=4000·topk=8, H=4096, D+C=131,072,000+262,144,000B, intra on bw=25,000,000,000B/s  → 单次 **37.0486 ms** × 94 层 = **3482.565 ms** |
| * MoE Compute | 296.936 | 7.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **3.1589 ms** × 94 层 = **296.936 ms** |
| **总计** | **3986.726** | **100%** | |

> 通信合计:3482.57 ms(87.4%)  — 计算合计:504.16 ms(12.6%)  — 通信/计算 = 6.91×

## ISL=4000, `b300_sxm` (EMPIRICAL), BS=64, TTFT=4187.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 251.253 | 6.6% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **0.9345 ms** × 94 层 = **87.840 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×9216×4096 (nvfp4)  → 单次 **0.9204 ms** × 94 层 = **86.513 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×4096×8192 (nvfp4)  → 单次 **0.8181 ms** × 94 层 = **76.900 ms** |
| Logits + Other | 0.167 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.1668 ms** × 1 层 = **0.167 ms** |
| * Elementwise / Norm | 123.772 | 3.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 4,194,304,000B  → 单次 **0.6584 ms** × 94 层 = **61.886 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 4,194,304,000B  → 单次 **0.6584 ms** × 94 层 = **61.886 ms** |
| * GEMM | 15.898 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 128000×128×4096 (float16)  → 单次 **0.1691 ms** × 94 层 = **15.898 ms** |
| * MoE Communication | 3096.031 | 80.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=128000·topk=8, H=4096, D+C=4,194,304,000+8,388,608,000B, intra on bw=900,000,000,000B/s  → 单次 **32.9365 ms** × 94 层 = **3096.031 ms** |
| * MoE Compute | 346.052 | 9.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1024000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **3.6814 ms** × 94 层 = **346.052 ms** |
| **总计** | **3833.172** | **100%** | |

> 通信合计:3096.03 ms(80.8%)  — 计算合计:737.14 ms(19.2%)  — 通信/计算 = 4.20×

## ISL=4000, `vera_rubin` (EMPIRICAL), BS=64, TTFT=1851.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 65.651 | 3.7% | `context_attention` (query_mem_op, memory, empirical ÷7.8e-06): mem-op 512B  → 单次 **0.2421 ms** × 94 层 = **22.755 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×9216×4096 (nvfp4)  → 单次 **0.2416 ms** × 94 层 = **22.710 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×4096×8192 (nvfp4)  → 单次 **0.2147 ms** × 94 层 = **20.186 ms** |
| Logits + Other | 0.063 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 1,048,576,000B  → 单次 **0.0626 ms** × 1 层 = **0.063 ms** |
| * Elementwise / Norm | 45.367 | 2.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 4,194,304,000B  → 单次 **0.2413 ms** × 94 层 = **22.683 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 4,194,304,000B  → 单次 **0.2413 ms** × 94 层 = **22.683 ms** |
| * GEMM | 5.781 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 128000×128×4096 (float16)  → 单次 **0.0615 ms** × 94 层 = **5.781 ms** |
| * MoE Communication | 1549.896 | 88.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=128000·topk=8, H=4096, D+C=4,194,304,000+8,388,608,000B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **16.4883 ms** × 94 层 = **1549.896 ms** |
| * MoE Compute | 90.839 | 5.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=8192000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.9664 ms** × 94 层 = **90.839 ms** |
| **总计** | **1757.596** | **100%** | |

> 通信合计:1549.90 ms(88.2%)  — 计算合计:207.70 ms(11.8%)  — 通信/计算 = 7.46×

## ISL=4000, `rtx4090` (EMPIRICAL), BS=1, TTFT=1783.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 60.246 | 3.5% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×9216×4096 (fp8)  → 单次 **0.2855 ms** × 94 层 = **26.841 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×8192 (fp8)  → 单次 **0.2538 ms** × 94 层 = **23.859 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00017): mem-op 512B  → 单次 **0.1016 ms** × 94 层 = **9.546 ms** |
| Logits + Other | 0.023 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.7): mem-op 16,384,000B  → 单次 **0.0233 ms** × 1 层 = **0.023 ms** |
| * Elementwise / Norm | 15.843 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 65,536,000B  → 单次 **0.0843 ms** × 94 层 = **7.921 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.77): mem-op 65,536,000B  → 单次 **0.0843 ms** × 94 层 = **7.921 ms** |
| * GEMM | 2.562 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2000×128×4096 (float16)  → 单次 **0.0273 ms** × 94 层 = **2.562 ms** |
| * MoE Communication | 1556.798 | 89.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=2000·topk=8, H=4096, D+C=65,536,000+131,072,000B, intra on bw=28,000,000,000B/s  → 单次 **16.5617 ms** × 94 层 = **1556.798 ms** |
| * MoE Compute | 107.364 | 6.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **1.1422 ms** × 94 层 = **107.364 ms** |
| **总计** | **1742.836** | **100%** | |

> 通信合计:1556.80 ms(89.3%)  — 计算合计:186.04 ms(10.7%)  — 通信/计算 = 8.37×

## ISL=4000, `b200_sxm` (EMPIRICAL), BS=64, TTFT=4420.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 326.151 | 8.0% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×9216×4096 (nvfp4)  → 单次 **1.3422 ms** × 94 层 = **126.165 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×4096×8192 (nvfp4)  → 单次 **1.1930 ms** × 94 层 = **112.146 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **0.9345 ms** × 94 层 = **87.840 ms** |
| Logits + Other | 0.167 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.1668 ms** × 1 层 = **0.167 ms** |
| * Elementwise / Norm | 123.772 | 3.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 4,194,304,000B  → 单次 **0.6584 ms** × 94 层 = **61.886 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 4,194,304,000B  → 单次 **0.6584 ms** × 94 层 = **61.886 ms** |
| * GEMM | 15.898 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 128000×128×4096 (float16)  → 单次 **0.1691 ms** × 94 层 = **15.898 ms** |
| * MoE Communication | 3096.031 | 76.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=128000·topk=8, H=4096, D+C=4,194,304,000+8,388,608,000B, intra on bw=900,000,000,000B/s  → 单次 **32.9365 ms** × 94 层 = **3096.031 ms** |
| * MoE Compute | 504.659 | 12.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1024000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **5.3687 ms** × 94 层 = **504.659 ms** |
| **总计** | **4066.677** | **100%** | |

> 通信合计:3096.03 ms(76.1%)  — 计算合计:970.65 ms(23.9%)  — 通信/计算 = 3.19×

## ISL=4000, `rtx_pro_6000` (EMPIRICAL), BS=4, TTFT=4007.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 91.893 | 2.4% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×9216×4096 (nvfp4)  → 单次 **0.3775 ms** × 94 层 = **35.484 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×4096×8192 (nvfp4)  → 单次 **0.3355 ms** × 94 层 = **31.541 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00011): mem-op 512B  → 单次 **0.2645 ms** × 94 层 = **24.868 ms** |
| Logits + Other | 0.054 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 65,536,000B  → 单次 **0.0543 ms** × 1 层 = **0.054 ms** |
| * Elementwise / Norm | 39.139 | 1.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.2082 ms** × 94 层 = **19.569 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.2082 ms** × 94 层 = **19.569 ms** |
| * GEMM | 5.050 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8000×128×4096 (float16)  → 单次 **0.0537 ms** × 94 层 = **5.050 ms** |
| * MoE Communication | 3627.515 | 92.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=8000·topk=8, H=4096, D+C=262,144,000+524,288,000B, intra on bw=48,000,000,000B/s  → 单次 **38.5906 ms** × 94 层 = **3627.515 ms** |
| * MoE Compute | 141.935 | 3.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **1.5099 ms** × 94 层 = **141.935 ms** |
| **总计** | **3905.586** | **100%** | |

> 通信合计:3627.52 ms(92.9%)  — 计算合计:278.07 ms(7.1%)  — 通信/计算 = 13.05×

## ISL=4000, `mi355x` (EMPIRICAL), BS=42, TTFT=4918.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 191.463 | 4.1% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 84000×9216×4096 (nvfp4)  → 单次 **0.7875 ms** × 94 层 = **74.027 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 84000×4096×8192 (nvfp4)  → 单次 **0.7000 ms** × 94 层 = **65.802 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **0.5493 ms** × 94 层 = **51.634 ms** |
| Logits + Other | 0.111 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 688,128,000B  → 单次 **0.1105 ms** × 1 层 = **0.111 ms** |
| * Elementwise / Norm | 81.419 | 1.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 2,752,512,000B  → 单次 **0.4331 ms** × 94 层 = **40.710 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 2,752,512,000B  → 单次 **0.4331 ms** × 94 层 = **40.710 ms** |
| * GEMM | 10.438 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 84000×128×4096 (float16)  → 单次 **0.1110 ms** × 94 层 = **10.438 ms** |
| * MoE Communication | 4129.785 | 87.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=84000·topk=8, H=4096, D+C=2,752,512,000+5,505,024,000B, intra on bw=5.375e+11B/s  → 单次 **43.9339 ms** × 94 层 = **4129.785 ms** |
| * MoE Compute | 296.110 | 6.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=672000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **3.1501 ms** × 94 层 = **296.110 ms** |
| **总计** | **4709.325** | **100%** | |

> 通信合计:4129.78 ms(87.7%)  — 计算合计:579.54 ms(12.3%)  — 通信/计算 = 7.13×

## ISL=4000, `rtx5090` (EMPIRICAL), BS=4, TTFT=4067.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 109.518 | 2.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×9216×4096 (nvfp4)  → 单次 **0.4499 ms** × 94 层 = **42.293 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×4096×8192 (nvfp4)  → 单次 **0.3999 ms** × 94 层 = **37.594 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷9.5e-05): mem-op 512B  → 单次 **0.3152 ms** × 94 层 = **29.631 ms** |
| Logits + Other | 0.049 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 65,536,000B  → 单次 **0.0485 ms** × 1 层 = **0.049 ms** |
| * Elementwise / Norm | 34.788 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.1850 ms** × 94 层 = **17.394 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.1850 ms** × 94 层 = **17.394 ms** |
| * GEMM | 4.950 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8000×128×4096 (float16)  → 单次 **0.0527 ms** × 94 层 = **4.950 ms** |
| * MoE Communication | 3627.515 | 91.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=8000·topk=8, H=4096, D+C=262,144,000+524,288,000B, intra on bw=48,000,000,000B/s  → 单次 **38.5906 ms** × 94 层 = **3627.515 ms** |
| * MoE Compute | 169.172 | 4.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **1.7997 ms** × 94 层 = **169.172 ms** |
| **总计** | **3945.992** | **100%** | |

> 通信合计:3627.52 ms(91.9%)  — 计算合计:318.48 ms(8.1%)  — 通信/计算 = 11.39×

## ISL=32000, `b200_sxm` (EMPIRICAL), BS=5, TTFT=4682.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 587.242 | 20.1% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **4.6627 ms** × 94 层 = **438.297 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×9216×4096 (nvfp4)  → 单次 **0.8389 ms** × 94 层 = **78.853 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×4096×8192 (nvfp4)  → 单次 **0.7457 ms** × 94 层 = **70.091 ms** |
| Logits + Other | 0.105 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 655,360,000B  → 单次 **0.1054 ms** × 1 层 = **0.105 ms** |
| * Elementwise / Norm | 77.569 | 2.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 2,621,440,000B  → 单次 **0.4126 ms** × 94 层 = **38.784 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 2,621,440,000B  → 单次 **0.4126 ms** × 94 层 = **38.784 ms** |
| * GEMM | 9.942 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 80000×128×4096 (float16)  → 单次 **0.1058 ms** × 94 层 = **9.942 ms** |
| * MoE Communication | 1936.429 | 66.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=80000·topk=8, H=4096, D+C=2,621,440,000+5,242,880,000B, intra on bw=900,000,000,000B/s  → 单次 **20.6003 ms** × 94 层 = **1936.429 ms** |
| * MoE Compute | 315.412 | 10.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=640000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **3.3554 ms** × 94 层 = **315.412 ms** |
| **总计** | **2926.699** | **100%** | |

> 通信合计:1936.43 ms(66.2%)  — 计算合计:990.27 ms(33.8%)  — 通信/计算 = 1.96×

## ISL=32000, `h20` (EMPIRICAL), BS=1, TTFT=10308.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2237.944 | 45.0% | `context_attention` (query_mem_op, memory, empirical ÷4.2e-05): mem-op 512B  → 单次 **14.1723 ms** × 94 层 = **1332.201 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×9216×4096 (fp8)  → 单次 **5.1012 ms** × 94 层 = **479.511 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×8192 (fp8)  → 单次 **4.5344 ms** × 94 层 = **426.232 ms** |
| Logits + Other | 0.043 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 131,072,000B  → 单次 **0.0430 ms** × 1 层 = **0.043 ms** |
| * Elementwise / Norm | 30.615 | 0.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1628 ms** × 94 层 = **15.307 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1628 ms** × 94 层 = **15.307 ms** |
| * GEMM | 13.320 | 0.3% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×128×4096 (float16)  → 单次 **0.1417 ms** × 94 层 = **13.320 ms** |
| * MoE Communication | 776.828 | 15.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=450,000,000,000B/s  → 单次 **8.2641 ms** × 94 层 = **776.828 ms** |
| * MoE Compute | 1918.044 | 38.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **20.4047 ms** × 94 层 = **1918.044 ms** |
| **总计** | **4976.793** | **100%** | |

> 通信合计:776.83 ms(15.6%)  — 计算合计:4199.96 ms(84.4%)  — 通信/计算 = 0.18×

## ISL=32000, `h100_sxm` (EMPIRICAL), BS=2, TTFT=4475.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 669.957 | 23.3% | `context_attention` (query_mem_op, memory, empirical ÷5.1e-05): mem-op 512B  → 单次 **4.2434 ms** × 94 层 = **398.876 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (fp8)  → 单次 **1.5267 ms** × 94 层 = **143.514 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (fp8)  → 单次 **1.3571 ms** × 94 层 = **127.568 ms** |
| Logits + Other | 0.101 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 262,144,000B  → 单次 **0.1008 ms** × 1 层 = **0.101 ms** |
| * Elementwise / Norm | 74.121 | 2.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3943 ms** × 94 层 = **37.060 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3943 ms** × 94 层 = **37.060 ms** |
| * GEMM | 9.519 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.1013 ms** × 94 层 = **9.519 ms** |
| * MoE Communication | 1549.896 | 53.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=450,000,000,000B/s  → 单次 **16.4883 ms** × 94 层 = **1549.896 ms** |
| * MoE Compute | 574.056 | 19.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **6.1070 ms** × 94 层 = **574.056 ms** |
| **总计** | **2877.649** | **100%** | |

> 通信合计:1549.90 ms(53.9%)  — 计算合计:1327.75 ms(46.1%)  — 通信/计算 = 1.17×

## ISL=32000, `b300_sxm` (EMPIRICAL), BS=5, TTFT=4536.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 540.431 | 19.4% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **4.6627 ms** × 94 层 = **438.297 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×9216×4096 (nvfp4)  → 单次 **0.5752 ms** × 94 层 = **54.071 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×4096×8192 (nvfp4)  → 单次 **0.5113 ms** × 94 层 = **48.063 ms** |
| Logits + Other | 0.105 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 655,360,000B  → 单次 **0.1054 ms** × 1 层 = **0.105 ms** |
| * Elementwise / Norm | 77.569 | 2.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 2,621,440,000B  → 单次 **0.4126 ms** × 94 层 = **38.784 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 2,621,440,000B  → 单次 **0.4126 ms** × 94 层 = **38.784 ms** |
| * GEMM | 9.942 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 80000×128×4096 (float16)  → 单次 **0.1058 ms** × 94 层 = **9.942 ms** |
| * MoE Communication | 1936.429 | 69.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=80000·topk=8, H=4096, D+C=2,621,440,000+5,242,880,000B, intra on bw=900,000,000,000B/s  → 单次 **20.6003 ms** × 94 层 = **1936.429 ms** |
| * MoE Compute | 216.282 | 7.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=640000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **2.3009 ms** × 94 层 = **216.282 ms** |
| **总计** | **2780.759** | **100%** | |

> 通信合计:1936.43 ms(69.6%)  — 计算合计:844.33 ms(30.4%)  — 通信/计算 = 2.29×

## ISL=32000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=10308.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2237.944 | 45.0% | `context_attention` (query_mem_op, memory, empirical ÷4.2e-05): mem-op 512B  → 单次 **14.1723 ms** × 94 层 = **1332.201 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×9216×4096 (fp8)  → 单次 **5.1012 ms** × 94 层 = **479.511 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×8192 (fp8)  → 单次 **4.5344 ms** × 94 层 = **426.232 ms** |
| Logits + Other | 0.043 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 131,072,000B  → 单次 **0.0430 ms** × 1 层 = **0.043 ms** |
| * Elementwise / Norm | 30.615 | 0.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1628 ms** × 94 层 = **15.307 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1628 ms** × 94 层 = **15.307 ms** |
| * GEMM | 13.320 | 0.3% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×128×4096 (float16)  → 单次 **0.1417 ms** × 94 层 = **13.320 ms** |
| * MoE Communication | 776.828 | 15.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=450,000,000,000B/s  → 单次 **8.2641 ms** × 94 层 = **776.828 ms** |
| * MoE Compute | 1918.044 | 38.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **20.4047 ms** × 94 层 = **1918.044 ms** |
| **总计** | **4976.793** | **100%** | |

> 通信合计:776.83 ms(15.6%)  — 计算合计:4199.96 ms(84.4%)  — 通信/计算 = 0.18×

## ISL=32000, `gb200` (EMPIRICAL), BS=5, TTFT=4417.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 528.540 | 18.6% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **4.1967 ms** × 94 层 = **394.490 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×9216×4096 (nvfp4)  → 单次 **0.7550 ms** × 94 层 = **70.968 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×4096×8192 (nvfp4)  → 单次 **0.6711 ms** × 94 层 = **63.082 ms** |
| Logits + Other | 0.105 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 655,360,000B  → 单次 **0.1054 ms** × 1 层 = **0.105 ms** |
| * Elementwise / Norm | 77.569 | 2.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 2,621,440,000B  → 单次 **0.4126 ms** × 94 层 = **38.784 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 2,621,440,000B  → 单次 **0.4126 ms** × 94 层 = **38.784 ms** |
| * GEMM | 9.942 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 80000×128×4096 (float16)  → 单次 **0.1058 ms** × 94 层 = **9.942 ms** |
| * MoE Communication | 1936.429 | 68.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=80000·topk=8, H=4096, D+C=2,621,440,000+5,242,880,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **20.6003 ms** × 94 层 = **1936.429 ms** |
| * MoE Compute | 283.870 | 10.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=5120000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **3.0199 ms** × 94 层 = **283.870 ms** |
| **总计** | **2836.456** | **100%** | |

> 通信合计:1936.43 ms(68.3%)  — 计算合计:900.03 ms(31.7%)  — 通信/计算 = 2.15×

## ISL=32000, `gb300` (EMPIRICAL), BS=5, TTFT=4277.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 483.857 | 17.9% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **4.1967 ms** × 94 层 = **394.490 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×9216×4096 (nvfp4)  → 单次 **0.5033 ms** × 94 层 = **47.312 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×4096×8192 (nvfp4)  → 单次 **0.4474 ms** × 94 层 = **42.055 ms** |
| Logits + Other | 0.105 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 655,360,000B  → 单次 **0.1054 ms** × 1 层 = **0.105 ms** |
| * Elementwise / Norm | 77.569 | 2.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 2,621,440,000B  → 单次 **0.4126 ms** × 94 层 = **38.784 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 2,621,440,000B  → 单次 **0.4126 ms** × 94 层 = **38.784 ms** |
| * GEMM | 9.942 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 80000×128×4096 (float16)  → 单次 **0.1058 ms** × 94 层 = **9.942 ms** |
| * MoE Communication | 1936.429 | 71.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=80000·topk=8, H=4096, D+C=2,621,440,000+5,242,880,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **20.6003 ms** × 94 层 = **1936.429 ms** |
| * MoE Compute | 189.247 | 7.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=5120000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **2.0133 ms** × 94 层 = **189.247 ms** |
| **总计** | **2697.149** | **100%** | |

> 通信合计:1936.43 ms(71.8%)  — 计算合计:760.72 ms(28.2%)  — 通信/计算 = 2.55×

## ISL=32000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=16817.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1002.291 | 6.9% | `context_attention` (query_mem_op, memory, empirical ÷0.00017): mem-op 512B  → 单次 **6.3478 ms** × 94 层 = **596.693 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×9216×4096 (fp8)  → 单次 **2.2843 ms** × 94 层 = **214.728 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×8192 (fp8)  → 单次 **2.0305 ms** × 94 层 = **190.869 ms** |
| Logits + Other | 0.166 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 131,072,000B  → 单次 **0.1655 ms** × 1 层 = **0.166 ms** |
| * Elementwise / Norm | 122.794 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 524,288,000B  → 单次 **0.6532 ms** × 94 层 = **61.397 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 524,288,000B  → 单次 **0.6532 ms** × 94 层 = **61.397 ms** |
| * GEMM | 15.878 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×128×4096 (float16)  → 单次 **0.1689 ms** × 94 层 = **15.878 ms** |
| * MoE Communication | 12428.064 | 86.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=28,000,000,000B/s  → 单次 **132.2134 ms** × 94 层 = **12428.064 ms** |
| * MoE Compute | 858.912 | 6.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **9.1374 ms** × 94 层 = **858.912 ms** |
| **总计** | **14428.105** | **100%** | |

> 通信合计:12428.06 ms(86.1%)  — 计算合计:2000.04 ms(13.9%)  — 通信/计算 = 6.21×

## ISL=32000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=3207.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 334.922 | 13.9% | `context_attention` (query_mem_op, memory, empirical ÷5.1e-05): mem-op 512B  → 单次 **2.1218 ms** × 94 层 = **199.450 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×9216×4096 (fp8)  → 单次 **0.7630 ms** × 94 层 = **71.721 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×8192 (fp8)  → 单次 **0.6782 ms** × 94 层 = **63.752 ms** |
| Logits + Other | 0.052 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 131,072,000B  → 单次 **0.0519 ms** × 1 层 = **0.052 ms** |
| * Elementwise / Norm | 37.342 | 1.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1986 ms** × 94 层 = **18.671 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1986 ms** × 94 层 = **18.671 ms** |
| * GEMM | 4.778 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×128×4096 (float16)  → 单次 **0.0508 ms** × 94 层 = **4.778 ms** |
| * MoE Communication | 1743.163 | 72.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=200,000,000,000B/s  → 单次 **18.5443 ms** × 94 层 = **1743.163 ms** |
| * MoE Compute | 286.883 | 11.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **3.0519 ms** × 94 层 = **286.883 ms** |
| **总计** | **2407.140** | **100%** | |

> 通信合计:1743.16 ms(72.4%)  — 计算合计:663.98 ms(27.6%)  — 通信/计算 = 2.63×

## ISL=32000, `mi308x` (EMPIRICAL), BS=1, TTFT=7898.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1631.665 | 40.7% | `context_attention` (query_mem_op, memory, empirical ÷3.2e-05): mem-op 512B  → 单次 **10.3332 ms** × 94 层 = **971.321 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×9216×4096 (fp8)  → 单次 **3.7191 ms** × 94 层 = **349.594 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×8192 (fp8)  → 单次 **3.3059 ms** × 94 层 = **310.750 ms** |
| Logits + Other | 0.034 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.73): mem-op 131,072,000B  → 单次 **0.0339 ms** × 1 层 = **0.034 ms** |
| * Elementwise / Norm | 23.811 | 0.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 524,288,000B  → 单次 **0.1267 ms** × 94 层 = **11.905 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 524,288,000B  → 单次 **0.1267 ms** × 94 层 = **11.905 ms** |
| * GEMM | 9.711 | 0.2% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×128×4096 (float16)  → 单次 **0.1033 ms** × 94 层 = **9.711 ms** |
| * MoE Communication | 946.676 | 23.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=4.480e+11B/s  → 单次 **10.0710 ms** × 94 层 = **946.676 ms** |
| * MoE Compute | 1398.377 | 34.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **14.8763 ms** × 94 层 = **1398.377 ms** |
| **总计** | **4010.274** | **100%** | |

> 通信合计:946.68 ms(23.6%)  — 计算合计:3063.60 ms(76.4%)  — 通信/计算 = 0.31×

## ISL=32000, `h200_sxm` (EMPIRICAL), BS=2, TTFT=4450.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 669.957 | 23.5% | `context_attention` (query_mem_op, memory, empirical ÷3.6e-05): mem-op 512B  → 单次 **4.2434 ms** × 94 层 = **398.875 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (fp8)  → 单次 **1.5267 ms** × 94 层 = **143.514 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (fp8)  → 单次 **1.3571 ms** × 94 层 = **127.568 ms** |
| Logits + Other | 0.071 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 262,144,000B  → 单次 **0.0713 ms** × 1 层 = **0.071 ms** |
| * Elementwise / Norm | 51.901 | 1.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.2761 ms** × 94 层 = **25.950 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.2761 ms** × 94 层 = **25.950 ms** |
| * GEMM | 6.643 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.0707 ms** × 94 层 = **6.643 ms** |
| * MoE Communication | 1549.896 | 54.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=450,000,000,000B/s  → 单次 **16.4883 ms** × 94 层 = **1549.896 ms** |
| * MoE Compute | 574.056 | 20.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **6.1070 ms** × 94 层 = **574.056 ms** |
| **总计** | **2852.524** | **100%** | |

> 通信合计:1549.90 ms(54.3%)  — 计算合计:1302.63 ms(45.7%)  — 通信/计算 = 1.19×

## ISL=32000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=5897.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 660.619 | 16.8% | `context_attention` (query_mem_op, memory, empirical ÷0.00011): mem-op 512B  → 单次 **5.2453 ms** × 94 层 = **493.057 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×9216×4096 (nvfp4)  → 单次 **0.9437 ms** × 94 层 = **88.710 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×8192 (nvfp4)  → 单次 **0.8389 ms** × 94 层 = **78.853 ms** |
| Logits + Other | 0.105 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 131,072,000B  → 单次 **0.1054 ms** × 1 层 = **0.105 ms** |
| * Elementwise / Norm | 77.569 | 2.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.4126 ms** × 94 层 = **38.784 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.4126 ms** × 94 层 = **38.784 ms** |
| * GEMM | 10.003 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×128×4096 (float16)  → 单次 **0.1064 ms** × 94 层 = **10.003 ms** |
| * MoE Communication | 2819.936 | 71.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=1.500e+11B/s  → 单次 **29.9993 ms** × 94 层 = **2819.936 ms** |
| * MoE Compute | 354.838 | 9.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=4096, I=1536, E=128/EP=4  → 单次 **3.7749 ms** × 94 层 = **354.838 ms** |
| **总计** | **3923.071** | **100%** | |

> 通信合计:2819.94 ms(71.9%)  — 计算合计:1103.14 ms(28.1%)  — 通信/计算 = 2.56×

## ISL=32000, `l20` (EMPIRICAL), BS=1, TTFT=19957.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1385.926 | 8.3% | `context_attention` (query_mem_op, memory, empirical ÷0.0002): mem-op 512B  → 单次 **8.7771 ms** × 94 层 = **825.048 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×9216×4096 (fp8)  → 单次 **3.1589 ms** × 94 层 = **296.936 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×8192 (fp8)  → 单次 **2.8079 ms** × 94 层 = **263.943 ms** |
| Logits + Other | 0.193 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 131,072,000B  → 单次 **0.1926 ms** × 1 层 = **0.193 ms** |
| * Elementwise / Norm | 143.165 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 524,288,000B  → 单次 **0.7615 ms** × 94 层 = **71.583 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 524,288,000B  → 单次 **0.7615 ms** × 94 层 = **71.583 ms** |
| * GEMM | 18.525 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×128×4096 (float16)  → 单次 **0.1971 ms** × 94 层 = **18.525 ms** |
| * MoE Communication | 13918.980 | 83.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=25,000,000,000B/s  → 单次 **148.0743 ms** × 94 层 = **13918.980 ms** |
| * MoE Compute | 1187.743 | 7.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **12.6356 ms** × 94 层 = **1187.743 ms** |
| **总计** | **16654.532** | **100%** | |

> 通信合计:13918.98 ms(83.6%)  — 计算合计:2735.55 ms(16.4%)  — 通信/计算 = 5.09×

## ISL=32000, `rtx4090` (EMPIRICAL), BS=1, TTFT=16817.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1002.291 | 6.9% | `context_attention` (query_mem_op, memory, empirical ÷0.00017): mem-op 512B  → 单次 **6.3478 ms** × 94 层 = **596.693 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×9216×4096 (fp8)  → 单次 **2.2843 ms** × 94 层 = **214.728 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×8192 (fp8)  → 单次 **2.0305 ms** × 94 层 = **190.869 ms** |
| Logits + Other | 0.166 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 131,072,000B  → 单次 **0.1655 ms** × 1 层 = **0.166 ms** |
| * Elementwise / Norm | 122.794 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 524,288,000B  → 单次 **0.6532 ms** × 94 层 = **61.397 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 524,288,000B  → 单次 **0.6532 ms** × 94 层 = **61.397 ms** |
| * GEMM | 15.878 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×128×4096 (float16)  → 单次 **0.1689 ms** × 94 层 = **15.878 ms** |
| * MoE Communication | 12428.064 | 86.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=28,000,000,000B/s  → 单次 **132.2134 ms** × 94 层 = **12428.064 ms** |
| * MoE Compute | 858.912 | 6.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **9.1374 ms** × 94 层 = **858.912 ms** |
| **总计** | **14428.105** | **100%** | |

> 通信合计:12428.06 ms(86.1%)  — 计算合计:2000.04 ms(13.9%)  — 通信/计算 = 6.21×

## ISL=32000, `mi355x` (EMPIRICAL), BS=3, TTFT=3842.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 315.136 | 10.9% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **2.5025 ms** × 94 层 = **235.233 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 48000×9216×4096 (nvfp4)  → 单次 **0.4500 ms** × 94 层 = **42.301 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 48000×4096×8192 (nvfp4)  → 单次 **0.4000 ms** × 94 层 = **37.601 ms** |
| Logits + Other | 0.064 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 1 层 = **0.064 ms** |
| * Elementwise / Norm | 46.767 | 1.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 94 层 = **23.383 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 94 层 = **23.383 ms** |
| * GEMM | 5.971 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 48000×128×4096 (float16)  → 单次 **0.0635 ms** × 94 层 = **5.971 ms** |
| * MoE Communication | 2361.488 | 81.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=48000·topk=8, H=4096, D+C=1,572,864,000+3,145,728,000B, intra on bw=5.375e+11B/s  → 单次 **25.1222 ms** × 94 层 = **2361.488 ms** |
| * MoE Compute | 169.206 | 5.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=384000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **1.8001 ms** × 94 层 = **169.206 ms** |
| **总计** | **2898.632** | **100%** | |

> 通信合计:2361.49 ms(81.5%)  — 计算合计:537.14 ms(18.5%)  — 通信/计算 = 4.40×

## ISL=32000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=11711.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 962.548 | 10.9% | `context_attention` (query_mem_op, memory, empirical ÷0.00013): mem-op 512B  → 单次 **7.6423 ms** × 94 层 = **718.377 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×9216×4096 (nvfp4)  → 单次 **1.3752 ms** × 94 层 = **129.267 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×8192 (nvfp4)  → 单次 **1.2224 ms** × 94 层 = **114.904 ms** |
| Logits + Other | 0.125 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 131,072,000B  → 单次 **0.1249 ms** × 1 层 = **0.125 ms** |
| * Elementwise / Norm | 92.236 | 1.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 524,288,000B  → 单次 **0.4906 ms** × 94 层 = **46.118 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 524,288,000B  → 单次 **0.4906 ms** × 94 层 = **46.118 ms** |
| * GEMM | 11.909 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×128×4096 (float16)  → 单次 **0.1267 ms** × 94 层 = **11.909 ms** |
| * MoE Communication | 7251.271 | 82.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=48,000,000,000B/s  → 单次 **77.1412 ms** × 94 层 = **7251.271 ms** |
| * MoE Compute | 517.068 | 5.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **5.5007 ms** × 94 层 = **517.068 ms** |
| **总计** | **8835.157** | **100%** | |

> 通信合计:7251.27 ms(82.1%)  — 计算合计:1583.89 ms(17.9%)  — 通信/计算 = 4.58×

## ISL=32000, `rtx5090` (EMPIRICAL), BS=1, TTFT=10183.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 630.482 | 7.6% | `context_attention` (query_mem_op, memory, empirical ÷9.5e-05): mem-op 512B  → 单次 **5.0075 ms** × 94 层 = **470.709 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×9216×4096 (nvfp4)  → 单次 **0.8999 ms** × 94 层 = **84.586 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×8192 (nvfp4)  → 单次 **0.7999 ms** × 94 层 = **75.188 ms** |
| Logits + Other | 0.094 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 131,072,000B  → 单次 **0.0940 ms** × 1 层 = **0.094 ms** |
| * Elementwise / Norm | 69.013 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.3671 ms** × 94 层 = **34.506 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.3671 ms** × 94 层 = **34.506 ms** |
| * GEMM | 8.892 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×128×4096 (float16)  → 单次 **0.0946 ms** × 94 层 = **8.892 ms** |
| * MoE Communication | 7251.271 | 87.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=48,000,000,000B/s  → 单次 **77.1412 ms** × 94 层 = **7251.271 ms** |
| * MoE Compute | 338.344 | 4.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **3.5994 ms** × 94 层 = **338.344 ms** |
| **总计** | **8298.095** | **100%** | |

> 通信合计:7251.27 ms(87.4%)  — 计算合计:1046.82 ms(12.6%)  — 通信/计算 = 6.93×

## ISL=32000, `vera_rubin` (EMPIRICAL), BS=15, TTFT=4942.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 418.597 | 11.7% | `context_attention` (query_mem_op, memory, empirical ÷7.8e-06): mem-op 512B  → 单次 **3.5975 ms** × 94 层 = **338.167 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 240000×9216×4096 (nvfp4)  → 单次 **0.4530 ms** × 94 层 = **42.581 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 240000×4096×8192 (nvfp4)  → 单次 **0.4027 ms** × 94 层 = **37.849 ms** |
| Logits + Other | 0.115 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 1,966,080,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 84.569 | 2.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 7,864,320,000B  → 单次 **0.4498 ms** × 94 层 = **42.285 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 7,864,320,000B  → 单次 **0.4498 ms** × 94 层 = **42.285 ms** |
| * GEMM | 10.834 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 240000×128×4096 (float16)  → 单次 **0.1153 ms** × 94 层 = **10.834 ms** |
| * MoE Communication | 2902.764 | 80.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=240000·topk=8, H=4096, D+C=7,864,320,000+15,728,640,000B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **30.8805 ms** × 94 层 = **2902.764 ms** |
| * MoE Compute | 170.322 | 4.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=15360000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **1.8119 ms** × 94 层 = **170.322 ms** |
| **总计** | **3587.202** | **100%** | |

> 通信合计:2902.76 ms(80.9%)  — 计算合计:684.44 ms(19.1%)  — 通信/计算 = 4.24×

## ISL=32000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=9732.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 528.541 | 6.5% | `context_attention` (query_mem_op, memory, empirical ÷0.00011): mem-op 512B  → 单次 **4.1967 ms** × 94 层 = **394.491 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×9216×4096 (nvfp4)  → 单次 **0.7550 ms** × 94 层 = **70.968 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×8192 (nvfp4)  → 单次 **0.6711 ms** × 94 层 = **63.082 ms** |
| Logits + Other | 0.106 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 131,072,000B  → 单次 **0.1056 ms** × 1 层 = **0.106 ms** |
| * Elementwise / Norm | 77.713 | 1.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.4134 ms** × 94 层 = **38.857 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.4134 ms** × 94 层 = **38.857 ms** |
| * GEMM | 10.022 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×128×4096 (float16)  → 单次 **0.1066 ms** × 94 层 = **10.022 ms** |
| * MoE Communication | 7251.271 | 89.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=48,000,000,000B/s  → 单次 **77.1412 ms** × 94 层 = **7251.271 ms** |
| * MoE Compute | 283.870 | 3.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **3.0199 ms** × 94 层 = **283.870 ms** |
| **总计** | **8151.523** | **100%** | |

> 通信合计:7251.27 ms(89.0%)  — 计算合计:900.25 ms(11.0%)  — 通信/计算 = 8.05×

## ISL=64000, `h20` (EMPIRICAL), BS=1, TTFT=33928.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7139.611 | 56.6% | `context_attention` (query_mem_op, memory, empirical ÷4.2e-05): mem-op 512B  → 单次 **56.6822 ms** × 94 层 = **5328.125 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (fp8)  → 单次 **10.2024 ms** × 94 层 = **959.022 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (fp8)  → 单次 **9.0688 ms** × 94 层 = **852.464 ms** |
| Logits + Other | 0.083 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 262,144,000B  → 单次 **0.0829 ms** × 1 层 = **0.083 ms** |
| * Elementwise / Norm | 60.665 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3227 ms** × 94 层 = **30.333 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3227 ms** × 94 层 = **30.333 ms** |
| * GEMM | 26.639 | 0.2% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.2834 ms** × 94 层 = **26.639 ms** |
| * MoE Communication | 1549.896 | 12.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=450,000,000,000B/s  → 单次 **16.4883 ms** × 94 层 = **1549.896 ms** |
| * MoE Compute | 3836.088 | 30.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **40.8094 ms** × 94 层 = **3836.088 ms** |
| **总计** | **12612.982** | **100%** | |

> 通信合计:1549.90 ms(12.3%)  — 计算合计:11063.09 ms(87.7%)  — 通信/计算 = 0.14×

## ISL=64000, `b300_sxm` (EMPIRICAL), BS=1, TTFT=2696.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 391.536 | 30.3% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **3.7307 ms** × 94 层 = **350.683 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (nvfp4)  → 单次 **0.2301 ms** × 94 层 = **21.628 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (nvfp4)  → 单次 **0.2045 ms** × 94 层 = **19.225 ms** |
| Logits + Other | 0.044 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 262,144,000B  → 单次 **0.0440 ms** × 1 层 = **0.044 ms** |
| * Elementwise / Norm | 31.366 | 2.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.1668 ms** × 94 层 = **15.683 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.1668 ms** × 94 层 = **15.683 ms** |
| * GEMM | 4.456 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.0474 ms** × 94 层 = **4.456 ms** |
| * MoE Communication | 776.828 | 60.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=900,000,000,000B/s  → 单次 **8.2641 ms** × 94 层 = **776.828 ms** |
| * MoE Compute | 86.513 | 6.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.9204 ms** × 94 层 = **86.513 ms** |
| **总计** | **1290.743** | **100%** | |

> 通信合计:776.83 ms(60.2%)  — 计算合计:513.92 ms(39.8%)  — 通信/计算 = 1.51×

## ISL=64000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=8399.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1068.067 | 20.5% | `context_attention` (query_mem_op, memory, empirical ÷5.1e-05): mem-op 512B  → 单次 **8.4800 ms** × 94 层 = **797.122 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (fp8)  → 单次 **1.5260 ms** × 94 层 = **143.441 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (fp8)  → 单次 **1.3564 ms** × 94 层 = **127.503 ms** |
| Logits + Other | 0.101 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 262,144,000B  → 单次 **0.1008 ms** × 1 层 = **0.101 ms** |
| * Elementwise / Norm | 74.121 | 1.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3943 ms** × 94 层 = **37.060 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3943 ms** × 94 层 = **37.060 ms** |
| * GEMM | 9.519 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.1013 ms** × 94 层 = **9.519 ms** |
| * MoE Communication | 3482.565 | 66.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=200,000,000,000B/s  → 单次 **37.0486 ms** × 94 层 = **3482.565 ms** |
| * MoE Compute | 573.766 | 11.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **6.1039 ms** × 94 层 = **573.766 ms** |
| **总计** | **5208.138** | **100%** | |

> 通信合计:3482.57 ms(66.9%)  — 计算合计:1725.57 ms(33.1%)  — 通信/计算 = 2.02×

## ISL=64000, `gb300` (EMPIRICAL), BS=1, TTFT=2504.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 351.384 | 28.3% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **3.3578 ms** × 94 层 = **315.637 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (nvfp4)  → 单次 **0.2013 ms** × 94 层 = **18.925 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (nvfp4)  → 单次 **0.1790 ms** × 94 层 = **16.822 ms** |
| Logits + Other | 0.044 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 262,144,000B  → 单次 **0.0440 ms** × 1 层 = **0.044 ms** |
| * Elementwise / Norm | 31.366 | 2.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.1668 ms** × 94 层 = **15.683 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.1668 ms** × 94 层 = **15.683 ms** |
| * GEMM | 4.456 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.0474 ms** × 94 层 = **4.456 ms** |
| * MoE Communication | 776.828 | 62.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **8.2641 ms** × 94 层 = **776.828 ms** |
| * MoE Compute | 75.699 | 6.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.8053 ms** × 94 层 = **75.699 ms** |
| **总计** | **1239.776** | **100%** | |

> 通信合计:776.83 ms(62.7%)  — 计算合计:462.95 ms(37.3%)  — 通信/计算 = 1.68×

## ISL=64000, `mi355x` (EMPIRICAL), BS=1, TTFT=3348.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 366.838 | 17.5% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **3.3358 ms** × 94 层 = **313.569 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (nvfp4)  → 单次 **0.3000 ms** × 94 层 = **28.201 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (nvfp4)  → 单次 **0.2667 ms** × 94 层 = **25.067 ms** |
| Logits + Other | 0.044 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 262,144,000B  → 单次 **0.0440 ms** × 1 层 = **0.044 ms** |
| * Elementwise / Norm | 31.366 | 1.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.1668 ms** × 94 层 = **15.683 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.1668 ms** × 94 层 = **15.683 ms** |
| * GEMM | 4.456 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.0474 ms** × 94 层 = **4.456 ms** |
| * MoE Communication | 1575.579 | 75.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=5.375e+11B/s  → 单次 **16.7615 ms** × 94 层 = **1575.579 ms** |
| * MoE Compute | 112.804 | 5.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **1.2000 ms** × 94 层 = **112.804 ms** |
| **总计** | **2091.086** | **100%** | |

> 通信合计:1575.58 ms(75.3%)  — 计算合计:515.51 ms(24.7%)  — 通信/计算 = 3.06×

## ISL=64000, `b200_sxm` (EMPIRICAL), BS=1, TTFT=2754.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 410.261 | 30.4% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **3.7307 ms** × 94 层 = **350.683 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (nvfp4)  → 单次 **0.3355 ms** × 94 层 = **31.541 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (nvfp4)  → 单次 **0.2983 ms** × 94 层 = **28.037 ms** |
| Logits + Other | 0.044 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 262,144,000B  → 单次 **0.0440 ms** × 1 层 = **0.044 ms** |
| * Elementwise / Norm | 31.366 | 2.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.1668 ms** × 94 层 = **15.683 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.1668 ms** × 94 层 = **15.683 ms** |
| * GEMM | 4.456 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.0474 ms** × 94 层 = **4.456 ms** |
| * MoE Communication | 776.828 | 57.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=900,000,000,000B/s  → 单次 **8.2641 ms** × 94 层 = **776.828 ms** |
| * MoE Compute | 126.165 | 9.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **1.3422 ms** × 94 层 = **126.165 ms** |
| **总计** | **1349.119** | **100%** | |

> 通信合计:776.83 ms(57.6%)  — 计算合计:572.29 ms(42.4%)  — 通信/计算 = 1.36×

## ISL=64000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=33928.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7139.611 | 56.6% | `context_attention` (query_mem_op, memory, empirical ÷4.2e-05): mem-op 512B  → 单次 **56.6822 ms** × 94 层 = **5328.125 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (fp8)  → 单次 **10.2024 ms** × 94 层 = **959.022 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (fp8)  → 单次 **9.0688 ms** × 94 层 = **852.464 ms** |
| Logits + Other | 0.083 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 262,144,000B  → 单次 **0.0829 ms** × 1 层 = **0.083 ms** |
| * Elementwise / Norm | 60.665 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3227 ms** × 94 层 = **30.333 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3227 ms** × 94 层 = **30.333 ms** |
| * GEMM | 26.639 | 0.2% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.2834 ms** × 94 层 = **26.639 ms** |
| * MoE Communication | 1549.896 | 12.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=450,000,000,000B/s  → 单次 **16.4883 ms** × 94 层 = **1549.896 ms** |
| * MoE Compute | 3836.088 | 30.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **40.8094 ms** × 94 层 = **3836.088 ms** |
| **总计** | **12612.982** | **100%** | |

> 通信合计:1549.90 ms(12.3%)  — 计算合计:11063.09 ms(87.7%)  — 通信/计算 = 0.14×

## ISL=64000, `rtx4090` (EMPIRICAL), BS=1, TTFT=39591.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3197.289 | 10.6% | `context_attention` (query_mem_op, memory, empirical ÷0.00017): mem-op 512B  → 单次 **25.3840 ms** × 94 层 = **2386.094 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (fp8)  → 单次 **4.5687 ms** × 94 层 = **429.456 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (fp8)  → 单次 **4.0611 ms** × 94 层 = **381.739 ms** |
| Logits + Other | 0.328 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.3281 ms** × 1 层 = **0.328 ms** |
| * Elementwise / Norm | 245.024 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **1.3033 ms** × 94 层 = **122.512 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **1.3033 ms** × 94 层 = **122.512 ms** |
| * GEMM | 31.635 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.3365 ms** × 94 层 = **31.635 ms** |
| * MoE Communication | 24852.368 | 82.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=28,000,000,000B/s  → 单次 **264.3869 ms** × 94 层 = **24852.368 ms** |
| * MoE Compute | 1717.824 | 5.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **18.2747 ms** × 94 层 = **1717.824 ms** |
| **总计** | **30044.467** | **100%** | |

> 通信合计:24852.37 ms(82.7%)  — 计算合计:5192.10 ms(17.3%)  — 通信/计算 = 4.79×

## ISL=64000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=6469.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1068.607 | 32.6% | `context_attention` (query_mem_op, memory, empirical ÷5.1e-05): mem-op 512B  → 单次 **8.4843 ms** × 94 层 = **797.525 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (fp8)  → 单次 **1.5267 ms** × 94 层 = **143.514 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (fp8)  → 单次 **1.3571 ms** × 94 层 = **127.568 ms** |
| Logits + Other | 0.101 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 262,144,000B  → 单次 **0.1008 ms** × 1 层 = **0.101 ms** |
| * Elementwise / Norm | 74.121 | 2.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3943 ms** × 94 层 = **37.060 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3943 ms** × 94 层 = **37.060 ms** |
| * GEMM | 9.519 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.1013 ms** × 94 层 = **9.519 ms** |
| * MoE Communication | 1549.896 | 47.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=450,000,000,000B/s  → 单次 **16.4883 ms** × 94 层 = **1549.896 ms** |
| * MoE Compute | 574.056 | 17.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **6.1070 ms** × 94 层 = **574.056 ms** |
| **总计** | **3276.299** | **100%** | |

> 通信合计:1549.90 ms(47.3%)  — 计算合计:1726.40 ms(52.7%)  — 通信/计算 = 0.90×

## ISL=64000, `gb200` (EMPIRICAL), BS=1, TTFT=2560.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 369.257 | 28.5% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **3.3578 ms** × 94 层 = **315.637 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (nvfp4)  → 单次 **0.3020 ms** × 94 层 = **28.387 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (nvfp4)  → 单次 **0.2684 ms** × 94 层 = **25.233 ms** |
| Logits + Other | 0.044 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 262,144,000B  → 单次 **0.0440 ms** × 1 层 = **0.044 ms** |
| * Elementwise / Norm | 31.366 | 2.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.1668 ms** × 94 层 = **15.683 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.1668 ms** × 94 层 = **15.683 ms** |
| * GEMM | 4.456 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.0474 ms** × 94 层 = **4.456 ms** |
| * MoE Communication | 776.828 | 60.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **8.2641 ms** × 94 层 = **776.828 ms** |
| * MoE Compute | 113.548 | 8.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **1.2080 ms** × 94 层 = **113.548 ms** |
| **总计** | **1295.499** | **100%** | |

> 通信合计:776.83 ms(60.0%)  — 计算合计:518.67 ms(40.0%)  — 通信/计算 = 1.50×

## ISL=64000, `l20` (EMPIRICAL), BS=1, TTFT=48154.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4421.269 | 12.6% | `context_attention` (query_mem_op, memory, empirical ÷0.0002): mem-op 512B  → 单次 **35.1012 ms** × 94 层 = **3299.512 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (fp8)  → 单次 **6.3178 ms** × 94 层 = **593.871 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (fp8)  → 单次 **5.6158 ms** × 94 层 = **527.886 ms** |
| Logits + Other | 0.382 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.3823 ms** × 1 层 = **0.382 ms** |
| * Elementwise / Norm | 285.767 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **1.5200 ms** × 94 层 = **142.883 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **1.5200 ms** × 94 层 = **142.883 ms** |
| * GEMM | 36.907 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.3926 ms** × 94 层 = **36.907 ms** |
| * MoE Communication | 27834.201 | 79.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=25,000,000,000B/s  → 单次 **296.1085 ms** × 94 层 = **27834.201 ms** |
| * MoE Compute | 2375.485 | 6.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **25.2711 ms** × 94 层 = **2375.485 ms** |
| **总计** | **34954.011** | **100%** | |

> 通信合计:27834.20 ms(79.6%)  — 计算合计:7119.81 ms(20.4%)  — 通信/计算 = 3.91×

## ISL=64000, `vera_rubin` (EMPIRICAL), BS=5, TTFT=4424.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 504.434 | 19.3% | `context_attention` (query_mem_op, memory, empirical ÷7.8e-06): mem-op 512B  → 单次 **4.7959 ms** × 94 层 = **450.814 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 160000×9216×4096 (nvfp4)  → 单次 **0.3020 ms** × 94 层 = **28.387 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 160000×4096×8192 (nvfp4)  → 单次 **0.2684 ms** × 94 层 = **25.233 ms** |
| Logits + Other | 0.077 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 1,310,720,000B  → 单次 **0.0775 ms** × 1 层 = **0.077 ms** |
| * Elementwise / Norm | 56.567 | 2.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 5,242,880,000B  → 单次 **0.3009 ms** × 94 层 = **28.284 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 5,242,880,000B  → 单次 **0.3009 ms** × 94 层 = **28.284 ms** |
| * GEMM | 7.225 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 160000×128×4096 (float16)  → 单次 **0.0769 ms** × 94 层 = **7.225 ms** |
| * MoE Communication | 1936.429 | 74.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=160000·topk=8, H=4096, D+C=5,242,880,000+10,485,760,000B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **20.6003 ms** × 94 层 = **1936.429 ms** |
| * MoE Compute | 113.548 | 4.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=10240000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **1.2080 ms** × 94 层 = **113.548 ms** |
| **总计** | **2618.281** | **100%** | |

> 通信合计:1936.43 ms(74.0%)  — 计算合计:681.85 ms(26.0%)  — 通信/计算 = 2.84×

## ISL=64000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=23398.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1845.384 | 10.8% | `context_attention` (query_mem_op, memory, empirical ÷0.00011): mem-op 512B  → 单次 **16.7796 ms** × 94 层 = **1577.284 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (nvfp4)  → 单次 **1.5099 ms** × 94 层 = **141.935 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (nvfp4)  → 单次 **1.3422 ms** × 94 层 = **126.165 ms** |
| Logits + Other | 0.208 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.2082 ms** × 1 层 = **0.208 ms** |
| * Elementwise / Norm | 154.863 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **0.8237 ms** × 94 层 = **77.431 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **0.8237 ms** × 94 层 = **77.431 ms** |
| * GEMM | 19.967 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.2124 ms** × 94 层 = **19.967 ms** |
| * MoE Communication | 14498.781 | 84.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=48,000,000,000B/s  → 单次 **154.2424 ms** × 94 层 = **14498.781 ms** |
| * MoE Compute | 567.741 | 3.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **6.0398 ms** × 94 层 = **567.741 ms** |
| **总计** | **17086.945** | **100%** | |

> 通信合计:14498.78 ms(84.9%)  — 计算合计:2588.16 ms(15.1%)  — 通信/计算 = 5.60×

## ISL=64000, `h200_sxm` (EMPIRICAL), BS=1, TTFT=6443.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1068.607 | 32.9% | `context_attention` (query_mem_op, memory, empirical ÷3.6e-05): mem-op 512B  → 单次 **8.4843 ms** × 94 层 = **797.525 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (fp8)  → 单次 **1.5267 ms** × 94 层 = **143.514 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (fp8)  → 单次 **1.3571 ms** × 94 层 = **127.568 ms** |
| Logits + Other | 0.071 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 262,144,000B  → 单次 **0.0713 ms** × 1 层 = **0.071 ms** |
| * Elementwise / Norm | 51.901 | 1.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.2761 ms** × 94 层 = **25.950 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.2761 ms** × 94 层 = **25.950 ms** |
| * GEMM | 6.643 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.0707 ms** × 94 层 = **6.643 ms** |
| * MoE Communication | 1549.896 | 47.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=450,000,000,000B/s  → 单次 **16.4883 ms** × 94 层 = **1549.896 ms** |
| * MoE Compute | 574.056 | 17.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **6.1070 ms** × 94 层 = **574.056 ms** |
| **总计** | **3251.173** | **100%** | |

> 通信合计:1549.90 ms(47.7%)  — 计算合计:1701.28 ms(52.3%)  — 通信/计算 = 0.91×

## ISL=64000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=16716.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2306.674 | 26.1% | `context_attention` (query_mem_op, memory, empirical ÷0.00011): mem-op 512B  → 单次 **20.9739 ms** × 94 层 = **1971.549 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (nvfp4)  → 单次 **1.8874 ms** × 94 层 = **177.419 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (nvfp4)  → 单次 **1.6777 ms** × 94 层 = **157.706 ms** |
| Logits + Other | 0.208 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.2078 ms** × 1 层 = **0.208 ms** |
| * Elementwise / Norm | 154.574 | 1.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **0.8222 ms** × 94 层 = **77.287 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **0.8222 ms** × 94 层 = **77.287 ms** |
| * GEMM | 19.930 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.2120 ms** × 94 层 = **19.930 ms** |
| * MoE Communication | 5636.111 | 63.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=1.500e+11B/s  → 单次 **59.9586 ms** × 94 层 = **5636.111 ms** |
| * MoE Compute | 709.676 | 8.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=4  → 单次 **7.5497 ms** × 94 层 = **709.676 ms** |
| **总计** | **8827.172** | **100%** | |

> 通信合计:5636.11 ms(63.8%)  — 计算合计:3191.06 ms(36.2%)  — 通信/计算 = 1.77×

## ISL=64000, `mi308x` (EMPIRICAL), BS=1, TTFT=25499.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5205.295 | 52.3% | `context_attention` (query_mem_op, memory, empirical ÷3.2e-05): mem-op 512B  → 单次 **41.3256 ms** × 94 层 = **3884.606 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (fp8)  → 单次 **7.4382 ms** × 94 层 = **699.188 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (fp8)  → 单次 **6.6117 ms** × 94 层 = **621.501 ms** |
| Logits + Other | 0.065 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 262,144,000B  → 单次 **0.0648 ms** × 1 层 = **0.065 ms** |
| * Elementwise / Norm | 47.057 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.2503 ms** × 94 层 = **23.529 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.2503 ms** × 94 层 = **23.529 ms** |
| * GEMM | 19.422 | 0.2% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.2066 ms** × 94 层 = **19.422 ms** |
| * MoE Communication | 1889.592 | 19.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=4.480e+11B/s  → 单次 **20.1020 ms** × 94 层 = **1889.592 ms** |
| * MoE Compute | 2796.754 | 28.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **29.7527 ms** × 94 层 = **2796.754 ms** |
| **总计** | **9958.185** | **100%** | |

> 通信合计:1889.59 ms(19.0%)  — 计算合计:8068.59 ms(81.0%)  — 通信/计算 = 0.23×

## ISL=64000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=39591.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3197.289 | 10.6% | `context_attention` (query_mem_op, memory, empirical ÷0.00017): mem-op 512B  → 单次 **25.3840 ms** × 94 层 = **2386.094 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (fp8)  → 单次 **4.5687 ms** × 94 层 = **429.456 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (fp8)  → 单次 **4.0611 ms** × 94 层 = **381.739 ms** |
| Logits + Other | 0.328 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.3281 ms** × 1 层 = **0.328 ms** |
| * Elementwise / Norm | 245.024 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **1.3033 ms** × 94 层 = **122.512 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **1.3033 ms** × 94 层 = **122.512 ms** |
| * GEMM | 31.635 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.3365 ms** × 94 层 = **31.635 ms** |
| * MoE Communication | 24852.368 | 82.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=28,000,000,000B/s  → 单次 **264.3869 ms** × 94 层 = **24852.368 ms** |
| * MoE Compute | 1717.824 | 5.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **18.2747 ms** × 94 层 = **1717.824 ms** |
| **总计** | **30044.467** | **100%** | |

> 通信合计:24852.37 ms(82.7%)  — 计算合计:5192.10 ms(17.3%)  — 通信/计算 = 4.79×

## ISL=64000, `rtx5090` (EMPIRICAL), BS=1, TTFT=25063.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2201.704 | 12.6% | `context_attention` (query_mem_op, memory, empirical ÷9.5e-05): mem-op 512B  → 单次 **20.0229 ms** × 94 层 = **1882.157 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (nvfp4)  → 单次 **1.7997 ms** × 94 层 = **169.172 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (nvfp4)  → 单次 **1.5997 ms** × 94 层 = **150.375 ms** |
| Logits + Other | 0.185 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.1850 ms** × 1 层 = **0.185 ms** |
| * Elementwise / Norm | 137.461 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **0.7312 ms** × 94 层 = **68.731 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **0.7312 ms** × 94 层 = **68.731 ms** |
| * GEMM | 17.715 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.1885 ms** × 94 层 = **17.715 ms** |
| * MoE Communication | 14498.781 | 82.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=48,000,000,000B/s  → 单次 **154.2424 ms** × 94 层 = **14498.781 ms** |
| * MoE Compute | 676.688 | 3.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **7.1988 ms** × 94 层 = **676.688 ms** |
| **总计** | **17532.535** | **100%** | |

> 通信合计:14498.78 ms(82.7%)  — 计算合计:3033.75 ms(17.3%)  — 通信/计算 = 4.78×

## ISL=64000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=30595.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3361.170 | 17.6% | `context_attention` (query_mem_op, memory, empirical ÷0.00013): mem-op 512B  → 单次 **30.5620 ms** × 94 层 = **2872.828 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (nvfp4)  → 单次 **2.7504 ms** × 94 层 = **258.534 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (nvfp4)  → 单次 **2.4448 ms** × 94 层 = **229.808 ms** |
| Logits + Other | 0.247 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.2468 ms** × 1 层 = **0.247 ms** |
| * Elementwise / Norm | 183.909 | 1.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **0.9782 ms** × 94 层 = **91.954 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **0.9782 ms** × 94 层 = **91.954 ms** |
| * GEMM | 23.726 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.2524 ms** × 94 层 = **23.726 ms** |
| * MoE Communication | 14498.781 | 75.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=48,000,000,000B/s  → 单次 **154.2424 ms** × 94 层 = **14498.781 ms** |
| * MoE Compute | 1034.137 | 5.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **11.0015 ms** × 94 层 = **1034.137 ms** |
| **总计** | **19101.969** | **100%** | |

> 通信合计:14498.78 ms(75.9%)  — 计算合计:4603.19 ms(24.1%)  — 通信/计算 = 3.15×

## 通信 vs 计算汇总


**`h20_96gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 581.68 | 13.9% | 3590.48 | 86.1% | 0.16× |
| 32000 | 388.41 | 11.2% | 3092.94 | 88.8% | 0.13× |
| 64000 | 774.95 | 9.1% | 7784.26 | 90.9% | 0.10× |

**`rtx5090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2719.70 | 88.0% | 371.81 | 12.0% | 7.31× |
| 32000 | 3625.64 | 83.0% | 742.73 | 17.0% | 4.88× |
| 64000 | 7249.39 | 78.0% | 2049.98 | 22.0% | 3.54× |

**`ascend_950pr` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3346.09 | 72.9% | 1245.77 | 27.1% | 2.69× |
| 32000 | 1409.97 | 64.3% | 783.31 | 35.7% | 1.80× |
| 64000 | 2818.06 | 56.6% | 2157.95 | 43.4% | 1.31× |

**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1548.02 | 73.0% | 571.56 | 27.0% | 2.71× |
| 32000 | 1741.28 | 62.2% | 1056.98 | 37.8% | 1.65× |
| 64000 | 1161.48 | 53.2% | 1020.07 | 46.8% | 1.14× |

**`h100_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1499.70 | 50.0% | 1496.78 | 50.0% | 1.00× |
| 32000 | 1161.48 | 44.1% | 1472.74 | 55.9% | 0.79× |
| 64000 | 774.95 | 38.8% | 1221.03 | 61.2% | 0.63× |

**`mi355x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3145.52 | 82.0% | 689.85 | 18.0% | 4.56× |
| 32000 | 2752.56 | 75.5% | 891.50 | 24.5% | 3.09× |
| 64000 | 1573.70 | 69.3% | 697.44 | 30.7% | 2.26× |

**`h800_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3263.26 | 69.3% | 1447.83 | 30.7% | 2.25× |
| 32000 | 1741.28 | 64.0% | 981.38 | 36.0% | 1.77× |
| 64000 | 1741.28 | 58.8% | 1220.45 | 41.2% | 1.43× |

**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 581.68 | 13.9% | 3590.48 | 86.1% | 0.16× |
| 32000 | 388.41 | 11.2% | 3092.94 | 88.8% | 0.13× |
| 64000 | 774.95 | 9.1% | 7784.26 | 90.9% | 0.10× |

**`l20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3480.69 | 81.4% | 794.96 | 18.6% | 4.38× |
| 32000 | 6959.49 | 77.5% | 2022.84 | 22.5% | 3.44× |
| 64000 | 13917.10 | 73.4% | 5035.36 | 26.6% | 2.76× |

**`rtx4090_48gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3884.47 | 84.2% | 729.39 | 15.8% | 5.33× |
| 32000 | 6214.03 | 80.8% | 1480.11 | 19.2% | 4.20× |
| 64000 | 12426.18 | 77.2% | 3675.87 | 22.8% | 3.38× |

**`rtx4090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 778.40 | 84.2% | 145.96 | 15.8% | 5.33× |
| 32000 | 6214.03 | 80.8% | 1480.11 | 19.2% | 4.20× |
| 64000 | 12426.18 | 77.2% | 3675.87 | 22.8% | 3.38× |

**`rtx_pro_5000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3625.64 | 82.9% | 745.82 | 17.1% | 4.86× |
| 32000 | 3625.64 | 76.4% | 1122.84 | 23.6% | 3.23× |
| 64000 | 7249.39 | 70.0% | 3107.40 | 30.0% | 2.33× |

**`mi308x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 885.86 | 21.3% | 3274.13 | 78.7% | 0.27× |
| 32000 | 473.34 | 17.3% | 2256.03 | 82.7% | 0.21× |
| 64000 | 944.80 | 14.3% | 5677.36 | 85.7% | 0.17× |

**`rtx_pro_6000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4078.60 | 89.3% | 487.93 | 10.7% | 8.36× |
| 32000 | 3625.64 | 85.0% | 640.71 | 15.0% | 5.66× |
| 64000 | 7249.39 | 80.5% | 1754.49 | 19.5% | 4.13× |

**`vera_rubin` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 774.95 | 82.8% | 161.02 | 17.2% | 4.81× |
| 32000 | 2417.72 | 75.2% | 798.88 | 24.8% | 3.03× |
| 64000 | 1741.28 | 68.0% | 818.51 | 32.0% | 2.13× |

**`gb300` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1548.02 | 75.0% | 515.35 | 25.0% | 3.00× |
| 32000 | 1934.55 | 64.6% | 1058.17 | 35.4% | 1.83× |
| 64000 | 1161.48 | 55.8% | 918.77 | 44.2% | 1.26× |

**`gb200` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1548.02 | 69.1% | 693.67 | 30.9% | 2.23× |
| 32000 | 1741.28 | 60.2% | 1152.95 | 39.8% | 1.51× |
| 64000 | 1161.48 | 52.5% | 1052.51 | 47.5% | 1.10× |

**`h200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2321.08 | 50.7% | 2257.30 | 49.3% | 1.03× |
| 32000 | 1161.48 | 44.6% | 1442.60 | 55.4% | 0.81× |
| 64000 | 774.95 | 39.2% | 1200.93 | 60.8% | 0.65× |

**`b200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1548.02 | 67.1% | 758.36 | 32.9% | 2.04× |
| 32000 | 1741.28 | 57.9% | 1267.13 | 42.1% | 1.37× |
| 64000 | 1161.48 | 50.0% | 1160.17 | 50.0% | 1.00× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 776.83 | 20.4% | 3034.49 | 79.6% | 0.26× |
| 32000 | 776.83 | 15.6% | 4199.96 | 84.4% | 0.18× |
| 64000 | 1549.90 | 12.3% | 11063.09 | 87.7% | 0.14× |

**`ascend_950pr` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3523.98 | 80.8% | 839.67 | 19.2% | 4.20× |
| 32000 | 2819.94 | 71.9% | 1103.14 | 28.1% | 2.56× |
| 64000 | 5636.11 | 63.8% | 3191.06 | 36.2% | 1.77× |

**`h20_96gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 776.83 | 20.4% | 3034.49 | 79.6% | 0.26× |
| 32000 | 776.83 | 15.6% | 4199.96 | 84.4% | 0.18× |
| 64000 | 1549.90 | 12.3% | 11063.09 | 87.7% | 0.14× |

**`mi308x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1182.40 | 29.9% | 2767.16 | 70.1% | 0.43× |
| 32000 | 946.68 | 23.6% | 3063.60 | 76.4% | 0.31× |
| 64000 | 1889.59 | 19.0% | 8068.59 | 81.0% | 0.23× |

**`h100_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2806.13 | 61.3% | 1773.65 | 38.7% | 1.58× |
| 32000 | 1549.90 | 53.9% | 1327.75 | 46.1% | 1.17× |
| 64000 | 1549.90 | 47.3% | 1726.40 | 52.7% | 0.90× |

**`rtx4090_48gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3109.84 | 89.3% | 370.69 | 10.7% | 8.39× |
| 32000 | 12428.06 | 86.1% | 2000.04 | 13.9% | 6.21× |
| 64000 | 24852.37 | 82.7% | 5192.10 | 17.3% | 4.79× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3096.03 | 77.7% | 887.59 | 22.3% | 3.49× |
| 32000 | 1936.43 | 68.3% | 900.03 | 31.7% | 2.15× |
| 64000 | 776.83 | 60.0% | 518.67 | 40.0% | 1.50× |

**`rtx_pro_5000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3627.52 | 88.4% | 478.19 | 11.6% | 7.59× |
| 32000 | 7251.27 | 82.1% | 1583.89 | 17.9% | 4.58× |
| 64000 | 14498.78 | 75.9% | 4603.19 | 24.1% | 3.15× |

**`h200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2806.13 | 61.9% | 1728.11 | 38.1% | 1.62× |
| 32000 | 1549.90 | 54.3% | 1302.63 | 45.7% | 1.19× |
| 64000 | 1549.90 | 47.7% | 1701.28 | 52.3% | 0.91× |

**`gb300` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3096.03 | 82.3% | 664.70 | 17.7% | 4.66× |
| 32000 | 1936.43 | 71.8% | 760.72 | 28.2% | 2.55× |
| 64000 | 776.83 | 62.7% | 462.95 | 37.3% | 1.68× |

**`h800_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3699.99 | 78.1% | 1039.59 | 21.9% | 3.56× |
| 32000 | 1743.16 | 72.4% | 663.98 | 27.6% | 2.63× |
| 64000 | 3482.57 | 66.9% | 1725.57 | 33.1% | 2.02× |

**`l20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3482.57 | 87.4% | 504.16 | 12.6% | 6.91× |
| 32000 | 13918.98 | 83.6% | 2735.55 | 16.4% | 5.09× |
| 64000 | 27834.20 | 79.6% | 7119.81 | 20.4% | 3.91× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3096.03 | 80.8% | 737.14 | 19.2% | 4.20× |
| 32000 | 1936.43 | 69.6% | 844.33 | 30.4% | 2.29× |
| 64000 | 776.83 | 60.2% | 513.92 | 39.8% | 1.51× |

**`vera_rubin` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1549.90 | 88.2% | 207.70 | 11.8% | 7.46× |
| 32000 | 2902.76 | 80.9% | 684.44 | 19.1% | 4.24× |
| 64000 | 1936.43 | 74.0% | 681.85 | 26.0% | 2.84× |

**`rtx4090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1556.80 | 89.3% | 186.04 | 10.7% | 8.37× |
| 32000 | 12428.06 | 86.1% | 2000.04 | 13.9% | 6.21× |
| 64000 | 24852.37 | 82.7% | 5192.10 | 17.3% | 4.79× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3096.03 | 76.1% | 970.65 | 23.9% | 3.19× |
| 32000 | 1936.43 | 66.2% | 990.27 | 33.8% | 1.96× |
| 64000 | 776.83 | 57.6% | 572.29 | 42.4% | 1.36× |

**`rtx_pro_6000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3627.52 | 92.9% | 278.07 | 7.1% | 13.05× |
| 32000 | 7251.27 | 89.0% | 900.25 | 11.0% | 8.05× |
| 64000 | 14498.78 | 84.9% | 2588.16 | 15.1% | 5.60× |

**`mi355x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4129.78 | 87.7% | 579.54 | 12.3% | 7.13× |
| 32000 | 2361.49 | 81.5% | 537.14 | 18.5% | 4.40× |
| 64000 | 1575.58 | 75.3% | 515.51 | 24.7% | 3.06× |

**`rtx5090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3627.52 | 91.9% | 318.48 | 8.1% | 11.39× |
| 32000 | 7251.27 | 87.4% | 1046.82 | 12.6% | 6.93× |
| 64000 | 14498.78 | 82.7% | 3033.75 | 17.3% | 4.78× |

# 系统对比总览

## 硬件规格对比

| 指标 | h20_96gb | rtx5090 | ascend_950pr | b300_sxm | h100_sxm | mi355x | h800_sxm | h20 | l20 | rtx4090_48gb | rtx4090 | rtx_pro_5000 | mi308x | rtx_pro_6000 | vera_rubin | gb300 | gb200 | h200_sxm | b200_sxm | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 96 GiB | 32 GiB | 128 GiB | 288 GiB | 80 GiB | 288 GiB | 80 GiB | 141 GiB | 48 GiB | 48 GiB | 24 GiB | 72 GiB | 192 GiB | 96 GiB | 288 GiB | 278 GiB | 185 GiB | 141 GiB | 180 GiB | rtx5090=0.33×, ascend_950pr=1.33×, b300_sxm=3.00×, h100_sxm=0.83×, mi355x=3.00×, h800_sxm=0.83×, h20=1.47×, l20=0.50×, rtx4090_48gb=0.50×, rtx4090=0.25×, rtx_pro_5000=0.75×, mi308x=2.00×, rtx_pro_6000=1.00×, vera_rubin=3.00×, gb300=2.89×, gb200=1.93×, h200_sxm=1.47×, b200_sxm=1.88× |
| HBM 带宽 | 4.1 TB/s | 1.8 TB/s | 1.6 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 3.4 TB/s | 4.1 TB/s | 0.9 TB/s | 1.0 TB/s | 1.0 TB/s | 1.3 TB/s | 5.3 TB/s | 1.6 TB/s | 22.0 TB/s | 8.0 TB/s | 8.0 TB/s | 4.8 TB/s | 8.0 TB/s | rtx5090=0.44×, ascend_950pr=0.39×, b300_sxm=1.95×, h100_sxm=0.82×, mi355x=1.95×, h800_sxm=0.82×, h20=1.00×, l20=0.21×, rtx4090_48gb=0.25×, rtx4090=0.25×, rtx_pro_5000=0.33×, mi308x=1.29×, rtx_pro_6000=0.39×, vera_rubin=5.37×, gb300=1.95×, gb200=1.95×, h200_sxm=1.17×, b200_sxm=1.95× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 419 TFLOPS | 425 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 2517 TFLOPS | 989 TFLOPS | 148 TFLOPS | 239 TFLOPS | 330 TFLOPS | 330 TFLOPS | 274 TFLOPS | 203 TFLOPS | 468 TFLOPS | 8750 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 2250 TFLOPS | rtx5090=2.83×, ascend_950pr=2.87×, b300_sxm=15.20×, h100_sxm=6.68×, mi355x=17.00×, h800_sxm=6.68×, h20=1.00×, l20=1.61×, rtx4090_48gb=2.23×, rtx4090=2.23×, rtx_pro_5000=1.85×, mi308x=1.37×, rtx_pro_6000=3.16×, vera_rubin=59.12×, gb300=16.89×, gb200=16.89×, h200_sxm=6.68×, b200_sxm=15.20× |
| FP8 TFLOPS | 296 TFLOPS | 838 TFLOPS | 800 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 5033 TFLOPS | 1979 TFLOPS | 296 TFLOPS | 478 TFLOPS | 661 TFLOPS | 661 TFLOPS | 549 TFLOPS | 406 TFLOPS | 1000 TFLOPS | 17500 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | rtx5090=2.83×, ascend_950pr=2.70×, b300_sxm=15.20×, h100_sxm=6.68×, mi355x=17.00×, h800_sxm=6.69×, h20=1.00×, l20=1.61×, rtx4090_48gb=2.23×, rtx4090=2.23×, rtx_pro_5000=1.85×, mi308x=1.37×, rtx_pro_6000=3.38×, vera_rubin=59.12×, gb300=16.89×, gb200=16.89×, h200_sxm=6.68×, b200_sxm=15.20× |
| FP4 TFLOPS | — | 1678 TFLOPS | 1600 TFLOPS | 13125 TFLOPS | — | 10066 TFLOPS | — | — | — | — | — | 1098 TFLOPS | — | 2000 TFLOPS | 50000 TFLOPS | 15000 TFLOPS | 10000 TFLOPS | — | 9000 TFLOPS | rtx5090=—, ascend_950pr=—, b300_sxm=—, h100_sxm=—, mi355x=—, h800_sxm=—, h20=—, l20=—, rtx4090_48gb=—, rtx4090=—, rtx_pro_5000=—, mi308x=—, rtx_pro_6000=—, vera_rubin=—, gb300=—, gb200=—, h200_sxm=—, b200_sxm=— |
| TDP | 500 W | 575 W | 600 W | 1400 W | 700 W | 750 W | 700 W | 400 W | 275 W | 450 W | 450 W | 250 W | 650 W | 600 W | 1600 W | 1400 W | 1200 W | 700 W | 1000 W | rtx5090=1.15×, ascend_950pr=1.20×, b300_sxm=2.80×, h100_sxm=1.40×, mi355x=1.50×, h800_sxm=1.40×, h20=0.80×, l20=0.55×, rtx4090_48gb=0.90×, rtx4090=0.90×, rtx_pro_5000=0.50×, mi308x=1.30×, rtx_pro_6000=1.20×, vera_rubin=3.20×, gb300=2.80×, gb200=2.40×, h200_sxm=1.40×, b200_sxm=2.00× |
| SM 架构版本 | 90 | 100 | 0 | 103 | 90 | 0 | 90 | 90 | 89 | 89 | 89 | 100 | 0 | 100 | 110 | 103 | 100 | 90 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 4 | 4 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 48 GB/s | 150 GB/s | 900 GB/s | 450 GB/s | 538 GB/s | 200 GB/s | 450 GB/s | 25 GB/s | 28 GB/s | 28 GB/s | 48 GB/s | 448 GB/s | 48 GB/s | 1800 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | rtx5090=0.11×, ascend_950pr=0.33×, b300_sxm=2.00×, h100_sxm=1.00×, mi355x=1.19×, h800_sxm=0.44×, h20=1.00×, l20=0.06×, rtx4090_48gb=0.06×, rtx4090=0.06×, rtx_pro_5000=0.11×, mi308x=1.00×, rtx_pro_6000=0.11×, vera_rubin=4.00×, gb300=2.00×, gb200=2.00×, h200_sxm=1.00×, b200_sxm=2.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 100 GB/s | rtx5090=1.00×, ascend_950pr=1.00×, b300_sxm=2.00×, h100_sxm=1.00×, mi355x=1.00×, h800_sxm=1.00×, h20=1.00×, l20=1.00×, rtx4090_48gb=1.00×, rtx4090=1.00×, rtx_pro_5000=1.00×, mi308x=1.00×, rtx_pro_6000=1.00×, vera_rubin=36.00×, gb300=18.00×, gb200=18.00×, h200_sxm=1.00×, b200_sxm=2.00× |
| 互联拓扑 | nvswitch | pcie | fullmesh | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | pcie | pcie | pcie | pcie | fullmesh | pcie | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | rtx5090=1.00×, ascend_950pr=1.00×, b300_sxm=2.00×, h100_sxm=1.00×, mi355x=1.00×, h800_sxm=1.00×, h20=1.00×, l20=0.50×, rtx4090_48gb=0.50×, rtx4090=0.50×, rtx_pro_5000=1.00×, mi308x=1.00×, rtx_pro_6000=1.00×, vera_rubin=2.00×, gb300=1.00×, gb200=1.00×, h200_sxm=1.00×, b200_sxm=2.00× |

## 端到端对比

| 指标 | h20_96gb | rtx5090 | ascend_950pr | b300_sxm | h100_sxm | mi355x | h800_sxm | h20 | l20 | rtx4090_48gb | rtx4090 | rtx_pro_5000 | mi308x | rtx_pro_6000 | vera_rubin | gb300 | gb200 | h200_sxm | b200_sxm | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **12** | **6** | **19** | **64** | **31** | **64** | **30** | **12** | **4** | **5** | **1** | **8** | **15** | **9** | **64** | **64** | **64** | **48** | **64** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 96 | 48 | 76 | 512 | 248 | 512 | 240 | 96 | 32 | 40 | 8 | 64 | 120 | 72 | 4096 | 4096 | 4096 | 384 | 512 | — |
| TTFT | 4771.556 ms | 3197.369 ms | 4943.009 ms | 2329.847 ms | 3228.200 ms | 4023.373 ms | 4935.222 ms | 4771.556 ms | 4399.384 ms | 4725.710 ms | 946.733 ms | 4586.904 ms | 4706.232 ms | 4699.609 ms | 990.039 ms | 2252.616 ms | 2430.929 ms | 4937.171 ms | 2516.651 ms | rtx5090=0.67×, ascend_950pr=1.04×, b300_sxm=0.49×, h100_sxm=0.68×, mi355x=0.84×, h800_sxm=1.03×, h20=1.00×, l20=0.92×, rtx4090_48gb=0.99×, rtx4090=0.20×, rtx_pro_5000=0.96×, mi308x=0.99×, rtx_pro_6000=0.98×, vera_rubin=0.21×, gb300=0.47×, gb200=0.51×, h200_sxm=1.03×, b200_sxm=0.53×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | rtx5090=—, ascend_950pr=—, b300_sxm=—, h100_sxm=—, mi355x=—, h800_sxm=—, h20=—, l20=—, rtx4090_48gb=—, rtx4090=—, rtx_pro_5000=—, mi308x=—, rtx_pro_6000=—, vera_rubin=—, gb300=—, gb200=—, h200_sxm=—, b200_sxm=—  (越低越好) |
| tokens/s/gpu | 2.515 | 1.877 | 3.844 | 27.470 | 9.603 | 15.907 | 6.079 | 2.515 | 0.909 | 1.058 | 1.056 | 1.744 | 3.187 | 1.915 | 64.644 | 28.411 | 26.327 | 9.722 | 25.431 | rtx5090=0.75×, ascend_950pr=1.53×, b300_sxm=10.92×, h100_sxm=3.82×, mi355x=6.32×, h800_sxm=2.42×, h20=1.00×, l20=0.36×, rtx4090_48gb=0.42×, rtx4090=0.42×, rtx_pro_5000=0.69×, mi308x=1.27×, rtx_pro_6000=0.76×, vera_rubin=25.70×, gb300=11.30×, gb200=10.47×, h200_sxm=3.87×, b200_sxm=10.11×  (越高越好) |
| Σ sol_math(SDK 口径) | 4136.056 ms | 3047.854 ms | 4435.248 ms | 2013.763 ms | 2873.770 ms | 3728.963 ms | 4592.337 ms | 4136.056 ms | 4214.364 ms | 4547.676 ms | 911.039 ms | 4294.244 ms | 4125.072 ms | 4491.790 ms | 896.895 ms | 1956.999 ms | 2135.312 ms | 4448.677 ms | 2200.567 ms | rtx5090=0.74×, ascend_950pr=1.07×, b300_sxm=0.49×, h100_sxm=0.69×, mi355x=0.90×, h800_sxm=1.11×, h20=1.00×, l20=1.02×, rtx4090_48gb=1.10×, rtx4090=0.22×, rtx_pro_5000=1.04×, mi308x=1.00×, rtx_pro_6000=1.09×, vera_rubin=0.22×, gb300=0.47×, gb200=0.52×, h200_sxm=1.08×, b200_sxm=0.53×  (越低越好) |
| Σ sol_mem(SDK 口径) | 123.603 ms | 106.922 ms | 364.027 ms | 232.643 ms | 374.161 ms | 232.643 ms | 362.431 ms | 123.603 ms | 222.665 ms | 229.842 ms | 73.896 ms | 186.012 ms | 117.861 ms | 174.559 ms | 83.962 ms | 230.897 ms | 230.897 ms | 400.316 ms | 232.643 ms | rtx5090=0.87×, ascend_950pr=2.95×, b300_sxm=1.88×, h100_sxm=3.03×, mi355x=1.88×, h800_sxm=2.93×, h20=1.00×, l20=1.80×, rtx4090_48gb=1.86×, rtx4090=0.60×, rtx_pro_5000=1.50×, mi308x=0.95×, rtx_pro_6000=1.41×, vera_rubin=0.68×, gb300=1.87×, gb200=1.87×, h200_sxm=3.24×, b200_sxm=1.88×  (越低越好) |
| MFU | 99.13 % | 98.59 % | 96.59 % | 95.01 % | 95.90 % | 97.23 % | 97.48 % | 99.13 % | 98.57 % | 98.57 % | 98.56 % | 98.23 % | 99.16 % | 98.36 % | 95.83 % | 94.84 % | 95.25 % | 97.17 % | 95.41 % | rtx5090=0.99×, ascend_950pr=0.97×, b300_sxm=0.96×, h100_sxm=0.97×, mi355x=0.98×, h800_sxm=0.98×, h20=1.00×, l20=0.99×, rtx4090_48gb=0.99×, rtx4090=0.99×, rtx_pro_5000=0.99×, mi308x=1.00×, rtx_pro_6000=0.99×, vera_rubin=0.97×, gb300=0.96×, gb200=0.96×, h200_sxm=0.98×, b200_sxm=0.96×  (越高越好) |
| MBU | 2.96 % | 3.46 % | 7.93 % | 10.98 % | 12.49 % | 6.07 % | 7.69 % | 2.96 % | 5.21 % | 4.98 % | 7.99 % | 4.26 % | 2.83 % | 3.82 % | 8.97 % | 11.19 % | 10.30 % | 8.74 % | 10.09 % | rtx5090=1.17×, ascend_950pr=2.68×, b300_sxm=3.70×, h100_sxm=4.21×, mi355x=2.05×, h800_sxm=2.60×, h20=1.00×, l20=1.76×, rtx4090_48gb=1.68×, rtx4090=2.70×, rtx_pro_5000=1.44×, mi308x=0.96×, rtx_pro_6000=1.29×, vera_rubin=3.03×, gb300=3.78×, gb200=3.48×, h200_sxm=2.95×, b200_sxm=3.40×  (越高越好) |
| 显存合计 / 容量 | 66.0 / 96 GiB (✅) | 37.8 / 32 GiB (✅) | 82.9 / 128 GiB (✅) | 172.6 / 288 GiB (✅) | 110.2 / 80 GiB (✅) | 172.6 / 288 GiB (✅) | 107.9 / 80 GiB (✅) | 66.0 / 141 GiB (✅) | 47.4 / 48 GiB (✅) | 49.8 / 48 GiB (✅) | 40.5 / 24 GiB (❌ OOM) | 42.4 / 72 GiB (✅) | 73.0 / 192 GiB (✅) | 44.7 / 96 GiB (✅) | 159.6 / 288 GiB (✅) | 159.6 / 278 GiB (✅) | 159.6 / 185 GiB (✅) | 149.7 / 141 GiB (✅) | 172.6 / 180 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20_96gb | rtx5090 | ascend_950pr | b300_sxm | h100_sxm | mi355x | h800_sxm | h20 | l20 | rtx4090_48gb | rtx4090 | rtx_pro_5000 | mi308x | rtx_pro_6000 | vera_rubin | gb300 | gb200 | h200_sxm | b200_sxm |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=12  TPOT=4771.56ms  tok/s/gpu=80476.0 | — | max_bs=6  TPOT=3197.37ms  tok/s/gpu=60048.0 | max_bs=19  TPOT=4943.01ms  tok/s/gpu=61500.0 | — | max_bs=64  TPOT=2329.85ms  tok/s/gpu=879028.0 | max_bs=31  TPOT=3228.20ms  tok/s/gpu=307292.0 | — | max_bs=64  TPOT=4023.37ms  tok/s/gpu=509024.0 | max_bs=30  TPOT=4935.22ms  tok/s/gpu=194520.0 | max_bs=12  TPOT=4771.56ms  tok/s/gpu=80476.0 | max_bs=4  TPOT=4399.38ms  tok/s/gpu=29096.0 | max_bs=5  TPOT=4725.71ms  tok/s/gpu=33856.0 | — | max_bs=8  TPOT=4586.90ms  tok/s/gpu=55812.0 | max_bs=15  TPOT=4706.23ms  tok/s/gpu=101992.0 | max_bs=9  TPOT=4699.61ms  tok/s/gpu=61280.0 | max_bs=64  TPOT=990.04ms  tok/s/gpu=16548848.0 | — | max_bs=64  TPOT=2252.62ms  tok/s/gpu=7273320.0 | max_bs=64  TPOT=2430.93ms  tok/s/gpu=6739808.0 | max_bs=48  TPOT=4937.17ms  tok/s/gpu=311108.0 | max_bs=64  TPOT=2516.65ms  tok/s/gpu=813780.0 |

## 大类耗时对比

| 算子大类 | h20_96gb | rtx5090 | ascend_950pr | b300_sxm | h100_sxm | mi355x | h800_sxm | h20 | l20 | rtx4090_48gb | rtx4090 | rtx_pro_5000 | mi308x | rtx_pro_6000 | vera_rubin | gb300 | gb200 | h200_sxm | b200_sxm | 差值(vs h20_96gb) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 581.681 ms | 2719.696 ms | 3346.088 ms | 1548.016 ms | 1499.699 ms | 3145.518 ms | 3263.260 ms | 581.681 ms | 3480.685 ms | 3884.475 ms | 778.399 ms | 3625.635 ms | 885.864 ms | 4078.605 ms | 774.948 ms | 1548.016 ms | 1548.016 ms | 2321.083 ms | 1548.016 ms | +2138.016 ms | 4.68× |
| MoE 计算 | 2301.653 ms | 203.006 ms | 674.192 ms | 276.841 ms | 889.786 ms | 360.972 ms | 860.648 ms | 2301.653 ms | 475.097 ms | 429.456 ms | 85.891 ms | 413.655 ms | 2097.565 ms | 255.483 ms | 72.671 ms | 242.236 ms | 363.354 ms | 1377.733 ms | 403.727 ms | -2098.646 ms | 0.09× |
| GEMM | 1102.875 ms | 101.213 ms | 337.290 ms | 143.449 ms | 434.903 ms | 183.177 ms | 420.670 ms | 1102.875 ms | 231.818 ms | 210.775 ms | 42.233 ms | 204.864 ms | 1005.083 ms | 129.657 ms | 38.942 ms | 127.107 ms | 184.302 ms | 666.499 ms | 203.367 ms | -1001.662 ms | 0.09× |
| Attention | 149.847 ms | 26.465 ms | 87.786 ms | 52.569 ms | 57.929 ms | 47.002 ms | 56.032 ms | 149.847 ms | 30.932 ms | 27.960 ms | 5.593 ms | 53.862 ms | 136.560 ms | 33.266 ms | 13.518 ms | 47.312 ms | 47.312 ms | 89.696 ms | 52.569 ms | -123.382 ms | 0.18× |
| Elementwise / Norm | 36.109 ms | 41.124 ms | 146.504 ms | 98.697 ms | 114.165 ms | 98.697 ms | 110.482 ms | 36.109 ms | 57.116 ms | 61.196 ms | 12.239 ms | 73.435 ms | 34.916 ms | 69.527 ms | 35.890 ms | 98.697 ms | 98.697 ms | 123.372 ms | 98.697 ms | +5.015 ms | 1.14× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`rtx5090` 单卡吞吐(tokens/s/gpu)= **1.9**,`h20_96gb` = **2.5**,后者高 **1.34×**。问:为什么 `rtx5090` 吞吐更低?

### 第一步:`rtx5090` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `rtx5090` 的 TTFT?

| 算子大类 | `rtx5090` ms(占比) | `h20_96gb` ms(占比) |
|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2719.696  (88.0%) | 581.681  (13.9%) |
| MoE 计算 | 203.006  (6.6%) | 2301.653  (55.2%) |
| GEMM | 101.213  (3.3%) | 1102.875  (26.4%) |
| Elementwise / Norm | 41.124  (1.3%) | 36.109  (0.9%) |

### 第三步:根因 —— 哪个硬件轴让 `rtx5090` 受限?

- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`rtx5090` 耗 **2719.70 ms**,占 88%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `rtx5090` 此轴 = 2.960e+14,`h20_96gb` = 8.380e+14(差 **2.83×**)。  若 `rtx5090` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 960.66 ms(省 1759.04 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`rtx5090` 耗 **203.01 ms**,占 7%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `rtx5090` 此轴 = 2.960e+14,`h20_96gb` = 8.380e+14(差 **2.83×**)。  若 `rtx5090` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 71.71 ms(省 131.30 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**12**

### 在 max_bs=12 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4771.556 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **80476.0** |
| prefill tokens/s(单 prefill worker) | 80476.0 |
| seq/s(请求速率) | 20.119 |
| seq/s/gpu | 2.5150 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.515 |

### 在 max_bs=12 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 4.30 |
| 激活 activations | 23.58 |
| NCCL / 其他       | 4.20 |
| **合计**          | **66.02** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=12 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=12
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 500 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4771.556 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4136.056 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 123.603 ms |
| MFU(Σ sol_math / 每步实测) | 99.13% |
| MBU(Σ sol_mem / 每步实测)  | 2.96% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 4.30 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **66.02** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2301.653 | 55.2% | 1 |
| GEMM | 1102.875 | 26.4% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 581.681 | 13.9% | 1 |
| Attention | 149.847 | 3.6% | 5 |
| Elementwise / Norm | 36.109 | 0.9% | 3 |
| **合计** | **4172.165** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3197.369 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **60048.0** |
| prefill tokens/s(单 prefill worker) | 60048.0 |
| seq/s(请求速率) | 15.012 |
| seq/s/gpu | 1.8770 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.877 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 2.15 |
| 激活 activations | 11.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **37.78** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=6
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 32 GiB |
| HBM 带宽 | 1.8 TB/s |
| BF16/FP16 TFLOPS | 419 TFLOPS |
| FP8 TFLOPS | 838 TFLOPS |
| FP4 TFLOPS | 1678 TFLOPS |
| TDP | 575 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 3197.369 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3047.854 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 106.922 ms |
| MFU(Σ sol_math / 每步实测) | 98.59% |
| MBU(Σ sol_mem / 每步实测)  | 3.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 2.15 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **37.78** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2719.696 | 88.0% | 1 |
| MoE 计算 | 203.006 | 6.6% | 1 |
| GEMM | 101.213 | 3.3% | 3 |
| Elementwise / Norm | 41.124 | 1.3% | 3 |
| Attention | 26.465 | 0.9% | 5 |
| **合计** | **3091.505** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `tc_flops_fp8` | `838,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `48,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**19**

### 在 max_bs=19 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4943.009 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **61500.0** |
| prefill tokens/s(单 prefill worker) | 61500.0 |
| seq/s(请求速率) | 15.375 |
| seq/s/gpu | 3.8440 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.844 |

### 在 max_bs=19 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.50 |
| KV cache         | 6.81 |
| 激活 activations | 37.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **82.86** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=19 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=1, BS=19
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 128 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 425 TFLOPS |
| FP8 TFLOPS | 800 TFLOPS |
| FP4 TFLOPS | 1600 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 150 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4943.009 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4435.248 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 364.027 ms |
| MFU(Σ sol_math / 每步实测) | 96.59% |
| MBU(Σ sol_mem / 每步实测)  | 7.93% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.50 |
| KV cache          | 6.81 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **82.86** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3346.088 | 72.9% | 1 |
| MoE 计算 | 674.192 | 14.7% | 1 |
| GEMM | 337.290 | 7.3% | 3 |
| Elementwise / Norm | 146.504 | 3.2% | 3 |
| Attention | 87.786 | 1.9% | 5 |
| **合计** | **4591.861** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `tc_flops_fp8` | `800,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |
| `interconnect_topology` | `fullmesh` |
| `alltoall_bw_intra_Bps` | `150000.00M` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.7` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `4` |
| `domain_size` | `4` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2329.847 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **879028.0** |
| prefill tokens/s(单 prefill worker) | 879028.0 |
| seq/s(请求速率) | 219.757 |
| seq/s/gpu | 27.4700 |
| tokens/s/gpu(SDK 口径,仅首 token) | 27.470 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 22.95 |
| 激活 activations | 125.78 |
| NCCL / 其他       | 4.20 |
| **合计**          | **172.57** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=64
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 13125 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 2329.847 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 27.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2013.763 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 232.643 ms |
| MFU(Σ sol_math / 每步实测) | 95.01% |
| MBU(Σ sol_mem / 每步实测)  | 10.98% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 22.95 |
| 激活 activations  | 125.78 |
| NCCL / 其他        | 4.20 |
| **合计**           | **172.57** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1548.016 | 73.0% | 1 |
| MoE 计算 | 276.841 | 13.1% | 1 |
| GEMM | 143.449 | 6.8% | 3 |
| Elementwise / Norm | 98.697 | 4.7% | 3 |
| Attention | 52.569 | 2.5% | 5 |
| **合计** | **2119.572** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `tc_flops_fp8` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `100000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**31**

### 在 max_bs=31 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3228.200 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **307292.0** |
| prefill tokens/s(单 prefill worker) | 307292.0 |
| seq/s(请求速率) | 76.823 |
| seq/s/gpu | 9.6030 |
| tokens/s/gpu(SDK 口径,仅首 token) | 9.603 |

### 在 max_bs=31 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 11.12 |
| 激活 activations | 60.93 |
| NCCL / 其他       | 4.20 |
| **合计**          | **110.17** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=31 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=31
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 3228.200 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 9.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2873.770 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 374.161 ms |
| MFU(Σ sol_math / 每步实测) | 95.90% |
| MBU(Σ sol_mem / 每步实测)  | 12.49% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 11.12 |
| 激活 activations  | 60.93 |
| NCCL / 其他        | 4.20 |
| **合计**           | **110.17** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1499.699 | 50.0% | 1 |
| MoE 计算 | 889.786 | 29.7% | 1 |
| GEMM | 434.903 | 14.5% | 3 |
| Elementwise / Norm | 114.165 | 3.8% | 3 |
| Attention | 57.929 | 1.9% | 5 |
| **合计** | **2996.482** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4023.373 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **509024.0** |
| prefill tokens/s(单 prefill worker) | 509024.0 |
| seq/s(请求速率) | 127.256 |
| seq/s/gpu | 15.9070 |
| tokens/s/gpu(SDK 口径,仅首 token) | 15.907 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 22.95 |
| 激活 activations | 125.78 |
| NCCL / 其他       | 4.20 |
| **合计**          | **172.57** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=64
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2517 TFLOPS |
| FP8 TFLOPS | 5033 TFLOPS |
| FP4 TFLOPS | 10066 TFLOPS |
| TDP | 750 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 538 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4023.373 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 15.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3728.963 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 232.643 ms |
| MFU(Σ sol_math / 每步实测) | 97.23% |
| MBU(Σ sol_mem / 每步实测)  | 6.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 22.95 |
| 激活 activations  | 125.78 |
| NCCL / 其他        | 4.20 |
| **合计**           | **172.57** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3145.518 | 82.0% | 1 |
| MoE 计算 | 360.972 | 9.4% | 1 |
| GEMM | 183.177 | 4.8% | 3 |
| Elementwise / Norm | 98.697 | 2.6% | 3 |
| Attention | 47.002 | 1.2% | 5 |
| **合计** | **3835.365** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `tc_flops_fp8` | `5,033,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `interconnect_topology` | `fullmesh` |
| `alltoall_bw_intra_Bps` | `537500.00M` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.7` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**30**

### 在 max_bs=30 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4935.222 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **194520.0** |
| prefill tokens/s(单 prefill worker) | 194520.0 |
| seq/s(请求速率) | 48.630 |
| seq/s/gpu | 6.0790 |
| tokens/s/gpu(SDK 口径,仅首 token) | 6.079 |

### 在 max_bs=30 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 10.76 |
| 激活 activations | 58.96 |
| NCCL / 其他       | 4.20 |
| **合计**          | **107.85** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=30 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=30
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1979 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 200 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4935.222 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 6.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4592.337 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 362.431 ms |
| MFU(Σ sol_math / 每步实测) | 97.48% |
| MBU(Σ sol_mem / 每步实测)  | 7.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 10.76 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **107.85** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3263.260 | 69.3% | 1 |
| MoE 计算 | 860.648 | 18.3% | 1 |
| GEMM | 420.670 | 8.9% | 3 |
| Elementwise / Norm | 110.482 | 2.3% | 3 |
| Attention | 56.032 | 1.2% | 5 |
| **合计** | **4711.092** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `200,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**12**

### 在 max_bs=12 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4771.556 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **80476.0** |
| prefill tokens/s(单 prefill worker) | 80476.0 |
| seq/s(请求速率) | 20.119 |
| seq/s/gpu | 2.5150 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.515 |

### 在 max_bs=12 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 4.30 |
| 激活 activations | 23.58 |
| NCCL / 其他       | 4.20 |
| **合计**          | **66.02** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=12 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=12
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 400 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4771.556 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4136.056 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 123.603 ms |
| MFU(Σ sol_math / 每步实测) | 99.13% |
| MBU(Σ sol_mem / 每步实测)  | 2.96% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 4.30 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **66.02** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2301.653 | 55.2% | 1 |
| GEMM | 1102.875 | 26.4% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 581.681 | 13.9% | 1 |
| Attention | 149.847 | 3.6% | 5 |
| Elementwise / Norm | 36.109 | 0.9% | 3 |
| **合计** | **4172.165** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4399.384 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **29096.0** |
| prefill tokens/s(单 prefill worker) | 29096.0 |
| seq/s(请求速率) | 7.274 |
| seq/s/gpu | 0.9090 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.909 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 1.43 |
| 激活 activations | 7.86 |
| NCCL / 其他       | 4.20 |
| **合计**          | **47.43** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=4
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 0.9 TB/s |
| BF16/FP16 TFLOPS | 239 TFLOPS |
| FP8 TFLOPS | 478 TFLOPS |
| TDP | 275 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 25 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4399.384 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4214.364 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 222.665 ms |
| MFU(Σ sol_math / 每步实测) | 98.57% |
| MBU(Σ sol_mem / 每步实测)  | 5.21% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 1.43 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.43** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3480.685 | 81.4% | 1 |
| MoE 计算 | 475.097 | 11.1% | 1 |
| GEMM | 231.818 | 5.4% | 3 |
| Elementwise / Norm | 57.116 | 1.3% | 3 |
| Attention | 30.932 | 0.7% | 5 |
| **合计** | **4275.649** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `25,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4725.710 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **33856.0** |
| prefill tokens/s(单 prefill worker) | 33856.0 |
| seq/s(请求速率) | 8.464 |
| seq/s/gpu | 1.0580 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.058 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 1.79 |
| 激活 activations | 9.83 |
| NCCL / 其他       | 4.20 |
| **合计**          | **49.75** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=5
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4725.710 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4547.676 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 229.842 ms |
| MFU(Σ sol_math / 每步实测) | 98.57% |
| MBU(Σ sol_mem / 每步实测)  | 4.98% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 1.79 |
| 激活 activations  | 9.83 |
| NCCL / 其他        | 4.20 |
| **合计**           | **49.75** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3884.475 | 84.2% | 1 |
| MoE 计算 | 429.456 | 9.3% | 1 |
| GEMM | 210.775 | 4.6% | 3 |
| Elementwise / Norm | 61.196 | 1.3% | 3 |
| Attention | 27.960 | 0.6% | 5 |
| **合计** | **4613.862** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `28,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 24 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 946.733 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 911.039 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 73.896 ms |
| MFU(Σ sol_math / 每步实测) | 98.56% |
| MBU(Σ sol_mem / 每步实测)  | 7.99% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 0.36 |
| 激活 activations  | 1.97 |
| NCCL / 其他        | 4.20 |
| **合计**           | **40.45** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 778.399 | 84.2% | 1 |
| MoE 计算 | 85.891 | 9.3% | 1 |
| GEMM | 42.233 | 4.6% | 3 |
| Elementwise / Norm | 12.239 | 1.3% | 3 |
| Attention | 5.593 | 0.6% | 5 |
| **合计** | **924.355** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `28,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**8**

### 在 max_bs=8 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4586.904 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **55812.0** |
| prefill tokens/s(单 prefill worker) | 55812.0 |
| seq/s(请求速率) | 13.953 |
| seq/s/gpu | 1.7440 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.744 |

### 在 max_bs=8 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 2.87 |
| 激活 activations | 15.72 |
| NCCL / 其他       | 4.20 |
| **合计**          | **42.43** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=8 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=8
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 72 GiB |
| HBM 带宽 | 1.3 TB/s |
| BF16/FP16 TFLOPS | 274 TFLOPS |
| FP8 TFLOPS | 549 TFLOPS |
| FP4 TFLOPS | 1098 TFLOPS |
| TDP | 250 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4586.904 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4294.244 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 186.012 ms |
| MFU(Σ sol_math / 每步实测) | 98.23% |
| MBU(Σ sol_mem / 每步实测)  | 4.26% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **42.43** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3625.635 | 82.9% | 1 |
| MoE 计算 | 413.655 | 9.5% | 1 |
| GEMM | 204.864 | 4.7% | 3 |
| Elementwise / Norm | 73.435 | 1.7% | 3 |
| Attention | 53.862 | 1.2% | 5 |
| **合计** | **4371.451** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `tc_flops_fp8` | `549,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `48,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**15**

### 在 max_bs=15 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4706.232 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **101992.0** |
| prefill tokens/s(单 prefill worker) | 101992.0 |
| seq/s(请求速率) | 25.498 |
| seq/s/gpu | 3.1870 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.187 |

### 在 max_bs=15 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 5.38 |
| 激活 activations | 29.48 |
| NCCL / 其他       | 4.20 |
| **合计**          | **72.99** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=15 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=15
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 192 GiB |
| HBM 带宽 | 5.3 TB/s |
| BF16/FP16 TFLOPS | 203 TFLOPS |
| FP8 TFLOPS | 406 TFLOPS |
| TDP | 650 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 448 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4706.232 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4125.072 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 117.861 ms |
| MFU(Σ sol_math / 每步实测) | 99.16% |
| MBU(Σ sol_mem / 每步实测)  | 2.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.38 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **72.99** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2097.565 | 50.4% | 1 |
| GEMM | 1005.083 | 24.2% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 885.864 | 21.3% | 1 |
| Attention | 136.560 | 3.3% | 5 |
| Elementwise / Norm | 34.916 | 0.8% | 3 |
| **合计** | **4159.989** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |
| `interconnect_topology` | `fullmesh` |
| `alltoall_bw_intra_Bps` | `448000.00M` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.7` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4699.609 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **61280.0** |
| prefill tokens/s(单 prefill worker) | 61280.0 |
| seq/s(请求速率) | 15.320 |
| seq/s/gpu | 1.9150 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.915 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 3.23 |
| 激活 activations | 17.69 |
| NCCL / 其他       | 4.20 |
| **合计**          | **44.75** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=9
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 468 TFLOPS |
| FP8 TFLOPS | 1000 TFLOPS |
| FP4 TFLOPS | 2000 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4699.609 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4491.790 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 174.559 ms |
| MFU(Σ sol_math / 每步实测) | 98.36% |
| MBU(Σ sol_mem / 每步实测)  | 3.82% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 3.23 |
| 激活 activations  | 17.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **44.75** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4078.605 | 89.3% | 1 |
| MoE 计算 | 255.483 | 5.6% | 1 |
| GEMM | 129.657 | 2.8% | 3 |
| Elementwise / Norm | 69.527 | 1.5% | 3 |
| Attention | 33.266 | 0.7% | 5 |
| **合计** | **4566.539** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `tc_flops_fp8` | `1,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `48,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 990.039 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **16548848.0** |
| prefill tokens/s(单 prefill worker) | 16548848.0 |
| seq/s(请求速率) | 4137.212 |
| seq/s/gpu | 64.6440 |
| tokens/s/gpu(SDK 口径,仅首 token) | 64.644 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 22.95 |
| 激活 activations | 125.78 |
| NCCL / 其他       | 4.20 |
| **合计**          | **159.56** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=64
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 22.0 TB/s |
| BF16/FP16 TFLOPS | 8750 TFLOPS |
| FP8 TFLOPS | 17500 TFLOPS |
| FP4 TFLOPS | 50000 TFLOPS |
| TDP | 1600 W |
| SM 架构版本 | 110 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 1800 GB/s |
| 节点间单 GPU 带宽 | 1800 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 990.039 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 64.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 896.895 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 83.962 ms |
| MFU(Σ sol_math / 每步实测) | 95.83% |
| MBU(Σ sol_mem / 每步实测)  | 8.97% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 22.95 |
| 激活 activations  | 125.78 |
| NCCL / 其他        | 4.20 |
| **合计**           | **159.56** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 774.948 | 82.8% | 1 |
| MoE 计算 | 72.671 | 7.8% | 1 |
| GEMM | 38.942 | 4.2% | 3 |
| Elementwise / Norm | 35.890 | 3.8% | 3 |
| Attention | 13.518 | 1.4% | 5 |
| **合计** | **935.968** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |
| `tc_flops_fp8` | `17,500,000,000,000,000` |
| `tc_flops_float16` | `8,750,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `1,800,000,000,000` |
| `inter_bw_Bps` | `1.800e+12` |
| `inter_rack_bw_Bps` | `200000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2252.616 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **7273320.0** |
| prefill tokens/s(单 prefill worker) | 7273320.0 |
| seq/s(请求速率) | 1818.330 |
| seq/s/gpu | 28.4110 |
| tokens/s/gpu(SDK 口径,仅首 token) | 28.411 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 22.95 |
| 激活 activations | 125.78 |
| NCCL / 其他       | 4.20 |
| **合计**          | **159.56** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=64
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 278 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 15000 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 2252.616 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 28.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1956.999 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 230.897 ms |
| MFU(Σ sol_math / 每步实测) | 94.84% |
| MBU(Σ sol_mem / 每步实测)  | 11.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 22.95 |
| 激活 activations  | 125.78 |
| NCCL / 其他        | 4.20 |
| **合计**           | **159.56** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1548.016 | 75.0% | 1 |
| MoE 计算 | 242.236 | 11.7% | 1 |
| GEMM | 127.107 | 6.2% | 3 |
| Elementwise / Norm | 98.697 | 4.8% | 3 |
| Attention | 47.312 | 2.3% | 5 |
| **合计** | **2063.368** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `tc_flops_fp8` | `5,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `900000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2430.929 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **6739808.0** |
| prefill tokens/s(单 prefill worker) | 6739808.0 |
| seq/s(请求速率) | 1684.952 |
| seq/s/gpu | 26.3270 |
| tokens/s/gpu(SDK 口径,仅首 token) | 26.327 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 22.95 |
| 激活 activations | 125.78 |
| NCCL / 其他       | 4.20 |
| **合计**          | **159.56** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=64
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 185 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 10000 TFLOPS |
| TDP | 1200 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 2430.929 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 26.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2135.312 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 230.897 ms |
| MFU(Σ sol_math / 每步实测) | 95.25% |
| MBU(Σ sol_mem / 每步实测)  | 10.30% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 22.95 |
| 激活 activations  | 125.78 |
| NCCL / 其他        | 4.20 |
| **合计**           | **159.56** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1548.016 | 69.1% | 1 |
| MoE 计算 | 363.354 | 16.2% | 1 |
| GEMM | 184.302 | 8.2% | 3 |
| Elementwise / Norm | 98.697 | 4.4% | 3 |
| Attention | 47.312 | 2.1% | 5 |
| **合计** | **2241.681** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `tc_flops_fp8` | `5,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `900000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**48**

### 在 max_bs=48 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4937.171 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **311108.0** |
| prefill tokens/s(单 prefill worker) | 311108.0 |
| seq/s(请求速率) | 77.777 |
| seq/s/gpu | 9.7220 |
| tokens/s/gpu(SDK 口径,仅首 token) | 9.722 |

### 在 max_bs=48 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 17.22 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **149.68** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=48 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=48
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.8 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4937.171 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 9.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4448.677 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 400.316 ms |
| MFU(Σ sol_math / 每步实测) | 97.17% |
| MBU(Σ sol_mem / 每步实测)  | 8.74% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 17.22 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **149.68** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2321.083 | 50.7% | 1 |
| MoE 计算 | 1377.733 | 30.1% | 1 |
| GEMM | 666.499 | 14.6% | 3 |
| Elementwise / Norm | 123.372 | 2.7% | 3 |
| Attention | 89.696 | 2.0% | 5 |
| **合计** | **4578.384** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2516.651 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **813780.0** |
| prefill tokens/s(单 prefill worker) | 813780.0 |
| seq/s(请求速率) | 203.445 |
| seq/s/gpu | 25.4310 |
| tokens/s/gpu(SDK 口径,仅首 token) | 25.431 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 22.95 |
| 激活 activations | 125.78 |
| NCCL / 其他       | 4.20 |
| **合计**          | **172.57** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=64
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 180 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 9000 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 2516.651 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 25.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2200.567 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 232.643 ms |
| MFU(Σ sol_math / 每步实测) | 95.41% |
| MBU(Σ sol_mem / 每步实测)  | 10.09% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 22.95 |
| 激活 activations  | 125.78 |
| NCCL / 其他        | 4.20 |
| **合计**           | **172.57** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1548.016 | 67.1% | 1 |
| MoE 计算 | 403.727 | 17.5% | 1 |
| GEMM | 203.367 | 8.8% | 3 |
| Elementwise / Norm | 98.697 | 4.3% | 3 |
| Attention | 52.569 | 2.3% | 5 |
| **合计** | **2306.375** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `tc_flops_fp8` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `100000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | gb200 | h20_96gb | b300_sxm | gb300 | h20 | h100_sxm | b200_sxm | ascend_950pr | h200_sxm | vera_rubin | mi355x | rtx_pro_5000 | h800_sxm | rtx4090_48gb | rtx_pro_6000 | rtx5090 | l20 | mi308x | rtx4090 | 对比(vs gb200) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 185 GiB | 96 GiB | 288 GiB | 278 GiB | 141 GiB | 80 GiB | 180 GiB | 128 GiB | 141 GiB | 288 GiB | 288 GiB | 72 GiB | 80 GiB | 48 GiB | 96 GiB | 32 GiB | 48 GiB | 192 GiB | 24 GiB | h20_96gb=0.52×, b300_sxm=1.56×, gb300=1.50×, h20=0.76×, h100_sxm=0.43×, b200_sxm=0.97×, ascend_950pr=0.69×, h200_sxm=0.76×, vera_rubin=1.56×, mi355x=1.56×, rtx_pro_5000=0.39×, h800_sxm=0.43×, rtx4090_48gb=0.26×, rtx_pro_6000=0.52×, rtx5090=0.17×, l20=0.26×, mi308x=1.04×, rtx4090=0.13× |
| HBM 带宽 | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 4.1 TB/s | 3.4 TB/s | 8.0 TB/s | 1.6 TB/s | 4.8 TB/s | 22.0 TB/s | 8.0 TB/s | 1.3 TB/s | 3.4 TB/s | 1.0 TB/s | 1.6 TB/s | 1.8 TB/s | 0.9 TB/s | 5.3 TB/s | 1.0 TB/s | h20_96gb=0.51×, b300_sxm=1.00×, gb300=1.00×, h20=0.51×, h100_sxm=0.42×, b200_sxm=1.00×, ascend_950pr=0.20×, h200_sxm=0.60×, vera_rubin=2.75×, mi355x=1.00×, rtx_pro_5000=0.17×, h800_sxm=0.42×, rtx4090_48gb=0.13×, rtx_pro_6000=0.20×, rtx5090=0.23×, l20=0.11×, mi308x=0.66×, rtx4090=0.13× |
| BF16/FP16 TFLOPS | 2500 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 148 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 425 TFLOPS | 989 TFLOPS | 8750 TFLOPS | 2517 TFLOPS | 274 TFLOPS | 989 TFLOPS | 330 TFLOPS | 468 TFLOPS | 419 TFLOPS | 239 TFLOPS | 203 TFLOPS | 330 TFLOPS | h20_96gb=0.06×, b300_sxm=0.90×, gb300=1.00×, h20=0.06×, h100_sxm=0.40×, b200_sxm=0.90×, ascend_950pr=0.17×, h200_sxm=0.40×, vera_rubin=3.50×, mi355x=1.01×, rtx_pro_5000=0.11×, h800_sxm=0.40×, rtx4090_48gb=0.13×, rtx_pro_6000=0.19×, rtx5090=0.17×, l20=0.10×, mi308x=0.08×, rtx4090=0.13× |
| FP8 TFLOPS | 5000 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 800 TFLOPS | 1978 TFLOPS | 17500 TFLOPS | 5033 TFLOPS | 549 TFLOPS | 1979 TFLOPS | 661 TFLOPS | 1000 TFLOPS | 838 TFLOPS | 478 TFLOPS | 406 TFLOPS | 661 TFLOPS | h20_96gb=0.06×, b300_sxm=0.90×, gb300=1.00×, h20=0.06×, h100_sxm=0.40×, b200_sxm=0.90×, ascend_950pr=0.16×, h200_sxm=0.40×, vera_rubin=3.50×, mi355x=1.01×, rtx_pro_5000=0.11×, h800_sxm=0.40×, rtx4090_48gb=0.13×, rtx_pro_6000=0.20×, rtx5090=0.17×, l20=0.10×, mi308x=0.08×, rtx4090=0.13× |
| FP4 TFLOPS | 10000 TFLOPS | — | 13125 TFLOPS | 15000 TFLOPS | — | — | 9000 TFLOPS | 1600 TFLOPS | — | 50000 TFLOPS | 10066 TFLOPS | 1098 TFLOPS | — | — | 2000 TFLOPS | 1678 TFLOPS | — | — | — | h20_96gb=—, b300_sxm=1.31×, gb300=1.50×, h20=—, h100_sxm=—, b200_sxm=0.90×, ascend_950pr=0.16×, h200_sxm=—, vera_rubin=5.00×, mi355x=1.01×, rtx_pro_5000=0.11×, h800_sxm=—, rtx4090_48gb=—, rtx_pro_6000=0.20×, rtx5090=0.17×, l20=—, mi308x=—, rtx4090=— |
| TDP | 1200 W | 500 W | 1400 W | 1400 W | 400 W | 700 W | 1000 W | 600 W | 700 W | 1600 W | 750 W | 250 W | 700 W | 450 W | 600 W | 575 W | 275 W | 650 W | 450 W | h20_96gb=0.42×, b300_sxm=1.17×, gb300=1.17×, h20=0.33×, h100_sxm=0.58×, b200_sxm=0.83×, ascend_950pr=0.50×, h200_sxm=0.58×, vera_rubin=1.33×, mi355x=0.62×, rtx_pro_5000=0.21×, h800_sxm=0.58×, rtx4090_48gb=0.38×, rtx_pro_6000=0.50×, rtx5090=0.48×, l20=0.23×, mi308x=0.54×, rtx4090=0.38× |
| SM 架构版本 | 100 | 90 | 103 | 103 | 90 | 90 | 100 | 0 | 90 | 110 | 0 | 100 | 90 | 89 | 100 | 100 | 89 | 0 | 89 | — |
| 每节点 GPU 数 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 4 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 450 GB/s | 900 GB/s | 150 GB/s | 450 GB/s | 1800 GB/s | 538 GB/s | 48 GB/s | 200 GB/s | 28 GB/s | 48 GB/s | 48 GB/s | 25 GB/s | 448 GB/s | 28 GB/s | h20_96gb=0.50×, b300_sxm=1.00×, gb300=1.00×, h20=0.50×, h100_sxm=0.50×, b200_sxm=1.00×, ascend_950pr=0.17×, h200_sxm=0.50×, vera_rubin=2.00×, mi355x=0.60×, rtx_pro_5000=0.05×, h800_sxm=0.22×, rtx4090_48gb=0.03×, rtx_pro_6000=0.05×, rtx5090=0.05×, l20=0.03×, mi308x=0.50×, rtx4090=0.03× |
| 节点间单 GPU 带宽 | 900 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | h20_96gb=0.06×, b300_sxm=0.11×, gb300=1.00×, h20=0.06×, h100_sxm=0.06×, b200_sxm=0.11×, ascend_950pr=0.06×, h200_sxm=0.06×, vera_rubin=2.00×, mi355x=0.06×, rtx_pro_5000=0.06×, h800_sxm=0.06×, rtx4090_48gb=0.06×, rtx_pro_6000=0.06×, rtx5090=0.06×, l20=0.06×, mi308x=0.06×, rtx4090=0.06× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | fullmesh | pcie | nvswitch | pcie | pcie | pcie | pcie | fullmesh | pcie | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | h20_96gb=1.00×, b300_sxm=2.00×, gb300=1.00×, h20=1.00×, h100_sxm=1.00×, b200_sxm=2.00×, ascend_950pr=1.00×, h200_sxm=1.00×, vera_rubin=2.00×, mi355x=1.00×, rtx_pro_5000=1.00×, h800_sxm=1.00×, rtx4090_48gb=0.50×, rtx_pro_6000=1.00×, rtx5090=1.00×, l20=0.50×, mi308x=1.00×, rtx4090=0.50× |

## 端到端对比

| 指标 | gb200 | h20_96gb | b300_sxm | gb300 | h20 | h100_sxm | b200_sxm | ascend_950pr | h200_sxm | vera_rubin | mi355x | rtx_pro_5000 | h800_sxm | rtx4090_48gb | rtx_pro_6000 | rtx5090 | l20 | mi308x | rtx4090 | 对比(vs gb200) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **9** | **1** | **9** | **10** | **1** | **3** | **9** | **1** | **3** | **25** | **7** | **1** | **2** | **1** | **1** | **1** | **1** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 576 | 8 | 72 | 640 | 8 | 24 | 72 | 4 | 24 | 1600 | 56 | 8 | 16 | 8 | 8 | 8 | 8 | 8 | 8 | — |
| TTFT | 4597.459 ms | 6678.099 ms | 4690.731 ms | 4885.186 ms | 6678.099 ms | 4069.367 ms | 4900.885 ms | 3376.076 ms | 4039.220 ms | 4568.358 ms | 4960.110 ms | 6472.049 ms | 3678.938 ms | 9125.668 ms | 5212.592 ms | 5497.529 ms | 10961.916 ms | 5059.993 ms | 9125.668 ms | h20_96gb=1.45×, b300_sxm=1.02×, gb300=1.06×, h20=1.45×, h100_sxm=0.89×, b200_sxm=1.07×, ascend_950pr=0.73×, h200_sxm=0.88×, vera_rubin=0.99×, mi355x=1.08×, rtx_pro_5000=1.41×, h800_sxm=0.80×, rtx4090_48gb=1.98×, rtx_pro_6000=1.13×, rtx5090=1.20×, l20=2.38×, mi308x=1.10×, rtx4090=1.98×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20_96gb=—, b300_sxm=—, gb300=—, h20=—, h100_sxm=—, b200_sxm=—, ascend_950pr=—, h200_sxm=—, vera_rubin=—, mi355x=—, rtx_pro_5000=—, h800_sxm=—, rtx4090_48gb=—, rtx_pro_6000=—, rtx5090=—, l20=—, mi308x=—, rtx4090=—  (越低越好) |
| tokens/s/gpu | 1.958 | 0.150 | 1.919 | 2.047 | 0.150 | 0.737 | 1.836 | 0.296 | 0.743 | 5.472 | 1.411 | 0.155 | 0.544 | 0.110 | 0.192 | 0.182 | 0.091 | 0.198 | 0.110 | h20_96gb=0.08×, b300_sxm=0.98×, gb300=1.05×, h20=0.08×, h100_sxm=0.38×, b200_sxm=0.94×, ascend_950pr=0.15×, h200_sxm=0.38×, vera_rubin=2.79×, mi355x=0.72×, rtx_pro_5000=0.08×, h800_sxm=0.28×, rtx4090_48gb=0.06×, rtx_pro_6000=0.10×, rtx5090=0.09×, l20=0.05×, mi308x=0.10×, rtx4090=0.06×  (越高越好) |
| Σ sol_math(SDK 口径) | 2774.571 ms | 3457.284 ms | 2679.227 ms | 2859.757 ms | 3457.284 ms | 2539.215 ms | 2889.381 ms | 2127.297 ms | 2539.215 ms | 3094.500 ms | 3550.962 ms | 4671.273 ms | 2659.309 ms | 7588.299 ms | 4199.900 ms | 4310.183 ms | 8859.878 ms | 2710.741 ms | 7588.299 ms | h20_96gb=1.25×, b300_sxm=0.97×, gb300=1.03×, h20=1.25×, h100_sxm=0.92×, b200_sxm=1.04×, ascend_950pr=0.77×, h200_sxm=0.92×, vera_rubin=1.12×, mi355x=1.28×, rtx_pro_5000=1.68×, h800_sxm=0.96×, rtx4090_48gb=2.73×, rtx_pro_6000=1.51×, rtx5090=1.55×, l20=3.19×, mi308x=0.98×, rtx4090=2.73×  (越低越好) |
| Σ sol_mem(SDK 口径) | 259.667 ms | 85.263 ms | 261.414 ms | 288.438 ms | 85.263 ms | 292.045 ms | 261.414 ms | 166.230 ms | 203.823 ms | 261.816 ms | 203.873 ms | 186.012 ms | 198.198 ms | 346.802 ms | 156.544 ms | 138.889 ms | 404.602 ms | 65.958 ms | 346.802 ms | h20_96gb=0.33×, b300_sxm=1.01×, gb300=1.11×, h20=0.33×, h100_sxm=1.12×, b200_sxm=1.01×, ascend_950pr=0.64×, h200_sxm=0.78×, vera_rubin=1.01×, mi355x=0.79×, rtx_pro_5000=0.72×, h800_sxm=0.76×, rtx4090_48gb=1.34×, rtx_pro_6000=0.60×, rtx5090=0.53×, l20=1.56×, mi308x=0.25×, rtx4090=1.34×  (越低越好) |
| MFU | 95.87 % | 99.31 % | 95.75 % | 95.56 % | 99.31 % | 96.39 % | 96.04 % | 96.99 % | 97.51 % | 96.20 % | 97.45 % | 98.37 % | 97.67 % | 98.62 % | 98.44 % | 98.67 % | 98.64 % | 99.32 % | 98.62 % | h20_96gb=1.04×, b300_sxm=1.00×, gb300=1.00×, h20=1.04×, h100_sxm=1.01×, b200_sxm=1.00×, ascend_950pr=1.01×, h200_sxm=1.02×, vera_rubin=1.00×, mi355x=1.02×, rtx_pro_5000=1.03×, h800_sxm=1.02×, rtx4090_48gb=1.03×, rtx_pro_6000=1.03×, rtx5090=1.03×, l20=1.03×, mi308x=1.04×, rtx4090=1.03×  (越高越好) |
| MBU | 8.97 % | 2.45 % | 9.34 % | 9.64 % | 2.45 % | 11.09 % | 8.69 % | 7.58 % | 7.83 % | 8.14 % | 5.59 % | 3.92 % | 7.28 % | 4.51 % | 3.67 % | 3.18 % | 4.50 % | 2.42 % | 4.51 % | h20_96gb=0.27×, b300_sxm=1.04×, gb300=1.07×, h20=0.27×, h100_sxm=1.24×, b200_sxm=0.97×, ascend_950pr=0.84×, h200_sxm=0.87×, vera_rubin=0.91×, mi355x=0.62×, rtx_pro_5000=0.44×, h800_sxm=0.81×, rtx4090_48gb=0.50×, rtx_pro_6000=0.41×, rtx5090=0.35×, l20=0.50×, mi308x=0.27×, rtx4090=0.50×  (越高越好) |
| 显存合计 / 容量 | 178.1 / 185 GiB (✅) | 56.7 / 96 GiB (✅) | 191.2 / 288 GiB (✅) | 196.7 / 278 GiB (✅) | 56.7 / 141 GiB (✅) | 93.9 / 80 GiB (✅) | 191.2 / 180 GiB (✅) | 57.3 / 128 GiB (✅) | 93.9 / 141 GiB (✅) | 475.6 / 288 GiB (✅) | 154.0 / 288 GiB (✅) | 42.4 / 72 GiB (✅) | 75.3 / 80 GiB (✅) | 56.7 / 48 GiB (❌ OOM) | 42.4 / 96 GiB (✅) | 42.4 / 32 GiB (❌ OOM) | 56.7 / 48 GiB (❌ OOM) | 56.7 / 192 GiB (✅) | 56.7 / 24 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | gb200 | h20_96gb | b300_sxm | gb300 | h20 | h100_sxm | b200_sxm | ascend_950pr | h200_sxm | vera_rubin | mi355x | rtx_pro_5000 | h800_sxm | rtx4090_48gb | rtx_pro_6000 | rtx5090 | l20 | mi308x | rtx4090 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=9  TPOT=4597.46ms  tok/s/gpu=4009184.0 | — | — | max_bs=9  TPOT=4690.73ms  tok/s/gpu=491168.0 | — | max_bs=10  TPOT=4885.19ms  tok/s/gpu=4192256.0 | — | — | — | max_bs=3  TPOT=4069.37ms  tok/s/gpu=188736.0 | max_bs=9  TPOT=4900.89ms  tok/s/gpu=470112.0 | max_bs=1  TPOT=3376.08ms  tok/s/gpu=37920.0 | max_bs=3  TPOT=4039.22ms  tok/s/gpu=190144.0 | max_bs=25  TPOT=4568.36ms  tok/s/gpu=11207520.0 | max_bs=7  TPOT=4960.11ms  tok/s/gpu=361280.0 | — | max_bs=2  TPOT=3678.94ms  tok/s/gpu=139168.0 | — | — | — | — | — | — |

## 大类耗时对比

| 算子大类 | gb200 | h20_96gb | b300_sxm | gb300 | h20 | h100_sxm | b200_sxm | ascend_950pr | h200_sxm | vera_rubin | mi355x | rtx_pro_5000 | h800_sxm | rtx4090_48gb | rtx_pro_6000 | rtx5090 | l20 | mi308x | rtx4090 | 差值(vs gb200) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1741.283 ms | 388.414 ms | 1741.283 ms | 1934.549 ms | 388.414 ms | 1161.482 ms | 1741.283 ms | 1409.968 ms | 1161.482 ms | 2417.717 ms | 2752.563 ms | 3625.635 ms | 1741.283 ms | 6214.032 ms | 3625.635 ms | 3625.635 ms | 6959.490 ms | 473.338 ms | 6214.032 ms | -1352.869 ms | 0.22× |
| MoE 计算 | 408.774 ms | 1534.435 ms | 311.446 ms | 302.795 ms | 1534.435 ms | 688.867 ms | 454.193 ms | 283.870 ms | 688.867 ms | 227.096 ms | 315.850 ms | 413.655 ms | 459.012 ms | 687.130 ms | 227.096 ms | 270.675 ms | 950.194 ms | 1118.701 ms | 687.130 ms | +1125.662 ms | 3.75× |
| Attention | 425.806 ms | 799.185 ms | 473.118 ms | 473.118 ms | 799.185 ms | 358.785 ms | 473.118 ms | 295.699 ms | 358.785 ms | 337.941 ms | 329.011 ms | 430.891 ms | 239.069 ms | 357.881 ms | 236.559 ms | 282.290 ms | 494.894 ms | 582.657 ms | 357.881 ms | +373.379 ms | 1.88× |
| GEMM | 207.338 ms | 735.250 ms | 161.378 ms | 158.881 ms | 735.250 ms | 336.706 ms | 228.786 ms | 142.053 ms | 333.260 ms | 121.683 ms | 160.281 ms | 204.864 ms | 224.371 ms | 337.181 ms | 115.258 ms | 134.932 ms | 463.523 ms | 536.044 ms | 337.181 ms | +527.912 ms | 3.55× |
| Elementwise / Norm | 111.034 ms | 24.072 ms | 111.034 ms | 123.372 ms | 24.072 ms | 88.386 ms | 111.034 ms | 61.686 ms | 61.686 ms | 112.156 ms | 86.360 ms | 73.435 ms | 58.924 ms | 97.914 ms | 61.802 ms | 54.832 ms | 114.233 ms | 18.622 ms | 97.914 ms | -86.962 ms | 0.22× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **0.1**,`gb200` = **2.0**,后者高 **13.05×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TTFT?

| 算子大类 | `h20_96gb` ms(占比) | `gb200` ms(占比) |
|---|---|---|
| MoE 计算 | 1534.435  (44.1%) | 408.774  (14.1%) |
| Attention | 799.185  (23.0%) | 425.806  (14.7%) |
| GEMM | 735.250  (21.1%) | 207.338  (7.2%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 388.414  (11.2%) | 1741.283  (60.2%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **MoE 计算**(`h20_96gb` 耗 **1534.44 ms**,占 44%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 5.000e+15,`gb200` = 2.960e+14(差 **0.06×**)。  若 `h20_96gb` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 25919.51 ms(省 -24385.08 ms),TTFT 放松后 max batch 才能拉大。
- **Attention**(`h20_96gb` 耗 **799.19 ms**,占 23%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 5.000e+15,`gb200` = 2.960e+14(差 **0.06×**)。  若 `h20_96gb` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 13499.75 ms(省 -12700.56 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20_96gb` 耗 **735.25 ms**,占 21%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 5.000e+15,`gb200` = 2.960e+14(差 **0.06×**)。  若 `h20_96gb` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 12419.77 ms(省 -11684.52 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4597.459 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **4009184.0** |
| prefill tokens/s(单 prefill worker) | 4009184.0 |
| seq/s(请求速率) | 125.287 |
| seq/s/gpu | 1.9580 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.958 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 25.82 |
| 激活 activations | 141.50 |
| NCCL / 其他       | 4.20 |
| **合计**          | **178.14** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=9
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 185 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 10000 TFLOPS |
| TDP | 1200 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4597.459 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2774.571 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 259.667 ms |
| MFU(Σ sol_math / 每步实测) | 95.87% |
| MBU(Σ sol_mem / 每步实测)  | 8.97% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 25.82 |
| 激活 activations  | 141.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **178.14** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1741.283 | 60.2% | 1 |
| Attention | 425.806 | 14.7% | 5 |
| MoE 计算 | 408.774 | 14.1% | 1 |
| GEMM | 207.338 | 7.2% | 3 |
| Elementwise / Norm | 111.034 | 3.8% | 3 |
| **合计** | **2894.235** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `tc_flops_fp8` | `5,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `900000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 500 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 6678.099 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3457.284 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 85.263 ms |
| MFU(Σ sol_math / 每步实测) | 99.31% |
| MBU(Σ sol_mem / 每步实测)  | 2.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **56.72** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1534.435 | 44.1% | 1 |
| Attention | 799.185 | 23.0% | 5 |
| GEMM | 735.250 | 21.1% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 388.414 | 11.2% | 1 |
| Elementwise / Norm | 24.072 | 0.7% | 3 |
| **合计** | **3481.357** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4690.731 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **491168.0** |
| prefill tokens/s(单 prefill worker) | 491168.0 |
| seq/s(请求速率) | 15.349 |
| seq/s/gpu | 1.9190 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.919 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 25.82 |
| 激活 activations | 141.50 |
| NCCL / 其他       | 4.20 |
| **合计**          | **191.16** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=9
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 13125 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4690.731 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2679.227 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 261.414 ms |
| MFU(Σ sol_math / 每步实测) | 95.75% |
| MBU(Σ sol_mem / 每步实测)  | 9.34% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 25.82 |
| 激活 activations  | 141.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.16** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1741.283 | 62.2% | 1 |
| Attention | 473.118 | 16.9% | 5 |
| MoE 计算 | 311.446 | 11.1% | 1 |
| GEMM | 161.378 | 5.8% | 3 |
| Elementwise / Norm | 111.034 | 4.0% | 3 |
| **合计** | **2798.259** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `tc_flops_fp8` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `100000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**10**

### 在 max_bs=10 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4885.186 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **4192256.0** |
| prefill tokens/s(单 prefill worker) | 4192256.0 |
| seq/s(请求速率) | 131.008 |
| seq/s/gpu | 2.0470 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.047 |

### 在 max_bs=10 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 28.69 |
| 激活 activations | 157.23 |
| NCCL / 其他       | 4.20 |
| **合计**          | **196.74** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=10 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=10
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 278 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 15000 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4885.186 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2859.757 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 288.438 ms |
| MFU(Σ sol_math / 每步实测) | 95.56% |
| MBU(Σ sol_mem / 每步实测)  | 9.64% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 28.69 |
| 激活 activations  | 157.23 |
| NCCL / 其他        | 4.20 |
| **合计**           | **196.74** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1934.549 | 64.6% | 1 |
| Attention | 473.118 | 15.8% | 5 |
| MoE 计算 | 302.795 | 10.1% | 1 |
| GEMM | 158.881 | 5.3% | 3 |
| Elementwise / Norm | 123.372 | 4.1% | 3 |
| **合计** | **2992.715** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `tc_flops_fp8` | `5,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `900000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 400 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 6678.099 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3457.284 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 85.263 ms |
| MFU(Σ sol_math / 每步实测) | 99.31% |
| MBU(Σ sol_mem / 每步实测)  | 2.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **56.72** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1534.435 | 44.1% | 1 |
| Attention | 799.185 | 23.0% | 5 |
| GEMM | 735.250 | 21.1% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 388.414 | 11.2% | 1 |
| Elementwise / Norm | 24.072 | 0.7% | 3 |
| **合计** | **3481.357** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4069.367 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **188736.0** |
| prefill tokens/s(单 prefill worker) | 188736.0 |
| seq/s(请求速率) | 5.898 |
| seq/s/gpu | 0.7370 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.737 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 8.61 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **93.90** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=3
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4069.367 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2539.215 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 292.045 ms |
| MFU(Σ sol_math / 每步实测) | 96.39% |
| MBU(Σ sol_mem / 每步实测)  | 11.09% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 8.61 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **93.90** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1161.482 | 44.1% | 1 |
| MoE 计算 | 688.867 | 26.2% | 1 |
| Attention | 358.785 | 13.6% | 5 |
| GEMM | 336.706 | 12.8% | 3 |
| Elementwise / Norm | 88.386 | 3.4% | 3 |
| **合计** | **2634.225** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4900.885 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **470112.0** |
| prefill tokens/s(单 prefill worker) | 470112.0 |
| seq/s(请求速率) | 14.691 |
| seq/s/gpu | 1.8360 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.836 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 25.82 |
| 激活 activations | 141.50 |
| NCCL / 其他       | 4.20 |
| **合计**          | **191.16** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=9
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 180 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 9000 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4900.885 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2889.381 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 261.414 ms |
| MFU(Σ sol_math / 每步实测) | 96.04% |
| MBU(Σ sol_mem / 每步实测)  | 8.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 25.82 |
| 激活 activations  | 141.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.16** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1741.283 | 57.9% | 1 |
| Attention | 473.118 | 15.7% | 5 |
| MoE 计算 | 454.193 | 15.1% | 1 |
| GEMM | 228.786 | 7.6% | 3 |
| Elementwise / Norm | 111.034 | 3.7% | 3 |
| **合计** | **3008.414** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `tc_flops_fp8` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `100000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3376.076 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **37920.0** |
| prefill tokens/s(单 prefill worker) | 37920.0 |
| seq/s(请求速率) | 1.185 |
| seq/s/gpu | 0.2960 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.296 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.50 |
| KV cache         | 2.87 |
| 激活 activations | 15.72 |
| NCCL / 其他       | 4.20 |
| **合计**          | **57.30** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 128 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 425 TFLOPS |
| FP8 TFLOPS | 800 TFLOPS |
| FP4 TFLOPS | 1600 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 150 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 3376.076 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2127.297 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 166.230 ms |
| MFU(Σ sol_math / 每步实测) | 96.99% |
| MBU(Σ sol_mem / 每步实测)  | 7.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.50 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **57.30** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1409.968 | 64.3% | 1 |
| Attention | 295.699 | 13.5% | 5 |
| MoE 计算 | 283.870 | 12.9% | 1 |
| GEMM | 142.053 | 6.5% | 3 |
| Elementwise / Norm | 61.686 | 2.8% | 3 |
| **合计** | **2193.276** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `tc_flops_fp8` | `800,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |
| `interconnect_topology` | `fullmesh` |
| `alltoall_bw_intra_Bps` | `150000.00M` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.7` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `4` |
| `domain_size` | `4` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4039.220 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **190144.0** |
| prefill tokens/s(单 prefill worker) | 190144.0 |
| seq/s(请求速率) | 5.942 |
| seq/s/gpu | 0.7430 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.743 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 8.61 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **93.90** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=3
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.8 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4039.220 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2539.215 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 203.823 ms |
| MFU(Σ sol_math / 每步实测) | 97.51% |
| MBU(Σ sol_mem / 每步实测)  | 7.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 8.61 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **93.90** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1161.482 | 44.6% | 1 |
| MoE 计算 | 688.867 | 26.5% | 1 |
| Attention | 358.785 | 13.8% | 5 |
| GEMM | 333.260 | 12.8% | 3 |
| Elementwise / Norm | 61.686 | 2.4% | 3 |
| **合计** | **2604.079** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**25**

### 在 max_bs=25 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4568.358 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **11207520.0** |
| prefill tokens/s(单 prefill worker) | 11207520.0 |
| seq/s(请求速率) | 350.235 |
| seq/s/gpu | 5.4720 |
| tokens/s/gpu(SDK 口径,仅首 token) | 5.472 |

### 在 max_bs=25 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 71.72 |
| 激活 activations | 393.07 |
| NCCL / 其他       | 4.20 |
| **合计**          | **475.61** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=25 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=25
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 22.0 TB/s |
| BF16/FP16 TFLOPS | 8750 TFLOPS |
| FP8 TFLOPS | 17500 TFLOPS |
| FP4 TFLOPS | 50000 TFLOPS |
| TDP | 1600 W |
| SM 架构版本 | 110 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 1800 GB/s |
| 节点间单 GPU 带宽 | 1800 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4568.358 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 5.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3094.500 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 261.816 ms |
| MFU(Σ sol_math / 每步实测) | 96.20% |
| MBU(Σ sol_mem / 每步实测)  | 8.14% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 71.72 |
| 激活 activations  | 393.07 |
| NCCL / 其他        | 4.20 |
| **合计**           | **475.61** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2417.717 | 75.2% | 1 |
| Attention | 337.941 | 10.5% | 5 |
| MoE 计算 | 227.096 | 7.1% | 1 |
| GEMM | 121.683 | 3.8% | 3 |
| Elementwise / Norm | 112.156 | 3.5% | 3 |
| **合计** | **3216.593** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |
| `tc_flops_fp8` | `17,500,000,000,000,000` |
| `tc_flops_float16` | `8,750,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `1,800,000,000,000` |
| `inter_bw_Bps` | `1.800e+12` |
| `inter_rack_bw_Bps` | `200000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**7**

### 在 max_bs=7 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4960.110 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **361280.0** |
| prefill tokens/s(单 prefill worker) | 361280.0 |
| seq/s(请求速率) | 11.290 |
| seq/s/gpu | 1.4110 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.411 |

### 在 max_bs=7 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 20.08 |
| 激活 activations | 110.06 |
| NCCL / 其他       | 4.20 |
| **合计**          | **153.97** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=7 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=7
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2517 TFLOPS |
| FP8 TFLOPS | 5033 TFLOPS |
| FP4 TFLOPS | 10066 TFLOPS |
| TDP | 750 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 538 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4960.110 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3550.962 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 203.873 ms |
| MFU(Σ sol_math / 每步实测) | 97.45% |
| MBU(Σ sol_mem / 每步实测)  | 5.59% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 20.08 |
| 激活 activations  | 110.06 |
| NCCL / 其他        | 4.20 |
| **合计**           | **153.97** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2752.563 | 75.5% | 1 |
| Attention | 329.011 | 9.0% | 5 |
| MoE 计算 | 315.850 | 8.7% | 1 |
| GEMM | 160.281 | 4.4% | 3 |
| Elementwise / Norm | 86.360 | 2.4% | 3 |
| **合计** | **3644.066** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `tc_flops_fp8` | `5,033,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `interconnect_topology` | `fullmesh` |
| `alltoall_bw_intra_Bps` | `537500.00M` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.7` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 72 GiB |
| HBM 带宽 | 1.3 TB/s |
| BF16/FP16 TFLOPS | 274 TFLOPS |
| FP8 TFLOPS | 549 TFLOPS |
| FP4 TFLOPS | 1098 TFLOPS |
| TDP | 250 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 6472.049 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4671.273 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 186.012 ms |
| MFU(Σ sol_math / 每步实测) | 98.37% |
| MBU(Σ sol_mem / 每步实测)  | 3.92% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **42.42** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3625.635 | 76.4% | 1 |
| Attention | 430.891 | 9.1% | 5 |
| MoE 计算 | 413.655 | 8.7% | 1 |
| GEMM | 204.864 | 4.3% | 3 |
| Elementwise / Norm | 73.435 | 1.5% | 3 |
| **合计** | **4748.480** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `tc_flops_fp8` | `549,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `48,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3678.938 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **139168.0** |
| prefill tokens/s(单 prefill worker) | 139168.0 |
| seq/s(请求速率) | 4.349 |
| seq/s/gpu | 0.5440 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.544 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 5.74 |
| 激活 activations | 31.45 |
| NCCL / 其他       | 4.20 |
| **合计**          | **75.31** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=2
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1979 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 200 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 3678.938 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2659.309 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 198.198 ms |
| MFU(Σ sol_math / 每步实测) | 97.67% |
| MBU(Σ sol_mem / 每步实测)  | 7.28% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.31** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1741.283 | 64.0% | 1 |
| MoE 计算 | 459.012 | 16.9% | 1 |
| Attention | 239.069 | 8.8% | 5 |
| GEMM | 224.371 | 8.2% | 3 |
| Elementwise / Norm | 58.924 | 2.2% | 3 |
| **合计** | **2722.659** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `200,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 9125.668 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7588.299 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 346.802 ms |
| MFU(Σ sol_math / 每步实测) | 98.62% |
| MBU(Σ sol_mem / 每步实测)  | 4.51% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **56.72** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6214.032 | 80.8% | 1 |
| MoE 计算 | 687.130 | 8.9% | 1 |
| Attention | 357.881 | 4.7% | 5 |
| GEMM | 337.181 | 4.4% | 3 |
| Elementwise / Norm | 97.914 | 1.3% | 3 |
| **合计** | **7694.137** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `28,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 468 TFLOPS |
| FP8 TFLOPS | 1000 TFLOPS |
| FP4 TFLOPS | 2000 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 5212.592 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4199.900 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 156.544 ms |
| MFU(Σ sol_math / 每步实测) | 98.44% |
| MBU(Σ sol_mem / 每步实测)  | 3.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **42.42** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3625.635 | 85.0% | 1 |
| Attention | 236.559 | 5.5% | 5 |
| MoE 计算 | 227.096 | 5.3% | 1 |
| GEMM | 115.258 | 2.7% | 3 |
| Elementwise / Norm | 61.802 | 1.4% | 3 |
| **合计** | **4266.350** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `tc_flops_fp8` | `1,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `48,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 32 GiB |
| HBM 带宽 | 1.8 TB/s |
| BF16/FP16 TFLOPS | 419 TFLOPS |
| FP8 TFLOPS | 838 TFLOPS |
| FP4 TFLOPS | 1678 TFLOPS |
| TDP | 575 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 5497.529 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4310.183 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 138.889 ms |
| MFU(Σ sol_math / 每步实测) | 98.67% |
| MBU(Σ sol_mem / 每步实测)  | 3.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **42.42** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3625.635 | 83.0% | 1 |
| Attention | 282.290 | 6.5% | 5 |
| MoE 计算 | 270.675 | 6.2% | 1 |
| GEMM | 134.932 | 3.1% | 3 |
| Elementwise / Norm | 54.832 | 1.3% | 3 |
| **合计** | **4368.365** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `tc_flops_fp8` | `838,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `48,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 0.9 TB/s |
| BF16/FP16 TFLOPS | 239 TFLOPS |
| FP8 TFLOPS | 478 TFLOPS |
| TDP | 275 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 25 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 10961.916 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8859.878 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 404.602 ms |
| MFU(Σ sol_math / 每步实测) | 98.64% |
| MBU(Σ sol_mem / 每步实测)  | 4.50% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **56.72** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6959.490 | 77.5% | 1 |
| MoE 计算 | 950.194 | 10.6% | 1 |
| Attention | 494.894 | 5.5% | 5 |
| GEMM | 463.523 | 5.2% | 3 |
| Elementwise / Norm | 114.233 | 1.3% | 3 |
| **合计** | **8982.333** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `25,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 192 GiB |
| HBM 带宽 | 5.3 TB/s |
| BF16/FP16 TFLOPS | 203 TFLOPS |
| FP8 TFLOPS | 406 TFLOPS |
| TDP | 650 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 448 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 5059.993 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2710.741 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 65.958 ms |
| MFU(Σ sol_math / 每步实测) | 99.32% |
| MBU(Σ sol_mem / 每步实测)  | 2.42% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **56.72** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1118.701 | 41.0% | 1 |
| Attention | 582.657 | 21.3% | 5 |
| GEMM | 536.044 | 19.6% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 473.338 | 17.3% | 1 |
| Elementwise / Norm | 18.622 | 0.7% | 3 |
| **合计** | **2729.363** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |
| `interconnect_topology` | `fullmesh` |
| `alltoall_bw_intra_Bps` | `448000.00M` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.7` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 24 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 9125.668 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7588.299 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 346.802 ms |
| MFU(Σ sol_math / 每步实测) | 98.62% |
| MBU(Σ sol_mem / 每步实测)  | 4.51% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **56.72** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6214.032 | 80.8% | 1 |
| MoE 计算 | 687.130 | 8.9% | 1 |
| Attention | 357.881 | 4.7% | 5 |
| GEMM | 337.181 | 4.4% | 3 |
| Elementwise / Norm | 97.914 | 1.3% | 3 |
| **合计** | **7694.137** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `28,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h20_96gb | gb200 | b200_sxm | b300_sxm | gb300 | h100_sxm | h200_sxm | h800_sxm | l20 | vera_rubin | mi355x | rtx4090_48gb | ascend_950pr | rtx_pro_5000 | mi308x | rtx_pro_6000 | rtx5090 | rtx4090 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 185 GiB | 180 GiB | 288 GiB | 278 GiB | 80 GiB | 141 GiB | 80 GiB | 48 GiB | 288 GiB | 288 GiB | 48 GiB | 128 GiB | 72 GiB | 192 GiB | 96 GiB | 32 GiB | 24 GiB | h20_96gb=0.68×, gb200=1.31×, b200_sxm=1.28×, b300_sxm=2.04×, gb300=1.97×, h100_sxm=0.57×, h200_sxm=1.00×, h800_sxm=0.57×, l20=0.34×, vera_rubin=2.04×, mi355x=2.04×, rtx4090_48gb=0.34×, ascend_950pr=0.91×, rtx_pro_5000=0.51×, mi308x=1.36×, rtx_pro_6000=0.68×, rtx5090=0.23×, rtx4090=0.17× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 4.8 TB/s | 3.4 TB/s | 0.9 TB/s | 22.0 TB/s | 8.0 TB/s | 1.0 TB/s | 1.6 TB/s | 1.3 TB/s | 5.3 TB/s | 1.6 TB/s | 1.8 TB/s | 1.0 TB/s | h20_96gb=1.00×, gb200=1.95×, b200_sxm=1.95×, b300_sxm=1.95×, gb300=1.95×, h100_sxm=0.82×, h200_sxm=1.17×, h800_sxm=0.82×, l20=0.21×, vera_rubin=5.37×, mi355x=1.95×, rtx4090_48gb=0.25×, ascend_950pr=0.39×, rtx_pro_5000=0.33×, mi308x=1.29×, rtx_pro_6000=0.39×, rtx5090=0.44×, rtx4090=0.25× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 989 TFLOPS | 989 TFLOPS | 239 TFLOPS | 8750 TFLOPS | 2517 TFLOPS | 330 TFLOPS | 425 TFLOPS | 274 TFLOPS | 203 TFLOPS | 468 TFLOPS | 419 TFLOPS | 330 TFLOPS | h20_96gb=1.00×, gb200=16.89×, b200_sxm=15.20×, b300_sxm=15.20×, gb300=16.89×, h100_sxm=6.68×, h200_sxm=6.68×, h800_sxm=6.68×, l20=1.61×, vera_rubin=59.12×, mi355x=17.00×, rtx4090_48gb=2.23×, ascend_950pr=2.87×, rtx_pro_5000=1.85×, mi308x=1.37×, rtx_pro_6000=3.16×, rtx5090=2.83×, rtx4090=2.23× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 1978 TFLOPS | 1979 TFLOPS | 478 TFLOPS | 17500 TFLOPS | 5033 TFLOPS | 661 TFLOPS | 800 TFLOPS | 549 TFLOPS | 406 TFLOPS | 1000 TFLOPS | 838 TFLOPS | 661 TFLOPS | h20_96gb=1.00×, gb200=16.89×, b200_sxm=15.20×, b300_sxm=15.20×, gb300=16.89×, h100_sxm=6.68×, h200_sxm=6.68×, h800_sxm=6.69×, l20=1.61×, vera_rubin=59.12×, mi355x=17.00×, rtx4090_48gb=2.23×, ascend_950pr=2.70×, rtx_pro_5000=1.85×, mi308x=1.37×, rtx_pro_6000=3.38×, rtx5090=2.83×, rtx4090=2.23× |
| FP4 TFLOPS | — | — | 10000 TFLOPS | 9000 TFLOPS | 13125 TFLOPS | 15000 TFLOPS | — | — | — | — | 50000 TFLOPS | 10066 TFLOPS | — | 1600 TFLOPS | 1098 TFLOPS | — | 2000 TFLOPS | 1678 TFLOPS | — | h20_96gb=—, gb200=—, b200_sxm=—, b300_sxm=—, gb300=—, h100_sxm=—, h200_sxm=—, h800_sxm=—, l20=—, vera_rubin=—, mi355x=—, rtx4090_48gb=—, ascend_950pr=—, rtx_pro_5000=—, mi308x=—, rtx_pro_6000=—, rtx5090=—, rtx4090=— |
| TDP | 400 W | 500 W | 1200 W | 1000 W | 1400 W | 1400 W | 700 W | 700 W | 700 W | 275 W | 1600 W | 750 W | 450 W | 600 W | 250 W | 650 W | 600 W | 575 W | 450 W | h20_96gb=1.25×, gb200=3.00×, b200_sxm=2.50×, b300_sxm=3.50×, gb300=3.50×, h100_sxm=1.75×, h200_sxm=1.75×, h800_sxm=1.75×, l20=0.69×, vera_rubin=4.00×, mi355x=1.88×, rtx4090_48gb=1.12×, ascend_950pr=1.50×, rtx_pro_5000=0.62×, mi308x=1.62×, rtx_pro_6000=1.50×, rtx5090=1.44×, rtx4090=1.12× |
| SM 架构版本 | 90 | 90 | 100 | 100 | 103 | 103 | 90 | 90 | 90 | 89 | 110 | 0 | 89 | 0 | 100 | 0 | 100 | 100 | 89 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 450 GB/s | 200 GB/s | 25 GB/s | 1800 GB/s | 538 GB/s | 28 GB/s | 150 GB/s | 48 GB/s | 448 GB/s | 48 GB/s | 48 GB/s | 28 GB/s | h20_96gb=1.00×, gb200=2.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb300=2.00×, h100_sxm=1.00×, h200_sxm=1.00×, h800_sxm=0.44×, l20=0.06×, vera_rubin=4.00×, mi355x=1.19×, rtx4090_48gb=0.06×, ascend_950pr=0.33×, rtx_pro_5000=0.11×, mi308x=1.00×, rtx_pro_6000=0.11×, rtx5090=0.11×, rtx4090=0.06× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 900 GB/s | 100 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | h20_96gb=1.00×, gb200=18.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb300=18.00×, h100_sxm=1.00×, h200_sxm=1.00×, h800_sxm=1.00×, l20=1.00×, vera_rubin=36.00×, mi355x=1.00×, rtx4090_48gb=1.00×, ascend_950pr=1.00×, rtx_pro_5000=1.00×, mi308x=1.00×, rtx_pro_6000=1.00×, rtx5090=1.00×, rtx4090=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | nvswitch | fullmesh | pcie | fullmesh | pcie | fullmesh | pcie | pcie | pcie | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | h20_96gb=1.00×, gb200=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb300=1.00×, h100_sxm=1.00×, h200_sxm=1.00×, h800_sxm=1.00×, l20=0.50×, vera_rubin=2.00×, mi355x=1.00×, rtx4090_48gb=0.50×, ascend_950pr=1.00×, rtx_pro_5000=1.00×, mi308x=1.00×, rtx_pro_6000=1.00×, rtx5090=1.00×, rtx4090=0.50× |

## 端到端对比

| 指标 | h20 | h20_96gb | gb200 | b200_sxm | b300_sxm | gb300 | h100_sxm | h200_sxm | h800_sxm | l20 | vera_rubin | mi355x | rtx4090_48gb | ascend_950pr | rtx_pro_5000 | mi308x | rtx_pro_6000 | rtx5090 | rtx4090 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **3** | **3** | **3** | **3** | **1** | **1** | **1** | **1** | **9** | **2** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 8 | 192 | 24 | 24 | 192 | 8 | 8 | 8 | 8 | 576 | 16 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | — |
| TTFT | 21346.165 ms | 21346.165 ms | 4484.956 ms | 4844.946 ms | 4704.843 ms | 4351.222 ms | 3909.498 ms | 3889.397 ms | 4874.282 ms | 26870.754 ms | 4506.333 ms | 3775.191 ms | 21828.148 ms | 9707.187 ms | 17251.038 ms | 15944.674 ms | 12788.822 ms | 13816.014 ms | 21828.148 ms | h20_96gb=1.00×, gb200=0.21×, b200_sxm=0.23×, b300_sxm=0.22×, gb300=0.20×, h100_sxm=0.18×, h200_sxm=0.18×, h800_sxm=0.23×, l20=1.26×, vera_rubin=0.21×, mi355x=0.18×, rtx4090_48gb=1.02×, ascend_950pr=0.45×, rtx_pro_5000=0.81×, mi308x=0.75×, rtx_pro_6000=0.60×, rtx5090=0.65×, rtx4090=1.02×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20_96gb=—, gb200=—, b200_sxm=—, b300_sxm=—, gb300=—, h100_sxm=—, h200_sxm=—, h800_sxm=—, l20=—, vera_rubin=—, mi355x=—, rtx4090_48gb=—, ascend_950pr=—, rtx_pro_5000=—, mi308x=—, rtx_pro_6000=—, rtx5090=—, rtx4090=—  (越低越好) |
| tokens/s/gpu | 0.047 | 0.047 | 0.669 | 0.619 | 0.638 | 0.689 | 0.256 | 0.257 | 0.205 | 0.037 | 1.997 | 0.530 | 0.046 | 0.103 | 0.058 | 0.063 | 0.078 | 0.072 | 0.046 | h20_96gb=1.00×, gb200=14.23×, b200_sxm=13.17×, b300_sxm=13.57×, gb300=14.66×, h100_sxm=5.45×, h200_sxm=5.47×, h800_sxm=4.36×, l20=0.79×, vera_rubin=42.49×, mi355x=11.28×, rtx4090_48gb=0.98×, ascend_950pr=2.19×, rtx_pro_5000=1.23×, mi308x=1.34×, rtx_pro_6000=1.66×, rtx5090=1.53×, rtx4090=0.98×  (越高越好) |
| Σ sol_math(SDK 口径) | 8511.058 ms | 8511.058 ms | 2134.211 ms | 2242.292 ms | 2102.189 ms | 2000.477 ms | 1932.627 ms | 1932.627 ms | 2898.378 ms | 18707.662 ms | 2471.884 ms | 2217.933 ms | 15890.478 ms | 4844.112 ms | 10202.446 ms | 6584.916 ms | 8871.038 ms | 9183.065 ms | 15890.478 ms | h20_96gb=1.00×, gb200=0.25×, b200_sxm=0.26×, b300_sxm=0.25×, gb300=0.24×, h100_sxm=0.23×, h200_sxm=0.23×, h800_sxm=0.34×, l20=2.20×, vera_rubin=0.29×, mi355x=0.26×, rtx4090_48gb=1.87×, ascend_950pr=0.57×, rtx_pro_5000=1.20×, mi308x=0.77×, rtx_pro_6000=1.04×, rtx5090=1.08×, rtx4090=1.87×  (越低越好) |
| Σ sol_mem(SDK 口径) | 161.942 ms | 161.942 ms | 173.356 ms | 175.102 ms | 175.102 ms | 173.356 ms | 198.198 ms | 138.326 ms | 198.198 ms | 768.477 ms | 188.582 ms | 117.561 ms | 658.695 ms | 310.083 ms | 357.265 ms | 125.276 ms | 300.667 ms | 266.758 ms | 658.695 ms | h20_96gb=1.00×, gb200=1.07×, b200_sxm=1.08×, b300_sxm=1.08×, gb300=1.07×, h100_sxm=1.22×, h200_sxm=0.85×, h800_sxm=1.22×, l20=4.75×, vera_rubin=1.16×, mi355x=0.73×, rtx4090_48gb=4.07×, ascend_950pr=1.91×, rtx_pro_5000=2.21×, mi308x=0.77×, rtx_pro_6000=1.86×, rtx5090=1.65×, rtx4090=4.07×  (越低越好) |
| MFU | 99.44 % | 99.44 % | 96.40 % | 96.58 % | 96.36 % | 96.16 % | 96.83 % | 97.81 % | 97.86 % | 98.71 % | 96.57 % | 97.66 % | 98.69 % | 97.35 % | 98.51 % | 99.44 % | 98.52 % | 98.75 % | 98.69 % | h20_96gb=1.00×, gb200=0.97×, b200_sxm=0.97×, b300_sxm=0.97×, gb300=0.97×, h100_sxm=0.97×, h200_sxm=0.98×, h800_sxm=0.98×, l20=0.99×, vera_rubin=0.97×, mi355x=0.98×, rtx4090_48gb=0.99×, ascend_950pr=0.98×, rtx_pro_5000=0.99×, mi308x=1.00×, rtx_pro_6000=0.99×, rtx5090=0.99×, rtx4090=0.99×  (越高越好) |
| MBU | 1.89 % | 1.89 % | 7.83 % | 7.54 % | 8.03 % | 8.33 % | 9.93 % | 7.00 % | 6.69 % | 4.05 % | 7.37 % | 5.18 % | 4.09 % | 6.23 % | 3.45 % | 1.89 % | 3.34 % | 2.87 % | 4.09 % | h20_96gb=1.00×, gb200=4.14×, b200_sxm=3.99×, b300_sxm=4.24×, gb300=4.40×, h100_sxm=5.25×, h200_sxm=3.70×, h800_sxm=3.54×, l20=2.14×, vera_rubin=3.89×, mi355x=2.74×, rtx4090_48gb=2.16×, ascend_950pr=3.29×, rtx_pro_5000=1.82×, mi308x=1.00×, rtx_pro_6000=1.76×, rtx5090=1.52×, rtx4090=2.16×  (越高越好) |
| 显存合计 / 容量 | 75.3 / 141 GiB (✅) | 75.3 / 96 GiB (✅) | 122.4 / 185 GiB (✅) | 135.4 / 180 GiB (✅) | 135.4 / 288 GiB (✅) | 122.4 / 278 GiB (✅) | 75.3 / 80 GiB (✅) | 75.3 / 141 GiB (✅) | 75.3 / 80 GiB (✅) | 75.3 / 48 GiB (❌ OOM) | 345.5 / 288 GiB (✅) | 98.2 / 288 GiB (✅) | 75.3 / 48 GiB (❌ OOM) | 75.9 / 128 GiB (✅) | 61.0 / 72 GiB (✅) | 75.3 / 192 GiB (✅) | 61.0 / 96 GiB (✅) | 61.0 / 32 GiB (❌ OOM) | 75.3 / 24 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | gb200 | b200_sxm | b300_sxm | gb300 | h100_sxm | h200_sxm | h800_sxm | l20 | vera_rubin | mi355x | rtx4090_48gb | ascend_950pr | rtx_pro_5000 | mi308x | rtx_pro_6000 | rtx5090 | rtx4090 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | — | — | max_bs=3  TPOT=4484.96ms  tok/s/gpu=2739840.0 | max_bs=3  TPOT=4844.95ms  tok/s/gpu=317056.0 | max_bs=3  TPOT=4704.84ms  tok/s/gpu=326464.0 | max_bs=3  TPOT=4351.22ms  tok/s/gpu=2824064.0 | max_bs=1  TPOT=3909.50ms  tok/s/gpu=130944.0 | max_bs=1  TPOT=3889.40ms  tok/s/gpu=131648.0 | max_bs=1  TPOT=4874.28ms  tok/s/gpu=105024.0 | — | max_bs=9  TPOT=4506.33ms  tok/s/gpu=8180480.0 | max_bs=2  TPOT=3775.19ms  tok/s/gpu=271232.0 | — | — | — | — | — | — | — |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | gb200 | b200_sxm | b300_sxm | gb300 | h100_sxm | h200_sxm | h800_sxm | l20 | vera_rubin | mi355x | rtx4090_48gb | ascend_950pr | rtx_pro_5000 | mi308x | rtx_pro_6000 | rtx5090 | rtx4090 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 774.948 ms | 774.948 ms | 1161.482 ms | 1161.482 ms | 1161.482 ms | 1161.482 ms | 774.948 ms | 774.948 ms | 1741.283 ms | 13917.100 ms | 1741.283 ms | 1573.699 ms | 12426.184 ms | 2818.056 ms | 7249.391 ms | 944.796 ms | 7249.391 ms | 7249.391 ms | 12426.184 ms | 0.000 ms | 1.00× |
| Attention | 3196.740 ms | 3196.740 ms | 567.741 ms | 630.823 ms | 630.823 ms | 567.741 ms | 478.380 ms | 478.380 ms | 478.138 ms | 1979.572 ms | 486.635 ms | 376.012 ms | 1431.521 ms | 1182.794 ms | 1723.561 ms | 2330.628 ms | 946.235 ms | 1129.159 ms | 1431.521 ms | 0.000 ms | 1.00× |
| MoE 计算 | 3068.870 ms | 3068.870 ms | 272.516 ms | 302.795 ms | 207.631 ms | 181.677 ms | 459.244 ms | 459.244 ms | 459.012 ms | 1900.388 ms | 163.509 ms | 180.486 ms | 1374.260 ms | 567.741 ms | 827.309 ms | 2237.403 ms | 454.193 ms | 541.350 ms | 1374.260 ms | 0.000 ms | 1.00× |
| GEMM | 1470.500 ms | 1470.500 ms | 138.230 ms | 152.528 ms | 107.590 ms | 95.334 ms | 224.480 ms | 222.180 ms | 224.371 ms | 926.931 ms | 87.613 ms | 91.595 ms | 674.264 ms | 284.044 ms | 409.655 ms | 1072.089 ms | 230.454 ms | 269.810 ms | 674.264 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 48.145 ms | 48.145 ms | 74.023 ms | 74.023 ms | 74.023 ms | 74.023 ms | 58.924 ms | 41.124 ms | 58.924 ms | 228.466 ms | 80.752 ms | 49.349 ms | 195.828 ms | 123.372 ms | 146.871 ms | 37.244 ms | 123.603 ms | 109.664 ms | 195.828 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.0**,`h20_96gb` = **0.0**,后者高 **1.00×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `h20_96gb` ms(占比) |
|---|---|---|
| Attention | 3196.740  (37.3%) | 3196.740  (37.3%) |
| MoE 计算 | 3068.870  (35.9%) | 3068.870  (35.9%) |
| GEMM | 1470.500  (17.2%) | 1470.500  (17.2%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 774.948  (9.1%) | 774.948  (9.1%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **3196.74 ms**,占 37%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 3196.74 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **3068.87 ms**,占 36%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 3068.87 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **1470.50 ms**,占 17%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 1470.50 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 400 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 21346.165 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8511.058 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 161.942 ms |
| MFU(Σ sol_math / 每步实测) | 99.44% |
| MBU(Σ sol_mem / 每步实测)  | 1.89% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.31** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3196.740 | 37.3% | 5 |
| MoE 计算 | 3068.870 | 35.9% | 1 |
| GEMM | 1470.500 | 17.2% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 774.948 | 9.1% | 1 |
| Elementwise / Norm | 48.145 | 0.6% | 3 |
| **合计** | **8559.203** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 500 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 21346.165 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8511.058 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 161.942 ms |
| MFU(Σ sol_math / 每步实测) | 99.44% |
| MBU(Σ sol_mem / 每步实测)  | 1.89% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.31** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3196.740 | 37.3% | 5 |
| MoE 计算 | 3068.870 | 35.9% | 1 |
| GEMM | 1470.500 | 17.2% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 774.948 | 9.1% | 1 |
| Elementwise / Norm | 48.145 | 0.6% | 3 |
| **合计** | **8559.203** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4484.956 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **2739840.0** |
| prefill tokens/s(单 prefill worker) | 2739840.0 |
| seq/s(请求速率) | 42.810 |
| seq/s/gpu | 0.6690 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.669 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 17.21 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **122.37** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=3
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 185 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 10000 TFLOPS |
| TDP | 1200 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4484.956 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2134.211 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 173.356 ms |
| MFU(Σ sol_math / 每步实测) | 96.40% |
| MBU(Σ sol_mem / 每步实测)  | 7.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 17.21 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **122.37** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1161.482 | 52.5% | 1 |
| Attention | 567.741 | 25.6% | 5 |
| MoE 计算 | 272.516 | 12.3% | 1 |
| GEMM | 138.230 | 6.2% | 3 |
| Elementwise / Norm | 74.023 | 3.3% | 3 |
| **合计** | **2213.991** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `tc_flops_fp8` | `5,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `900000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4844.946 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **317056.0** |
| prefill tokens/s(单 prefill worker) | 317056.0 |
| seq/s(请求速率) | 4.954 |
| seq/s/gpu | 0.6190 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.619 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 17.21 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **135.38** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=3
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 180 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 9000 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4844.946 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2242.292 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 175.102 ms |
| MFU(Σ sol_math / 每步实测) | 96.58% |
| MBU(Σ sol_mem / 每步实测)  | 7.54% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 17.21 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **135.38** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1161.482 | 50.0% | 1 |
| Attention | 630.823 | 27.2% | 5 |
| MoE 计算 | 302.795 | 13.0% | 1 |
| GEMM | 152.528 | 6.6% | 3 |
| Elementwise / Norm | 74.023 | 3.2% | 3 |
| **合计** | **2321.651** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `tc_flops_fp8` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `100000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4704.843 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **326464.0** |
| prefill tokens/s(单 prefill worker) | 326464.0 |
| seq/s(请求速率) | 5.101 |
| seq/s/gpu | 0.6380 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.638 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 17.21 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **135.38** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=3
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 13125 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4704.843 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2102.189 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 175.102 ms |
| MFU(Σ sol_math / 每步实测) | 96.36% |
| MBU(Σ sol_mem / 每步实测)  | 8.03% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 17.21 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **135.38** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1161.482 | 53.2% | 1 |
| Attention | 630.823 | 28.9% | 5 |
| MoE 计算 | 207.631 | 9.5% | 1 |
| GEMM | 107.590 | 4.9% | 3 |
| Elementwise / Norm | 74.023 | 3.4% | 3 |
| **合计** | **2181.549** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `tc_flops_fp8` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `100000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4351.222 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **2824064.0** |
| prefill tokens/s(单 prefill worker) | 2824064.0 |
| seq/s(请求速率) | 44.126 |
| seq/s/gpu | 0.6890 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.689 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 17.21 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **122.37** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=3
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 278 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 15000 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4351.222 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2000.477 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 173.356 ms |
| MFU(Σ sol_math / 每步实测) | 96.16% |
| MBU(Σ sol_mem / 每步实测)  | 8.33% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 17.21 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **122.37** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1161.482 | 55.8% | 1 |
| Attention | 567.741 | 27.3% | 5 |
| MoE 计算 | 181.677 | 8.7% | 1 |
| GEMM | 95.334 | 4.6% | 3 |
| Elementwise / Norm | 74.023 | 3.6% | 3 |
| **合计** | **2080.256** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `tc_flops_fp8` | `5,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `900000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3909.498 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **130944.0** |
| prefill tokens/s(单 prefill worker) | 130944.0 |
| seq/s(请求速率) | 2.046 |
| seq/s/gpu | 0.2560 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.256 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 5.74 |
| 激活 activations | 31.45 |
| NCCL / 其他       | 4.20 |
| **合计**          | **75.31** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 3909.498 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1932.627 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 198.198 ms |
| MFU(Σ sol_math / 每步实测) | 96.83% |
| MBU(Σ sol_mem / 每步实测)  | 9.93% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.31** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 774.948 | 38.8% | 1 |
| Attention | 478.380 | 24.0% | 5 |
| MoE 计算 | 459.244 | 23.0% | 1 |
| GEMM | 224.480 | 11.2% | 3 |
| Elementwise / Norm | 58.924 | 3.0% | 3 |
| **合计** | **1995.976** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3889.397 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **131648.0** |
| prefill tokens/s(单 prefill worker) | 131648.0 |
| seq/s(请求速率) | 2.057 |
| seq/s/gpu | 0.2570 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.257 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 5.74 |
| 激活 activations | 31.45 |
| NCCL / 其他       | 4.20 |
| **合计**          | **75.31** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.8 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 3889.397 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1932.627 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 138.326 ms |
| MFU(Σ sol_math / 每步实测) | 97.81% |
| MBU(Σ sol_mem / 每步实测)  | 7.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.31** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 774.948 | 39.2% | 1 |
| Attention | 478.380 | 24.2% | 5 |
| MoE 计算 | 459.244 | 23.2% | 1 |
| GEMM | 222.180 | 11.2% | 3 |
| Elementwise / Norm | 41.124 | 2.1% | 3 |
| **合计** | **1975.876** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4874.282 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **105024.0** |
| prefill tokens/s(单 prefill worker) | 105024.0 |
| seq/s(请求速率) | 1.641 |
| seq/s/gpu | 0.2050 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.205 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 5.74 |
| 激活 activations | 31.45 |
| NCCL / 其他       | 4.20 |
| **合计**          | **75.31** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1979 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 200 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4874.282 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2898.378 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 198.198 ms |
| MFU(Σ sol_math / 每步实测) | 97.86% |
| MBU(Σ sol_mem / 每步实测)  | 6.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.31** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1741.283 | 58.8% | 1 |
| Attention | 478.138 | 16.1% | 5 |
| MoE 计算 | 459.012 | 15.5% | 1 |
| GEMM | 224.371 | 7.6% | 3 |
| Elementwise / Norm | 58.924 | 2.0% | 3 |
| **合计** | **2961.728** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `200,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 0.9 TB/s |
| BF16/FP16 TFLOPS | 239 TFLOPS |
| FP8 TFLOPS | 478 TFLOPS |
| TDP | 275 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 25 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 26870.754 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 18707.662 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 768.477 ms |
| MFU(Σ sol_math / 每步实测) | 98.71% |
| MBU(Σ sol_mem / 每步实测)  | 4.05% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.31** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 13917.100 | 73.4% | 1 |
| Attention | 1979.572 | 10.4% | 5 |
| MoE 计算 | 1900.388 | 10.0% | 1 |
| GEMM | 926.931 | 4.9% | 3 |
| Elementwise / Norm | 228.466 | 1.2% | 3 |
| **合计** | **18952.457** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `25,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4506.333 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **8180480.0** |
| prefill tokens/s(单 prefill worker) | 8180480.0 |
| seq/s(请求速率) | 127.820 |
| seq/s/gpu | 1.9970 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.997 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 51.64 |
| 激活 activations | 283.01 |
| NCCL / 其他       | 4.20 |
| **合计**          | **345.47** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=9
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 22.0 TB/s |
| BF16/FP16 TFLOPS | 8750 TFLOPS |
| FP8 TFLOPS | 17500 TFLOPS |
| FP4 TFLOPS | 50000 TFLOPS |
| TDP | 1600 W |
| SM 架构版本 | 110 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 1800 GB/s |
| 节点间单 GPU 带宽 | 1800 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4506.333 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2471.884 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 188.582 ms |
| MFU(Σ sol_math / 每步实测) | 96.57% |
| MBU(Σ sol_mem / 每步实测)  | 7.37% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 51.64 |
| 激活 activations  | 283.01 |
| NCCL / 其他        | 4.20 |
| **合计**           | **345.47** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1741.283 | 68.0% | 1 |
| Attention | 486.635 | 19.0% | 5 |
| MoE 计算 | 163.509 | 6.4% | 1 |
| GEMM | 87.613 | 3.4% | 3 |
| Elementwise / Norm | 80.752 | 3.2% | 3 |
| **合计** | **2559.792** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |
| `tc_flops_fp8` | `17,500,000,000,000,000` |
| `tc_flops_float16` | `8,750,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `1,800,000,000,000` |
| `inter_bw_Bps` | `1.800e+12` |
| `inter_rack_bw_Bps` | `200000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3775.191 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **271232.0** |
| prefill tokens/s(单 prefill worker) | 271232.0 |
| seq/s(请求速率) | 4.238 |
| seq/s/gpu | 0.5300 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.530 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 11.47 |
| 激活 activations | 62.89 |
| NCCL / 其他       | 4.20 |
| **合计**          | **98.20** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=2
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2517 TFLOPS |
| FP8 TFLOPS | 5033 TFLOPS |
| FP4 TFLOPS | 10066 TFLOPS |
| TDP | 750 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 538 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 3775.191 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2217.933 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 117.561 ms |
| MFU(Σ sol_math / 每步实测) | 97.66% |
| MBU(Σ sol_mem / 每步实测)  | 5.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 11.47 |
| 激活 activations  | 62.89 |
| NCCL / 其他        | 4.20 |
| **合计**           | **98.20** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1573.699 | 69.3% | 1 |
| Attention | 376.012 | 16.6% | 5 |
| MoE 计算 | 180.486 | 7.9% | 1 |
| GEMM | 91.595 | 4.0% | 3 |
| Elementwise / Norm | 49.349 | 2.2% | 3 |
| **合计** | **2271.140** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `tc_flops_fp8` | `5,033,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `interconnect_topology` | `fullmesh` |
| `alltoall_bw_intra_Bps` | `537500.00M` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.7` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 21828.148 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15890.478 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 658.695 ms |
| MFU(Σ sol_math / 每步实测) | 98.69% |
| MBU(Σ sol_mem / 每步实测)  | 4.09% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.31** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12426.184 | 77.2% | 1 |
| Attention | 1431.521 | 8.9% | 5 |
| MoE 计算 | 1374.260 | 8.5% | 1 |
| GEMM | 674.264 | 4.2% | 3 |
| Elementwise / Norm | 195.828 | 1.2% | 3 |
| **合计** | **16102.056** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `28,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 128 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 425 TFLOPS |
| FP8 TFLOPS | 800 TFLOPS |
| FP4 TFLOPS | 1600 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 150 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 9707.187 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4844.112 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 310.083 ms |
| MFU(Σ sol_math / 每步实测) | 97.35% |
| MBU(Σ sol_mem / 每步实测)  | 6.23% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.50 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.89** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2818.056 | 56.6% | 1 |
| Attention | 1182.794 | 23.8% | 5 |
| MoE 计算 | 567.741 | 11.4% | 1 |
| GEMM | 284.044 | 5.7% | 3 |
| Elementwise / Norm | 123.372 | 2.5% | 3 |
| **合计** | **4976.006** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `tc_flops_fp8` | `800,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |
| `interconnect_topology` | `fullmesh` |
| `alltoall_bw_intra_Bps` | `150000.00M` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.7` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `4` |
| `domain_size` | `4` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 72 GiB |
| HBM 带宽 | 1.3 TB/s |
| BF16/FP16 TFLOPS | 274 TFLOPS |
| FP8 TFLOPS | 549 TFLOPS |
| FP4 TFLOPS | 1098 TFLOPS |
| TDP | 250 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 17251.038 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 10202.446 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 357.265 ms |
| MFU(Σ sol_math / 每步实测) | 98.51% |
| MBU(Σ sol_mem / 每步实测)  | 3.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **61.02** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7249.391 | 70.0% | 1 |
| Attention | 1723.561 | 16.6% | 5 |
| MoE 计算 | 827.309 | 8.0% | 1 |
| GEMM | 409.655 | 4.0% | 3 |
| Elementwise / Norm | 146.871 | 1.4% | 3 |
| **合计** | **10356.787** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `tc_flops_fp8` | `549,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `48,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 192 GiB |
| HBM 带宽 | 5.3 TB/s |
| BF16/FP16 TFLOPS | 203 TFLOPS |
| FP8 TFLOPS | 406 TFLOPS |
| TDP | 650 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 448 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 15944.674 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6584.916 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 125.276 ms |
| MFU(Σ sol_math / 每步实测) | 99.44% |
| MBU(Σ sol_mem / 每步实测)  | 1.89% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.31** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2330.628 | 35.2% | 5 |
| MoE 计算 | 2237.403 | 33.8% | 1 |
| GEMM | 1072.089 | 16.2% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 944.796 | 14.3% | 1 |
| Elementwise / Norm | 37.244 | 0.6% | 3 |
| **合计** | **6622.160** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |
| `interconnect_topology` | `fullmesh` |
| `alltoall_bw_intra_Bps` | `448000.00M` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.7` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 468 TFLOPS |
| FP8 TFLOPS | 1000 TFLOPS |
| FP4 TFLOPS | 2000 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 12788.822 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8871.038 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 300.667 ms |
| MFU(Σ sol_math / 每步实测) | 98.52% |
| MBU(Σ sol_mem / 每步实测)  | 3.34% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **61.02** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7249.391 | 80.5% | 1 |
| Attention | 946.235 | 10.5% | 5 |
| MoE 计算 | 454.193 | 5.0% | 1 |
| GEMM | 230.454 | 2.6% | 3 |
| Elementwise / Norm | 123.603 | 1.4% | 3 |
| **合计** | **9003.876** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `tc_flops_fp8` | `1,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `48,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 32 GiB |
| HBM 带宽 | 1.8 TB/s |
| BF16/FP16 TFLOPS | 419 TFLOPS |
| FP8 TFLOPS | 838 TFLOPS |
| FP4 TFLOPS | 1678 TFLOPS |
| TDP | 575 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 13816.014 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9183.065 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 266.758 ms |
| MFU(Σ sol_math / 每步实测) | 98.75% |
| MBU(Σ sol_mem / 每步实测)  | 2.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **61.02** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7249.391 | 78.0% | 1 |
| Attention | 1129.159 | 12.1% | 5 |
| MoE 计算 | 541.350 | 5.8% | 1 |
| GEMM | 269.810 | 2.9% | 3 |
| Elementwise / Norm | 109.664 | 1.2% | 3 |
| **合计** | **9299.373** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `tc_flops_fp8` | `838,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `48,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 24 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 21828.148 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15890.478 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 658.695 ms |
| MFU(Σ sol_math / 每步实测) | 98.69% |
| MBU(Σ sol_mem / 每步实测)  | 4.09% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.31** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12426.184 | 77.2% | 1 |
| Attention | 1431.521 | 8.9% | 5 |
| MoE 计算 | 1374.260 | 8.5% | 1 |
| GEMM | 674.264 | 4.2% | 3 |
| Elementwise / Norm | 195.828 | 1.2% | 3 |
| **合计** | **16102.056** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `28,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | ascend_950pr | h20_96gb | mi308x | h100_sxm | rtx4090_48gb | gb200 | rtx_pro_5000 | h200_sxm | gb300 | h800_sxm | l20 | b300_sxm | vera_rubin | rtx4090 | b200_sxm | rtx_pro_6000 | mi355x | rtx5090 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 128 GiB | 96 GiB | 192 GiB | 80 GiB | 48 GiB | 185 GiB | 72 GiB | 141 GiB | 278 GiB | 80 GiB | 48 GiB | 288 GiB | 288 GiB | 24 GiB | 180 GiB | 96 GiB | 288 GiB | 32 GiB | ascend_950pr=0.91×, h20_96gb=0.68×, mi308x=1.36×, h100_sxm=0.57×, rtx4090_48gb=0.34×, gb200=1.31×, rtx_pro_5000=0.51×, h200_sxm=1.00×, gb300=1.97×, h800_sxm=0.57×, l20=0.34×, b300_sxm=2.04×, vera_rubin=2.04×, rtx4090=0.17×, b200_sxm=1.28×, rtx_pro_6000=0.68×, mi355x=2.04×, rtx5090=0.23× |
| HBM 带宽 | 4.1 TB/s | 1.6 TB/s | 4.1 TB/s | 5.3 TB/s | 3.4 TB/s | 1.0 TB/s | 8.0 TB/s | 1.3 TB/s | 4.8 TB/s | 8.0 TB/s | 3.4 TB/s | 0.9 TB/s | 8.0 TB/s | 22.0 TB/s | 1.0 TB/s | 8.0 TB/s | 1.6 TB/s | 8.0 TB/s | 1.8 TB/s | ascend_950pr=0.39×, h20_96gb=1.00×, mi308x=1.29×, h100_sxm=0.82×, rtx4090_48gb=0.25×, gb200=1.95×, rtx_pro_5000=0.33×, h200_sxm=1.17×, gb300=1.95×, h800_sxm=0.82×, l20=0.21×, b300_sxm=1.95×, vera_rubin=5.37×, rtx4090=0.25×, b200_sxm=1.95×, rtx_pro_6000=0.39×, mi355x=1.95×, rtx5090=0.44× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 425 TFLOPS | 148 TFLOPS | 203 TFLOPS | 989 TFLOPS | 330 TFLOPS | 2500 TFLOPS | 274 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 239 TFLOPS | 2250 TFLOPS | 8750 TFLOPS | 330 TFLOPS | 2250 TFLOPS | 468 TFLOPS | 2517 TFLOPS | 419 TFLOPS | ascend_950pr=2.87×, h20_96gb=1.00×, mi308x=1.37×, h100_sxm=6.68×, rtx4090_48gb=2.23×, gb200=16.89×, rtx_pro_5000=1.85×, h200_sxm=6.68×, gb300=16.89×, h800_sxm=6.68×, l20=1.61×, b300_sxm=15.20×, vera_rubin=59.12×, rtx4090=2.23×, b200_sxm=15.20×, rtx_pro_6000=3.16×, mi355x=17.00×, rtx5090=2.83× |
| FP8 TFLOPS | 296 TFLOPS | 800 TFLOPS | 296 TFLOPS | 406 TFLOPS | 1978 TFLOPS | 661 TFLOPS | 5000 TFLOPS | 549 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 1979 TFLOPS | 478 TFLOPS | 4500 TFLOPS | 17500 TFLOPS | 661 TFLOPS | 4500 TFLOPS | 1000 TFLOPS | 5033 TFLOPS | 838 TFLOPS | ascend_950pr=2.70×, h20_96gb=1.00×, mi308x=1.37×, h100_sxm=6.68×, rtx4090_48gb=2.23×, gb200=16.89×, rtx_pro_5000=1.85×, h200_sxm=6.68×, gb300=16.89×, h800_sxm=6.69×, l20=1.61×, b300_sxm=15.20×, vera_rubin=59.12×, rtx4090=2.23×, b200_sxm=15.20×, rtx_pro_6000=3.38×, mi355x=17.00×, rtx5090=2.83× |
| FP4 TFLOPS | — | 1600 TFLOPS | — | — | — | — | 10000 TFLOPS | 1098 TFLOPS | — | 15000 TFLOPS | — | — | 13125 TFLOPS | 50000 TFLOPS | — | 9000 TFLOPS | 2000 TFLOPS | 10066 TFLOPS | 1678 TFLOPS | ascend_950pr=—, h20_96gb=—, mi308x=—, h100_sxm=—, rtx4090_48gb=—, gb200=—, rtx_pro_5000=—, h200_sxm=—, gb300=—, h800_sxm=—, l20=—, b300_sxm=—, vera_rubin=—, rtx4090=—, b200_sxm=—, rtx_pro_6000=—, mi355x=—, rtx5090=— |
| TDP | 400 W | 600 W | 500 W | 650 W | 700 W | 450 W | 1200 W | 250 W | 700 W | 1400 W | 700 W | 275 W | 1400 W | 1600 W | 450 W | 1000 W | 600 W | 750 W | 575 W | ascend_950pr=1.50×, h20_96gb=1.25×, mi308x=1.62×, h100_sxm=1.75×, rtx4090_48gb=1.12×, gb200=3.00×, rtx_pro_5000=0.62×, h200_sxm=1.75×, gb300=3.50×, h800_sxm=1.75×, l20=0.69×, b300_sxm=3.50×, vera_rubin=4.00×, rtx4090=1.12×, b200_sxm=2.50×, rtx_pro_6000=1.50×, mi355x=1.88×, rtx5090=1.44× |
| SM 架构版本 | 90 | 0 | 90 | 0 | 90 | 89 | 100 | 100 | 90 | 103 | 90 | 89 | 103 | 110 | 89 | 100 | 100 | 0 | 100 | — |
| 每节点 GPU 数 | 8 | 4 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 150 GB/s | 450 GB/s | 448 GB/s | 450 GB/s | 28 GB/s | 900 GB/s | 48 GB/s | 450 GB/s | 900 GB/s | 200 GB/s | 25 GB/s | 900 GB/s | 1800 GB/s | 28 GB/s | 900 GB/s | 48 GB/s | 538 GB/s | 48 GB/s | ascend_950pr=0.33×, h20_96gb=1.00×, mi308x=1.00×, h100_sxm=1.00×, rtx4090_48gb=0.06×, gb200=2.00×, rtx_pro_5000=0.11×, h200_sxm=1.00×, gb300=2.00×, h800_sxm=0.44×, l20=0.06×, b300_sxm=2.00×, vera_rubin=4.00×, rtx4090=0.06×, b200_sxm=2.00×, rtx_pro_6000=0.11×, mi355x=1.19×, rtx5090=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 1800 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | ascend_950pr=1.00×, h20_96gb=1.00×, mi308x=1.00×, h100_sxm=1.00×, rtx4090_48gb=1.00×, gb200=18.00×, rtx_pro_5000=1.00×, h200_sxm=1.00×, gb300=18.00×, h800_sxm=1.00×, l20=1.00×, b300_sxm=2.00×, vera_rubin=36.00×, rtx4090=1.00×, b200_sxm=2.00×, rtx_pro_6000=1.00×, mi355x=1.00×, rtx5090=1.00× |
| 互联拓扑 | nvswitch | fullmesh | nvswitch | fullmesh | nvswitch | pcie | nvswitch | pcie | nvswitch | nvswitch | nvswitch | pcie | nvswitch | nvswitch | pcie | nvswitch | pcie | fullmesh | pcie | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 128 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | ascend_950pr=1.00×, h20_96gb=1.00×, mi308x=1.00×, h100_sxm=1.00×, rtx4090_48gb=0.50×, gb200=1.00×, rtx_pro_5000=1.00×, h200_sxm=1.00×, gb300=1.00×, h800_sxm=1.00×, l20=0.50×, b300_sxm=2.00×, vera_rubin=2.00×, rtx4090=0.50×, b200_sxm=2.00×, rtx_pro_6000=1.00×, mi355x=1.00×, rtx5090=1.00× |

## 端到端对比

| 指标 | h20 | ascend_950pr | h20_96gb | mi308x | h100_sxm | rtx4090_48gb | gb200 | rtx_pro_5000 | h200_sxm | gb300 | h800_sxm | l20 | b300_sxm | vera_rubin | rtx4090 | b200_sxm | rtx_pro_6000 | mi355x | rtx5090 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **8** | **10** | **8** | **10** | **29** | **2** | **64** | **4** | **29** | **64** | **17** | **2** | **64** | **64** | **1** | **64** | **4** | **42** | **4** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 64 | 40 | 64 | 80 | 232 | 16 | 4096 | 32 | 232 | 4096 | 136 | 16 | 512 | 4096 | 8 | 512 | 32 | 336 | 32 | — |
| TTFT | 4480.802 ms | 4675.171 ms | 4480.802 ms | 4560.002 ms | 4944.553 ms | 3558.594 ms | 4302.529 ms | 4288.754 ms | 4899.021 ms | 4079.638 ms | 4954.753 ms | 4093.340 ms | 4187.128 ms | 1851.211 ms | 1783.624 ms | 4420.633 ms | 4007.657 ms | 4918.455 ms | 4067.117 ms | ascend_950pr=1.04×, h20_96gb=1.00×, mi308x=1.02×, h100_sxm=1.10×, rtx4090_48gb=0.79×, gb200=0.96×, rtx_pro_5000=0.96×, h200_sxm=1.09×, gb300=0.91×, h800_sxm=1.11×, l20=0.91×, b300_sxm=0.93×, vera_rubin=0.41×, rtx4090=0.40×, b200_sxm=0.99×, rtx_pro_6000=0.89×, mi355x=1.10×, rtx5090=0.91×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | ascend_950pr=—, h20_96gb=—, mi308x=—, h100_sxm=—, rtx4090_48gb=—, gb200=—, rtx_pro_5000=—, h200_sxm=—, gb300=—, h800_sxm=—, l20=—, b300_sxm=—, vera_rubin=—, rtx4090=—, b200_sxm=—, rtx_pro_6000=—, mi355x=—, rtx5090=—  (越低越好) |
| tokens/s/gpu | 1.785 | 2.139 | 1.785 | 2.193 | 5.865 | 0.562 | 14.875 | 0.933 | 5.920 | 15.688 | 3.431 | 0.489 | 15.285 | 34.572 | 0.561 | 14.478 | 0.998 | 8.539 | 0.983 | ascend_950pr=1.20×, h20_96gb=1.00×, mi308x=1.23×, h100_sxm=3.29×, rtx4090_48gb=0.31×, gb200=8.33×, rtx_pro_5000=0.52×, h200_sxm=3.32×, gb300=8.79×, h800_sxm=1.92×, l20=0.27×, b300_sxm=8.56×, vera_rubin=19.37×, rtx4090=0.31×, b200_sxm=8.11×, rtx_pro_6000=0.56×, mi355x=4.78×, rtx5090=0.55×  (越高越好) |
| Σ sol_math(SDK 口径) | 2757.997 ms | 2335.232 ms | 2757.997 ms | 2750.675 ms | 2688.486 ms | 1820.198 ms | 2135.312 ms | 2148.062 ms | 2688.486 ms | 1956.999 ms | 2603.139 ms | 2108.122 ms | 2013.763 ms | 896.895 ms | 911.039 ms | 2200.567 ms | 1997.396 ms | 2447.778 ms | 2032.530 ms | ascend_950pr=0.85×, h20_96gb=1.00×, mi308x=1.00×, h100_sxm=0.97×, rtx4090_48gb=0.66×, gb200=0.77×, rtx_pro_5000=0.78×, h200_sxm=0.97×, gb300=0.71×, h800_sxm=0.94×, l20=0.76×, b300_sxm=0.73×, vera_rubin=0.33×, rtx4090=0.33×, b200_sxm=0.80×, rtx_pro_6000=0.72×, mi355x=0.89×, rtx5090=0.74×  (越低越好) |
| Σ sol_mem(SDK 口径) | 85.263 ms | 202.193 ms | 85.263 ms | 80.787 ms | 350.700 ms | 112.883 ms | 230.897 ms | 100.386 ms | 244.759 ms | 230.897 ms | 209.929 ms | 131.696 ms | 232.643 ms | 83.962 ms | 73.896 ms | 232.643 ms | 84.483 ms | 153.525 ms | 74.955 ms | ascend_950pr=2.37×, h20_96gb=1.00×, mi308x=0.95×, h100_sxm=4.11×, rtx4090_48gb=1.32×, gb200=2.71×, rtx_pro_5000=1.18×, h200_sxm=2.87×, gb300=2.71×, h800_sxm=2.46×, l20=1.54×, b300_sxm=2.73×, vera_rubin=0.98×, rtx4090=0.87×, b200_sxm=2.73×, rtx_pro_6000=0.99×, mi355x=1.80×, rtx5090=0.88×  (越低越好) |
| MFU | 72.36 % | 53.52 % | 72.36 % | 69.64 % | 58.70 % | 52.30 % | 53.60 % | 52.32 % | 59.29 % | 52.04 % | 54.92 % | 52.88 % | 52.54 % | 51.03 % | 52.27 % | 54.11 % | 51.14 % | 51.98 % | 51.51 % | ascend_950pr=0.74×, h20_96gb=1.00×, mi308x=0.96×, h100_sxm=0.81×, rtx4090_48gb=0.72×, gb200=0.74×, rtx_pro_5000=0.72×, h200_sxm=0.82×, gb300=0.72×, h800_sxm=0.76×, l20=0.73×, b300_sxm=0.73×, vera_rubin=0.71×, rtx4090=0.72×, b200_sxm=0.75×, rtx_pro_6000=0.71×, mi355x=0.72×, rtx5090=0.71×  (越高越好) |
| MBU | 2.24 % | 4.63 % | 2.24 % | 2.05 % | 7.66 % | 3.24 % | 5.80 % | 2.45 % | 5.40 % | 6.14 % | 4.43 % | 3.30 % | 6.07 % | 4.78 % | 4.24 % | 5.72 % | 2.16 % | 3.26 % | 1.90 % | ascend_950pr=2.07×, h20_96gb=1.00×, mi308x=0.91×, h100_sxm=3.42×, rtx4090_48gb=1.45×, gb200=2.59×, rtx_pro_5000=1.09×, h200_sxm=2.41×, gb300=2.74×, h800_sxm=1.98×, l20=1.48×, b300_sxm=2.71×, vera_rubin=2.14×, rtx4090=1.90×, b200_sxm=2.56×, rtx_pro_6000=0.97×, mi355x=1.46×, rtx5090=0.85×  (越高越好) |
| 显存合计 / 容量 | 56.7 / 141 GiB (✅) | 61.9 / 128 GiB (✅) | 56.7 / 96 GiB (✅) | 61.4 / 192 GiB (✅) | 105.5 / 80 GiB (✅) | 42.8 / 48 GiB (✅) | 159.6 / 185 GiB (✅) | 33.1 / 72 GiB (✅) | 105.5 / 141 GiB (✅) | 159.6 / 278 GiB (✅) | 77.6 / 80 GiB (✅) | 42.8 / 48 GiB (✅) | 172.6 / 288 GiB (✅) | 159.6 / 288 GiB (✅) | 40.5 / 24 GiB (❌ OOM) | 172.6 / 180 GiB (✅) | 33.1 / 96 GiB (✅) | 121.4 / 288 GiB (✅) | 33.1 / 32 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | ascend_950pr | h20_96gb | mi308x | h100_sxm | rtx4090_48gb | gb200 | rtx_pro_5000 | h200_sxm | gb300 | h800_sxm | l20 | b300_sxm | vera_rubin | rtx4090 | b200_sxm | rtx_pro_6000 | mi355x | rtx5090 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | max_bs=8  TPOT=4480.80ms  tok/s/gpu=57132.0 | max_bs=10  TPOT=4675.17ms  tok/s/gpu=34224.0 | — | — | — | max_bs=8  TPOT=4480.80ms  tok/s/gpu=57132.0 | max_bs=10  TPOT=4560.00ms  tok/s/gpu=70176.0 | max_bs=29  TPOT=4944.55ms  tok/s/gpu=187680.0 | max_bs=2  TPOT=3558.59ms  tok/s/gpu=17984.0 | max_bs=64  TPOT=4302.53ms  tok/s/gpu=3807992.0 | max_bs=4  TPOT=4288.75ms  tok/s/gpu=29844.0 | max_bs=29  TPOT=4899.02ms  tok/s/gpu=189424.0 | max_bs=64  TPOT=4079.64ms  tok/s/gpu=4016044.0 | max_bs=17  TPOT=4954.75ms  tok/s/gpu=109792.0 | max_bs=2  TPOT=4093.34ms  tok/s/gpu=15636.0 | max_bs=64  TPOT=4187.13ms  tok/s/gpu=489120.0 | max_bs=64  TPOT=1851.21ms  tok/s/gpu=8850424.0 | — | max_bs=64  TPOT=4420.63ms  tok/s/gpu=463284.0 | max_bs=4  TPOT=4007.66ms  tok/s/gpu=31940.0 | max_bs=42  TPOT=4918.45ms  tok/s/gpu=273256.0 | max_bs=4  TPOT=4067.12ms  tok/s/gpu=31472.0 |

## 大类耗时对比

| 算子大类 | h20 | ascend_950pr | h20_96gb | mi308x | h100_sxm | rtx4090_48gb | gb200 | rtx_pro_5000 | h200_sxm | gb300 | h800_sxm | l20 | b300_sxm | vera_rubin | rtx4090 | b200_sxm | rtx_pro_6000 | mi355x | rtx5090 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 776.828 ms | 3523.979 ms | 776.828 ms | 1182.405 ms | 2806.131 ms | 3109.836 ms | 3096.031 ms | 3627.515 ms | 2806.131 ms | 3096.031 ms | 3699.990 ms | 3482.565 ms | 3096.031 ms | 1549.896 ms | 1556.798 ms | 3096.031 ms | 3627.515 ms | 4129.785 ms | 3627.515 ms | +2747.152 ms | 4.54× |
| MoE 计算 | 1918.044 ms | 443.548 ms | 1918.044 ms | 1747.971 ms | 1040.476 ms | 214.728 ms | 454.193 ms | 258.534 ms | 1040.476 ms | 302.795 ms | 609.626 ms | 296.936 ms | 346.052 ms | 90.839 ms | 107.364 ms | 504.659 ms | 141.935 ms | 296.110 ms | 169.172 ms | -1474.496 ms | 0.23× |
| GEMM | 919.063 ms | 221.938 ms | 919.063 ms | 837.569 ms | 508.559 ms | 105.931 ms | 230.378 ms | 128.086 ms | 503.356 ms | 158.884 ms | 297.990 ms | 144.958 ms | 179.311 ms | 48.677 ms | 53.261 ms | 254.209 ms | 72.075 ms | 150.268 ms | 84.837 ms | -697.125 ms | 0.24× |
| Attention | 166.723 ms | 77.231 ms | 166.723 ms | 151.959 ms | 90.545 ms | 18.866 ms | 79.079 ms | 45.111 ms | 90.545 ms | 79.079 ms | 53.145 ms | 26.002 ms | 87.840 ms | 22.755 ms | 9.546 ms | 87.840 ms | 24.868 ms | 51.634 ms | 29.631 ms | -89.492 ms | 0.46× |
| Elementwise / Norm | 30.658 ms | 96.951 ms | 30.658 ms | 29.664 ms | 134.066 ms | 31.165 ms | 123.939 ms | 46.464 ms | 93.738 ms | 123.939 ms | 78.825 ms | 36.265 ms | 123.939 ms | 45.429 ms | 15.866 ms | 123.939 ms | 39.193 ms | 81.530 ms | 34.837 ms | +66.293 ms | 3.16× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **1.8**,`ascend_950pr` = **2.1**,后者高 **1.20×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `ascend_950pr` ms(占比) |
|---|---|---|
| MoE 计算 | 1918.044  (50.3%) | 443.548  (10.2%) |
| GEMM | 919.063  (24.1%) | 221.938  (5.1%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 776.828  (20.4%) | 3523.979  (80.8%) |
| Attention | 166.723  (4.4%) | 77.231  (1.8%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **1918.04 ms**,占 50%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`ascend_950pr` = 8.000e+14(差 **2.70×**)。  若 `h20` 拥有 `ascend_950pr` 的 tc_flops,这段延时会降到 ≈ 709.68 ms(省 1208.37 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **919.06 ms**,占 24%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`ascend_950pr` = 8.000e+14(差 **2.70×**)。  若 `h20` 拥有 `ascend_950pr` 的 tc_flops,这段延时会降到 ≈ 340.05 ms(省 579.01 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **776.83 ms**,占 20%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`ascend_950pr` = 8.000e+14(差 **2.70×**)。  若 `h20` 拥有 `ascend_950pr` 的 tc_flops,这段延时会降到 ≈ 287.43 ms(省 489.40 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**8**

### 在 max_bs=8 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4480.802 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **57132.0** |
| prefill tokens/s(单 prefill worker) | 57132.0 |
| seq/s(请求速率) | 14.283 |
| seq/s/gpu | 1.7850 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.785 |

### 在 max_bs=8 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 2.87 |
| 激活 activations | 15.72 |
| NCCL / 其他       | 4.20 |
| **合计**          | **56.72** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=8 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=8
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 400 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4480.802 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2757.997 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 85.263 ms |
| MFU(Σ sol_math / 每步实测) | 72.36% |
| MBU(Σ sol_mem / 每步实测)  | 2.24% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **56.72** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1918.044 | 50.3% | 1 |
| GEMM | 919.063 | 24.1% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 776.828 | 20.4% | 1 |
| Attention | 166.723 | 4.4% | 5 |
| Elementwise / Norm | 30.658 | 0.8% | 3 |
| **合计** | **3811.315** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.744135` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.785262` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00132982` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.785262` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**10**

### 在 max_bs=10 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4675.171 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **34224.0** |
| prefill tokens/s(单 prefill worker) | 34224.0 |
| seq/s(请求速率) | 8.556 |
| seq/s/gpu | 2.1390 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.139 |

### 在 max_bs=10 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.50 |
| KV cache         | 3.59 |
| 激活 activations | 19.65 |
| NCCL / 其他       | 4.20 |
| **合计**          | **61.94** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=10 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=1, BS=10
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 128 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 425 TFLOPS |
| FP8 TFLOPS | 800 TFLOPS |
| FP4 TFLOPS | 1600 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 150 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4675.171 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2335.232 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 202.193 ms |
| MFU(Σ sol_math / 每步实测) | 53.52% |
| MBU(Σ sol_mem / 每步实测)  | 4.63% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.50 |
| KV cache          | 3.59 |
| 激活 activations  | 19.65 |
| NCCL / 其他        | 4.20 |
| **合计**           | **61.94** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3523.979 | 80.8% | 1 |
| MoE 计算 | 443.548 | 10.2% | 1 |
| GEMM | 221.938 | 5.1% | 3 |
| Elementwise / Norm | 96.951 | 2.2% | 3 |
| Attention | 77.231 | 1.8% | 5 |
| **合计** | **4363.647** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `tc_flops_fp8` | `800,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |
| `interconnect_topology` | `fullmesh` |
| `alltoall_bw_intra_Bps` | `150000.00M` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.7` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `4` |
| `domain_size` | `4` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.781679` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79534` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00339883` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.79534` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**8**

### 在 max_bs=8 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4480.802 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **57132.0** |
| prefill tokens/s(单 prefill worker) | 57132.0 |
| seq/s(请求速率) | 14.283 |
| seq/s/gpu | 1.7850 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.785 |

### 在 max_bs=8 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 2.87 |
| 激活 activations | 15.72 |
| NCCL / 其他       | 4.20 |
| **合计**          | **56.72** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=8 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=8
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 500 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4480.802 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2757.997 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 85.263 ms |
| MFU(Σ sol_math / 每步实测) | 72.36% |
| MBU(Σ sol_mem / 每步实测)  | 2.24% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **56.72** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1918.044 | 50.3% | 1 |
| GEMM | 919.063 | 24.1% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 776.828 | 20.4% | 1 |
| Attention | 166.723 | 4.4% | 5 |
| Elementwise / Norm | 30.658 | 0.8% | 3 |
| **合计** | **3811.315** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.744135` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.785262` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00132982` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.785262` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**10**

### 在 max_bs=10 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4560.002 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **70176.0** |
| prefill tokens/s(单 prefill worker) | 70176.0 |
| seq/s(请求速率) | 17.544 |
| seq/s/gpu | 2.1930 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.193 |

### 在 max_bs=10 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 3.59 |
| 激活 activations | 19.65 |
| NCCL / 其他       | 4.20 |
| **合计**          | **61.37** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=10 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=10
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 192 GiB |
| HBM 带宽 | 5.3 TB/s |
| BF16/FP16 TFLOPS | 203 TFLOPS |
| FP8 TFLOPS | 406 TFLOPS |
| TDP | 650 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 448 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4560.002 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2750.675 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 80.787 ms |
| MFU(Σ sol_math / 每步实测) | 69.64% |
| MBU(Σ sol_mem / 每步实测)  | 2.05% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 3.59 |
| 激活 activations  | 19.65 |
| NCCL / 其他        | 4.20 |
| **合计**           | **61.37** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1747.971 | 44.3% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1182.405 | 29.9% | 1 |
| GEMM | 837.569 | 21.2% | 3 |
| Attention | 151.959 | 3.8% | 5 |
| Elementwise / Norm | 29.664 | 0.8% | 3 |
| **合计** | **3949.569** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |
| `interconnect_topology` | `fullmesh` |
| `alltoall_bw_intra_Bps` | `448000.00M` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.7` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.742365` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.784768` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00102911` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.784768` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**29**

### 在 max_bs=29 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4944.553 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **187680.0** |
| prefill tokens/s(单 prefill worker) | 187680.0 |
| seq/s(请求速率) | 46.920 |
| seq/s/gpu | 5.8650 |
| tokens/s/gpu(SDK 口径,仅首 token) | 5.865 |

### 在 max_bs=29 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 10.40 |
| 激活 activations | 56.99 |
| NCCL / 其他       | 4.20 |
| **合计**          | **105.53** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=29 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=29
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4944.553 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 5.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2688.486 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 350.700 ms |
| MFU(Σ sol_math / 每步实测) | 58.70% |
| MBU(Σ sol_mem / 每步实测)  | 7.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 10.40 |
| 激活 activations  | 56.99 |
| NCCL / 其他        | 4.20 |
| **合计**           | **105.53** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2806.131 | 61.3% | 1 |
| MoE 计算 | 1040.476 | 22.7% | 1 |
| GEMM | 508.559 | 11.1% | 3 |
| Elementwise / Norm | 134.066 | 2.9% | 3 |
| Attention | 90.545 | 2.0% | 5 |
| **合计** | **4579.776** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786688` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79663` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00162693` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.79663` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3558.594 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **17984.0** |
| prefill tokens/s(单 prefill worker) | 17984.0 |
| seq/s(请求速率) | 4.496 |
| seq/s/gpu | 0.5620 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.562 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 0.72 |
| 激活 activations | 3.93 |
| NCCL / 其他       | 4.20 |
| **合计**          | **42.78** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=2
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 3558.594 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1820.198 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 112.883 ms |
| MFU(Σ sol_math / 每步实测) | 52.30% |
| MBU(Σ sol_mem / 每步实测)  | 3.24% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 0.72 |
| 激活 activations  | 3.93 |
| NCCL / 其他        | 4.20 |
| **合计**           | **42.78** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3109.836 | 89.3% | 1 |
| MoE 计算 | 214.728 | 6.2% | 1 |
| GEMM | 105.931 | 3.0% | 3 |
| Elementwise / Norm | 31.165 | 0.9% | 3 |
| Attention | 18.866 | 0.5% | 5 |
| **合计** | **3480.526** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `28,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.744998` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.785502` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00538154` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.785502` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4302.529 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **3807992.0** |
| prefill tokens/s(单 prefill worker) | 3807992.0 |
| seq/s(请求速率) | 951.998 |
| seq/s/gpu | 14.8750 |
| tokens/s/gpu(SDK 口径,仅首 token) | 14.875 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 22.95 |
| 激活 activations | 125.78 |
| NCCL / 其他       | 4.20 |
| **合计**          | **159.56** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=64
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 185 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 10000 TFLOPS |
| TDP | 1200 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4302.529 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 14.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2135.312 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 230.897 ms |
| MFU(Σ sol_math / 每步实测) | 53.60% |
| MBU(Σ sol_mem / 每步实测)  | 5.80% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 22.95 |
| 激活 activations  | 125.78 |
| NCCL / 其他        | 4.20 |
| **合计**           | **159.56** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3096.031 | 77.7% | 1 |
| MoE 计算 | 454.193 | 11.4% | 1 |
| GEMM | 230.378 | 5.8% | 3 |
| Elementwise / Norm | 123.939 | 3.1% | 3 |
| Attention | 79.079 | 2.0% | 5 |
| **合计** | **3983.619** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `tc_flops_fp8` | `5,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `900000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.785615` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796355` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796355` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4288.754 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **29844.0** |
| prefill tokens/s(单 prefill worker) | 29844.0 |
| seq/s(请求速率) | 7.461 |
| seq/s/gpu | 0.9330 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.933 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 1.43 |
| 激活 activations | 7.86 |
| NCCL / 其他       | 4.20 |
| **合计**          | **33.13** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=4
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 72 GiB |
| HBM 带宽 | 1.3 TB/s |
| BF16/FP16 TFLOPS | 274 TFLOPS |
| FP8 TFLOPS | 549 TFLOPS |
| FP4 TFLOPS | 1098 TFLOPS |
| TDP | 250 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4288.754 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2148.062 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 100.386 ms |
| MFU(Σ sol_math / 每步实测) | 52.32% |
| MBU(Σ sol_mem / 每步实测)  | 2.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 1.43 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **33.13** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3627.515 | 88.4% | 1 |
| MoE 计算 | 258.534 | 6.3% | 1 |
| GEMM | 128.086 | 3.1% | 3 |
| Elementwise / Norm | 46.464 | 1.1% | 3 |
| Attention | 45.111 | 1.1% | 5 |
| **合计** | **4105.710** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `tc_flops_fp8` | `549,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `48,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.762472` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.790276` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.790276` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**29**

### 在 max_bs=29 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4899.021 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **189424.0** |
| prefill tokens/s(单 prefill worker) | 189424.0 |
| seq/s(请求速率) | 47.356 |
| seq/s/gpu | 5.9200 |
| tokens/s/gpu(SDK 口径,仅首 token) | 5.920 |

### 在 max_bs=29 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 10.40 |
| 激活 activations | 56.99 |
| NCCL / 其他       | 4.20 |
| **合计**          | **105.53** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=29 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=29
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.8 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4899.021 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 5.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2688.486 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 244.759 ms |
| MFU(Σ sol_math / 每步实测) | 59.29% |
| MBU(Σ sol_mem / 每步实测)  | 5.40% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 10.40 |
| 激活 activations  | 56.99 |
| NCCL / 其他        | 4.20 |
| **合计**           | **105.53** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2806.131 | 61.9% | 1 |
| MoE 计算 | 1040.476 | 22.9% | 1 |
| GEMM | 503.356 | 11.1% | 3 |
| Elementwise / Norm | 93.738 | 2.1% | 3 |
| Attention | 90.545 | 2.0% | 5 |
| **合计** | **4534.245** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.781063` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79518` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00113616` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.79518` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4079.638 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **4016044.0** |
| prefill tokens/s(单 prefill worker) | 4016044.0 |
| seq/s(请求速率) | 1004.011 |
| seq/s/gpu | 15.6880 |
| tokens/s/gpu(SDK 口径,仅首 token) | 15.688 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 22.95 |
| 激活 activations | 125.78 |
| NCCL / 其他       | 4.20 |
| **合计**          | **159.56** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=64
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 278 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 15000 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4079.638 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 15.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1956.999 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 230.897 ms |
| MFU(Σ sol_math / 每步实测) | 52.04% |
| MBU(Σ sol_mem / 每步实测)  | 6.14% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 22.95 |
| 激活 activations  | 125.78 |
| NCCL / 其他        | 4.20 |
| **合计**           | **159.56** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3096.031 | 82.3% | 1 |
| MoE 计算 | 302.795 | 8.1% | 1 |
| GEMM | 158.884 | 4.2% | 3 |
| Elementwise / Norm | 123.939 | 3.3% | 3 |
| Attention | 79.079 | 2.1% | 5 |
| **合计** | **3760.728** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `tc_flops_fp8` | `5,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `900000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.785615` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796355` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796355` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**17**

### 在 max_bs=17 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4954.753 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **109792.0** |
| prefill tokens/s(单 prefill worker) | 109792.0 |
| seq/s(请求速率) | 27.448 |
| seq/s/gpu | 3.4310 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.431 |

### 在 max_bs=17 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 6.10 |
| 激活 activations | 33.41 |
| NCCL / 其他       | 4.20 |
| **合计**          | **77.64** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=17 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=17
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1979 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 200 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4954.753 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2603.139 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 209.929 ms |
| MFU(Σ sol_math / 每步实测) | 54.92% |
| MBU(Σ sol_mem / 每步实测)  | 4.43% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 6.10 |
| 激活 activations  | 33.41 |
| NCCL / 其他        | 4.20 |
| **合计**           | **77.64** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3699.990 | 78.1% | 1 |
| MoE 计算 | 609.626 | 12.9% | 1 |
| GEMM | 297.990 | 6.3% | 3 |
| Elementwise / Norm | 78.825 | 1.7% | 3 |
| Attention | 53.145 | 1.1% | 5 |
| **合计** | **4739.576** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `200,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.777555` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.794268` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00162693` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.794268` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4093.340 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **15636.0** |
| prefill tokens/s(单 prefill worker) | 15636.0 |
| seq/s(请求速率) | 3.909 |
| seq/s/gpu | 0.4890 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.489 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 0.72 |
| 激活 activations | 3.93 |
| NCCL / 其他       | 4.20 |
| **合计**          | **42.78** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=2
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 0.9 TB/s |
| BF16/FP16 TFLOPS | 239 TFLOPS |
| FP8 TFLOPS | 478 TFLOPS |
| TDP | 275 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 25 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4093.340 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2108.122 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 131.696 ms |
| MFU(Σ sol_math / 每步实测) | 52.88% |
| MBU(Σ sol_mem / 每步实测)  | 3.30% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 0.72 |
| 激活 activations  | 3.93 |
| NCCL / 其他        | 4.20 |
| **合计**           | **42.78** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3482.565 | 87.4% | 1 |
| MoE 计算 | 296.936 | 7.4% | 1 |
| GEMM | 144.958 | 3.6% | 3 |
| Elementwise / Norm | 36.265 | 0.9% | 3 |
| Attention | 26.002 | 0.7% | 5 |
| **合计** | **3986.726** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `25,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.752388` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.787541` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00627144` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.787541` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4187.128 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **489120.0** |
| prefill tokens/s(单 prefill worker) | 489120.0 |
| seq/s(请求速率) | 122.280 |
| seq/s/gpu | 15.2850 |
| tokens/s/gpu(SDK 口径,仅首 token) | 15.285 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 22.95 |
| 激活 activations | 125.78 |
| NCCL / 其他       | 4.20 |
| **合计**          | **172.57** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=64
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 13125 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4187.128 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 15.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2013.763 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 232.643 ms |
| MFU(Σ sol_math / 每步实测) | 52.54% |
| MBU(Σ sol_mem / 每步实测)  | 6.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 22.95 |
| 激活 activations  | 125.78 |
| NCCL / 其他        | 4.20 |
| **合计**           | **172.57** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3096.031 | 80.8% | 1 |
| MoE 计算 | 346.052 | 9.0% | 1 |
| GEMM | 179.311 | 4.7% | 3 |
| Elementwise / Norm | 123.939 | 3.2% | 3 |
| Attention | 87.840 | 2.3% | 5 |
| **合计** | **3833.172** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `tc_flops_fp8` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `100000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.785615` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796355` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796355` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 1851.211 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **8850424.0** |
| prefill tokens/s(单 prefill worker) | 8850424.0 |
| seq/s(请求速率) | 2212.606 |
| seq/s/gpu | 34.5720 |
| tokens/s/gpu(SDK 口径,仅首 token) | 34.572 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 22.95 |
| 激活 activations | 125.78 |
| NCCL / 其他       | 4.20 |
| **合计**          | **159.56** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=64
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 22.0 TB/s |
| BF16/FP16 TFLOPS | 8750 TFLOPS |
| FP8 TFLOPS | 17500 TFLOPS |
| FP4 TFLOPS | 50000 TFLOPS |
| TDP | 1600 W |
| SM 架构版本 | 110 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 1800 GB/s |
| 节点间单 GPU 带宽 | 1800 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 1851.211 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 34.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 896.895 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 83.962 ms |
| MFU(Σ sol_math / 每步实测) | 51.03% |
| MBU(Σ sol_mem / 每步实测)  | 4.78% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 22.95 |
| 激活 activations  | 125.78 |
| NCCL / 其他        | 4.20 |
| **合计**           | **159.56** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1549.896 | 88.2% | 1 |
| MoE 计算 | 90.839 | 5.2% | 1 |
| GEMM | 48.677 | 2.8% | 3 |
| Elementwise / Norm | 45.429 | 2.6% | 3 |
| Attention | 22.755 | 1.3% | 5 |
| **合计** | **1757.596** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |
| `tc_flops_fp8` | `17,500,000,000,000,000` |
| `tc_flops_float16` | `8,750,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `1,800,000,000,000` |
| `inter_bw_Bps` | `1.800e+12` |
| `inter_rack_bw_Bps` | `200000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.761648` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.790054` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000248165` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.790054` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 24 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 1783.624 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 911.039 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 73.896 ms |
| MFU(Σ sol_math / 每步实测) | 52.27% |
| MBU(Σ sol_mem / 每步实测)  | 4.24% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 0.36 |
| 激活 activations  | 1.97 |
| NCCL / 其他        | 4.20 |
| **合计**           | **40.45** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1556.798 | 89.3% | 1 |
| MoE 计算 | 107.364 | 6.2% | 1 |
| GEMM | 53.261 | 3.1% | 3 |
| Elementwise / Norm | 15.866 | 0.9% | 3 |
| Attention | 9.546 | 0.5% | 5 |
| **合计** | **1742.836** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `28,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.697073` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.77152` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00538154` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.77152` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4420.633 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **463284.0** |
| prefill tokens/s(单 prefill worker) | 463284.0 |
| seq/s(请求速率) | 115.821 |
| seq/s/gpu | 14.4780 |
| tokens/s/gpu(SDK 口径,仅首 token) | 14.478 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 22.95 |
| 激活 activations | 125.78 |
| NCCL / 其他       | 4.20 |
| **合计**          | **172.57** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=64
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 180 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 9000 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4420.633 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 14.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2200.567 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 232.643 ms |
| MFU(Σ sol_math / 每步实测) | 54.11% |
| MBU(Σ sol_mem / 每步实测)  | 5.72% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 22.95 |
| 激活 activations  | 125.78 |
| NCCL / 其他        | 4.20 |
| **合计**           | **172.57** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3096.031 | 76.1% | 1 |
| MoE 计算 | 504.659 | 12.4% | 1 |
| GEMM | 254.209 | 6.3% | 3 |
| Elementwise / Norm | 123.939 | 3.0% | 3 |
| Attention | 87.840 | 2.2% | 5 |
| **合计** | **4066.677** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `tc_flops_fp8` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `100000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.785615` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796355` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796355` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4007.657 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **31940.0** |
| prefill tokens/s(单 prefill worker) | 31940.0 |
| seq/s(请求速率) | 7.985 |
| seq/s/gpu | 0.9980 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.998 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 1.43 |
| 激活 activations | 7.86 |
| NCCL / 其他       | 4.20 |
| **合计**          | **33.13** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=4
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 468 TFLOPS |
| FP8 TFLOPS | 1000 TFLOPS |
| FP4 TFLOPS | 2000 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4007.657 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1997.396 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 84.483 ms |
| MFU(Σ sol_math / 每步实测) | 51.14% |
| MBU(Σ sol_mem / 每步实测)  | 2.16% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 1.43 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **33.13** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3627.515 | 92.9% | 1 |
| MoE 计算 | 141.935 | 3.6% | 1 |
| GEMM | 72.075 | 1.8% | 3 |
| Elementwise / Norm | 39.193 | 1.0% | 3 |
| Attention | 24.868 | 0.6% | 5 |
| **合计** | **3905.586** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `tc_flops_fp8` | `1,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `48,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.755798` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.788472` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00340519` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.788472` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**42**

### 在 max_bs=42 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4918.455 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **273256.0** |
| prefill tokens/s(单 prefill worker) | 273256.0 |
| seq/s(请求速率) | 68.314 |
| seq/s/gpu | 8.5390 |
| tokens/s/gpu(SDK 口径,仅首 token) | 8.539 |

### 在 max_bs=42 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 15.06 |
| 激活 activations | 82.54 |
| NCCL / 其他       | 4.20 |
| **合计**          | **121.44** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=42 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=42
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2517 TFLOPS |
| FP8 TFLOPS | 5033 TFLOPS |
| FP4 TFLOPS | 10066 TFLOPS |
| TDP | 750 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 538 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4918.455 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 8.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2447.778 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 153.525 ms |
| MFU(Σ sol_math / 每步实测) | 51.98% |
| MBU(Σ sol_mem / 每步实测)  | 3.26% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 15.06 |
| 激活 activations  | 82.54 |
| NCCL / 其他        | 4.20 |
| **合计**           | **121.44** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4129.785 | 87.7% | 1 |
| MoE 计算 | 296.110 | 6.3% | 1 |
| GEMM | 150.268 | 3.2% | 3 |
| Elementwise / Norm | 81.530 | 1.7% | 3 |
| Attention | 51.634 | 1.1% | 5 |
| **合计** | **4709.325** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `tc_flops_fp8` | `5,033,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `interconnect_topology` | `fullmesh` |
| `alltoall_bw_intra_Bps` | `537500.00M` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.7` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.778284` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.794458` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.794458` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4067.117 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **31472.0** |
| prefill tokens/s(单 prefill worker) | 31472.0 |
| seq/s(请求速率) | 7.868 |
| seq/s/gpu | 0.9830 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.983 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 1.43 |
| 激活 activations | 7.86 |
| NCCL / 其他       | 4.20 |
| **合计**          | **33.13** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=4
- **KV cache prefix(命中复用)**:prefix=2000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=2000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 32 GiB |
| HBM 带宽 | 1.8 TB/s |
| BF16/FP16 TFLOPS | 419 TFLOPS |
| FP8 TFLOPS | 838 TFLOPS |
| FP4 TFLOPS | 1678 TFLOPS |
| TDP | 575 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4067.117 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2032.530 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 74.955 ms |
| MFU(Σ sol_math / 每步实测) | 51.51% |
| MBU(Σ sol_mem / 每步实测)  | 1.90% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 1.43 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **33.13** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3627.515 | 91.9% | 1 |
| MoE 计算 | 169.172 | 4.3% | 1 |
| GEMM | 84.837 | 2.1% | 3 |
| Elementwise / Norm | 34.837 | 0.9% | 3 |
| Attention | 29.631 | 0.8% | 5 |
| **合计** | **3945.992** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `tc_flops_fp8` | `838,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `48,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.750527` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.78703` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00302261` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.78703` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | b200_sxm | h20 | h100_sxm | b300_sxm | h20_96gb | gb200 | gb300 | rtx4090_48gb | h800_sxm | mi308x | h200_sxm | ascend_950pr | l20 | rtx4090 | mi355x | rtx_pro_5000 | rtx5090 | vera_rubin | rtx_pro_6000 | 对比(vs b200_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 180 GiB | 141 GiB | 80 GiB | 288 GiB | 96 GiB | 185 GiB | 278 GiB | 48 GiB | 80 GiB | 192 GiB | 141 GiB | 128 GiB | 48 GiB | 24 GiB | 288 GiB | 72 GiB | 32 GiB | 288 GiB | 96 GiB | h20=0.78×, h100_sxm=0.44×, b300_sxm=1.60×, h20_96gb=0.53×, gb200=1.03×, gb300=1.54×, rtx4090_48gb=0.27×, h800_sxm=0.44×, mi308x=1.07×, h200_sxm=0.78×, ascend_950pr=0.71×, l20=0.27×, rtx4090=0.13×, mi355x=1.60×, rtx_pro_5000=0.40×, rtx5090=0.18×, vera_rubin=1.60×, rtx_pro_6000=0.53× |
| HBM 带宽 | 8.0 TB/s | 4.1 TB/s | 3.4 TB/s | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 1.0 TB/s | 3.4 TB/s | 5.3 TB/s | 4.8 TB/s | 1.6 TB/s | 0.9 TB/s | 1.0 TB/s | 8.0 TB/s | 1.3 TB/s | 1.8 TB/s | 22.0 TB/s | 1.6 TB/s | h20=0.51×, h100_sxm=0.42×, b300_sxm=1.00×, h20_96gb=0.51×, gb200=1.00×, gb300=1.00×, rtx4090_48gb=0.13×, h800_sxm=0.42×, mi308x=0.66×, h200_sxm=0.60×, ascend_950pr=0.20×, l20=0.11×, rtx4090=0.13×, mi355x=1.00×, rtx_pro_5000=0.17×, rtx5090=0.23×, vera_rubin=2.75×, rtx_pro_6000=0.20× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 330 TFLOPS | 989 TFLOPS | 203 TFLOPS | 989 TFLOPS | 425 TFLOPS | 239 TFLOPS | 330 TFLOPS | 2517 TFLOPS | 274 TFLOPS | 419 TFLOPS | 8750 TFLOPS | 468 TFLOPS | h20=0.07×, h100_sxm=0.44×, b300_sxm=1.00×, h20_96gb=0.07×, gb200=1.11×, gb300=1.11×, rtx4090_48gb=0.15×, h800_sxm=0.44×, mi308x=0.09×, h200_sxm=0.44×, ascend_950pr=0.19×, l20=0.11×, rtx4090=0.15×, mi355x=1.12×, rtx_pro_5000=0.12×, rtx5090=0.19×, vera_rubin=3.89×, rtx_pro_6000=0.21× |
| FP8 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 661 TFLOPS | 1979 TFLOPS | 406 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 478 TFLOPS | 661 TFLOPS | 5033 TFLOPS | 549 TFLOPS | 838 TFLOPS | 17500 TFLOPS | 1000 TFLOPS | h20=0.07×, h100_sxm=0.44×, b300_sxm=1.00×, h20_96gb=0.07×, gb200=1.11×, gb300=1.11×, rtx4090_48gb=0.15×, h800_sxm=0.44×, mi308x=0.09×, h200_sxm=0.44×, ascend_950pr=0.18×, l20=0.11×, rtx4090=0.15×, mi355x=1.12×, rtx_pro_5000=0.12×, rtx5090=0.19×, vera_rubin=3.89×, rtx_pro_6000=0.22× |
| FP4 TFLOPS | 9000 TFLOPS | — | — | 13125 TFLOPS | — | 10000 TFLOPS | 15000 TFLOPS | — | — | — | — | 1600 TFLOPS | — | — | 10066 TFLOPS | 1098 TFLOPS | 1678 TFLOPS | 50000 TFLOPS | 2000 TFLOPS | h20=—, h100_sxm=—, b300_sxm=1.46×, h20_96gb=—, gb200=1.11×, gb300=1.67×, rtx4090_48gb=—, h800_sxm=—, mi308x=—, h200_sxm=—, ascend_950pr=0.18×, l20=—, rtx4090=—, mi355x=1.12×, rtx_pro_5000=0.12×, rtx5090=0.19×, vera_rubin=5.56×, rtx_pro_6000=0.22× |
| TDP | 1000 W | 400 W | 700 W | 1400 W | 500 W | 1200 W | 1400 W | 450 W | 700 W | 650 W | 700 W | 600 W | 275 W | 450 W | 750 W | 250 W | 575 W | 1600 W | 600 W | h20=0.40×, h100_sxm=0.70×, b300_sxm=1.40×, h20_96gb=0.50×, gb200=1.20×, gb300=1.40×, rtx4090_48gb=0.45×, h800_sxm=0.70×, mi308x=0.65×, h200_sxm=0.70×, ascend_950pr=0.60×, l20=0.28×, rtx4090=0.45×, mi355x=0.75×, rtx_pro_5000=0.25×, rtx5090=0.57×, vera_rubin=1.60×, rtx_pro_6000=0.60× |
| SM 架构版本 | 100 | 90 | 90 | 103 | 90 | 100 | 103 | 89 | 90 | 0 | 90 | 0 | 89 | 89 | 0 | 100 | 100 | 110 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 450 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 28 GB/s | 200 GB/s | 448 GB/s | 450 GB/s | 150 GB/s | 25 GB/s | 28 GB/s | 538 GB/s | 48 GB/s | 48 GB/s | 1800 GB/s | 48 GB/s | h20=0.50×, h100_sxm=0.50×, b300_sxm=1.00×, h20_96gb=0.50×, gb200=1.00×, gb300=1.00×, rtx4090_48gb=0.03×, h800_sxm=0.22×, mi308x=0.50×, h200_sxm=0.50×, ascend_950pr=0.17×, l20=0.03×, rtx4090=0.03×, mi355x=0.60×, rtx_pro_5000=0.05×, rtx5090=0.05×, vera_rubin=2.00×, rtx_pro_6000=0.05× |
| 节点间单 GPU 带宽 | 100 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 50 GB/s | h20=0.50×, h100_sxm=0.50×, b300_sxm=1.00×, h20_96gb=0.50×, gb200=9.00×, gb300=9.00×, rtx4090_48gb=0.50×, h800_sxm=0.50×, mi308x=0.50×, h200_sxm=0.50×, ascend_950pr=0.50×, l20=0.50×, rtx4090=0.50×, mi355x=0.50×, rtx_pro_5000=0.50×, rtx5090=0.50×, vera_rubin=18.00×, rtx_pro_6000=0.50× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | nvswitch | fullmesh | nvswitch | fullmesh | pcie | pcie | fullmesh | pcie | pcie | nvswitch | pcie | — |
| PCIe 带宽 | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | h20=0.50×, h100_sxm=0.50×, b300_sxm=1.00×, h20_96gb=0.50×, gb200=0.50×, gb300=0.50×, rtx4090_48gb=0.25×, h800_sxm=0.50×, mi308x=0.50×, h200_sxm=0.50×, ascend_950pr=0.50×, l20=0.25×, rtx4090=0.25×, mi355x=0.50×, rtx_pro_5000=0.50×, rtx5090=0.50×, vera_rubin=1.00×, rtx_pro_6000=0.50× |

## 端到端对比

| 指标 | b200_sxm | h20 | h100_sxm | b300_sxm | h20_96gb | gb200 | gb300 | rtx4090_48gb | h800_sxm | mi308x | h200_sxm | ascend_950pr | l20 | rtx4090 | mi355x | rtx_pro_5000 | rtx5090 | vera_rubin | rtx_pro_6000 | 对比(vs b200_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **5** | **1** | **2** | **5** | **1** | **5** | **5** | **1** | **1** | **1** | **2** | **1** | **1** | **1** | **3** | **1** | **1** | **15** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 40 | 8 | 16 | 40 | 8 | 320 | 320 | 8 | 8 | 8 | 16 | 4 | 8 | 8 | 24 | 8 | 8 | 960 | 8 | — |
| TTFT | 4682.484 ms | 10308.192 ms | 4475.748 ms | 4536.544 ms | 10308.192 ms | 4417.013 ms | 4277.706 ms | 16817.481 ms | 3207.537 ms | 7898.153 ms | 4450.622 ms | 5897.898 ms | 19957.329 ms | 16817.481 ms | 3842.162 ms | 11711.265 ms | 10183.530 ms | 4942.463 ms | 9732.086 ms | h20=2.20×, h100_sxm=0.96×, b300_sxm=0.97×, h20_96gb=2.20×, gb200=0.94×, gb300=0.91×, rtx4090_48gb=3.59×, h800_sxm=0.69×, mi308x=1.69×, h200_sxm=0.95×, ascend_950pr=1.26×, l20=4.26×, rtx4090=3.59×, mi355x=0.82×, rtx_pro_5000=2.50×, rtx5090=2.17×, vera_rubin=1.06×, rtx_pro_6000=2.08×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20=—, h100_sxm=—, b300_sxm=—, h20_96gb=—, gb200=—, gb300=—, rtx4090_48gb=—, h800_sxm=—, mi308x=—, h200_sxm=—, ascend_950pr=—, l20=—, rtx4090=—, mi355x=—, rtx_pro_5000=—, rtx5090=—, vera_rubin=—, rtx_pro_6000=—  (越低越好) |
| tokens/s/gpu | 1.068 | 0.097 | 0.447 | 1.102 | 0.097 | 1.132 | 1.169 | 0.059 | 0.312 | 0.127 | 0.449 | 0.170 | 0.050 | 0.059 | 0.781 | 0.085 | 0.098 | 3.035 | 0.103 | h20=0.09×, h100_sxm=0.42×, b300_sxm=1.03×, h20_96gb=0.09×, gb200=1.06×, gb300=1.09×, rtx4090_48gb=0.06×, h800_sxm=0.29×, mi308x=0.12×, h200_sxm=0.42×, ascend_950pr=0.16×, l20=0.05×, rtx4090=0.06×, mi355x=0.73×, rtx_pro_5000=0.08×, rtx5090=0.09×, vera_rubin=2.84×, rtx_pro_6000=0.10×  (越高越好) |
| Σ sol_math(SDK 口径) | 1606.047 ms | 3457.284 ms | 1693.437 ms | 1489.295 ms | 3457.284 ms | 1542.264 ms | 1430.819 ms | 7588.299 ms | 1330.594 ms | 2710.741 ms | 1693.437 ms | 2127.297 ms | 8859.878 ms | 7588.299 ms | 1522.915 ms | 4671.273 ms | 4310.183 ms | 1857.452 ms | 4199.900 ms | h20=2.15×, h100_sxm=1.05×, b300_sxm=0.93×, h20_96gb=2.15×, gb200=0.96×, gb300=0.89×, rtx4090_48gb=4.72×, h800_sxm=0.83×, mi308x=1.69×, h200_sxm=1.05×, ascend_950pr=1.32×, l20=5.52×, rtx4090=4.72×, mi355x=0.95×, rtx_pro_5000=2.91×, rtx5090=2.68×, vera_rubin=1.16×, rtx_pro_6000=2.62×  (越低越好) |
| Σ sol_mem(SDK 口径) | 146.332 ms | 85.263 ms | 198.198 ms | 146.332 ms | 85.263 ms | 144.585 ms | 144.585 ms | 346.802 ms | 104.351 ms | 65.958 ms | 138.326 ms | 166.230 ms | 404.602 ms | 346.802 ms | 88.791 ms | 186.012 ms | 138.889 ms | 157.196 ms | 156.544 ms | h20=0.58×, h100_sxm=1.35×, b300_sxm=1.00×, h20_96gb=0.58×, gb200=0.99×, gb300=0.99×, rtx4090_48gb=2.37×, h800_sxm=0.71×, mi308x=0.45×, h200_sxm=0.95×, ascend_950pr=1.14×, l20=2.76×, rtx4090=2.37×, mi355x=0.61×, rtx_pro_5000=1.27×, rtx5090=0.95×, vera_rubin=1.07×, rtx_pro_6000=1.07×  (越低越好) |
| MFU | 54.88 % | 69.47 % | 58.85 % | 53.56 % | 69.47 % | 54.37 % | 53.05 % | 52.59 % | 55.28 % | 67.59 % | 59.37 % | 54.23 % | 53.20 % | 52.59 % | 52.54 % | 52.87 % | 51.94 % | 51.78 % | 51.52 % | h20=1.27×, h100_sxm=1.07×, b300_sxm=0.98×, h20_96gb=1.27×, gb200=0.99×, gb300=0.97×, rtx4090_48gb=0.96×, h800_sxm=1.01×, mi308x=1.23×, h200_sxm=1.08×, ascend_950pr=0.99×, l20=0.97×, rtx4090=0.96×, mi355x=0.96×, rtx_pro_5000=0.96×, rtx5090=0.95×, vera_rubin=0.94×, rtx_pro_6000=0.94×  (越高越好) |
| MBU | 5.00 % | 1.71 % | 6.89 % | 5.26 % | 1.71 % | 5.10 % | 5.36 % | 2.40 % | 4.34 % | 1.64 % | 4.85 % | 4.24 % | 2.43 % | 2.40 % | 3.06 % | 2.11 % | 1.67 % | 4.38 % | 1.92 % | h20=0.34×, h100_sxm=1.38×, b300_sxm=1.05×, h20_96gb=0.34×, gb200=1.02×, gb300=1.07×, rtx4090_48gb=0.48×, h800_sxm=0.87×, mi308x=0.33×, h200_sxm=0.97×, ascend_950pr=0.85×, l20=0.49×, rtx4090=0.48×, mi355x=0.61×, rtx_pro_5000=0.42×, rtx5090=0.33×, vera_rubin=0.88×, rtx_pro_6000=0.38×  (越高越好) |
| 显存合计 / 容量 | 116.8 / 180 GiB (✅) | 56.7 / 141 GiB (✅) | 75.3 / 80 GiB (✅) | 116.8 / 288 GiB (✅) | 56.7 / 96 GiB (✅) | 103.8 / 185 GiB (✅) | 103.8 / 278 GiB (✅) | 56.7 / 48 GiB (❌ OOM) | 56.7 / 80 GiB (✅) | 56.7 / 192 GiB (✅) | 75.3 / 141 GiB (✅) | 57.3 / 128 GiB (✅) | 56.7 / 48 GiB (❌ OOM) | 56.7 / 24 GiB (❌ OOM) | 79.6 / 288 GiB (✅) | 42.4 / 72 GiB (✅) | 42.4 / 32 GiB (❌ OOM) | 289.7 / 288 GiB (✅) | 42.4 / 96 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | b200_sxm | h20 | h100_sxm | b300_sxm | h20_96gb | gb200 | gb300 | rtx4090_48gb | h800_sxm | mi308x | h200_sxm | ascend_950pr | l20 | rtx4090 | mi355x | rtx_pro_5000 | rtx5090 | vera_rubin | rtx_pro_6000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=5  TPOT=4682.48ms  tok/s/gpu=273344.0 | — | — | — | — | max_bs=2  TPOT=4475.75ms  tok/s/gpu=114400.0 | max_bs=5  TPOT=4536.54ms  tok/s/gpu=282144.0 | — | — | max_bs=5  TPOT=4417.01ms  tok/s/gpu=2318304.0 | max_bs=5  TPOT=4277.71ms  tok/s/gpu=2393792.0 | — | max_bs=1  TPOT=3207.54ms  tok/s/gpu=79808.0 | — | max_bs=2  TPOT=4450.62ms  tok/s/gpu=115040.0 | — | — | — | max_bs=3  TPOT=3842.16ms  tok/s/gpu=199872.0 | — | — | max_bs=15  TPOT=4942.46ms  tok/s/gpu=6215520.0 | — |

## 大类耗时对比

| 算子大类 | b200_sxm | h20 | h100_sxm | b300_sxm | h20_96gb | gb200 | gb300 | rtx4090_48gb | h800_sxm | mi308x | h200_sxm | ascend_950pr | l20 | rtx4090 | mi355x | rtx_pro_5000 | rtx5090 | vera_rubin | rtx_pro_6000 | 差值(vs b200_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1936.429 ms | 776.828 ms | 1549.896 ms | 1936.429 ms | 776.828 ms | 1936.429 ms | 1936.429 ms | 12428.064 ms | 1743.163 ms | 946.676 ms | 1549.896 ms | 2819.936 ms | 13918.980 ms | 12428.064 ms | 2361.488 ms | 7251.271 ms | 7251.271 ms | 2902.764 ms | 7251.271 ms | -1159.602 ms | 0.40× |
| MoE 计算 | 315.412 ms | 1918.044 ms | 574.056 ms | 216.282 ms | 1918.044 ms | 283.870 ms | 189.247 ms | 858.912 ms | 286.883 ms | 1398.377 ms | 574.056 ms | 354.838 ms | 1187.743 ms | 858.912 ms | 169.206 ms | 517.068 ms | 338.344 ms | 170.322 ms | 283.870 ms | +1602.632 ms | 6.08× |
| Attention | 438.297 ms | 1332.201 ms | 398.876 ms | 438.297 ms | 1332.201 ms | 394.490 ms | 394.490 ms | 596.693 ms | 199.450 ms | 971.321 ms | 398.875 ms | 493.057 ms | 825.048 ms | 596.693 ms | 235.233 ms | 718.377 ms | 470.709 ms | 338.167 ms | 394.491 ms | +893.903 ms | 3.04× |
| GEMM | 158.886 ms | 919.063 ms | 280.601 ms | 112.075 ms | 919.063 ms | 143.992 ms | 99.308 ms | 421.476 ms | 140.250 ms | 670.056 ms | 277.725 ms | 177.566 ms | 579.403 ms | 421.476 ms | 85.874 ms | 256.080 ms | 168.665 ms | 91.264 ms | 144.072 ms | +760.176 ms | 5.78× |
| Elementwise / Norm | 77.674 ms | 30.658 ms | 74.222 ms | 77.674 ms | 30.658 ms | 77.674 ms | 77.674 ms | 122.959 ms | 37.394 ms | 23.845 ms | 51.972 ms | 77.674 ms | 143.358 ms | 122.959 ms | 46.831 ms | 92.361 ms | 69.107 ms | 84.684 ms | 77.819 ms | -47.017 ms | 0.39× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.1**,`b200_sxm` = **1.1**,后者高 **11.01×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| MoE 计算 | 1918.044  (38.5%) | 315.412  (10.8%) |
| Attention | 1332.201  (26.8%) | 438.297  (15.0%) |
| GEMM | 919.063  (18.5%) | 158.886  (5.4%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 776.828  (15.6%) | 1936.429  (66.2%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **1918.04 ms**,占 39%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b200_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 29159.45 ms(省 -27241.41 ms),TTFT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **1332.20 ms**,占 27%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b200_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 20253.05 ms(省 -18920.85 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **919.06 ms**,占 18%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b200_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 13972.24 ms(省 -13053.17 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4682.484 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **273344.0** |
| prefill tokens/s(单 prefill worker) | 273344.0 |
| seq/s(请求速率) | 8.542 |
| seq/s/gpu | 1.0680 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.068 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 14.34 |
| 激活 activations | 78.61 |
| NCCL / 其他       | 4.20 |
| **合计**          | **116.79** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=5
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 180 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 9000 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4682.484 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1606.047 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 146.332 ms |
| MFU(Σ sol_math / 每步实测) | 54.88% |
| MBU(Σ sol_mem / 每步实测)  | 5.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 14.34 |
| 激活 activations  | 78.61 |
| NCCL / 其他        | 4.20 |
| **合计**           | **116.79** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1936.429 | 66.2% | 1 |
| Attention | 438.297 | 15.0% | 5 |
| MoE 计算 | 315.412 | 10.8% | 1 |
| GEMM | 158.886 | 5.4% | 3 |
| Elementwise / Norm | 77.674 | 2.7% | 3 |
| **合计** | **2926.699** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `tc_flops_fp8` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `100000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.77723` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.794183` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.794183` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 400 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 10308.192 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3457.284 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 85.263 ms |
| MFU(Σ sol_math / 每步实测) | 69.47% |
| MBU(Σ sol_mem / 每步实测)  | 1.71% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **56.72** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1918.044 | 38.5% | 1 |
| Attention | 1332.201 | 26.8% | 5 |
| GEMM | 919.063 | 18.5% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 776.828 | 15.6% | 1 |
| Elementwise / Norm | 30.658 | 0.6% | 3 |
| **合计** | **4976.793** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.744135` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.785262` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00132982` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.785262` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4475.748 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **114400.0** |
| prefill tokens/s(单 prefill worker) | 114400.0 |
| seq/s(请求速率) | 3.575 |
| seq/s/gpu | 0.4470 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.447 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 5.74 |
| 激活 activations | 31.45 |
| NCCL / 其他       | 4.20 |
| **合计**          | **75.31** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=2
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4475.748 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1693.437 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 198.198 ms |
| MFU(Σ sol_math / 每步实测) | 58.85% |
| MBU(Σ sol_mem / 每步实测)  | 6.89% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.31** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1549.896 | 53.9% | 1 |
| MoE 计算 | 574.056 | 19.9% | 1 |
| Attention | 398.876 | 13.9% | 5 |
| GEMM | 280.601 | 9.8% | 3 |
| Elementwise / Norm | 74.222 | 2.6% | 3 |
| **合计** | **2877.649** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.776194` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.793913` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00162693` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.793913` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4536.544 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **282144.0** |
| prefill tokens/s(单 prefill worker) | 282144.0 |
| seq/s(请求速率) | 8.817 |
| seq/s/gpu | 1.1020 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.102 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 14.34 |
| 激活 activations | 78.61 |
| NCCL / 其他       | 4.20 |
| **合计**          | **116.79** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=5
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 13125 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4536.544 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1489.295 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 146.332 ms |
| MFU(Σ sol_math / 每步实测) | 53.56% |
| MBU(Σ sol_mem / 每步实测)  | 5.26% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 14.34 |
| 激活 activations  | 78.61 |
| NCCL / 其他        | 4.20 |
| **合计**           | **116.79** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1936.429 | 69.6% | 1 |
| Attention | 438.297 | 15.8% | 5 |
| MoE 计算 | 216.282 | 7.8% | 1 |
| GEMM | 112.075 | 4.0% | 3 |
| Elementwise / Norm | 77.674 | 2.8% | 3 |
| **合计** | **2780.759** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `tc_flops_fp8` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `100000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.77723` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.794183` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.794183` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 500 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 10308.192 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3457.284 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 85.263 ms |
| MFU(Σ sol_math / 每步实测) | 69.47% |
| MBU(Σ sol_mem / 每步实测)  | 1.71% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **56.72** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1918.044 | 38.5% | 1 |
| Attention | 1332.201 | 26.8% | 5 |
| GEMM | 919.063 | 18.5% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 776.828 | 15.6% | 1 |
| Elementwise / Norm | 30.658 | 0.6% | 3 |
| **合计** | **4976.793** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.744135` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.785262` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00132982` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.785262` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4417.013 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **2318304.0** |
| prefill tokens/s(单 prefill worker) | 2318304.0 |
| seq/s(请求速率) | 72.447 |
| seq/s/gpu | 1.1320 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.132 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 14.34 |
| 激活 activations | 78.61 |
| NCCL / 其他       | 4.20 |
| **合计**          | **103.78** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=5
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 185 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 10000 TFLOPS |
| TDP | 1200 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4417.013 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1542.264 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 144.585 ms |
| MFU(Σ sol_math / 每步实测) | 54.37% |
| MBU(Σ sol_mem / 每步实测)  | 5.10% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 14.34 |
| 激活 activations  | 78.61 |
| NCCL / 其他        | 4.20 |
| **合计**           | **103.78** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1936.429 | 68.3% | 1 |
| Attention | 394.490 | 13.9% | 5 |
| MoE 计算 | 283.870 | 10.0% | 1 |
| GEMM | 143.992 | 5.1% | 3 |
| Elementwise / Norm | 77.674 | 2.7% | 3 |
| **合计** | **2836.456** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `tc_flops_fp8` | `5,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `900000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.77723` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.794183` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.794183` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4277.706 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **2393792.0** |
| prefill tokens/s(单 prefill worker) | 2393792.0 |
| seq/s(请求速率) | 74.806 |
| seq/s/gpu | 1.1690 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.169 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 14.34 |
| 激活 activations | 78.61 |
| NCCL / 其他       | 4.20 |
| **合计**          | **103.78** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=5
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 278 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 15000 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4277.706 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1430.819 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 144.585 ms |
| MFU(Σ sol_math / 每步实测) | 53.05% |
| MBU(Σ sol_mem / 每步实测)  | 5.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 14.34 |
| 激活 activations  | 78.61 |
| NCCL / 其他        | 4.20 |
| **合计**           | **103.78** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1936.429 | 71.8% | 1 |
| Attention | 394.490 | 14.6% | 5 |
| MoE 计算 | 189.247 | 7.0% | 1 |
| GEMM | 99.308 | 3.7% | 3 |
| Elementwise / Norm | 77.674 | 2.9% | 3 |
| **合计** | **2697.149** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `tc_flops_fp8` | `5,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `900000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.77723` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.794183` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.794183` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 16817.481 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7588.299 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 346.802 ms |
| MFU(Σ sol_math / 每步实测) | 52.59% |
| MBU(Σ sol_mem / 每步实测)  | 2.40% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **56.72** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12428.064 | 86.1% | 1 |
| MoE 计算 | 858.912 | 6.0% | 1 |
| Attention | 596.693 | 4.1% | 5 |
| GEMM | 421.476 | 2.9% | 3 |
| Elementwise / Norm | 122.959 | 0.9% | 3 |
| **合计** | **14428.105** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `28,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.785502` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796326` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00538154` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796326` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3207.537 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **79808.0** |
| prefill tokens/s(单 prefill worker) | 79808.0 |
| seq/s(请求速率) | 2.494 |
| seq/s/gpu | 0.3120 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.312 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 2.87 |
| 激活 activations | 15.72 |
| NCCL / 其他       | 4.20 |
| **合计**          | **56.72** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1979 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 200 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 3207.537 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1330.594 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 104.351 ms |
| MFU(Σ sol_math / 每步实测) | 55.28% |
| MBU(Σ sol_mem / 每步实测)  | 4.34% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **56.72** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1743.163 | 72.4% | 1 |
| MoE 计算 | 286.883 | 11.9% | 1 |
| Attention | 199.450 | 8.3% | 5 |
| GEMM | 140.250 | 5.8% | 3 |
| Elementwise / Norm | 37.394 | 1.6% | 3 |
| **合计** | **2407.140** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `200,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.753764` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.787917` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00162693` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.787917` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 192 GiB |
| HBM 带宽 | 5.3 TB/s |
| BF16/FP16 TFLOPS | 203 TFLOPS |
| FP8 TFLOPS | 406 TFLOPS |
| TDP | 650 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 448 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 7898.153 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2710.741 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 65.958 ms |
| MFU(Σ sol_math / 每步实测) | 67.59% |
| MBU(Σ sol_mem / 每步实测)  | 1.64% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **56.72** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1398.377 | 34.9% | 1 |
| Attention | 971.321 | 24.2% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 946.676 | 23.6% | 1 |
| GEMM | 670.056 | 16.7% | 3 |
| Elementwise / Norm | 23.845 | 0.6% | 3 |
| **合计** | **4010.274** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |
| `interconnect_topology` | `fullmesh` |
| `alltoall_bw_intra_Bps` | `448000.00M` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.7` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.729231` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.781051` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00102911` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.781051` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4450.622 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **115040.0** |
| prefill tokens/s(单 prefill worker) | 115040.0 |
| seq/s(请求速率) | 3.595 |
| seq/s/gpu | 0.4490 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.449 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 5.74 |
| 激活 activations | 31.45 |
| NCCL / 其他       | 4.20 |
| **合计**          | **75.31** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=2
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.8 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4450.622 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1693.437 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 138.326 ms |
| MFU(Σ sol_math / 每步实测) | 59.37% |
| MBU(Σ sol_mem / 每步实测)  | 4.85% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.31** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1549.896 | 54.3% | 1 |
| MoE 计算 | 574.056 | 20.1% | 1 |
| Attention | 398.875 | 14.0% | 5 |
| GEMM | 277.725 | 9.7% | 3 |
| Elementwise / Norm | 51.972 | 1.8% | 3 |
| **合计** | **2852.524** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.766324` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791306` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00113616` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.791306` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 128 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 425 TFLOPS |
| FP8 TFLOPS | 800 TFLOPS |
| FP4 TFLOPS | 1600 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 150 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 5897.898 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2127.297 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 166.230 ms |
| MFU(Σ sol_math / 每步实测) | 54.23% |
| MBU(Σ sol_mem / 每步实测)  | 4.24% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.50 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **57.30** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2819.936 | 71.9% | 1 |
| Attention | 493.057 | 12.6% | 5 |
| MoE 计算 | 354.838 | 9.0% | 1 |
| GEMM | 177.566 | 4.5% | 3 |
| Elementwise / Norm | 77.674 | 2.0% | 3 |
| **合计** | **3923.071** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `tc_flops_fp8` | `800,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |
| `interconnect_topology` | `fullmesh` |
| `alltoall_bw_intra_Bps` | `150000.00M` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.7` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `4` |
| `domain_size` | `4` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.77723` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.794183` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00339883` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.794183` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 0.9 TB/s |
| BF16/FP16 TFLOPS | 239 TFLOPS |
| FP8 TFLOPS | 478 TFLOPS |
| TDP | 275 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 25 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 19957.329 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8859.878 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 404.602 ms |
| MFU(Σ sol_math / 每步实测) | 53.20% |
| MBU(Σ sol_mem / 每步实测)  | 2.43% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **56.72** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 13918.980 | 83.6% | 1 |
| MoE 计算 | 1187.743 | 7.1% | 1 |
| Attention | 825.048 | 5.0% | 5 |
| GEMM | 579.403 | 3.5% | 3 |
| Elementwise / Norm | 143.358 | 0.9% | 3 |
| **合计** | **16654.532** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `25,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.787541` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796848` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00627144` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796848` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 24 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 16817.481 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7588.299 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 346.802 ms |
| MFU(Σ sol_math / 每步实测) | 52.59% |
| MBU(Σ sol_mem / 每步实测)  | 2.40% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **56.72** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12428.064 | 86.1% | 1 |
| MoE 计算 | 858.912 | 6.0% | 1 |
| Attention | 596.693 | 4.1% | 5 |
| GEMM | 421.476 | 2.9% | 3 |
| Elementwise / Norm | 122.959 | 0.9% | 3 |
| **合计** | **14428.105** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `28,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.785502` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796326` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00538154` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796326` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3842.162 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **199872.0** |
| prefill tokens/s(单 prefill worker) | 199872.0 |
| seq/s(请求速率) | 6.246 |
| seq/s/gpu | 0.7810 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.781 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 8.61 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.61** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=3
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2517 TFLOPS |
| FP8 TFLOPS | 5033 TFLOPS |
| FP4 TFLOPS | 10066 TFLOPS |
| TDP | 750 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 538 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 3842.162 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1522.915 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 88.791 ms |
| MFU(Σ sol_math / 每步实测) | 52.54% |
| MBU(Σ sol_mem / 每步实测)  | 3.06% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 8.61 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.61** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2361.488 | 81.5% | 1 |
| Attention | 235.233 | 8.1% | 5 |
| MoE 计算 | 169.206 | 5.8% | 1 |
| GEMM | 85.874 | 3.0% | 3 |
| Elementwise / Norm | 46.831 | 1.6% | 3 |
| **合计** | **2898.632** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `tc_flops_fp8` | `5,033,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `interconnect_topology` | `fullmesh` |
| `alltoall_bw_intra_Bps` | `537500.00M` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.7` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.790352` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.790352` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 72 GiB |
| HBM 带宽 | 1.3 TB/s |
| BF16/FP16 TFLOPS | 274 TFLOPS |
| FP8 TFLOPS | 549 TFLOPS |
| FP4 TFLOPS | 1098 TFLOPS |
| TDP | 250 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 11711.265 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4671.273 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 186.012 ms |
| MFU(Σ sol_math / 每步实测) | 52.87% |
| MBU(Σ sol_mem / 每步实测)  | 2.11% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **42.42** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7251.271 | 82.1% | 1 |
| Attention | 718.377 | 8.1% | 5 |
| MoE 计算 | 517.068 | 5.9% | 1 |
| GEMM | 256.080 | 2.9% | 3 |
| Elementwise / Norm | 92.361 | 1.0% | 3 |
| **合计** | **8835.157** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `tc_flops_fp8` | `549,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `48,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780785` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795108` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795108` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 32 GiB |
| HBM 带宽 | 1.8 TB/s |
| BF16/FP16 TFLOPS | 419 TFLOPS |
| FP8 TFLOPS | 838 TFLOPS |
| FP4 TFLOPS | 1678 TFLOPS |
| TDP | 575 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 10183.530 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4310.183 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 138.889 ms |
| MFU(Σ sol_math / 每步实测) | 51.94% |
| MBU(Σ sol_mem / 每步实测)  | 1.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **42.42** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7251.271 | 87.4% | 1 |
| Attention | 470.709 | 5.7% | 5 |
| MoE 计算 | 338.344 | 4.1% | 1 |
| GEMM | 168.665 | 2.0% | 3 |
| Elementwise / Norm | 69.107 | 0.8% | 3 |
| **合计** | **8298.095** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `tc_flops_fp8` | `838,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `48,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.774474` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.793462` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00302261` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.793462` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**15**

### 在 max_bs=15 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4942.463 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **6215520.0** |
| prefill tokens/s(单 prefill worker) | 6215520.0 |
| seq/s(请求速率) | 194.235 |
| seq/s/gpu | 3.0350 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.035 |

### 在 max_bs=15 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 43.03 |
| 激活 activations | 235.84 |
| NCCL / 其他       | 4.20 |
| **合计**          | **289.69** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=15 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=15
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 22.0 TB/s |
| BF16/FP16 TFLOPS | 8750 TFLOPS |
| FP8 TFLOPS | 17500 TFLOPS |
| FP4 TFLOPS | 50000 TFLOPS |
| TDP | 1600 W |
| SM 架构版本 | 110 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 1800 GB/s |
| 节点间单 GPU 带宽 | 1800 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4942.463 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1857.452 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 157.196 ms |
| MFU(Σ sol_math / 每步实测) | 51.78% |
| MBU(Σ sol_mem / 每步实测)  | 4.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 43.03 |
| 激活 activations  | 235.84 |
| NCCL / 其他        | 4.20 |
| **合计**           | **289.69** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2902.764 | 80.9% | 1 |
| Attention | 338.167 | 9.4% | 5 |
| MoE 计算 | 170.322 | 4.7% | 1 |
| GEMM | 91.264 | 2.5% | 3 |
| Elementwise / Norm | 84.684 | 2.4% | 3 |
| **合计** | **3587.202** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |
| `tc_flops_fp8` | `17,500,000,000,000,000` |
| `tc_flops_float16` | `8,750,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `1,800,000,000,000` |
| `inter_bw_Bps` | `1.800e+12` |
| `inter_rack_bw_Bps` | `200000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.779078` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.794665` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000248165` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.794665` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=16000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=16000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 468 TFLOPS |
| FP8 TFLOPS | 1000 TFLOPS |
| FP4 TFLOPS | 2000 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 9732.086 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4199.900 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 156.544 ms |
| MFU(Σ sol_math / 每步实测) | 51.52% |
| MBU(Σ sol_mem / 每步实测)  | 1.92% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **42.42** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7251.271 | 89.0% | 1 |
| Attention | 394.491 | 4.8% | 5 |
| MoE 计算 | 283.870 | 3.5% | 1 |
| GEMM | 144.072 | 1.8% | 3 |
| Elementwise / Norm | 77.819 | 1.0% | 3 |
| **合计** | **8151.523** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `tc_flops_fp8` | `1,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `48,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.777271` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.794194` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00340519` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.794194` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b300_sxm | h800_sxm | gb300 | mi355x | b200_sxm | h20_96gb | rtx4090 | h100_sxm | gb200 | l20 | vera_rubin | rtx_pro_6000 | h200_sxm | ascend_950pr | mi308x | rtx4090_48gb | rtx5090 | rtx_pro_5000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 288 GiB | 80 GiB | 278 GiB | 288 GiB | 180 GiB | 96 GiB | 24 GiB | 80 GiB | 185 GiB | 48 GiB | 288 GiB | 96 GiB | 141 GiB | 128 GiB | 192 GiB | 48 GiB | 32 GiB | 72 GiB | b300_sxm=2.04×, h800_sxm=0.57×, gb300=1.97×, mi355x=2.04×, b200_sxm=1.28×, h20_96gb=0.68×, rtx4090=0.17×, h100_sxm=0.57×, gb200=1.31×, l20=0.34×, vera_rubin=2.04×, rtx_pro_6000=0.68×, h200_sxm=1.00×, ascend_950pr=0.91×, mi308x=1.36×, rtx4090_48gb=0.34×, rtx5090=0.23×, rtx_pro_5000=0.51× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 4.1 TB/s | 1.0 TB/s | 3.4 TB/s | 8.0 TB/s | 0.9 TB/s | 22.0 TB/s | 1.6 TB/s | 4.8 TB/s | 1.6 TB/s | 5.3 TB/s | 1.0 TB/s | 1.8 TB/s | 1.3 TB/s | b300_sxm=1.95×, h800_sxm=0.82×, gb300=1.95×, mi355x=1.95×, b200_sxm=1.95×, h20_96gb=1.00×, rtx4090=0.25×, h100_sxm=0.82×, gb200=1.95×, l20=0.21×, vera_rubin=5.37×, rtx_pro_6000=0.39×, h200_sxm=1.17×, ascend_950pr=0.39×, mi308x=1.29×, rtx4090_48gb=0.25×, rtx5090=0.44×, rtx_pro_5000=0.33× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 2517 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 330 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 239 TFLOPS | 8750 TFLOPS | 468 TFLOPS | 989 TFLOPS | 425 TFLOPS | 203 TFLOPS | 330 TFLOPS | 419 TFLOPS | 274 TFLOPS | b300_sxm=15.20×, h800_sxm=6.68×, gb300=16.89×, mi355x=17.00×, b200_sxm=15.20×, h20_96gb=1.00×, rtx4090=2.23×, h100_sxm=6.68×, gb200=16.89×, l20=1.61×, vera_rubin=59.12×, rtx_pro_6000=3.16×, h200_sxm=6.68×, ascend_950pr=2.87×, mi308x=1.37×, rtx4090_48gb=2.23×, rtx5090=2.83×, rtx_pro_5000=1.85× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 1979 TFLOPS | 5000 TFLOPS | 5033 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 661 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 478 TFLOPS | 17500 TFLOPS | 1000 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 406 TFLOPS | 661 TFLOPS | 838 TFLOPS | 549 TFLOPS | b300_sxm=15.20×, h800_sxm=6.69×, gb300=16.89×, mi355x=17.00×, b200_sxm=15.20×, h20_96gb=1.00×, rtx4090=2.23×, h100_sxm=6.68×, gb200=16.89×, l20=1.61×, vera_rubin=59.12×, rtx_pro_6000=3.38×, h200_sxm=6.68×, ascend_950pr=2.70×, mi308x=1.37×, rtx4090_48gb=2.23×, rtx5090=2.83×, rtx_pro_5000=1.85× |
| FP4 TFLOPS | — | 13125 TFLOPS | — | 15000 TFLOPS | 10066 TFLOPS | 9000 TFLOPS | — | — | — | 10000 TFLOPS | — | 50000 TFLOPS | 2000 TFLOPS | — | 1600 TFLOPS | — | — | 1678 TFLOPS | 1098 TFLOPS | b300_sxm=—, h800_sxm=—, gb300=—, mi355x=—, b200_sxm=—, h20_96gb=—, rtx4090=—, h100_sxm=—, gb200=—, l20=—, vera_rubin=—, rtx_pro_6000=—, h200_sxm=—, ascend_950pr=—, mi308x=—, rtx4090_48gb=—, rtx5090=—, rtx_pro_5000=— |
| TDP | 400 W | 1400 W | 700 W | 1400 W | 750 W | 1000 W | 500 W | 450 W | 700 W | 1200 W | 275 W | 1600 W | 600 W | 700 W | 600 W | 650 W | 450 W | 575 W | 250 W | b300_sxm=3.50×, h800_sxm=1.75×, gb300=3.50×, mi355x=1.88×, b200_sxm=2.50×, h20_96gb=1.25×, rtx4090=1.12×, h100_sxm=1.75×, gb200=3.00×, l20=0.69×, vera_rubin=4.00×, rtx_pro_6000=1.50×, h200_sxm=1.75×, ascend_950pr=1.50×, mi308x=1.62×, rtx4090_48gb=1.12×, rtx5090=1.44×, rtx_pro_5000=0.62× |
| SM 架构版本 | 90 | 103 | 90 | 103 | 0 | 100 | 90 | 89 | 90 | 100 | 89 | 110 | 100 | 90 | 0 | 0 | 89 | 100 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 200 GB/s | 900 GB/s | 538 GB/s | 900 GB/s | 450 GB/s | 28 GB/s | 450 GB/s | 900 GB/s | 25 GB/s | 1800 GB/s | 48 GB/s | 450 GB/s | 150 GB/s | 448 GB/s | 28 GB/s | 48 GB/s | 48 GB/s | b300_sxm=2.00×, h800_sxm=0.44×, gb300=2.00×, mi355x=1.19×, b200_sxm=2.00×, h20_96gb=1.00×, rtx4090=0.06×, h100_sxm=1.00×, gb200=2.00×, l20=0.06×, vera_rubin=4.00×, rtx_pro_6000=0.11×, h200_sxm=1.00×, ascend_950pr=0.33×, mi308x=1.00×, rtx4090_48gb=0.06×, rtx5090=0.11×, rtx_pro_5000=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 1800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | b300_sxm=2.00×, h800_sxm=1.00×, gb300=18.00×, mi355x=1.00×, b200_sxm=2.00×, h20_96gb=1.00×, rtx4090=1.00×, h100_sxm=1.00×, gb200=18.00×, l20=1.00×, vera_rubin=36.00×, rtx_pro_6000=1.00×, h200_sxm=1.00×, ascend_950pr=1.00×, mi308x=1.00×, rtx4090_48gb=1.00×, rtx5090=1.00×, rtx_pro_5000=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | pcie | nvswitch | nvswitch | pcie | nvswitch | pcie | nvswitch | fullmesh | fullmesh | pcie | pcie | pcie | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | b300_sxm=2.00×, h800_sxm=1.00×, gb300=1.00×, mi355x=1.00×, b200_sxm=2.00×, h20_96gb=1.00×, rtx4090=0.50×, h100_sxm=1.00×, gb200=1.00×, l20=0.50×, vera_rubin=2.00×, rtx_pro_6000=1.00×, h200_sxm=1.00×, ascend_950pr=1.00×, mi308x=1.00×, rtx4090_48gb=0.50×, rtx5090=1.00×, rtx_pro_5000=1.00× |

## 端到端对比

| 指标 | h20 | b300_sxm | h800_sxm | gb300 | mi355x | b200_sxm | h20_96gb | rtx4090 | h100_sxm | gb200 | l20 | vera_rubin | rtx_pro_6000 | h200_sxm | ascend_950pr | mi308x | rtx4090_48gb | rtx5090 | rtx_pro_5000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **5** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 320 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | — |
| TTFT | 33928.081 ms | 2696.071 ms | 8399.225 ms | 2504.921 ms | 3347.959 ms | 2754.447 ms | 33928.081 ms | 39591.446 ms | 6468.997 ms | 2560.644 ms | 48154.663 ms | 4424.131 ms | 23398.683 ms | 6443.871 ms | 16715.969 ms | 25499.204 ms | 39591.446 ms | 25063.763 ms | 30595.882 ms | b300_sxm=0.08×, h800_sxm=0.25×, gb300=0.07×, mi355x=0.10×, b200_sxm=0.08×, h20_96gb=1.00×, rtx4090=1.17×, h100_sxm=0.19×, gb200=0.08×, l20=1.42×, vera_rubin=0.13×, rtx_pro_6000=0.69×, h200_sxm=0.19×, ascend_950pr=0.49×, mi308x=0.75×, rtx4090_48gb=1.17×, rtx5090=0.74×, rtx_pro_5000=0.90×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | b300_sxm=—, h800_sxm=—, gb300=—, mi355x=—, b200_sxm=—, h20_96gb=—, rtx4090=—, h100_sxm=—, gb200=—, l20=—, vera_rubin=—, rtx_pro_6000=—, h200_sxm=—, ascend_950pr=—, mi308x=—, rtx4090_48gb=—, rtx5090=—, rtx_pro_5000=—  (越低越好) |
| tokens/s/gpu | 0.029 | 0.371 | 0.119 | 0.399 | 0.299 | 0.363 | 0.029 | 0.025 | 0.155 | 0.391 | 0.021 | 1.130 | 0.043 | 0.155 | 0.060 | 0.039 | 0.025 | 0.040 | 0.033 | b300_sxm=12.79×, h800_sxm=4.10×, gb300=13.76×, mi355x=10.31×, b200_sxm=12.52×, h20_96gb=1.00×, rtx4090=0.86×, h100_sxm=5.34×, gb200=13.48×, l20=0.72×, vera_rubin=38.97×, rtx_pro_6000=1.48×, h200_sxm=5.34×, ascend_950pr=2.07×, mi308x=1.34×, rtx4090_48gb=0.86×, rtx5090=1.38×, rtx_pro_5000=1.14×  (越高越好) |
| Σ sol_math(SDK 口径) | 8511.058 ms | 701.983 ms | 2898.378 ms | 668.079 ms | 1109.907 ms | 748.684 ms | 8511.058 ms | 15890.478 ms | 1932.627 ms | 712.657 ms | 18707.662 ms | 1374.104 ms | 8871.038 ms | 1932.627 ms | 4844.112 ms | 6584.916 ms | 15890.478 ms | 9183.065 ms | 10202.446 ms | b300_sxm=0.08×, h800_sxm=0.34×, gb300=0.08×, mi355x=0.13×, b200_sxm=0.09×, h20_96gb=1.00×, rtx4090=1.87×, h100_sxm=0.23×, gb200=0.08×, l20=2.20×, vera_rubin=0.16×, rtx_pro_6000=1.04×, h200_sxm=0.23×, ascend_950pr=0.57×, mi308x=0.77×, rtx4090_48gb=1.87×, rtx5090=1.08×, rtx_pro_5000=1.20×  (越低越好) |
| Σ sol_mem(SDK 口径) | 161.942 ms | 60.021 ms | 198.198 ms | 58.274 ms | 60.021 ms | 60.021 ms | 161.942 ms | 658.695 ms | 198.198 ms | 58.274 ms | 768.477 ms | 104.886 ms | 300.667 ms | 138.326 ms | 310.083 ms | 125.276 ms | 658.695 ms | 266.758 ms | 357.265 ms | b300_sxm=0.37×, h800_sxm=1.22×, gb300=0.36×, mi355x=0.37×, b200_sxm=0.37×, h20_96gb=1.00×, rtx4090=4.07×, h100_sxm=1.22×, gb200=0.36×, l20=4.75×, vera_rubin=0.65×, rtx_pro_6000=1.86×, h200_sxm=0.85×, ascend_950pr=1.91×, mi308x=0.77×, rtx4090_48gb=4.07×, rtx5090=1.65×, rtx_pro_5000=2.21×  (越低越好) |
| MFU | 67.48 % | 54.39 % | 55.65 % | 53.89 % | 53.08 % | 55.49 % | 67.48 % | 52.89 % | 58.99 % | 55.01 % | 53.52 % | 52.48 % | 51.92 % | 59.44 % | 54.88 % | 66.13 % | 52.89 % | 52.38 % | 53.41 % | b300_sxm=0.81×, h800_sxm=0.82×, gb300=0.80×, mi355x=0.79×, b200_sxm=0.82×, h20_96gb=1.00×, rtx4090=0.78×, h100_sxm=0.87×, gb200=0.82×, l20=0.79×, vera_rubin=0.78×, rtx_pro_6000=0.77×, h200_sxm=0.88×, ascend_950pr=0.81×, mi308x=0.98×, rtx4090_48gb=0.78×, rtx5090=0.78×, rtx_pro_5000=0.79×  (越高越好) |
| MBU | 1.28 % | 4.65 % | 3.81 % | 4.70 % | 2.87 % | 4.45 % | 1.28 % | 2.19 % | 6.05 % | 4.50 % | 2.20 % | 4.01 % | 1.76 % | 4.25 % | 3.51 % | 1.26 % | 2.19 % | 1.52 % | 1.87 % | b300_sxm=3.62×, h800_sxm=2.96×, gb300=3.66×, mi355x=2.24×, b200_sxm=3.47×, h20_96gb=1.00×, rtx4090=1.71×, h100_sxm=4.71×, gb200=3.50×, l20=1.71×, vera_rubin=3.12×, rtx_pro_6000=1.37×, h200_sxm=3.31×, ascend_950pr=2.74×, mi308x=0.98×, rtx4090_48gb=1.71×, rtx5090=1.19×, rtx_pro_5000=1.46×  (越高越好) |
| 显存合计 / 容量 | 75.3 / 141 GiB (✅) | 61.0 / 288 GiB (✅) | 75.3 / 80 GiB (✅) | 48.0 / 278 GiB (✅) | 61.0 / 288 GiB (✅) | 61.0 / 180 GiB (✅) | 75.3 / 96 GiB (✅) | 75.3 / 24 GiB (❌ OOM) | 75.3 / 80 GiB (✅) | 48.0 / 185 GiB (✅) | 75.3 / 48 GiB (❌ OOM) | 196.7 / 288 GiB (✅) | 61.0 / 96 GiB (✅) | 75.3 / 141 GiB (✅) | 75.9 / 128 GiB (✅) | 75.3 / 192 GiB (✅) | 75.3 / 48 GiB (❌ OOM) | 61.0 / 32 GiB (❌ OOM) | 61.0 / 72 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | b300_sxm | h800_sxm | gb300 | mi355x | b200_sxm | h20_96gb | rtx4090 | h100_sxm | gb200 | l20 | vera_rubin | rtx_pro_6000 | h200_sxm | ascend_950pr | mi308x | rtx4090_48gb | rtx5090 | rtx_pro_5000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | — | max_bs=1  TPOT=2696.07ms  tok/s/gpu=189888.0 | — | max_bs=1  TPOT=2504.92ms  tok/s/gpu=1635200.0 | max_bs=1  TPOT=3347.96ms  tok/s/gpu=152960.0 | max_bs=1  TPOT=2754.45ms  tok/s/gpu=185856.0 | — | — | — | max_bs=1  TPOT=2560.64ms  tok/s/gpu=1599616.0 | — | max_bs=5  TPOT=4424.13ms  tok/s/gpu=4629184.0 | — | — | — | — | — | — | — |

## 大类耗时对比

| 算子大类 | h20 | b300_sxm | h800_sxm | gb300 | mi355x | b200_sxm | h20_96gb | rtx4090 | h100_sxm | gb200 | l20 | vera_rubin | rtx_pro_6000 | h200_sxm | ascend_950pr | mi308x | rtx4090_48gb | rtx5090 | rtx_pro_5000 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1549.896 ms | 776.828 ms | 3482.565 ms | 776.828 ms | 1575.579 ms | 776.828 ms | 1549.896 ms | 24852.368 ms | 1549.896 ms | 776.828 ms | 27834.201 ms | 1936.429 ms | 14498.781 ms | 1549.896 ms | 5636.111 ms | 1889.592 ms | 24852.368 ms | 14498.781 ms | 14498.781 ms | -773.068 ms | 0.50× |
| Attention | 5328.125 ms | 350.683 ms | 797.122 ms | 315.637 ms | 313.569 ms | 350.683 ms | 5328.125 ms | 2386.094 ms | 797.525 ms | 315.637 ms | 3299.512 ms | 450.814 ms | 1577.284 ms | 797.525 ms | 1971.549 ms | 3884.606 ms | 2386.094 ms | 1882.157 ms | 2872.828 ms | -4977.442 ms | 0.07× |
| MoE 计算 | 3836.088 ms | 86.513 ms | 573.766 ms | 75.699 ms | 112.804 ms | 126.165 ms | 3836.088 ms | 1717.824 ms | 574.056 ms | 113.548 ms | 2375.485 ms | 113.548 ms | 567.741 ms | 574.056 ms | 709.676 ms | 2796.754 ms | 1717.824 ms | 676.688 ms | 1034.137 ms | -3749.575 ms | 0.02× |
| GEMM | 1838.125 ms | 45.309 ms | 280.464 ms | 40.203 ms | 57.724 ms | 64.034 ms | 1838.125 ms | 842.830 ms | 280.601 ms | 58.076 ms | 1158.664 ms | 60.845 ms | 288.067 ms | 277.725 ms | 355.055 ms | 1340.111 ms | 842.830 ms | 337.262 ms | 512.068 ms | -1792.816 ms | 0.02× |
| Elementwise / Norm | 60.748 ms | 31.410 ms | 74.222 ms | 31.410 ms | 31.410 ms | 31.410 ms | 60.748 ms | 245.352 ms | 74.222 ms | 31.410 ms | 286.149 ms | 56.645 ms | 155.071 ms | 51.972 ms | 154.781 ms | 47.122 ms | 245.352 ms | 137.646 ms | 184.156 ms | -29.338 ms | 0.52× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.0**,`b300_sxm` = **0.4**,后者高 **12.79×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| Attention | 5328.125  (42.2%) | 350.683  (27.2%) |
| MoE 计算 | 3836.088  (30.4%) | 86.513  (6.7%) |
| GEMM | 1838.125  (14.6%) | 45.309  (3.5%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1549.896  (12.3%) | 776.828  (60.2%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **5328.13 ms**,占 42%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 350.47 ms(省 4977.65 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **3836.09 ms**,占 30%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 252.33 ms(省 3583.76 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **1838.13 ms**,占 15%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 120.91 ms(省 1717.22 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 400 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 33928.081 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8511.058 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 161.942 ms |
| MFU(Σ sol_math / 每步实测) | 67.48% |
| MBU(Σ sol_mem / 每步实测)  | 1.28% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.31** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 5328.125 | 42.2% | 5 |
| MoE 计算 | 3836.088 | 30.4% | 1 |
| GEMM | 1838.125 | 14.6% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1549.896 | 12.3% | 1 |
| Elementwise / Norm | 60.748 | 0.5% | 3 |
| **合计** | **12612.982** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.771057` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.792562` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00132982` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.792562` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2696.071 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **189888.0** |
| prefill tokens/s(单 prefill worker) | 189888.0 |
| seq/s(请求速率) | 2.967 |
| seq/s/gpu | 0.3710 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.371 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 5.74 |
| 激活 activations | 31.45 |
| NCCL / 其他       | 4.20 |
| **合计**          | **61.02** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 13125 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 2696.071 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 701.983 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 60.021 ms |
| MFU(Σ sol_math / 每步实测) | 54.39% |
| MBU(Σ sol_mem / 每步实测)  | 4.65% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **61.02** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 776.828 | 60.2% | 1 |
| Attention | 350.683 | 27.2% | 5 |
| MoE 计算 | 86.513 | 6.7% | 1 |
| GEMM | 45.309 | 3.5% | 3 |
| Elementwise / Norm | 31.410 | 2.4% | 3 |
| **合计** | **1290.743** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `tc_flops_fp8` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `100000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.745405` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.785615` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.785615` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1979 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 200 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 8399.225 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2898.378 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 198.198 ms |
| MFU(Σ sol_math / 每步实测) | 55.65% |
| MBU(Σ sol_mem / 每步实测)  | 3.81% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.31** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3482.565 | 66.9% | 1 |
| Attention | 797.122 | 15.3% | 5 |
| MoE 计算 | 573.766 | 11.0% | 1 |
| GEMM | 280.464 | 5.4% | 3 |
| Elementwise / Norm | 74.222 | 1.4% | 3 |
| **合计** | **5208.138** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `200,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.776194` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.793913` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00162693` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.793913` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2504.921 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1635200.0** |
| prefill tokens/s(单 prefill worker) | 1635200.0 |
| seq/s(请求速率) | 25.550 |
| seq/s/gpu | 0.3990 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.399 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 5.74 |
| 激活 activations | 31.45 |
| NCCL / 其他       | 4.20 |
| **合计**          | **48.00** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 278 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 15000 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 2504.921 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 668.079 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 58.274 ms |
| MFU(Σ sol_math / 每步实测) | 53.89% |
| MBU(Σ sol_mem / 每步实测)  | 4.70% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **48.00** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 776.828 | 62.7% | 1 |
| Attention | 315.637 | 25.5% | 5 |
| MoE 计算 | 75.699 | 6.1% | 1 |
| GEMM | 40.203 | 3.2% | 3 |
| Elementwise / Norm | 31.410 | 2.5% | 3 |
| **合计** | **1239.776** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `tc_flops_fp8` | `5,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `900000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.745405` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.785615` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.785615` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3347.959 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **152960.0** |
| prefill tokens/s(单 prefill worker) | 152960.0 |
| seq/s(请求速率) | 2.390 |
| seq/s/gpu | 0.2990 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.299 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 5.74 |
| 激活 activations | 31.45 |
| NCCL / 其他       | 4.20 |
| **合计**          | **61.02** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2517 TFLOPS |
| FP8 TFLOPS | 5033 TFLOPS |
| FP4 TFLOPS | 10066 TFLOPS |
| TDP | 750 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 538 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 3347.959 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1109.907 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 60.021 ms |
| MFU(Σ sol_math / 每步实测) | 53.08% |
| MBU(Σ sol_mem / 每步实测)  | 2.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **61.02** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1575.579 | 75.3% | 1 |
| Attention | 313.569 | 15.0% | 5 |
| MoE 计算 | 112.804 | 5.4% | 1 |
| GEMM | 57.724 | 2.8% | 3 |
| Elementwise / Norm | 31.410 | 1.5% | 3 |
| **合计** | **2091.086** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `tc_flops_fp8` | `5,033,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `interconnect_topology` | `fullmesh` |
| `alltoall_bw_intra_Bps` | `537500.00M` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.7` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.745405` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.785615` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.785615` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2754.447 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **185856.0** |
| prefill tokens/s(单 prefill worker) | 185856.0 |
| seq/s(请求速率) | 2.904 |
| seq/s/gpu | 0.3630 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.363 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 5.74 |
| 激活 activations | 31.45 |
| NCCL / 其他       | 4.20 |
| **合计**          | **61.02** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 180 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 9000 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 2754.447 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 748.684 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 60.021 ms |
| MFU(Σ sol_math / 每步实测) | 55.49% |
| MBU(Σ sol_mem / 每步实测)  | 4.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **61.02** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 776.828 | 57.6% | 1 |
| Attention | 350.683 | 26.0% | 5 |
| MoE 计算 | 126.165 | 9.4% | 1 |
| GEMM | 64.034 | 4.7% | 3 |
| Elementwise / Norm | 31.410 | 2.3% | 3 |
| **合计** | **1349.119** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `tc_flops_fp8` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `100000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.745405` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.785615` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.785615` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 500 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 33928.081 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8511.058 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 161.942 ms |
| MFU(Σ sol_math / 每步实测) | 67.48% |
| MBU(Σ sol_mem / 每步实测)  | 1.28% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.31** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 5328.125 | 42.2% | 5 |
| MoE 计算 | 3836.088 | 30.4% | 1 |
| GEMM | 1838.125 | 14.6% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1549.896 | 12.3% | 1 |
| Elementwise / Norm | 60.748 | 0.5% | 3 |
| **合计** | **12612.982** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.771057` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.792562` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00132982` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.792562` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 24 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 39591.446 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15890.478 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 658.695 ms |
| MFU(Σ sol_math / 每步实测) | 52.89% |
| MBU(Σ sol_mem / 每步实测)  | 2.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.31** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 24852.368 | 82.7% | 1 |
| Attention | 2386.094 | 7.9% | 5 |
| MoE 计算 | 1717.824 | 5.7% | 1 |
| GEMM | 842.830 | 2.8% | 3 |
| Elementwise / Norm | 245.352 | 0.8% | 3 |
| **合计** | **30044.467** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `28,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792685` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798159` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00538154` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798159` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 6468.997 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1932.627 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 198.198 ms |
| MFU(Σ sol_math / 每步实测) | 58.99% |
| MBU(Σ sol_mem / 每步实测)  | 6.05% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.31** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1549.896 | 47.3% | 1 |
| Attention | 797.525 | 24.3% | 5 |
| MoE 计算 | 574.056 | 17.5% | 1 |
| GEMM | 280.601 | 8.6% | 3 |
| Elementwise / Norm | 74.222 | 2.3% | 3 |
| **合计** | **3276.299** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.776194` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.793913` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00162693` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.793913` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2560.644 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1599616.0** |
| prefill tokens/s(单 prefill worker) | 1599616.0 |
| seq/s(请求速率) | 24.994 |
| seq/s/gpu | 0.3910 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.391 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 5.74 |
| 激活 activations | 31.45 |
| NCCL / 其他       | 4.20 |
| **合计**          | **48.00** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 185 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 10000 TFLOPS |
| TDP | 1200 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 2560.644 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 712.657 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 58.274 ms |
| MFU(Σ sol_math / 每步实测) | 55.01% |
| MBU(Σ sol_mem / 每步实测)  | 4.50% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **48.00** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 776.828 | 60.0% | 1 |
| Attention | 315.637 | 24.4% | 5 |
| MoE 计算 | 113.548 | 8.8% | 1 |
| GEMM | 58.076 | 4.5% | 3 |
| Elementwise / Norm | 31.410 | 2.4% | 3 |
| **合计** | **1295.499** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `tc_flops_fp8` | `5,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `900,000,000,000` |
| `inter_bw_Bps` | `900000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.745405` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.785615` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.785615` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 0.9 TB/s |
| BF16/FP16 TFLOPS | 239 TFLOPS |
| FP8 TFLOPS | 478 TFLOPS |
| TDP | 275 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 25 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 48154.663 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 18707.662 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 768.477 ms |
| MFU(Σ sol_math / 每步实测) | 53.52% |
| MBU(Σ sol_mem / 每步实测)  | 2.20% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.31** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 27834.201 | 79.6% | 1 |
| Attention | 3299.512 | 9.4% | 5 |
| MoE 计算 | 2375.485 | 6.8% | 1 |
| GEMM | 1158.664 | 3.3% | 3 |
| Elementwise / Norm | 286.149 | 0.8% | 3 |
| **合计** | **34954.011** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `25,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.793722` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798421` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00627144` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798421` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4424.131 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **4629184.0** |
| prefill tokens/s(单 prefill worker) | 4629184.0 |
| seq/s(请求速率) | 72.331 |
| seq/s/gpu | 1.1300 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.130 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 28.69 |
| 激活 activations | 157.23 |
| NCCL / 其他       | 4.20 |
| **合计**          | **196.73** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=5
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 22.0 TB/s |
| BF16/FP16 TFLOPS | 8750 TFLOPS |
| FP8 TFLOPS | 17500 TFLOPS |
| FP4 TFLOPS | 50000 TFLOPS |
| TDP | 1600 W |
| SM 架构版本 | 110 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 1800 GB/s |
| 节点间单 GPU 带宽 | 1800 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4424.131 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1374.104 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 104.886 ms |
| MFU(Σ sol_math / 每步实测) | 52.48% |
| MBU(Σ sol_mem / 每步实测)  | 4.01% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 28.69 |
| 激活 activations  | 157.23 |
| NCCL / 其他        | 4.20 |
| **合计**           | **196.73** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1936.429 | 74.0% | 1 |
| Attention | 450.814 | 17.2% | 5 |
| MoE 计算 | 113.548 | 4.3% | 1 |
| GEMM | 60.845 | 2.3% | 3 |
| Elementwise / Norm | 56.645 | 2.2% | 3 |
| **合计** | **2618.281** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |
| `tc_flops_fp8` | `17,500,000,000,000,000` |
| `tc_flops_float16` | `8,750,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `1,800,000,000,000` |
| `inter_bw_Bps` | `1.800e+12` |
| `inter_rack_bw_Bps` | `200000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.769021` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.792024` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000248165` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.792024` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 468 TFLOPS |
| FP8 TFLOPS | 1000 TFLOPS |
| FP4 TFLOPS | 2000 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 23398.683 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8871.038 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 300.667 ms |
| MFU(Σ sol_math / 每步实测) | 51.92% |
| MBU(Σ sol_mem / 每步实测)  | 1.76% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **61.02** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14498.781 | 84.9% | 1 |
| Attention | 1577.284 | 9.2% | 5 |
| MoE 计算 | 567.741 | 3.3% | 1 |
| GEMM | 288.067 | 1.7% | 3 |
| Elementwise / Norm | 155.071 | 0.9% | 3 |
| **合计** | **17086.945** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `tc_flops_fp8` | `1,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `48,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.788472` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797086` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00340519` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797086` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.8 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 6443.871 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1932.627 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 138.326 ms |
| MFU(Σ sol_math / 每步实测) | 59.44% |
| MBU(Σ sol_mem / 每步实测)  | 4.25% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.31** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1549.896 | 47.7% | 1 |
| Attention | 797.525 | 24.5% | 5 |
| MoE 计算 | 574.056 | 17.7% | 1 |
| GEMM | 277.725 | 8.5% | 3 |
| Elementwise / Norm | 51.972 | 1.6% | 3 |
| **合计** | **3251.173** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `450,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.766324` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791306` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00113616` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.791306` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 128 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 425 TFLOPS |
| FP8 TFLOPS | 800 TFLOPS |
| FP4 TFLOPS | 1600 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 150 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 16715.969 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4844.112 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 310.083 ms |
| MFU(Σ sol_math / 每步实测) | 54.88% |
| MBU(Σ sol_mem / 每步实测)  | 3.51% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.50 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.89** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5636.111 | 63.8% | 1 |
| Attention | 1971.549 | 22.3% | 5 |
| MoE 计算 | 709.676 | 8.0% | 1 |
| GEMM | 355.055 | 4.0% | 3 |
| Elementwise / Norm | 154.781 | 1.8% | 3 |
| **合计** | **8827.172** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `tc_flops_fp8` | `800,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |
| `interconnect_topology` | `fullmesh` |
| `alltoall_bw_intra_Bps` | `150000.00M` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.7` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `4` |
| `domain_size` | `4` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.78845` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797081` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00339883` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797081` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 192 GiB |
| HBM 带宽 | 5.3 TB/s |
| BF16/FP16 TFLOPS | 203 TFLOPS |
| FP8 TFLOPS | 406 TFLOPS |
| TDP | 650 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 448 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 25499.204 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6584.916 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 125.276 ms |
| MFU(Σ sol_math / 每步实测) | 66.13% |
| MBU(Σ sol_mem / 每步实测)  | 1.26% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.31** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3884.606 | 39.0% | 5 |
| MoE 计算 | 2796.754 | 28.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1889.592 | 19.0% | 1 |
| GEMM | 1340.111 | 13.5% | 3 |
| Elementwise / Norm | 47.122 | 0.5% | 3 |
| **合计** | **9958.185** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |
| `interconnect_topology` | `fullmesh` |
| `alltoall_bw_intra_Bps` | `448000.00M` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.7` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.762978` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.790412` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00102911` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.790412` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 39591.446 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15890.478 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 658.695 ms |
| MFU(Σ sol_math / 每步实测) | 52.89% |
| MBU(Σ sol_mem / 每步实测)  | 2.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.31** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 24852.368 | 82.7% | 1 |
| Attention | 2386.094 | 7.9% | 5 |
| MoE 计算 | 1717.824 | 5.7% | 1 |
| GEMM | 842.830 | 2.8% | 3 |
| Elementwise / Norm | 245.352 | 0.8% | 3 |
| **合计** | **30044.467** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `28,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792685` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798159` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00538154` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798159` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 32 GiB |
| HBM 带宽 | 1.8 TB/s |
| BF16/FP16 TFLOPS | 419 TFLOPS |
| FP8 TFLOPS | 838 TFLOPS |
| FP4 TFLOPS | 1678 TFLOPS |
| TDP | 575 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 25063.763 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9183.065 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 266.758 ms |
| MFU(Σ sol_math / 每步实测) | 52.38% |
| MBU(Σ sol_mem / 每步实测)  | 1.52% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **61.02** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14498.781 | 82.7% | 1 |
| Attention | 1882.157 | 10.7% | 5 |
| MoE 计算 | 676.688 | 3.9% | 1 |
| GEMM | 337.262 | 1.9% | 3 |
| Elementwise / Norm | 137.646 | 0.8% | 3 |
| **合计** | **17532.535** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `tc_flops_fp8` | `838,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `48,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.78703` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796718` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00302261` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796718` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **KV cache prefix(命中复用)**:prefix=32000 tokens (≈ 50.0% of ISL,prefill 实际只需为 ISL−prefix=32000 个 token 算 context;decode 阶段 KV 长度仍按完整序列计)
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 72 GiB |
| HBM 带宽 | 1.3 TB/s |
| BF16/FP16 TFLOPS | 274 TFLOPS |
| FP8 TFLOPS | 549 TFLOPS |
| FP4 TFLOPS | 1098 TFLOPS |
| TDP | 250 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 30595.882 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 10202.446 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 357.265 ms |
| MFU(Σ sol_math / 每步实测) | 53.41% |
| MBU(Σ sol_mem / 每步实测)  | 1.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **61.02** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14498.781 | 75.9% | 1 |
| Attention | 2872.828 | 15.0% | 5 |
| MoE 计算 | 1034.137 | 5.4% | 1 |
| GEMM | 512.068 | 2.7% | 3 |
| Elementwise / Norm | 184.156 | 1.0% | 3 |
| **合计** | **19101.969** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `tc_flops_fp8` | `549,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |
| `interconnect_topology` | `pcie` |
| `alltoall_bw_intra_Bps` | `48,000,000,000` |
| `inter_bw_Bps` | `50000.00M` |
| `inter_rack_bw_Bps` | `50000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.790276` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797547` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797547` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

