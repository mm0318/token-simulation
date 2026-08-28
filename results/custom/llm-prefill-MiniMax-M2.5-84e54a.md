# Prefill 拆解分析 (KV cache hit=50%)

```bash
python -m tools.prefill_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e vera_rubin --model MiniMaxAI/MiniMax-M2.5 --best-parallel --quant best --db-mode sol empirical --ttft-slo 5 --isl 4000 32000 64000 --kv-cache-hit-ratio 0.5 --wordy --report results/custom/llm-prefill-MiniMax-M2.5-84e54a.md
```

> **KV cache hit ratio = 0.50** → prefix = floor(ISL × 0.50) tokens(每个 ISL 单独折算);prefill 实际只对 ISL−prefix 的尾部计算,decode KV 长度仍按完整序列计。

# 紧凑汇总

> **模型**:MiniMaxAI/MiniMax-M2.5  **量化**:`fp8`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k TTFT | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k TTFT | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k TTFT | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `l20` | `SOL` | 1/8/8 | 9 | 4.85s | **7420** | 98.6% | 0.35x | 1 | 5.38s | **5944** | 98.7% | 0.60x | 1 | 13.22s | **4840** | 98.8% | 0.79x |
| `ascend_950pr` | `SOL` | 1/4/4 | 39 | 4.96s | **31436** | 96.7% | 1.49x | 3 | 4.97s | **19296** | 97.1% | 1.96x | 1 | 4.78s | **13392** | 97.5% | 2.19x |
| `b300_sxm` | `SOL` | 1/8/8 | 64 | 1.14s | **224210** | 95.2% | 10.62x | 19 | 4.87s | **124804** | 95.9% | 12.66x | 6 | 4.64s | **82800** | 96.5% | 13.51x |
| `rtx4090_48gb` | `SOL` | 1/8/8 | 10 | 4.64s | **8621** | 98.6% | 0.41x | 1 | 4.49s | **7132** | 98.7% | 0.72x | 1 | 10.74s | **5960** | 98.7% | 0.97x |
| `h20_96gb` | `SOL` | 1/8/8 | 26 | 4.92s | **21117** | 99.1% | 1.00x | 1 | 3.25s | **9860** | 99.3% | 1.00x | 1 | 10.44s | **6128** | 99.4% | 1.00x |
| `h800_sxm` | `SOL` | 1/8/8 | 37 | 2.97s | **49868** | 97.6% | 2.36x | 4 | 3.60s | **35540** | 97.7% | 3.60x | 2 | 4.78s | **26752** | 97.9% | 4.37x |
| `vera_rubin` | `SOL` | 1/64/64 | 64 | 487ms | **525454** | 95.9% | 24.88x | 28 | 2.52s | **355382** | 96.3% | 36.04x | 14 | 3.46s | **259155** | 96.7% | 42.29x |
| `rtx5090` | `SOL` | 1/8/8 | 8 | 2.10s | **15253** | 98.7% | 0.72x | 1 | 2.71s | **11812** | 98.7% | 1.20x | 1 | 6.81s | **9392** | 98.8% | 1.53x |
| `mi308x` | `SOL` | 1/8/8 | 33 | 4.95s | **26685** | 99.1% | 1.26x | 2 | 4.92s | **13004** | 99.3% | 1.32x | 1 | 7.80s | **8200** | 99.4% | 1.34x |
| `rtx4090` | `SOL` | 1/8/8 | 1 | 465ms | **8598** | 98.6% | 0.41x | 1 | 4.49s | **7132** | 98.7% | 0.72x | 1 | 10.74s | **5960** | 98.7% | 0.97x |
| `rtx_pro_5000` | `SOL` | 1/8/8 | 17 | 4.79s | **14206** | 98.3% | 0.67x | 1 | 3.19s | **10044** | 98.4% | 1.02x | 1 | 8.50s | **7528** | 98.6% | 1.23x |
| `rtx_pro_6000` | `SOL` | 1/8/8 | 19 | 4.89s | **15556** | 98.4% | 0.74x | 1 | 2.57s | **12452** | 98.5% | 1.26x | 1 | 6.31s | **10144** | 98.6% | 1.66x |
| `mi355x` | `SOL` | 1/8/8 | 64 | 1.98s | **129550** | 97.3% | 6.13x | 14 | 4.88s | **91780** | 97.5% | 9.31x | 5 | 4.65s | **68824** | 97.7% | 11.23x |
| `h20` | `SOL` | 1/8/8 | 26 | 4.92s | **21117** | 99.1% | 1.00x | 1 | 3.25s | **9860** | 99.3% | 1.00x | 1 | 10.44s | **6128** | 99.4% | 1.00x |
| `h100_sxm` | `SOL` | 1/8/8 | 37 | 1.86s | **79448** | 96.0% | 3.76x | 4 | 2.65s | **48364** | 96.5% | 4.91x | 2 | 3.83s | **33424** | 96.9% | 5.45x |
| `h200_sxm` | `SOL` | 1/8/8 | 64 | 3.18s | **80430** | 97.2% | 3.81x | 7 | 4.60s | **48728** | 97.6% | 4.94x | 2 | 3.81s | **33592** | 97.9% | 5.48x |
| `gb200` | `SOL` | 1/64/64 | 64 | 1.19s | **215448** | 95.4% | 10.20x | 18 | 4.52s | **127574** | 96.0% | 12.94x | 6 | 4.41s | **86982** | 96.5% | 14.19x |
| `b200_sxm` | `SOL` | 1/8/8 | 64 | 1.23s | **208306** | 95.6% | 9.86x | 16 | 4.28s | **119712** | 96.2% | 12.14x | 6 | 4.77s | **80528** | 96.7% | 13.14x |
| `gb300` | `SOL` | 1/64/64 | 64 | 1.11s | **231673** | 95.0% | 10.97x | 20 | 4.81s | **133098** | 95.7% | 13.50x | 6 | 4.29s | **89513** | 96.3% | 14.61x |
| `h20` | `EMPIRICAL` | 1/8/8 | 18 | 4.82s | **14936** | 72.1% | 1.00x | 1 | 5.03s | **6364** | 69.1% | 1.00x | 1 | 16.64s | **3848** | 67.2% | 1.00x |
| `b200_sxm` | `EMPIRICAL` | 1/8/8 | 64 | 2.17s | **118094** | 54.0% | 7.91x | 10 | 4.60s | **69496** | 54.8% | 10.92x | 3 | 4.07s | **47232** | 55.4% | 12.27x |
| `b300_sxm` | `EMPIRICAL` | 1/8/8 | 64 | 2.06s | **124344** | 52.5% | 8.33x | 11 | 4.91s | **71624** | 53.5% | 11.25x | 3 | 3.98s | **48200** | 54.4% | 12.53x |
| `rtx4090_48gb` | `EMPIRICAL` | 1/8/8 | 5 | 4.37s | **4572** | 52.2% | 0.31x | 1 | 8.29s | **3864** | 52.5% | 0.61x | 1 | 19.52s | **3280** | 52.8% | 0.85x |
| `h20_96gb` | `EMPIRICAL` | 1/8/8 | 18 | 4.82s | **14936** | 72.1% | 1.00x | 1 | 5.03s | **6364** | 69.1% | 1.00x | 1 | 16.64s | **3848** | 67.2% | 1.00x |
| `rtx_pro_5000` | `EMPIRICAL` | 1/8/8 | 9 | 4.75s | **7584** | 52.2% | 0.51x | 1 | 5.77s | **5540** | 52.8% | 0.87x | 1 | 15.10s | **4240** | 53.3% | 1.10x |
| `rtx5090` | `EMPIRICAL` | 1/8/8 | 8 | 4.01s | **7986** | 51.5% | 0.53x | 1 | 5.03s | **6368** | 51.9% | 1.00x | 1 | 12.37s | **5176** | 52.3% | 1.35x |
| `h200_sxm` | `EMPIRICAL` | 1/8/8 | 60 | 4.92s | **48732** | 59.0% | 3.26x | 4 | 4.35s | **29392** | 59.1% | 4.62x | 1 | 3.17s | **20216** | 59.2% | 5.25x |
| `gb200` | `EMPIRICAL` | 1/64/64 | 64 | 2.11s | **121245** | 53.5% | 8.12x | 11 | 4.78s | **73664** | 54.3% | 11.58x | 3 | 3.78s | **50806** | 55.0% | 13.20x |
| `h100_sxm` | `EMPIRICAL` | 1/8/8 | 37 | 3.07s | **48258** | 58.4% | 3.23x | 4 | 4.38s | **29232** | 58.6% | 4.59x | 1 | 3.18s | **20136** | 58.8% | 5.23x |
| `h800_sxm` | `EMPIRICAL` | 1/8/8 | 35 | 4.99s | **28044** | 54.7% | 1.88x | 3 | 4.72s | **20344** | 55.1% | 3.20x | 1 | 4.13s | **15488** | 55.5% | 4.02x |
| `ascend_950pr` | `EMPIRICAL` | 1/4/4 | 21 | 4.82s | **17442** | 53.4% | 1.17x | 1 | 2.90s | **11016** | 54.1% | 1.73x | 1 | 8.24s | **7760** | 54.8% | 2.02x |
| `l20` | `EMPIRICAL` | 1/8/8 | 4 | 4.02s | **3977** | 52.8% | 0.27x | 1 | 9.83s | **3256** | 53.1% | 0.51x | 1 | 23.73s | **2696** | 53.4% | 0.70x |
| `gb300` | `EMPIRICAL` | 1/64/64 | 64 | 2.01s | **127527** | 52.0% | 8.54x | 11 | 4.64s | **75938** | 53.0% | 11.93x | 4 | 4.93s | **51896** | 53.9% | 13.49x |
| `rtx4090` | `EMPIRICAL` | 1/8/8 | 1 | 879ms | **4548** | 52.1% | 0.30x | 1 | 8.29s | **3864** | 52.5% | 0.61x | 1 | 19.52s | **3280** | 52.8% | 0.85x |
| `mi308x` | `EMPIRICAL` | 1/8/8 | 22 | 4.81s | **18280** | 69.3% | 1.22x | 1 | 3.86s | **8300** | 67.2% | 1.30x | 1 | 12.51s | **5120** | 65.8% | 1.33x |
| `rtx_pro_6000` | `EMPIRICAL` | 1/8/8 | 10 | 4.94s | **8102** | 51.1% | 0.54x | 1 | 4.80s | **6660** | 51.5% | 1.05x | 1 | 11.55s | **5536** | 51.9% | 1.44x |
| `vera_rubin` | `EMPIRICAL` | 1/64/64 | 64 | 914ms | **280144** | 51.0% | 18.76x | 28 | 4.55s | **196957** | 51.7% | 30.95x | 11 | 4.80s | **146622** | 52.4% | 38.10x |
| `mi355x` | `EMPIRICAL` | 1/8/8 | 64 | 3.69s | **69403** | 51.9% | 4.65x | 7 | 4.41s | **50736** | 52.5% | 7.97x | 3 | 4.95s | **38808** | 53.0% | 10.09x |
| `ppu_zw810e` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | — | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |

# 执行总结 (prefill)

> **模型**:MiniMaxAI/MiniMax-M2.5  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`fp8` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TTFT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TTFT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TTFT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `l20` | `SOL` | 9 | 4852.2 ms | **7420** | 1 | 5384.3 ms | **5944** | 1 | 13215.3 ms | **4840** |
| `ascend_950pr` | `SOL` | 39 | 4962.5 ms | **31436** | 3 | 4974.2 ms | **19296** | 1 | 4779.3 ms | **13392** |
| `b300_sxm` | `SOL` | 64 | 1141.8 ms | **224210** | 19 | 4871.7 ms | **124804** | 6 | 4637.6 ms | **82800** |
| `rtx4090_48gb` | `SOL` | 10 | 4639.8 ms | **8621** | 1 | 4486.7 ms | **7132** | 1 | 10742.4 ms | **5960** |
| `h20_96gb` | `SOL` | 26 | 4925.0 ms | **21117** | 1 | 3245.9 ms | **9860** | 1 | 10443.9 ms | **6128** |
| `h800_sxm` | `SOL` | 37 | 2967.8 ms | **49868** | 4 | 3601.8 ms | **35540** | 2 | 4784.4 ms | **26752** |
| `vera_rubin` | `SOL` | 64 | 487.2 ms | **525454** | 28 | 2521.2 ms | **355382** | 14 | 3457.4 ms | **259155** |
| `rtx5090` | `SOL` | 8 | 2098.0 ms | **15253** | 1 | 2708.9 ms | **11812** | 1 | 6813.0 ms | **9392** |
| `mi308x` | `SOL` | 33 | 4946.6 ms | **26685** | 2 | 4921.0 ms | **13004** | 1 | 7803.3 ms | **8200** |
| `rtx4090` | `SOL` | 1 | 465.2 ms | **8598** | 1 | 4486.7 ms | **7132** | 1 | 10742.4 ms | **5960** |
| `rtx_pro_5000` | `SOL` | 17 | 4786.9 ms | **14206** | 1 | 3185.9 ms | **10044** | 1 | 8502.0 ms | **7528** |
| `rtx_pro_6000` | `SOL` | 19 | 4885.5 ms | **15556** | 1 | 2569.8 ms | **12452** | 1 | 6308.4 ms | **10144** |
| `mi355x` | `SOL` | 64 | 1976.1 ms | **129550** | 14 | 4881.3 ms | **91780** | 5 | 4649.5 ms | **68824** |
| `h20` | `SOL` | 26 | 4925.0 ms | **21117** | 1 | 3245.9 ms | **9860** | 1 | 10443.9 ms | **6128** |
| `h100_sxm` | `SOL` | 37 | 1862.9 ms | **79448** | 4 | 2646.6 ms | **48364** | 2 | 3829.8 ms | **33424** |
| `h200_sxm` | `SOL` | 64 | 3182.9 ms | **80430** | 7 | 4597.0 ms | **48728** | 2 | 3810.6 ms | **33592** |
| `gb200` | `SOL` | 64 | 1188.2 ms | **215448** | 18 | 4515.0 ms | **127574** | 6 | 4414.7 ms | **86982** |
| `b200_sxm` | `SOL` | 64 | 1229.0 ms | **208306** | 16 | 4277.0 ms | **119712** | 6 | 4768.3 ms | **80528** |
| `gb300` | `SOL` | 64 | 1105.0 ms | **231673** | 20 | 4808.5 ms | **133098** | 6 | 4289.9 ms | **89513** |
| `h20` | `EMPIRICAL` | 18 | 4820.6 ms | **14936** | 1 | 5028.1 ms | **6364** | 1 | 16640.0 ms | **3848** |
| `b200_sxm` | `EMPIRICAL` | 64 | 2167.8 ms | **118094** | 10 | 4604.6 ms | **69496** | 3 | 4065.1 ms | **47232** |
| `b300_sxm` | `EMPIRICAL` | 64 | 2058.8 ms | **124344** | 11 | 4914.6 ms | **71624** | 3 | 3983.4 ms | **48200** |
| `rtx4090_48gb` | `EMPIRICAL` | 5 | 4373.8 ms | **4572** | 1 | 8285.7 ms | **3864** | 1 | 19516.6 ms | **3280** |
| `h20_96gb` | `EMPIRICAL` | 18 | 4820.6 ms | **14936** | 1 | 5028.1 ms | **6364** | 1 | 16640.0 ms | **3848** |
| `rtx_pro_5000` | `EMPIRICAL` | 9 | 4747.2 ms | **7584** | 1 | 5774.6 ms | **5540** | 1 | 15096.5 ms | **4240** |
| `rtx5090` | `EMPIRICAL` | 8 | 4007.0 ms | **7986** | 1 | 5025.3 ms | **6368** | 1 | 12372.6 ms | **5176** |
| `h200_sxm` | `EMPIRICAL` | 60 | 4924.9 ms | **48732** | 4 | 4354.6 ms | **29392** | 1 | 3166.0 ms | **20216** |
| `gb200` | `EMPIRICAL` | 64 | 2111.4 ms | **121245** | 11 | 4778.4 ms | **73664** | 3 | 3779.0 ms | **50806** |
| `h100_sxm` | `EMPIRICAL` | 37 | 3066.9 ms | **48258** | 4 | 4378.7 ms | **29232** | 1 | 3178.0 ms | **20136** |
| `h800_sxm` | `EMPIRICAL` | 35 | 4992.2 ms | **28044** | 3 | 4718.4 ms | **20344** | 1 | 4132.9 ms | **15488** |
| `ascend_950pr` | `EMPIRICAL` | 21 | 4816.0 ms | **17442** | 1 | 2904.6 ms | **11016** | 1 | 8241.7 ms | **7760** |
| `l20` | `EMPIRICAL` | 4 | 4022.9 ms | **3977** | 1 | 9825.5 ms | **3256** | 1 | 23725.7 ms | **2696** |
| `gb300` | `EMPIRICAL` | 64 | 2007.4 ms | **127527** | 11 | 4635.4 ms | **75938** | 4 | 4932.9 ms | **51896** |
| `rtx4090` | `EMPIRICAL` | 1 | 879.4 ms | **4548** | 1 | 8285.7 ms | **3864** | 1 | 19516.6 ms | **3280** |
| `mi308x` | `EMPIRICAL` | 22 | 4813.9 ms | **18280** | 1 | 3855.6 ms | **8300** | 1 | 12509.6 ms | **5120** |
| `rtx_pro_6000` | `EMPIRICAL` | 10 | 4937.3 ms | **8102** | 1 | 4804.2 ms | **6660** | 1 | 11553.4 ms | **5536** |
| `vera_rubin` | `EMPIRICAL` | 64 | 913.8 ms | **280144** | 28 | 4549.2 ms | **196957** | 11 | 4801.5 ms | **146622** |
| `mi355x` | `EMPIRICAL` | 64 | 3688.6 ms | **69403** | 7 | 4415.0 ms | **50736** | 3 | 4947.6 ms | **38808** |
| `ppu_zw810e` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `l20` | `SOL` | 98.6% | 5.4% | 0% | 98.7% | 5.2% | 0% | 98.8% | 4.5% | 0% |
| `ascend_950pr` | `SOL` | 96.7% | 8.4% | 0% | 97.1% | 7.7% | 0% | 97.5% | 7.0% | 0% |
| `b300_sxm` | `SOL` | 95.2% | 11.8% | 0% | 95.9% | 10.0% | 0% | 96.5% | 8.5% | 0% |
| `rtx4090_48gb` | `SOL` | 98.6% | 5.2% | 0% | 98.7% | 5.2% | 0% | 98.7% | 4.6% | 0% |
| `h20_96gb` | `SOL` | 99.1% | 3.3% | 0% | 99.3% | 2.9% | 0% | 99.4% | 2.2% | 0% |
| `h800_sxm` | `SOL` | 97.6% | 8.5% | 0% | 97.7% | 7.8% | 0% | 97.9% | 7.2% | 0% |
| `vera_rubin` | `SOL` | 95.9% | 9.6% | 0% | 96.3% | 8.7% | 0% | 96.7% | 7.8% | 0% |
| `rtx5090` | `SOL` | 98.7% | 3.8% | 0% | 98.7% | 3.6% | 0% | 98.8% | 3.1% | 0% |
| `mi308x` | `SOL` | 99.1% | 3.1% | 0% | 99.3% | 2.6% | 0% | 99.4% | 2.2% | 0% |
| `rtx4090` | `SOL` | 98.6% | 11.3% | 0% | 98.7% | 5.2% | 0% | 98.7% | 4.6% | 0% |
| `rtx_pro_5000` | `SOL` | 98.3% | 4.5% | 0% | 98.4% | 4.4% | 0% | 98.6% | 3.8% | 0% |
| `rtx_pro_6000` | `SOL` | 98.4% | 4.0% | 0% | 98.5% | 4.1% | 0% | 98.6% | 3.6% | 0% |
| `mi355x` | `SOL` | 97.3% | 6.5% | 0% | 97.5% | 6.0% | 0% | 97.7% | 5.5% | 0% |
| `h20` | `SOL` | 99.1% | 3.3% | 0% | 99.3% | 2.9% | 0% | 99.4% | 2.2% | 0% |
| `h100_sxm` | `SOL` | 96.0% | 13.9% | 0% | 96.5% | 12.3% | 0% | 96.9% | 10.8% | 0% |
| `h200_sxm` | `SOL` | 97.2% | 9.7% | 0% | 97.6% | 8.5% | 0% | 97.9% | 7.6% | 0% |
| `gb200` | `SOL` | 95.4% | 11.1% | 0% | 96.0% | 9.6% | 0% | 96.5% | 8.4% | 0% |
| `b200_sxm` | `SOL` | 95.6% | 10.9% | 0% | 96.2% | 9.3% | 0% | 96.7% | 8.1% | 0% |
| `gb300` | `SOL` | 95.0% | 12.0% | 0% | 95.7% | 10.3% | 0% | 96.3% | 8.9% | 0% |
| `h20` | `EMPIRICAL` | 72.1% | 2.4% | 0% | 69.1% | 2.0% | 0% | 67.2% | 1.5% | 0% |
| `b200_sxm` | `EMPIRICAL` | 54.0% | 6.2% | 0% | 54.8% | 5.3% | 0% | 55.4% | 4.7% | 0% |
| `b300_sxm` | `EMPIRICAL` | 52.5% | 6.5% | 0% | 53.5% | 5.6% | 0% | 54.4% | 4.9% | 0% |
| `rtx4090_48gb` | `EMPIRICAL` | 52.2% | 3.1% | 0% | 52.5% | 2.8% | 0% | 52.8% | 2.4% | 0% |
| `h20_96gb` | `EMPIRICAL` | 72.1% | 2.4% | 0% | 69.1% | 2.0% | 0% | 67.2% | 1.5% | 0% |
| `rtx_pro_5000` | `EMPIRICAL` | 52.2% | 2.5% | 0% | 52.8% | 2.4% | 0% | 53.3% | 2.0% | 0% |
| `rtx5090` | `EMPIRICAL` | 51.5% | 2.0% | 0% | 51.9% | 1.9% | 0% | 52.3% | 1.7% | 0% |
| `h200_sxm` | `EMPIRICAL` | 59.0% | 5.9% | 0% | 59.1% | 5.2% | 0% | 59.2% | 4.8% | 0% |
| `gb200` | `EMPIRICAL` | 53.5% | 6.2% | 0% | 54.3% | 5.4% | 0% | 55.0% | 4.8% | 0% |
| `h100_sxm` | `EMPIRICAL` | 58.4% | 8.4% | 0% | 58.6% | 7.4% | 0% | 58.8% | 6.8% | 0% |
| `h800_sxm` | `EMPIRICAL` | 54.7% | 4.8% | 0% | 55.1% | 4.5% | 0% | 55.5% | 4.3% | 0% |
| `ascend_950pr` | `EMPIRICAL` | 53.4% | 4.9% | 0% | 54.1% | 5.0% | 0% | 54.8% | 4.0% | 0% |
| `l20` | `EMPIRICAL` | 52.8% | 3.4% | 0% | 53.1% | 2.8% | 0% | 53.4% | 2.5% | 0% |
| `gb300` | `EMPIRICAL` | 52.0% | 6.5% | 0% | 53.0% | 5.7% | 0% | 53.9% | 5.0% | 0% |
| `rtx4090` | `EMPIRICAL` | 52.1% | 6.0% | 0% | 52.5% | 2.8% | 0% | 52.8% | 2.4% | 0% |
| `mi308x` | `EMPIRICAL` | 69.3% | 2.2% | 0% | 67.2% | 1.9% | 0% | 65.8% | 1.4% | 0% |
| `rtx_pro_6000` | `EMPIRICAL` | 51.1% | 2.2% | 0% | 51.5% | 2.1% | 0% | 51.9% | 1.9% | 0% |
| `vera_rubin` | `EMPIRICAL` | 51.0% | 5.1% | 0% | 51.7% | 4.7% | 0% | 52.4% | 4.3% | 0% |
| `mi355x` | `EMPIRICAL` | 51.9% | 3.5% | 0% | 52.5% | 3.2% | 0% | 53.0% | 3.0% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `l20` (SOL) BS | `l20` (SOL) TTFT ms | `l20` (SOL) tok/s/gpu | `ascend_950pr` (SOL) BS | `ascend_950pr` (SOL) TTFT ms | `ascend_950pr` (SOL) tok/s/gpu | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TTFT ms | `b300_sxm` (SOL) tok/s/gpu | `rtx4090_48gb` (SOL) BS | `rtx4090_48gb` (SOL) TTFT ms | `rtx4090_48gb` (SOL) tok/s/gpu | `h20_96gb` (SOL) BS | `h20_96gb` (SOL) TTFT ms | `h20_96gb` (SOL) tok/s/gpu | `h800_sxm` (SOL) BS | `h800_sxm` (SOL) TTFT ms | `h800_sxm` (SOL) tok/s/gpu | `vera_rubin` (SOL) BS | `vera_rubin` (SOL) TTFT ms | `vera_rubin` (SOL) tok/s/gpu | `rtx5090` (SOL) BS | `rtx5090` (SOL) TTFT ms | `rtx5090` (SOL) tok/s/gpu | `mi308x` (SOL) BS | `mi308x` (SOL) TTFT ms | `mi308x` (SOL) tok/s/gpu | `rtx4090` (SOL) BS | `rtx4090` (SOL) TTFT ms | `rtx4090` (SOL) tok/s/gpu | `rtx_pro_5000` (SOL) BS | `rtx_pro_5000` (SOL) TTFT ms | `rtx_pro_5000` (SOL) tok/s/gpu | `rtx_pro_6000` (SOL) BS | `rtx_pro_6000` (SOL) TTFT ms | `rtx_pro_6000` (SOL) tok/s/gpu | `mi355x` (SOL) BS | `mi355x` (SOL) TTFT ms | `mi355x` (SOL) tok/s/gpu | `h20` (SOL) BS | `h20` (SOL) TTFT ms | `h20` (SOL) tok/s/gpu | `h100_sxm` (SOL) BS | `h100_sxm` (SOL) TTFT ms | `h100_sxm` (SOL) tok/s/gpu | `h200_sxm` (SOL) BS | `h200_sxm` (SOL) TTFT ms | `h200_sxm` (SOL) tok/s/gpu | `gb200` (SOL) BS | `gb200` (SOL) TTFT ms | `gb200` (SOL) tok/s/gpu | `b200_sxm` (SOL) BS | `b200_sxm` (SOL) TTFT ms | `b200_sxm` (SOL) tok/s/gpu | `gb300` (SOL) BS | `gb300` (SOL) TTFT ms | `gb300` (SOL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TTFT ms | `h20` (EMPIRICAL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TTFT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TTFT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `rtx4090_48gb` (EMPIRICAL) BS | `rtx4090_48gb` (EMPIRICAL) TTFT ms | `rtx4090_48gb` (EMPIRICAL) tok/s/gpu | `h20_96gb` (EMPIRICAL) BS | `h20_96gb` (EMPIRICAL) TTFT ms | `h20_96gb` (EMPIRICAL) tok/s/gpu | `rtx_pro_5000` (EMPIRICAL) BS | `rtx_pro_5000` (EMPIRICAL) TTFT ms | `rtx_pro_5000` (EMPIRICAL) tok/s/gpu | `rtx5090` (EMPIRICAL) BS | `rtx5090` (EMPIRICAL) TTFT ms | `rtx5090` (EMPIRICAL) tok/s/gpu | `h200_sxm` (EMPIRICAL) BS | `h200_sxm` (EMPIRICAL) TTFT ms | `h200_sxm` (EMPIRICAL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TTFT ms | `gb200` (EMPIRICAL) tok/s/gpu | `h100_sxm` (EMPIRICAL) BS | `h100_sxm` (EMPIRICAL) TTFT ms | `h100_sxm` (EMPIRICAL) tok/s/gpu | `h800_sxm` (EMPIRICAL) BS | `h800_sxm` (EMPIRICAL) TTFT ms | `h800_sxm` (EMPIRICAL) tok/s/gpu | `ascend_950pr` (EMPIRICAL) BS | `ascend_950pr` (EMPIRICAL) TTFT ms | `ascend_950pr` (EMPIRICAL) tok/s/gpu | `l20` (EMPIRICAL) BS | `l20` (EMPIRICAL) TTFT ms | `l20` (EMPIRICAL) tok/s/gpu | `gb300` (EMPIRICAL) BS | `gb300` (EMPIRICAL) TTFT ms | `gb300` (EMPIRICAL) tok/s/gpu | `rtx4090` (EMPIRICAL) BS | `rtx4090` (EMPIRICAL) TTFT ms | `rtx4090` (EMPIRICAL) tok/s/gpu | `mi308x` (EMPIRICAL) BS | `mi308x` (EMPIRICAL) TTFT ms | `mi308x` (EMPIRICAL) tok/s/gpu | `rtx_pro_6000` (EMPIRICAL) BS | `rtx_pro_6000` (EMPIRICAL) TTFT ms | `rtx_pro_6000` (EMPIRICAL) tok/s/gpu | `vera_rubin` (EMPIRICAL) BS | `vera_rubin` (EMPIRICAL) TTFT ms | `vera_rubin` (EMPIRICAL) tok/s/gpu | `mi355x` (EMPIRICAL) BS | `mi355x` (EMPIRICAL) TTFT ms | `mi355x` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 9 | 4852.2 | **7420** | 39 | 4962.5 | **31436** | 64 | 1141.8 | **224210** | 10 | 4639.8 | **8621** | 26 | 4925.0 | **21117** | 37 | 2967.8 | **49868** | 64 | 487.2 | **525454** | 8 | 2098.0 | **15253** | 33 | 4946.6 | **26685** | 1 | 465.2 | **8598** | 17 | 4786.9 | **14206** | 19 | 4885.5 | **15556** | 64 | 1976.1 | **129550** | 26 | 4925.0 | **21117** | 37 | 1862.9 | **79448** | 64 | 3182.9 | **80430** | 64 | 1188.2 | **215448** | 64 | 1229.0 | **208306** | 64 | 1105.0 | **231673** | 18 | 4820.6 | **14936** | 64 | 2167.8 | **118094** | 64 | 2058.8 | **124344** | 5 | 4373.8 | **4572** | 18 | 4820.6 | **14936** | 9 | 4747.2 | **7584** | 8 | 4007.0 | **7986** | 60 | 4924.9 | **48732** | 64 | 2111.4 | **121245** | 37 | 3066.9 | **48258** | 35 | 4992.2 | **28044** | 21 | 4816.0 | **17442** | 4 | 4022.9 | **3977** | 64 | 2007.4 | **127527** | 1 | 879.4 | **4548** | 22 | 4813.9 | **18280** | 10 | 4937.3 | **8102** | 64 | 913.8 | **280144** | 64 | 3688.6 | **69403** |
| 32000 | 1 | 5384.3 | **5944** | 3 | 4974.2 | **19296** | 19 | 4871.7 | **124804** | 1 | 4486.7 | **7132** | 1 | 3245.9 | **9860** | 4 | 3601.8 | **35540** | 28 | 2521.2 | **355382** | 1 | 2708.9 | **11812** | 2 | 4921.0 | **13004** | 1 | 4486.7 | **7132** | 1 | 3185.9 | **10044** | 1 | 2569.8 | **12452** | 14 | 4881.3 | **91780** | 1 | 3245.9 | **9860** | 4 | 2646.6 | **48364** | 7 | 4597.0 | **48728** | 18 | 4515.0 | **127574** | 16 | 4277.0 | **119712** | 20 | 4808.5 | **133098** | 1 | 5028.1 | **6364** | 10 | 4604.6 | **69496** | 11 | 4914.6 | **71624** | 1 | 8285.7 | **3864** | 1 | 5028.1 | **6364** | 1 | 5774.6 | **5540** | 1 | 5025.3 | **6368** | 4 | 4354.6 | **29392** | 11 | 4778.4 | **73664** | 4 | 4378.7 | **29232** | 3 | 4718.4 | **20344** | 1 | 2904.6 | **11016** | 1 | 9825.5 | **3256** | 11 | 4635.4 | **75938** | 1 | 8285.7 | **3864** | 1 | 3855.6 | **8300** | 1 | 4804.2 | **6660** | 28 | 4549.2 | **196957** | 7 | 4415.0 | **50736** |
| 64000 | 1 | 13215.3 | **4840** | 1 | 4779.3 | **13392** | 6 | 4637.6 | **82800** | 1 | 10742.4 | **5960** | 1 | 10443.9 | **6128** | 2 | 4784.4 | **26752** | 14 | 3457.4 | **259155** | 1 | 6813.0 | **9392** | 1 | 7803.3 | **8200** | 1 | 10742.4 | **5960** | 1 | 8502.0 | **7528** | 1 | 6308.4 | **10144** | 5 | 4649.5 | **68824** | 1 | 10443.9 | **6128** | 2 | 3829.8 | **33424** | 2 | 3810.6 | **33592** | 6 | 4414.7 | **86982** | 6 | 4768.3 | **80528** | 6 | 4289.9 | **89513** | 1 | 16640.0 | **3848** | 3 | 4065.1 | **47232** | 3 | 3983.4 | **48200** | 1 | 19516.6 | **3280** | 1 | 16640.0 | **3848** | 1 | 15096.5 | **4240** | 1 | 12372.6 | **5176** | 1 | 3166.0 | **20216** | 3 | 3779.0 | **50806** | 1 | 3178.0 | **20136** | 1 | 4132.9 | **15488** | 1 | 8241.7 | **7760** | 1 | 23725.7 | **2696** | 4 | 4932.9 | **51896** | 1 | 19516.6 | **3280** | 1 | 12509.6 | **5120** | 1 | 11553.4 | **5536** | 11 | 4801.5 | **146622** | 3 | 4947.6 | **38808** |
# 各 ISL 详细拆解

## ISL=4000, `l20` (SOL), BS=9, TTFT=4852.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 240.071 | 5.1% | `context_qkv_gemm` (query_gemm, compute): GEMM 18000×8192×3072 (fp8)  → 单次 **1.8953 ms** × 62 层 = **117.511 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 18000×3072×6144 (fp8)  → 单次 **1.4215 ms** × 62 层 = **88.133 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.5553 ms** × 62 层 = **34.427 ms** |
| Logits + Other | 0.128 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 110,592,000B  → 单次 **0.1280 ms** × 1 层 = **0.128 ms** |
| * Elementwise / Norm | 63.488 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 442,368,000B  → 单次 **0.5120 ms** × 62 层 = **31.744 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 442,368,000B  → 单次 **0.5120 ms** × 62 层 = **31.744 ms** |
| * GEMM | 8.710 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 18000×256×3072 (float16)  → 单次 **0.1405 ms** × 62 层 = **8.710 ms** |
| * MoE Communication | 3873.261 | 82.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=18000·topk=8, H=3072, D+C=442,368,000+884,736,000B, intra on bw=25,000,000,000B/s  → 单次 **62.4720 ms** × 62 层 = **3873.261 ms** |
| * MoE Compute | 528.798 | 11.2% | `context_moe` (query_moe, compute): MoE tok=144000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **8.5290 ms** × 62 层 = **528.798 ms** |
| **总计** | **4714.457** | **100%** | |

> 通信合计:3873.26 ms(82.2%)  — 计算合计:841.20 ms(17.8%)  — 通信/计算 = 4.60×

## ISL=4000, `ascend_950pr` (SOL), BS=39, TTFT=4962.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 355.360 | 7.7% | `context_qkv_gemm` (query_gemm, compute): GEMM 78000×8192×3072 (nvfp4)  → 单次 **2.4537 ms** × 62 层 = **152.127 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 78000×3072×6144 (nvfp4)  → 单次 **1.8403 ms** × 62 层 = **114.096 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **1.4377 ms** × 62 层 = **89.137 ms** |
| Logits + Other | 0.300 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 479,232,000B  → 单次 **0.2995 ms** × 1 层 = **0.300 ms** |
| * Elementwise / Norm | 148.562 | 3.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,916,928,000B  → 单次 **1.1981 ms** × 62 层 = **74.281 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,916,928,000B  → 单次 **1.1981 ms** × 62 层 = **74.281 ms** |
| * GEMM | 20.179 | 0.4% | `context_router_gemm` (query_gemm, memory): GEMM 78000×256×3072 (float16)  → 单次 **0.3255 ms** × 62 层 = **20.179 ms** |
| * MoE Communication | 3396.941 | 73.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=78000·topk=8, H=3072, D+C=1,916,928,000+3,833,856,000B, intra on bw=1.500e+11B/s  → 单次 **54.7894 ms** × 62 层 = **3396.941 ms** |
| * MoE Compute | 684.573 | 14.9% | `context_moe` (query_moe, compute): MoE tok=312000·topk=8, H=3072, I=1536, E=256/EP=4  → 单次 **11.0415 ms** × 62 层 = **684.573 ms** |
| **总计** | **4605.915** | **100%** | |

> 通信合计:3396.94 ms(73.8%)  — 计算合计:1208.97 ms(26.2%)  — 通信/计算 = 2.81×

## ISL=4000, `b300_sxm` (SOL), BS=64, TTFT=1141.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 79.262 | 7.6% | `context_qkv_gemm` (query_gemm, compute): GEMM 128000×8192×3072 (nvfp4)  → 单次 **0.4909 ms** × 62 层 = **30.433 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.4194 ms** × 62 层 = **26.005 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×3072×6144 (nvfp4)  → 单次 **0.3681 ms** × 62 层 = **22.825 ms** |
| Logits + Other | 0.098 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 1 层 = **0.098 ms** |
| * Elementwise / Norm | 48.759 | 4.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 62 层 = **24.379 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 62 层 = **24.379 ms** |
| * GEMM | 6.615 | 0.6% | `context_router_gemm` (query_gemm, memory): GEMM 128000×256×3072 (float16)  → 单次 **0.1067 ms** × 62 层 = **6.615 ms** |
| * MoE Communication | 766.084 | 73.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=3072, D+C=3,145,728,000+6,291,456,000B, intra on bw=900,000,000,000B/s  → 单次 **12.3562 ms** × 62 层 = **766.084 ms** |
| * MoE Compute | 136.948 | 13.2% | `context_moe` (query_moe, compute): MoE tok=1024000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **2.2088 ms** × 62 层 = **136.948 ms** |
| **总计** | **1037.766** | **100%** | |

> 通信合计:766.08 ms(73.8%)  — 计算合计:271.68 ms(26.2%)  — 通信/计算 = 2.82×

## ISL=4000, `rtx4090_48gb` (SOL), BS=10, TTFT=4639.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 192.896 | 4.3% | `context_qkv_gemm` (query_gemm, compute): GEMM 20000×8192×3072 (fp8)  → 单次 **1.5229 ms** × 62 层 = **94.419 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 20000×3072×6144 (fp8)  → 单次 **1.1422 ms** × 62 层 = **70.815 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.4462 ms** × 62 层 = **27.662 ms** |
| Logits + Other | 0.122 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 122,880,000B  → 单次 **0.1219 ms** × 1 层 = **0.122 ms** |
| * Elementwise / Norm | 60.465 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 491,520,000B  → 单次 **0.4876 ms** × 62 层 = **30.232 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 491,520,000B  → 单次 **0.4876 ms** × 62 层 = **30.232 ms** |
| * GEMM | 8.285 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 20000×256×3072 (float16)  → 单次 **0.1336 ms** × 62 层 = **8.285 ms** |
| * MoE Communication | 3842.531 | 84.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=20000·topk=8, H=3072, D+C=491,520,000+983,040,000B, intra on bw=28,000,000,000B/s  → 单次 **61.9763 ms** × 62 层 = **3842.531 ms** |
| * MoE Compute | 424.887 | 9.4% | `context_moe` (query_moe, compute): MoE tok=160000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **6.8530 ms** × 62 层 = **424.887 ms** |
| **总计** | **4529.186** | **100%** | |

> 通信合计:3842.53 ms(84.8%)  — 计算合计:686.66 ms(15.2%)  — 通信/计算 = 5.60×

## ISL=4000, `h20_96gb` (SOL), BS=26, TTFT=4925.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1119.970 | 26.2% | `context_qkv_gemm` (query_gemm, compute): GEMM 52000×8192×3072 (fp8)  → 单次 **8.8420 ms** × 62 层 = **548.207 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 52000×3072×6144 (fp8)  → 单次 **6.6315 ms** × 62 层 = **411.155 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **2.5904 ms** × 62 层 = **160.608 ms** |
| Logits + Other | 0.078 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 319,488,000B  → 单次 **0.0779 ms** × 1 层 = **0.078 ms** |
| * Elementwise / Norm | 38.650 | 0.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,277,952,000B  → 单次 **0.3117 ms** × 62 层 = **19.325 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,277,952,000B  → 单次 **0.3117 ms** × 62 层 = **19.325 ms** |
| * GEMM | 34.263 | 0.8% | `context_router_gemm` (query_gemm, compute): GEMM 52000×256×3072 (float16)  → 单次 **0.5526 ms** × 62 层 = **34.263 ms** |
| * MoE Communication | 622.675 | 14.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=52000·topk=8, H=3072, D+C=1,277,952,000+2,555,904,000B, intra on bw=450,000,000,000B/s  → 单次 **10.0432 ms** × 62 层 = **622.675 ms** |
| * MoE Compute | 2466.931 | 57.6% | `context_moe` (query_moe, compute): MoE tok=416000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **39.7892 ms** × 62 层 = **2466.931 ms** |
| **总计** | **4282.567** | **100%** | |

> 通信合计:622.68 ms(14.5%)  — 计算合计:3659.89 ms(85.5%)  — 通信/计算 = 0.17×

## ISL=4000, `h800_sxm` (SOL), BS=37, TTFT=2967.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 238.386 | 8.4% | `context_qkv_gemm` (query_gemm, compute): GEMM 74000×8192×3072 (fp8)  → 单次 **1.8820 ms** × 62 层 = **116.686 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 74000×3072×6144 (fp8)  → 单次 **1.4115 ms** × 62 层 = **87.515 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.5514 ms** × 62 层 = **34.185 ms** |
| Logits + Other | 0.136 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 454,656,000B  → 单次 **0.1357 ms** × 1 层 = **0.136 ms** |
| * Elementwise / Norm | 67.316 | 2.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,818,624,000B  → 单次 **0.5429 ms** × 62 层 = **33.658 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,818,624,000B  → 单次 **0.5429 ms** × 62 层 = **33.658 ms** |
| * GEMM | 9.145 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 74000×256×3072 (float16)  → 单次 **0.1475 ms** × 62 层 = **9.145 ms** |
| * MoE Communication | 1991.029 | 70.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=74000·topk=8, H=3072, D+C=1,818,624,000+3,637,248,000B, intra on bw=200,000,000,000B/s  → 单次 **32.1134 ms** × 62 层 = **1991.029 ms** |
| * MoE Compute | 525.087 | 18.5% | `context_moe` (query_moe, compute): MoE tok=592000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **8.4691 ms** × 62 层 = **525.087 ms** |
| **总计** | **2831.098** | **100%** | |

> 通信合计:1991.03 ms(70.3%)  — 计算合计:840.07 ms(29.7%)  — 通信/计算 = 2.37×

## ISL=4000, `vera_rubin` (SOL), BS=64, TTFT=487.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.667 | 4.5% | `context_qkv_gemm` (query_gemm, compute): GEMM 128000×8192×3072 (nvfp4)  → 单次 **0.1288 ms** × 62 层 = **7.989 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.1079 ms** × 62 层 = **6.687 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×3072×6144 (nvfp4)  → 单次 **0.0966 ms** × 62 层 = **5.991 ms** |
| Logits + Other | 0.036 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0357 ms** × 1 层 = **0.036 ms** |
| * Elementwise / Norm | 17.730 | 3.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.1430 ms** × 62 层 = **8.865 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.1430 ms** × 62 层 = **8.865 ms** |
| * GEMM | 2.405 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 128000×256×3072 (float16)  → 单次 **0.0388 ms** × 62 层 = **2.405 ms** |
| * MoE Communication | 383.662 | 83.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=3072, D+C=3,145,728,000+6,291,456,000B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **6.1881 ms** × 62 层 = **383.662 ms** |
| * MoE Compute | 35.949 | 7.8% | `context_moe` (query_moe, compute): MoE tok=8192000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.5798 ms** × 62 层 = **35.949 ms** |
| **总计** | **460.449** | **100%** | |

> 通信合计:383.66 ms(83.3%)  — 计算合计:76.79 ms(16.7%)  — 通信/计算 = 5.00×

## ISL=4000, `rtx5090` (SOL), BS=8, TTFT=2098.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 69.527 | 3.4% | `context_qkv_gemm` (query_gemm, compute): GEMM 16000×8192×3072 (nvfp4)  → 单次 **0.4799 ms** × 62 层 = **29.755 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×3072×6144 (nvfp4)  → 单次 **0.3599 ms** × 62 层 = **22.316 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.2815 ms** × 62 层 = **17.456 ms** |
| Logits + Other | 0.055 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0546 ms** × 1 层 = **0.055 ms** |
| * Elementwise / Norm | 27.088 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2185 ms** × 62 层 = **13.544 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2185 ms** × 62 层 = **13.544 ms** |
| * GEMM | 3.724 | 0.2% | `context_router_gemm` (query_gemm, compute): GEMM 16000×256×3072 (float16)  → 单次 **0.0601 ms** × 62 层 = **3.724 ms** |
| * MoE Communication | 1793.842 | 88.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=3072, D+C=393,216,000+786,432,000B, intra on bw=48,000,000,000B/s  → 单次 **28.9329 ms** × 62 层 = **1793.842 ms** |
| * MoE Compute | 133.898 | 6.6% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **2.1596 ms** × 62 层 = **133.898 ms** |
| **总计** | **2028.134** | **100%** | |

> 通信合计:1793.84 ms(88.4%)  — 计算合计:234.29 ms(11.6%)  — 通信/计算 = 7.66×

## ISL=4000, `mi308x` (SOL), BS=33, TTFT=4946.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1036.364 | 23.8% | `context_qkv_gemm` (query_gemm, compute): GEMM 66000×8192×3072 (fp8)  → 单次 **8.1820 ms** × 62 层 = **507.284 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 66000×3072×6144 (fp8)  → 单次 **6.1365 ms** × 62 层 = **380.463 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **2.3971 ms** × 62 层 = **148.618 ms** |
| Logits + Other | 0.077 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 405,504,000B  → 单次 **0.0765 ms** × 1 层 = **0.077 ms** |
| * Elementwise / Norm | 37.949 | 0.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,622,016,000B  → 单次 **0.3060 ms** × 62 层 = **18.975 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,622,016,000B  → 单次 **0.3060 ms** × 62 层 = **18.975 ms** |
| * GEMM | 31.705 | 0.7% | `context_router_gemm` (query_gemm, compute): GEMM 66000×256×3072 (float16)  → 单次 **0.5114 ms** × 62 层 = **31.705 ms** |
| * MoE Communication | 963.278 | 22.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=66000·topk=8, H=3072, D+C=1,622,016,000+3,244,032,000B, intra on bw=4.480e+11B/s  → 单次 **15.5367 ms** × 62 层 = **963.278 ms** |
| * MoE Compute | 2282.776 | 52.5% | `context_moe` (query_moe, compute): MoE tok=528000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **36.8190 ms** × 62 层 = **2282.776 ms** |
| **总计** | **4352.149** | **100%** | |

> 通信合计:963.28 ms(22.1%)  — 计算合计:3388.87 ms(77.9%)  — 通信/计算 = 0.28×

## ISL=4000, `rtx4090` (SOL), BS=1, TTFT=465.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.290 | 4.2% | `context_qkv_gemm` (query_gemm, compute): GEMM 2000×8192×3072 (fp8)  → 单次 **0.1523 ms** × 62 层 = **9.442 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 2000×3072×6144 (fp8)  → 单次 **0.1142 ms** × 62 层 = **7.081 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.0446 ms** × 62 层 = **2.767 ms** |
| Logits + Other | 0.012 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 12,288,000B  → 单次 **0.0122 ms** × 1 层 = **0.012 ms** |
| * Elementwise / Norm | 6.046 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0488 ms** × 62 层 = **3.023 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0488 ms** × 62 层 = **3.023 ms** |
| * GEMM | 0.916 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 2000×256×3072 (float16)  → 单次 **0.0148 ms** × 62 层 = **0.916 ms** |
| * MoE Communication | 385.369 | 84.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=2000·topk=8, H=3072, D+C=49,152,000+98,304,000B, intra on bw=28,000,000,000B/s  → 单次 **6.2156 ms** × 62 层 = **385.369 ms** |
| * MoE Compute | 42.489 | 9.4% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.6853 ms** × 62 层 = **42.489 ms** |
| **总计** | **454.122** | **100%** | |

> 通信合计:385.37 ms(84.9%)  — 计算合计:68.75 ms(15.1%)  — 通信/计算 = 5.61×

## ISL=4000, `rtx_pro_5000` (SOL), BS=17, TTFT=4786.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 225.721 | 4.9% | `context_qkv_gemm` (query_gemm, compute): GEMM 34000×8192×3072 (nvfp4)  → 单次 **1.5585 ms** × 62 层 = **96.629 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 34000×3072×6144 (nvfp4)  → 单次 **1.1689 ms** × 62 层 = **72.472 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.9132 ms** × 62 层 = **56.619 ms** |
| Logits + Other | 0.155 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 208,896,000B  → 单次 **0.1554 ms** × 1 层 = **0.155 ms** |
| * Elementwise / Norm | 77.093 | 1.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 835,584,000B  → 单次 **0.6217 ms** × 62 层 = **38.546 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 835,584,000B  → 单次 **0.6217 ms** × 62 层 = **38.546 ms** |
| * GEMM | 12.101 | 0.3% | `context_router_gemm` (query_gemm, compute): GEMM 34000×256×3072 (float16)  → 单次 **0.1952 ms** × 62 层 = **12.101 ms** |
| * MoE Communication | 3810.520 | 83.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=34000·topk=8, H=3072, D+C=835,584,000+1,671,168,000B, intra on bw=48,000,000,000B/s  → 单次 **61.4600 ms** × 62 层 = **3810.520 ms** |
| * MoE Compute | 434.832 | 9.5% | `context_moe` (query_moe, compute): MoE tok=272000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **7.0134 ms** × 62 层 = **434.832 ms** |
| **总计** | **4560.422** | **100%** | |

> 通信合计:3810.52 ms(83.6%)  — 计算合计:749.90 ms(16.4%)  — 通信/计算 = 5.08×

## ISL=4000, `rtx_pro_6000` (SOL), BS=19, TTFT=4885.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 138.500 | 2.9% | `context_qkv_gemm` (query_gemm, compute): GEMM 38000×8192×3072 (nvfp4)  → 单次 **0.9563 ms** × 62 层 = **59.291 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 38000×3072×6144 (nvfp4)  → 单次 **0.7172 ms** × 62 层 = **44.468 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.5603 ms** × 62 层 = **34.741 ms** |
| Logits + Other | 0.146 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 233,472,000B  → 单次 **0.1462 ms** × 1 层 = **0.146 ms** |
| * Elementwise / Norm | 72.512 | 1.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 933,888,000B  → 单次 **0.5848 ms** × 62 层 = **36.256 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 933,888,000B  → 单次 **0.5848 ms** × 62 层 = **36.256 ms** |
| * GEMM | 9.880 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 38000×256×3072 (float16)  → 单次 **0.1594 ms** × 62 层 = **9.880 ms** |
| * MoE Communication | 4258.671 | 89.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=38000·topk=8, H=3072, D+C=933,888,000+1,867,776,000B, intra on bw=48,000,000,000B/s  → 单次 **68.6882 ms** × 62 层 = **4258.671 ms** |
| * MoE Compute | 266.808 | 5.6% | `context_moe` (query_moe, compute): MoE tok=304000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.3034 ms** × 62 层 = **266.808 ms** |
| **总计** | **4746.517** | **100%** | |

> 通信合计:4258.67 ms(89.7%)  — 计算合计:487.85 ms(10.3%)  — 通信/计算 = 8.73×

## ISL=4000, `mi355x` (SOL), BS=64, TTFT=1976.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 92.693 | 4.9% | `context_qkv_gemm` (query_gemm, compute): GEMM 128000×8192×3072 (nvfp4)  → 单次 **0.6400 ms** × 62 层 = **39.681 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×3072×6144 (nvfp4)  → 单次 **0.4800 ms** × 62 层 = **29.761 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.3750 ms** × 62 层 = **23.251 ms** |
| Logits + Other | 0.098 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 1 层 = **0.098 ms** |
| * Elementwise / Norm | 48.759 | 2.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 62 层 = **24.379 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 62 层 = **24.379 ms** |
| * GEMM | 6.615 | 0.4% | `context_router_gemm` (query_gemm, memory): GEMM 128000×256×3072 (float16)  → 单次 **0.1067 ms** × 62 层 = **6.615 ms** |
| * MoE Communication | 1556.337 | 82.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=3072, D+C=3,145,728,000+6,291,456,000B, intra on bw=5.375e+11B/s  → 单次 **25.1022 ms** × 62 层 = **1556.337 ms** |
| * MoE Compute | 178.566 | 9.5% | `context_moe` (query_moe, compute): MoE tok=1024000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **2.8801 ms** × 62 层 = **178.566 ms** |
| **总计** | **1883.068** | **100%** | |

> 通信合计:1556.34 ms(82.6%)  — 计算合计:326.73 ms(17.4%)  — 通信/计算 = 4.76×

## ISL=4000, `h20` (SOL), BS=26, TTFT=4925.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1119.970 | 26.2% | `context_qkv_gemm` (query_gemm, compute): GEMM 52000×8192×3072 (fp8)  → 单次 **8.8420 ms** × 62 层 = **548.207 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 52000×3072×6144 (fp8)  → 单次 **6.6315 ms** × 62 层 = **411.155 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **2.5904 ms** × 62 层 = **160.608 ms** |
| Logits + Other | 0.078 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 319,488,000B  → 单次 **0.0779 ms** × 1 层 = **0.078 ms** |
| * Elementwise / Norm | 38.650 | 0.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,277,952,000B  → 单次 **0.3117 ms** × 62 层 = **19.325 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,277,952,000B  → 单次 **0.3117 ms** × 62 层 = **19.325 ms** |
| * GEMM | 34.263 | 0.8% | `context_router_gemm` (query_gemm, compute): GEMM 52000×256×3072 (float16)  → 单次 **0.5526 ms** × 62 层 = **34.263 ms** |
| * MoE Communication | 622.675 | 14.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=52000·topk=8, H=3072, D+C=1,277,952,000+2,555,904,000B, intra on bw=450,000,000,000B/s  → 单次 **10.0432 ms** × 62 层 = **622.675 ms** |
| * MoE Compute | 2466.931 | 57.6% | `context_moe` (query_moe, compute): MoE tok=416000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **39.7892 ms** × 62 层 = **2466.931 ms** |
| **总计** | **4282.567** | **100%** | |

> 通信合计:622.68 ms(14.5%)  — 计算合计:3659.89 ms(85.5%)  — 通信/计算 = 0.17×

## ISL=4000, `h100_sxm` (SOL), BS=37, TTFT=1862.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 238.506 | 13.8% | `context_qkv_gemm` (query_gemm, compute): GEMM 74000×8192×3072 (fp8)  → 单次 **1.8830 ms** × 62 层 = **116.745 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 74000×3072×6144 (fp8)  → 单次 **1.4122 ms** × 62 层 = **87.559 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.5517 ms** × 62 层 = **34.203 ms** |
| Logits + Other | 0.136 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 454,656,000B  → 单次 **0.1357 ms** × 1 层 = **0.136 ms** |
| * Elementwise / Norm | 67.316 | 3.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,818,624,000B  → 单次 **0.5429 ms** × 62 层 = **33.658 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,818,624,000B  → 单次 **0.5429 ms** × 62 层 = **33.658 ms** |
| * GEMM | 9.145 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 74000×256×3072 (float16)  → 单次 **0.1475 ms** × 62 层 = **9.145 ms** |
| * MoE Communication | 885.590 | 51.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=74000·topk=8, H=3072, D+C=1,818,624,000+3,637,248,000B, intra on bw=450,000,000,000B/s  → 单次 **14.2837 ms** × 62 层 = **885.590 ms** |
| * MoE Compute | 525.352 | 30.4% | `context_moe` (query_moe, compute): MoE tok=592000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **8.4734 ms** × 62 层 = **525.352 ms** |
| **总计** | **1726.046** | **100%** | |

> 通信合计:885.59 ms(51.3%)  — 计算合计:840.46 ms(48.7%)  — 通信/计算 = 1.05×

## ISL=4000, `h200_sxm` (SOL), BS=64, TTFT=3182.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 412.552 | 14.0% | `context_qkv_gemm` (query_gemm, compute): GEMM 128000×8192×3072 (fp8)  → 单次 **3.2571 ms** × 62 层 = **201.937 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×3072×6144 (fp8)  → 单次 **2.4428 ms** × 62 层 = **151.453 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.9542 ms** × 62 层 = **59.161 ms** |
| Logits + Other | 0.164 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1638 ms** × 1 层 = **0.164 ms** |
| * Elementwise / Norm | 81.265 | 2.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.6554 ms** × 62 层 = **40.632 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.6554 ms** × 62 层 = **40.632 ms** |
| * GEMM | 12.621 | 0.4% | `context_router_gemm` (query_gemm, compute): GEMM 128000×256×3072 (float16)  → 单次 **0.2036 ms** × 62 层 = **12.621 ms** |
| * MoE Communication | 1530.927 | 52.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=3072, D+C=3,145,728,000+6,291,456,000B, intra on bw=450,000,000,000B/s  → 单次 **24.6924 ms** × 62 层 = **1530.927 ms** |
| * MoE Compute | 908.718 | 30.8% | `context_moe` (query_moe, compute): MoE tok=1024000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **14.6567 ms** × 62 层 = **908.718 ms** |
| **总计** | **2946.246** | **100%** | |

> 通信合计:1530.93 ms(52.0%)  — 计算合计:1415.32 ms(48.0%)  — 通信/计算 = 1.08×

## ISL=4000, `gb200` (SOL), BS=64, TTFT=1188.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 93.305 | 8.5% | `context_qkv_gemm` (query_gemm, compute): GEMM 128000×8192×3072 (nvfp4)  → 单次 **0.6442 ms** × 62 层 = **39.943 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×3072×6144 (nvfp4)  → 单次 **0.4832 ms** × 62 层 = **29.957 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.3775 ms** × 62 层 = **23.404 ms** |
| Logits + Other | 0.098 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 1 层 = **0.098 ms** |
| * Elementwise / Norm | 48.759 | 4.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 62 层 = **24.379 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 62 层 = **24.379 ms** |
| * GEMM | 6.615 | 0.6% | `context_router_gemm` (query_gemm, memory): GEMM 128000×256×3072 (float16)  → 单次 **0.1067 ms** × 62 层 = **6.615 ms** |
| * MoE Communication | 766.084 | 70.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=3072, D+C=3,145,728,000+6,291,456,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **12.3562 ms** × 62 层 = **766.084 ms** |
| * MoE Compute | 179.744 | 16.4% | `context_moe` (query_moe, compute): MoE tok=8192000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **2.8991 ms** × 62 层 = **179.744 ms** |
| **总计** | **1094.605** | **100%** | |

> 通信合计:766.08 ms(70.0%)  — 计算合计:328.52 ms(30.0%)  — 通信/计算 = 2.33×

## ISL=4000, `b200_sxm` (SOL), BS=64, TTFT=1229.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 103.672 | 9.2% | `context_qkv_gemm` (query_gemm, compute): GEMM 128000×8192×3072 (nvfp4)  → 单次 **0.7158 ms** × 62 层 = **44.381 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×3072×6144 (nvfp4)  → 单次 **0.5369 ms** × 62 层 = **33.286 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.4194 ms** × 62 层 = **26.005 ms** |
| Logits + Other | 0.098 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 1 层 = **0.098 ms** |
| * Elementwise / Norm | 48.759 | 4.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 62 层 = **24.379 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 62 层 = **24.379 ms** |
| * GEMM | 6.615 | 0.6% | `context_router_gemm` (query_gemm, memory): GEMM 128000×256×3072 (float16)  → 单次 **0.1067 ms** × 62 层 = **6.615 ms** |
| * MoE Communication | 766.084 | 68.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=3072, D+C=3,145,728,000+6,291,456,000B, intra on bw=900,000,000,000B/s  → 单次 **12.3562 ms** × 62 层 = **766.084 ms** |
| * MoE Compute | 199.716 | 17.8% | `context_moe` (query_moe, compute): MoE tok=1024000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **3.2212 ms** × 62 层 = **199.716 ms** |
| **总计** | **1124.944** | **100%** | |

> 通信合计:766.08 ms(68.1%)  — 计算合计:358.86 ms(31.9%)  — 通信/计算 = 2.13×

## ISL=4000, `gb300` (SOL), BS=64, TTFT=1105.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 70.005 | 6.9% | `context_qkv_gemm` (query_gemm, compute): GEMM 128000×8192×3072 (nvfp4)  → 单次 **0.4295 ms** × 62 层 = **26.629 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.3775 ms** × 62 层 = **23.404 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×3072×6144 (nvfp4)  → 单次 **0.3221 ms** × 62 层 = **19.972 ms** |
| Logits + Other | 0.098 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 1 层 = **0.098 ms** |
| * Elementwise / Norm | 48.759 | 4.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 62 层 = **24.379 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 62 层 = **24.379 ms** |
| * GEMM | 6.615 | 0.7% | `context_router_gemm` (query_gemm, memory): GEMM 128000×256×3072 (float16)  → 单次 **0.1067 ms** × 62 层 = **6.615 ms** |
| * MoE Communication | 766.084 | 75.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=3072, D+C=3,145,728,000+6,291,456,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **12.3562 ms** × 62 层 = **766.084 ms** |
| * MoE Compute | 119.830 | 11.8% | `context_moe` (query_moe, compute): MoE tok=8192000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **1.9327 ms** × 62 层 = **119.830 ms** |
| **总计** | **1011.390** | **100%** | |

> 通信合计:766.08 ms(75.7%)  — 计算合计:245.31 ms(24.3%)  — 通信/计算 = 3.12×

## ISL=32000, `h20_96gb` (SOL), BS=1, TTFT=3245.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 690.530 | 41.5% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **6.3765 ms** × 62 层 = **395.342 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×8192×3072 (fp8)  → 单次 **2.7206 ms** × 62 层 = **168.679 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×3072×6144 (fp8)  → 单次 **2.0405 ms** × 62 层 = **126.509 ms** |
| Logits + Other | 0.024 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0240 ms** × 1 层 = **0.024 ms** |
| * Elementwise / Norm | 11.892 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0959 ms** × 62 层 = **5.946 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0959 ms** × 62 层 = **5.946 ms** |
| * GEMM | 10.542 | 0.6% | `context_router_gemm` (query_gemm, compute): GEMM 16000×256×3072 (float16)  → 单次 **0.1700 ms** × 62 层 = **10.542 ms** |
| * MoE Communication | 192.451 | 11.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=3072, D+C=393,216,000+786,432,000B, intra on bw=450,000,000,000B/s  → 单次 **3.1040 ms** × 62 层 = **192.451 ms** |
| * MoE Compute | 759.056 | 45.6% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **12.2428 ms** × 62 层 = **759.056 ms** |
| **总计** | **1664.495** | **100%** | |

> 通信合计:192.45 ms(11.6%)  — 计算合计:1472.04 ms(88.4%)  — 通信/计算 = 0.13×

## ISL=32000, `h20` (SOL), BS=1, TTFT=3245.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 690.530 | 41.5% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **6.3765 ms** × 62 层 = **395.342 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×8192×3072 (fp8)  → 单次 **2.7206 ms** × 62 层 = **168.679 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×3072×6144 (fp8)  → 单次 **2.0405 ms** × 62 层 = **126.509 ms** |
| Logits + Other | 0.024 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0240 ms** × 1 层 = **0.024 ms** |
| * Elementwise / Norm | 11.892 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0959 ms** × 62 层 = **5.946 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0959 ms** × 62 层 = **5.946 ms** |
| * GEMM | 10.542 | 0.6% | `context_router_gemm` (query_gemm, compute): GEMM 16000×256×3072 (float16)  → 单次 **0.1700 ms** × 62 层 = **10.542 ms** |
| * MoE Communication | 192.451 | 11.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=3072, D+C=393,216,000+786,432,000B, intra on bw=450,000,000,000B/s  → 单次 **3.1040 ms** × 62 层 = **192.451 ms** |
| * MoE Compute | 759.056 | 45.6% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **12.2428 ms** × 62 层 = **759.056 ms** |
| **总计** | **1664.495** | **100%** | |

> 通信合计:192.45 ms(11.6%)  — 计算合计:1472.04 ms(88.4%)  — 通信/计算 = 0.13×

## ISL=32000, `gb200` (SOL), BS=18, TTFT=4515.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 578.552 | 20.4% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **6.7948 ms** × 62 层 = **421.276 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 288000×8192×3072 (nvfp4)  → 单次 **1.4496 ms** × 62 层 = **89.872 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 288000×3072×6144 (nvfp4)  → 单次 **1.0872 ms** × 62 层 = **67.404 ms** |
| Logits + Other | 0.221 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,769,472,000B  → 单次 **0.2212 ms** × 1 层 = **0.221 ms** |
| * Elementwise / Norm | 109.707 | 3.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 7,077,888,000B  → 单次 **0.8847 ms** × 62 层 = **54.854 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 7,077,888,000B  → 单次 **0.8847 ms** × 62 层 = **54.854 ms** |
| * GEMM | 14.868 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 288000×256×3072 (float16)  → 单次 **0.2398 ms** × 62 层 = **14.868 ms** |
| * MoE Communication | 1722.138 | 60.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=288000·topk=8, H=3072, D+C=7,077,888,000+14,155,776,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **27.7764 ms** × 62 层 = **1722.138 ms** |
| * MoE Compute | 404.425 | 14.3% | `context_moe` (query_moe, compute): MoE tok=18432000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **6.5230 ms** × 62 层 = **404.425 ms** |
| **总计** | **2829.912** | **100%** | |

> 通信合计:1722.14 ms(60.9%)  — 计算合计:1107.77 ms(39.1%)  — 通信/计算 = 1.55×

## ISL=32000, `mi308x` (SOL), BS=2, TTFT=4921.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1006.881 | 38.5% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **9.2977 ms** × 62 层 = **576.459 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×8192×3072 (fp8)  → 单次 **3.9670 ms** × 62 层 = **245.956 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×3072×6144 (fp8)  → 单次 **2.9753 ms** × 62 层 = **184.467 ms** |
| Logits + Other | 0.037 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0371 ms** × 1 层 = **0.037 ms** |
| * Elementwise / Norm | 18.400 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1484 ms** × 62 层 = **9.200 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1484 ms** × 62 层 = **9.200 ms** |
| * GEMM | 15.372 | 0.6% | `context_router_gemm` (query_gemm, compute): GEMM 32000×256×3072 (float16)  → 单次 **0.2479 ms** × 62 层 = **15.372 ms** |
| * MoE Communication | 467.682 | 17.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=4.480e+11B/s  → 单次 **7.5433 ms** × 62 层 = **467.682 ms** |
| * MoE Compute | 1106.800 | 42.3% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **17.8516 ms** × 62 层 = **1106.800 ms** |
| **总计** | **2615.173** | **100%** | |

> 通信合计:467.68 ms(17.9%)  — 计算合计:2147.49 ms(82.1%)  — 通信/计算 = 0.22×

## ISL=32000, `b200_sxm` (SOL), BS=16, TTFT=4277.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 571.410 | 21.9% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **6.7109 ms** × 62 层 = **416.075 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 256000×8192×3072 (nvfp4)  → 单次 **1.4317 ms** × 62 层 = **88.763 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 256000×3072×6144 (nvfp4)  → 单次 **1.0737 ms** × 62 层 = **66.572 ms** |
| Logits + Other | 0.197 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 1 层 = **0.197 ms** |
| * Elementwise / Norm | 97.518 | 3.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 62 层 = **48.759 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 62 层 = **48.759 ms** |
| * GEMM | 13.218 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 256000×256×3072 (float16)  → 单次 **0.2132 ms** × 62 层 = **13.218 ms** |
| * MoE Communication | 1530.927 | 58.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=3072, D+C=6,291,456,000+12,582,912,000B, intra on bw=900,000,000,000B/s  → 单次 **24.6924 ms** × 62 层 = **1530.927 ms** |
| * MoE Compute | 399.432 | 15.3% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **6.4425 ms** × 62 层 = **399.432 ms** |
| **总计** | **2612.701** | **100%** | |

> 通信合计:1530.93 ms(58.6%)  — 计算合计:1081.77 ms(41.4%)  — 通信/计算 = 1.42×

## ISL=32000, `gb300` (SOL), BS=20, TTFT=4808.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 584.585 | 19.9% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **7.5497 ms** × 62 层 = **468.084 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 320000×8192×3072 (nvfp4)  → 单次 **1.0737 ms** × 62 层 = **66.572 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 320000×3072×6144 (nvfp4)  → 单次 **0.8053 ms** × 62 层 = **49.929 ms** |
| Logits + Other | 0.246 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,966,080,000B  → 单次 **0.2458 ms** × 1 层 = **0.246 ms** |
| * Elementwise / Norm | 121.897 | 4.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 7,864,320,000B  → 单次 **0.9830 ms** × 62 层 = **60.948 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 7,864,320,000B  → 单次 **0.9830 ms** × 62 层 = **60.948 ms** |
| * GEMM | 16.519 | 0.6% | `context_router_gemm` (query_gemm, memory): GEMM 320000×256×3072 (float16)  → 单次 **0.2664 ms** × 62 层 = **16.519 ms** |
| * MoE Communication | 1913.349 | 65.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=320000·topk=8, H=3072, D+C=7,864,320,000+15,728,640,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **30.8605 ms** × 62 层 = **1913.349 ms** |
| * MoE Compute | 299.574 | 10.2% | `context_moe` (query_moe, compute): MoE tok=20480000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **4.8318 ms** × 62 层 = **299.574 ms** |
| **总计** | **2936.170** | **100%** | |

> 通信合计:1913.35 ms(65.2%)  — 计算合计:1022.82 ms(34.8%)  — 通信/计算 = 1.87×

## ISL=32000, `rtx4090_48gb` (SOL), BS=1, TTFT=4486.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 309.224 | 8.2% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **2.8554 ms** × 62 层 = **177.037 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×8192×3072 (fp8)  → 单次 **1.2183 ms** × 62 层 = **75.536 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×3072×6144 (fp8)  → 单次 **0.9137 ms** × 62 层 = **56.652 ms** |
| Logits + Other | 0.098 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0975 ms** × 1 层 = **0.098 ms** |
| * Elementwise / Norm | 48.372 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.3901 ms** × 62 层 = **24.186 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.3901 ms** × 62 层 = **24.186 ms** |
| * GEMM | 6.647 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 16000×256×3072 (float16)  → 单次 **0.1072 ms** × 62 层 = **6.647 ms** |
| * MoE Communication | 3074.273 | 81.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=3072, D+C=393,216,000+786,432,000B, intra on bw=28,000,000,000B/s  → 单次 **49.5850 ms** × 62 层 = **3074.273 ms** |
| * MoE Compute | 339.910 | 9.0% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **5.4824 ms** × 62 层 = **339.910 ms** |
| **总计** | **3778.523** | **100%** | |

> 通信合计:3074.27 ms(81.4%)  — 计算合计:704.25 ms(18.6%)  — 通信/计算 = 4.37×

## ISL=32000, `b300_sxm` (SOL), BS=19, TTFT=4871.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 620.576 | 21.4% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **7.9692 ms** × 62 层 = **494.089 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 304000×8192×3072 (nvfp4)  → 单次 **1.1658 ms** × 62 层 = **72.278 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 304000×3072×6144 (nvfp4)  → 单次 **0.8743 ms** × 62 层 = **54.209 ms** |
| Logits + Other | 0.233 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,867,776,000B  → 单次 **0.2335 ms** × 1 层 = **0.233 ms** |
| * Elementwise / Norm | 115.802 | 4.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 7,471,104,000B  → 单次 **0.9339 ms** × 62 层 = **57.901 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 7,471,104,000B  → 单次 **0.9339 ms** × 62 层 = **57.901 ms** |
| * GEMM | 15.694 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 304000×256×3072 (float16)  → 单次 **0.2531 ms** × 62 层 = **15.694 ms** |
| * MoE Communication | 1817.744 | 62.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=304000·topk=8, H=3072, D+C=7,471,104,000+14,942,208,000B, intra on bw=900,000,000,000B/s  → 单次 **29.3184 ms** × 62 层 = **1817.744 ms** |
| * MoE Compute | 325.252 | 11.2% | `context_moe` (query_moe, compute): MoE tok=2432000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **5.2460 ms** × 62 层 = **325.252 ms** |
| **总计** | **2895.301** | **100%** | |

> 通信合计:1817.74 ms(62.8%)  — 计算合计:1077.56 ms(37.2%)  — 通信/计算 = 1.69×

## ISL=32000, `l20` (SOL), BS=1, TTFT=5384.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 427.609 | 9.7% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **3.9486 ms** × 62 层 = **244.814 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×8192×3072 (fp8)  → 单次 **1.6847 ms** × 62 层 = **104.454 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×3072×6144 (fp8)  → 单次 **1.2636 ms** × 62 层 = **78.340 ms** |
| Logits + Other | 0.114 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.1138 ms** × 1 层 = **0.114 ms** |
| * Elementwise / Norm | 56.434 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.4551 ms** × 62 层 = **28.217 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.4551 ms** × 62 层 = **28.217 ms** |
| * GEMM | 7.755 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 16000×256×3072 (float16)  → 单次 **0.1251 ms** × 62 层 = **7.755 ms** |
| * MoE Communication | 3443.037 | 78.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=3072, D+C=393,216,000+786,432,000B, intra on bw=25,000,000,000B/s  → 单次 **55.5328 ms** × 62 层 = **3443.037 ms** |
| * MoE Compute | 470.043 | 10.7% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **7.5813 ms** × 62 层 = **470.043 ms** |
| **总计** | **4404.991** | **100%** | |

> 通信合计:3443.04 ms(78.2%)  — 计算合计:961.95 ms(21.8%)  — 通信/计算 = 3.58×

## ISL=32000, `rtx4090` (SOL), BS=1, TTFT=4486.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 309.224 | 8.2% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **2.8554 ms** × 62 层 = **177.037 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×8192×3072 (fp8)  → 单次 **1.2183 ms** × 62 层 = **75.536 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×3072×6144 (fp8)  → 单次 **0.9137 ms** × 62 层 = **56.652 ms** |
| Logits + Other | 0.098 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0975 ms** × 1 层 = **0.098 ms** |
| * Elementwise / Norm | 48.372 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.3901 ms** × 62 层 = **24.186 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.3901 ms** × 62 层 = **24.186 ms** |
| * GEMM | 6.647 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 16000×256×3072 (float16)  → 单次 **0.1072 ms** × 62 层 = **6.647 ms** |
| * MoE Communication | 3074.273 | 81.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=3072, D+C=393,216,000+786,432,000B, intra on bw=28,000,000,000B/s  → 单次 **49.5850 ms** × 62 层 = **3074.273 ms** |
| * MoE Compute | 339.910 | 9.0% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **5.4824 ms** × 62 层 = **339.910 ms** |
| **总计** | **3778.523** | **100%** | |

> 通信合计:3074.27 ms(81.4%)  — 计算合计:704.25 ms(18.6%)  — 通信/计算 = 4.37×

## ISL=32000, `h100_sxm` (SOL), BS=4, TTFT=2646.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 413.340 | 24.3% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **3.8169 ms** × 62 层 = **236.645 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (fp8)  → 单次 **1.6285 ms** × 62 层 = **100.969 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (fp8)  → 单次 **1.2214 ms** × 62 层 = **75.726 ms** |
| Logits + Other | 0.117 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1174 ms** × 1 层 = **0.117 ms** |
| * Elementwise / Norm | 58.219 | 3.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 62 层 = **29.110 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 62 层 = **29.110 ms** |
| * GEMM | 7.913 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 64000×256×3072 (float16)  → 单次 **0.1276 ms** × 62 层 = **7.913 ms** |
| * MoE Communication | 766.084 | 45.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=450,000,000,000B/s  → 单次 **12.3562 ms** × 62 层 = **766.084 ms** |
| * MoE Compute | 454.359 | 26.7% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **7.3284 ms** × 62 层 = **454.359 ms** |
| **总计** | **1700.033** | **100%** | |

> 通信合计:766.08 ms(45.1%)  — 计算合计:933.95 ms(54.9%)  — 通信/计算 = 0.82×

## ISL=32000, `h200_sxm` (SOL), BS=7, TTFT=4597.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 723.346 | 24.6% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **6.6795 ms** × 62 层 = **414.129 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 112000×8192×3072 (fp8)  → 单次 **2.8499 ms** × 62 层 = **176.695 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 112000×3072×6144 (fp8)  → 单次 **2.1374 ms** × 62 层 = **132.521 ms** |
| Logits + Other | 0.143 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 688,128,000B  → 单次 **0.1434 ms** × 1 层 = **0.143 ms** |
| * Elementwise / Norm | 71.107 | 2.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,752,512,000B  → 单次 **0.5734 ms** × 62 层 = **35.553 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,752,512,000B  → 单次 **0.5734 ms** × 62 层 = **35.553 ms** |
| * GEMM | 11.043 | 0.4% | `context_router_gemm` (query_gemm, compute): GEMM 112000×256×3072 (float16)  → 单次 **0.1781 ms** × 62 层 = **11.043 ms** |
| * MoE Communication | 1339.716 | 45.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=112000·topk=8, H=3072, D+C=2,752,512,000+5,505,024,000B, intra on bw=450,000,000,000B/s  → 单次 **21.6083 ms** × 62 层 = **1339.716 ms** |
| * MoE Compute | 795.128 | 27.0% | `context_moe` (query_moe, compute): MoE tok=896000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **12.8246 ms** × 62 层 = **795.128 ms** |
| **总计** | **2940.484** | **100%** | |

> 通信合计:1339.72 ms(45.6%)  — 计算合计:1600.77 ms(54.4%)  — 通信/计算 = 0.84×

## ISL=32000, `h800_sxm` (SOL), BS=4, TTFT=3601.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 413.132 | 15.6% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **3.8149 ms** × 62 层 = **236.526 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (fp8)  → 单次 **1.6277 ms** × 62 层 = **100.918 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (fp8)  → 单次 **1.2208 ms** × 62 层 = **75.688 ms** |
| Logits + Other | 0.117 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1174 ms** × 1 层 = **0.117 ms** |
| * Elementwise / Norm | 58.219 | 2.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 62 层 = **29.110 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 62 层 = **29.110 ms** |
| * GEMM | 7.913 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 64000×256×3072 (float16)  → 单次 **0.1276 ms** × 62 层 = **7.913 ms** |
| * MoE Communication | 1722.138 | 64.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=200,000,000,000B/s  → 单次 **27.7764 ms** × 62 层 = **1722.138 ms** |
| * MoE Compute | 454.129 | 17.1% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **7.3247 ms** × 62 层 = **454.129 ms** |
| **总计** | **2655.649** | **100%** | |

> 通信合计:1722.14 ms(64.8%)  — 计算合计:933.51 ms(35.2%)  — 通信/计算 = 1.84×

## ISL=32000, `mi355x` (SOL), BS=14, TTFT=4881.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 447.035 | 12.5% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **5.2502 ms** × 62 层 = **325.511 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 224000×8192×3072 (nvfp4)  → 单次 **1.1200 ms** × 62 层 = **69.442 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 224000×3072×6144 (nvfp4)  → 单次 **0.8400 ms** × 62 层 = **52.082 ms** |
| Logits + Other | 0.172 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,376,256,000B  → 单次 **0.1720 ms** × 1 层 = **0.172 ms** |
| * Elementwise / Norm | 85.328 | 2.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 5,505,024,000B  → 单次 **0.6881 ms** × 62 层 = **42.664 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 5,505,024,000B  → 单次 **0.6881 ms** × 62 层 = **42.664 ms** |
| * GEMM | 11.567 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 224000×256×3072 (float16)  → 单次 **0.1866 ms** × 62 层 = **11.567 ms** |
| * MoE Communication | 2722.661 | 76.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=224000·topk=8, H=3072, D+C=5,505,024,000+11,010,048,000B, intra on bw=5.375e+11B/s  → 单次 **43.9139 ms** × 62 层 = **2722.661 ms** |
| * MoE Compute | 312.490 | 8.7% | `context_moe` (query_moe, compute): MoE tok=1792000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **5.0402 ms** × 62 层 = **312.490 ms** |
| **总计** | **3579.252** | **100%** | |

> 通信合计:2722.66 ms(76.1%)  — 计算合计:856.59 ms(23.9%)  — 通信/计算 = 3.18×

## ISL=32000, `rtx_pro_5000` (SOL), BS=1, TTFT=3185.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 292.731 | 12.5% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **3.4380 ms** × 62 层 = **213.153 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×8192×3072 (nvfp4)  → 单次 **0.7334 ms** × 62 层 = **45.473 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×3072×6144 (nvfp4)  → 单次 **0.5501 ms** × 62 层 = **34.105 ms** |
| Logits + Other | 0.073 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0731 ms** × 1 层 = **0.073 ms** |
| * Elementwise / Norm | 36.279 | 1.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2926 ms** × 62 层 = **18.139 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2926 ms** × 62 层 = **18.139 ms** |
| * GEMM | 5.694 | 0.2% | `context_router_gemm` (query_gemm, compute): GEMM 16000×256×3072 (float16)  → 单次 **0.0918 ms** × 62 层 = **5.694 ms** |
| * MoE Communication | 1793.842 | 76.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=3072, D+C=393,216,000+786,432,000B, intra on bw=48,000,000,000B/s  → 单次 **28.9329 ms** × 62 层 = **1793.842 ms** |
| * MoE Compute | 204.627 | 8.8% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **3.3004 ms** × 62 层 = **204.627 ms** |
| **总计** | **2333.246** | **100%** | |

> 通信合计:1793.84 ms(76.9%)  — 计算合计:539.40 ms(23.1%)  — 通信/计算 = 3.33×

## ISL=32000, `rtx5090` (SOL), BS=1, TTFT=2708.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 191.715 | 8.9% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **2.2523 ms** × 62 层 = **139.644 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×8192×3072 (nvfp4)  → 单次 **0.4799 ms** × 62 层 = **29.755 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×3072×6144 (nvfp4)  → 单次 **0.3599 ms** × 62 层 = **22.316 ms** |
| Logits + Other | 0.055 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0546 ms** × 1 层 = **0.055 ms** |
| * Elementwise / Norm | 27.088 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2185 ms** × 62 层 = **13.544 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2185 ms** × 62 层 = **13.544 ms** |
| * GEMM | 3.724 | 0.2% | `context_router_gemm` (query_gemm, compute): GEMM 16000×256×3072 (float16)  → 单次 **0.0601 ms** × 62 层 = **3.724 ms** |
| * MoE Communication | 1793.842 | 83.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=3072, D+C=393,216,000+786,432,000B, intra on bw=48,000,000,000B/s  → 单次 **28.9329 ms** × 62 层 = **1793.842 ms** |
| * MoE Compute | 133.898 | 6.2% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **2.1596 ms** × 62 层 = **133.898 ms** |
| **总计** | **2150.322** | **100%** | |

> 通信合计:1793.84 ms(83.4%)  — 计算合计:356.48 ms(16.6%)  — 通信/计算 = 5.03×

## ISL=32000, `ascend_950pr` (SOL), BS=3, TTFT=4974.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 602.659 | 18.7% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **7.0779 ms** × 62 层 = **438.829 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 48000×8192×3072 (nvfp4)  → 单次 **1.5099 ms** × 62 层 = **93.617 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 48000×3072×6144 (nvfp4)  → 单次 **1.1325 ms** × 62 层 = **70.213 ms** |
| Logits + Other | 0.184 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 294,912,000B  → 单次 **0.1843 ms** × 1 层 = **0.184 ms** |
| * Elementwise / Norm | 91.423 | 2.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.7373 ms** × 62 层 = **45.711 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.7373 ms** × 62 层 = **45.711 ms** |
| * GEMM | 12.441 | 0.4% | `context_router_gemm` (query_gemm, memory): GEMM 48000×256×3072 (float16)  → 单次 **0.2007 ms** × 62 层 = **12.441 ms** |
| * MoE Communication | 2090.902 | 65.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=48000·topk=8, H=3072, D+C=1,179,648,000+2,359,296,000B, intra on bw=1.500e+11B/s  → 单次 **33.7242 ms** × 62 层 = **2090.902 ms** |
| * MoE Compute | 421.276 | 13.1% | `context_moe` (query_moe, compute): MoE tok=192000·topk=8, H=3072, I=1536, E=256/EP=4  → 单次 **6.7948 ms** × 62 层 = **421.276 ms** |
| **总计** | **3218.885** | **100%** | |

> 通信合计:2090.90 ms(65.0%)  — 计算合计:1127.98 ms(35.0%)  — 通信/计算 = 1.85×

## ISL=32000, `rtx_pro_6000` (SOL), BS=1, TTFT=2569.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 160.709 | 7.6% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **1.8874 ms** × 62 层 = **117.021 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×8192×3072 (nvfp4)  → 单次 **0.4027 ms** × 62 层 = **24.964 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×3072×6144 (nvfp4)  → 单次 **0.3020 ms** × 62 层 = **18.723 ms** |
| Logits + Other | 0.062 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0616 ms** × 1 层 = **0.062 ms** |
| * Elementwise / Norm | 30.531 | 1.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2462 ms** × 62 层 = **15.266 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2462 ms** × 62 层 = **15.266 ms** |
| * GEMM | 4.196 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 16000×256×3072 (float16)  → 单次 **0.0677 ms** × 62 层 = **4.196 ms** |
| * MoE Communication | 1793.842 | 85.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=3072, D+C=393,216,000+786,432,000B, intra on bw=48,000,000,000B/s  → 单次 **28.9329 ms** × 62 层 = **1793.842 ms** |
| * MoE Compute | 112.340 | 5.3% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **1.8119 ms** × 62 层 = **112.340 ms** |
| **总计** | **2101.680** | **100%** | |

> 通信合计:1793.84 ms(85.4%)  — 计算合计:307.84 ms(14.6%)  — 通信/计算 = 5.83×

## ISL=32000, `vera_rubin` (SOL), BS=28, TTFT=2521.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 236.164 | 13.3% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **3.0199 ms** × 62 层 = **187.234 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 448000×8192×3072 (nvfp4)  → 单次 **0.4510 ms** × 62 层 = **27.960 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 448000×3072×6144 (nvfp4)  → 单次 **0.3382 ms** × 62 层 = **20.970 ms** |
| Logits + Other | 0.125 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 2,752,512,000B  → 单次 **0.1251 ms** × 1 层 = **0.125 ms** |
| * Elementwise / Norm | 62.057 | 3.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 11,010,048,000B  → 单次 **0.5005 ms** × 62 层 = **31.028 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 11,010,048,000B  → 单次 **0.5005 ms** × 62 层 = **31.028 ms** |
| * GEMM | 8.408 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 448000×256×3072 (float16)  → 单次 **0.1356 ms** × 62 层 = **8.408 ms** |
| * MoE Communication | 1339.716 | 75.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=448000·topk=8, H=3072, D+C=11,010,048,000+22,020,096,000B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **21.6083 ms** × 62 层 = **1339.716 ms** |
| * MoE Compute | 125.821 | 7.1% | `context_moe` (query_moe, compute): MoE tok=28672000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **2.0294 ms** × 62 层 = **125.821 ms** |
| **总计** | **1772.291** | **100%** | |

> 通信合计:1339.72 ms(75.6%)  — 计算合计:432.57 ms(24.4%)  — 通信/计算 = 3.10×

## ISL=64000, `h20_96gb` (SOL), BS=1, TTFT=10443.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2171.743 | 52.7% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **25.5059 ms** × 62 层 = **1581.366 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×8192×3072 (fp8)  → 单次 **5.4413 ms** × 62 层 = **337.358 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×3072×6144 (fp8)  → 单次 **4.0809 ms** × 62 层 = **253.019 ms** |
| Logits + Other | 0.048 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0480 ms** × 1 层 = **0.048 ms** |
| * Elementwise / Norm | 23.785 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 62 层 = **11.892 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 62 层 = **11.892 ms** |
| * GEMM | 21.085 | 0.5% | `context_router_gemm` (query_gemm, compute): GEMM 32000×256×3072 (float16)  → 单次 **0.3401 ms** × 62 层 = **21.085 ms** |
| * MoE Communication | 383.662 | 9.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=450,000,000,000B/s  → 单次 **6.1881 ms** × 62 层 = **383.662 ms** |
| * MoE Compute | 1518.111 | 36.9% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **24.4857 ms** × 62 层 = **1518.111 ms** |
| **总计** | **4118.433** | **100%** | |

> 通信合计:383.66 ms(9.3%)  — 计算合计:3734.77 ms(90.7%)  — 通信/计算 = 0.10×

## ISL=64000, `h20` (SOL), BS=1, TTFT=10443.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2171.743 | 52.7% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **25.5059 ms** × 62 层 = **1581.366 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×8192×3072 (fp8)  → 单次 **5.4413 ms** × 62 层 = **337.358 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×3072×6144 (fp8)  → 单次 **4.0809 ms** × 62 层 = **253.019 ms** |
| Logits + Other | 0.048 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0480 ms** × 1 层 = **0.048 ms** |
| * Elementwise / Norm | 23.785 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 62 层 = **11.892 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 62 层 = **11.892 ms** |
| * GEMM | 21.085 | 0.5% | `context_router_gemm` (query_gemm, compute): GEMM 32000×256×3072 (float16)  → 单次 **0.3401 ms** × 62 层 = **21.085 ms** |
| * MoE Communication | 383.662 | 9.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=450,000,000,000B/s  → 单次 **6.1881 ms** × 62 层 = **383.662 ms** |
| * MoE Compute | 1518.111 | 36.9% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **24.4857 ms** × 62 层 = **1518.111 ms** |
| **总计** | **4118.433** | **100%** | |

> 通信合计:383.66 ms(9.3%)  — 计算合计:3734.77 ms(90.7%)  — 通信/计算 = 0.10×

## ISL=64000, `b200_sxm` (SOL), BS=6, TTFT=4768.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 740.613 | 32.6% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **10.0663 ms** × 62 层 = **624.112 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 192000×8192×3072 (nvfp4)  → 单次 **1.0737 ms** × 62 层 = **66.572 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 192000×3072×6144 (nvfp4)  → 单次 **0.8053 ms** × 62 层 = **49.929 ms** |
| Logits + Other | 0.147 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.1475 ms** × 1 层 = **0.147 ms** |
| * Elementwise / Norm | 73.138 | 3.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 4,718,592,000B  → 单次 **0.5898 ms** × 62 层 = **36.569 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 4,718,592,000B  → 单次 **0.5898 ms** × 62 层 = **36.569 ms** |
| * GEMM | 9.916 | 0.4% | `context_router_gemm` (query_gemm, memory): GEMM 192000×256×3072 (float16)  → 单次 **0.1599 ms** × 62 层 = **9.916 ms** |
| * MoE Communication | 1148.506 | 50.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=192000·topk=8, H=3072, D+C=4,718,592,000+9,437,184,000B, intra on bw=900,000,000,000B/s  → 单次 **18.5243 ms** × 62 层 = **1148.506 ms** |
| * MoE Compute | 299.574 | 13.2% | `context_moe` (query_moe, compute): MoE tok=1536000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.8318 ms** × 62 层 = **299.574 ms** |
| **总计** | **2271.895** | **100%** | |

> 通信合计:1148.51 ms(50.6%)  — 计算合计:1123.39 ms(49.4%)  — 通信/计算 = 1.02×

## ISL=64000, `b300_sxm` (SOL), BS=6, TTFT=4637.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 703.999 | 32.9% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **10.0663 ms** × 62 层 = **624.112 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 192000×8192×3072 (nvfp4)  → 单次 **0.7363 ms** × 62 层 = **45.649 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 192000×3072×6144 (nvfp4)  → 单次 **0.5522 ms** × 62 层 = **34.237 ms** |
| Logits + Other | 0.147 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.1475 ms** × 1 层 = **0.147 ms** |
| * Elementwise / Norm | 73.138 | 3.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 4,718,592,000B  → 单次 **0.5898 ms** × 62 层 = **36.569 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 4,718,592,000B  → 单次 **0.5898 ms** × 62 层 = **36.569 ms** |
| * GEMM | 9.916 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 192000×256×3072 (float16)  → 单次 **0.1599 ms** × 62 层 = **9.916 ms** |
| * MoE Communication | 1148.506 | 53.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=192000·topk=8, H=3072, D+C=4,718,592,000+9,437,184,000B, intra on bw=900,000,000,000B/s  → 单次 **18.5243 ms** × 62 层 = **1148.506 ms** |
| * MoE Compute | 205.422 | 9.6% | `context_moe` (query_moe, compute): MoE tok=1536000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **3.3133 ms** × 62 层 = **205.422 ms** |
| **总计** | **2141.128** | **100%** | |

> 通信合计:1148.51 ms(53.6%)  — 计算合计:992.62 ms(46.4%)  — 通信/计算 = 1.16×

## ISL=64000, `gb300` (SOL), BS=6, TTFT=4289.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 631.602 | 30.9% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **9.0597 ms** × 62 层 = **561.701 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 192000×8192×3072 (nvfp4)  → 单次 **0.6442 ms** × 62 层 = **39.943 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 192000×3072×6144 (nvfp4)  → 单次 **0.4832 ms** × 62 层 = **29.957 ms** |
| Logits + Other | 0.147 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.1475 ms** × 1 层 = **0.147 ms** |
| * Elementwise / Norm | 73.138 | 3.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 4,718,592,000B  → 单次 **0.5898 ms** × 62 层 = **36.569 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 4,718,592,000B  → 单次 **0.5898 ms** × 62 层 = **36.569 ms** |
| * GEMM | 9.916 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 192000×256×3072 (float16)  → 单次 **0.1599 ms** × 62 层 = **9.916 ms** |
| * MoE Communication | 1148.506 | 56.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=192000·topk=8, H=3072, D+C=4,718,592,000+9,437,184,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **18.5243 ms** × 62 层 = **1148.506 ms** |
| * MoE Compute | 179.744 | 8.8% | `context_moe` (query_moe, compute): MoE tok=12288000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **2.8991 ms** × 62 层 = **179.744 ms** |
| **总计** | **2043.054** | **100%** | |

> 通信合计:1148.51 ms(56.2%)  — 计算合计:894.55 ms(43.8%)  — 通信/计算 = 1.28×

## ISL=64000, `h800_sxm` (SOL), BS=2, TTFT=4784.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 649.657 | 22.5% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **7.6299 ms** × 62 层 = **473.051 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (fp8)  → 单次 **1.6277 ms** × 62 层 = **100.918 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (fp8)  → 单次 **1.2208 ms** × 62 层 = **75.688 ms** |
| Logits + Other | 0.117 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1174 ms** × 1 层 = **0.117 ms** |
| * Elementwise / Norm | 58.219 | 2.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 62 层 = **29.110 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 62 层 = **29.110 ms** |
| * GEMM | 7.913 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 64000×256×3072 (float16)  → 单次 **0.1276 ms** × 62 层 = **7.913 ms** |
| * MoE Communication | 1722.138 | 59.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=200,000,000,000B/s  → 单次 **27.7764 ms** × 62 层 = **1722.138 ms** |
| * MoE Compute | 454.129 | 15.7% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **7.3247 ms** × 62 层 = **454.129 ms** |
| **总计** | **2892.175** | **100%** | |

> 通信合计:1722.14 ms(59.5%)  — 计算合计:1170.04 ms(40.5%)  — 通信/计算 = 1.47×

## ISL=64000, `ascend_950pr` (SOL), BS=1, TTFT=4779.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 694.325 | 28.5% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **9.4372 ms** × 62 层 = **585.106 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×8192×3072 (nvfp4)  → 单次 **1.0066 ms** × 62 层 = **62.411 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×3072×6144 (nvfp4)  → 单次 **0.7550 ms** × 62 层 = **46.808 ms** |
| Logits + Other | 0.123 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1229 ms** × 1 层 = **0.123 ms** |
| * Elementwise / Norm | 60.948 | 2.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4915 ms** × 62 层 = **30.474 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4915 ms** × 62 层 = **30.474 ms** |
| * GEMM | 8.314 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 32000×256×3072 (float16)  → 单次 **0.1341 ms** × 62 层 = **8.314 ms** |
| * MoE Communication | 1394.348 | 57.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=1.500e+11B/s  → 单次 **22.4895 ms** × 62 层 = **1394.348 ms** |
| * MoE Compute | 280.851 | 11.5% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=4  → 单次 **4.5298 ms** × 62 层 = **280.851 ms** |
| **总计** | **2438.910** | **100%** | |

> 通信合计:1394.35 ms(57.2%)  — 计算合计:1044.56 ms(42.8%)  — 通信/计算 = 1.33×

## ISL=64000, `h200_sxm` (SOL), BS=2, TTFT=3810.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 649.986 | 33.9% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **7.6337 ms** × 62 层 = **473.291 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (fp8)  → 单次 **1.6285 ms** × 62 层 = **100.969 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (fp8)  → 单次 **1.2214 ms** × 62 层 = **75.726 ms** |
| Logits + Other | 0.082 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0819 ms** × 1 层 = **0.082 ms** |
| * Elementwise / Norm | 40.632 | 2.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.3277 ms** × 62 层 = **20.316 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.3277 ms** × 62 层 = **20.316 ms** |
| * GEMM | 6.311 | 0.3% | `context_router_gemm` (query_gemm, compute): GEMM 64000×256×3072 (float16)  → 单次 **0.1018 ms** × 62 层 = **6.311 ms** |
| * MoE Communication | 766.084 | 40.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=450,000,000,000B/s  → 单次 **12.3562 ms** × 62 层 = **766.084 ms** |
| * MoE Compute | 454.359 | 23.7% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **7.3284 ms** × 62 层 = **454.359 ms** |
| **总计** | **1917.453** | **100%** | |

> 通信合计:766.08 ms(40.0%)  — 计算合计:1151.37 ms(60.0%)  — 通信/计算 = 0.67×

## ISL=64000, `l20` (SOL), BS=1, TTFT=13215.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1344.845 | 14.5% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **15.7945 ms** × 62 层 = **979.256 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×8192×3072 (fp8)  → 单次 **3.3695 ms** × 62 层 = **208.908 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×3072×6144 (fp8)  → 单次 **2.5271 ms** × 62 层 = **156.681 ms** |
| Logits + Other | 0.228 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.2276 ms** × 1 层 = **0.228 ms** |
| * Elementwise / Norm | 112.868 | 1.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.9102 ms** × 62 层 = **56.434 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.9102 ms** × 62 层 = **56.434 ms** |
| * GEMM | 15.397 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 32000×256×3072 (float16)  → 单次 **0.2483 ms** × 62 层 = **15.397 ms** |
| * MoE Communication | 6884.833 | 74.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=25,000,000,000B/s  → 单次 **111.0457 ms** × 62 层 = **6884.833 ms** |
| * MoE Compute | 940.086 | 10.1% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **15.1627 ms** × 62 层 = **940.086 ms** |
| **总计** | **9298.256** | **100%** | |

> 通信合计:6884.83 ms(74.0%)  — 计算合计:2413.42 ms(26.0%)  — 通信/计算 = 2.85×

## ISL=64000, `gb200` (SOL), BS=6, TTFT=4414.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 666.552 | 30.7% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **9.0597 ms** × 62 层 = **561.701 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 192000×8192×3072 (nvfp4)  → 单次 **0.9664 ms** × 62 层 = **59.915 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 192000×3072×6144 (nvfp4)  → 单次 **0.7248 ms** × 62 层 = **44.936 ms** |
| Logits + Other | 0.147 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.1475 ms** × 1 层 = **0.147 ms** |
| * Elementwise / Norm | 73.138 | 3.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 4,718,592,000B  → 单次 **0.5898 ms** × 62 层 = **36.569 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 4,718,592,000B  → 单次 **0.5898 ms** × 62 层 = **36.569 ms** |
| * GEMM | 9.916 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 192000×256×3072 (float16)  → 单次 **0.1599 ms** × 62 层 = **9.916 ms** |
| * MoE Communication | 1148.506 | 53.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=192000·topk=8, H=3072, D+C=4,718,592,000+9,437,184,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **18.5243 ms** × 62 层 = **1148.506 ms** |
| * MoE Compute | 269.617 | 12.4% | `context_moe` (query_moe, compute): MoE tok=12288000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **4.3487 ms** × 62 层 = **269.617 ms** |
| **总计** | **2167.876** | **100%** | |

> 通信合计:1148.51 ms(53.0%)  — 计算合计:1019.37 ms(47.0%)  — 通信/计算 = 1.13×

## ISL=64000, `h100_sxm` (SOL), BS=2, TTFT=3829.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 649.986 | 33.6% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **7.6337 ms** × 62 层 = **473.291 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (fp8)  → 单次 **1.6285 ms** × 62 层 = **100.969 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (fp8)  → 单次 **1.2214 ms** × 62 层 = **75.726 ms** |
| Logits + Other | 0.117 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1174 ms** × 1 层 = **0.117 ms** |
| * Elementwise / Norm | 58.219 | 3.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 62 层 = **29.110 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 62 层 = **29.110 ms** |
| * GEMM | 7.913 | 0.4% | `context_router_gemm` (query_gemm, memory): GEMM 64000×256×3072 (float16)  → 单次 **0.1276 ms** × 62 层 = **7.913 ms** |
| * MoE Communication | 766.084 | 39.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=450,000,000,000B/s  → 单次 **12.3562 ms** × 62 层 = **766.084 ms** |
| * MoE Compute | 454.359 | 23.5% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **7.3284 ms** × 62 层 = **454.359 ms** |
| **总计** | **1936.678** | **100%** | |

> 通信合计:766.08 ms(39.6%)  — 计算合计:1170.59 ms(60.4%)  — 通信/计算 = 0.65×

## ISL=64000, `rtx4090_48gb` (SOL), BS=1, TTFT=10742.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 972.520 | 12.3% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **11.4217 ms** × 62 层 = **708.146 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×8192×3072 (fp8)  → 单次 **2.4366 ms** × 62 层 = **151.071 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×3072×6144 (fp8)  → 单次 **1.8275 ms** × 62 层 = **113.303 ms** |
| Logits + Other | 0.195 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1950 ms** × 1 层 = **0.195 ms** |
| * Elementwise / Norm | 96.744 | 1.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.7802 ms** × 62 层 = **48.372 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.7802 ms** × 62 层 = **48.372 ms** |
| * GEMM | 13.197 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 32000×256×3072 (float16)  → 单次 **0.2129 ms** × 62 层 = **13.197 ms** |
| * MoE Communication | 6147.305 | 77.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=28,000,000,000B/s  → 单次 **99.1501 ms** × 62 层 = **6147.305 ms** |
| * MoE Compute | 679.820 | 8.6% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **10.9648 ms** × 62 层 = **679.820 ms** |
| **总计** | **7909.782** | **100%** | |

> 通信合计:6147.31 ms(77.7%)  — 计算合计:1762.48 ms(22.3%)  — 通信/计算 = 3.49×

## ISL=64000, `rtx_pro_6000` (SOL), BS=1, TTFT=6308.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 555.460 | 12.5% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **7.5498 ms** × 62 层 = **468.085 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×8192×3072 (nvfp4)  → 单次 **0.8053 ms** × 62 层 = **49.929 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×3072×6144 (nvfp4)  → 单次 **0.6040 ms** × 62 层 = **37.447 ms** |
| Logits + Other | 0.123 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1231 ms** × 1 层 = **0.123 ms** |
| * Elementwise / Norm | 61.063 | 1.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4924 ms** × 62 层 = **30.531 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4924 ms** × 62 层 = **30.531 ms** |
| * GEMM | 8.330 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 32000×256×3072 (float16)  → 单次 **0.1344 ms** × 62 层 = **8.330 ms** |
| * MoE Communication | 3586.445 | 80.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=48,000,000,000B/s  → 单次 **57.8459 ms** × 62 层 = **3586.445 ms** |
| * MoE Compute | 224.680 | 5.1% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **3.6239 ms** × 62 层 = **224.680 ms** |
| **总计** | **4436.102** | **100%** | |

> 通信合计:3586.44 ms(80.8%)  — 计算合计:849.66 ms(19.2%)  — 通信/计算 = 4.22×

## ISL=64000, `rtx4090` (SOL), BS=1, TTFT=10742.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 972.520 | 12.3% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **11.4217 ms** × 62 层 = **708.146 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×8192×3072 (fp8)  → 单次 **2.4366 ms** × 62 层 = **151.071 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×3072×6144 (fp8)  → 单次 **1.8275 ms** × 62 层 = **113.303 ms** |
| Logits + Other | 0.195 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1950 ms** × 1 层 = **0.195 ms** |
| * Elementwise / Norm | 96.744 | 1.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.7802 ms** × 62 层 = **48.372 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.7802 ms** × 62 层 = **48.372 ms** |
| * GEMM | 13.197 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 32000×256×3072 (float16)  → 单次 **0.2129 ms** × 62 层 = **13.197 ms** |
| * MoE Communication | 6147.305 | 77.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=28,000,000,000B/s  → 单次 **99.1501 ms** × 62 层 = **6147.305 ms** |
| * MoE Compute | 679.820 | 8.6% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **10.9648 ms** × 62 层 = **679.820 ms** |
| **总计** | **7909.782** | **100%** | |

> 通信合计:6147.31 ms(77.7%)  — 计算合计:1762.48 ms(22.3%)  — 通信/计算 = 3.49×

## ISL=64000, `mi355x` (SOL), BS=5, TTFT=4649.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 551.818 | 19.8% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **7.5002 ms** × 62 层 = **465.015 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 160000×8192×3072 (nvfp4)  → 单次 **0.8000 ms** × 62 层 = **49.602 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 160000×3072×6144 (nvfp4)  → 单次 **0.6000 ms** × 62 层 = **37.201 ms** |
| Logits + Other | 0.123 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 983,040,000B  → 单次 **0.1229 ms** × 1 层 = **0.123 ms** |
| * Elementwise / Norm | 60.948 | 2.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,932,160,000B  → 单次 **0.4915 ms** × 62 层 = **30.474 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,932,160,000B  → 单次 **0.4915 ms** × 62 层 = **30.474 ms** |
| * GEMM | 8.266 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 160000×256×3072 (float16)  → 单次 **0.1333 ms** × 62 层 = **8.266 ms** |
| * MoE Communication | 1945.112 | 69.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=160000·topk=8, H=3072, D+C=3,932,160,000+7,864,320,000B, intra on bw=5.375e+11B/s  → 单次 **31.3728 ms** × 62 层 = **1945.112 ms** |
| * MoE Compute | 223.207 | 8.0% | `context_moe` (query_moe, compute): MoE tok=1280000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **3.6001 ms** × 62 层 = **223.207 ms** |
| **总计** | **2789.474** | **100%** | |

> 通信合计:1945.11 ms(69.7%)  — 计算合计:844.36 ms(30.3%)  — 通信/计算 = 2.30×

## ISL=64000, `rtx_pro_5000` (SOL), BS=1, TTFT=8502.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1011.767 | 19.9% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **13.7518 ms** × 62 层 = **852.613 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×8192×3072 (nvfp4)  → 单次 **1.4669 ms** × 62 层 = **90.945 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×3072×6144 (nvfp4)  → 单次 **1.1001 ms** × 62 层 = **68.209 ms** |
| Logits + Other | 0.146 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1463 ms** × 1 层 = **0.146 ms** |
| * Elementwise / Norm | 72.558 | 1.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.5851 ms** × 62 层 = **36.279 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.5851 ms** × 62 层 = **36.279 ms** |
| * GEMM | 11.389 | 0.2% | `context_router_gemm` (query_gemm, compute): GEMM 32000×256×3072 (float16)  → 单次 **0.1837 ms** × 62 层 = **11.389 ms** |
| * MoE Communication | 3586.445 | 70.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=48,000,000,000B/s  → 单次 **57.8459 ms** × 62 层 = **3586.445 ms** |
| * MoE Compute | 409.254 | 8.0% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **6.6009 ms** × 62 层 = **409.254 ms** |
| **总计** | **5091.559** | **100%** | |

> 通信合计:3586.44 ms(70.4%)  — 计算合计:1505.11 ms(29.6%)  — 通信/计算 = 2.38×

## ISL=64000, `vera_rubin` (SOL), BS=14, TTFT=3457.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 423.398 | 21.6% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **6.0398 ms** × 62 层 = **374.467 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 448000×8192×3072 (nvfp4)  → 单次 **0.4510 ms** × 62 层 = **27.960 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 448000×3072×6144 (nvfp4)  → 单次 **0.3382 ms** × 62 层 = **20.970 ms** |
| Logits + Other | 0.125 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 2,752,512,000B  → 单次 **0.1251 ms** × 1 层 = **0.125 ms** |
| * Elementwise / Norm | 62.057 | 3.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 11,010,048,000B  → 单次 **0.5005 ms** × 62 层 = **31.028 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 11,010,048,000B  → 单次 **0.5005 ms** × 62 层 = **31.028 ms** |
| * GEMM | 8.408 | 0.4% | `context_router_gemm` (query_gemm, memory): GEMM 448000×256×3072 (float16)  → 单次 **0.1356 ms** × 62 层 = **8.408 ms** |
| * MoE Communication | 1339.716 | 68.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=448000·topk=8, H=3072, D+C=11,010,048,000+22,020,096,000B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **21.6083 ms** × 62 层 = **1339.716 ms** |
| * MoE Compute | 125.821 | 6.4% | `context_moe` (query_moe, compute): MoE tok=28672000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **2.0294 ms** × 62 层 = **125.821 ms** |
| **总计** | **1959.525** | **100%** | |

> 通信合计:1339.72 ms(68.4%)  — 计算合计:619.81 ms(31.6%)  — 通信/计算 = 2.16×

## ISL=64000, `rtx5090` (SOL), BS=1, TTFT=6813.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 662.716 | 14.5% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **9.0092 ms** × 62 层 = **558.573 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×8192×3072 (nvfp4)  → 单次 **0.9598 ms** × 62 层 = **59.510 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×3072×6144 (nvfp4)  → 单次 **0.7199 ms** × 62 层 = **44.633 ms** |
| Logits + Other | 0.109 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1092 ms** × 1 层 = **0.109 ms** |
| * Elementwise / Norm | 54.176 | 1.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4369 ms** × 62 层 = **27.088 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4369 ms** × 62 层 = **27.088 ms** |
| * GEMM | 7.448 | 0.2% | `context_router_gemm` (query_gemm, compute): GEMM 32000×256×3072 (float16)  → 单次 **0.1201 ms** × 62 层 = **7.448 ms** |
| * MoE Communication | 3586.445 | 78.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=48,000,000,000B/s  → 单次 **57.8459 ms** × 62 层 = **3586.445 ms** |
| * MoE Compute | 267.796 | 5.8% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.3193 ms** × 62 层 = **267.796 ms** |
| **总计** | **4578.690** | **100%** | |

> 通信合计:3586.44 ms(78.3%)  — 计算合计:992.24 ms(21.7%)  — 通信/计算 = 3.61×

## ISL=64000, `mi308x` (SOL), BS=1, TTFT=7803.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1583.339 | 49.6% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **18.5954 ms** × 62 层 = **1152.917 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×8192×3072 (fp8)  → 单次 **3.9670 ms** × 62 层 = **245.956 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×3072×6144 (fp8)  → 单次 **2.9753 ms** × 62 层 = **184.467 ms** |
| Logits + Other | 0.037 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0371 ms** × 1 层 = **0.037 ms** |
| * Elementwise / Norm | 18.400 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1484 ms** × 62 层 = **9.200 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1484 ms** × 62 层 = **9.200 ms** |
| * GEMM | 15.372 | 0.5% | `context_router_gemm` (query_gemm, compute): GEMM 32000×256×3072 (float16)  → 单次 **0.2479 ms** × 62 层 = **15.372 ms** |
| * MoE Communication | 467.682 | 14.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=4.480e+11B/s  → 单次 **7.5433 ms** × 62 层 = **467.682 ms** |
| * MoE Compute | 1106.800 | 34.7% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **17.8516 ms** × 62 层 = **1106.800 ms** |
| **总计** | **3191.631** | **100%** | |

> 通信合计:467.68 ms(14.7%)  — 计算合计:2723.95 ms(85.3%)  — 通信/计算 = 0.17×

## ISL=4000, `h20` (EMPIRICAL), BS=18, TTFT=4820.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1015.682 | 24.9% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 36000×8192×3072 (fp8)  → 单次 **7.6518 ms** × 62 层 = **474.410 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 36000×3072×6144 (fp8)  → 单次 **5.7388 ms** × 62 层 = **355.807 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷8.3e-05): mem-op 1,024B  → 单次 **2.9914 ms** × 62 层 = **185.465 ms** |
| Logits + Other | 0.070 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 221,184,000B  → 单次 **0.0704 ms** × 1 层 = **0.070 ms** |
| * Elementwise / Norm | 33.819 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 884,736,000B  → 单次 **0.2727 ms** × 62 层 = **16.910 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 884,736,000B  → 单次 **0.2727 ms** × 62 层 = **16.910 ms** |
| * GEMM | 29.651 | 0.7% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 36000×256×3072 (float16)  → 单次 **0.4782 ms** × 62 层 = **29.651 ms** |
| * MoE Communication | 862.929 | 21.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=36000·topk=8, H=3072, D+C=884,736,000+1,769,472,000B, intra on bw=450,000,000,000B/s  → 单次 **13.9182 ms** × 62 层 = **862.929 ms** |
| * MoE Compute | 2134.844 | 52.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=288000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **34.4330 ms** × 62 层 = **2134.844 ms** |
| **总计** | **4076.996** | **100%** | |

> 通信合计:862.93 ms(21.2%)  — 计算合计:3214.07 ms(78.8%)  — 通信/计算 = 0.27×

## ISL=4000, `b200_sxm` (EMPIRICAL), BS=64, TTFT=2167.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 140.574 | 7.1% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×8192×3072 (nvfp4)  → 单次 **0.8948 ms** × 62 层 = **55.477 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **0.7015 ms** × 62 层 = **43.490 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×3072×6144 (nvfp4)  → 单次 **0.6711 ms** × 62 层 = **41.607 ms** |
| Logits + Other | 0.126 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 1 层 = **0.126 ms** |
| * Elementwise / Norm | 61.320 | 3.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms** |
| * GEMM | 8.269 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 128000×256×3072 (float16)  → 单次 **0.1334 ms** × 62 层 = **8.269 ms** |
| * MoE Communication | 1532.167 | 76.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=128000·topk=8, H=3072, D+C=3,145,728,000+6,291,456,000B, intra on bw=900,000,000,000B/s  → 单次 **24.7124 ms** × 62 层 = **1532.167 ms** |
| * MoE Compute | 249.645 | 12.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1024000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.0265 ms** × 62 层 = **249.645 ms** |
| **总计** | **1992.102** | **100%** | |

> 通信合计:1532.17 ms(76.9%)  — 计算合计:459.93 ms(23.1%)  — 通信/计算 = 3.33×

## ISL=4000, `b300_sxm` (EMPIRICAL), BS=64, TTFT=2058.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 110.062 | 5.8% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **0.7015 ms** × 62 层 = **43.490 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×8192×3072 (nvfp4)  → 单次 **0.6136 ms** × 62 层 = **38.041 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×3072×6144 (nvfp4)  → 单次 **0.4602 ms** × 62 层 = **28.531 ms** |
| Logits + Other | 0.126 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 1 层 = **0.126 ms** |
| * Elementwise / Norm | 61.320 | 3.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms** |
| * GEMM | 8.269 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 128000×256×3072 (float16)  → 单次 **0.1334 ms** × 62 层 = **8.269 ms** |
| * MoE Communication | 1532.167 | 81.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=128000·topk=8, H=3072, D+C=3,145,728,000+6,291,456,000B, intra on bw=900,000,000,000B/s  → 单次 **24.7124 ms** × 62 层 = **1532.167 ms** |
| * MoE Compute | 171.185 | 9.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1024000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **2.7611 ms** × 62 层 = **171.185 ms** |
| **总计** | **1883.129** | **100%** | |

> 通信合计:1532.17 ms(81.4%)  — 计算合计:350.96 ms(18.6%)  — 通信/计算 = 4.37×

## ISL=4000, `rtx4090_48gb` (EMPIRICAL), BS=5, TTFT=4373.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 126.472 | 3.0% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 10000×8192×3072 (fp8)  → 单次 **0.9518 ms** × 62 层 = **59.012 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 10000×3072×6144 (fp8)  → 单次 **0.7139 ms** × 62 层 = **44.259 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00034): mem-op 1,024B  → 单次 **0.3742 ms** × 62 层 = **23.201 ms** |
| Logits + Other | 0.079 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 61,440,000B  → 单次 **0.0792 ms** × 1 层 = **0.079 ms** |
| * Elementwise / Norm | 38.162 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 245,760,000B  → 单次 **0.3078 ms** × 62 层 = **19.081 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 245,760,000B  → 单次 **0.3078 ms** × 62 层 = **19.081 ms** |
| * GEMM | 5.238 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10000×256×3072 (float16)  → 单次 **0.0845 ms** × 62 层 = **5.238 ms** |
| * MoE Communication | 3843.771 | 89.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=10000·topk=8, H=3072, D+C=245,760,000+491,520,000B, intra on bw=28,000,000,000B/s  → 单次 **61.9963 ms** × 62 层 = **3843.771 ms** |
| * MoE Compute | 265.555 | 6.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=80000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.2831 ms** × 62 层 = **265.555 ms** |
| **总计** | **4279.278** | **100%** | |

> 通信合计:3843.77 ms(89.8%)  — 计算合计:435.51 ms(10.2%)  — 通信/计算 = 8.83×

## ISL=4000, `h20_96gb` (EMPIRICAL), BS=18, TTFT=4820.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1015.682 | 24.9% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 36000×8192×3072 (fp8)  → 单次 **7.6518 ms** × 62 层 = **474.410 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 36000×3072×6144 (fp8)  → 单次 **5.7388 ms** × 62 层 = **355.807 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷8.3e-05): mem-op 1,024B  → 单次 **2.9914 ms** × 62 层 = **185.465 ms** |
| Logits + Other | 0.070 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 221,184,000B  → 单次 **0.0704 ms** × 1 层 = **0.070 ms** |
| * Elementwise / Norm | 33.819 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 884,736,000B  → 单次 **0.2727 ms** × 62 层 = **16.910 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 884,736,000B  → 单次 **0.2727 ms** × 62 层 = **16.910 ms** |
| * GEMM | 29.651 | 0.7% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 36000×256×3072 (float16)  → 单次 **0.4782 ms** × 62 层 = **29.651 ms** |
| * MoE Communication | 862.929 | 21.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=36000·topk=8, H=3072, D+C=884,736,000+1,769,472,000B, intra on bw=450,000,000,000B/s  → 单次 **13.9182 ms** × 62 层 = **862.929 ms** |
| * MoE Compute | 2134.844 | 52.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=288000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **34.4330 ms** × 62 层 = **2134.844 ms** |
| **总计** | **4076.996** | **100%** | |

> 通信合计:862.93 ms(21.2%)  — 计算合计:3214.07 ms(78.8%)  — 通信/计算 = 0.27×

## ISL=4000, `rtx_pro_5000` (EMPIRICAL), BS=9, TTFT=4747.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 162.012 | 3.6% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 18000×8192×3072 (nvfp4)  → 单次 **1.0314 ms** × 62 层 = **63.946 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00025): mem-op 1,024B  → 单次 **0.8082 ms** × 62 层 = **50.107 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 18000×3072×6144 (nvfp4)  → 单次 **0.7735 ms** × 62 层 = **47.959 ms** |
| Logits + Other | 0.106 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 110,592,000B  → 单次 **0.1059 ms** × 1 层 = **0.106 ms** |
| * Elementwise / Norm | 51.389 | 1.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 442,368,000B  → 单次 **0.4144 ms** × 62 层 = **25.695 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 442,368,000B  → 单次 **0.4144 ms** × 62 层 = **25.695 ms** |
| * GEMM | 8.008 | 0.2% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 18000×256×3072 (float16)  → 单次 **0.1292 ms** × 62 层 = **8.008 ms** |
| * MoE Communication | 4035.835 | 88.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=18000·topk=8, H=3072, D+C=442,368,000+884,736,000B, intra on bw=48,000,000,000B/s  → 单次 **65.0941 ms** × 62 层 = **4035.835 ms** |
| * MoE Compute | 287.757 | 6.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=144000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.6412 ms** × 62 层 = **287.757 ms** |
| **总计** | **4545.107** | **100%** | |

> 通信合计:4035.84 ms(88.8%)  — 计算合计:509.27 ms(11.2%)  — 通信/计算 = 7.92×

## ISL=4000, `rtx5090` (EMPIRICAL), BS=8, TTFT=4007.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 94.331 | 2.4% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×8192×3072 (nvfp4)  → 单次 **0.5999 ms** × 62 层 = **37.194 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00019): mem-op 1,024B  → 单次 **0.4716 ms** × 62 层 = **29.241 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×3072×6144 (nvfp4)  → 单次 **0.4499 ms** × 62 层 = **27.895 ms** |
| Logits + Other | 0.071 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 98,304,000B  → 单次 **0.0713 ms** × 1 层 = **0.071 ms** |
| * Elementwise / Norm | 34.232 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.2761 ms** × 62 层 = **17.116 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.2761 ms** × 62 层 = **17.116 ms** |
| * GEMM | 4.655 | 0.1% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×256×3072 (float16)  → 单次 **0.0751 ms** × 62 层 = **4.655 ms** |
| * MoE Communication | 3587.685 | 92.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=3072, D+C=393,216,000+786,432,000B, intra on bw=48,000,000,000B/s  → 单次 **57.8659 ms** × 62 层 = **3587.685 ms** |
| * MoE Compute | 167.372 | 4.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **2.6996 ms** × 62 层 = **167.372 ms** |
| **总计** | **3888.346** | **100%** | |

> 通信合计:3587.68 ms(92.3%)  — 计算合计:300.66 ms(7.7%)  — 通信/计算 = 11.93×

## ISL=4000, `h200_sxm` (EMPIRICAL), BS=60, TTFT=4924.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 506.718 | 11.1% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 120000×8192×3072 (fp8)  → 单次 **3.8169 ms** × 62 层 = **236.645 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 120000×3072×6144 (fp8)  → 单次 **2.8626 ms** × 62 层 = **177.484 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷7.1e-05): mem-op 1,024B  → 单次 **1.4934 ms** × 62 层 = **92.588 ms** |
| Logits + Other | 0.195 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 737,280,000B  → 单次 **0.1950 ms** × 1 层 = **0.195 ms** |
| * Elementwise / Norm | 95.604 | 2.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 2,949,120,000B  → 单次 **0.7710 ms** × 62 层 = **47.802 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 2,949,120,000B  → 单次 **0.7710 ms** × 62 层 = **47.802 ms** |
| * GEMM | 14.790 | 0.3% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 120000×256×3072 (float16)  → 单次 **0.2386 ms** × 62 层 = **14.790 ms** |
| * MoE Communication | 2870.644 | 63.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=120000·topk=8, H=3072, D+C=2,949,120,000+5,898,240,000B, intra on bw=450,000,000,000B/s  → 单次 **46.3007 ms** × 62 层 = **2870.644 ms** |
| * MoE Compute | 1064.904 | 23.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=960000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **17.1759 ms** × 62 层 = **1064.904 ms** |
| **总计** | **4552.854** | **100%** | |

> 通信合计:2870.64 ms(63.1%)  — 计算合计:1682.21 ms(36.9%)  — 通信/计算 = 1.71×

## ISL=4000, `gb200` (EMPIRICAL), BS=64, TTFT=2111.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 126.532 | 6.5% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×8192×3072 (nvfp4)  → 单次 **0.8053 ms** × 62 层 = **49.929 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **0.6315 ms** × 62 层 = **39.156 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×3072×6144 (nvfp4)  → 单次 **0.6040 ms** × 62 层 = **37.447 ms** |
| Logits + Other | 0.126 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 1 层 = **0.126 ms** |
| * Elementwise / Norm | 61.320 | 3.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms** |
| * GEMM | 8.269 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 128000×256×3072 (float16)  → 单次 **0.1334 ms** × 62 层 = **8.269 ms** |
| * MoE Communication | 1532.167 | 78.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=128000·topk=8, H=3072, D+C=3,145,728,000+6,291,456,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **24.7124 ms** × 62 层 = **1532.167 ms** |
| * MoE Compute | 224.680 | 11.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=8192000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **3.6239 ms** × 62 层 = **224.680 ms** |
| **总计** | **1953.094** | **100%** | |

> 通信合计:1532.17 ms(78.4%)  — 计算合计:420.93 ms(21.6%)  — 通信/计算 = 3.64×

## ISL=4000, `h100_sxm` (EMPIRICAL), BS=37, TTFT=3066.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 312.533 | 11.0% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 74000×8192×3072 (fp8)  → 单次 **2.3537 ms** × 62 层 = **145.931 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 74000×3072×6144 (fp8)  → 单次 **1.7653 ms** × 62 层 = **109.448 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **0.9218 ms** × 62 层 = **57.153 ms** |
| Logits + Other | 0.173 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 454,656,000B  → 单次 **0.1726 ms** × 1 层 = **0.173 ms** |
| * Elementwise / Norm | 84.517 | 3.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,818,624,000B  → 单次 **0.6816 ms** × 62 层 = **42.259 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,818,624,000B  → 单次 **0.6816 ms** × 62 层 = **42.259 ms** |
| * GEMM | 11.431 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 74000×256×3072 (float16)  → 单次 **0.1844 ms** × 62 层 = **11.431 ms** |
| * MoE Communication | 1771.181 | 62.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=74000·topk=8, H=3072, D+C=1,818,624,000+3,637,248,000B, intra on bw=450,000,000,000B/s  → 单次 **28.5674 ms** × 62 层 = **1771.181 ms** |
| * MoE Compute | 656.691 | 23.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=592000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **10.5918 ms** × 62 层 = **656.691 ms** |
| **总计** | **2836.526** | **100%** | |

> 通信合计:1771.18 ms(62.4%)  — 计算合计:1065.34 ms(37.6%)  — 通信/计算 = 1.66×

## ISL=4000, `h800_sxm` (EMPIRICAL), BS=35, TTFT=4992.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 295.498 | 6.2% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 70000×8192×3072 (fp8)  → 单次 **2.2254 ms** × 62 层 = **137.973 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 70000×3072×6144 (fp8)  → 单次 **1.6690 ms** × 62 层 = **103.480 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **0.8717 ms** × 62 层 = **54.045 ms** |
| Logits + Other | 0.163 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 430,080,000B  → 单次 **0.1635 ms** × 1 层 = **0.163 ms** |
| * Elementwise / Norm | 79.969 | 1.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,720,320,000B  → 单次 **0.6449 ms** × 62 层 = **39.984 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,720,320,000B  → 单次 **0.6449 ms** × 62 层 = **39.984 ms** |
| * GEMM | 10.815 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 70000×256×3072 (float16)  → 单次 **0.1744 ms** × 62 层 = **10.815 ms** |
| * MoE Communication | 3766.945 | 78.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=70000·topk=8, H=3072, D+C=1,720,320,000+3,440,640,000B, intra on bw=200,000,000,000B/s  → 单次 **60.7572 ms** × 62 层 = **3766.945 ms** |
| * MoE Compute | 620.880 | 13.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=560000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **10.0142 ms** × 62 层 = **620.880 ms** |
| **总计** | **4774.270** | **100%** | |

> 通信合计:3766.94 ms(78.9%)  — 计算合计:1007.33 ms(21.1%)  — 通信/计算 = 3.74×

## ISL=4000, `ascend_950pr` (EMPIRICAL), BS=21, TTFT=4816.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 259.332 | 5.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 42000×8192×3072 (nvfp4)  → 单次 **1.6515 ms** × 62 层 = **102.393 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00021): mem-op 1,024B  → 单次 **1.2926 ms** × 62 层 = **80.144 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 42000×3072×6144 (nvfp4)  → 单次 **1.2386 ms** × 62 层 = **76.795 ms** |
| Logits + Other | 0.205 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 258,048,000B  → 单次 **0.2046 ms** × 1 层 = **0.205 ms** |
| * Elementwise / Norm | 100.366 | 2.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,032,192,000B  → 单次 **0.8094 ms** × 62 层 = **50.183 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,032,192,000B  → 单次 **0.8094 ms** × 62 层 = **50.183 ms** |
| * GEMM | 13.617 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 42000×256×3072 (float16)  → 单次 **0.2196 ms** × 62 层 = **13.617 ms** |
| * MoE Communication | 3659.389 | 81.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=42000·topk=8, H=3072, D+C=1,032,192,000+2,064,384,000B, intra on bw=1.500e+11B/s  → 单次 **59.0224 ms** × 62 层 = **3659.389 ms** |
| * MoE Compute | 460.771 | 10.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=168000·topk=8, H=3072, I=1536, E=256/EP=4  → 单次 **7.4318 ms** × 62 层 = **460.771 ms** |
| **总计** | **4493.679** | **100%** | |

> 通信合计:3659.39 ms(81.4%)  — 计算合计:834.29 ms(18.6%)  — 通信/计算 = 4.39×

## ISL=4000, `l20` (EMPIRICAL), BS=4, TTFT=4022.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 139.897 | 3.6% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×8192×3072 (fp8)  → 单次 **1.0530 ms** × 62 层 = **65.284 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×3072×6144 (fp8)  → 单次 **0.7897 ms** × 62 层 = **48.963 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00039): mem-op 1,024B  → 单次 **0.4137 ms** × 62 层 = **25.651 ms** |
| Logits + Other | 0.074 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 49,152,000B  → 单次 **0.0741 ms** × 1 层 = **0.074 ms** |
| * Elementwise / Norm | 35.643 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2874 ms** × 62 层 = **17.822 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2874 ms** × 62 层 = **17.822 ms** |
| * GEMM | 4.917 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8000×256×3072 (float16)  → 单次 **0.0793 ms** × 62 层 = **4.917 ms** |
| * MoE Communication | 3444.277 | 87.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=8000·topk=8, H=3072, D+C=196,608,000+393,216,000B, intra on bw=25,000,000,000B/s  → 单次 **55.5528 ms** × 62 层 = **3444.277 ms** |
| * MoE Compute | 293.777 | 7.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.7383 ms** × 62 层 = **293.777 ms** |
| **总计** | **3918.585** | **100%** | |

> 通信合计:3444.28 ms(87.9%)  — 计算合计:474.31 ms(12.1%)  — 通信/计算 = 7.26×

## ISL=4000, `gb300` (EMPIRICAL), BS=64, TTFT=2007.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 97.406 | 5.3% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **0.6315 ms** × 62 层 = **39.156 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×8192×3072 (nvfp4)  → 单次 **0.5369 ms** × 62 层 = **33.286 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×3072×6144 (nvfp4)  → 单次 **0.4027 ms** × 62 层 = **24.964 ms** |
| Logits + Other | 0.126 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 1 层 = **0.126 ms** |
| * Elementwise / Norm | 61.320 | 3.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms** |
| * GEMM | 8.269 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 128000×256×3072 (float16)  → 单次 **0.1334 ms** × 62 层 = **8.269 ms** |
| * MoE Communication | 1532.167 | 82.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=128000·topk=8, H=3072, D+C=3,145,728,000+6,291,456,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **24.7124 ms** × 62 层 = **1532.167 ms** |
| * MoE Compute | 149.787 | 8.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=8192000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **2.4159 ms** × 62 层 = **149.787 ms** |
| **总计** | **1849.076** | **100%** | |

> 通信合计:1532.17 ms(82.9%)  — 计算合计:316.91 ms(17.1%)  — 通信/计算 = 4.83×

## ISL=4000, `rtx4090` (EMPIRICAL), BS=1, TTFT=879.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 25.414 | 3.0% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×8192×3072 (fp8)  → 单次 **0.1904 ms** × 62 层 = **11.802 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×3072×6144 (fp8)  → 单次 **0.1428 ms** × 62 层 = **8.852 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00034): mem-op 1,024B  → 单次 **0.0768 ms** × 62 层 = **4.760 ms** |
| Logits + Other | 0.018 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.67): mem-op 12,288,000B  → 单次 **0.0182 ms** × 1 层 = **0.018 ms** |
| * Elementwise / Norm | 7.930 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.76): mem-op 49,152,000B  → 单次 **0.0640 ms** × 62 层 = **3.965 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.76): mem-op 49,152,000B  → 单次 **0.0640 ms** × 62 层 = **3.965 ms** |
| * GEMM | 1.454 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2000×256×3072 (float16)  → 单次 **0.0235 ms** × 62 层 = **1.454 ms** |
| * MoE Communication | 770.738 | 89.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=2000·topk=8, H=3072, D+C=49,152,000+98,304,000B, intra on bw=28,000,000,000B/s  → 单次 **12.4313 ms** × 62 层 = **770.738 ms** |
| * MoE Compute | 53.111 | 6.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.8566 ms** × 62 层 = **53.111 ms** |
| **总计** | **858.666** | **100%** | |

> 通信合计:770.74 ms(89.8%)  — 计算合计:87.93 ms(10.2%)  — 通信/计算 = 8.77×

## ISL=4000, `mi308x` (EMPIRICAL), BS=22, TTFT=4813.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 905.069 | 21.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 44000×8192×3072 (fp8)  → 单次 **6.8183 ms** × 62 层 = **422.736 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 44000×3072×6144 (fp8)  → 单次 **5.1137 ms** × 62 层 = **317.052 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷6.4e-05): mem-op 1,024B  → 单次 **2.6658 ms** × 62 层 = **165.280 ms** |
| Logits + Other | 0.067 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 270,336,000B  → 单次 **0.0668 ms** × 1 层 = **0.067 ms** |
| * Elementwise / Norm | 31.996 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,081,344,000B  → 单次 **0.2580 ms** × 62 层 = **15.998 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,081,344,000B  → 单次 **0.2580 ms** × 62 层 = **15.998 ms** |
| * GEMM | 26.421 | 0.6% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 44000×256×3072 (float16)  → 单次 **0.4261 ms** × 62 层 = **26.421 ms** |
| * MoE Communication | 1285.197 | 31.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=44000·topk=8, H=3072, D+C=1,081,344,000+2,162,688,000B, intra on bw=4.480e+11B/s  → 单次 **20.7290 ms** × 62 层 = **1285.197 ms** |
| * MoE Compute | 1902.313 | 45.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=352000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **30.6825 ms** × 62 层 = **1902.313 ms** |
| **总计** | **4151.063** | **100%** | |

> 通信合计:1285.20 ms(31.0%)  — 计算合计:2865.87 ms(69.0%)  — 通信/计算 = 0.45×

## ISL=4000, `rtx_pro_6000` (EMPIRICAL), BS=10, TTFT=4937.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 98.886 | 2.1% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 20000×8192×3072 (nvfp4)  → 单次 **0.6291 ms** × 62 层 = **39.007 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00021): mem-op 1,024B  → 单次 **0.4939 ms** × 62 层 = **30.623 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 20000×3072×6144 (nvfp4)  → 单次 **0.4719 ms** × 62 层 = **29.255 ms** |
| Logits + Other | 0.099 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 122,880,000B  → 单次 **0.0992 ms** × 1 层 = **0.099 ms** |
| * Elementwise / Norm | 48.077 | 1.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 491,520,000B  → 单次 **0.3877 ms** × 62 层 = **24.039 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 491,520,000B  → 单次 **0.3877 ms** × 62 层 = **24.039 ms** |
| * GEMM | 6.536 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 20000×256×3072 (float16)  → 单次 **0.1054 ms** × 62 层 = **6.536 ms** |
| * MoE Communication | 4483.986 | 93.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=20000·topk=8, H=3072, D+C=491,520,000+983,040,000B, intra on bw=48,000,000,000B/s  → 单次 **72.3224 ms** × 62 层 = **4483.986 ms** |
| * MoE Compute | 175.532 | 3.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=160000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **2.8312 ms** × 62 层 = **175.532 ms** |
| **总计** | **4813.116** | **100%** | |

> 通信合计:4483.99 ms(93.2%)  — 计算合计:329.13 ms(6.8%)  — 通信/计算 = 13.62×

## ISL=4000, `vera_rubin` (EMPIRICAL), BS=64, TTFT=913.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 28.769 | 3.3% | `context_attention` (query_mem_op, memory, empirical ÷1.6e-05): mem-op 1,024B  → 单次 **0.1822 ms** × 62 层 = **11.294 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×8192×3072 (nvfp4)  → 单次 **0.1611 ms** × 62 层 = **9.986 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×3072×6144 (nvfp4)  → 单次 **0.1208 ms** × 62 层 = **7.489 ms** |
| Logits + Other | 0.048 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 786,432,000B  → 单次 **0.0477 ms** × 1 层 = **0.048 ms** |
| * Elementwise / Norm | 22.535 | 2.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 3,145,728,000B  → 单次 **0.1817 ms** × 62 层 = **11.268 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 3,145,728,000B  → 单次 **0.1817 ms** × 62 层 = **11.268 ms** |
| * GEMM | 3.317 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 128000×256×3072 (float16)  → 单次 **0.0535 ms** × 62 层 = **3.317 ms** |
| * MoE Communication | 767.324 | 88.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=128000·topk=8, H=3072, D+C=3,145,728,000+6,291,456,000B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **12.3762 ms** × 62 层 = **767.324 ms** |
| * MoE Compute | 44.936 | 5.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=8192000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.7248 ms** × 62 层 = **44.936 ms** |
| **总计** | **866.928** | **100%** | |

> 通信合计:767.32 ms(88.5%)  — 计算合计:99.60 ms(11.5%)  — 通信/计算 = 7.70×

## ISL=4000, `mi355x` (EMPIRICAL), BS=64, TTFT=3688.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 125.703 | 3.6% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×8192×3072 (nvfp4)  → 单次 **0.8000 ms** × 62 层 = **49.602 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **0.6274 ms** × 62 层 = **38.900 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×3072×6144 (nvfp4)  → 单次 **0.6000 ms** × 62 层 = **37.201 ms** |
| Logits + Other | 0.126 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 1 层 = **0.126 ms** |
| * Elementwise / Norm | 61.320 | 1.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms** |
| * GEMM | 8.269 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 128000×256×3072 (float16)  → 单次 **0.1334 ms** × 62 层 = **8.269 ms** |
| * MoE Communication | 3112.675 | 88.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=128000·topk=8, H=3072, D+C=3,145,728,000+6,291,456,000B, intra on bw=5.375e+11B/s  → 单次 **50.2044 ms** × 62 层 = **3112.675 ms** |
| * MoE Compute | 223.207 | 6.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1024000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **3.6001 ms** × 62 层 = **223.207 ms** |
| **总计** | **3531.300** | **100%** | |

> 通信合计:3112.67 ms(88.1%)  — 计算合计:418.63 ms(11.9%)  — 通信/计算 = 7.44×

## ISL=32000, `b300_sxm` (EMPIRICAL), BS=11, TTFT=4914.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 568.438 | 18.9% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **7.6920 ms** × 62 层 = **476.901 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 176000×8192×3072 (nvfp4)  → 单次 **0.8437 ms** × 62 层 = **52.307 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 176000×3072×6144 (nvfp4)  → 单次 **0.6327 ms** × 62 层 = **39.230 ms** |
| Logits + Other | 0.172 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,081,344,000B  → 单次 **0.1720 ms** × 1 层 = **0.172 ms** |
| * Elementwise / Norm | 84.176 | 2.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 4,325,376,000B  → 单次 **0.6788 ms** × 62 层 = **42.088 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 4,325,376,000B  → 单次 **0.6788 ms** × 62 层 = **42.088 ms** |
| * GEMM | 11.364 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 176000×256×3072 (float16)  → 单次 **0.1833 ms** × 62 层 = **11.364 ms** |
| * MoE Communication | 2105.800 | 70.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=176000·topk=8, H=3072, D+C=4,325,376,000+8,650,752,000B, intra on bw=900,000,000,000B/s  → 单次 **33.9645 ms** × 62 层 = **2105.800 ms** |
| * MoE Compute | 235.380 | 7.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1408000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **3.7964 ms** × 62 层 = **235.380 ms** |
| **总计** | **3005.329** | **100%** | |

> 通信合计:2105.80 ms(70.1%)  — 计算合计:899.53 ms(29.9%)  — 通信/计算 = 2.34×

## ISL=32000, `b200_sxm` (EMPIRICAL), BS=10, TTFT=4604.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 554.915 | 19.3% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **6.9929 ms** × 62 层 = **433.560 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 160000×8192×3072 (nvfp4)  → 单次 **1.1185 ms** × 62 层 = **69.346 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 160000×3072×6144 (nvfp4)  → 单次 **0.8389 ms** × 62 层 = **52.009 ms** |
| Logits + Other | 0.157 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 983,040,000B  → 单次 **0.1566 ms** × 1 层 = **0.157 ms** |
| * Elementwise / Norm | 76.558 | 2.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,932,160,000B  → 单次 **0.6174 ms** × 62 层 = **38.279 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,932,160,000B  → 单次 **0.6174 ms** × 62 层 = **38.279 ms** |
| * GEMM | 10.332 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 160000×256×3072 (float16)  → 单次 **0.1666 ms** × 62 层 = **10.332 ms** |
| * MoE Communication | 1914.589 | 66.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=160000·topk=8, H=3072, D+C=3,932,160,000+7,864,320,000B, intra on bw=900,000,000,000B/s  → 单次 **30.8805 ms** × 62 层 = **1914.589 ms** |
| * MoE Compute | 312.056 | 10.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1280000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **5.0332 ms** × 62 层 = **312.056 ms** |
| **总计** | **2868.607** | **100%** | |

> 通信合计:1914.59 ms(66.7%)  — 计算合计:954.02 ms(33.3%)  — 通信/计算 = 2.01×

## ISL=32000, `gb300` (EMPIRICAL), BS=11, TTFT=4635.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 509.321 | 17.5% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **6.9230 ms** × 62 层 = **429.226 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 176000×8192×3072 (nvfp4)  → 单次 **0.7382 ms** × 62 层 = **45.768 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 176000×3072×6144 (nvfp4)  → 单次 **0.5536 ms** × 62 层 = **34.326 ms** |
| Logits + Other | 0.172 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,081,344,000B  → 单次 **0.1720 ms** × 1 层 = **0.172 ms** |
| * Elementwise / Norm | 84.176 | 2.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 4,325,376,000B  → 单次 **0.6788 ms** × 62 层 = **42.088 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 4,325,376,000B  → 单次 **0.6788 ms** × 62 层 = **42.088 ms** |
| * GEMM | 11.364 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 176000×256×3072 (float16)  → 单次 **0.1833 ms** × 62 层 = **11.364 ms** |
| * MoE Communication | 2105.800 | 72.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=176000·topk=8, H=3072, D+C=4,325,376,000+8,650,752,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **33.9645 ms** × 62 层 = **2105.800 ms** |
| * MoE Compute | 205.957 | 7.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=11264000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **3.3219 ms** × 62 层 = **205.957 ms** |
| **总计** | **2916.790** | **100%** | |

> 通信合计:2105.80 ms(72.2%)  — 计算合计:810.99 ms(27.8%)  — 通信/计算 = 2.60×

## ISL=32000, `gb200` (EMPIRICAL), BS=11, TTFT=4778.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 549.368 | 18.0% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **6.9230 ms** × 62 层 = **429.226 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 176000×8192×3072 (nvfp4)  → 单次 **1.1073 ms** × 62 层 = **68.652 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 176000×3072×6144 (nvfp4)  → 单次 **0.8305 ms** × 62 层 = **51.489 ms** |
| Logits + Other | 0.172 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,081,344,000B  → 单次 **0.1720 ms** × 1 层 = **0.172 ms** |
| * Elementwise / Norm | 84.176 | 2.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 4,325,376,000B  → 单次 **0.6788 ms** × 62 层 = **42.088 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 4,325,376,000B  → 单次 **0.6788 ms** × 62 层 = **42.088 ms** |
| * GEMM | 11.364 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 176000×256×3072 (float16)  → 单次 **0.1833 ms** × 62 层 = **11.364 ms** |
| * MoE Communication | 2105.800 | 68.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=176000·topk=8, H=3072, D+C=4,325,376,000+8,650,752,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **33.9645 ms** × 62 层 = **2105.800 ms** |
| * MoE Compute | 308.936 | 10.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=11264000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **4.9828 ms** × 62 层 = **308.936 ms** |
| **总计** | **3059.815** | **100%** | |

> 通信合计:2105.80 ms(68.8%)  — 计算合计:954.02 ms(31.2%)  — 通信/计算 = 2.21×

## ISL=32000, `h20` (EMPIRICAL), BS=1, TTFT=5028.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1028.037 | 43.0% | `context_attention` (query_mem_op, memory, empirical ÷8.3e-05): mem-op 1,024B  → 单次 **10.6299 ms** × 62 层 = **659.051 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×8192×3072 (fp8)  → 单次 **3.4008 ms** × 62 层 = **210.849 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×3072×6144 (fp8)  → 单次 **2.5506 ms** × 62 层 = **158.137 ms** |
| Logits + Other | 0.033 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.73): mem-op 98,304,000B  → 单次 **0.0330 ms** × 1 层 = **0.033 ms** |
| * Elementwise / Norm | 15.237 | 0.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1229 ms** × 62 层 = **7.619 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1229 ms** × 62 层 = **7.619 ms** |
| * GEMM | 13.178 | 0.6% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×256×3072 (float16)  → 单次 **0.2125 ms** × 62 层 = **13.178 ms** |
| * MoE Communication | 384.902 | 16.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=3072, D+C=393,216,000+786,432,000B, intra on bw=450,000,000,000B/s  → 单次 **6.2081 ms** × 62 层 = **384.902 ms** |
| * MoE Compute | 948.820 | 39.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **15.3035 ms** × 62 层 = **948.820 ms** |
| **总计** | **2390.207** | **100%** | |

> 通信合计:384.90 ms(16.1%)  — 计算合计:2005.30 ms(83.9%)  — 通信/计算 = 0.19×

## ISL=32000, `mi308x` (EMPIRICAL), BS=1, TTFT=3855.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 749.545 | 38.8% | `context_attention` (query_mem_op, memory, empirical ÷6.4e-05): mem-op 1,024B  → 单次 **7.7505 ms** × 62 层 = **480.531 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×8192×3072 (fp8)  → 单次 **2.4794 ms** × 62 层 = **153.722 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×3072×6144 (fp8)  → 单次 **1.8595 ms** × 62 层 = **115.292 ms** |
| Logits + Other | 0.026 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.71): mem-op 98,304,000B  → 单次 **0.0262 ms** × 1 层 = **0.026 ms** |
| * Elementwise / Norm | 11.872 | 0.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 393,216,000B  → 单次 **0.0957 ms** × 62 层 = **5.936 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.77): mem-op 393,216,000B  → 单次 **0.0957 ms** × 62 层 = **5.936 ms** |
| * GEMM | 9.608 | 0.5% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×256×3072 (float16)  → 单次 **0.1550 ms** × 62 层 = **9.608 ms** |
| * MoE Communication | 468.922 | 24.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=3072, D+C=393,216,000+786,432,000B, intra on bw=4.480e+11B/s  → 单次 **7.5633 ms** × 62 层 = **468.922 ms** |
| * MoE Compute | 691.750 | 35.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **11.1573 ms** × 62 层 = **691.750 ms** |
| **总计** | **1931.723** | **100%** | |

> 通信合计:468.92 ms(24.3%)  — 计算合计:1462.80 ms(75.7%)  — 通信/计算 = 0.32×

## ISL=32000, `mi355x` (EMPIRICAL), BS=7, TTFT=4415.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 347.360 | 10.4% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **4.3775 ms** × 62 层 = **271.408 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 112000×8192×3072 (nvfp4)  → 单次 **0.7000 ms** × 62 层 = **43.401 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 112000×3072×6144 (nvfp4)  → 单次 **0.5250 ms** × 62 层 = **32.551 ms** |
| Logits + Other | 0.111 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 688,128,000B  → 单次 **0.1105 ms** × 1 层 = **0.111 ms** |
| * Elementwise / Norm | 53.702 | 1.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 2,752,512,000B  → 单次 **0.4331 ms** × 62 层 = **26.851 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 2,752,512,000B  → 单次 **0.4331 ms** × 62 层 = **26.851 ms** |
| * GEMM | 7.237 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 112000×256×3072 (float16)  → 单次 **0.1167 ms** × 62 层 = **7.237 ms** |
| * MoE Communication | 2723.901 | 81.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=112000·topk=8, H=3072, D+C=2,752,512,000+5,505,024,000B, intra on bw=5.375e+11B/s  → 单次 **43.9339 ms** × 62 层 = **2723.901 ms** |
| * MoE Compute | 195.306 | 5.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=896000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **3.1501 ms** × 62 层 = **195.306 ms** |
| **总计** | **3327.617** | **100%** | |

> 通信合计:2723.90 ms(81.9%)  — 计算合计:603.72 ms(18.1%)  — 通信/计算 = 4.51×

## ISL=32000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=2904.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 312.205 | 16.2% | `context_attention` (query_mem_op, memory, empirical ÷0.00021): mem-op 1,024B  → 单次 **3.9346 ms** × 62 层 = **243.943 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×8192×3072 (nvfp4)  → 单次 **0.6291 ms** × 62 层 = **39.007 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×3072×6144 (nvfp4)  → 单次 **0.4719 ms** × 62 层 = **29.255 ms** |
| Logits + Other | 0.080 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 98,304,000B  → 单次 **0.0798 ms** × 1 层 = **0.080 ms** |
| * Elementwise / Norm | 38.465 | 2.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3102 ms** × 62 层 = **19.232 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3102 ms** × 62 层 = **19.232 ms** |
| * GEMM | 5.235 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×256×3072 (float16)  → 单次 **0.0844 ms** × 62 层 = **5.235 ms** |
| * MoE Communication | 1395.588 | 72.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=3072, D+C=393,216,000+786,432,000B, intra on bw=1.500e+11B/s  → 单次 **22.5095 ms** × 62 层 = **1395.588 ms** |
| * MoE Compute | 175.532 | 9.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=3072, I=1536, E=256/EP=4  → 单次 **2.8312 ms** × 62 层 = **175.532 ms** |
| **总计** | **1927.104** | **100%** | |

> 通信合计:1395.59 ms(72.4%)  — 计算合计:531.52 ms(27.6%)  — 通信/计算 = 2.63×

## ISL=32000, `h800_sxm` (EMPIRICAL), BS=3, TTFT=4718.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 461.374 | 13.1% | `context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **4.7711 ms** × 62 层 = **295.806 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 48000×8192×3072 (fp8)  → 单次 **1.5260 ms** × 62 层 = **94.610 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 48000×3072×6144 (fp8)  → 单次 **1.1445 ms** × 62 层 = **70.958 ms** |
| Logits + Other | 0.113 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 294,912,000B  → 单次 **0.1130 ms** × 1 层 = **0.113 ms** |
| * Elementwise / Norm | 54.953 | 1.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.4432 ms** × 62 层 = **27.476 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.4432 ms** × 62 层 = **27.476 ms** |
| * GEMM | 7.428 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 48000×256×3072 (float16)  → 单次 **0.1198 ms** × 62 层 = **7.428 ms** |
| * MoE Communication | 2583.827 | 73.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=48000·topk=8, H=3072, D+C=1,179,648,000+2,359,296,000B, intra on bw=200,000,000,000B/s  → 单次 **41.6746 ms** × 62 层 = **2583.827 ms** |
| * MoE Compute | 425.746 | 12.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=384000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **6.8669 ms** × 62 层 = **425.746 ms** |
| **总计** | **3533.441** | **100%** | |

> 通信合计:2583.83 ms(73.1%)  — 计算合计:949.61 ms(26.9%)  — 通信/计算 = 2.72×

## ISL=32000, `l20` (EMPIRICAL), BS=1, TTFT=9825.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 636.666 | 7.8% | `context_attention` (query_mem_op, memory, empirical ÷0.00039): mem-op 1,024B  → 单次 **6.5834 ms** × 62 层 = **408.173 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×8192×3072 (fp8)  → 单次 **2.1059 ms** × 62 层 = **130.567 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×3072×6144 (fp8)  → 单次 **1.5794 ms** × 62 层 = **97.926 ms** |
| Logits + Other | 0.145 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 98,304,000B  → 单次 **0.1452 ms** × 1 层 = **0.145 ms** |
| * Elementwise / Norm | 70.914 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.5719 ms** × 62 层 = **35.457 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.5719 ms** × 62 层 = **35.457 ms** |
| * GEMM | 9.694 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×256×3072 (float16)  → 单次 **0.1563 ms** × 62 层 = **9.694 ms** |
| * MoE Communication | 6886.073 | 84.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=3072, D+C=393,216,000+786,432,000B, intra on bw=25,000,000,000B/s  → 单次 **111.0657 ms** × 62 层 = **6886.073 ms** |
| * MoE Compute | 587.554 | 7.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **9.4767 ms** × 62 层 = **587.554 ms** |
| **总计** | **8191.045** | **100%** | |

> 通信合计:6886.07 ms(84.1%)  — 计算合计:1304.97 ms(15.9%)  — 通信/计算 = 5.28×

## ISL=32000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=5028.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1028.037 | 43.0% | `context_attention` (query_mem_op, memory, empirical ÷8.3e-05): mem-op 1,024B  → 单次 **10.6299 ms** × 62 层 = **659.051 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×8192×3072 (fp8)  → 单次 **3.4008 ms** × 62 层 = **210.849 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×3072×6144 (fp8)  → 单次 **2.5506 ms** × 62 层 = **158.137 ms** |
| Logits + Other | 0.033 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.73): mem-op 98,304,000B  → 单次 **0.0330 ms** × 1 层 = **0.033 ms** |
| * Elementwise / Norm | 15.237 | 0.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1229 ms** × 62 层 = **7.619 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1229 ms** × 62 层 = **7.619 ms** |
| * GEMM | 13.178 | 0.6% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×256×3072 (float16)  → 单次 **0.2125 ms** × 62 层 = **13.178 ms** |
| * MoE Communication | 384.902 | 16.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=3072, D+C=393,216,000+786,432,000B, intra on bw=450,000,000,000B/s  → 单次 **6.2081 ms** × 62 层 = **384.902 ms** |
| * MoE Compute | 948.820 | 39.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **15.3035 ms** × 62 层 = **948.820 ms** |
| **总计** | **2390.207** | **100%** | |

> 通信合计:384.90 ms(16.1%)  — 计算合计:2005.30 ms(83.9%)  — 通信/计算 = 0.19×

## ISL=32000, `h100_sxm` (EMPIRICAL), BS=4, TTFT=4378.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 615.427 | 22.0% | `context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **6.3638 ms** × 62 层 = **394.558 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×8192×3072 (fp8)  → 单次 **2.0357 ms** × 62 层 = **126.211 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×3072×6144 (fp8)  → 单次 **1.5267 ms** × 62 层 = **94.658 ms** |
| Logits + Other | 0.150 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1497 ms** × 1 层 = **0.150 ms** |
| * Elementwise / Norm | 73.146 | 2.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5899 ms** × 62 层 = **36.573 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5899 ms** × 62 层 = **36.573 ms** |
| * GEMM | 9.891 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×256×3072 (float16)  → 单次 **0.1595 ms** × 62 层 = **9.891 ms** |
| * MoE Communication | 1532.167 | 54.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=450,000,000,000B/s  → 单次 **24.7124 ms** × 62 层 = **1532.167 ms** |
| * MoE Compute | 567.949 | 20.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **9.1605 ms** × 62 层 = **567.949 ms** |
| **总计** | **2798.730** | **100%** | |

> 通信合计:1532.17 ms(54.7%)  — 计算合计:1266.56 ms(45.3%)  — 通信/计算 = 1.21×

## ISL=32000, `h200_sxm` (EMPIRICAL), BS=4, TTFT=4354.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 615.427 | 22.2% | `context_attention` (query_mem_op, memory, empirical ÷7.1e-05): mem-op 1,024B  → 单次 **6.3638 ms** × 62 层 = **394.558 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×8192×3072 (fp8)  → 单次 **2.0357 ms** × 62 层 = **126.211 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×3072×6144 (fp8)  → 单次 **1.5267 ms** × 62 层 = **94.658 ms** |
| Logits + Other | 0.105 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1054 ms** × 1 层 = **0.105 ms** |
| * Elementwise / Norm | 51.162 | 1.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.4126 ms** × 62 层 = **25.581 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.4126 ms** × 62 层 = **25.581 ms** |
| * GEMM | 7.888 | 0.3% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×256×3072 (float16)  → 单次 **0.1272 ms** × 62 层 = **7.888 ms** |
| * MoE Communication | 1532.167 | 55.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=450,000,000,000B/s  → 单次 **24.7124 ms** × 62 层 = **1532.167 ms** |
| * MoE Compute | 567.949 | 20.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **9.1605 ms** × 62 层 = **567.949 ms** |
| **总计** | **2774.699** | **100%** | |

> 通信合计:1532.17 ms(55.2%)  — 计算合计:1242.53 ms(44.8%)  — 通信/计算 = 1.23×

## ISL=32000, `vera_rubin` (EMPIRICAL), BS=28, TTFT=4549.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 373.368 | 11.3% | `context_attention` (query_mem_op, memory, empirical ÷1.6e-05): mem-op 1,024B  → 单次 **5.0356 ms** × 62 层 = **312.205 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 448000×8192×3072 (nvfp4)  → 单次 **0.5637 ms** × 62 层 = **34.950 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 448000×3072×6144 (nvfp4)  → 单次 **0.4228 ms** × 62 层 = **26.213 ms** |
| Logits + Other | 0.159 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 2,752,512,000B  → 单次 **0.1594 ms** × 1 层 = **0.159 ms** |
| * Elementwise / Norm | 77.943 | 2.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 11,010,048,000B  → 单次 **0.6286 ms** × 62 层 = **38.971 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 11,010,048,000B  → 单次 **0.6286 ms** × 62 层 = **38.971 ms** |
| * GEMM | 10.510 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 448000×256×3072 (float16)  → 单次 **0.1695 ms** × 62 层 = **10.510 ms** |
| * MoE Communication | 2679.433 | 81.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=448000·topk=8, H=3072, D+C=11,010,048,000+22,020,096,000B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **43.2167 ms** × 62 层 = **2679.433 ms** |
| * MoE Compute | 157.276 | 4.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=28672000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **2.5367 ms** × 62 层 = **157.276 ms** |
| **总计** | **3298.689** | **100%** | |

> 通信合计:2679.43 ms(81.2%)  — 计算合计:619.26 ms(18.8%)  — 通信/计算 = 4.33×

## ISL=32000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=8285.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 460.444 | 6.5% | `context_attention` (query_mem_op, memory, empirical ÷0.00034): mem-op 1,024B  → 单次 **4.7615 ms** × 62 层 = **295.210 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×8192×3072 (fp8)  → 单次 **1.5229 ms** × 62 层 = **94.419 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×3072×6144 (fp8)  → 单次 **1.1422 ms** × 62 层 = **70.815 ms** |
| Logits + Other | 0.125 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 98,304,000B  → 单次 **0.1249 ms** × 1 层 = **0.125 ms** |
| * Elementwise / Norm | 60.837 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.4906 ms** × 62 层 = **30.418 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.4906 ms** × 62 层 = **30.418 ms** |
| * GEMM | 8.309 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×256×3072 (float16)  → 单次 **0.1340 ms** × 62 层 = **8.309 ms** |
| * MoE Communication | 6148.545 | 86.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=3072, D+C=393,216,000+786,432,000B, intra on bw=28,000,000,000B/s  → 单次 **99.1701 ms** × 62 层 = **6148.545 ms** |
| * MoE Compute | 424.887 | 6.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **6.8530 ms** × 62 层 = **424.887 ms** |
| **总计** | **7103.147** | **100%** | |

> 通信合计:6148.55 ms(86.6%)  — 计算合计:954.60 ms(13.4%)  — 通信/计算 = 6.44×

## ISL=32000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=4804.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 249.794 | 6.2% | `context_attention` (query_mem_op, memory, empirical ÷0.00021): mem-op 1,024B  → 单次 **3.1481 ms** × 62 层 = **195.184 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×8192×3072 (nvfp4)  → 单次 **0.5033 ms** × 62 层 = **31.206 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×3072×6144 (nvfp4)  → 单次 **0.3775 ms** × 62 层 = **23.404 ms** |
| Logits + Other | 0.080 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 98,304,000B  → 单次 **0.0799 ms** × 1 层 = **0.080 ms** |
| * Elementwise / Norm | 38.536 | 1.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3108 ms** × 62 层 = **19.268 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3108 ms** × 62 层 = **19.268 ms** |
| * GEMM | 5.244 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×256×3072 (float16)  → 单次 **0.0846 ms** × 62 层 = **5.244 ms** |
| * MoE Communication | 3587.685 | 89.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=3072, D+C=393,216,000+786,432,000B, intra on bw=48,000,000,000B/s  → 单次 **57.8659 ms** × 62 层 = **3587.685 ms** |
| * MoE Compute | 140.425 | 3.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **2.2649 ms** × 62 层 = **140.425 ms** |
| **总计** | **4021.765** | **100%** | |

> 通信合计:3587.68 ms(89.2%)  — 计算合计:434.08 ms(10.8%)  — 通信/计算 = 8.27×

## ISL=32000, `rtx4090` (EMPIRICAL), BS=1, TTFT=8285.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 460.444 | 6.5% | `context_attention` (query_mem_op, memory, empirical ÷0.00034): mem-op 1,024B  → 单次 **4.7615 ms** × 62 层 = **295.210 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×8192×3072 (fp8)  → 单次 **1.5229 ms** × 62 层 = **94.419 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×3072×6144 (fp8)  → 单次 **1.1422 ms** × 62 层 = **70.815 ms** |
| Logits + Other | 0.125 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 98,304,000B  → 单次 **0.1249 ms** × 1 层 = **0.125 ms** |
| * Elementwise / Norm | 60.837 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.4906 ms** × 62 层 = **30.418 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.4906 ms** × 62 层 = **30.418 ms** |
| * GEMM | 8.309 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×256×3072 (float16)  → 单次 **0.1340 ms** × 62 层 = **8.309 ms** |
| * MoE Communication | 6148.545 | 86.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=3072, D+C=393,216,000+786,432,000B, intra on bw=28,000,000,000B/s  → 单次 **99.1701 ms** × 62 层 = **6148.545 ms** |
| * MoE Compute | 424.887 | 6.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **6.8530 ms** × 62 层 = **424.887 ms** |
| **总计** | **7103.147** | **100%** | |

> 通信合计:6148.55 ms(86.6%)  — 计算合计:954.60 ms(13.4%)  — 通信/计算 = 6.44×

## ISL=32000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=5774.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 454.876 | 10.5% | `context_attention` (query_mem_op, memory, empirical ÷0.00025): mem-op 1,024B  → 单次 **5.7323 ms** × 62 层 = **355.404 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×8192×3072 (nvfp4)  → 单次 **0.9168 ms** × 62 层 = **56.841 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×3072×6144 (nvfp4)  → 单次 **0.6876 ms** × 62 层 = **42.631 ms** |
| Logits + Other | 0.094 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 98,304,000B  → 单次 **0.0944 ms** × 1 层 = **0.094 ms** |
| * Elementwise / Norm | 45.721 | 1.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3687 ms** × 62 层 = **22.860 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3687 ms** × 62 层 = **22.860 ms** |
| * GEMM | 7.118 | 0.2% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×256×3072 (float16)  → 单次 **0.1148 ms** × 62 层 = **7.118 ms** |
| * MoE Communication | 3587.685 | 82.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=3072, D+C=393,216,000+786,432,000B, intra on bw=48,000,000,000B/s  → 单次 **57.8659 ms** × 62 层 = **3587.685 ms** |
| * MoE Compute | 255.784 | 5.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.1255 ms** × 62 层 = **255.784 ms** |
| **总计** | **4351.277** | **100%** | |

> 通信合计:3587.68 ms(82.5%)  — 计算合计:763.59 ms(17.5%)  — 通信/计算 = 4.70×

## ISL=32000, `rtx5090` (EMPIRICAL), BS=1, TTFT=5025.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 297.977 | 7.3% | `context_attention` (query_mem_op, memory, empirical ÷0.00019): mem-op 1,024B  → 单次 **3.7563 ms** × 62 层 = **232.888 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×8192×3072 (nvfp4)  → 单次 **0.5999 ms** × 62 层 = **37.194 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×3072×6144 (nvfp4)  → 单次 **0.4499 ms** × 62 层 = **27.895 ms** |
| Logits + Other | 0.071 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 98,304,000B  → 单次 **0.0713 ms** × 1 层 = **0.071 ms** |
| * Elementwise / Norm | 34.232 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.2761 ms** × 62 层 = **17.116 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.2761 ms** × 62 层 = **17.116 ms** |
| * GEMM | 4.655 | 0.1% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×256×3072 (float16)  → 单次 **0.0751 ms** × 62 层 = **4.655 ms** |
| * MoE Communication | 3587.685 | 87.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=3072, D+C=393,216,000+786,432,000B, intra on bw=48,000,000,000B/s  → 单次 **57.8659 ms** × 62 层 = **3587.685 ms** |
| * MoE Compute | 167.372 | 4.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **2.6996 ms** × 62 层 = **167.372 ms** |
| **总计** | **4091.992** | **100%** | |

> 通信合计:3587.68 ms(87.7%)  — 计算合计:504.31 ms(12.3%)  — 通信/计算 = 7.11×

## ISL=64000, `h20` (EMPIRICAL), BS=1, TTFT=16640.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3373.730 | 55.4% | `context_attention` (query_mem_op, memory, empirical ÷8.3e-05): mem-op 1,024B  → 单次 **42.5122 ms** × 62 层 = **2635.759 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (fp8)  → 单次 **6.8016 ms** × 62 层 = **421.698 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (fp8)  → 单次 **5.1012 ms** × 62 层 = **316.273 ms** |
| Logits + Other | 0.063 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 196,608,000B  → 单次 **0.0629 ms** × 1 层 = **0.063 ms** |
| * Elementwise / Norm | 30.103 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2428 ms** × 62 层 = **15.051 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2428 ms** × 62 层 = **15.051 ms** |
| * GEMM | 26.356 | 0.4% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.4251 ms** × 62 层 = **26.356 ms** |
| * MoE Communication | 767.324 | 12.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=450,000,000,000B/s  → 单次 **12.3762 ms** × 62 层 = **767.324 ms** |
| * MoE Compute | 1897.639 | 31.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **30.6071 ms** × 62 层 = **1897.639 ms** |
| **总计** | **6095.214** | **100%** | |

> 通信合计:767.32 ms(12.6%)  — 计算合计:5327.89 ms(87.4%)  — 通信/计算 = 0.14×

## ISL=64000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=16640.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3373.730 | 55.4% | `context_attention` (query_mem_op, memory, empirical ÷8.3e-05): mem-op 1,024B  → 单次 **42.5122 ms** × 62 层 = **2635.759 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (fp8)  → 单次 **6.8016 ms** × 62 层 = **421.698 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (fp8)  → 单次 **5.1012 ms** × 62 层 = **316.273 ms** |
| Logits + Other | 0.063 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 196,608,000B  → 单次 **0.0629 ms** × 1 层 = **0.063 ms** |
| * Elementwise / Norm | 30.103 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2428 ms** × 62 层 = **15.051 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2428 ms** × 62 层 = **15.051 ms** |
| * GEMM | 26.356 | 0.4% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.4251 ms** × 62 层 = **26.356 ms** |
| * MoE Communication | 767.324 | 12.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=450,000,000,000B/s  → 单次 **12.3762 ms** × 62 层 = **767.324 ms** |
| * MoE Compute | 1897.639 | 31.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **30.6071 ms** × 62 层 = **1897.639 ms** |
| **总计** | **6095.214** | **100%** | |

> 通信合计:767.32 ms(12.6%)  — 计算合计:5327.89 ms(87.4%)  — 通信/计算 = 0.14×

## ISL=64000, `gb200` (EMPIRICAL), BS=3, TTFT=3779.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 533.765 | 28.0% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **7.5521 ms** × 62 层 = **468.233 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×8192×3072 (nvfp4)  → 单次 **0.6040 ms** × 62 层 = **37.447 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×3072×6144 (nvfp4)  → 单次 **0.4530 ms** × 62 层 = **28.085 ms** |
| Logits + Other | 0.095 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 589,824,000B  → 单次 **0.0952 ms** × 1 层 = **0.095 ms** |
| * Elementwise / Norm | 46.083 | 2.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 2,359,296,000B  → 单次 **0.3716 ms** × 62 层 = **23.042 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 2,359,296,000B  → 单次 **0.3716 ms** × 62 层 = **23.042 ms** |
| * GEMM | 6.205 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 96000×256×3072 (float16)  → 单次 **0.1001 ms** × 62 层 = **6.205 ms** |
| * MoE Communication | 1149.746 | 60.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=96000·topk=8, H=3072, D+C=2,359,296,000+4,718,592,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **18.5443 ms** × 62 层 = **1149.746 ms** |
| * MoE Compute | 168.510 | 8.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=6144000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **2.7179 ms** × 62 层 = **168.510 ms** |
| **总计** | **1904.405** | **100%** | |

> 通信合计:1149.75 ms(60.4%)  — 计算合计:754.66 ms(39.6%)  — 通信/计算 = 1.52×

## ISL=64000, `b300_sxm` (EMPIRICAL), BS=3, TTFT=3983.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 570.172 | 30.0% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **8.3910 ms** × 62 层 = **520.243 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×8192×3072 (nvfp4)  → 单次 **0.4602 ms** × 62 层 = **28.531 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×3072×6144 (nvfp4)  → 单次 **0.3451 ms** × 62 层 = **21.398 ms** |
| Logits + Other | 0.095 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 589,824,000B  → 单次 **0.0952 ms** × 1 层 = **0.095 ms** |
| * Elementwise / Norm | 46.083 | 2.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 2,359,296,000B  → 单次 **0.3716 ms** × 62 层 = **23.042 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 2,359,296,000B  → 单次 **0.3716 ms** × 62 层 = **23.042 ms** |
| * GEMM | 6.205 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 96000×256×3072 (float16)  → 单次 **0.1001 ms** × 62 层 = **6.205 ms** |
| * MoE Communication | 1149.746 | 60.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=96000·topk=8, H=3072, D+C=2,359,296,000+4,718,592,000B, intra on bw=900,000,000,000B/s  → 单次 **18.5443 ms** × 62 层 = **1149.746 ms** |
| * MoE Compute | 128.389 | 6.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=768000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **2.0708 ms** × 62 层 = **128.389 ms** |
| **总计** | **1900.690** | **100%** | |

> 通信合计:1149.75 ms(60.5%)  — 计算合计:750.94 ms(39.5%)  — 通信/计算 = 1.53×

## ISL=64000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=4132.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 504.737 | 19.8% | `context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **6.3606 ms** × 62 层 = **394.358 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (fp8)  → 单次 **1.0173 ms** × 62 层 = **63.074 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (fp8)  → 单次 **0.7630 ms** × 62 层 = **47.305 ms** |
| Logits + Other | 0.076 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 196,608,000B  → 单次 **0.0764 ms** × 1 层 = **0.076 ms** |
| * Elementwise / Norm | 36.759 | 1.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2964 ms** × 62 层 = **18.380 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2964 ms** × 62 层 = **18.380 ms** |
| * GEMM | 4.964 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.0801 ms** × 62 层 = **4.964 ms** |
| * MoE Communication | 1723.378 | 67.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=200,000,000,000B/s  → 单次 **27.7964 ms** × 62 层 = **1723.378 ms** |
| * MoE Compute | 283.831 | 11.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.5779 ms** × 62 层 = **283.831 ms** |
| **总计** | **2553.745** | **100%** | |

> 通信合计:1723.38 ms(67.5%)  — 计算合计:830.37 ms(32.5%)  — 通信/计算 = 2.08×

## ISL=64000, `gb300` (EMPIRICAL), BS=4, TTFT=4932.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 682.512 | 28.0% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **10.0687 ms** × 62 层 = **624.261 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×8192×3072 (nvfp4)  → 单次 **0.5369 ms** × 62 层 = **33.286 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×3072×6144 (nvfp4)  → 单次 **0.4027 ms** × 62 层 = **24.964 ms** |
| Logits + Other | 0.126 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 1 层 = **0.126 ms** |
| * Elementwise / Norm | 61.320 | 2.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms** |
| * GEMM | 8.269 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 128000×256×3072 (float16)  → 单次 **0.1334 ms** × 62 层 = **8.269 ms** |
| * MoE Communication | 1532.167 | 62.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=128000·topk=8, H=3072, D+C=3,145,728,000+6,291,456,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **24.7124 ms** × 62 层 = **1532.167 ms** |
| * MoE Compute | 149.787 | 6.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=8192000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **2.4159 ms** × 62 层 = **149.787 ms** |
| **总计** | **2434.181** | **100%** | |

> 通信合计:1532.17 ms(62.9%)  — 计算合计:902.01 ms(37.1%)  — 通信/计算 = 1.70×

## ISL=64000, `b200_sxm` (EMPIRICAL), BS=3, TTFT=4065.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 593.056 | 29.9% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **8.3910 ms** × 62 层 = **520.243 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×8192×3072 (nvfp4)  → 单次 **0.6711 ms** × 62 层 = **41.607 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×3072×6144 (nvfp4)  → 单次 **0.5033 ms** × 62 层 = **31.206 ms** |
| Logits + Other | 0.095 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 589,824,000B  → 单次 **0.0952 ms** × 1 层 = **0.095 ms** |
| * Elementwise / Norm | 46.083 | 2.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 2,359,296,000B  → 单次 **0.3716 ms** × 62 层 = **23.042 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 2,359,296,000B  → 单次 **0.3716 ms** × 62 层 = **23.042 ms** |
| * GEMM | 6.205 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 96000×256×3072 (float16)  → 单次 **0.1001 ms** × 62 层 = **6.205 ms** |
| * MoE Communication | 1149.746 | 58.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=96000·topk=8, H=3072, D+C=2,359,296,000+4,718,592,000B, intra on bw=900,000,000,000B/s  → 单次 **18.5443 ms** × 62 层 = **1149.746 ms** |
| * MoE Compute | 187.234 | 9.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=768000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **3.0199 ms** × 62 层 = **187.234 ms** |
| **总计** | **1982.419** | **100%** | |

> 通信合计:1149.75 ms(58.0%)  — 计算合计:832.67 ms(42.0%)  — 通信/计算 = 1.38×

## ISL=64000, `h200_sxm` (EMPIRICAL), BS=1, TTFT=3166.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 504.992 | 31.8% | `context_attention` (query_mem_op, memory, empirical ÷7.1e-05): mem-op 1,024B  → 单次 **6.3638 ms** × 62 层 = **394.558 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (fp8)  → 单次 **1.0178 ms** × 62 层 = **63.105 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (fp8)  → 单次 **0.7634 ms** × 62 层 = **47.329 ms** |
| Logits + Other | 0.054 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 196,608,000B  → 单次 **0.0542 ms** × 1 层 = **0.054 ms** |
| * Elementwise / Norm | 25.767 | 1.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2078 ms** × 62 层 = **12.884 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2078 ms** × 62 层 = **12.884 ms** |
| * GEMM | 3.944 | 0.2% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.0636 ms** × 62 层 = **3.944 ms** |
| * MoE Communication | 767.324 | 48.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=450,000,000,000B/s  → 单次 **12.3762 ms** × 62 层 = **767.324 ms** |
| * MoE Compute | 283.974 | 17.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.5802 ms** × 62 层 = **283.974 ms** |
| **总计** | **1586.056** | **100%** | |

> 通信合计:767.32 ms(48.4%)  — 计算合计:818.73 ms(51.6%)  — 通信/计算 = 0.94×

## ISL=64000, `mi355x` (EMPIRICAL), BS=3, TTFT=4947.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 530.266 | 17.2% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **7.5026 ms** × 62 层 = **465.164 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×8192×3072 (nvfp4)  → 单次 **0.6000 ms** × 62 层 = **37.201 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×3072×6144 (nvfp4)  → 单次 **0.4500 ms** × 62 层 = **27.901 ms** |
| Logits + Other | 0.095 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 589,824,000B  → 单次 **0.0952 ms** × 1 层 = **0.095 ms** |
| * Elementwise / Norm | 46.083 | 1.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 2,359,296,000B  → 单次 **0.3716 ms** × 62 层 = **23.042 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 2,359,296,000B  → 单次 **0.3716 ms** × 62 层 = **23.042 ms** |
| * GEMM | 6.205 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 96000×256×3072 (float16)  → 单次 **0.1001 ms** × 62 层 = **6.205 ms** |
| * MoE Communication | 2335.126 | 75.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=96000·topk=8, H=3072, D+C=2,359,296,000+4,718,592,000B, intra on bw=5.375e+11B/s  → 单次 **37.6633 ms** × 62 层 = **2335.126 ms** |
| * MoE Compute | 167.405 | 5.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=768000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **2.7001 ms** × 62 层 = **167.405 ms** |
| **总计** | **3085.182** | **100%** | |

> 通信合计:2335.13 ms(75.7%)  — 计算合计:750.06 ms(24.3%)  — 通信/计算 = 3.11×

## ISL=64000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=11553.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 889.509 | 10.6% | `context_attention` (query_mem_op, memory, empirical ÷0.00021): mem-op 1,024B  → 单次 **12.5853 ms** × 62 层 = **780.290 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (nvfp4)  → 单次 **1.0066 ms** × 62 层 = **62.411 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (nvfp4)  → 单次 **0.7550 ms** × 62 层 = **46.808 ms** |
| Logits + Other | 0.157 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1569 ms** × 1 层 = **0.157 ms** |
| * Elementwise / Norm | 76.701 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.6186 ms** × 62 层 = **38.350 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.6186 ms** × 62 层 = **38.350 ms** |
| * GEMM | 10.413 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.1679 ms** × 62 层 = **10.413 ms** |
| * MoE Communication | 7172.889 | 85.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=48,000,000,000B/s  → 单次 **115.6918 ms** × 62 层 = **7172.889 ms** |
| * MoE Compute | 280.851 | 3.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.5298 ms** × 62 层 = **280.851 ms** |
| **总计** | **8430.519** | **100%** | |

> 通信合计:7172.89 ms(85.1%)  — 计算合计:1257.63 ms(14.9%)  — 通信/计算 = 5.70×

## ISL=64000, `mi308x` (EMPIRICAL), BS=1, TTFT=12509.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2459.705 | 51.0% | `context_attention` (query_mem_op, memory, empirical ÷6.4e-05): mem-op 1,024B  → 单次 **30.9948 ms** × 62 层 = **1921.677 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (fp8)  → 单次 **4.9588 ms** × 62 层 = **307.445 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (fp8)  → 单次 **3.7191 ms** × 62 层 = **230.583 ms** |
| Logits + Other | 0.049 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 196,608,000B  → 单次 **0.0494 ms** × 1 层 = **0.049 ms** |
| * Elementwise / Norm | 23.371 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.1885 ms** × 62 层 = **11.686 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.1885 ms** × 62 层 = **11.686 ms** |
| * GEMM | 19.215 | 0.4% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.3099 ms** × 62 层 = **19.215 ms** |
| * MoE Communication | 935.365 | 19.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=4.480e+11B/s  → 单次 **15.0865 ms** × 62 层 = **935.365 ms** |
| * MoE Compute | 1383.500 | 28.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **22.3145 ms** × 62 层 = **1383.500 ms** |
| **总计** | **4821.207** | **100%** | |

> 通信合计:935.36 ms(19.4%)  — 计算合计:3885.84 ms(80.6%)  — 通信/计算 = 0.24×

## ISL=64000, `l20` (EMPIRICAL), BS=1, TTFT=23725.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2089.229 | 12.2% | `context_attention` (query_mem_op, memory, empirical ÷0.00039): mem-op 1,024B  → 单次 **26.3265 ms** × 62 层 = **1632.243 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (fp8)  → 单次 **4.2119 ms** × 62 层 = **261.135 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (fp8)  → 单次 **3.1589 ms** × 62 层 = **195.851 ms** |
| Logits + Other | 0.287 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2874 ms** × 1 层 = **0.287 ms** |
| * Elementwise / Norm | 141.456 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **1.1408 ms** × 62 层 = **70.728 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **1.1408 ms** × 62 层 = **70.728 ms** |
| * GEMM | 19.246 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.3104 ms** × 62 层 = **19.246 ms** |
| * MoE Communication | 13769.666 | 80.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=25,000,000,000B/s  → 单次 **222.0914 ms** × 62 层 = **13769.666 ms** |
| * MoE Compute | 1175.107 | 6.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **18.9533 ms** × 62 层 = **1175.107 ms** |
| **总计** | **17194.992** | **100%** | |

> 通信合计:13769.67 ms(80.1%)  — 计算合计:3425.33 ms(19.9%)  — 通信/计算 = 4.02×

## ISL=64000, `rtx4090` (EMPIRICAL), BS=1, TTFT=19516.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1510.860 | 10.2% | `context_attention` (query_mem_op, memory, empirical ÷0.00034): mem-op 1,024B  → 单次 **19.0386 ms** × 62 层 = **1180.392 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (fp8)  → 单次 **3.0458 ms** × 62 层 = **188.839 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (fp8)  → 单次 **2.2843 ms** × 62 层 = **141.629 ms** |
| Logits + Other | 0.247 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2468 ms** × 1 层 = **0.247 ms** |
| * Elementwise / Norm | 121.302 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.9782 ms** × 62 层 = **60.651 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.9782 ms** × 62 层 = **60.651 ms** |
| * GEMM | 16.497 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.2661 ms** × 62 层 = **16.497 ms** |
| * MoE Communication | 12294.610 | 83.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=28,000,000,000B/s  → 单次 **198.3002 ms** × 62 层 = **12294.610 ms** |
| * MoE Compute | 849.775 | 5.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **13.7060 ms** × 62 层 = **849.775 ms** |
| **总计** | **14793.291** | **100%** | |

> 通信合计:12294.61 ms(83.1%)  — 计算合计:2498.68 ms(16.9%)  — 通信/计算 = 4.92×

## ISL=64000, `rtx5090` (EMPIRICAL), BS=1, TTFT=12372.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1061.283 | 12.3% | `context_attention` (query_mem_op, memory, empirical ÷0.00019): mem-op 1,024B  → 单次 **15.0178 ms** × 62 层 = **931.104 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (nvfp4)  → 单次 **1.1998 ms** × 62 层 = **74.388 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (nvfp4)  → 单次 **0.8999 ms** × 62 层 = **55.791 ms** |
| Logits + Other | 0.140 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1395 ms** × 1 层 = **0.140 ms** |
| * Elementwise / Norm | 68.093 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.5491 ms** × 62 层 = **34.046 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.5491 ms** × 62 层 = **34.046 ms** |
| * GEMM | 9.310 | 0.1% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.1502 ms** × 62 层 = **9.310 ms** |
| * MoE Communication | 7172.889 | 83.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=48,000,000,000B/s  → 单次 **115.6918 ms** × 62 层 = **7172.889 ms** |
| * MoE Compute | 334.744 | 3.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **5.3991 ms** × 62 层 = **334.744 ms** |
| **总计** | **8646.458** | **100%** | |

> 通信合计:7172.89 ms(83.0%)  — 计算合计:1473.57 ms(17.0%)  — 通信/计算 = 4.87×

## ISL=64000, `vera_rubin` (EMPIRICAL), BS=11, TTFT=4801.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 538.580 | 19.0% | `context_attention` (query_mem_op, memory, empirical ÷1.6e-05): mem-op 1,024B  → 单次 **7.9117 ms** × 62 层 = **490.523 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 352000×8192×3072 (nvfp4)  → 单次 **0.4429 ms** × 62 层 = **27.461 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 352000×3072×6144 (nvfp4)  → 单次 **0.3322 ms** × 62 层 = **20.596 ms** |
| Logits + Other | 0.126 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 2,162,688,000B  → 单次 **0.1259 ms** × 1 层 = **0.126 ms** |
| * Elementwise / Norm | 61.320 | 2.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 8,650,752,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 8,650,752,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms** |
| * GEMM | 8.259 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 352000×256×3072 (float16)  → 单次 **0.1332 ms** × 62 层 = **8.259 ms** |
| * MoE Communication | 2105.800 | 74.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=352000·topk=8, H=3072, D+C=8,650,752,000+17,301,504,000B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **33.9645 ms** × 62 层 = **2105.800 ms** |
| * MoE Compute | 123.574 | 4.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=22528000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **1.9931 ms** × 62 层 = **123.574 ms** |
| **总计** | **2837.659** | **100%** | |

> 通信合计:2105.80 ms(74.2%)  — 计算合计:731.86 ms(25.8%)  — 通信/计算 = 2.88×

## ISL=64000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=3178.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 504.992 | 31.6% | `context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **6.3638 ms** × 62 层 = **394.558 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (fp8)  → 单次 **1.0178 ms** × 62 层 = **63.105 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (fp8)  → 单次 **0.7634 ms** × 62 层 = **47.329 ms** |
| Logits + Other | 0.076 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 196,608,000B  → 单次 **0.0764 ms** × 1 层 = **0.076 ms** |
| * Elementwise / Norm | 36.759 | 2.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2964 ms** × 62 层 = **18.380 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2964 ms** × 62 层 = **18.380 ms** |
| * GEMM | 4.964 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.0801 ms** × 62 层 = **4.964 ms** |
| * MoE Communication | 767.324 | 48.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=450,000,000,000B/s  → 单次 **12.3762 ms** × 62 层 = **767.324 ms** |
| * MoE Compute | 283.974 | 17.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.5802 ms** × 62 层 = **283.974 ms** |
| **总计** | **1598.089** | **100%** | |

> 通信合计:767.32 ms(48.0%)  — 计算合计:830.77 ms(52.0%)  — 通信/计算 = 0.92×

## ISL=64000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=8241.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1111.849 | 25.6% | `context_attention` (query_mem_op, memory, empirical ÷0.00021): mem-op 1,024B  → 单次 **15.7310 ms** × 62 层 = **975.325 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (nvfp4)  → 单次 **1.2583 ms** × 62 层 = **78.014 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (nvfp4)  → 单次 **0.9437 ms** × 62 层 = **58.511 ms** |
| Logits + Other | 0.157 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1566 ms** × 1 层 = **0.157 ms** |
| * Elementwise / Norm | 76.558 | 1.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.6174 ms** × 62 层 = **38.279 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.6174 ms** × 62 层 = **38.279 ms** |
| * GEMM | 10.393 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.1676 ms** × 62 层 = **10.393 ms** |
| * MoE Communication | 2788.696 | 64.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=1.500e+11B/s  → 单次 **44.9790 ms** × 62 层 = **2788.696 ms** |
| * MoE Compute | 351.063 | 8.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=4  → 单次 **5.6623 ms** × 62 层 = **351.063 ms** |
| **总计** | **4338.716** | **100%** | |

> 通信合计:2788.70 ms(64.3%)  — 计算合计:1550.02 ms(35.7%)  — 通信/计算 = 1.80×

## ISL=64000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=19516.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1510.860 | 10.2% | `context_attention` (query_mem_op, memory, empirical ÷0.00034): mem-op 1,024B  → 单次 **19.0386 ms** × 62 层 = **1180.392 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (fp8)  → 单次 **3.0458 ms** × 62 层 = **188.839 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (fp8)  → 单次 **2.2843 ms** × 62 层 = **141.629 ms** |
| Logits + Other | 0.247 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2468 ms** × 1 层 = **0.247 ms** |
| * Elementwise / Norm | 121.302 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.9782 ms** × 62 层 = **60.651 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.9782 ms** × 62 层 = **60.651 ms** |
| * GEMM | 16.497 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.2661 ms** × 62 层 = **16.497 ms** |
| * MoE Communication | 12294.610 | 83.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=28,000,000,000B/s  → 单次 **198.3002 ms** × 62 层 = **12294.610 ms** |
| * MoE Compute | 849.775 | 5.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **13.7060 ms** × 62 层 = **849.775 ms** |
| **总计** | **14793.291** | **100%** | |

> 通信合计:12294.61 ms(83.1%)  — 计算合计:2498.68 ms(16.9%)  — 通信/计算 = 4.92×

## ISL=64000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=15096.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1620.113 | 17.2% | `context_attention` (query_mem_op, memory, empirical ÷0.00025): mem-op 1,024B  → 单次 **22.9221 ms** × 62 层 = **1421.170 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (nvfp4)  → 单次 **1.8336 ms** × 62 层 = **113.682 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (nvfp4)  → 单次 **1.3752 ms** × 62 层 = **85.261 ms** |
| Logits + Other | 0.186 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.1859 ms** × 1 层 = **0.186 ms** |
| * Elementwise / Norm | 91.069 | 1.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.7344 ms** × 62 层 = **45.535 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.7344 ms** × 62 层 = **45.535 ms** |
| * GEMM | 14.236 | 0.2% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.2296 ms** × 62 层 = **14.236 ms** |
| * MoE Communication | 7172.889 | 76.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=48,000,000,000B/s  → 单次 **115.6918 ms** × 62 层 = **7172.889 ms** |
| * MoE Compute | 511.568 | 5.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **8.2511 ms** × 62 层 = **511.568 ms** |
| **总计** | **9410.061** | **100%** | |

> 通信合计:7172.89 ms(76.2%)  — 计算合计:2237.17 ms(23.8%)  — 通信/计算 = 3.21×

## 通信 vs 计算汇总


**`l20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3873.26 | 82.2% | 841.20 | 17.8% | 4.60× |
| 32000 | 3443.04 | 78.2% | 961.95 | 21.8% | 3.58× |
| 64000 | 6884.83 | 74.0% | 2413.42 | 26.0% | 2.85× |

**`ascend_950pr` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3396.94 | 73.8% | 1208.97 | 26.2% | 2.81× |
| 32000 | 2090.90 | 65.0% | 1127.98 | 35.0% | 1.85× |
| 64000 | 1394.35 | 57.2% | 1044.56 | 42.8% | 1.33× |

**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 766.08 | 73.8% | 271.68 | 26.2% | 2.82× |
| 32000 | 1817.74 | 62.8% | 1077.56 | 37.2% | 1.69× |
| 64000 | 1148.51 | 53.6% | 992.62 | 46.4% | 1.16× |

**`rtx4090_48gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3842.53 | 84.8% | 686.66 | 15.2% | 5.60× |
| 32000 | 3074.27 | 81.4% | 704.25 | 18.6% | 4.37× |
| 64000 | 6147.31 | 77.7% | 1762.48 | 22.3% | 3.49× |

**`h20_96gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 622.68 | 14.5% | 3659.89 | 85.5% | 0.17× |
| 32000 | 192.45 | 11.6% | 1472.04 | 88.4% | 0.13× |
| 64000 | 383.66 | 9.3% | 3734.77 | 90.7% | 0.10× |

**`h800_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1991.03 | 70.3% | 840.07 | 29.7% | 2.37× |
| 32000 | 1722.14 | 64.8% | 933.51 | 35.2% | 1.84× |
| 64000 | 1722.14 | 59.5% | 1170.04 | 40.5% | 1.47× |

**`vera_rubin` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 383.66 | 83.3% | 76.79 | 16.7% | 5.00× |
| 32000 | 1339.72 | 75.6% | 432.57 | 24.4% | 3.10× |
| 64000 | 1339.72 | 68.4% | 619.81 | 31.6% | 2.16× |

**`rtx5090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1793.84 | 88.4% | 234.29 | 11.6% | 7.66× |
| 32000 | 1793.84 | 83.4% | 356.48 | 16.6% | 5.03× |
| 64000 | 3586.44 | 78.3% | 992.24 | 21.7% | 3.61× |

**`mi308x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 963.28 | 22.1% | 3388.87 | 77.9% | 0.28× |
| 32000 | 467.68 | 17.9% | 2147.49 | 82.1% | 0.22× |
| 64000 | 467.68 | 14.7% | 2723.95 | 85.3% | 0.17× |

**`rtx4090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 385.37 | 84.9% | 68.75 | 15.1% | 5.61× |
| 32000 | 3074.27 | 81.4% | 704.25 | 18.6% | 4.37× |
| 64000 | 6147.31 | 77.7% | 1762.48 | 22.3% | 3.49× |

**`rtx_pro_5000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3810.52 | 83.6% | 749.90 | 16.4% | 5.08× |
| 32000 | 1793.84 | 76.9% | 539.40 | 23.1% | 3.33× |
| 64000 | 3586.44 | 70.4% | 1505.11 | 29.6% | 2.38× |

**`rtx_pro_6000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4258.67 | 89.7% | 487.85 | 10.3% | 8.73× |
| 32000 | 1793.84 | 85.4% | 307.84 | 14.6% | 5.83× |
| 64000 | 3586.44 | 80.8% | 849.66 | 19.2% | 4.22× |

**`mi355x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1556.34 | 82.6% | 326.73 | 17.4% | 4.76× |
| 32000 | 2722.66 | 76.1% | 856.59 | 23.9% | 3.18× |
| 64000 | 1945.11 | 69.7% | 844.36 | 30.3% | 2.30× |

**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 622.68 | 14.5% | 3659.89 | 85.5% | 0.17× |
| 32000 | 192.45 | 11.6% | 1472.04 | 88.4% | 0.13× |
| 64000 | 383.66 | 9.3% | 3734.77 | 90.7% | 0.10× |

**`h100_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 885.59 | 51.3% | 840.46 | 48.7% | 1.05× |
| 32000 | 766.08 | 45.1% | 933.95 | 54.9% | 0.82× |
| 64000 | 766.08 | 39.6% | 1170.59 | 60.4% | 0.65× |

**`h200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1530.93 | 52.0% | 1415.32 | 48.0% | 1.08× |
| 32000 | 1339.72 | 45.6% | 1600.77 | 54.4% | 0.84× |
| 64000 | 766.08 | 40.0% | 1151.37 | 60.0% | 0.67× |

**`gb200` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 766.08 | 70.0% | 328.52 | 30.0% | 2.33× |
| 32000 | 1722.14 | 60.9% | 1107.77 | 39.1% | 1.55× |
| 64000 | 1148.51 | 53.0% | 1019.37 | 47.0% | 1.13× |

**`b200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 766.08 | 68.1% | 358.86 | 31.9% | 2.13× |
| 32000 | 1530.93 | 58.6% | 1081.77 | 41.4% | 1.42× |
| 64000 | 1148.51 | 50.6% | 1123.39 | 49.4% | 1.02× |

**`gb300` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 766.08 | 75.7% | 245.31 | 24.3% | 3.12× |
| 32000 | 1913.35 | 65.2% | 1022.82 | 34.8% | 1.87× |
| 64000 | 1148.51 | 56.2% | 894.55 | 43.8% | 1.28× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 862.93 | 21.2% | 3214.07 | 78.8% | 0.27× |
| 32000 | 384.90 | 16.1% | 2005.30 | 83.9% | 0.19× |
| 64000 | 767.32 | 12.6% | 5327.89 | 87.4% | 0.14× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1532.17 | 76.9% | 459.93 | 23.1% | 3.33× |
| 32000 | 1914.59 | 66.7% | 954.02 | 33.3% | 2.01× |
| 64000 | 1149.75 | 58.0% | 832.67 | 42.0% | 1.38× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1532.17 | 81.4% | 350.96 | 18.6% | 4.37× |
| 32000 | 2105.80 | 70.1% | 899.53 | 29.9% | 2.34× |
| 64000 | 1149.75 | 60.5% | 750.94 | 39.5% | 1.53× |

**`rtx4090_48gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3843.77 | 89.8% | 435.51 | 10.2% | 8.83× |
| 32000 | 6148.55 | 86.6% | 954.60 | 13.4% | 6.44× |
| 64000 | 12294.61 | 83.1% | 2498.68 | 16.9% | 4.92× |

**`h20_96gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 862.93 | 21.2% | 3214.07 | 78.8% | 0.27× |
| 32000 | 384.90 | 16.1% | 2005.30 | 83.9% | 0.19× |
| 64000 | 767.32 | 12.6% | 5327.89 | 87.4% | 0.14× |

**`rtx_pro_5000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4035.84 | 88.8% | 509.27 | 11.2% | 7.92× |
| 32000 | 3587.68 | 82.5% | 763.59 | 17.5% | 4.70× |
| 64000 | 7172.89 | 76.2% | 2237.17 | 23.8% | 3.21× |

**`rtx5090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3587.68 | 92.3% | 300.66 | 7.7% | 11.93× |
| 32000 | 3587.68 | 87.7% | 504.31 | 12.3% | 7.11× |
| 64000 | 7172.89 | 83.0% | 1473.57 | 17.0% | 4.87× |

**`h200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2870.64 | 63.1% | 1682.21 | 36.9% | 1.71× |
| 32000 | 1532.17 | 55.2% | 1242.53 | 44.8% | 1.23× |
| 64000 | 767.32 | 48.4% | 818.73 | 51.6% | 0.94× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1532.17 | 78.4% | 420.93 | 21.6% | 3.64× |
| 32000 | 2105.80 | 68.8% | 954.02 | 31.2% | 2.21× |
| 64000 | 1149.75 | 60.4% | 754.66 | 39.6% | 1.52× |

**`h100_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1771.18 | 62.4% | 1065.34 | 37.6% | 1.66× |
| 32000 | 1532.17 | 54.7% | 1266.56 | 45.3% | 1.21× |
| 64000 | 767.32 | 48.0% | 830.77 | 52.0% | 0.92× |

**`h800_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3766.94 | 78.9% | 1007.33 | 21.1% | 3.74× |
| 32000 | 2583.83 | 73.1% | 949.61 | 26.9% | 2.72× |
| 64000 | 1723.38 | 67.5% | 830.37 | 32.5% | 2.08× |

**`ascend_950pr` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3659.39 | 81.4% | 834.29 | 18.6% | 4.39× |
| 32000 | 1395.59 | 72.4% | 531.52 | 27.6% | 2.63× |
| 64000 | 2788.70 | 64.3% | 1550.02 | 35.7% | 1.80× |

**`l20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3444.28 | 87.9% | 474.31 | 12.1% | 7.26× |
| 32000 | 6886.07 | 84.1% | 1304.97 | 15.9% | 5.28× |
| 64000 | 13769.67 | 80.1% | 3425.33 | 19.9% | 4.02× |

**`gb300` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1532.17 | 82.9% | 316.91 | 17.1% | 4.83× |
| 32000 | 2105.80 | 72.2% | 810.99 | 27.8% | 2.60× |
| 64000 | 1532.17 | 62.9% | 902.01 | 37.1% | 1.70× |

**`rtx4090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 770.74 | 89.8% | 87.93 | 10.2% | 8.77× |
| 32000 | 6148.55 | 86.6% | 954.60 | 13.4% | 6.44× |
| 64000 | 12294.61 | 83.1% | 2498.68 | 16.9% | 4.92× |

**`mi308x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1285.20 | 31.0% | 2865.87 | 69.0% | 0.45× |
| 32000 | 468.92 | 24.3% | 1462.80 | 75.7% | 0.32× |
| 64000 | 935.36 | 19.4% | 3885.84 | 80.6% | 0.24× |

**`rtx_pro_6000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4483.99 | 93.2% | 329.13 | 6.8% | 13.62× |
| 32000 | 3587.68 | 89.2% | 434.08 | 10.8% | 8.27× |
| 64000 | 7172.89 | 85.1% | 1257.63 | 14.9% | 5.70× |

**`vera_rubin` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 767.32 | 88.5% | 99.60 | 11.5% | 7.70× |
| 32000 | 2679.43 | 81.2% | 619.26 | 18.8% | 4.33× |
| 64000 | 2105.80 | 74.2% | 731.86 | 25.8% | 2.88× |

**`mi355x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3112.67 | 88.1% | 418.63 | 11.9% | 7.44× |
| 32000 | 2723.90 | 81.9% | 603.72 | 18.1% | 4.51× |
| 64000 | 2335.13 | 75.7% | 750.06 | 24.3% | 3.11× |

# 系统对比总览

## 硬件规格对比

| 指标 | l20 | ascend_950pr | b300_sxm | rtx4090_48gb | h20_96gb | h800_sxm | vera_rubin | rtx5090 | mi308x | rtx4090 | rtx_pro_5000 | rtx_pro_6000 | mi355x | h20 | h100_sxm | h200_sxm | gb200 | b200_sxm | gb300 | 对比(vs l20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 48 GiB | 128 GiB | 288 GiB | 48 GiB | 96 GiB | 80 GiB | 288 GiB | 32 GiB | 192 GiB | 24 GiB | 72 GiB | 96 GiB | 288 GiB | 141 GiB | 80 GiB | 141 GiB | 185 GiB | 180 GiB | 278 GiB | ascend_950pr=2.67×, b300_sxm=6.00×, rtx4090_48gb=1.00×, h20_96gb=2.00×, h800_sxm=1.67×, vera_rubin=6.00×, rtx5090=0.67×, mi308x=4.00×, rtx4090=0.50×, rtx_pro_5000=1.50×, rtx_pro_6000=2.00×, mi355x=6.00×, h20=2.94×, h100_sxm=1.67×, h200_sxm=2.94×, gb200=3.85×, b200_sxm=3.75×, gb300=5.78× |
| HBM 带宽 | 0.9 TB/s | 1.6 TB/s | 8.0 TB/s | 1.0 TB/s | 4.1 TB/s | 3.4 TB/s | 22.0 TB/s | 1.8 TB/s | 5.3 TB/s | 1.0 TB/s | 1.3 TB/s | 1.6 TB/s | 8.0 TB/s | 4.1 TB/s | 3.4 TB/s | 4.8 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | ascend_950pr=1.85×, b300_sxm=9.26×, rtx4090_48gb=1.17×, h20_96gb=4.75×, h800_sxm=3.88×, vera_rubin=25.46×, rtx5090=2.08×, mi308x=6.13×, rtx4090=1.17×, rtx_pro_5000=1.56×, rtx_pro_6000=1.85×, mi355x=9.26×, h20=4.75×, h100_sxm=3.88×, h200_sxm=5.56×, gb200=9.26×, b200_sxm=9.26×, gb300=9.26× |
| BF16/FP16 TFLOPS | 239 TFLOPS | 425 TFLOPS | 2250 TFLOPS | 330 TFLOPS | 148 TFLOPS | 989 TFLOPS | 8750 TFLOPS | 419 TFLOPS | 203 TFLOPS | 330 TFLOPS | 274 TFLOPS | 468 TFLOPS | 2517 TFLOPS | 148 TFLOPS | 989 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | ascend_950pr=1.78×, b300_sxm=9.41×, rtx4090_48gb=1.38×, h20_96gb=0.62×, h800_sxm=4.14×, vera_rubin=36.61×, rtx5090=1.75×, mi308x=0.85×, rtx4090=1.38×, rtx_pro_5000=1.15×, rtx_pro_6000=1.96×, mi355x=10.53×, h20=0.62×, h100_sxm=4.14×, h200_sxm=4.14×, gb200=10.46×, b200_sxm=9.41×, gb300=10.46× |
| FP8 TFLOPS | 478 TFLOPS | 800 TFLOPS | 4500 TFLOPS | 661 TFLOPS | 296 TFLOPS | 1979 TFLOPS | 17500 TFLOPS | 838 TFLOPS | 406 TFLOPS | 661 TFLOPS | 549 TFLOPS | 1000 TFLOPS | 5033 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | ascend_950pr=1.67×, b300_sxm=9.41×, rtx4090_48gb=1.38×, h20_96gb=0.62×, h800_sxm=4.14×, vera_rubin=36.61×, rtx5090=1.75×, mi308x=0.85×, rtx4090=1.38×, rtx_pro_5000=1.15×, rtx_pro_6000=2.09×, mi355x=10.53×, h20=0.62×, h100_sxm=4.14×, h200_sxm=4.14×, gb200=10.46×, b200_sxm=9.41×, gb300=10.46× |
| FP4 TFLOPS | — | 1600 TFLOPS | 13125 TFLOPS | — | — | — | 50000 TFLOPS | 1678 TFLOPS | — | — | 1098 TFLOPS | 2000 TFLOPS | 10066 TFLOPS | — | — | — | 10000 TFLOPS | 9000 TFLOPS | 15000 TFLOPS | ascend_950pr=—, b300_sxm=—, rtx4090_48gb=—, h20_96gb=—, h800_sxm=—, vera_rubin=—, rtx5090=—, mi308x=—, rtx4090=—, rtx_pro_5000=—, rtx_pro_6000=—, mi355x=—, h20=—, h100_sxm=—, h200_sxm=—, gb200=—, b200_sxm=—, gb300=— |
| TDP | 275 W | 600 W | 1400 W | 450 W | 500 W | 700 W | 1600 W | 575 W | 650 W | 450 W | 250 W | 600 W | 750 W | 400 W | 700 W | 700 W | 1200 W | 1000 W | 1400 W | ascend_950pr=2.18×, b300_sxm=5.09×, rtx4090_48gb=1.64×, h20_96gb=1.82×, h800_sxm=2.55×, vera_rubin=5.82×, rtx5090=2.09×, mi308x=2.36×, rtx4090=1.64×, rtx_pro_5000=0.91×, rtx_pro_6000=2.18×, mi355x=2.73×, h20=1.45×, h100_sxm=2.55×, h200_sxm=2.55×, gb200=4.36×, b200_sxm=3.64×, gb300=5.09× |
| SM 架构版本 | 89 | 0 | 103 | 89 | 90 | 90 | 110 | 100 | 0 | 89 | 100 | 100 | 0 | 90 | 90 | 90 | 100 | 100 | 103 | — |
| 每节点 GPU 数 | 8 | 4 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 25 GB/s | 150 GB/s | 900 GB/s | 28 GB/s | 450 GB/s | 200 GB/s | 1800 GB/s | 48 GB/s | 448 GB/s | 28 GB/s | 48 GB/s | 48 GB/s | 538 GB/s | 450 GB/s | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | ascend_950pr=6.00×, b300_sxm=36.00×, rtx4090_48gb=1.12×, h20_96gb=18.00×, h800_sxm=8.00×, vera_rubin=72.00×, rtx5090=1.92×, mi308x=17.92×, rtx4090=1.12×, rtx_pro_5000=1.92×, rtx_pro_6000=1.92×, mi355x=21.50×, h20=18.00×, h100_sxm=18.00×, h200_sxm=18.00×, gb200=36.00×, b200_sxm=36.00×, gb300=36.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 100 GB/s | 900 GB/s | ascend_950pr=1.00×, b300_sxm=2.00×, rtx4090_48gb=1.00×, h20_96gb=1.00×, h800_sxm=1.00×, vera_rubin=36.00×, rtx5090=1.00×, mi308x=1.00×, rtx4090=1.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, mi355x=1.00×, h20=1.00×, h100_sxm=1.00×, h200_sxm=1.00×, gb200=18.00×, b200_sxm=2.00×, gb300=18.00× |
| 互联拓扑 | pcie | fullmesh | nvswitch | pcie | nvswitch | nvswitch | nvswitch | pcie | fullmesh | pcie | pcie | pcie | fullmesh | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | — |
| PCIe 带宽 | 32 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | ascend_950pr=2.00×, b300_sxm=4.00×, rtx4090_48gb=1.00×, h20_96gb=2.00×, h800_sxm=2.00×, vera_rubin=4.00×, rtx5090=2.00×, mi308x=2.00×, rtx4090=1.00×, rtx_pro_5000=2.00×, rtx_pro_6000=2.00×, mi355x=2.00×, h20=2.00×, h100_sxm=2.00×, h200_sxm=2.00×, gb200=2.00×, b200_sxm=4.00×, gb300=2.00× |

## 端到端对比

| 指标 | l20 | ascend_950pr | b300_sxm | rtx4090_48gb | h20_96gb | h800_sxm | vera_rubin | rtx5090 | mi308x | rtx4090 | rtx_pro_5000 | rtx_pro_6000 | mi355x | h20 | h100_sxm | h200_sxm | gb200 | b200_sxm | gb300 | 对比(vs l20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **9** | **39** | **64** | **10** | **26** | **37** | **64** | **8** | **33** | **1** | **17** | **19** | **64** | **26** | **37** | **64** | **64** | **64** | **64** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 72 | 156 | 512 | 80 | 208 | 296 | 4096 | 64 | 264 | 8 | 136 | 152 | 512 | 208 | 296 | 512 | 4096 | 512 | 4096 | — |
| TTFT | 4852.171 ms | 4962.467 ms | 1141.786 ms | 4639.839 ms | 4924.998 ms | 2967.841 ms | 487.197 ms | 2097.959 ms | 4946.622 ms | 465.192 ms | 4786.901 ms | 4885.483 ms | 1976.072 ms | 4924.998 ms | 1862.858 ms | 3182.893 ms | 1188.223 ms | 1228.963 ms | 1105.008 ms | ascend_950pr=1.02×, b300_sxm=0.24×, rtx4090_48gb=0.96×, h20_96gb=1.02×, h800_sxm=0.61×, vera_rubin=0.10×, rtx5090=0.43×, mi308x=1.02×, rtx4090=0.10×, rtx_pro_5000=0.99×, rtx_pro_6000=1.01×, mi355x=0.41×, h20=1.02×, h100_sxm=0.38×, h200_sxm=0.66×, gb200=0.24×, b200_sxm=0.25×, gb300=0.23×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | ascend_950pr=—, b300_sxm=—, rtx4090_48gb=—, h20_96gb=—, h800_sxm=—, vera_rubin=—, rtx5090=—, mi308x=—, rtx4090=—, rtx_pro_5000=—, rtx_pro_6000=—, mi355x=—, h20=—, h100_sxm=—, h200_sxm=—, gb200=—, b200_sxm=—, gb300=—  (越低越好) |
| tokens/s/gpu | 1.855 | 7.859 | 56.053 | 2.155 | 5.279 | 12.467 | 131.364 | 3.813 | 6.671 | 2.150 | 3.551 | 3.889 | 32.387 | 5.279 | 19.862 | 20.107 | 53.862 | 52.076 | 57.918 | ascend_950pr=4.24×, b300_sxm=30.22×, rtx4090_48gb=1.16×, h20_96gb=2.85×, h800_sxm=6.72×, vera_rubin=70.82×, rtx5090=2.06×, mi308x=3.60×, rtx4090=1.16×, rtx_pro_5000=1.91×, rtx_pro_6000=2.10×, mi355x=17.46×, h20=2.85×, h100_sxm=10.71×, h200_sxm=10.84×, gb200=29.04×, b200_sxm=28.07×, gb300=31.22×  (越高越好) |
| Σ sol_math(SDK 口径) | 4649.474 ms | 4454.772 ms | 987.842 ms | 4466.224 ms | 4243.839 ms | 2761.798 ms | 441.704 ms | 2000.991 ms | 4314.123 ms | 447.738 ms | 4483.173 ms | 4671.896 ms | 1832.556 ms | 4243.839 ms | 1656.746 ms | 2864.818 ms | 1044.126 ms | 1075.019 ms | 960.911 ms | ascend_950pr=0.96×, b300_sxm=0.21×, rtx4090_48gb=0.96×, h20_96gb=0.91×, h800_sxm=0.59×, vera_rubin=0.10×, rtx5090=0.43×, mi308x=0.93×, rtx4090=0.10×, rtx_pro_5000=0.96×, rtx_pro_6000=1.00×, mi355x=0.39×, h20=0.91×, h100_sxm=0.36×, h200_sxm=0.62×, gb200=0.22×, b200_sxm=0.23×, gb300=0.21×  (越低越好) |
| Σ sol_mem(SDK 口径) | 252.957 ms | 388.140 ms | 122.752 ms | 237.504 ms | 139.753 ms | 239.501 ms | 44.009 ms | 76.669 ms | 135.648 ms | 51.352 ms | 203.608 ms | 190.227 ms | 122.752 ms | 139.753 ms | 239.501 ms | 284.428 ms | 121.024 ms | 122.752 ms | 121.024 ms | ascend_950pr=1.53×, b300_sxm=0.49×, rtx4090_48gb=0.94×, h20_96gb=0.55×, h800_sxm=0.95×, vera_rubin=0.17×, rtx5090=0.30×, mi308x=0.54×, rtx4090=0.20×, rtx_pro_5000=0.80×, rtx_pro_6000=0.75×, mi355x=0.49×, h20=0.55×, h100_sxm=0.95×, h200_sxm=1.12×, gb200=0.48×, b200_sxm=0.49×, gb300=0.48×  (越低越好) |
| MFU | 98.62 % | 96.72 % | 95.19 % | 98.61 % | 99.10 % | 97.55 % | 95.93 % | 98.66 % | 99.13 % | 98.59 % | 98.31 % | 98.43 % | 97.32 % | 99.10 % | 95.99 % | 97.24 % | 95.39 % | 95.56 % | 95.01 % | ascend_950pr=0.98×, b300_sxm=0.97×, rtx4090_48gb=1.00×, h20_96gb=1.00×, h800_sxm=0.99×, vera_rubin=0.97×, rtx5090=1.00×, mi308x=1.01×, rtx4090=1.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, mi355x=0.99×, h20=1.00×, h100_sxm=0.97×, h200_sxm=0.99×, gb200=0.97×, b200_sxm=0.97×, gb300=0.96×  (越高越好) |
| MBU | 5.37 % | 8.43 % | 11.83 % | 5.24 % | 3.26 % | 8.46 % | 9.56 % | 3.78 % | 3.12 % | 11.31 % | 4.46 % | 4.01 % | 6.52 % | 3.26 % | 13.88 % | 9.65 % | 11.06 % | 10.91 % | 11.97 % | ascend_950pr=1.57×, b300_sxm=2.20×, rtx4090_48gb=0.98×, h20_96gb=0.61×, h800_sxm=1.58×, vera_rubin=1.78×, rtx5090=0.70×, mi308x=0.58×, rtx4090=2.11×, rtx_pro_5000=0.83×, rtx_pro_6000=0.75×, mi355x=1.21×, h20=0.61×, h100_sxm=2.59×, h200_sxm=1.80×, gb200=2.06×, b200_sxm=2.03×, gb300=2.23×  (越高越好) |
| 显存合计 / 容量 | 51.7 / 48 GiB (✅) | 112.2 / 128 GiB (✅) | 146.2 / 288 GiB (✅) | 53.6 / 48 GiB (✅) | 84.8 / 96 GiB (✅) | 106.2 / 80 GiB (✅) | 133.3 / 288 GiB (✅) | 37.2 / 32 GiB (✅) | 98.4 / 192 GiB (✅) | 36.1 / 24 GiB (❌ OOM) | 54.7 / 72 GiB (✅) | 58.6 / 96 GiB (✅) | 146.2 / 288 GiB (✅) | 84.8 / 141 GiB (✅) | 106.2 / 80 GiB (✅) | 158.8 / 141 GiB (✅) | 133.3 / 185 GiB (✅) | 146.2 / 180 GiB (✅) | 133.3 / 278 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | l20 | ascend_950pr | b300_sxm | rtx4090_48gb | h20_96gb | h800_sxm | vera_rubin | rtx5090 | mi308x | rtx4090 | rtx_pro_5000 | rtx_pro_6000 | mi355x | h20 | h100_sxm | h200_sxm | gb200 | b200_sxm | gb300 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=9  TPOT=4852.17ms  tok/s/gpu=59356.0 | — | max_bs=39  TPOT=4962.47ms  tok/s/gpu=125744.0 | max_bs=64  TPOT=1141.79ms  tok/s/gpu=1793680.0 | — | max_bs=10  TPOT=4639.84ms  tok/s/gpu=68968.0 | max_bs=26  TPOT=4925.00ms  tok/s/gpu=168936.0 | max_bs=37  TPOT=2967.84ms  tok/s/gpu=398944.0 | max_bs=64  TPOT=487.20ms  tok/s/gpu=33629084.0 | max_bs=8  TPOT=2097.96ms  tok/s/gpu=122024.0 | max_bs=33  TPOT=4946.62ms  tok/s/gpu=213480.0 | — | — | max_bs=17  TPOT=4786.90ms  tok/s/gpu=113644.0 | max_bs=19  TPOT=4885.48ms  tok/s/gpu=124452.0 | max_bs=64  TPOT=1976.07ms  tok/s/gpu=1036400.0 | max_bs=26  TPOT=4925.00ms  tok/s/gpu=168936.0 | max_bs=37  TPOT=1862.86ms  tok/s/gpu=635584.0 | — | max_bs=64  TPOT=3182.89ms  tok/s/gpu=643440.0 | max_bs=64  TPOT=1188.22ms  tok/s/gpu=13788664.0 | max_bs=64  TPOT=1228.96ms  tok/s/gpu=1666444.0 | max_bs=64  TPOT=1105.01ms  tok/s/gpu=14827048.0 |

## 大类耗时对比

| 算子大类 | l20 | ascend_950pr | b300_sxm | rtx4090_48gb | h20_96gb | h800_sxm | vera_rubin | rtx5090 | mi308x | rtx4090 | rtx_pro_5000 | rtx_pro_6000 | mi355x | h20 | h100_sxm | h200_sxm | gb200 | b200_sxm | gb300 | 差值(vs l20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3873.261 ms | 3396.941 ms | 766.084 ms | 3842.531 ms | 622.675 ms | 1991.029 ms | 383.662 ms | 1793.842 ms | 963.278 ms | 385.369 ms | 3810.520 ms | 4258.671 ms | 1556.337 ms | 622.675 ms | 885.590 ms | 1530.927 ms | 766.084 ms | 766.084 ms | 766.084 ms | -476.320 ms | 0.88× |
| MoE 计算 | 528.798 ms | 684.573 ms | 136.948 ms | 424.887 ms | 2466.931 ms | 525.087 ms | 35.949 ms | 133.898 ms | 2282.776 ms | 42.489 ms | 434.832 ms | 266.808 ms | 178.566 ms | 2466.931 ms | 525.352 ms | 908.718 ms | 179.744 ms | 199.716 ms | 119.830 ms | +155.775 ms | 1.29× |
| GEMM | 214.354 ms | 286.402 ms | 59.873 ms | 173.519 ms | 993.625 ms | 213.345 ms | 16.386 ms | 55.795 ms | 919.451 ms | 17.439 ms | 181.202 ms | 113.639 ms | 76.057 ms | 993.625 ms | 213.449 ms | 366.011 ms | 76.516 ms | 84.282 ms | 53.215 ms | +72.048 ms | 1.34× |
| Attention | 34.427 ms | 89.137 ms | 26.005 ms | 27.662 ms | 160.608 ms | 34.185 ms | 6.687 ms | 17.456 ms | 148.618 ms | 2.767 ms | 56.619 ms | 34.741 ms | 23.251 ms | 160.608 ms | 34.203 ms | 59.161 ms | 23.404 ms | 26.005 ms | 23.404 ms | +54.710 ms | 2.59× |
| Elementwise / Norm | 63.616 ms | 148.861 ms | 48.857 ms | 60.587 ms | 38.728 ms | 67.452 ms | 17.766 ms | 27.143 ms | 38.026 ms | 6.059 ms | 77.248 ms | 72.658 ms | 48.857 ms | 38.728 ms | 67.452 ms | 81.428 ms | 48.857 ms | 48.857 ms | 48.857 ms | +85.245 ms | 2.34× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`l20` 单卡吞吐(tokens/s/gpu)= **1.9**,`ascend_950pr` = **7.9**,后者高 **4.24×**。问:为什么 `l20` 吞吐更低?

### 第一步:`l20` 的 max batch 受什么限制?

- **TTFT SLO 限制**:在 bs=9 时 TTFT 已 = **4852.17 ms**,逼近 SLO,再加 batch 会超标。  此时显存只占 51.7 / 48 GiB,HBM 还有富余 → **瓶颈不在显存,而在延时**。

### 第二步:在各自 max_bs 上,哪个 stage 占了 `l20` 的 TTFT?

| 算子大类 | `l20` ms(占比) | `ascend_950pr` ms(占比) |
|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3873.261  (82.2%) | 3396.941  (73.8%) |
| MoE 计算 | 528.798  (11.2%) | 684.573  (14.9%) |
| GEMM | 214.354  (4.5%) | 286.402  (6.2%) |
| Elementwise / Norm | 63.616  (1.3%) | 148.861  (3.2%) |

### 第三步:根因 —— 哪个硬件轴让 `l20` 受限?

- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`l20` 耗 **3873.26 ms**,占 82%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `l20` 此轴 = 4.780e+14,`ascend_950pr` = 8.000e+14(差 **1.67×**)。  若 `l20` 拥有 `ascend_950pr` 的 tc_flops,这段延时会降到 ≈ 2314.27 ms(省 1558.99 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`l20` 耗 **528.80 ms**,占 11%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `l20` 此轴 = 4.780e+14,`ascend_950pr` = 8.000e+14(差 **1.67×**)。  若 `l20` 拥有 `ascend_950pr` 的 tc_flops,这段延时会降到 ≈ 315.96 ms(省 212.84 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4852.171 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **59356.0** |
| prefill tokens/s(单 prefill worker) | 59356.0 |
| seq/s(请求速率) | 14.839 |
| seq/s/gpu | 1.8550 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.855 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 4.26 |
| 激活 activations | 13.27 |
| NCCL / 其他       | 4.20 |
| **合计**          | **51.66** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=9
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
| TTFT(单请求 prefill) | 4852.171 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4649.474 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 252.957 ms |
| MFU(Σ sol_math / 每步实测) | 98.62% |
| MBU(Σ sol_mem / 每步实测)  | 5.37% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 4.26 |
| 激活 activations  | 13.27 |
| NCCL / 其他        | 4.20 |
| **合计**           | **51.66** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3873.261 | 82.2% | 1 |
| MoE 计算 | 528.798 | 11.2% | 1 |
| GEMM | 214.354 | 4.5% | 3 |
| Elementwise / Norm | 63.616 | 1.3% | 3 |
| Attention | 34.427 | 0.7% | 5 |
| **合计** | **4714.457** | 100.0% | 13 |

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


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**39**

### 在 max_bs=39 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4962.467 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **125744.0** |
| prefill tokens/s(单 prefill worker) | 125744.0 |
| seq/s(请求速率) | 31.436 |
| seq/s/gpu | 7.8590 |
| tokens/s/gpu(SDK 口径,仅首 token) | 7.859 |

### 在 max_bs=39 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 32.09 |
| KV cache         | 18.45 |
| 激活 activations | 57.49 |
| NCCL / 其他       | 4.20 |
| **合计**          | **112.23** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=39 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=1, BS=39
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
| TTFT(单请求 prefill) | 4962.467 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 7.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4454.772 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 388.140 ms |
| MFU(Σ sol_math / 每步实测) | 96.72% |
| MBU(Σ sol_mem / 每步实测)  | 8.43% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 32.09 |
| KV cache          | 18.45 |
| 激活 activations  | 57.49 |
| NCCL / 其他        | 4.20 |
| **合计**           | **112.23** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3396.941 | 73.8% | 1 |
| MoE 计算 | 684.573 | 14.9% | 1 |
| GEMM | 286.402 | 6.2% | 3 |
| Elementwise / Norm | 148.861 | 3.2% | 3 |
| Attention | 89.137 | 1.9% | 5 |
| **合计** | **4605.915** | 100.0% | 13 |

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


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 1141.786 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1793680.0** |
| prefill tokens/s(单 prefill worker) | 1793680.0 |
| seq/s(请求速率) | 448.420 |
| seq/s/gpu | 56.0530 |
| tokens/s/gpu(SDK 口径,仅首 token) | 56.053 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 30.28 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **146.20** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 1141.786 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 56.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 987.842 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 122.752 ms |
| MFU(Σ sol_math / 每步实测) | 95.19% |
| MBU(Σ sol_mem / 每步实测)  | 11.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 30.28 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.20** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 766.084 | 73.8% | 1 |
| MoE 计算 | 136.948 | 13.2% | 1 |
| GEMM | 59.873 | 5.8% | 3 |
| Elementwise / Norm | 48.857 | 4.7% | 3 |
| Attention | 26.005 | 2.5% | 5 |
| **合计** | **1037.766** | 100.0% | 13 |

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


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**10**

### 在 max_bs=10 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4639.839 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **68968.0** |
| prefill tokens/s(单 prefill worker) | 68968.0 |
| seq/s(请求速率) | 17.242 |
| seq/s/gpu | 2.1550 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.155 |

### 在 max_bs=10 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 4.73 |
| 激活 activations | 14.74 |
| NCCL / 其他       | 4.20 |
| **合计**          | **53.61** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=10 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=10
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
| TTFT(单请求 prefill) | 4639.839 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4466.224 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 237.504 ms |
| MFU(Σ sol_math / 每步实测) | 98.61% |
| MBU(Σ sol_mem / 每步实测)  | 5.24% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 4.73 |
| 激活 activations  | 14.74 |
| NCCL / 其他        | 4.20 |
| **合计**           | **53.61** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3842.531 | 84.8% | 1 |
| MoE 计算 | 424.887 | 9.4% | 1 |
| GEMM | 173.519 | 3.8% | 3 |
| Elementwise / Norm | 60.587 | 1.3% | 3 |
| Attention | 27.662 | 0.6% | 5 |
| **合计** | **4529.186** | 100.0% | 13 |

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


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**26**

### 在 max_bs=26 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4924.998 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **168936.0** |
| prefill tokens/s(单 prefill worker) | 168936.0 |
| seq/s(请求速率) | 42.234 |
| seq/s/gpu | 5.2790 |
| tokens/s/gpu(SDK 口径,仅首 token) | 5.279 |

### 在 max_bs=26 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 12.30 |
| 激活 activations | 38.32 |
| NCCL / 其他       | 4.20 |
| **合计**          | **84.76** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=26 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=26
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
| TTFT(单请求 prefill) | 4924.998 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 5.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4243.839 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 139.753 ms |
| MFU(Σ sol_math / 每步实测) | 99.10% |
| MBU(Σ sol_mem / 每步实测)  | 3.26% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 12.30 |
| 激活 activations  | 38.32 |
| NCCL / 其他        | 4.20 |
| **合计**           | **84.76** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2466.931 | 57.6% | 1 |
| GEMM | 993.625 | 23.2% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 622.675 | 14.5% | 1 |
| Attention | 160.608 | 3.8% | 5 |
| Elementwise / Norm | 38.728 | 0.9% | 3 |
| **合计** | **4282.567** | 100.0% | 13 |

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


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**37**

### 在 max_bs=37 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2967.841 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **398944.0** |
| prefill tokens/s(单 prefill worker) | 398944.0 |
| seq/s(请求速率) | 99.736 |
| seq/s/gpu | 12.4670 |
| tokens/s/gpu(SDK 口径,仅首 token) | 12.467 |

### 在 max_bs=37 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 17.51 |
| 激活 activations | 54.54 |
| NCCL / 其他       | 4.20 |
| **合计**          | **106.18** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=37 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=37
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
| TTFT(单请求 prefill) | 2967.841 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 12.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2761.798 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 239.501 ms |
| MFU(Σ sol_math / 每步实测) | 97.55% |
| MBU(Σ sol_mem / 每步实测)  | 8.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 17.51 |
| 激活 activations  | 54.54 |
| NCCL / 其他        | 4.20 |
| **合计**           | **106.18** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1991.029 | 70.3% | 1 |
| MoE 计算 | 525.087 | 18.5% | 1 |
| GEMM | 213.345 | 7.5% | 3 |
| Elementwise / Norm | 67.452 | 2.4% | 3 |
| Attention | 34.185 | 1.2% | 5 |
| **合计** | **2831.098** | 100.0% | 13 |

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


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 487.197 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **33629084.0** |
| prefill tokens/s(单 prefill worker) | 33629084.0 |
| seq/s(请求速率) | 8407.271 |
| seq/s/gpu | 131.3640 |
| tokens/s/gpu(SDK 口径,仅首 token) | 131.364 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 30.28 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **133.32** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 487.197 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 131.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 441.704 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 44.009 ms |
| MFU(Σ sol_math / 每步实测) | 95.93% |
| MBU(Σ sol_mem / 每步实测)  | 9.56% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 30.28 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **133.32** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 383.662 | 83.3% | 1 |
| MoE 计算 | 35.949 | 7.8% | 1 |
| Elementwise / Norm | 17.766 | 3.9% | 3 |
| GEMM | 16.386 | 3.6% | 3 |
| Attention | 6.687 | 1.5% | 5 |
| **合计** | **460.449** | 100.0% | 13 |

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


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**8**

### 在 max_bs=8 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2097.959 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **122024.0** |
| prefill tokens/s(单 prefill worker) | 122024.0 |
| seq/s(请求速率) | 30.506 |
| seq/s/gpu | 3.8130 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.813 |

### 在 max_bs=8 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 3.79 |
| 激活 activations | 11.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **37.16** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=8 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=8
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
| TTFT(单请求 prefill) | 2097.959 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2000.991 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 76.669 ms |
| MFU(Σ sol_math / 每步实测) | 98.66% |
| MBU(Σ sol_mem / 每步实测)  | 3.78% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 3.79 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **37.16** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1793.842 | 88.4% | 1 |
| MoE 计算 | 133.898 | 6.6% | 1 |
| GEMM | 55.795 | 2.8% | 3 |
| Elementwise / Norm | 27.143 | 1.3% | 3 |
| Attention | 17.456 | 0.9% | 5 |
| **合计** | **2028.134** | 100.0% | 13 |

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


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**33**

### 在 max_bs=33 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4946.622 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **213480.0** |
| prefill tokens/s(单 prefill worker) | 213480.0 |
| seq/s(请求速率) | 53.370 |
| seq/s/gpu | 6.6710 |
| tokens/s/gpu(SDK 口径,仅首 token) | 6.671 |

### 在 max_bs=33 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 15.61 |
| 激活 activations | 48.64 |
| NCCL / 其他       | 4.20 |
| **合计**          | **98.39** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=33 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=33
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
| TTFT(单请求 prefill) | 4946.622 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 6.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4314.123 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 135.648 ms |
| MFU(Σ sol_math / 每步实测) | 99.13% |
| MBU(Σ sol_mem / 每步实测)  | 3.12% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 15.61 |
| 激活 activations  | 48.64 |
| NCCL / 其他        | 4.20 |
| **合计**           | **98.39** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2282.776 | 52.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 963.278 | 22.1% | 1 |
| GEMM | 919.451 | 21.1% | 3 |
| Attention | 148.618 | 3.4% | 5 |
| Elementwise / Norm | 38.026 | 0.9% | 3 |
| **合计** | **4352.149** | 100.0% | 13 |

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


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 465.192 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 447.738 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 51.352 ms |
| MFU(Σ sol_math / 每步实测) | 98.59% |
| MBU(Σ sol_mem / 每步实测)  | 11.31% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 0.47 |
| 激活 activations  | 1.47 |
| NCCL / 其他        | 4.20 |
| **合计**           | **36.08** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 385.369 | 84.9% | 1 |
| MoE 计算 | 42.489 | 9.4% | 1 |
| GEMM | 17.439 | 3.8% | 3 |
| Elementwise / Norm | 6.059 | 1.3% | 3 |
| Attention | 2.767 | 0.6% | 5 |
| **合计** | **454.122** | 100.0% | 13 |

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

- **最大 prefill batch size**:**17**

### 在 max_bs=17 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4786.901 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **113644.0** |
| prefill tokens/s(单 prefill worker) | 113644.0 |
| seq/s(请求速率) | 28.411 |
| seq/s/gpu | 3.5510 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.551 |

### 在 max_bs=17 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 8.04 |
| 激活 activations | 25.06 |
| NCCL / 其他       | 4.20 |
| **合计**          | **54.68** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=17 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=17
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
| TTFT(单请求 prefill) | 4786.901 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4483.173 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 203.608 ms |
| MFU(Σ sol_math / 每步实测) | 98.31% |
| MBU(Σ sol_mem / 每步实测)  | 4.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 8.04 |
| 激活 activations  | 25.06 |
| NCCL / 其他        | 4.20 |
| **合计**           | **54.68** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3810.520 | 83.6% | 1 |
| MoE 计算 | 434.832 | 9.5% | 1 |
| GEMM | 181.202 | 4.0% | 3 |
| Elementwise / Norm | 77.248 | 1.7% | 3 |
| Attention | 56.619 | 1.2% | 5 |
| **合计** | **4560.422** | 100.0% | 13 |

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


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**19**

### 在 max_bs=19 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4885.483 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **124452.0** |
| prefill tokens/s(单 prefill worker) | 124452.0 |
| seq/s(请求速率) | 31.113 |
| seq/s/gpu | 3.8890 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.889 |

### 在 max_bs=19 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 8.99 |
| 激活 activations | 28.01 |
| NCCL / 其他       | 4.20 |
| **合计**          | **58.57** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=19 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=19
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
| TTFT(单请求 prefill) | 4885.483 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4671.896 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 190.227 ms |
| MFU(Σ sol_math / 每步实测) | 98.43% |
| MBU(Σ sol_mem / 每步实测)  | 4.01% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 8.99 |
| 激活 activations  | 28.01 |
| NCCL / 其他        | 4.20 |
| **合计**           | **58.57** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4258.671 | 89.7% | 1 |
| MoE 计算 | 266.808 | 5.6% | 1 |
| GEMM | 113.639 | 2.4% | 3 |
| Elementwise / Norm | 72.658 | 1.5% | 3 |
| Attention | 34.741 | 0.7% | 5 |
| **合计** | **4746.517** | 100.0% | 13 |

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


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 1976.072 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1036400.0** |
| prefill tokens/s(单 prefill worker) | 1036400.0 |
| seq/s(请求速率) | 259.100 |
| seq/s/gpu | 32.3870 |
| tokens/s/gpu(SDK 口径,仅首 token) | 32.387 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 30.28 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **146.20** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 1976.072 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 32.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1832.556 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 122.752 ms |
| MFU(Σ sol_math / 每步实测) | 97.32% |
| MBU(Σ sol_mem / 每步实测)  | 6.52% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 30.28 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.20** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1556.337 | 82.6% | 1 |
| MoE 计算 | 178.566 | 9.5% | 1 |
| GEMM | 76.057 | 4.0% | 3 |
| Elementwise / Norm | 48.857 | 2.6% | 3 |
| Attention | 23.251 | 1.2% | 5 |
| **合计** | **1883.068** | 100.0% | 13 |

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


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**26**

### 在 max_bs=26 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4924.998 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **168936.0** |
| prefill tokens/s(单 prefill worker) | 168936.0 |
| seq/s(请求速率) | 42.234 |
| seq/s/gpu | 5.2790 |
| tokens/s/gpu(SDK 口径,仅首 token) | 5.279 |

### 在 max_bs=26 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 12.30 |
| 激活 activations | 38.32 |
| NCCL / 其他       | 4.20 |
| **合计**          | **84.76** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=26 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=26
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
| TTFT(单请求 prefill) | 4924.998 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 5.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4243.839 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 139.753 ms |
| MFU(Σ sol_math / 每步实测) | 99.10% |
| MBU(Σ sol_mem / 每步实测)  | 3.26% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 12.30 |
| 激活 activations  | 38.32 |
| NCCL / 其他        | 4.20 |
| **合计**           | **84.76** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2466.931 | 57.6% | 1 |
| GEMM | 993.625 | 23.2% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 622.675 | 14.5% | 1 |
| Attention | 160.608 | 3.8% | 5 |
| Elementwise / Norm | 38.728 | 0.9% | 3 |
| **合计** | **4282.567** | 100.0% | 13 |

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


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**37**

### 在 max_bs=37 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 1862.858 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **635584.0** |
| prefill tokens/s(单 prefill worker) | 635584.0 |
| seq/s(请求速率) | 158.896 |
| seq/s/gpu | 19.8620 |
| tokens/s/gpu(SDK 口径,仅首 token) | 19.862 |

### 在 max_bs=37 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 17.51 |
| 激活 activations | 54.54 |
| NCCL / 其他       | 4.20 |
| **合计**          | **106.18** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=37 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=37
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
| TTFT(单请求 prefill) | 1862.858 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 19.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1656.746 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 239.501 ms |
| MFU(Σ sol_math / 每步实测) | 95.99% |
| MBU(Σ sol_mem / 每步实测)  | 13.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 17.51 |
| 激活 activations  | 54.54 |
| NCCL / 其他        | 4.20 |
| **合计**           | **106.18** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 885.590 | 51.3% | 1 |
| MoE 计算 | 525.352 | 30.4% | 1 |
| GEMM | 213.449 | 12.4% | 3 |
| Elementwise / Norm | 67.452 | 3.9% | 3 |
| Attention | 34.203 | 2.0% | 5 |
| **合计** | **1726.046** | 100.0% | 13 |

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


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3182.893 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **643440.0** |
| prefill tokens/s(单 prefill worker) | 643440.0 |
| seq/s(请求速率) | 160.860 |
| seq/s/gpu | 20.1070 |
| tokens/s/gpu(SDK 口径,仅首 token) | 20.107 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 30.28 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **158.75** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=64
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
| TTFT(单请求 prefill) | 3182.893 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 20.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2864.818 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 284.428 ms |
| MFU(Σ sol_math / 每步实测) | 97.24% |
| MBU(Σ sol_mem / 每步实测)  | 9.65% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 30.28 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **158.75** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1530.927 | 52.0% | 1 |
| MoE 计算 | 908.718 | 30.8% | 1 |
| GEMM | 366.011 | 12.4% | 3 |
| Elementwise / Norm | 81.428 | 2.8% | 3 |
| Attention | 59.161 | 2.0% | 5 |
| **合计** | **2946.246** | 100.0% | 13 |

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


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 1188.223 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **13788664.0** |
| prefill tokens/s(单 prefill worker) | 13788664.0 |
| seq/s(请求速率) | 3447.166 |
| seq/s/gpu | 53.8620 |
| tokens/s/gpu(SDK 口径,仅首 token) | 53.862 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 30.28 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **133.32** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 1188.223 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 53.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1044.126 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 121.024 ms |
| MFU(Σ sol_math / 每步实测) | 95.39% |
| MBU(Σ sol_mem / 每步实测)  | 11.06% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 30.28 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **133.32** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 766.084 | 70.0% | 1 |
| MoE 计算 | 179.744 | 16.4% | 1 |
| GEMM | 76.516 | 7.0% | 3 |
| Elementwise / Norm | 48.857 | 4.5% | 3 |
| Attention | 23.404 | 2.1% | 5 |
| **合计** | **1094.605** | 100.0% | 13 |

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

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 1228.963 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1666444.0** |
| prefill tokens/s(单 prefill worker) | 1666444.0 |
| seq/s(请求速率) | 416.611 |
| seq/s/gpu | 52.0760 |
| tokens/s/gpu(SDK 口径,仅首 token) | 52.076 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 30.28 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **146.20** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 1228.963 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 52.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1075.019 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 122.752 ms |
| MFU(Σ sol_math / 每步实测) | 95.56% |
| MBU(Σ sol_mem / 每步实测)  | 10.91% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 30.28 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.20** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 766.084 | 68.1% | 1 |
| MoE 计算 | 199.716 | 17.8% | 1 |
| GEMM | 84.282 | 7.5% | 3 |
| Elementwise / Norm | 48.857 | 4.3% | 3 |
| Attention | 26.005 | 2.3% | 5 |
| **合计** | **1124.944** | 100.0% | 13 |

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


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 1105.008 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **14827048.0** |
| prefill tokens/s(单 prefill worker) | 14827048.0 |
| seq/s(请求速率) | 3706.762 |
| seq/s/gpu | 57.9180 |
| tokens/s/gpu(SDK 口径,仅首 token) | 57.918 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 30.28 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **133.32** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 1105.008 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 57.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 960.911 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 121.024 ms |
| MFU(Σ sol_math / 每步实测) | 95.01% |
| MBU(Σ sol_mem / 每步实测)  | 11.97% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 30.28 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **133.32** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 766.084 | 75.7% | 1 |
| MoE 计算 | 119.830 | 11.8% | 1 |
| GEMM | 53.215 | 5.3% | 3 |
| Elementwise / Norm | 48.857 | 4.8% | 3 |
| Attention | 23.404 | 2.3% | 5 |
| **合计** | **1011.390** | 100.0% | 13 |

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

# 系统对比总览

## 硬件规格对比

| 指标 | h20_96gb | h20 | gb200 | mi308x | b200_sxm | gb300 | rtx4090_48gb | b300_sxm | l20 | rtx4090 | h100_sxm | h200_sxm | h800_sxm | mi355x | rtx_pro_5000 | rtx5090 | ascend_950pr | rtx_pro_6000 | vera_rubin | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 96 GiB | 141 GiB | 185 GiB | 192 GiB | 180 GiB | 278 GiB | 48 GiB | 288 GiB | 48 GiB | 24 GiB | 80 GiB | 141 GiB | 80 GiB | 288 GiB | 72 GiB | 32 GiB | 128 GiB | 96 GiB | 288 GiB | h20=1.47×, gb200=1.93×, mi308x=2.00×, b200_sxm=1.88×, gb300=2.89×, rtx4090_48gb=0.50×, b300_sxm=3.00×, l20=0.50×, rtx4090=0.25×, h100_sxm=0.83×, h200_sxm=1.47×, h800_sxm=0.83×, mi355x=3.00×, rtx_pro_5000=0.75×, rtx5090=0.33×, ascend_950pr=1.33×, rtx_pro_6000=1.00×, vera_rubin=3.00× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 5.3 TB/s | 8.0 TB/s | 8.0 TB/s | 1.0 TB/s | 8.0 TB/s | 0.9 TB/s | 1.0 TB/s | 3.4 TB/s | 4.8 TB/s | 3.4 TB/s | 8.0 TB/s | 1.3 TB/s | 1.8 TB/s | 1.6 TB/s | 1.6 TB/s | 22.0 TB/s | h20=1.00×, gb200=1.95×, mi308x=1.29×, b200_sxm=1.95×, gb300=1.95×, rtx4090_48gb=0.25×, b300_sxm=1.95×, l20=0.21×, rtx4090=0.25×, h100_sxm=0.82×, h200_sxm=1.17×, h800_sxm=0.82×, mi355x=1.95×, rtx_pro_5000=0.33×, rtx5090=0.44×, ascend_950pr=0.39×, rtx_pro_6000=0.39×, vera_rubin=5.37× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 203 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 330 TFLOPS | 2250 TFLOPS | 239 TFLOPS | 330 TFLOPS | 989 TFLOPS | 989 TFLOPS | 989 TFLOPS | 2517 TFLOPS | 274 TFLOPS | 419 TFLOPS | 425 TFLOPS | 468 TFLOPS | 8750 TFLOPS | h20=1.00×, gb200=16.89×, mi308x=1.37×, b200_sxm=15.20×, gb300=16.89×, rtx4090_48gb=2.23×, b300_sxm=15.20×, l20=1.61×, rtx4090=2.23×, h100_sxm=6.68×, h200_sxm=6.68×, h800_sxm=6.68×, mi355x=17.00×, rtx_pro_5000=1.85×, rtx5090=2.83×, ascend_950pr=2.87×, rtx_pro_6000=3.16×, vera_rubin=59.12× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 406 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 661 TFLOPS | 4500 TFLOPS | 478 TFLOPS | 661 TFLOPS | 1978 TFLOPS | 1978 TFLOPS | 1979 TFLOPS | 5033 TFLOPS | 549 TFLOPS | 838 TFLOPS | 800 TFLOPS | 1000 TFLOPS | 17500 TFLOPS | h20=1.00×, gb200=16.89×, mi308x=1.37×, b200_sxm=15.20×, gb300=16.89×, rtx4090_48gb=2.23×, b300_sxm=15.20×, l20=1.61×, rtx4090=2.23×, h100_sxm=6.68×, h200_sxm=6.68×, h800_sxm=6.69×, mi355x=17.00×, rtx_pro_5000=1.85×, rtx5090=2.83×, ascend_950pr=2.70×, rtx_pro_6000=3.38×, vera_rubin=59.12× |
| FP4 TFLOPS | — | — | 10000 TFLOPS | — | 9000 TFLOPS | 15000 TFLOPS | — | 13125 TFLOPS | — | — | — | — | — | 10066 TFLOPS | 1098 TFLOPS | 1678 TFLOPS | 1600 TFLOPS | 2000 TFLOPS | 50000 TFLOPS | h20=—, gb200=—, mi308x=—, b200_sxm=—, gb300=—, rtx4090_48gb=—, b300_sxm=—, l20=—, rtx4090=—, h100_sxm=—, h200_sxm=—, h800_sxm=—, mi355x=—, rtx_pro_5000=—, rtx5090=—, ascend_950pr=—, rtx_pro_6000=—, vera_rubin=— |
| TDP | 500 W | 400 W | 1200 W | 650 W | 1000 W | 1400 W | 450 W | 1400 W | 275 W | 450 W | 700 W | 700 W | 700 W | 750 W | 250 W | 575 W | 600 W | 600 W | 1600 W | h20=0.80×, gb200=2.40×, mi308x=1.30×, b200_sxm=2.00×, gb300=2.80×, rtx4090_48gb=0.90×, b300_sxm=2.80×, l20=0.55×, rtx4090=0.90×, h100_sxm=1.40×, h200_sxm=1.40×, h800_sxm=1.40×, mi355x=1.50×, rtx_pro_5000=0.50×, rtx5090=1.15×, ascend_950pr=1.20×, rtx_pro_6000=1.20×, vera_rubin=3.20× |
| SM 架构版本 | 90 | 90 | 100 | 0 | 100 | 103 | 89 | 103 | 89 | 89 | 90 | 90 | 90 | 0 | 100 | 100 | 0 | 100 | 110 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 448 GB/s | 900 GB/s | 900 GB/s | 28 GB/s | 900 GB/s | 25 GB/s | 28 GB/s | 450 GB/s | 450 GB/s | 200 GB/s | 538 GB/s | 48 GB/s | 48 GB/s | 150 GB/s | 48 GB/s | 1800 GB/s | h20=1.00×, gb200=2.00×, mi308x=1.00×, b200_sxm=2.00×, gb300=2.00×, rtx4090_48gb=0.06×, b300_sxm=2.00×, l20=0.06×, rtx4090=0.06×, h100_sxm=1.00×, h200_sxm=1.00×, h800_sxm=0.44×, mi355x=1.19×, rtx_pro_5000=0.11×, rtx5090=0.11×, ascend_950pr=0.33×, rtx_pro_6000=0.11×, vera_rubin=4.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | h20=1.00×, gb200=18.00×, mi308x=1.00×, b200_sxm=2.00×, gb300=18.00×, rtx4090_48gb=1.00×, b300_sxm=2.00×, l20=1.00×, rtx4090=1.00×, h100_sxm=1.00×, h200_sxm=1.00×, h800_sxm=1.00×, mi355x=1.00×, rtx_pro_5000=1.00×, rtx5090=1.00×, ascend_950pr=1.00×, rtx_pro_6000=1.00×, vera_rubin=36.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | pcie | nvswitch | pcie | pcie | nvswitch | nvswitch | nvswitch | fullmesh | pcie | pcie | fullmesh | pcie | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | h20=1.00×, gb200=1.00×, mi308x=1.00×, b200_sxm=2.00×, gb300=1.00×, rtx4090_48gb=0.50×, b300_sxm=2.00×, l20=0.50×, rtx4090=0.50×, h100_sxm=1.00×, h200_sxm=1.00×, h800_sxm=1.00×, mi355x=1.00×, rtx_pro_5000=1.00×, rtx5090=1.00×, ascend_950pr=1.00×, rtx_pro_6000=1.00×, vera_rubin=2.00× |

## 端到端对比

| 指标 | h20_96gb | h20 | gb200 | mi308x | b200_sxm | gb300 | rtx4090_48gb | b300_sxm | l20 | rtx4090 | h100_sxm | h200_sxm | h800_sxm | mi355x | rtx_pro_5000 | rtx5090 | ascend_950pr | rtx_pro_6000 | vera_rubin | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **18** | **2** | **16** | **20** | **1** | **19** | **1** | **1** | **4** | **7** | **4** | **14** | **1** | **1** | **3** | **1** | **28** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 8 | 1152 | 16 | 128 | 1280 | 8 | 152 | 8 | 8 | 32 | 56 | 32 | 112 | 8 | 8 | 12 | 8 | 1792 | — |
| TTFT | 3245.863 ms | 3245.863 ms | 4515.016 ms | 4921.008 ms | 4277.001 ms | 4808.508 ms | 4486.674 ms | 4871.657 ms | 5384.253 ms | 4486.674 ms | 2646.616 ms | 4597.002 ms | 3601.753 ms | 4881.296 ms | 3185.863 ms | 2708.898 ms | 4974.205 ms | 2569.768 ms | 2521.227 ms | h20=1.00×, gb200=1.39×, mi308x=1.52×, b200_sxm=1.32×, gb300=1.48×, rtx4090_48gb=1.38×, b300_sxm=1.50×, l20=1.66×, rtx4090=1.38×, h100_sxm=0.82×, h200_sxm=1.42×, h800_sxm=1.11×, mi355x=1.50×, rtx_pro_5000=0.98×, rtx5090=0.83×, ascend_950pr=1.53×, rtx_pro_6000=0.79×, vera_rubin=0.78×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20=—, gb200=—, mi308x=—, b200_sxm=—, gb300=—, rtx4090_48gb=—, b300_sxm=—, l20=—, rtx4090=—, h100_sxm=—, h200_sxm=—, h800_sxm=—, mi355x=—, rtx_pro_5000=—, rtx5090=—, ascend_950pr=—, rtx_pro_6000=—, vera_rubin=—  (越低越好) |
| tokens/s/gpu | 0.308 | 0.308 | 3.987 | 0.406 | 3.741 | 4.159 | 0.223 | 3.900 | 0.186 | 0.223 | 1.511 | 1.523 | 1.111 | 2.868 | 0.314 | 0.369 | 0.603 | 0.389 | 11.106 | h20=1.00×, gb200=12.94×, mi308x=1.32×, b200_sxm=12.15×, gb300=13.50×, rtx4090_48gb=0.72×, b300_sxm=12.66×, l20=0.60×, rtx4090=0.72×, h100_sxm=4.91×, h200_sxm=4.94×, h800_sxm=3.61×, mi355x=9.31×, rtx_pro_5000=1.02×, rtx5090=1.20×, ascend_950pr=1.96×, rtx_pro_6000=1.26×, vera_rubin=36.06×  (越高越好) |
| Σ sol_math(SDK 口径) | 1652.579 ms | 1652.579 ms | 2716.349 ms | 2596.736 ms | 2512.864 ms | 2809.991 ms | 3728.134 ms | 2776.747 ms | 4347.216 ms | 3728.134 ms | 1640.094 ms | 2869.234 ms | 2595.710 ms | 3490.865 ms | 2296.894 ms | 2123.179 ms | 3125.850 ms | 2070.225 ms | 1706.695 ms | h20=1.00×, gb200=1.64×, mi308x=1.57×, b200_sxm=1.52×, gb300=1.70×, rtx4090_48gb=2.26×, b300_sxm=1.68×, l20=2.63×, rtx4090=2.26×, h100_sxm=0.99×, h200_sxm=1.74×, h800_sxm=1.57×, mi355x=2.11×, rtx_pro_5000=1.39×, rtx5090=1.28×, ascend_950pr=1.89×, rtx_pro_6000=1.25×, vera_rubin=1.03×  (越低越好) |
| Σ sol_mem(SDK 口径) | 48.221 ms | 48.221 ms | 271.741 ms | 68.773 ms | 243.325 ms | 301.884 ms | 196.137 ms | 288.540 ms | 228.826 ms | 196.137 ms | 208.383 ms | 249.679 ms | 208.383 ms | 213.182 ms | 102.682 ms | 76.669 ms | 246.843 ms | 86.415 ms | 153.621 ms | h20=1.00×, gb200=5.64×, mi308x=1.43×, b200_sxm=5.05×, gb300=6.26×, rtx4090_48gb=4.07×, b300_sxm=5.98×, l20=4.75×, rtx4090=4.07×, h100_sxm=4.32×, h200_sxm=5.18×, h800_sxm=4.32×, mi355x=4.42×, rtx_pro_5000=2.13×, rtx5090=1.59×, ascend_950pr=5.12×, rtx_pro_6000=1.79×, vera_rubin=3.19×  (越低越好) |
| MFU | 99.28 % | 99.28 % | 95.99 % | 99.30 % | 96.18 % | 95.70 % | 98.67 % | 95.91 % | 98.69 % | 98.67 % | 96.47 % | 97.58 % | 97.74 % | 97.53 % | 98.44 % | 98.74 % | 97.11 % | 98.50 % | 96.30 % | h20=1.00×, gb200=0.97×, mi308x=1.00×, b200_sxm=0.97×, gb300=0.96×, rtx4090_48gb=0.99×, b300_sxm=0.97×, l20=0.99×, rtx4090=0.99×, h100_sxm=0.97×, h200_sxm=0.98×, h800_sxm=0.98×, mi355x=0.98×, rtx_pro_5000=0.99×, rtx5090=0.99×, ascend_950pr=0.98×, rtx_pro_6000=0.99×, vera_rubin=0.97×  (越高越好) |
| MBU | 2.90 % | 2.90 % | 9.60 % | 2.63 % | 9.31 % | 10.28 % | 5.19 % | 9.97 % | 5.19 % | 5.19 % | 12.26 % | 8.49 % | 7.85 % | 5.96 % | 4.40 % | 3.57 % | 7.67 % | 4.11 % | 8.67 % | h20=1.00×, gb200=3.31×, mi308x=0.91×, b200_sxm=3.21×, gb300=3.55×, rtx4090_48gb=1.79×, b300_sxm=3.44×, l20=1.79×, rtx4090=1.79×, h100_sxm=4.23×, h200_sxm=2.93×, h800_sxm=2.71×, mi355x=2.06×, rtx_pro_5000=1.52×, rtx5090=1.23×, ascend_950pr=2.65×, rtx_pro_6000=1.42×, vera_rubin=2.99×  (越高越好) |
| 显存合计 / 容量 | 49.7 / 96 GiB (✅) | 49.7 / 141 GiB (✅) | 289.1 / 185 GiB (✅) | 65.3 / 192 GiB (✅) | 270.8 / 180 GiB (✅) | 320.2 / 278 GiB (✅) | 49.7 / 48 GiB (✅) | 317.5 / 288 GiB (✅) | 49.7 / 48 GiB (✅) | 49.7 / 24 GiB (❌ OOM) | 96.4 / 80 GiB (✅) | 143.2 / 141 GiB (✅) | 96.4 / 80 GiB (✅) | 239.6 / 288 GiB (✅) | 37.2 / 72 GiB (✅) | 37.2 / 32 GiB (✅) | 83.0 / 128 GiB (✅) | 37.2 / 96 GiB (✅) | 444.8 / 288 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20_96gb | h20 | gb200 | mi308x | b200_sxm | gb300 | rtx4090_48gb | b300_sxm | l20 | rtx4090 | h100_sxm | h200_sxm | h800_sxm | mi355x | rtx_pro_5000 | rtx5090 | ascend_950pr | rtx_pro_6000 | vera_rubin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | max_bs=1  TPOT=3245.86ms  tok/s/gpu=78880.0 | max_bs=1  TPOT=3245.86ms  tok/s/gpu=78880.0 | max_bs=18  TPOT=4515.02ms  tok/s/gpu=8164768.0 | — | — | max_bs=2  TPOT=4921.01ms  tok/s/gpu=104032.0 | max_bs=16  TPOT=4277.00ms  tok/s/gpu=957696.0 | max_bs=20  TPOT=4808.51ms  tok/s/gpu=8518240.0 | — | max_bs=1  TPOT=4486.67ms  tok/s/gpu=57056.0 | max_bs=19  TPOT=4871.66ms  tok/s/gpu=998432.0 | — | — | max_bs=4  TPOT=2646.62ms  tok/s/gpu=386912.0 | max_bs=7  TPOT=4597.00ms  tok/s/gpu=389824.0 | max_bs=4  TPOT=3601.75ms  tok/s/gpu=284320.0 | max_bs=14  TPOT=4881.30ms  tok/s/gpu=734240.0 | max_bs=1  TPOT=3185.86ms  tok/s/gpu=80352.0 | max_bs=1  TPOT=2708.90ms  tok/s/gpu=94496.0 | max_bs=3  TPOT=4974.20ms  tok/s/gpu=77184.0 | max_bs=1  TPOT=2569.77ms  tok/s/gpu=99616.0 | max_bs=28  TPOT=2521.23ms  tok/s/gpu=22744480.0 |

## 大类耗时对比

| 算子大类 | h20_96gb | h20 | gb200 | mi308x | b200_sxm | gb300 | rtx4090_48gb | b300_sxm | l20 | rtx4090 | h100_sxm | h200_sxm | h800_sxm | mi355x | rtx_pro_5000 | rtx5090 | ascend_950pr | rtx_pro_6000 | vera_rubin | 差值(vs h20_96gb) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 192.451 ms | 192.451 ms | 1722.138 ms | 467.682 ms | 1530.927 ms | 1913.349 ms | 3074.273 ms | 1817.744 ms | 3443.037 ms | 3074.273 ms | 766.084 ms | 1339.716 ms | 1722.138 ms | 2722.661 ms | 1793.842 ms | 1793.842 ms | 2090.902 ms | 1793.842 ms | 1339.716 ms | 0.000 ms | 1.00× |
| MoE 计算 | 759.056 ms | 759.056 ms | 404.425 ms | 1106.800 ms | 399.432 ms | 299.574 ms | 339.910 ms | 325.252 ms | 470.043 ms | 339.910 ms | 454.359 ms | 795.128 ms | 454.129 ms | 312.490 ms | 204.627 ms | 133.898 ms | 421.276 ms | 112.340 ms | 125.821 ms | 0.000 ms | 1.00× |
| Attention | 395.342 ms | 395.342 ms | 421.276 ms | 576.459 ms | 416.075 ms | 468.084 ms | 177.037 ms | 494.089 ms | 244.814 ms | 177.037 ms | 236.645 ms | 414.129 ms | 236.526 ms | 325.511 ms | 213.153 ms | 139.644 ms | 438.829 ms | 117.021 ms | 187.234 ms | 0.000 ms | 1.00× |
| GEMM | 305.731 ms | 305.731 ms | 172.145 ms | 445.795 ms | 168.552 ms | 133.020 ms | 138.834 ms | 142.181 ms | 190.549 ms | 138.834 ms | 184.608 ms | 320.260 ms | 184.519 ms | 133.091 ms | 85.272 ms | 55.795 ms | 176.271 ms | 47.883 ms | 57.338 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 11.916 ms | 11.916 ms | 109.928 ms | 18.437 ms | 97.714 ms | 122.143 ms | 48.469 ms | 116.036 ms | 56.548 ms | 48.469 ms | 58.337 ms | 71.250 ms | 58.337 ms | 85.500 ms | 36.352 ms | 27.143 ms | 91.607 ms | 30.593 ms | 62.182 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **0.3**,`h20` = **0.3**,后者高 **1.00×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TTFT?

| 算子大类 | `h20_96gb` ms(占比) | `h20` ms(占比) |
|---|---|---|
| MoE 计算 | 759.056  (45.6%) | 759.056  (45.6%) |
| Attention | 395.342  (23.8%) | 395.342  (23.8%) |
| GEMM | 305.731  (18.4%) | 305.731  (18.4%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 192.451  (11.6%) | 192.451  (11.6%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **MoE 计算**(`h20_96gb` 耗 **759.06 ms**,占 46%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 759.06 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **Attention**(`h20_96gb` 耗 **395.34 ms**,占 24%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 395.34 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20_96gb` 耗 **305.73 ms**,占 18%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 305.73 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3245.863 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **78880.0** |
| prefill tokens/s(单 prefill worker) | 78880.0 |
| seq/s(请求速率) | 2.465 |
| seq/s/gpu | 0.3080 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.308 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 3.78 |
| 激活 activations | 11.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **49.71** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 3245.863 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1652.579 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 48.221 ms |
| MFU(Σ sol_math / 每步实测) | 99.28% |
| MBU(Σ sol_mem / 每步实测)  | 2.90% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **49.71** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 759.056 | 45.6% | 1 |
| Attention | 395.342 | 23.8% | 5 |
| GEMM | 305.731 | 18.4% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 192.451 | 11.6% | 1 |
| Elementwise / Norm | 11.916 | 0.7% | 3 |
| **合计** | **1664.495** | 100.0% | 13 |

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


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3245.863 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **78880.0** |
| prefill tokens/s(单 prefill worker) | 78880.0 |
| seq/s(请求速率) | 2.465 |
| seq/s/gpu | 0.3080 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.308 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 3.78 |
| 激活 activations | 11.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **49.71** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 3245.863 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1652.579 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 48.221 ms |
| MFU(Σ sol_math / 每步实测) | 99.28% |
| MBU(Σ sol_mem / 每步实测)  | 2.90% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **49.71** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 759.056 | 45.6% | 1 |
| Attention | 395.342 | 23.8% | 5 |
| GEMM | 305.731 | 18.4% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 192.451 | 11.6% | 1 |
| Elementwise / Norm | 11.916 | 0.7% | 3 |
| **合计** | **1664.495** | 100.0% | 13 |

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


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**18**

### 在 max_bs=18 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4515.016 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **8164768.0** |
| prefill tokens/s(单 prefill worker) | 8164768.0 |
| seq/s(请求速率) | 255.149 |
| seq/s/gpu | 3.9870 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.987 |

### 在 max_bs=18 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 68.12 |
| 激活 activations | 212.26 |
| NCCL / 其他       | 4.20 |
| **合计**          | **289.08** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=18 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=18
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
| TTFT(单请求 prefill) | 4515.016 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 4.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2716.349 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 271.741 ms |
| MFU(Σ sol_math / 每步实测) | 95.99% |
| MBU(Σ sol_mem / 每步实测)  | 9.60% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 68.12 |
| 激活 activations  | 212.26 |
| NCCL / 其他        | 4.20 |
| **合计**           | **289.08** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1722.138 | 60.9% | 1 |
| Attention | 421.276 | 14.9% | 5 |
| MoE 计算 | 404.425 | 14.3% | 1 |
| GEMM | 172.145 | 6.1% | 3 |
| Elementwise / Norm | 109.928 | 3.9% | 3 |
| **合计** | **2829.912** | 100.0% | 13 |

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


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4921.008 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **104032.0** |
| prefill tokens/s(单 prefill worker) | 104032.0 |
| seq/s(请求速率) | 3.251 |
| seq/s/gpu | 0.4060 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.406 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 7.57 |
| 激活 activations | 23.58 |
| NCCL / 其他       | 4.20 |
| **合计**          | **65.29** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 4921.008 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2596.736 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 68.773 ms |
| MFU(Σ sol_math / 每步实测) | 99.30% |
| MBU(Σ sol_mem / 每步实测)  | 2.63% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **65.29** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1106.800 | 42.3% | 1 |
| Attention | 576.459 | 22.0% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 467.682 | 17.9% | 1 |
| GEMM | 445.795 | 17.0% | 3 |
| Elementwise / Norm | 18.437 | 0.7% | 3 |
| **合计** | **2615.173** | 100.0% | 13 |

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


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**16**

### 在 max_bs=16 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4277.001 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **957696.0** |
| prefill tokens/s(单 prefill worker) | 957696.0 |
| seq/s(请求速率) | 29.928 |
| seq/s/gpu | 3.7410 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.741 |

### 在 max_bs=16 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 60.55 |
| 激活 activations | 188.67 |
| NCCL / 其他       | 4.20 |
| **合计**          | **270.80** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=16 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=16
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
| TTFT(单请求 prefill) | 4277.001 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2512.864 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 243.325 ms |
| MFU(Σ sol_math / 每步实测) | 96.18% |
| MBU(Σ sol_mem / 每步实测)  | 9.31% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 60.55 |
| 激活 activations  | 188.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **270.80** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1530.927 | 58.6% | 1 |
| Attention | 416.075 | 15.9% | 5 |
| MoE 计算 | 399.432 | 15.3% | 1 |
| GEMM | 168.552 | 6.5% | 3 |
| Elementwise / Norm | 97.714 | 3.7% | 3 |
| **合计** | **2612.701** | 100.0% | 13 |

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


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**20**

### 在 max_bs=20 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4808.508 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **8518240.0** |
| prefill tokens/s(单 prefill worker) | 8518240.0 |
| seq/s(请求速率) | 266.195 |
| seq/s/gpu | 4.1590 |
| tokens/s/gpu(SDK 口径,仅首 token) | 4.159 |

### 在 max_bs=20 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 75.69 |
| 激活 activations | 235.84 |
| NCCL / 其他       | 4.20 |
| **合计**          | **320.23** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=20 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=20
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
| TTFT(单请求 prefill) | 4808.508 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 4.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2809.991 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 301.884 ms |
| MFU(Σ sol_math / 每步实测) | 95.70% |
| MBU(Σ sol_mem / 每步实测)  | 10.28% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 75.69 |
| 激活 activations  | 235.84 |
| NCCL / 其他        | 4.20 |
| **合计**           | **320.23** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1913.349 | 65.2% | 1 |
| Attention | 468.084 | 15.9% | 5 |
| MoE 计算 | 299.574 | 10.2% | 1 |
| GEMM | 133.020 | 4.5% | 3 |
| Elementwise / Norm | 122.143 | 4.2% | 3 |
| **合计** | **2936.170** | 100.0% | 13 |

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


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4486.674 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **57056.0** |
| prefill tokens/s(单 prefill worker) | 57056.0 |
| seq/s(请求速率) | 1.783 |
| seq/s/gpu | 0.2230 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.223 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 3.78 |
| 激活 activations | 11.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **49.71** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 4486.674 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3728.134 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 196.137 ms |
| MFU(Σ sol_math / 每步实测) | 98.67% |
| MBU(Σ sol_mem / 每步实测)  | 5.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **49.71** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3074.273 | 81.4% | 1 |
| MoE 计算 | 339.910 | 9.0% | 1 |
| Attention | 177.037 | 4.7% | 5 |
| GEMM | 138.834 | 3.7% | 3 |
| Elementwise / Norm | 48.469 | 1.3% | 3 |
| **合计** | **3778.523** | 100.0% | 13 |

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


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**19**

### 在 max_bs=19 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4871.657 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **998432.0** |
| prefill tokens/s(单 prefill worker) | 998432.0 |
| seq/s(请求速率) | 31.201 |
| seq/s/gpu | 3.9000 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.900 |

### 在 max_bs=19 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 71.90 |
| 激活 activations | 224.05 |
| NCCL / 其他       | 4.20 |
| **合计**          | **317.53** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=19 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=19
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
| TTFT(单请求 prefill) | 4871.657 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2776.747 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 288.540 ms |
| MFU(Σ sol_math / 每步实测) | 95.91% |
| MBU(Σ sol_mem / 每步实测)  | 9.97% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 71.90 |
| 激活 activations  | 224.05 |
| NCCL / 其他        | 4.20 |
| **合计**           | **317.53** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1817.744 | 62.8% | 1 |
| Attention | 494.089 | 17.1% | 5 |
| MoE 计算 | 325.252 | 11.2% | 1 |
| GEMM | 142.181 | 4.9% | 3 |
| Elementwise / Norm | 116.036 | 4.0% | 3 |
| **合计** | **2895.301** | 100.0% | 13 |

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


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 5384.253 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4347.216 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 228.826 ms |
| MFU(Σ sol_math / 每步实测) | 98.69% |
| MBU(Σ sol_mem / 每步实测)  | 5.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **49.71** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3443.037 | 78.2% | 1 |
| MoE 计算 | 470.043 | 10.7% | 1 |
| Attention | 244.814 | 5.6% | 5 |
| GEMM | 190.549 | 4.3% | 3 |
| Elementwise / Norm | 56.548 | 1.3% | 3 |
| **合计** | **4404.991** | 100.0% | 13 |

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


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 4486.674 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3728.134 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 196.137 ms |
| MFU(Σ sol_math / 每步实测) | 98.67% |
| MBU(Σ sol_mem / 每步实测)  | 5.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **49.71** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3074.273 | 81.4% | 1 |
| MoE 计算 | 339.910 | 9.0% | 1 |
| Attention | 177.037 | 4.7% | 5 |
| GEMM | 138.834 | 3.7% | 3 |
| Elementwise / Norm | 48.469 | 1.3% | 3 |
| **合计** | **3778.523** | 100.0% | 13 |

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


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2646.616 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **386912.0** |
| prefill tokens/s(单 prefill worker) | 386912.0 |
| seq/s(请求速率) | 12.091 |
| seq/s/gpu | 1.5110 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.511 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 15.14 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **96.44** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=4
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
| TTFT(单请求 prefill) | 2646.616 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1640.094 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 208.383 ms |
| MFU(Σ sol_math / 每步实测) | 96.47% |
| MBU(Σ sol_mem / 每步实测)  | 12.26% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 15.14 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **96.44** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 766.084 | 45.1% | 1 |
| MoE 计算 | 454.359 | 26.7% | 1 |
| Attention | 236.645 | 13.9% | 5 |
| GEMM | 184.608 | 10.9% | 3 |
| Elementwise / Norm | 58.337 | 3.4% | 3 |
| **合计** | **1700.033** | 100.0% | 13 |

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

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**7**

### 在 max_bs=7 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4597.002 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **389824.0** |
| prefill tokens/s(单 prefill worker) | 389824.0 |
| seq/s(请求速率) | 12.182 |
| seq/s/gpu | 1.5230 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.523 |

### 在 max_bs=7 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 26.49 |
| 激活 activations | 82.54 |
| NCCL / 其他       | 4.20 |
| **合计**          | **143.17** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=7 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=7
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
| TTFT(单请求 prefill) | 4597.002 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2869.234 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 249.679 ms |
| MFU(Σ sol_math / 每步实测) | 97.58% |
| MBU(Σ sol_mem / 每步实测)  | 8.49% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 26.49 |
| 激活 activations  | 82.54 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.17** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1339.716 | 45.6% | 1 |
| MoE 计算 | 795.128 | 27.0% | 1 |
| Attention | 414.129 | 14.1% | 5 |
| GEMM | 320.260 | 10.9% | 3 |
| Elementwise / Norm | 71.250 | 2.4% | 3 |
| **合计** | **2940.484** | 100.0% | 13 |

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

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3601.753 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **284320.0** |
| prefill tokens/s(单 prefill worker) | 284320.0 |
| seq/s(请求速率) | 8.885 |
| seq/s/gpu | 1.1110 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.111 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 15.14 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **96.44** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=4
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
| TTFT(单请求 prefill) | 3601.753 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2595.710 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 208.383 ms |
| MFU(Σ sol_math / 每步实测) | 97.74% |
| MBU(Σ sol_mem / 每步实测)  | 7.85% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 15.14 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **96.44** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1722.138 | 64.8% | 1 |
| MoE 计算 | 454.129 | 17.1% | 1 |
| Attention | 236.526 | 8.9% | 5 |
| GEMM | 184.519 | 6.9% | 3 |
| Elementwise / Norm | 58.337 | 2.2% | 3 |
| **合计** | **2655.649** | 100.0% | 13 |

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


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**14**

### 在 max_bs=14 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4881.296 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **734240.0** |
| prefill tokens/s(单 prefill worker) | 734240.0 |
| seq/s(请求速率) | 22.945 |
| seq/s/gpu | 2.8680 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.868 |

### 在 max_bs=14 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 52.98 |
| 激活 activations | 165.09 |
| NCCL / 其他       | 4.20 |
| **合计**          | **239.65** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=14 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=14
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
| TTFT(单请求 prefill) | 4881.296 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3490.865 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 213.182 ms |
| MFU(Σ sol_math / 每步实测) | 97.53% |
| MBU(Σ sol_mem / 每步实测)  | 5.96% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 52.98 |
| 激活 activations  | 165.09 |
| NCCL / 其他        | 4.20 |
| **合计**           | **239.65** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2722.661 | 76.1% | 1 |
| Attention | 325.511 | 9.1% | 5 |
| MoE 计算 | 312.490 | 8.7% | 1 |
| GEMM | 133.091 | 3.7% | 3 |
| Elementwise / Norm | 85.500 | 2.4% | 3 |
| **合计** | **3579.252** | 100.0% | 13 |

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

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3185.863 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **80352.0** |
| prefill tokens/s(单 prefill worker) | 80352.0 |
| seq/s(请求速率) | 2.511 |
| seq/s/gpu | 0.3140 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.314 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 3.78 |
| 激活 activations | 11.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **37.16** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 3185.863 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2296.894 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 102.682 ms |
| MFU(Σ sol_math / 每步实测) | 98.44% |
| MBU(Σ sol_mem / 每步实测)  | 4.40% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **37.16** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1793.842 | 76.9% | 1 |
| Attention | 213.153 | 9.1% | 5 |
| MoE 计算 | 204.627 | 8.8% | 1 |
| GEMM | 85.272 | 3.7% | 3 |
| Elementwise / Norm | 36.352 | 1.6% | 3 |
| **合计** | **2333.246** | 100.0% | 13 |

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


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2708.898 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **94496.0** |
| prefill tokens/s(单 prefill worker) | 94496.0 |
| seq/s(请求速率) | 2.953 |
| seq/s/gpu | 0.3690 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.369 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 3.78 |
| 激活 activations | 11.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **37.16** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 2708.898 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2123.179 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 76.669 ms |
| MFU(Σ sol_math / 每步实测) | 98.74% |
| MBU(Σ sol_mem / 每步实测)  | 3.57% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **37.16** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1793.842 | 83.4% | 1 |
| Attention | 139.644 | 6.5% | 5 |
| MoE 计算 | 133.898 | 6.2% | 1 |
| GEMM | 55.795 | 2.6% | 3 |
| Elementwise / Norm | 27.143 | 1.3% | 3 |
| **合计** | **2150.322** | 100.0% | 13 |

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

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4974.205 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **77184.0** |
| prefill tokens/s(单 prefill worker) | 77184.0 |
| seq/s(请求速率) | 2.412 |
| seq/s/gpu | 0.6030 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.603 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 32.09 |
| KV cache         | 11.35 |
| 激活 activations | 35.38 |
| NCCL / 其他       | 4.20 |
| **合计**          | **83.02** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=32000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4974.205 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3125.850 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 246.843 ms |
| MFU(Σ sol_math / 每步实测) | 97.11% |
| MBU(Σ sol_mem / 每步实测)  | 7.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 32.09 |
| KV cache          | 11.35 |
| 激活 activations  | 35.38 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.02** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2090.902 | 65.0% | 1 |
| Attention | 438.829 | 13.6% | 5 |
| MoE 计算 | 421.276 | 13.1% | 1 |
| GEMM | 176.271 | 5.5% | 3 |
| Elementwise / Norm | 91.607 | 2.8% | 3 |
| **合计** | **3218.885** | 100.0% | 13 |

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


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2569.768 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **99616.0** |
| prefill tokens/s(单 prefill worker) | 99616.0 |
| seq/s(请求速率) | 3.113 |
| seq/s/gpu | 0.3890 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.389 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 3.78 |
| 激活 activations | 11.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **37.16** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 2569.768 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2070.225 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 86.415 ms |
| MFU(Σ sol_math / 每步实测) | 98.50% |
| MBU(Σ sol_mem / 每步实测)  | 4.11% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **37.16** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1793.842 | 85.4% | 1 |
| Attention | 117.021 | 5.6% | 5 |
| MoE 计算 | 112.340 | 5.3% | 1 |
| GEMM | 47.883 | 2.3% | 3 |
| Elementwise / Norm | 30.593 | 1.5% | 3 |
| **合计** | **2101.680** | 100.0% | 13 |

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

## TTFT SLO 扫描:`vera_rubin` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**28**

### 在 max_bs=28 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2521.227 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **22744480.0** |
| prefill tokens/s(单 prefill worker) | 22744480.0 |
| seq/s(请求速率) | 710.765 |
| seq/s/gpu | 11.1060 |
| tokens/s/gpu(SDK 口径,仅首 token) | 11.106 |

### 在 max_bs=28 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 105.96 |
| 激活 activations | 330.18 |
| NCCL / 其他       | 4.20 |
| **合计**          | **444.84** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=28 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=28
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
| TTFT(单请求 prefill) | 2521.227 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 11.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1706.695 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 153.621 ms |
| MFU(Σ sol_math / 每步实测) | 96.30% |
| MBU(Σ sol_mem / 每步实测)  | 8.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 105.96 |
| 激活 activations  | 330.18 |
| NCCL / 其他        | 4.20 |
| **合计**           | **444.84** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1339.716 | 75.6% | 1 |
| Attention | 187.234 | 10.6% | 5 |
| MoE 计算 | 125.821 | 7.1% | 1 |
| Elementwise / Norm | 62.182 | 3.5% | 3 |
| GEMM | 57.338 | 3.2% | 3 |
| **合计** | **1772.291** | 100.0% | 13 |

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

# 系统对比总览

## 硬件规格对比

| 指标 | h20_96gb | h20 | b200_sxm | b300_sxm | gb300 | h800_sxm | ascend_950pr | h200_sxm | l20 | gb200 | h100_sxm | rtx4090_48gb | rtx_pro_6000 | rtx4090 | mi355x | rtx_pro_5000 | vera_rubin | rtx5090 | mi308x | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 96 GiB | 141 GiB | 180 GiB | 288 GiB | 278 GiB | 80 GiB | 128 GiB | 141 GiB | 48 GiB | 185 GiB | 80 GiB | 48 GiB | 96 GiB | 24 GiB | 288 GiB | 72 GiB | 288 GiB | 32 GiB | 192 GiB | h20=1.47×, b200_sxm=1.88×, b300_sxm=3.00×, gb300=2.89×, h800_sxm=0.83×, ascend_950pr=1.33×, h200_sxm=1.47×, l20=0.50×, gb200=1.93×, h100_sxm=0.83×, rtx4090_48gb=0.50×, rtx_pro_6000=1.00×, rtx4090=0.25×, mi355x=3.00×, rtx_pro_5000=0.75×, vera_rubin=3.00×, rtx5090=0.33×, mi308x=2.00× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 1.6 TB/s | 4.8 TB/s | 0.9 TB/s | 8.0 TB/s | 3.4 TB/s | 1.0 TB/s | 1.6 TB/s | 1.0 TB/s | 8.0 TB/s | 1.3 TB/s | 22.0 TB/s | 1.8 TB/s | 5.3 TB/s | h20=1.00×, b200_sxm=1.95×, b300_sxm=1.95×, gb300=1.95×, h800_sxm=0.82×, ascend_950pr=0.39×, h200_sxm=1.17×, l20=0.21×, gb200=1.95×, h100_sxm=0.82×, rtx4090_48gb=0.25×, rtx_pro_6000=0.39×, rtx4090=0.25×, mi355x=1.95×, rtx_pro_5000=0.33×, vera_rubin=5.37×, rtx5090=0.44×, mi308x=1.29× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 425 TFLOPS | 989 TFLOPS | 239 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 330 TFLOPS | 468 TFLOPS | 330 TFLOPS | 2517 TFLOPS | 274 TFLOPS | 8750 TFLOPS | 419 TFLOPS | 203 TFLOPS | h20=1.00×, b200_sxm=15.20×, b300_sxm=15.20×, gb300=16.89×, h800_sxm=6.68×, ascend_950pr=2.87×, h200_sxm=6.68×, l20=1.61×, gb200=16.89×, h100_sxm=6.68×, rtx4090_48gb=2.23×, rtx_pro_6000=3.16×, rtx4090=2.23×, mi355x=17.00×, rtx_pro_5000=1.85×, vera_rubin=59.12×, rtx5090=2.83×, mi308x=1.37× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 1979 TFLOPS | 800 TFLOPS | 1978 TFLOPS | 478 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 661 TFLOPS | 1000 TFLOPS | 661 TFLOPS | 5033 TFLOPS | 549 TFLOPS | 17500 TFLOPS | 838 TFLOPS | 406 TFLOPS | h20=1.00×, b200_sxm=15.20×, b300_sxm=15.20×, gb300=16.89×, h800_sxm=6.69×, ascend_950pr=2.70×, h200_sxm=6.68×, l20=1.61×, gb200=16.89×, h100_sxm=6.68×, rtx4090_48gb=2.23×, rtx_pro_6000=3.38×, rtx4090=2.23×, mi355x=17.00×, rtx_pro_5000=1.85×, vera_rubin=59.12×, rtx5090=2.83×, mi308x=1.37× |
| FP4 TFLOPS | — | — | 9000 TFLOPS | 13125 TFLOPS | 15000 TFLOPS | — | 1600 TFLOPS | — | — | 10000 TFLOPS | — | — | 2000 TFLOPS | — | 10066 TFLOPS | 1098 TFLOPS | 50000 TFLOPS | 1678 TFLOPS | — | h20=—, b200_sxm=—, b300_sxm=—, gb300=—, h800_sxm=—, ascend_950pr=—, h200_sxm=—, l20=—, gb200=—, h100_sxm=—, rtx4090_48gb=—, rtx_pro_6000=—, rtx4090=—, mi355x=—, rtx_pro_5000=—, vera_rubin=—, rtx5090=—, mi308x=— |
| TDP | 500 W | 400 W | 1000 W | 1400 W | 1400 W | 700 W | 600 W | 700 W | 275 W | 1200 W | 700 W | 450 W | 600 W | 450 W | 750 W | 250 W | 1600 W | 575 W | 650 W | h20=0.80×, b200_sxm=2.00×, b300_sxm=2.80×, gb300=2.80×, h800_sxm=1.40×, ascend_950pr=1.20×, h200_sxm=1.40×, l20=0.55×, gb200=2.40×, h100_sxm=1.40×, rtx4090_48gb=0.90×, rtx_pro_6000=1.20×, rtx4090=0.90×, mi355x=1.50×, rtx_pro_5000=0.50×, vera_rubin=3.20×, rtx5090=1.15×, mi308x=1.30× |
| SM 架构版本 | 90 | 90 | 100 | 103 | 103 | 90 | 0 | 90 | 89 | 100 | 90 | 89 | 100 | 89 | 0 | 100 | 110 | 100 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 200 GB/s | 150 GB/s | 450 GB/s | 25 GB/s | 900 GB/s | 450 GB/s | 28 GB/s | 48 GB/s | 28 GB/s | 538 GB/s | 48 GB/s | 1800 GB/s | 48 GB/s | 448 GB/s | h20=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb300=2.00×, h800_sxm=0.44×, ascend_950pr=0.33×, h200_sxm=1.00×, l20=0.06×, gb200=2.00×, h100_sxm=1.00×, rtx4090_48gb=0.06×, rtx_pro_6000=0.11×, rtx4090=0.06×, mi355x=1.19×, rtx_pro_5000=0.11×, vera_rubin=4.00×, rtx5090=0.11×, mi308x=1.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 100 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 50 GB/s | 50 GB/s | h20=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb300=18.00×, h800_sxm=1.00×, ascend_950pr=1.00×, h200_sxm=1.00×, l20=1.00×, gb200=18.00×, h100_sxm=1.00×, rtx4090_48gb=1.00×, rtx_pro_6000=1.00×, rtx4090=1.00×, mi355x=1.00×, rtx_pro_5000=1.00×, vera_rubin=36.00×, rtx5090=1.00×, mi308x=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | pcie | nvswitch | nvswitch | pcie | pcie | pcie | fullmesh | pcie | nvswitch | pcie | fullmesh | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | h20=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb300=1.00×, h800_sxm=1.00×, ascend_950pr=1.00×, h200_sxm=1.00×, l20=0.50×, gb200=1.00×, h100_sxm=1.00×, rtx4090_48gb=0.50×, rtx_pro_6000=1.00×, rtx4090=0.50×, mi355x=1.00×, rtx_pro_5000=1.00×, vera_rubin=2.00×, rtx5090=1.00×, mi308x=1.00× |

## 端到端对比

| 指标 | h20_96gb | h20 | b200_sxm | b300_sxm | gb300 | h800_sxm | ascend_950pr | h200_sxm | l20 | gb200 | h100_sxm | rtx4090_48gb | rtx_pro_6000 | rtx4090 | mi355x | rtx_pro_5000 | vera_rubin | rtx5090 | mi308x | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **6** | **6** | **6** | **2** | **1** | **2** | **1** | **6** | **2** | **1** | **1** | **1** | **5** | **1** | **14** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 8 | 48 | 48 | 384 | 16 | 4 | 16 | 8 | 384 | 16 | 8 | 8 | 8 | 40 | 8 | 896 | 8 | 8 | — |
| TTFT | 10443.899 ms | 10443.899 ms | 4768.345 ms | 4637.579 ms | 4289.859 ms | 4784.382 ms | 4779.335 ms | 3810.616 ms | 13215.286 ms | 4414.682 ms | 3829.842 ms | 10742.370 ms | 6308.442 ms | 10742.370 ms | 4649.536 ms | 8502.014 ms | 3457.395 ms | 6812.986 ms | 7803.300 ms | h20=1.00×, b200_sxm=0.46×, b300_sxm=0.44×, gb300=0.41×, h800_sxm=0.46×, ascend_950pr=0.46×, h200_sxm=0.36×, l20=1.27×, gb200=0.42×, h100_sxm=0.37×, rtx4090_48gb=1.03×, rtx_pro_6000=0.60×, rtx4090=1.03×, mi355x=0.45×, rtx_pro_5000=0.81×, vera_rubin=0.33×, rtx5090=0.65×, mi308x=0.75×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20=—, b200_sxm=—, b300_sxm=—, gb300=—, h800_sxm=—, ascend_950pr=—, h200_sxm=—, l20=—, gb200=—, h100_sxm=—, rtx4090_48gb=—, rtx_pro_6000=—, rtx4090=—, mi355x=—, rtx_pro_5000=—, vera_rubin=—, rtx5090=—, mi308x=—  (越低越好) |
| tokens/s/gpu | 0.096 | 0.096 | 1.258 | 1.294 | 1.399 | 0.418 | 0.209 | 0.525 | 0.076 | 1.359 | 0.522 | 0.093 | 0.159 | 0.093 | 1.075 | 0.118 | 4.049 | 0.147 | 0.128 | h20=1.00×, b200_sxm=13.10×, b300_sxm=13.48×, gb300=14.57×, h800_sxm=4.35×, ascend_950pr=2.18×, h200_sxm=5.47×, l20=0.79×, gb200=14.16×, h100_sxm=5.44×, rtx4090_48gb=0.97×, rtx_pro_6000=1.66×, rtx4090=0.97×, mi355x=11.20×, rtx_pro_5000=1.23×, vera_rubin=42.18×, rtx5090=1.53×, mi308x=1.33×  (越高越好) |
| Σ sol_math(SDK 口径) | 4094.601 ms | 4094.601 ms | 2197.014 ms | 2066.248 ms | 1967.341 ms | 2832.235 ms | 2376.866 ms | 1876.739 ms | 9182.820 ms | 2092.164 ms | 1876.739 ms | 7809.101 ms | 4373.253 ms | 7809.101 ms | 2726.337 ms | 5018.855 ms | 1893.928 ms | 4524.404 ms | 3173.194 ms | h20=1.00×, b200_sxm=0.54×, b300_sxm=0.50×, gb300=0.48×, h800_sxm=0.69×, ascend_950pr=0.58×, h200_sxm=0.46×, l20=2.24×, gb200=0.51×, h100_sxm=0.46×, rtx4090_48gb=1.91×, rtx_pro_6000=1.07×, rtx4090=1.91×, mi355x=0.67×, rtx_pro_5000=1.23×, vera_rubin=0.46×, rtx5090=1.10×, mi308x=0.77×  (越低越好) |
| Σ sol_mem(SDK 口径) | 88.902 ms | 88.902 ms | 183.039 ms | 183.039 ms | 181.311 ms | 208.383 ms | 171.485 ms | 145.434 ms | 421.873 ms | 181.311 ms | 208.383 ms | 361.605 ms | 161.915 ms | 361.605 ms | 152.895 ms | 192.394 ms | 153.621 ms | 143.654 ms | 68.773 ms | h20=1.00×, b200_sxm=2.06×, b300_sxm=2.06×, gb300=2.04×, h800_sxm=2.34×, ascend_950pr=1.93×, h200_sxm=1.64×, l20=4.75×, gb200=2.04×, h100_sxm=2.34×, rtx4090_48gb=4.07×, rtx_pro_6000=1.82×, rtx4090=4.07×, mi355x=1.72×, rtx_pro_5000=2.16×, vera_rubin=1.73×, rtx5090=1.62×, mi308x=0.77×  (越低越好) |
| MFU | 99.42 % | 99.42 % | 96.70 % | 96.50 % | 96.29 % | 97.93 % | 97.46 % | 97.88 % | 98.76 % | 96.51 % | 96.91 % | 98.73 % | 98.58 % | 98.73 % | 97.74 % | 98.57 % | 96.65 % | 98.81 % | 99.42 % | h20=1.00×, b200_sxm=0.97×, b300_sxm=0.97×, gb300=0.97×, h800_sxm=0.98×, ascend_950pr=0.98×, h200_sxm=0.98×, l20=0.99×, gb200=0.97×, h100_sxm=0.97×, rtx4090_48gb=0.99×, rtx_pro_6000=0.99×, rtx4090=0.99×, mi355x=0.98×, rtx_pro_5000=0.99×, vera_rubin=0.97×, rtx5090=0.99×, mi308x=1.00×  (越高越好) |
| MBU | 2.16 % | 2.16 % | 8.06 % | 8.55 % | 8.87 % | 7.21 % | 7.03 % | 7.58 % | 4.54 % | 8.36 % | 10.76 % | 4.57 % | 3.65 % | 4.57 % | 5.48 % | 3.78 % | 7.84 % | 3.14 % | 2.15 % | h20=1.00×, b200_sxm=3.73×, b300_sxm=3.96×, gb300=4.11×, h800_sxm=3.34×, ascend_950pr=3.26×, h200_sxm=3.51×, l20=2.10×, gb200=3.87×, h100_sxm=4.98×, rtx4090_48gb=2.12×, rtx_pro_6000=1.69×, rtx4090=2.12×, mi355x=2.54×, rtx_pro_5000=1.75×, vera_rubin=3.63×, rtx5090=1.45×, mi308x=1.00×  (越高越好) |
| 显存合计 / 容量 | 65.3 / 96 GiB (✅) | 65.3 / 141 GiB (✅) | 208.5 / 180 GiB (✅) | 208.5 / 288 GiB (✅) | 195.6 / 278 GiB (✅) | 96.4 / 80 GiB (✅) | 67.4 / 128 GiB (✅) | 96.4 / 141 GiB (✅) | 65.3 / 48 GiB (❌ OOM) | 195.6 / 185 GiB (✅) | 96.4 / 80 GiB (✅) | 65.3 / 48 GiB (❌ OOM) | 52.7 / 96 GiB (✅) | 65.3 / 24 GiB (❌ OOM) | 177.3 / 288 GiB (✅) | 52.7 / 72 GiB (✅) | 444.8 / 288 GiB (✅) | 52.7 / 32 GiB (❌ OOM) | 65.3 / 192 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20_96gb | h20 | b200_sxm | b300_sxm | gb300 | h800_sxm | ascend_950pr | h200_sxm | l20 | gb200 | h100_sxm | rtx4090_48gb | rtx_pro_6000 | rtx4090 | mi355x | rtx_pro_5000 | vera_rubin | rtx5090 | mi308x |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | max_bs=6  TPOT=4768.35ms  tok/s/gpu=644224.0 | — | — | max_bs=6  TPOT=4637.58ms  tok/s/gpu=662400.0 | — | max_bs=6  TPOT=4289.86ms  tok/s/gpu=5728832.0 | max_bs=2  TPOT=4784.38ms  tok/s/gpu=214016.0 | max_bs=1  TPOT=4779.34ms  tok/s/gpu=53568.0 | max_bs=2  TPOT=3810.62ms  tok/s/gpu=268736.0 | — | max_bs=6  TPOT=4414.68ms  tok/s/gpu=5566848.0 | max_bs=2  TPOT=3829.84ms  tok/s/gpu=267392.0 | — | — | — | max_bs=5  TPOT=4649.54ms  tok/s/gpu=550592.0 | — | max_bs=14  TPOT=3457.39ms  tok/s/gpu=16585920.0 | — | — |

## 大类耗时对比

| 算子大类 | h20_96gb | h20 | b200_sxm | b300_sxm | gb300 | h800_sxm | ascend_950pr | h200_sxm | l20 | gb200 | h100_sxm | rtx4090_48gb | rtx_pro_6000 | rtx4090 | mi355x | rtx_pro_5000 | vera_rubin | rtx5090 | mi308x | 差值(vs h20_96gb) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 383.662 ms | 383.662 ms | 1148.506 ms | 1148.506 ms | 1148.506 ms | 1722.138 ms | 1394.348 ms | 766.084 ms | 6884.833 ms | 1148.506 ms | 766.084 ms | 6147.305 ms | 3586.445 ms | 6147.305 ms | 1945.112 ms | 3586.445 ms | 1339.716 ms | 3586.445 ms | 467.682 ms | 0.000 ms | 1.00× |
| Attention | 1581.366 ms | 1581.366 ms | 624.112 ms | 624.112 ms | 561.701 ms | 473.051 ms | 585.106 ms | 473.291 ms | 979.256 ms | 561.701 ms | 473.291 ms | 708.146 ms | 468.085 ms | 708.146 ms | 465.015 ms | 852.613 ms | 374.467 ms | 558.573 ms | 1152.917 ms | 0.000 ms | 1.00× |
| MoE 计算 | 1518.111 ms | 1518.111 ms | 299.574 ms | 205.422 ms | 179.744 ms | 454.129 ms | 280.851 ms | 454.359 ms | 940.086 ms | 269.617 ms | 454.359 ms | 679.820 ms | 224.680 ms | 679.820 ms | 223.207 ms | 409.254 ms | 125.821 ms | 267.796 ms | 1106.800 ms | 0.000 ms | 1.00× |
| GEMM | 611.462 ms | 611.462 ms | 126.417 ms | 89.803 ms | 79.817 ms | 184.519 ms | 117.534 ms | 183.006 ms | 380.986 ms | 114.767 ms | 184.608 ms | 277.572 ms | 95.706 ms | 277.572 ms | 95.068 ms | 170.543 ms | 57.338 ms | 111.590 ms | 445.795 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 23.833 ms | 23.833 ms | 73.286 ms | 73.286 ms | 73.286 ms | 58.337 ms | 61.071 ms | 40.714 ms | 113.095 ms | 73.286 ms | 58.337 ms | 96.939 ms | 61.186 ms | 96.939 ms | 61.071 ms | 72.704 ms | 62.182 ms | 54.286 ms | 18.437 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **0.1**,`h20` = **0.1**,后者高 **1.00×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TTFT?

| 算子大类 | `h20_96gb` ms(占比) | `h20` ms(占比) |
|---|---|---|
| Attention | 1581.366  (38.4%) | 1581.366  (38.4%) |
| MoE 计算 | 1518.111  (36.9%) | 1518.111  (36.9%) |
| GEMM | 611.462  (14.8%) | 611.462  (14.8%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 383.662  (9.3%) | 383.662  (9.3%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **1581.37 ms**,占 38%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 1581.37 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20_96gb` 耗 **1518.11 ms**,占 37%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 1518.11 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20_96gb` 耗 **611.46 ms**,占 15%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 611.46 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 10443.899 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4094.601 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 88.902 ms |
| MFU(Σ sol_math / 每步实测) | 99.42% |
| MBU(Σ sol_mem / 每步实测)  | 2.16% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **65.29** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1581.366 | 38.4% | 5 |
| MoE 计算 | 1518.111 | 36.9% | 1 |
| GEMM | 611.462 | 14.8% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 383.662 | 9.3% | 1 |
| Elementwise / Norm | 23.833 | 0.6% | 3 |
| **合计** | **4118.433** | 100.0% | 13 |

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


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 10443.899 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4094.601 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 88.902 ms |
| MFU(Σ sol_math / 每步实测) | 99.42% |
| MBU(Σ sol_mem / 每步实测)  | 2.16% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **65.29** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1581.366 | 38.4% | 5 |
| MoE 计算 | 1518.111 | 36.9% | 1 |
| GEMM | 611.462 | 14.8% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 383.662 | 9.3% | 1 |
| Elementwise / Norm | 23.833 | 0.6% | 3 |
| **合计** | **4118.433** | 100.0% | 13 |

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

# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4768.345 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **644224.0** |
| prefill tokens/s(单 prefill worker) | 644224.0 |
| seq/s(请求速率) | 10.066 |
| seq/s/gpu | 1.2580 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.258 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 45.41 |
| 激活 activations | 141.50 |
| NCCL / 其他       | 4.20 |
| **合计**          | **208.49** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=6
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
| TTFT(单请求 prefill) | 4768.345 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2197.014 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 183.039 ms |
| MFU(Σ sol_math / 每步实测) | 96.70% |
| MBU(Σ sol_mem / 每步实测)  | 8.06% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 45.41 |
| 激活 activations  | 141.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **208.49** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1148.506 | 50.6% | 1 |
| Attention | 624.112 | 27.5% | 5 |
| MoE 计算 | 299.574 | 13.2% | 1 |
| GEMM | 126.417 | 5.6% | 3 |
| Elementwise / Norm | 73.286 | 3.2% | 3 |
| **合计** | **2271.895** | 100.0% | 13 |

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


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4637.579 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **662400.0** |
| prefill tokens/s(单 prefill worker) | 662400.0 |
| seq/s(请求速率) | 10.350 |
| seq/s/gpu | 1.2940 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.294 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 45.41 |
| 激活 activations | 141.50 |
| NCCL / 其他       | 4.20 |
| **合计**          | **208.49** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=6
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
| TTFT(单请求 prefill) | 4637.579 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2066.248 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 183.039 ms |
| MFU(Σ sol_math / 每步实测) | 96.50% |
| MBU(Σ sol_mem / 每步实测)  | 8.55% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 45.41 |
| 激活 activations  | 141.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **208.49** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1148.506 | 53.6% | 1 |
| Attention | 624.112 | 29.1% | 5 |
| MoE 计算 | 205.422 | 9.6% | 1 |
| GEMM | 89.803 | 4.2% | 3 |
| Elementwise / Norm | 73.286 | 3.4% | 3 |
| **合计** | **2141.128** | 100.0% | 13 |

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

## TTFT SLO 扫描:`gb300` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4289.859 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **5728832.0** |
| prefill tokens/s(单 prefill worker) | 5728832.0 |
| seq/s(请求速率) | 89.513 |
| seq/s/gpu | 1.3990 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.399 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 45.41 |
| 激活 activations | 141.50 |
| NCCL / 其他       | 4.20 |
| **合计**          | **195.62** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=6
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
| TTFT(单请求 prefill) | 4289.859 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1967.341 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 181.311 ms |
| MFU(Σ sol_math / 每步实测) | 96.29% |
| MBU(Σ sol_mem / 每步实测)  | 8.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 45.41 |
| 激活 activations  | 141.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **195.62** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1148.506 | 56.2% | 1 |
| Attention | 561.701 | 27.5% | 5 |
| MoE 计算 | 179.744 | 8.8% | 1 |
| GEMM | 79.817 | 3.9% | 3 |
| Elementwise / Norm | 73.286 | 3.6% | 3 |
| **合计** | **2043.054** | 100.0% | 13 |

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


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4784.382 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **214016.0** |
| prefill tokens/s(单 prefill worker) | 214016.0 |
| seq/s(请求速率) | 3.344 |
| seq/s/gpu | 0.4180 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.418 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 15.14 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **96.44** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 4784.382 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2832.235 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 208.383 ms |
| MFU(Σ sol_math / 每步实测) | 97.93% |
| MBU(Σ sol_mem / 每步实测)  | 7.21% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 15.14 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **96.44** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1722.138 | 59.5% | 1 |
| Attention | 473.051 | 16.4% | 5 |
| MoE 计算 | 454.129 | 15.7% | 1 |
| GEMM | 184.519 | 6.4% | 3 |
| Elementwise / Norm | 58.337 | 2.0% | 3 |
| **合计** | **2892.175** | 100.0% | 13 |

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


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4779.335 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **53568.0** |
| prefill tokens/s(单 prefill worker) | 53568.0 |
| seq/s(请求速率) | 0.837 |
| seq/s/gpu | 0.2090 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.209 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 32.09 |
| KV cache         | 7.57 |
| 激活 activations | 23.58 |
| NCCL / 其他       | 4.20 |
| **合计**          | **67.44** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 4779.335 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2376.866 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 171.485 ms |
| MFU(Σ sol_math / 每步实测) | 97.46% |
| MBU(Σ sol_mem / 每步实测)  | 7.03% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 32.09 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **67.44** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1394.348 | 57.2% | 1 |
| Attention | 585.106 | 24.0% | 5 |
| MoE 计算 | 280.851 | 11.5% | 1 |
| GEMM | 117.534 | 4.8% | 3 |
| Elementwise / Norm | 61.071 | 2.5% | 3 |
| **合计** | **2438.910** | 100.0% | 13 |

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

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3810.616 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **268736.0** |
| prefill tokens/s(单 prefill worker) | 268736.0 |
| seq/s(请求速率) | 4.199 |
| seq/s/gpu | 0.5250 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.525 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 15.14 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **96.44** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 3810.616 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1876.739 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 145.434 ms |
| MFU(Σ sol_math / 每步实测) | 97.88% |
| MBU(Σ sol_mem / 每步实测)  | 7.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 15.14 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **96.44** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 766.084 | 40.0% | 1 |
| Attention | 473.291 | 24.7% | 5 |
| MoE 计算 | 454.359 | 23.7% | 1 |
| GEMM | 183.006 | 9.5% | 3 |
| Elementwise / Norm | 40.714 | 2.1% | 3 |
| **合计** | **1917.453** | 100.0% | 13 |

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


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 13215.286 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9182.820 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 421.873 ms |
| MFU(Σ sol_math / 每步实测) | 98.76% |
| MBU(Σ sol_mem / 每步实测)  | 4.54% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **65.29** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6884.833 | 74.0% | 1 |
| Attention | 979.256 | 10.5% | 5 |
| MoE 计算 | 940.086 | 10.1% | 1 |
| GEMM | 380.986 | 4.1% | 3 |
| Elementwise / Norm | 113.095 | 1.2% | 3 |
| **合计** | **9298.256** | 100.0% | 13 |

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


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4414.682 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **5566848.0** |
| prefill tokens/s(单 prefill worker) | 5566848.0 |
| seq/s(请求速率) | 86.982 |
| seq/s/gpu | 1.3590 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.359 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 45.41 |
| 激活 activations | 141.50 |
| NCCL / 其他       | 4.20 |
| **合计**          | **195.62** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=6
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
| TTFT(单请求 prefill) | 4414.682 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2092.164 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 181.311 ms |
| MFU(Σ sol_math / 每步实测) | 96.51% |
| MBU(Σ sol_mem / 每步实测)  | 8.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 45.41 |
| 激活 activations  | 141.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **195.62** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1148.506 | 53.0% | 1 |
| Attention | 561.701 | 25.9% | 5 |
| MoE 计算 | 269.617 | 12.4% | 1 |
| GEMM | 114.767 | 5.3% | 3 |
| Elementwise / Norm | 73.286 | 3.4% | 3 |
| **合计** | **2167.876** | 100.0% | 13 |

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


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3829.842 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **267392.0** |
| prefill tokens/s(单 prefill worker) | 267392.0 |
| seq/s(请求速率) | 4.178 |
| seq/s/gpu | 0.5220 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.522 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 15.14 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **96.44** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 3829.842 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1876.739 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 208.383 ms |
| MFU(Σ sol_math / 每步实测) | 96.91% |
| MBU(Σ sol_mem / 每步实测)  | 10.76% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 15.14 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **96.44** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 766.084 | 39.6% | 1 |
| Attention | 473.291 | 24.4% | 5 |
| MoE 计算 | 454.359 | 23.5% | 1 |
| GEMM | 184.608 | 9.5% | 3 |
| Elementwise / Norm | 58.337 | 3.0% | 3 |
| **合计** | **1936.678** | 100.0% | 13 |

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


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 10742.370 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7809.101 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 361.605 ms |
| MFU(Σ sol_math / 每步实测) | 98.73% |
| MBU(Σ sol_mem / 每步实测)  | 4.57% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **65.29** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6147.305 | 77.7% | 1 |
| Attention | 708.146 | 9.0% | 5 |
| MoE 计算 | 679.820 | 8.6% | 1 |
| GEMM | 277.572 | 3.5% | 3 |
| Elementwise / Norm | 96.939 | 1.2% | 3 |
| **合计** | **7909.782** | 100.0% | 13 |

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

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 6308.442 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4373.253 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 161.915 ms |
| MFU(Σ sol_math / 每步实测) | 98.58% |
| MBU(Σ sol_mem / 每步实测)  | 3.65% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **52.73** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3586.445 | 80.8% | 1 |
| Attention | 468.085 | 10.6% | 5 |
| MoE 计算 | 224.680 | 5.1% | 1 |
| GEMM | 95.706 | 2.2% | 3 |
| Elementwise / Norm | 61.186 | 1.4% | 3 |
| **合计** | **4436.102** | 100.0% | 13 |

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


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 10742.370 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7809.101 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 361.605 ms |
| MFU(Σ sol_math / 每步实测) | 98.73% |
| MBU(Σ sol_mem / 每步实测)  | 4.57% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **65.29** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6147.305 | 77.7% | 1 |
| Attention | 708.146 | 9.0% | 5 |
| MoE 计算 | 679.820 | 8.6% | 1 |
| GEMM | 277.572 | 3.5% | 3 |
| Elementwise / Norm | 96.939 | 1.2% | 3 |
| **合计** | **7909.782** | 100.0% | 13 |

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


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4649.536 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **550592.0** |
| prefill tokens/s(单 prefill worker) | 550592.0 |
| seq/s(请求速率) | 8.603 |
| seq/s/gpu | 1.0750 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.075 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 37.84 |
| 激活 activations | 117.92 |
| NCCL / 其他       | 4.20 |
| **合计**          | **177.34** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=5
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
| TTFT(单请求 prefill) | 4649.536 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2726.337 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 152.895 ms |
| MFU(Σ sol_math / 每步实测) | 97.74% |
| MBU(Σ sol_mem / 每步实测)  | 5.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 37.84 |
| 激活 activations  | 117.92 |
| NCCL / 其他        | 4.20 |
| **合计**           | **177.34** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1945.112 | 69.7% | 1 |
| Attention | 465.015 | 16.7% | 5 |
| MoE 计算 | 223.207 | 8.0% | 1 |
| GEMM | 95.068 | 3.4% | 3 |
| Elementwise / Norm | 61.071 | 2.2% | 3 |
| **合计** | **2789.474** | 100.0% | 13 |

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

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 8502.014 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5018.855 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 192.394 ms |
| MFU(Σ sol_math / 每步实测) | 98.57% |
| MBU(Σ sol_mem / 每步实测)  | 3.78% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **52.73** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3586.445 | 70.4% | 1 |
| Attention | 852.613 | 16.7% | 5 |
| MoE 计算 | 409.254 | 8.0% | 1 |
| GEMM | 170.543 | 3.3% | 3 |
| Elementwise / Norm | 72.704 | 1.4% | 3 |
| **合计** | **5091.559** | 100.0% | 13 |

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


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**14**

### 在 max_bs=14 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3457.395 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **16585920.0** |
| prefill tokens/s(单 prefill worker) | 16585920.0 |
| seq/s(请求速率) | 259.155 |
| seq/s/gpu | 4.0490 |
| tokens/s/gpu(SDK 口径,仅首 token) | 4.049 |

### 在 max_bs=14 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 105.96 |
| 激活 activations | 330.18 |
| NCCL / 其他       | 4.20 |
| **合计**          | **444.84** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=14 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=14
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
| TTFT(单请求 prefill) | 3457.395 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 4.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1893.928 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 153.621 ms |
| MFU(Σ sol_math / 每步实测) | 96.65% |
| MBU(Σ sol_mem / 每步实测)  | 7.84% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 105.96 |
| 激活 activations  | 330.18 |
| NCCL / 其他        | 4.20 |
| **合计**           | **444.84** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1339.716 | 68.4% | 1 |
| Attention | 374.467 | 19.1% | 5 |
| MoE 计算 | 125.821 | 6.4% | 1 |
| Elementwise / Norm | 62.182 | 3.2% | 3 |
| GEMM | 57.338 | 2.9% | 3 |
| **合计** | **1959.525** | 100.0% | 13 |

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


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 6812.986 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4524.404 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 143.654 ms |
| MFU(Σ sol_math / 每步实测) | 98.81% |
| MBU(Σ sol_mem / 每步实测)  | 3.14% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **52.73** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3586.445 | 78.3% | 1 |
| Attention | 558.573 | 12.2% | 5 |
| MoE 计算 | 267.796 | 5.8% | 1 |
| GEMM | 111.590 | 2.4% | 3 |
| Elementwise / Norm | 54.286 | 1.2% | 3 |
| **合计** | **4578.690** | 100.0% | 13 |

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


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 7803.300 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3173.194 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 68.773 ms |
| MFU(Σ sol_math / 每步实测) | 99.42% |
| MBU(Σ sol_mem / 每步实测)  | 2.15% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **65.29** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1152.917 | 36.1% | 5 |
| MoE 计算 | 1106.800 | 34.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 467.682 | 14.7% | 1 |
| GEMM | 445.795 | 14.0% | 3 |
| Elementwise / Norm | 18.437 | 0.6% | 3 |
| **合计** | **3191.631** | 100.0% | 13 |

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

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b200_sxm | b300_sxm | rtx4090_48gb | h20_96gb | rtx_pro_5000 | rtx5090 | h200_sxm | gb200 | h100_sxm | h800_sxm | ascend_950pr | l20 | gb300 | rtx4090 | mi308x | rtx_pro_6000 | vera_rubin | mi355x | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 180 GiB | 288 GiB | 48 GiB | 96 GiB | 72 GiB | 32 GiB | 141 GiB | 185 GiB | 80 GiB | 80 GiB | 128 GiB | 48 GiB | 278 GiB | 24 GiB | 192 GiB | 96 GiB | 288 GiB | 288 GiB | b200_sxm=1.28×, b300_sxm=2.04×, rtx4090_48gb=0.34×, h20_96gb=0.68×, rtx_pro_5000=0.51×, rtx5090=0.23×, h200_sxm=1.00×, gb200=1.31×, h100_sxm=0.57×, h800_sxm=0.57×, ascend_950pr=0.91×, l20=0.34×, gb300=1.97×, rtx4090=0.17×, mi308x=1.36×, rtx_pro_6000=0.68×, vera_rubin=2.04×, mi355x=2.04× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 1.0 TB/s | 4.1 TB/s | 1.3 TB/s | 1.8 TB/s | 4.8 TB/s | 8.0 TB/s | 3.4 TB/s | 3.4 TB/s | 1.6 TB/s | 0.9 TB/s | 8.0 TB/s | 1.0 TB/s | 5.3 TB/s | 1.6 TB/s | 22.0 TB/s | 8.0 TB/s | b200_sxm=1.95×, b300_sxm=1.95×, rtx4090_48gb=0.25×, h20_96gb=1.00×, rtx_pro_5000=0.33×, rtx5090=0.44×, h200_sxm=1.17×, gb200=1.95×, h100_sxm=0.82×, h800_sxm=0.82×, ascend_950pr=0.39×, l20=0.21×, gb300=1.95×, rtx4090=0.25×, mi308x=1.29×, rtx_pro_6000=0.39×, vera_rubin=5.37×, mi355x=1.95× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 330 TFLOPS | 148 TFLOPS | 274 TFLOPS | 419 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 989 TFLOPS | 425 TFLOPS | 239 TFLOPS | 2500 TFLOPS | 330 TFLOPS | 203 TFLOPS | 468 TFLOPS | 8750 TFLOPS | 2517 TFLOPS | b200_sxm=15.20×, b300_sxm=15.20×, rtx4090_48gb=2.23×, h20_96gb=1.00×, rtx_pro_5000=1.85×, rtx5090=2.83×, h200_sxm=6.68×, gb200=16.89×, h100_sxm=6.68×, h800_sxm=6.68×, ascend_950pr=2.87×, l20=1.61×, gb300=16.89×, rtx4090=2.23×, mi308x=1.37×, rtx_pro_6000=3.16×, vera_rubin=59.12×, mi355x=17.00× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 661 TFLOPS | 296 TFLOPS | 549 TFLOPS | 838 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 1979 TFLOPS | 800 TFLOPS | 478 TFLOPS | 5000 TFLOPS | 661 TFLOPS | 406 TFLOPS | 1000 TFLOPS | 17500 TFLOPS | 5033 TFLOPS | b200_sxm=15.20×, b300_sxm=15.20×, rtx4090_48gb=2.23×, h20_96gb=1.00×, rtx_pro_5000=1.85×, rtx5090=2.83×, h200_sxm=6.68×, gb200=16.89×, h100_sxm=6.68×, h800_sxm=6.69×, ascend_950pr=2.70×, l20=1.61×, gb300=16.89×, rtx4090=2.23×, mi308x=1.37×, rtx_pro_6000=3.38×, vera_rubin=59.12×, mi355x=17.00× |
| FP4 TFLOPS | — | 9000 TFLOPS | 13125 TFLOPS | — | — | 1098 TFLOPS | 1678 TFLOPS | — | 10000 TFLOPS | — | — | 1600 TFLOPS | — | 15000 TFLOPS | — | — | 2000 TFLOPS | 50000 TFLOPS | 10066 TFLOPS | b200_sxm=—, b300_sxm=—, rtx4090_48gb=—, h20_96gb=—, rtx_pro_5000=—, rtx5090=—, h200_sxm=—, gb200=—, h100_sxm=—, h800_sxm=—, ascend_950pr=—, l20=—, gb300=—, rtx4090=—, mi308x=—, rtx_pro_6000=—, vera_rubin=—, mi355x=— |
| TDP | 400 W | 1000 W | 1400 W | 450 W | 500 W | 250 W | 575 W | 700 W | 1200 W | 700 W | 700 W | 600 W | 275 W | 1400 W | 450 W | 650 W | 600 W | 1600 W | 750 W | b200_sxm=2.50×, b300_sxm=3.50×, rtx4090_48gb=1.12×, h20_96gb=1.25×, rtx_pro_5000=0.62×, rtx5090=1.44×, h200_sxm=1.75×, gb200=3.00×, h100_sxm=1.75×, h800_sxm=1.75×, ascend_950pr=1.50×, l20=0.69×, gb300=3.50×, rtx4090=1.12×, mi308x=1.62×, rtx_pro_6000=1.50×, vera_rubin=4.00×, mi355x=1.88× |
| SM 架构版本 | 90 | 100 | 103 | 89 | 90 | 100 | 100 | 90 | 100 | 90 | 90 | 0 | 89 | 103 | 89 | 0 | 100 | 110 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 4 | 8 | 4 | 8 | 8 | 8 | 4 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 900 GB/s | 28 GB/s | 450 GB/s | 48 GB/s | 48 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 200 GB/s | 150 GB/s | 25 GB/s | 900 GB/s | 28 GB/s | 448 GB/s | 48 GB/s | 1800 GB/s | 538 GB/s | b200_sxm=2.00×, b300_sxm=2.00×, rtx4090_48gb=0.06×, h20_96gb=1.00×, rtx_pro_5000=0.11×, rtx5090=0.11×, h200_sxm=1.00×, gb200=2.00×, h100_sxm=1.00×, h800_sxm=0.44×, ascend_950pr=0.33×, l20=0.06×, gb300=2.00×, rtx4090=0.06×, mi308x=1.00×, rtx_pro_6000=0.11×, vera_rubin=4.00×, mi355x=1.19× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 50 GB/s | b200_sxm=2.00×, b300_sxm=2.00×, rtx4090_48gb=1.00×, h20_96gb=1.00×, rtx_pro_5000=1.00×, rtx5090=1.00×, h200_sxm=1.00×, gb200=18.00×, h100_sxm=1.00×, h800_sxm=1.00×, ascend_950pr=1.00×, l20=1.00×, gb300=18.00×, rtx4090=1.00×, mi308x=1.00×, rtx_pro_6000=1.00×, vera_rubin=36.00×, mi355x=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | pcie | nvswitch | pcie | pcie | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | pcie | nvswitch | pcie | fullmesh | pcie | nvswitch | fullmesh | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | b200_sxm=2.00×, b300_sxm=2.00×, rtx4090_48gb=0.50×, h20_96gb=1.00×, rtx_pro_5000=1.00×, rtx5090=1.00×, h200_sxm=1.00×, gb200=1.00×, h100_sxm=1.00×, h800_sxm=1.00×, ascend_950pr=1.00×, l20=0.50×, gb300=1.00×, rtx4090=0.50×, mi308x=1.00×, rtx_pro_6000=1.00×, vera_rubin=2.00×, mi355x=1.00× |

## 端到端对比

| 指标 | h20 | b200_sxm | b300_sxm | rtx4090_48gb | h20_96gb | rtx_pro_5000 | rtx5090 | h200_sxm | gb200 | h100_sxm | h800_sxm | ascend_950pr | l20 | gb300 | rtx4090 | mi308x | rtx_pro_6000 | vera_rubin | mi355x | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **18** | **64** | **64** | **5** | **18** | **9** | **8** | **60** | **64** | **37** | **35** | **21** | **4** | **64** | **1** | **22** | **10** | **64** | **64** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 144 | 512 | 512 | 40 | 144 | 72 | 64 | 480 | 4096 | 296 | 280 | 84 | 32 | 4096 | 8 | 176 | 80 | 4096 | 512 | — |
| TTFT | 4820.569 ms | 2167.773 ms | 2058.801 ms | 4373.797 ms | 4820.569 ms | 4747.250 ms | 4007.026 ms | 4924.921 ms | 2111.430 ms | 3066.852 ms | 4992.162 ms | 4815.969 ms | 4022.906 ms | 2007.411 ms | 879.420 ms | 4813.896 ms | 4937.324 ms | 913.814 ms | 3688.613 ms | b200_sxm=0.45×, b300_sxm=0.43×, rtx4090_48gb=0.91×, h20_96gb=1.00×, rtx_pro_5000=0.98×, rtx5090=0.83×, h200_sxm=1.02×, gb200=0.44×, h100_sxm=0.64×, h800_sxm=1.04×, ascend_950pr=1.00×, l20=0.83×, gb300=0.42×, rtx4090=0.18×, mi308x=1.00×, rtx_pro_6000=1.02×, vera_rubin=0.19×, mi355x=0.77×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | b200_sxm=—, b300_sxm=—, rtx4090_48gb=—, h20_96gb=—, rtx_pro_5000=—, rtx5090=—, h200_sxm=—, gb200=—, h100_sxm=—, h800_sxm=—, ascend_950pr=—, l20=—, gb300=—, rtx4090=—, mi308x=—, rtx_pro_6000=—, vera_rubin=—, mi355x=—  (越低越好) |
| tokens/s/gpu | 3.734 | 29.523 | 31.086 | 1.143 | 3.734 | 1.896 | 1.996 | 12.183 | 30.311 | 12.064 | 7.011 | 4.360 | 0.994 | 31.882 | 1.137 | 4.570 | 2.025 | 70.036 | 17.351 | b200_sxm=7.91×, b300_sxm=8.33×, rtx4090_48gb=0.31×, h20_96gb=1.00×, rtx_pro_5000=0.51×, rtx5090=0.53×, h200_sxm=3.26×, gb200=8.12×, h100_sxm=3.23×, h800_sxm=1.88×, ascend_950pr=1.17×, l20=0.27×, gb300=8.54×, rtx4090=0.30×, mi308x=1.22×, rtx_pro_6000=0.54×, vera_rubin=18.76×, mi355x=4.65×  (越高越好) |
| Σ sol_math(SDK 口径) | 2938.424 ms | 1075.019 ms | 987.842 ms | 2233.732 ms | 2938.424 ms | 2374.028 ms | 2000.991 ms | 2685.844 ms | 1044.126 ms | 1656.746 ms | 2612.579 ms | 2399.296 ms | 2067.122 ms | 960.911 ms | 447.738 ms | 2876.495 ms | 2459.480 ms | 441.704 ms | 1832.556 ms | b200_sxm=0.37×, b300_sxm=0.34×, rtx4090_48gb=0.76×, h20_96gb=1.00×, rtx_pro_5000=0.81×, rtx5090=0.68×, h200_sxm=0.91×, gb200=0.36×, h100_sxm=0.56×, h800_sxm=0.89×, ascend_950pr=0.82×, l20=0.70×, gb300=0.33×, rtx4090=0.15×, mi308x=0.98×, rtx_pro_6000=0.84×, vera_rubin=0.15×, mi355x=0.62×  (越低越好) |
| Σ sol_mem(SDK 口径) | 99.072 ms | 122.752 ms | 122.752 ms | 134.086 ms | 99.072 ms | 113.896 ms | 76.669 ms | 267.053 ms | 121.024 ms | 239.501 ms | 227.054 ms | 218.584 ms | 132.303 ms | 121.024 ms | 51.352 ms | 92.376 ms | 105.290 ms | 44.009 ms | 122.752 ms | b200_sxm=1.24×, b300_sxm=1.24×, rtx4090_48gb=1.35×, h20_96gb=1.00×, rtx_pro_5000=1.15×, rtx5090=0.77×, h200_sxm=2.70×, gb200=1.22×, h100_sxm=2.42×, h800_sxm=2.29×, ascend_950pr=2.21×, l20=1.34×, gb300=1.22×, rtx4090=0.52×, mi308x=0.93×, rtx_pro_6000=1.06×, vera_rubin=0.44×, mi355x=1.24×  (越低越好) |
| MFU | 72.07 % | 53.96 % | 52.46 % | 52.20 % | 72.07 % | 52.23 % | 51.46 % | 58.99 % | 53.46 % | 58.41 % | 54.72 % | 53.39 % | 52.75 % | 51.97 % | 52.14 % | 69.30 % | 51.10 % | 50.95 % | 51.89 % | b200_sxm=0.75×, b300_sxm=0.73×, rtx4090_48gb=0.72×, h20_96gb=1.00×, rtx_pro_5000=0.72×, rtx5090=0.71×, h200_sxm=0.82×, gb200=0.74×, h100_sxm=0.81×, h800_sxm=0.76×, ascend_950pr=0.74×, l20=0.73×, gb300=0.72×, rtx4090=0.72×, mi308x=0.96×, rtx_pro_6000=0.71×, vera_rubin=0.71×, mi355x=0.72×  (越高越好) |
| MBU | 2.43 % | 6.16 % | 6.52 % | 3.13 % | 2.43 % | 2.51 % | 1.97 % | 5.87 % | 6.20 % | 8.44 % | 4.76 % | 4.86 % | 3.38 % | 6.55 % | 5.98 % | 2.23 % | 2.19 % | 5.08 % | 3.48 % | b200_sxm=2.54×, b300_sxm=2.68×, rtx4090_48gb=1.29×, h20_96gb=1.00×, rtx_pro_5000=1.03×, rtx5090=0.81×, h200_sxm=2.41×, gb200=2.55×, h100_sxm=3.47×, h800_sxm=1.96×, ascend_950pr=2.00×, l20=1.39×, gb300=2.69×, rtx4090=2.46×, mi308x=0.92×, rtx_pro_6000=0.90×, vera_rubin=2.09×, mi355x=1.43×  (越高越好) |
| 显存合计 / 容量 | 69.2 / 141 GiB (✅) | 146.2 / 180 GiB (✅) | 146.2 / 288 GiB (✅) | 43.9 / 48 GiB (✅) | 69.2 / 96 GiB (✅) | 39.1 / 72 GiB (✅) | 37.2 / 32 GiB (✅) | 151.0 / 141 GiB (✅) | 133.3 / 185 GiB (✅) | 106.2 / 80 GiB (✅) | 102.3 / 80 GiB (✅) | 77.2 / 128 GiB (✅) | 41.9 / 48 GiB (✅) | 133.3 / 278 GiB (✅) | 36.1 / 24 GiB (❌ OOM) | 77.0 / 192 GiB (✅) | 41.1 / 96 GiB (✅) | 133.3 / 288 GiB (✅) | 146.2 / 288 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | b200_sxm | b300_sxm | rtx4090_48gb | h20_96gb | rtx_pro_5000 | rtx5090 | h200_sxm | gb200 | h100_sxm | h800_sxm | ascend_950pr | l20 | gb300 | rtx4090 | mi308x | rtx_pro_6000 | vera_rubin | mi355x |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | max_bs=18  TPOT=4820.57ms  tok/s/gpu=119488.0 | max_bs=64  TPOT=2167.77ms  tok/s/gpu=944748.0 | — | — | max_bs=64  TPOT=2058.80ms  tok/s/gpu=994752.0 | max_bs=5  TPOT=4373.80ms  tok/s/gpu=36580.0 | max_bs=18  TPOT=4820.57ms  tok/s/gpu=119488.0 | max_bs=9  TPOT=4747.25ms  tok/s/gpu=60668.0 | max_bs=8  TPOT=4007.03ms  tok/s/gpu=63888.0 | max_bs=60  TPOT=4924.92ms  tok/s/gpu=389856.0 | max_bs=64  TPOT=2111.43ms  tok/s/gpu=7759672.0 | max_bs=37  TPOT=3066.85ms  tok/s/gpu=386064.0 | max_bs=35  TPOT=4992.16ms  tok/s/gpu=224352.0 | max_bs=21  TPOT=4815.97ms  tok/s/gpu=69768.0 | max_bs=4  TPOT=4022.91ms  tok/s/gpu=31816.0 | max_bs=64  TPOT=2007.41ms  tok/s/gpu=8161756.0 | — | max_bs=22  TPOT=4813.90ms  tok/s/gpu=146244.0 | max_bs=10  TPOT=4937.32ms  tok/s/gpu=64812.0 | max_bs=64  TPOT=913.81ms  tok/s/gpu=17929244.0 | max_bs=64  TPOT=3688.61ms  tok/s/gpu=555224.0 |

## 大类耗时对比

| 算子大类 | h20 | b200_sxm | b300_sxm | rtx4090_48gb | h20_96gb | rtx_pro_5000 | rtx5090 | h200_sxm | gb200 | h100_sxm | h800_sxm | ascend_950pr | l20 | gb300 | rtx4090 | mi308x | rtx_pro_6000 | vera_rubin | mi355x | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 862.929 ms | 1532.167 ms | 1532.167 ms | 3843.771 ms | 862.929 ms | 4035.835 ms | 3587.685 ms | 2870.644 ms | 1532.167 ms | 1771.181 ms | 3766.945 ms | 3659.389 ms | 3444.277 ms | 1532.167 ms | 770.738 ms | 1285.197 ms | 4483.986 ms | 767.324 ms | 3112.675 ms | +669.238 ms | 1.78× |
| MoE 计算 | 2134.844 ms | 249.645 ms | 171.185 ms | 265.555 ms | 2134.844 ms | 287.757 ms | 167.372 ms | 1064.904 ms | 224.680 ms | 656.691 ms | 620.880 ms | 460.771 ms | 293.777 ms | 149.787 ms | 53.111 ms | 1902.313 ms | 175.532 ms | 44.936 ms | 223.207 ms | -1885.199 ms | 0.12× |
| GEMM | 859.868 ms | 105.353 ms | 74.841 ms | 108.510 ms | 859.868 ms | 119.913 ms | 69.744 ms | 428.920 ms | 95.644 ms | 266.811 ms | 252.268 ms | 192.806 ms | 119.164 ms | 66.519 ms | 22.109 ms | 766.209 ms | 74.799 ms | 20.792 ms | 95.072 ms | -754.515 ms | 0.12× |
| Attention | 185.465 ms | 43.490 ms | 43.490 ms | 23.201 ms | 185.465 ms | 50.107 ms | 29.241 ms | 92.588 ms | 39.156 ms | 57.153 ms | 54.045 ms | 80.144 ms | 25.651 ms | 39.156 ms | 4.760 ms | 165.280 ms | 30.623 ms | 11.294 ms | 38.900 ms | -141.975 ms | 0.23× |
| Elementwise / Norm | 33.890 ms | 61.446 ms | 61.446 ms | 38.242 ms | 33.890 ms | 51.495 ms | 34.304 ms | 95.799 ms | 61.446 ms | 84.690 ms | 80.132 ms | 100.570 ms | 35.717 ms | 61.446 ms | 7.948 ms | 32.063 ms | 48.177 ms | 22.583 ms | 61.446 ms | +27.557 ms | 1.81× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **3.7**,`b200_sxm` = **29.5**,后者高 **7.91×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| MoE 计算 | 2134.844  (52.4%) | 249.645  (12.5%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 862.929  (21.2%) | 1532.167  (76.9%) |
| GEMM | 859.868  (21.1%) | 105.353  (5.3%) |
| Attention | 185.465  (4.5%) | 43.490  (2.2%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **2134.84 ms**,占 52%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 140.43 ms(省 1994.42 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **862.93 ms**,占 21%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 56.76 ms(省 806.17 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **859.87 ms**,占 21%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 56.56 ms(省 803.31 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**18**

### 在 max_bs=18 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4820.569 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **119488.0** |
| prefill tokens/s(单 prefill worker) | 119488.0 |
| seq/s(请求速率) | 29.872 |
| seq/s/gpu | 3.7340 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.734 |

### 在 max_bs=18 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 8.52 |
| 激活 activations | 26.53 |
| NCCL / 其他       | 4.20 |
| **合计**          | **69.18** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=18 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=18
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
| TTFT(单请求 prefill) | 4820.569 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2938.424 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 99.072 ms |
| MFU(Σ sol_math / 每步实测) | 72.07% |
| MBU(Σ sol_mem / 每步实测)  | 2.43% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 8.52 |
| 激活 activations  | 26.53 |
| NCCL / 其他        | 4.20 |
| **合计**           | **69.18** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2134.844 | 52.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 862.929 | 21.2% | 1 |
| GEMM | 859.868 | 21.1% | 3 |
| Attention | 185.465 | 4.5% | 5 |
| Elementwise / Norm | 33.890 | 0.8% | 3 |
| **合计** | **4076.996** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.765926` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.7912` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.7912` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2167.773 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **944748.0** |
| prefill tokens/s(单 prefill worker) | 944748.0 |
| seq/s(请求速率) | 236.187 |
| seq/s/gpu | 29.5230 |
| tokens/s/gpu(SDK 口径,仅首 token) | 29.523 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 30.28 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **146.20** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 2167.773 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 29.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1075.019 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 122.752 ms |
| MFU(Σ sol_math / 每步实测) | 53.96% |
| MBU(Σ sol_mem / 每步实测)  | 6.16% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 30.28 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.20** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1532.167 | 76.9% | 1 |
| MoE 计算 | 249.645 | 12.5% | 1 |
| GEMM | 105.353 | 5.3% | 3 |
| Elementwise / Norm | 61.446 | 3.1% | 3 |
| Attention | 43.490 | 2.2% | 5 |
| **合计** | **1992.102** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2058.801 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **994752.0** |
| prefill tokens/s(单 prefill worker) | 994752.0 |
| seq/s(请求速率) | 248.688 |
| seq/s/gpu | 31.0860 |
| tokens/s/gpu(SDK 口径,仅首 token) | 31.086 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 30.28 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **146.20** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 2058.801 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 31.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 987.842 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 122.752 ms |
| MFU(Σ sol_math / 每步实测) | 52.46% |
| MBU(Σ sol_mem / 每步实测)  | 6.52% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 30.28 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.20** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1532.167 | 81.4% | 1 |
| MoE 计算 | 171.185 | 9.1% | 1 |
| GEMM | 74.841 | 4.0% | 3 |
| Elementwise / Norm | 61.446 | 3.3% | 3 |
| Attention | 43.490 | 2.3% | 5 |
| **合计** | **1883.129** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4373.797 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **36580.0** |
| prefill tokens/s(单 prefill worker) | 36580.0 |
| seq/s(请求速率) | 9.145 |
| seq/s/gpu | 1.1430 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.143 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 2.37 |
| 激活 activations | 7.37 |
| NCCL / 其他       | 4.20 |
| **合计**          | **43.87** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=5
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
| TTFT(单请求 prefill) | 4373.797 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2233.732 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 134.086 ms |
| MFU(Σ sol_math / 每步实测) | 52.20% |
| MBU(Σ sol_mem / 每步实测)  | 3.13% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 2.37 |
| 激活 activations  | 7.37 |
| NCCL / 其他        | 4.20 |
| **合计**           | **43.87** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3843.771 | 89.8% | 1 |
| MoE 计算 | 265.555 | 6.2% | 1 |
| GEMM | 108.510 | 2.5% | 3 |
| Elementwise / Norm | 38.242 | 0.9% | 3 |
| Attention | 23.201 | 0.5% | 5 |
| **合计** | **4279.278** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.769693` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.792202` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.792202` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**18**

### 在 max_bs=18 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4820.569 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **119488.0** |
| prefill tokens/s(单 prefill worker) | 119488.0 |
| seq/s(请求速率) | 29.872 |
| seq/s/gpu | 3.7340 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.734 |

### 在 max_bs=18 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 8.52 |
| 激活 activations | 26.53 |
| NCCL / 其他       | 4.20 |
| **合计**          | **69.18** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=18 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=18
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
| TTFT(单请求 prefill) | 4820.569 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2938.424 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 99.072 ms |
| MFU(Σ sol_math / 每步实测) | 72.07% |
| MBU(Σ sol_mem / 每步实测)  | 2.43% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 8.52 |
| 激活 activations  | 26.53 |
| NCCL / 其他        | 4.20 |
| **合计**           | **69.18** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2134.844 | 52.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 862.929 | 21.2% | 1 |
| GEMM | 859.868 | 21.1% | 3 |
| Attention | 185.465 | 4.5% | 5 |
| Elementwise / Norm | 33.890 | 0.8% | 3 |
| **合计** | **4076.996** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.765926` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.7912` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.7912` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4747.250 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **60668.0** |
| prefill tokens/s(单 prefill worker) | 60668.0 |
| seq/s(请求速率) | 15.167 |
| seq/s/gpu | 1.8960 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.896 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 4.26 |
| 激活 activations | 13.27 |
| NCCL / 其他       | 4.20 |
| **合计**          | **39.10** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=9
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
| TTFT(单请求 prefill) | 4747.250 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2374.028 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 113.896 ms |
| MFU(Σ sol_math / 每步实测) | 52.23% |
| MBU(Σ sol_mem / 每步实测)  | 2.51% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 4.26 |
| 激活 activations  | 13.27 |
| NCCL / 其他        | 4.20 |
| **合计**           | **39.10** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4035.835 | 88.8% | 1 |
| MoE 计算 | 287.757 | 6.3% | 1 |
| GEMM | 119.913 | 2.6% | 3 |
| Elementwise / Norm | 51.495 | 1.1% | 3 |
| Attention | 50.107 | 1.1% | 5 |
| **合计** | **4545.107** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.777328` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.794209` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00303605` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.794209` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**8**

### 在 max_bs=8 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4007.026 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **63888.0** |
| prefill tokens/s(单 prefill worker) | 63888.0 |
| seq/s(请求速率) | 15.972 |
| seq/s/gpu | 1.9960 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.996 |

### 在 max_bs=8 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 3.79 |
| 激活 activations | 11.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **37.16** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=8 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=8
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
| TTFT(单请求 prefill) | 4007.026 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2000.991 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 76.669 ms |
| MFU(Σ sol_math / 每步实测) | 51.46% |
| MBU(Σ sol_mem / 每步实测)  | 1.97% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 3.79 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **37.16** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3587.685 | 92.3% | 1 |
| MoE 计算 | 167.372 | 4.3% | 1 |
| GEMM | 69.744 | 1.8% | 3 |
| Elementwise / Norm | 34.304 | 0.9% | 3 |
| Attention | 29.241 | 0.8% | 5 |
| **合计** | **3888.346** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.766324` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791306` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.0022691` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.791306` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**60**

### 在 max_bs=60 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4924.921 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **389856.0** |
| prefill tokens/s(单 prefill worker) | 389856.0 |
| seq/s(请求速率) | 97.464 |
| seq/s/gpu | 12.1830 |
| tokens/s/gpu(SDK 口径,仅首 token) | 12.183 |

### 在 max_bs=60 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 28.39 |
| 激活 activations | 88.44 |
| NCCL / 其他       | 4.20 |
| **合计**          | **150.96** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=60 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=60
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
| TTFT(单请求 prefill) | 4924.921 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 12.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2685.844 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 267.053 ms |
| MFU(Σ sol_math / 每步实测) | 58.99% |
| MBU(Σ sol_mem / 每步实测)  | 5.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 28.39 |
| 激活 activations  | 88.44 |
| NCCL / 其他        | 4.20 |
| **合计**           | **150.96** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2870.644 | 63.1% | 1 |
| MoE 计算 | 1064.904 | 23.4% | 1 |
| GEMM | 428.920 | 9.4% | 3 |
| Elementwise / Norm | 95.799 | 2.1% | 3 |
| Attention | 92.588 | 2.0% | 5 |
| **合计** | **4552.854** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.787692` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796887` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000852424` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796887` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2111.430 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **7759672.0** |
| prefill tokens/s(单 prefill worker) | 7759672.0 |
| seq/s(请求速率) | 1939.918 |
| seq/s/gpu | 30.3110 |
| tokens/s/gpu(SDK 口径,仅首 token) | 30.311 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 30.28 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **133.32** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 2111.430 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 30.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1044.126 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 121.024 ms |
| MFU(Σ sol_math / 每步实测) | 53.46% |
| MBU(Σ sol_mem / 每步实测)  | 6.20% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 30.28 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **133.32** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1532.167 | 78.4% | 1 |
| MoE 计算 | 224.680 | 11.5% | 1 |
| GEMM | 95.644 | 4.9% | 3 |
| Elementwise / Norm | 61.446 | 3.1% | 3 |
| Attention | 39.156 | 2.0% | 5 |
| **合计** | **1953.094** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**37**

### 在 max_bs=37 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3066.852 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **386064.0** |
| prefill tokens/s(单 prefill worker) | 386064.0 |
| seq/s(请求速率) | 96.516 |
| seq/s/gpu | 12.0640 |
| tokens/s/gpu(SDK 口径,仅首 token) | 12.064 |

### 在 max_bs=37 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 17.51 |
| 激活 activations | 54.54 |
| NCCL / 其他       | 4.20 |
| **合计**          | **106.18** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=37 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=37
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
| TTFT(单请求 prefill) | 3066.852 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 12.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1656.746 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 239.501 ms |
| MFU(Σ sol_math / 每步实测) | 58.41% |
| MBU(Σ sol_mem / 每步实测)  | 8.44% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 17.51 |
| 激活 activations  | 54.54 |
| NCCL / 其他        | 4.20 |
| **合计**           | **106.18** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1771.181 | 62.4% | 1 |
| MoE 计算 | 656.691 | 23.2% | 1 |
| GEMM | 266.811 | 9.4% | 3 |
| Elementwise / Norm | 84.690 | 3.0% | 3 |
| Attention | 57.153 | 2.0% | 5 |
| **合计** | **2836.526** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786099` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796479` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796479` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**35**

### 在 max_bs=35 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4992.162 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **224352.0** |
| prefill tokens/s(单 prefill worker) | 224352.0 |
| seq/s(请求速率) | 56.088 |
| seq/s/gpu | 7.0110 |
| tokens/s/gpu(SDK 口径,仅首 token) | 7.011 |

### 在 max_bs=35 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 16.56 |
| 激活 activations | 51.59 |
| NCCL / 其他       | 4.20 |
| **合计**          | **102.28** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=35 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=35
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
| TTFT(单请求 prefill) | 4992.162 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 7.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2612.579 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 227.054 ms |
| MFU(Σ sol_math / 每步实测) | 54.72% |
| MBU(Σ sol_mem / 每步实测)  | 4.76% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 16.56 |
| 激活 activations  | 51.59 |
| NCCL / 其他        | 4.20 |
| **合计**           | **102.28** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3766.945 | 78.9% | 1 |
| MoE 计算 | 620.880 | 13.0% | 1 |
| GEMM | 252.268 | 5.3% | 3 |
| Elementwise / Norm | 80.132 | 1.7% | 3 |
| Attention | 54.045 | 1.1% | 5 |
| **合计** | **4774.270** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.785319` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796279` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796279` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**21**

### 在 max_bs=21 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4815.969 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **69768.0** |
| prefill tokens/s(单 prefill worker) | 69768.0 |
| seq/s(请求速率) | 17.442 |
| seq/s/gpu | 4.3600 |
| tokens/s/gpu(SDK 口径,仅首 token) | 4.360 |

### 在 max_bs=21 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 32.09 |
| KV cache         | 9.94 |
| 激活 activations | 30.95 |
| NCCL / 其他       | 4.20 |
| **合计**          | **77.18** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=21 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=1, BS=21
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
| TTFT(单请求 prefill) | 4815.969 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 4.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2399.296 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 218.584 ms |
| MFU(Σ sol_math / 每步实测) | 53.39% |
| MBU(Σ sol_mem / 每步实测)  | 4.86% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 32.09 |
| KV cache          | 9.94 |
| 激活 activations  | 30.95 |
| NCCL / 其他        | 4.20 |
| **合计**           | **77.18** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3659.389 | 81.4% | 1 |
| MoE 计算 | 460.771 | 10.3% | 1 |
| GEMM | 192.806 | 4.3% | 3 |
| Elementwise / Norm | 100.570 | 2.2% | 3 |
| Attention | 80.144 | 1.8% | 5 |
| **合计** | **4493.679** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.78827` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797035` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00255183` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797035` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4022.906 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **31816.0** |
| prefill tokens/s(单 prefill worker) | 31816.0 |
| seq/s(请求速率) | 7.954 |
| seq/s/gpu | 0.9940 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.994 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 1.89 |
| 激活 activations | 5.90 |
| NCCL / 其他       | 4.20 |
| **合计**          | **41.92** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=4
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
| TTFT(单请求 prefill) | 4022.906 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2067.122 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 132.303 ms |
| MFU(Σ sol_math / 每步实测) | 52.75% |
| MBU(Σ sol_mem / 每步实测)  | 3.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 1.89 |
| 激活 activations  | 5.90 |
| NCCL / 其他        | 4.20 |
| **合计**           | **41.92** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3444.277 | 87.9% | 1 |
| MoE 计算 | 293.777 | 7.5% | 1 |
| GEMM | 119.164 | 3.0% | 3 |
| Elementwise / Norm | 35.717 | 0.9% | 3 |
| Attention | 25.651 | 0.7% | 5 |
| **合计** | **3918.585** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767616` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791651` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.791651` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2007.411 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **8161756.0** |
| prefill tokens/s(单 prefill worker) | 8161756.0 |
| seq/s(请求速率) | 2040.439 |
| seq/s/gpu | 31.8820 |
| tokens/s/gpu(SDK 口径,仅首 token) | 31.882 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 30.28 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **133.32** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 2007.411 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 31.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 960.911 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 121.024 ms |
| MFU(Σ sol_math / 每步实测) | 51.97% |
| MBU(Σ sol_mem / 每步实测)  | 6.55% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 30.28 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **133.32** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1532.167 | 82.9% | 1 |
| MoE 计算 | 149.787 | 8.1% | 1 |
| GEMM | 66.519 | 3.6% | 3 |
| Elementwise / Norm | 61.446 | 3.3% | 3 |
| Attention | 39.156 | 2.1% | 5 |
| **合计** | **1849.076** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 879.420 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 447.738 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 51.352 ms |
| MFU(Σ sol_math / 每步实测) | 52.14% |
| MBU(Σ sol_mem / 每步实测)  | 5.98% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 0.47 |
| 激活 activations  | 1.47 |
| NCCL / 其他        | 4.20 |
| **合计**           | **36.08** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 770.738 | 89.8% | 1 |
| MoE 计算 | 53.111 | 6.2% | 1 |
| GEMM | 22.109 | 2.6% | 3 |
| Elementwise / Norm | 7.948 | 0.9% | 3 |
| Attention | 4.760 | 0.6% | 5 |
| **合计** | **858.666** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.668407` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.762472` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.762472` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**22**

### 在 max_bs=22 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4813.896 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **146244.0** |
| prefill tokens/s(单 prefill worker) | 146244.0 |
| seq/s(请求速率) | 36.561 |
| seq/s/gpu | 4.5700 |
| tokens/s/gpu(SDK 口径,仅首 token) | 4.570 |

### 在 max_bs=22 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 10.41 |
| 激活 activations | 32.43 |
| NCCL / 其他       | 4.20 |
| **合计**          | **76.97** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=22 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=22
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
| TTFT(单请求 prefill) | 4813.896 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 4.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2876.495 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 92.376 ms |
| MFU(Σ sol_math / 每步实测) | 69.30% |
| MBU(Σ sol_mem / 每步实测)  | 2.23% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 10.41 |
| 激活 activations  | 32.43 |
| NCCL / 其他        | 4.20 |
| **合计**           | **76.97** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1902.313 | 45.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1285.197 | 31.0% | 1 |
| GEMM | 766.209 | 18.5% | 3 |
| Attention | 165.280 | 4.0% | 5 |
| Elementwise / Norm | 32.063 | 0.8% | 3 |
| **合计** | **4151.063** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.76405` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.790699` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000772084` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.790699` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**10**

### 在 max_bs=10 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4937.324 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **64812.0** |
| prefill tokens/s(单 prefill worker) | 64812.0 |
| seq/s(请求速率) | 16.203 |
| seq/s/gpu | 2.0250 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.025 |

### 在 max_bs=10 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 4.73 |
| 激活 activations | 14.74 |
| NCCL / 其他       | 4.20 |
| **合计**          | **41.05** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=10 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=10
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
| TTFT(单请求 prefill) | 4937.324 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2459.480 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 105.290 ms |
| MFU(Σ sol_math / 每步实测) | 51.10% |
| MBU(Σ sol_mem / 每步实测)  | 2.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 4.73 |
| 激活 activations  | 14.74 |
| NCCL / 其他        | 4.20 |
| **合计**           | **41.05** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4483.986 | 93.2% | 1 |
| MoE 计算 | 175.532 | 3.6% | 1 |
| GEMM | 74.799 | 1.6% | 3 |
| Elementwise / Norm | 48.177 | 1.0% | 3 |
| Attention | 30.623 | 0.6% | 5 |
| **合计** | **4813.116** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.775802` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79381` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00255661` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.79381` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 913.814 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **17929244.0** |
| prefill tokens/s(单 prefill worker) | 17929244.0 |
| seq/s(请求速率) | 4482.311 |
| seq/s/gpu | 70.0360 |
| tokens/s/gpu(SDK 口径,仅首 token) | 70.036 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 30.28 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **133.32** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 913.814 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 70.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 441.704 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 44.009 ms |
| MFU(Σ sol_math / 每步实测) | 50.95% |
| MBU(Σ sol_mem / 每步实测)  | 5.08% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 30.28 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **133.32** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 767.324 | 88.5% | 1 |
| MoE 计算 | 44.936 | 5.2% | 1 |
| Elementwise / Norm | 22.583 | 2.6% | 3 |
| GEMM | 20.792 | 2.4% | 3 |
| Attention | 11.294 | 1.3% | 5 |
| **合计** | **866.928** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.749668` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.786794` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000186138` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.786794` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3688.613 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **555224.0** |
| prefill tokens/s(单 prefill worker) | 555224.0 |
| seq/s(请求速率) | 138.806 |
| seq/s/gpu | 17.3510 |
| tokens/s/gpu(SDK 口径,仅首 token) | 17.351 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 30.28 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **146.20** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 3688.613 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 17.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1832.556 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 122.752 ms |
| MFU(Σ sol_math / 每步实测) | 51.89% |
| MBU(Σ sol_mem / 每步实测)  | 3.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 30.28 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.20** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3112.675 | 88.1% | 1 |
| MoE 计算 | 223.207 | 6.3% | 1 |
| GEMM | 95.072 | 2.7% | 3 |
| Elementwise / Norm | 61.446 | 1.7% | 3 |
| Attention | 38.900 | 1.1% | 5 |
| **合计** | **3531.300** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | b300_sxm | b200_sxm | gb300 | gb200 | h20 | mi308x | mi355x | ascend_950pr | h800_sxm | l20 | h20_96gb | h100_sxm | h200_sxm | vera_rubin | rtx4090_48gb | rtx_pro_6000 | rtx4090 | rtx_pro_5000 | rtx5090 | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 288 GiB | 180 GiB | 278 GiB | 185 GiB | 141 GiB | 192 GiB | 288 GiB | 128 GiB | 80 GiB | 48 GiB | 96 GiB | 80 GiB | 141 GiB | 288 GiB | 48 GiB | 96 GiB | 24 GiB | 72 GiB | 32 GiB | b200_sxm=0.62×, gb300=0.96×, gb200=0.64×, h20=0.49×, mi308x=0.67×, mi355x=1.00×, ascend_950pr=0.44×, h800_sxm=0.28×, l20=0.17×, h20_96gb=0.33×, h100_sxm=0.28×, h200_sxm=0.49×, vera_rubin=1.00×, rtx4090_48gb=0.17×, rtx_pro_6000=0.33×, rtx4090=0.08×, rtx_pro_5000=0.25×, rtx5090=0.11× |
| HBM 带宽 | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 4.1 TB/s | 5.3 TB/s | 8.0 TB/s | 1.6 TB/s | 3.4 TB/s | 0.9 TB/s | 4.1 TB/s | 3.4 TB/s | 4.8 TB/s | 22.0 TB/s | 1.0 TB/s | 1.6 TB/s | 1.0 TB/s | 1.3 TB/s | 1.8 TB/s | b200_sxm=1.00×, gb300=1.00×, gb200=1.00×, h20=0.51×, mi308x=0.66×, mi355x=1.00×, ascend_950pr=0.20×, h800_sxm=0.42×, l20=0.11×, h20_96gb=0.51×, h100_sxm=0.42×, h200_sxm=0.60×, vera_rubin=2.75×, rtx4090_48gb=0.13×, rtx_pro_6000=0.20×, rtx4090=0.13×, rtx_pro_5000=0.17×, rtx5090=0.23× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 148 TFLOPS | 203 TFLOPS | 2517 TFLOPS | 425 TFLOPS | 989 TFLOPS | 239 TFLOPS | 148 TFLOPS | 989 TFLOPS | 989 TFLOPS | 8750 TFLOPS | 330 TFLOPS | 468 TFLOPS | 330 TFLOPS | 274 TFLOPS | 419 TFLOPS | b200_sxm=1.00×, gb300=1.11×, gb200=1.11×, h20=0.07×, mi308x=0.09×, mi355x=1.12×, ascend_950pr=0.19×, h800_sxm=0.44×, l20=0.11×, h20_96gb=0.07×, h100_sxm=0.44×, h200_sxm=0.44×, vera_rubin=3.89×, rtx4090_48gb=0.15×, rtx_pro_6000=0.21×, rtx4090=0.15×, rtx_pro_5000=0.12×, rtx5090=0.19× |
| FP8 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 296 TFLOPS | 406 TFLOPS | 5033 TFLOPS | 800 TFLOPS | 1979 TFLOPS | 478 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 1978 TFLOPS | 17500 TFLOPS | 661 TFLOPS | 1000 TFLOPS | 661 TFLOPS | 549 TFLOPS | 838 TFLOPS | b200_sxm=1.00×, gb300=1.11×, gb200=1.11×, h20=0.07×, mi308x=0.09×, mi355x=1.12×, ascend_950pr=0.18×, h800_sxm=0.44×, l20=0.11×, h20_96gb=0.07×, h100_sxm=0.44×, h200_sxm=0.44×, vera_rubin=3.89×, rtx4090_48gb=0.15×, rtx_pro_6000=0.22×, rtx4090=0.15×, rtx_pro_5000=0.12×, rtx5090=0.19× |
| FP4 TFLOPS | 13125 TFLOPS | 9000 TFLOPS | 15000 TFLOPS | 10000 TFLOPS | — | — | 10066 TFLOPS | 1600 TFLOPS | — | — | — | — | — | 50000 TFLOPS | — | 2000 TFLOPS | — | 1098 TFLOPS | 1678 TFLOPS | b200_sxm=0.69×, gb300=1.14×, gb200=0.76×, h20=—, mi308x=—, mi355x=0.77×, ascend_950pr=0.12×, h800_sxm=—, l20=—, h20_96gb=—, h100_sxm=—, h200_sxm=—, vera_rubin=3.81×, rtx4090_48gb=—, rtx_pro_6000=0.15×, rtx4090=—, rtx_pro_5000=0.08×, rtx5090=0.13× |
| TDP | 1400 W | 1000 W | 1400 W | 1200 W | 400 W | 650 W | 750 W | 600 W | 700 W | 275 W | 500 W | 700 W | 700 W | 1600 W | 450 W | 600 W | 450 W | 250 W | 575 W | b200_sxm=0.71×, gb300=1.00×, gb200=0.86×, h20=0.29×, mi308x=0.46×, mi355x=0.54×, ascend_950pr=0.43×, h800_sxm=0.50×, l20=0.20×, h20_96gb=0.36×, h100_sxm=0.50×, h200_sxm=0.50×, vera_rubin=1.14×, rtx4090_48gb=0.32×, rtx_pro_6000=0.43×, rtx4090=0.32×, rtx_pro_5000=0.18×, rtx5090=0.41× |
| SM 架构版本 | 103 | 100 | 103 | 100 | 90 | 0 | 0 | 0 | 90 | 89 | 90 | 90 | 90 | 110 | 89 | 100 | 89 | 100 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 4 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 448 GB/s | 538 GB/s | 150 GB/s | 200 GB/s | 25 GB/s | 450 GB/s | 450 GB/s | 450 GB/s | 1800 GB/s | 28 GB/s | 48 GB/s | 28 GB/s | 48 GB/s | 48 GB/s | b200_sxm=1.00×, gb300=1.00×, gb200=1.00×, h20=0.50×, mi308x=0.50×, mi355x=0.60×, ascend_950pr=0.17×, h800_sxm=0.22×, l20=0.03×, h20_96gb=0.50×, h100_sxm=0.50×, h200_sxm=0.50×, vera_rubin=2.00×, rtx4090_48gb=0.03×, rtx_pro_6000=0.05×, rtx4090=0.03×, rtx_pro_5000=0.05×, rtx5090=0.05× |
| 节点间单 GPU 带宽 | 100 GB/s | 100 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | b200_sxm=1.00×, gb300=9.00×, gb200=9.00×, h20=0.50×, mi308x=0.50×, mi355x=0.50×, ascend_950pr=0.50×, h800_sxm=0.50×, l20=0.50×, h20_96gb=0.50×, h100_sxm=0.50×, h200_sxm=0.50×, vera_rubin=18.00×, rtx4090_48gb=0.50×, rtx_pro_6000=0.50×, rtx4090=0.50×, rtx_pro_5000=0.50×, rtx5090=0.50× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | fullmesh | fullmesh | nvswitch | pcie | nvswitch | nvswitch | nvswitch | nvswitch | pcie | pcie | pcie | pcie | pcie | — |
| PCIe 带宽 | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | b200_sxm=1.00×, gb300=0.50×, gb200=0.50×, h20=0.50×, mi308x=0.50×, mi355x=0.50×, ascend_950pr=0.50×, h800_sxm=0.50×, l20=0.25×, h20_96gb=0.50×, h100_sxm=0.50×, h200_sxm=0.50×, vera_rubin=1.00×, rtx4090_48gb=0.25×, rtx_pro_6000=0.50×, rtx4090=0.25×, rtx_pro_5000=0.50×, rtx5090=0.50× |

## 端到端对比

| 指标 | b300_sxm | b200_sxm | gb300 | gb200 | h20 | mi308x | mi355x | ascend_950pr | h800_sxm | l20 | h20_96gb | h100_sxm | h200_sxm | vera_rubin | rtx4090_48gb | rtx_pro_6000 | rtx4090 | rtx_pro_5000 | rtx5090 | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **11** | **10** | **11** | **11** | **1** | **1** | **7** | **1** | **3** | **1** | **1** | **4** | **4** | **28** | **1** | **1** | **1** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 88 | 80 | 704 | 704 | 8 | 8 | 56 | 4 | 24 | 8 | 8 | 32 | 32 | 1792 | 8 | 8 | 8 | 8 | 8 | — |
| TTFT | 4914.647 ms | 4604.560 ms | 4635.406 ms | 4778.432 ms | 5028.125 ms | 3855.559 ms | 4414.959 ms | 2904.591 ms | 4718.378 ms | 9825.453 ms | 5028.125 ms | 4378.673 ms | 4354.641 ms | 4549.221 ms | 8285.703 ms | 4804.216 ms | 8285.703 ms | 5774.610 ms | 5025.258 ms | b200_sxm=0.94×, gb300=0.94×, gb200=0.97×, h20=1.02×, mi308x=0.78×, mi355x=0.90×, ascend_950pr=0.59×, h800_sxm=0.96×, l20=2.00×, h20_96gb=1.02×, h100_sxm=0.89×, h200_sxm=0.89×, vera_rubin=0.93×, rtx4090_48gb=1.69×, rtx_pro_6000=0.98×, rtx4090=1.69×, rtx_pro_5000=1.17×, rtx5090=1.02×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | b200_sxm=—, gb300=—, gb200=—, h20=—, mi308x=—, mi355x=—, ascend_950pr=—, h800_sxm=—, l20=—, h20_96gb=—, h100_sxm=—, h200_sxm=—, vera_rubin=—, rtx4090_48gb=—, rtx_pro_6000=—, rtx4090=—, rtx_pro_5000=—, rtx5090=—  (越低越好) |
| tokens/s/gpu | 2.238 | 2.172 | 2.373 | 2.302 | 0.199 | 0.259 | 1.586 | 0.344 | 0.636 | 0.102 | 0.199 | 0.914 | 0.919 | 6.155 | 0.121 | 0.208 | 0.121 | 0.173 | 0.199 | b200_sxm=0.97×, gb300=1.06×, gb200=1.03×, h20=0.09×, mi308x=0.12×, mi355x=0.71×, ascend_950pr=0.15×, h800_sxm=0.28×, l20=0.05×, h20_96gb=0.09×, h100_sxm=0.41×, h200_sxm=0.41×, vera_rubin=2.75×, rtx4090_48gb=0.05×, rtx_pro_6000=0.09×, rtx4090=0.05×, rtx_pro_5000=0.08×, rtx5090=0.09×  (越高越好) |
| Σ sol_math(SDK 口径) | 1608.112 ms | 1571.005 ms | 1546.053 ms | 1660.474 ms | 1652.579 ms | 1298.988 ms | 1746.053 ms | 1042.777 ms | 1947.092 ms | 4347.216 ms | 1652.579 ms | 1640.094 ms | 1640.094 ms | 1706.695 ms | 3728.134 ms | 2070.225 ms | 3728.134 ms | 2296.894 ms | 2123.179 ms | b200_sxm=0.98×, gb300=0.96×, gb200=1.03×, h20=1.03×, mi308x=0.81×, mi355x=1.09×, ascend_950pr=0.65×, h800_sxm=1.21×, l20=2.70×, h20_96gb=1.03×, h100_sxm=1.02×, h200_sxm=1.02×, vera_rubin=1.06×, rtx4090_48gb=2.32×, rtx_pro_6000=1.29×, rtx4090=2.32×, rtx_pro_5000=1.43×, rtx5090=1.32×  (越低越好) |
| Σ sol_mem(SDK 口径) | 167.967 ms | 152.895 ms | 166.239 ms | 166.239 ms | 48.221 ms | 37.303 ms | 107.680 ms | 96.127 ms | 158.594 ms | 228.826 ms | 48.221 ms | 208.383 ms | 145.434 ms | 153.621 ms | 196.137 ms | 86.415 ms | 196.137 ms | 102.682 ms | 76.669 ms | b200_sxm=0.91×, gb300=0.99×, gb200=0.99×, h20=0.29×, mi308x=0.22×, mi355x=0.64×, ascend_950pr=0.57×, h800_sxm=0.94×, l20=1.36×, h20_96gb=0.29×, h100_sxm=1.24×, h200_sxm=0.87×, vera_rubin=0.91×, rtx4090_48gb=1.17×, rtx_pro_6000=0.51×, rtx4090=1.17×, rtx_pro_5000=0.61×, rtx5090=0.46×  (越低越好) |
| MFU | 53.51 % | 54.77 % | 53.01 % | 54.27 % | 69.14 % | 67.25 % | 52.47 % | 54.11 % | 55.10 % | 53.07 % | 69.14 % | 58.60 % | 59.11 % | 51.74 % | 52.49 % | 51.48 % | 52.49 % | 52.79 % | 51.89 % | b200_sxm=1.02×, gb300=0.99×, gb200=1.01×, h20=1.29×, mi308x=1.26×, mi355x=0.98×, ascend_950pr=1.01×, h800_sxm=1.03×, l20=0.99×, h20_96gb=1.29×, h100_sxm=1.10×, h200_sxm=1.10×, vera_rubin=0.97×, rtx4090_48gb=0.98×, rtx_pro_6000=0.96×, rtx4090=0.98×, rtx_pro_5000=0.99×, rtx5090=0.97×  (越高越好) |
| MBU | 5.59 % | 5.33 % | 5.70 % | 5.43 % | 2.02 % | 1.93 % | 3.24 % | 4.99 % | 4.49 % | 2.79 % | 2.02 % | 7.45 % | 5.24 % | 4.66 % | 2.76 % | 2.15 % | 2.76 % | 2.36 % | 1.87 % | b200_sxm=0.95×, gb300=1.02×, gb200=0.97×, h20=0.36×, mi308x=0.35×, mi355x=0.58×, ascend_950pr=0.89×, h800_sxm=0.80×, l20=0.50×, h20_96gb=0.36×, h100_sxm=1.33×, h200_sxm=0.94×, vera_rubin=0.83×, rtx4090_48gb=0.49×, rtx_pro_6000=0.38×, rtx4090=0.49×, rtx_pro_5000=0.42×, rtx5090=0.34×  (越高越好) |
| 显存合计 / 容量 | 192.9 / 288 GiB (✅) | 177.3 / 180 GiB (✅) | 180.0 / 278 GiB (✅) | 180.0 / 185 GiB (✅) | 49.7 / 141 GiB (✅) | 49.7 / 192 GiB (✅) | 130.6 / 288 GiB (✅) | 51.9 / 128 GiB (✅) | 80.9 / 80 GiB (✅) | 49.7 / 48 GiB (✅) | 49.7 / 96 GiB (✅) | 96.4 / 80 GiB (✅) | 96.4 / 141 GiB (✅) | 444.8 / 288 GiB (✅) | 49.7 / 48 GiB (✅) | 37.2 / 96 GiB (✅) | 49.7 / 24 GiB (❌ OOM) | 37.2 / 72 GiB (✅) | 37.2 / 32 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | b300_sxm | b200_sxm | gb300 | gb200 | h20 | mi308x | mi355x | ascend_950pr | h800_sxm | l20 | h20_96gb | h100_sxm | h200_sxm | vera_rubin | rtx4090_48gb | rtx_pro_6000 | rtx4090 | rtx_pro_5000 | rtx5090 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=11  TPOT=4914.65ms  tok/s/gpu=572992.0 | — | — | max_bs=10  TPOT=4604.56ms  tok/s/gpu=555968.0 | max_bs=11  TPOT=4635.41ms  tok/s/gpu=4860000.0 | max_bs=11  TPOT=4778.43ms  tok/s/gpu=4714528.0 | — | max_bs=1  TPOT=3855.56ms  tok/s/gpu=66400.0 | max_bs=7  TPOT=4414.96ms  tok/s/gpu=405888.0 | — | max_bs=1  TPOT=2904.59ms  tok/s/gpu=44064.0 | max_bs=3  TPOT=4718.38ms  tok/s/gpu=162752.0 | — | — | max_bs=4  TPOT=4378.67ms  tok/s/gpu=233856.0 | — | max_bs=4  TPOT=4354.64ms  tok/s/gpu=235136.0 | max_bs=28  TPOT=4549.22ms  tok/s/gpu=12605248.0 | — | max_bs=1  TPOT=4804.22ms  tok/s/gpu=53280.0 | — | — | — |

## 大类耗时对比

| 算子大类 | b300_sxm | b200_sxm | gb300 | gb200 | h20 | mi308x | mi355x | ascend_950pr | h800_sxm | l20 | h20_96gb | h100_sxm | h200_sxm | vera_rubin | rtx4090_48gb | rtx_pro_6000 | rtx4090 | rtx_pro_5000 | rtx5090 | 差值(vs b300_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2105.800 ms | 1914.589 ms | 2105.800 ms | 2105.800 ms | 384.902 ms | 468.922 ms | 2723.901 ms | 1395.588 ms | 2583.827 ms | 6886.073 ms | 384.902 ms | 1532.167 ms | 1532.167 ms | 2679.433 ms | 6148.545 ms | 3587.685 ms | 6148.545 ms | 3587.685 ms | 3587.685 ms | -191.211 ms | 0.91× |
| MoE 计算 | 235.380 ms | 312.056 ms | 205.957 ms | 308.936 ms | 948.820 ms | 691.750 ms | 195.306 ms | 175.532 ms | 425.746 ms | 587.554 ms | 948.820 ms | 567.949 ms | 567.949 ms | 157.276 ms | 424.887 ms | 140.425 ms | 424.887 ms | 255.784 ms | 167.372 ms | +76.677 ms | 1.33× |
| Attention | 476.901 ms | 433.560 ms | 429.226 ms | 429.226 ms | 659.051 ms | 480.531 ms | 271.408 ms | 243.943 ms | 295.806 ms | 408.173 ms | 659.051 ms | 394.558 ms | 394.558 ms | 312.205 ms | 295.210 ms | 195.184 ms | 295.210 ms | 355.404 ms | 232.888 ms | -43.341 ms | 0.91× |
| GEMM | 102.900 ms | 131.687 ms | 91.458 ms | 131.505 ms | 382.163 ms | 278.622 ms | 83.189 ms | 73.497 ms | 172.996 ms | 238.187 ms | 382.163 ms | 230.760 ms | 228.757 ms | 71.673 ms | 173.543 ms | 59.854 ms | 173.543 ms | 106.590 ms | 69.744 ms | +28.787 ms | 1.28× |
| Elementwise / Norm | 84.348 ms | 76.714 ms | 84.348 ms | 84.348 ms | 15.270 ms | 11.898 ms | 53.812 ms | 38.545 ms | 55.066 ms | 71.059 ms | 15.270 ms | 73.296 ms | 51.268 ms | 78.102 ms | 60.962 ms | 38.616 ms | 60.962 ms | 45.815 ms | 34.304 ms | -7.634 ms | 0.91× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`b200_sxm` 单卡吞吐(tokens/s/gpu)= **2.2**,`b300_sxm` = **2.2**,后者高 **1.03×**。问:为什么 `b200_sxm` 吞吐更低?

### 第一步:`b200_sxm` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `b200_sxm` 的 TTFT?

| 算子大类 | `b200_sxm` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1914.589  (66.7%) | 2105.800  (70.1%) |
| Attention | 433.560  (15.1%) | 476.901  (15.9%) |
| MoE 计算 | 312.056  (10.9%) | 235.380  (7.8%) |
| GEMM | 131.687  (4.6%) | 102.900  (3.4%) |
| Elementwise / Norm | 76.714  (2.7%) | 84.348  (2.8%) |

### 第三步:根因 —— 哪个硬件轴让 `b200_sxm` 受限?

- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`b200_sxm` 耗 **1914.59 ms**,占 67%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `b200_sxm` 此轴 = 4.500e+15,`b300_sxm` = 4.500e+15(差 **1.00×**)。  若 `b200_sxm` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 1914.59 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **Attention**(`b200_sxm` 耗 **433.56 ms**,占 15%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `b200_sxm` 此轴 = 4.500e+15,`b300_sxm` = 4.500e+15(差 **1.00×**)。  若 `b200_sxm` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 433.56 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`b200_sxm` 耗 **312.06 ms**,占 11%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `b200_sxm` 此轴 = 4.500e+15,`b300_sxm` = 4.500e+15(差 **1.00×**)。  若 `b200_sxm` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 312.06 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**11**

### 在 max_bs=11 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4914.647 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **572992.0** |
| prefill tokens/s(单 prefill worker) | 572992.0 |
| seq/s(请求速率) | 17.906 |
| seq/s/gpu | 2.2380 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.238 |

### 在 max_bs=11 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 41.63 |
| 激活 activations | 129.71 |
| NCCL / 其他       | 4.20 |
| **合计**          | **192.92** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=11 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=11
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
| TTFT(单请求 prefill) | 4914.647 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1608.112 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 167.967 ms |
| MFU(Σ sol_math / 每步实测) | 53.51% |
| MBU(Σ sol_mem / 每步实测)  | 5.59% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 41.63 |
| 激活 activations  | 129.71 |
| NCCL / 其他        | 4.20 |
| **合计**           | **192.92** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2105.800 | 70.1% | 1 |
| Attention | 476.901 | 15.9% | 5 |
| MoE 计算 | 235.380 | 7.8% | 1 |
| GEMM | 102.900 | 3.4% | 3 |
| Elementwise / Norm | 84.348 | 2.8% | 3 |
| **合计** | **3005.329** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786043` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796465` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796465` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**10**

### 在 max_bs=10 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4604.560 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **555968.0** |
| prefill tokens/s(单 prefill worker) | 555968.0 |
| seq/s(请求速率) | 17.374 |
| seq/s/gpu | 2.1720 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.172 |

### 在 max_bs=10 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 37.84 |
| 激活 activations | 117.92 |
| NCCL / 其他       | 4.20 |
| **合计**          | **177.34** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=10 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=10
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
| TTFT(单请求 prefill) | 4604.560 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1571.005 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 152.895 ms |
| MFU(Σ sol_math / 每步实测) | 54.77% |
| MBU(Σ sol_mem / 每步实测)  | 5.33% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 37.84 |
| 激活 activations  | 117.92 |
| NCCL / 其他        | 4.20 |
| **合计**           | **177.34** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1914.589 | 66.7% | 1 |
| Attention | 433.560 | 15.1% | 5 |
| MoE 计算 | 312.056 | 10.9% | 1 |
| GEMM | 131.687 | 4.6% | 3 |
| Elementwise / Norm | 76.714 | 2.7% | 3 |
| **合计** | **2868.607** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.784674` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796113` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796113` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**11**

### 在 max_bs=11 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4635.406 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **4860000.0** |
| prefill tokens/s(单 prefill worker) | 4860000.0 |
| seq/s(请求速率) | 151.875 |
| seq/s/gpu | 2.3730 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.373 |

### 在 max_bs=11 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 41.63 |
| 激活 activations | 129.71 |
| NCCL / 其他       | 4.20 |
| **合计**          | **180.04** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=11 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=11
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
| TTFT(单请求 prefill) | 4635.406 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1546.053 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 166.239 ms |
| MFU(Σ sol_math / 每步实测) | 53.01% |
| MBU(Σ sol_mem / 每步实测)  | 5.70% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 41.63 |
| 激活 activations  | 129.71 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.04** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2105.800 | 72.2% | 1 |
| Attention | 429.226 | 14.7% | 5 |
| MoE 计算 | 205.957 | 7.1% | 1 |
| GEMM | 91.458 | 3.1% | 3 |
| Elementwise / Norm | 84.348 | 2.9% | 3 |
| **合计** | **2916.790** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786043` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796465` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796465` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**11**

### 在 max_bs=11 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4778.432 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **4714528.0** |
| prefill tokens/s(单 prefill worker) | 4714528.0 |
| seq/s(请求速率) | 147.329 |
| seq/s/gpu | 2.3020 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.302 |

### 在 max_bs=11 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 41.63 |
| 激活 activations | 129.71 |
| NCCL / 其他       | 4.20 |
| **合计**          | **180.04** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=11 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=11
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
| TTFT(单请求 prefill) | 4778.432 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1660.474 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 166.239 ms |
| MFU(Σ sol_math / 每步实测) | 54.27% |
| MBU(Σ sol_mem / 每步实测)  | 5.43% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 41.63 |
| 激活 activations  | 129.71 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.04** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2105.800 | 68.8% | 1 |
| Attention | 429.226 | 14.0% | 5 |
| MoE 计算 | 308.936 | 10.1% | 1 |
| GEMM | 131.505 | 4.3% | 3 |
| Elementwise / Norm | 84.348 | 2.8% | 3 |
| **合计** | **3059.815** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786043` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796465` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796465` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 5028.125 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1652.579 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 48.221 ms |
| MFU(Σ sol_math / 每步实测) | 69.14% |
| MBU(Σ sol_mem / 每步实测)  | 2.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **49.71** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 948.820 | 39.7% | 1 |
| Attention | 659.051 | 27.6% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 384.902 | 16.1% | 1 |
| GEMM | 382.163 | 16.0% | 3 |
| Elementwise / Norm | 15.270 | 0.6% | 3 |
| **合计** | **2390.207** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.727208` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.780469` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.780469` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3855.559 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **66400.0** |
| prefill tokens/s(单 prefill worker) | 66400.0 |
| seq/s(请求速率) | 2.075 |
| seq/s/gpu | 0.2590 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.259 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 3.78 |
| 激活 activations | 11.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **49.71** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 3855.559 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1298.988 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.303 ms |
| MFU(Σ sol_math / 每步实测) | 67.25% |
| MBU(Σ sol_mem / 每步实测)  | 1.93% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **49.71** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 691.750 | 35.8% | 1 |
| Attention | 480.531 | 24.9% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 468.922 | 24.3% | 1 |
| GEMM | 278.622 | 14.4% | 3 |
| Elementwise / Norm | 11.898 | 0.6% | 3 |
| **合计** | **1931.723** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.708344` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.774932` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000772084` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.774932` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**7**

### 在 max_bs=7 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4414.959 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **405888.0** |
| prefill tokens/s(单 prefill worker) | 405888.0 |
| seq/s(请求速率) | 12.684 |
| seq/s/gpu | 1.5860 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.586 |

### 在 max_bs=7 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 26.49 |
| 激活 activations | 82.54 |
| NCCL / 其他       | 4.20 |
| **合计**          | **130.61** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=7 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=7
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
| TTFT(单请求 prefill) | 4414.959 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1746.053 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 107.680 ms |
| MFU(Σ sol_math / 每步实测) | 52.47% |
| MBU(Σ sol_mem / 每步实测)  | 3.24% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 26.49 |
| 激活 activations  | 82.54 |
| NCCL / 其他        | 4.20 |
| **合计**           | **130.61** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2723.901 | 81.9% | 1 |
| Attention | 271.408 | 8.2% | 5 |
| MoE 计算 | 195.306 | 5.9% | 1 |
| GEMM | 83.189 | 2.5% | 3 |
| Elementwise / Norm | 53.812 | 1.6% | 3 |
| **合计** | **3327.617** | 100.0% | 13 |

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
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.794458` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2904.591 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **44064.0** |
| prefill tokens/s(单 prefill worker) | 44064.0 |
| seq/s(请求速率) | 1.377 |
| seq/s/gpu | 0.3440 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.344 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 32.09 |
| KV cache         | 3.78 |
| 激活 activations | 11.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **51.87** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 2904.591 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1042.777 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 96.127 ms |
| MFU(Σ sol_math / 每步实测) | 54.11% |
| MBU(Σ sol_mem / 每步实测)  | 4.99% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 32.09 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **51.87** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1395.588 | 72.4% | 1 |
| Attention | 243.943 | 12.7% | 5 |
| MoE 计算 | 175.532 | 9.1% | 1 |
| GEMM | 73.497 | 3.8% | 3 |
| Elementwise / Norm | 38.545 | 2.0% | 3 |
| **合计** | **1927.104** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.769925` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.792263` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00255183` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.792263` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4718.378 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **162752.0** |
| prefill tokens/s(单 prefill worker) | 162752.0 |
| seq/s(请求速率) | 5.086 |
| seq/s/gpu | 0.6360 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.636 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 11.35 |
| 激活 activations | 35.38 |
| NCCL / 其他       | 4.20 |
| **合计**          | **80.86** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4718.378 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1947.092 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 158.594 ms |
| MFU(Σ sol_math / 每步实测) | 55.10% |
| MBU(Σ sol_mem / 每步实测)  | 4.49% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 11.35 |
| 激活 activations  | 35.38 |
| NCCL / 其他        | 4.20 |
| **合计**           | **80.86** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2583.827 | 73.1% | 1 |
| MoE 计算 | 425.746 | 12.0% | 1 |
| Attention | 295.806 | 8.4% | 5 |
| GEMM | 172.996 | 4.9% | 3 |
| Elementwise / Norm | 55.066 | 1.6% | 3 |
| **合计** | **3533.441** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.778769` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.794584` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.794584` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 9825.453 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4347.216 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 228.826 ms |
| MFU(Σ sol_math / 每步实测) | 53.07% |
| MBU(Σ sol_mem / 每步实测)  | 2.79% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **49.71** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6886.073 | 84.1% | 1 |
| MoE 计算 | 587.554 | 7.2% | 1 |
| Attention | 408.173 | 5.0% | 5 |
| GEMM | 238.187 | 2.9% | 3 |
| Elementwise / Norm | 71.059 | 0.9% | 3 |
| **合计** | **8191.045** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783474` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795803` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795803` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 5028.125 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1652.579 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 48.221 ms |
| MFU(Σ sol_math / 每步实测) | 69.14% |
| MBU(Σ sol_mem / 每步实测)  | 2.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **49.71** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 948.820 | 39.7% | 1 |
| Attention | 659.051 | 27.6% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 384.902 | 16.1% | 1 |
| GEMM | 382.163 | 16.0% | 3 |
| Elementwise / Norm | 15.270 | 0.6% | 3 |
| **合计** | **2390.207** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.727208` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.780469` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.780469` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4378.673 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **233856.0** |
| prefill tokens/s(单 prefill worker) | 233856.0 |
| seq/s(请求速率) | 7.308 |
| seq/s/gpu | 0.9140 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.914 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 15.14 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **96.44** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=4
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
| TTFT(单请求 prefill) | 4378.673 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1640.094 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 208.383 ms |
| MFU(Σ sol_math / 每步实测) | 58.60% |
| MBU(Σ sol_mem / 每步实测)  | 7.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 15.14 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **96.44** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1532.167 | 54.7% | 1 |
| MoE 计算 | 567.949 | 20.3% | 1 |
| Attention | 394.558 | 14.1% | 5 |
| GEMM | 230.760 | 8.2% | 3 |
| Elementwise / Norm | 73.296 | 2.6% | 3 |
| **合计** | **2798.730** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.78397` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795931` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795931` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4354.641 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **235136.0** |
| prefill tokens/s(单 prefill worker) | 235136.0 |
| seq/s(请求速率) | 7.348 |
| seq/s/gpu | 0.9190 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.919 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 15.14 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **96.44** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=4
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
| TTFT(单请求 prefill) | 4354.641 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1640.094 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 145.434 ms |
| MFU(Σ sol_math / 每步实测) | 59.11% |
| MBU(Σ sol_mem / 每步实测)  | 5.24% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 15.14 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **96.44** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1532.167 | 55.2% | 1 |
| MoE 计算 | 567.949 | 20.5% | 1 |
| Attention | 394.558 | 14.2% | 5 |
| GEMM | 228.757 | 8.2% | 3 |
| Elementwise / Norm | 51.268 | 1.8% | 3 |
| **合计** | **2774.699** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.77723` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.794183` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000852424` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.794183` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**28**

### 在 max_bs=28 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4549.221 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **12605248.0** |
| prefill tokens/s(单 prefill worker) | 12605248.0 |
| seq/s(请求速率) | 393.914 |
| seq/s/gpu | 6.1550 |
| tokens/s/gpu(SDK 口径,仅首 token) | 6.155 |

### 在 max_bs=28 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 105.96 |
| 激活 activations | 330.18 |
| NCCL / 其他       | 4.20 |
| **合计**          | **444.84** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=28 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=28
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
| TTFT(单请求 prefill) | 4549.221 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 6.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1706.695 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 153.621 ms |
| MFU(Σ sol_math / 每步实测) | 51.74% |
| MBU(Σ sol_mem / 每步实测)  | 4.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 105.96 |
| 激活 activations  | 330.18 |
| NCCL / 其他        | 4.20 |
| **合计**           | **444.84** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2679.433 | 81.2% | 1 |
| Attention | 312.205 | 9.5% | 5 |
| MoE 计算 | 157.276 | 4.8% | 1 |
| Elementwise / Norm | 78.102 | 2.4% | 3 |
| GEMM | 71.673 | 2.2% | 3 |
| **合计** | **3298.689** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.784943` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796182` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000186138` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796182` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 8285.703 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3728.134 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 196.137 ms |
| MFU(Σ sol_math / 每步实测) | 52.49% |
| MBU(Σ sol_mem / 每步实测)  | 2.76% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **49.71** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6148.545 | 86.6% | 1 |
| MoE 计算 | 424.887 | 6.0% | 1 |
| Attention | 295.210 | 4.2% | 5 |
| GEMM | 173.543 | 2.4% | 3 |
| Elementwise / Norm | 60.962 | 0.9% | 3 |
| **合计** | **7103.147** | 100.0% | 13 |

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


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4804.216 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **53280.0** |
| prefill tokens/s(单 prefill worker) | 53280.0 |
| seq/s(请求速率) | 1.665 |
| seq/s/gpu | 0.2080 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.208 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 3.78 |
| 激活 activations | 11.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **37.16** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 4804.216 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2070.225 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 86.415 ms |
| MFU(Σ sol_math / 每步实测) | 51.48% |
| MBU(Σ sol_mem / 每步实测)  | 2.15% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **37.16** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3587.685 | 89.2% | 1 |
| Attention | 195.184 | 4.9% | 5 |
| MoE 计算 | 140.425 | 3.5% | 1 |
| GEMM | 59.854 | 1.5% | 3 |
| Elementwise / Norm | 38.616 | 1.0% | 3 |
| **合计** | **4021.765** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.769979` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.792277` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00255661` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.792277` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 8285.703 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3728.134 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 196.137 ms |
| MFU(Σ sol_math / 每步实测) | 52.49% |
| MBU(Σ sol_mem / 每步实测)  | 2.76% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **49.71** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6148.545 | 86.6% | 1 |
| MoE 计算 | 424.887 | 6.0% | 1 |
| Attention | 295.210 | 4.2% | 5 |
| GEMM | 173.543 | 2.4% | 3 |
| Elementwise / Norm | 60.962 | 0.9% | 3 |
| **合计** | **7103.147** | 100.0% | 13 |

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


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 5774.610 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2296.894 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 102.682 ms |
| MFU(Σ sol_math / 每步实测) | 52.79% |
| MBU(Σ sol_mem / 每步实测)  | 2.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **37.16** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3587.685 | 82.5% | 1 |
| Attention | 355.404 | 8.2% | 5 |
| MoE 计算 | 255.784 | 5.9% | 1 |
| GEMM | 106.590 | 2.4% | 3 |
| Elementwise / Norm | 45.815 | 1.1% | 3 |
| **合计** | **4351.277** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.774584` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.793491` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00303605` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.793491` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 5025.258 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2123.179 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 76.669 ms |
| MFU(Σ sol_math / 每步实测) | 51.89% |
| MBU(Σ sol_mem / 每步实测)  | 1.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **37.16** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3587.685 | 87.7% | 1 |
| Attention | 232.888 | 5.7% | 5 |
| MoE 计算 | 167.372 | 4.1% | 1 |
| GEMM | 69.744 | 1.7% | 3 |
| Elementwise / Norm | 34.304 | 0.8% | 3 |
| **合计** | **4091.992** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.766324` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791306` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.0022691` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.791306` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h20_96gb | gb200 | b300_sxm | h800_sxm | gb300 | b200_sxm | h200_sxm | mi355x | rtx_pro_6000 | mi308x | l20 | rtx4090 | rtx5090 | vera_rubin | h100_sxm | ascend_950pr | rtx4090_48gb | rtx_pro_5000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 185 GiB | 288 GiB | 80 GiB | 278 GiB | 180 GiB | 141 GiB | 288 GiB | 96 GiB | 192 GiB | 48 GiB | 24 GiB | 32 GiB | 288 GiB | 80 GiB | 128 GiB | 48 GiB | 72 GiB | h20_96gb=0.68×, gb200=1.31×, b300_sxm=2.04×, h800_sxm=0.57×, gb300=1.97×, b200_sxm=1.28×, h200_sxm=1.00×, mi355x=2.04×, rtx_pro_6000=0.68×, mi308x=1.36×, l20=0.34×, rtx4090=0.17×, rtx5090=0.23×, vera_rubin=2.04×, h100_sxm=0.57×, ascend_950pr=0.91×, rtx4090_48gb=0.34×, rtx_pro_5000=0.51× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 8.0 TB/s | 4.8 TB/s | 8.0 TB/s | 1.6 TB/s | 5.3 TB/s | 0.9 TB/s | 1.0 TB/s | 1.8 TB/s | 22.0 TB/s | 3.4 TB/s | 1.6 TB/s | 1.0 TB/s | 1.3 TB/s | h20_96gb=1.00×, gb200=1.95×, b300_sxm=1.95×, h800_sxm=0.82×, gb300=1.95×, b200_sxm=1.95×, h200_sxm=1.17×, mi355x=1.95×, rtx_pro_6000=0.39×, mi308x=1.29×, l20=0.21×, rtx4090=0.25×, rtx5090=0.44×, vera_rubin=5.37×, h100_sxm=0.82×, ascend_950pr=0.39×, rtx4090_48gb=0.25×, rtx_pro_5000=0.33× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 2517 TFLOPS | 468 TFLOPS | 203 TFLOPS | 239 TFLOPS | 330 TFLOPS | 419 TFLOPS | 8750 TFLOPS | 989 TFLOPS | 425 TFLOPS | 330 TFLOPS | 274 TFLOPS | h20_96gb=1.00×, gb200=16.89×, b300_sxm=15.20×, h800_sxm=6.68×, gb300=16.89×, b200_sxm=15.20×, h200_sxm=6.68×, mi355x=17.00×, rtx_pro_6000=3.16×, mi308x=1.37×, l20=1.61×, rtx4090=2.23×, rtx5090=2.83×, vera_rubin=59.12×, h100_sxm=6.68×, ascend_950pr=2.87×, rtx4090_48gb=2.23×, rtx_pro_5000=1.85× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 1979 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 5033 TFLOPS | 1000 TFLOPS | 406 TFLOPS | 478 TFLOPS | 661 TFLOPS | 838 TFLOPS | 17500 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 661 TFLOPS | 549 TFLOPS | h20_96gb=1.00×, gb200=16.89×, b300_sxm=15.20×, h800_sxm=6.69×, gb300=16.89×, b200_sxm=15.20×, h200_sxm=6.68×, mi355x=17.00×, rtx_pro_6000=3.38×, mi308x=1.37×, l20=1.61×, rtx4090=2.23×, rtx5090=2.83×, vera_rubin=59.12×, h100_sxm=6.68×, ascend_950pr=2.70×, rtx4090_48gb=2.23×, rtx_pro_5000=1.85× |
| FP4 TFLOPS | — | — | 10000 TFLOPS | 13125 TFLOPS | — | 15000 TFLOPS | 9000 TFLOPS | — | 10066 TFLOPS | 2000 TFLOPS | — | — | — | 1678 TFLOPS | 50000 TFLOPS | — | 1600 TFLOPS | — | 1098 TFLOPS | h20_96gb=—, gb200=—, b300_sxm=—, h800_sxm=—, gb300=—, b200_sxm=—, h200_sxm=—, mi355x=—, rtx_pro_6000=—, mi308x=—, l20=—, rtx4090=—, rtx5090=—, vera_rubin=—, h100_sxm=—, ascend_950pr=—, rtx4090_48gb=—, rtx_pro_5000=— |
| TDP | 400 W | 500 W | 1200 W | 1400 W | 700 W | 1400 W | 1000 W | 700 W | 750 W | 600 W | 650 W | 275 W | 450 W | 575 W | 1600 W | 700 W | 600 W | 450 W | 250 W | h20_96gb=1.25×, gb200=3.00×, b300_sxm=3.50×, h800_sxm=1.75×, gb300=3.50×, b200_sxm=2.50×, h200_sxm=1.75×, mi355x=1.88×, rtx_pro_6000=1.50×, mi308x=1.62×, l20=0.69×, rtx4090=1.12×, rtx5090=1.44×, vera_rubin=4.00×, h100_sxm=1.75×, ascend_950pr=1.50×, rtx4090_48gb=1.12×, rtx_pro_5000=0.62× |
| SM 架构版本 | 90 | 90 | 100 | 103 | 90 | 103 | 100 | 90 | 0 | 100 | 0 | 89 | 89 | 100 | 110 | 90 | 0 | 89 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 200 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 538 GB/s | 48 GB/s | 448 GB/s | 25 GB/s | 28 GB/s | 48 GB/s | 1800 GB/s | 450 GB/s | 150 GB/s | 28 GB/s | 48 GB/s | h20_96gb=1.00×, gb200=2.00×, b300_sxm=2.00×, h800_sxm=0.44×, gb300=2.00×, b200_sxm=2.00×, h200_sxm=1.00×, mi355x=1.19×, rtx_pro_6000=0.11×, mi308x=1.00×, l20=0.06×, rtx4090=0.06×, rtx5090=0.11×, vera_rubin=4.00×, h100_sxm=1.00×, ascend_950pr=0.33×, rtx4090_48gb=0.06×, rtx_pro_5000=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 900 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | h20_96gb=1.00×, gb200=18.00×, b300_sxm=2.00×, h800_sxm=1.00×, gb300=18.00×, b200_sxm=2.00×, h200_sxm=1.00×, mi355x=1.00×, rtx_pro_6000=1.00×, mi308x=1.00×, l20=1.00×, rtx4090=1.00×, rtx5090=1.00×, vera_rubin=36.00×, h100_sxm=1.00×, ascend_950pr=1.00×, rtx4090_48gb=1.00×, rtx_pro_5000=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | pcie | fullmesh | pcie | pcie | pcie | nvswitch | nvswitch | fullmesh | pcie | pcie | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | h20_96gb=1.00×, gb200=1.00×, b300_sxm=2.00×, h800_sxm=1.00×, gb300=1.00×, b200_sxm=2.00×, h200_sxm=1.00×, mi355x=1.00×, rtx_pro_6000=1.00×, mi308x=1.00×, l20=0.50×, rtx4090=0.50×, rtx5090=1.00×, vera_rubin=2.00×, h100_sxm=1.00×, ascend_950pr=1.00×, rtx4090_48gb=0.50×, rtx_pro_5000=1.00× |

## 端到端对比

| 指标 | h20 | h20_96gb | gb200 | b300_sxm | h800_sxm | gb300 | b200_sxm | h200_sxm | mi355x | rtx_pro_6000 | mi308x | l20 | rtx4090 | rtx5090 | vera_rubin | h100_sxm | ascend_950pr | rtx4090_48gb | rtx_pro_5000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **3** | **3** | **1** | **4** | **3** | **1** | **3** | **1** | **1** | **1** | **1** | **1** | **11** | **1** | **1** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 8 | 192 | 24 | 8 | 256 | 24 | 8 | 24 | 8 | 8 | 8 | 8 | 8 | 704 | 8 | 4 | 8 | 8 | — |
| TTFT | 16639.962 ms | 16639.962 ms | 3779.049 ms | 3983.372 ms | 4132.892 ms | 4932.938 ms | 4065.101 ms | 3165.999 ms | 4947.550 ms | 11553.392 ms | 12509.628 ms | 23725.679 ms | 19516.575 ms | 12372.590 ms | 4801.462 ms | 3178.033 ms | 8241.730 ms | 19516.575 ms | 15096.457 ms | h20_96gb=1.00×, gb200=0.23×, b300_sxm=0.24×, h800_sxm=0.25×, gb300=0.30×, b200_sxm=0.24×, h200_sxm=0.19×, mi355x=0.30×, rtx_pro_6000=0.69×, mi308x=0.75×, l20=1.43×, rtx4090=1.17×, rtx5090=0.74×, vera_rubin=0.29×, h100_sxm=0.19×, ascend_950pr=0.50×, rtx4090_48gb=1.17×, rtx_pro_5000=0.91×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20_96gb=—, gb200=—, b300_sxm=—, h800_sxm=—, gb300=—, b200_sxm=—, h200_sxm=—, mi355x=—, rtx_pro_6000=—, mi308x=—, l20=—, rtx4090=—, rtx5090=—, vera_rubin=—, h100_sxm=—, ascend_950pr=—, rtx4090_48gb=—, rtx_pro_5000=—  (越低越好) |
| tokens/s/gpu | 0.060 | 0.060 | 0.794 | 0.753 | 0.242 | 0.811 | 0.738 | 0.316 | 0.606 | 0.087 | 0.080 | 0.042 | 0.051 | 0.081 | 2.291 | 0.315 | 0.121 | 0.051 | 0.066 | h20_96gb=1.00×, gb200=13.23×, b300_sxm=12.55×, h800_sxm=4.03×, gb300=13.52×, b200_sxm=12.30×, h200_sxm=5.27×, mi355x=10.10×, rtx_pro_6000=1.45×, mi308x=1.33×, l20=0.70×, rtx4090=0.85×, rtx5090=1.35×, vera_rubin=38.18×, h100_sxm=5.25×, ascend_950pr=2.02×, rtx4090_48gb=0.85×, rtx_pro_5000=1.10×  (越高越好) |
| Σ sol_math(SDK 口径) | 4094.601 ms | 4094.601 ms | 1046.702 ms | 1033.744 ms | 1416.738 ms | 1311.974 ms | 1099.127 ms | 938.989 ms | 1636.298 ms | 4373.253 ms | 3173.194 ms | 9182.820 ms | 7809.101 ms | 4524.404 ms | 1488.352 ms | 938.989 ms | 2376.866 ms | 7809.101 ms | 5018.855 ms | h20_96gb=1.00×, gb200=0.26×, b300_sxm=0.25×, h800_sxm=0.35×, gb300=0.32×, b200_sxm=0.27×, h200_sxm=0.23×, mi355x=0.40×, rtx_pro_6000=1.07×, mi308x=0.77×, l20=2.24×, rtx4090=1.91×, rtx5090=1.10×, vera_rubin=0.36×, h100_sxm=0.23×, ascend_950pr=0.58×, rtx4090_48gb=1.91×, rtx_pro_5000=1.23×  (越低越好) |
| Σ sol_mem(SDK 口径) | 88.902 ms | 88.902 ms | 90.881 ms | 92.609 ms | 108.805 ms | 121.024 ms | 92.609 ms | 75.937 ms | 92.609 ms | 161.915 ms | 68.773 ms | 421.873 ms | 361.605 ms | 143.654 ms | 120.737 ms | 108.805 ms | 171.485 ms | 361.605 ms | 192.394 ms | h20_96gb=1.00×, gb200=1.02×, b300_sxm=1.04×, h800_sxm=1.22×, gb300=1.36×, b200_sxm=1.04×, h200_sxm=0.85×, mi355x=1.04×, rtx_pro_6000=1.82×, mi308x=0.77×, l20=4.75×, rtx4090=4.07×, rtx5090=1.62×, vera_rubin=1.36×, h100_sxm=1.22×, ascend_950pr=1.93×, rtx4090_48gb=4.07×, rtx_pro_5000=2.16×  (越低越好) |
| MFU | 67.18 % | 67.18 % | 54.96 % | 54.39 % | 55.48 % | 53.90 % | 55.44 % | 59.20 % | 53.04 % | 51.87 % | 65.82 % | 53.40 % | 52.79 % | 52.33 % | 52.45 % | 58.76 % | 54.78 % | 52.79 % | 53.33 % | h20_96gb=1.00×, gb200=0.82×, b300_sxm=0.81×, h800_sxm=0.83×, gb300=0.80×, b200_sxm=0.83×, h200_sxm=0.88×, mi355x=0.79×, rtx_pro_6000=0.77×, mi308x=0.98×, l20=0.79×, rtx4090=0.79×, rtx5090=0.78×, vera_rubin=0.78×, h100_sxm=0.87×, ascend_950pr=0.82×, rtx4090_48gb=0.79×, rtx_pro_5000=0.79×  (越高越好) |
| MBU | 1.46 % | 1.46 % | 4.77 % | 4.87 % | 4.26 % | 4.97 % | 4.67 % | 4.79 % | 3.00 % | 1.92 % | 1.43 % | 2.45 % | 2.44 % | 1.66 % | 4.25 % | 6.81 % | 3.95 % | 2.44 % | 2.04 % | h20_96gb=1.00×, gb200=3.27×, b300_sxm=3.34×, h800_sxm=2.92×, gb300=3.41×, b200_sxm=3.20×, h200_sxm=3.28×, mi355x=2.06×, rtx_pro_6000=1.32×, mi308x=0.98×, l20=1.68×, rtx4090=1.68×, rtx5090=1.14×, vera_rubin=2.92×, h100_sxm=4.67×, ascend_950pr=2.71×, rtx4090_48gb=1.68×, rtx_pro_5000=1.40×  (越高越好) |
| 显存合计 / 容量 | 65.3 / 141 GiB (✅) | 65.3 / 96 GiB (✅) | 102.2 / 185 GiB (✅) | 115.0 / 288 GiB (✅) | 65.3 / 80 GiB (✅) | 133.3 / 278 GiB (✅) | 115.0 / 180 GiB (✅) | 65.3 / 141 GiB (✅) | 115.0 / 288 GiB (✅) | 52.7 / 96 GiB (✅) | 65.3 / 192 GiB (✅) | 65.3 / 48 GiB (❌ OOM) | 65.3 / 24 GiB (❌ OOM) | 52.7 / 32 GiB (❌ OOM) | 351.4 / 288 GiB (✅) | 65.3 / 80 GiB (✅) | 67.4 / 128 GiB (✅) | 65.3 / 48 GiB (❌ OOM) | 52.7 / 72 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | gb200 | b300_sxm | h800_sxm | gb300 | b200_sxm | h200_sxm | mi355x | rtx_pro_6000 | mi308x | l20 | rtx4090 | rtx5090 | vera_rubin | h100_sxm | ascend_950pr | rtx4090_48gb | rtx_pro_5000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | max_bs=3  TPOT=3779.05ms  tok/s/gpu=3251584.0 | — | — | — | max_bs=3  TPOT=3983.37ms  tok/s/gpu=385600.0 | — | max_bs=1  TPOT=4132.89ms  tok/s/gpu=123904.0 | max_bs=4  TPOT=4932.94ms  tok/s/gpu=3321344.0 | max_bs=3  TPOT=4065.10ms  tok/s/gpu=377856.0 | max_bs=1  TPOT=3166.00ms  tok/s/gpu=161728.0 | max_bs=3  TPOT=4947.55ms  tok/s/gpu=310464.0 | — | — | — | — | — | max_bs=11  TPOT=4801.46ms  tok/s/gpu=9383808.0 | max_bs=1  TPOT=3178.03ms  tok/s/gpu=161088.0 | — | — | — |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | gb200 | b300_sxm | h800_sxm | gb300 | b200_sxm | h200_sxm | mi355x | rtx_pro_6000 | mi308x | l20 | rtx4090 | rtx5090 | vera_rubin | h100_sxm | ascend_950pr | rtx4090_48gb | rtx_pro_5000 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 767.324 ms | 767.324 ms | 1149.746 ms | 1149.746 ms | 1723.378 ms | 1532.167 ms | 1149.746 ms | 767.324 ms | 2335.126 ms | 7172.889 ms | 935.365 ms | 13769.666 ms | 12294.610 ms | 7172.889 ms | 2105.800 ms | 767.324 ms | 2788.696 ms | 12294.610 ms | 7172.889 ms | 0.000 ms | 1.00× |
| Attention | 2635.759 ms | 2635.759 ms | 468.233 ms | 520.243 ms | 394.358 ms | 624.261 ms | 520.243 ms | 394.558 ms | 465.164 ms | 780.290 ms | 1921.677 ms | 1632.243 ms | 1180.392 ms | 931.104 ms | 490.523 ms | 394.558 ms | 975.325 ms | 1180.392 ms | 1421.170 ms | 0.000 ms | 1.00× |
| MoE 计算 | 1897.639 ms | 1897.639 ms | 168.510 ms | 128.389 ms | 283.831 ms | 149.787 ms | 187.234 ms | 283.974 ms | 167.405 ms | 280.851 ms | 1383.500 ms | 1175.107 ms | 849.775 ms | 334.744 ms | 123.574 ms | 283.974 ms | 351.063 ms | 849.775 ms | 511.568 ms | 0.000 ms | 1.00× |
| GEMM | 764.327 ms | 764.327 ms | 71.737 ms | 56.134 ms | 115.342 ms | 66.519 ms | 79.018 ms | 114.379 ms | 71.307 ms | 119.632 ms | 557.243 ms | 476.232 ms | 346.965 ms | 139.488 ms | 56.316 ms | 115.398 ms | 146.918 ms | 346.965 ms | 213.179 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 30.166 ms | 30.166 ms | 46.179 ms | 46.179 ms | 36.836 ms | 61.446 ms | 46.179 ms | 25.821 ms | 46.179 ms | 76.858 ms | 23.421 ms | 141.744 ms | 121.548 ms | 68.232 ms | 61.446 ms | 36.836 ms | 76.714 ms | 121.548 ms | 91.255 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.1**,`h20_96gb` = **0.1**,后者高 **1.00×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `h20_96gb` ms(占比) |
|---|---|---|
| Attention | 2635.759  (43.2%) | 2635.759  (43.2%) |
| MoE 计算 | 1897.639  (31.1%) | 1897.639  (31.1%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 767.324  (12.6%) | 767.324  (12.6%) |
| GEMM | 764.327  (12.5%) | 764.327  (12.5%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **2635.76 ms**,占 43%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 2635.76 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **1897.64 ms**,占 31%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 1897.64 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **767.32 ms**,占 13%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 767.32 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 16639.962 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4094.601 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 88.902 ms |
| MFU(Σ sol_math / 每步实测) | 67.18% |
| MBU(Σ sol_mem / 每步实测)  | 1.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **65.29** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2635.759 | 43.2% | 5 |
| MoE 计算 | 1897.639 | 31.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 767.324 | 12.6% | 1 |
| GEMM | 764.327 | 12.5% | 3 |
| Elementwise / Norm | 30.166 | 0.5% | 3 |
| **合计** | **6095.214** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.761869` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.790114` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.790114` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 16639.962 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4094.601 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 88.902 ms |
| MFU(Σ sol_math / 每步实测) | 67.18% |
| MBU(Σ sol_mem / 每步实测)  | 1.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **65.29** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2635.759 | 43.2% | 5 |
| MoE 计算 | 1897.639 | 31.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 767.324 | 12.6% | 1 |
| GEMM | 764.327 | 12.5% | 3 |
| Elementwise / Norm | 30.166 | 0.5% | 3 |
| **合计** | **6095.214** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.761869` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.790114` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.790114` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3779.049 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **3251584.0** |
| prefill tokens/s(单 prefill worker) | 3251584.0 |
| seq/s(请求速率) | 50.806 |
| seq/s/gpu | 0.7940 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.794 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 22.71 |
| 激活 activations | 70.75 |
| NCCL / 其他       | 4.20 |
| **合计**          | **102.16** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 3779.049 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1046.702 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 90.881 ms |
| MFU(Σ sol_math / 每步实测) | 54.96% |
| MBU(Σ sol_mem / 每步实测)  | 4.77% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 22.71 |
| 激活 activations  | 70.75 |
| NCCL / 其他        | 4.20 |
| **合计**           | **102.16** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1149.746 | 60.4% | 1 |
| Attention | 468.233 | 24.6% | 5 |
| MoE 计算 | 168.510 | 8.8% | 1 |
| GEMM | 71.737 | 3.8% | 3 |
| Elementwise / Norm | 46.179 | 2.4% | 3 |
| **合计** | **1904.405** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.774779` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.793542` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.793542` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3983.372 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **385600.0** |
| prefill tokens/s(单 prefill worker) | 385600.0 |
| seq/s(请求速率) | 6.025 |
| seq/s/gpu | 0.7530 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.753 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 22.71 |
| 激活 activations | 70.75 |
| NCCL / 其他       | 4.20 |
| **合计**          | **115.04** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 3983.372 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1033.744 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 92.609 ms |
| MFU(Σ sol_math / 每步实测) | 54.39% |
| MBU(Σ sol_mem / 每步实测)  | 4.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 22.71 |
| 激活 activations  | 70.75 |
| NCCL / 其他        | 4.20 |
| **合计**           | **115.04** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1149.746 | 60.5% | 1 |
| Attention | 520.243 | 27.4% | 5 |
| MoE 计算 | 128.389 | 6.8% | 1 |
| GEMM | 56.134 | 3.0% | 3 |
| Elementwise / Norm | 46.179 | 2.4% | 3 |
| **合计** | **1900.690** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.774779` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.793542` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.793542` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4132.892 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **123904.0** |
| prefill tokens/s(单 prefill worker) | 123904.0 |
| seq/s(请求速率) | 1.936 |
| seq/s/gpu | 0.2420 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.242 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 7.57 |
| 激活 activations | 23.58 |
| NCCL / 其他       | 4.20 |
| **合计**          | **65.29** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 4132.892 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1416.738 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 108.805 ms |
| MFU(Σ sol_math / 每步实测) | 55.48% |
| MBU(Σ sol_mem / 每步实测)  | 4.26% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **65.29** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1723.378 | 67.5% | 1 |
| Attention | 394.358 | 15.4% | 5 |
| MoE 计算 | 283.831 | 11.1% | 1 |
| GEMM | 115.342 | 4.5% | 3 |
| Elementwise / Norm | 36.836 | 1.4% | 3 |
| **合计** | **2553.745** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.76857` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791904` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.791904` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4932.938 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **3321344.0** |
| prefill tokens/s(单 prefill worker) | 3321344.0 |
| seq/s(请求速率) | 51.896 |
| seq/s/gpu | 0.8110 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.811 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 30.27 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **133.31** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=4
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
| TTFT(单请求 prefill) | 4932.938 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1311.974 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 121.024 ms |
| MFU(Σ sol_math / 每步实测) | 53.90% |
| MBU(Σ sol_mem / 每步实测)  | 4.97% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 30.27 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **133.31** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1532.167 | 62.9% | 1 |
| Attention | 624.261 | 25.6% | 5 |
| MoE 计算 | 149.787 | 6.2% | 1 |
| GEMM | 66.519 | 2.7% | 3 |
| Elementwise / Norm | 61.446 | 2.5% | 3 |
| **合计** | **2434.181** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4065.101 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **377856.0** |
| prefill tokens/s(单 prefill worker) | 377856.0 |
| seq/s(请求速率) | 5.904 |
| seq/s/gpu | 0.7380 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.738 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 22.71 |
| 激活 activations | 70.75 |
| NCCL / 其他       | 4.20 |
| **合计**          | **115.04** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4065.101 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1099.127 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 92.609 ms |
| MFU(Σ sol_math / 每步实测) | 55.44% |
| MBU(Σ sol_mem / 每步实测)  | 4.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 22.71 |
| 激活 activations  | 70.75 |
| NCCL / 其他        | 4.20 |
| **合计**           | **115.04** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1149.746 | 58.0% | 1 |
| Attention | 520.243 | 26.2% | 5 |
| MoE 计算 | 187.234 | 9.4% | 1 |
| GEMM | 79.018 | 4.0% | 3 |
| Elementwise / Norm | 46.179 | 2.3% | 3 |
| **合计** | **1982.419** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.774779` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.793542` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.793542` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3165.999 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **161728.0** |
| prefill tokens/s(单 prefill worker) | 161728.0 |
| seq/s(请求速率) | 2.527 |
| seq/s/gpu | 0.3160 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.316 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 7.57 |
| 激活 activations | 23.58 |
| NCCL / 其他       | 4.20 |
| **合计**          | **65.29** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 3165.999 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 938.989 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 75.937 ms |
| MFU(Σ sol_math / 每步实测) | 59.20% |
| MBU(Σ sol_mem / 每步实测)  | 4.79% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **65.29** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 767.324 | 48.4% | 1 |
| Attention | 394.558 | 24.9% | 5 |
| MoE 计算 | 283.974 | 17.9% | 1 |
| GEMM | 114.379 | 7.2% | 3 |
| Elementwise / Norm | 25.821 | 1.6% | 3 |
| **合计** | **1586.056** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.75572` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.78845` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000852424` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.78845` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4947.550 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **310464.0** |
| prefill tokens/s(单 prefill worker) | 310464.0 |
| seq/s(请求速率) | 4.851 |
| seq/s/gpu | 0.6060 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.606 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 22.71 |
| 激活 activations | 70.75 |
| NCCL / 其他       | 4.20 |
| **合计**          | **115.04** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4947.550 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1636.298 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 92.609 ms |
| MFU(Σ sol_math / 每步实测) | 53.04% |
| MBU(Σ sol_mem / 每步实测)  | 3.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 22.71 |
| 激活 activations  | 70.75 |
| NCCL / 其他        | 4.20 |
| **合计**           | **115.04** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2335.126 | 75.7% | 1 |
| Attention | 465.164 | 15.1% | 5 |
| MoE 计算 | 167.405 | 5.4% | 1 |
| GEMM | 71.307 | 2.3% | 3 |
| Elementwise / Norm | 46.179 | 1.5% | 3 |
| **合计** | **3085.182** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.774779` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.793542` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.793542` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 11553.392 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4373.253 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 161.915 ms |
| MFU(Σ sol_math / 每步实测) | 51.87% |
| MBU(Σ sol_mem / 每步实测)  | 1.92% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **52.73** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7172.889 | 85.1% | 1 |
| Attention | 780.290 | 9.3% | 5 |
| MoE 计算 | 280.851 | 3.3% | 1 |
| GEMM | 119.632 | 1.4% | 3 |
| Elementwise / Norm | 76.858 | 0.9% | 3 |
| **合计** | **8430.519** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.784703` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79612` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00255661` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.79612` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 12509.628 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3173.194 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 68.773 ms |
| MFU(Σ sol_math / 每步实测) | 65.82% |
| MBU(Σ sol_mem / 每步实测)  | 1.43% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **65.29** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1921.677 | 39.9% | 5 |
| MoE 计算 | 1383.500 | 28.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 935.365 | 19.4% | 1 |
| GEMM | 557.243 | 11.6% | 3 |
| Elementwise / Norm | 23.421 | 0.5% | 3 |
| **合计** | **4821.207** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.751387` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.787267` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000772084` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.787267` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 23725.679 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9182.820 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 421.873 ms |
| MFU(Σ sol_math / 每步实测) | 53.40% |
| MBU(Σ sol_mem / 每步实测)  | 2.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **65.29** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 13769.666 | 80.1% | 1 |
| Attention | 1632.243 | 9.5% | 5 |
| MoE 计算 | 1175.107 | 6.8% | 1 |
| GEMM | 476.232 | 2.8% | 3 |
| Elementwise / Norm | 141.744 | 0.8% | 3 |
| **合计** | **17194.992** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.791651` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797896` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797896` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 19516.575 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7809.101 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 361.605 ms |
| MFU(Σ sol_math / 每步实测) | 52.79% |
| MBU(Σ sol_mem / 每步实测)  | 2.44% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **65.29** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12294.610 | 83.1% | 1 |
| Attention | 1180.392 | 8.0% | 5 |
| MoE 计算 | 849.775 | 5.7% | 1 |
| GEMM | 346.965 | 2.3% | 3 |
| Elementwise / Norm | 121.548 | 0.8% | 3 |
| **合计** | **14793.291** | 100.0% | 13 |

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


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 12372.590 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4524.404 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 143.654 ms |
| MFU(Σ sol_math / 每步实测) | 52.33% |
| MBU(Σ sol_mem / 每步实测)  | 1.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **52.73** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7172.889 | 83.0% | 1 |
| Attention | 931.104 | 10.8% | 5 |
| MoE 计算 | 334.744 | 3.9% | 1 |
| GEMM | 139.488 | 1.6% | 3 |
| Elementwise / Norm | 68.232 | 0.8% | 3 |
| **合计** | **8646.458** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.7828` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795629` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.0022691` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795629` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**11**

### 在 max_bs=11 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4801.462 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **9383808.0** |
| prefill tokens/s(单 prefill worker) | 9383808.0 |
| seq/s(请求速率) | 146.622 |
| seq/s/gpu | 2.2910 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.291 |

### 在 max_bs=11 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 83.25 |
| 激活 activations | 259.42 |
| NCCL / 其他       | 4.20 |
| **合计**          | **351.38** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=11 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=11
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
| TTFT(单请求 prefill) | 4801.462 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1488.352 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 120.737 ms |
| MFU(Σ sol_math / 每步实测) | 52.45% |
| MBU(Σ sol_mem / 每步实测)  | 4.25% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 83.25 |
| 激活 activations  | 259.42 |
| NCCL / 其他        | 4.20 |
| **合计**           | **351.38** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2105.800 | 74.2% | 1 |
| Attention | 490.523 | 17.3% | 5 |
| MoE 计算 | 123.574 | 4.4% | 1 |
| Elementwise / Norm | 61.446 | 2.2% | 3 |
| GEMM | 56.316 | 2.0% | 3 |
| **合计** | **2837.659** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000186138` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3178.033 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **161088.0** |
| prefill tokens/s(单 prefill worker) | 161088.0 |
| seq/s(请求速率) | 2.517 |
| seq/s/gpu | 0.3150 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.315 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 7.57 |
| 激活 activations | 23.58 |
| NCCL / 其他       | 4.20 |
| **合计**          | **65.29** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 3178.033 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 938.989 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 108.805 ms |
| MFU(Σ sol_math / 每步实测) | 58.76% |
| MBU(Σ sol_mem / 每步实测)  | 6.81% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **65.29** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 767.324 | 48.0% | 1 |
| Attention | 394.558 | 24.7% | 5 |
| MoE 计算 | 283.974 | 17.8% | 1 |
| GEMM | 115.398 | 7.2% | 3 |
| Elementwise / Norm | 36.836 | 2.3% | 3 |
| **合计** | **1598.089** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.76857` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791904` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.791904` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 8241.730 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2376.866 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 171.485 ms |
| MFU(Σ sol_math / 每步实测) | 54.78% |
| MBU(Σ sol_mem / 每步实测)  | 3.95% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 32.09 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **67.44** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2788.696 | 64.3% | 1 |
| Attention | 975.325 | 22.5% | 5 |
| MoE 计算 | 351.063 | 8.1% | 1 |
| GEMM | 146.918 | 3.4% | 3 |
| Elementwise / Norm | 76.714 | 1.8% | 3 |
| **合计** | **4338.716** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.784674` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796113` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00255183` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796113` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 19516.575 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7809.101 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 361.605 ms |
| MFU(Σ sol_math / 每步实测) | 52.79% |
| MBU(Σ sol_mem / 每步实测)  | 2.44% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **65.29** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12294.610 | 83.1% | 1 |
| Attention | 1180.392 | 8.0% | 5 |
| MoE 计算 | 849.775 | 5.7% | 1 |
| GEMM | 346.965 | 2.3% | 3 |
| Elementwise / Norm | 121.548 | 0.8% | 3 |
| **合计** | **14793.291** | 100.0% | 13 |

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


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 15096.457 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5018.855 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 192.394 ms |
| MFU(Σ sol_math / 每步实测) | 53.33% |
| MBU(Σ sol_mem / 每步实测)  | 2.04% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **52.73** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7172.889 | 76.2% | 1 |
| Attention | 1421.170 | 15.1% | 5 |
| MoE 计算 | 511.568 | 5.4% | 1 |
| GEMM | 213.179 | 2.3% | 3 |
| Elementwise / Norm | 91.255 | 1.0% | 3 |
| **合计** | **9410.061** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.787087` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796732` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00303605` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796732` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

