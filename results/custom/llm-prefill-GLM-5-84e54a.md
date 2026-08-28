# Prefill 拆解分析 (KV cache hit=50%)

```bash
python -m tools.prefill_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e vera_rubin --model zai-org/GLM-5 --best-parallel --quant best --db-mode sol empirical --ttft-slo 5 --isl 4000 32000 64000 --kv-cache-hit-ratio 0.5 --wordy --report results/custom/llm-prefill-GLM-5-84e54a.md
```

> **KV cache hit ratio = 0.50** → prefix = floor(ISL × 0.50) tokens(每个 ISL 单独折算);prefill 实际只对 ISL−prefix 的尾部计算,decode KV 长度仍按完整序列计。

# 紧凑汇总

> **模型**:zai-org/GLM-5  **量化**:`fp8`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k TTFT | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k TTFT | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k TTFT | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h800_sxm` | `SOL` | 1/1/1 | 1 | 297ms | **13480** | 35.9% | 2.42x | 1 | 1.04s | **30752** | 95.9% | 6.45x | 1 | 2.41s | **26560** | 96.5% | 6.48x |
| `h20_96gb` | `SOL` | 1/1/1 | 1 | 717ms | **5576** | 99.3% | 1.00x | 1 | 6.70s | **4768** | 99.5% | 1.00x | 1 | 15.62s | **4096** | 99.6% | 1.00x |
| `b300_sxm` | `SOL` | 1/1/1 | 1 | 73ms | **54528** | 32.0% | 9.78x | 1 | 278ms | **115264** | 90.5% | 24.17x | 1 | 683ms | **93632** | 94.8% | 22.86x |
| `h20` | `SOL` | 1/1/1 | 1 | 717ms | **5576** | 99.3% | 1.00x | 1 | 6.70s | **4768** | 99.5% | 1.00x | 1 | 15.62s | **4096** | 99.6% | 1.00x |
| `h100_sxm` | `SOL` | 1/1/1 | 1 | 297ms | **13476** | 35.9% | 2.42x | 1 | 1.04s | **30752** | 95.9% | 6.45x | 1 | 2.41s | **26560** | 96.5% | 6.48x |
| `mi355x` | `SOL` | 1/1/1 | 1 | 74ms | **54256** | 35.2% | 9.73x | 1 | 283ms | **113184** | 93.6% | 23.74x | 1 | 695ms | **92032** | 94.9% | 22.47x |
| `mi308x` | `SOL` | 1/1/1 | 1 | 523ms | **7644** | 99.3% | 1.37x | 1 | 4.89s | **6560** | 99.5% | 1.38x | 1 | 11.39s | **5632** | 99.5% | 1.38x |
| `vera_rubin` | `SOL` | 1/1/1 | 1 | 25ms | **160052** | 24.4% | 28.70x | 1 | 81ms | **396480** | 80.7% | 83.15x | 1 | 181ms | **353792** | 92.7% | 86.38x |
| `rtx_pro_5000` | `SOL` | 1/1/1 | 1 | 492ms | **8132** | 48.4% | 1.46x | 1 | 2.53s | **12640** | 95.9% | 2.65x | 1 | 6.25s | **10240** | 96.7% | 2.50x |
| `ascend_950pr` | `SOL` | 1/1/1 | 1 | 390ms | **10260** | 41.9% | 1.84x | 1 | 1.75s | **18240** | 95.0% | 3.83x | 1 | 4.32s | **14784** | 95.9% | 3.61x |
| `rtx5090` | `SOL` | 1/1/1 | 1 | 353ms | **11324** | 44.1% | 2.03x | 1 | 1.67s | **19200** | 95.3% | 4.03x | 1 | 4.11s | **15552** | 96.2% | 3.80x |
| `rtx4090` | `SOL` | 1/1/1 | 1 | 967ms | **4136** | 33.0% | 0.74x | 1 | 3.13s | **10208** | 95.4% | 2.14x | 1 | 7.25s | **8832** | 96.1% | 2.16x |
| `rtx4090_48gb` | `SOL` | 1/1/1 | 1 | 967ms | **4136** | 33.0% | 0.74x | 1 | 3.13s | **10208** | 95.4% | 2.14x | 1 | 7.25s | **8832** | 96.1% | 2.16x |
| `rtx_pro_6000` | `SOL` | 1/1/1 | 1 | 370ms | **10820** | 35.4% | 1.94x | 1 | 1.42s | **22496** | 93.7% | 4.72x | 1 | 3.50s | **18304** | 94.9% | 4.47x |
| `l20` | `SOL` | 1/1/1 | 1 | 1.17s | **3432** | 37.9% | 0.62x | 1 | 4.29s | **7456** | 96.2% | 1.56x | 1 | 9.96s | **6400** | 96.7% | 1.56x |
| `h200_sxm` | `SOL` | 1/1/1 | 1 | 225ms | **17788** | 47.4% | 3.19x | 1 | 1.03s | **31136** | 97.2% | 6.53x | 1 | 2.38s | **26816** | 97.6% | 6.55x |
| `gb200` | `SOL` | 1/1/1 | 1 | 74ms | **54176** | 35.4% | 9.72x | 1 | 284ms | **112480** | 93.7% | 23.59x | 1 | 700ms | **91456** | 94.9% | 22.33x |
| `gb300` | `SOL` | 1/1/1 | 1 | 72ms | **55848** | 29.1% | 10.02x | 1 | 257ms | **124320** | 86.9% | 26.07x | 1 | 614ms | **104256** | 94.2% | 25.45x |
| `b200_sxm` | `SOL` | 1/1/1 | 1 | 76ms | **52860** | 38.4% | 9.48x | 1 | 314ms | **101920** | 94.3% | 21.38x | 1 | 773ms | **82816** | 95.4% | 20.22x |
| `h20_96gb` | `EMPIRICAL` | 1/1/1 | 1 | 1.16s | **3444** | 61.4% | 1.00x | 1 | 11.21s | **2848** | 59.5% | 1.00x | 1 | 26.85s | **2368** | 57.9% | 1.00x |
| `h20` | `EMPIRICAL` | 1/1/1 | 1 | 1.16s | **3444** | 61.4% | 1.00x | 1 | 11.21s | **2848** | 59.5% | 1.00x | 1 | 26.85s | **2368** | 57.9% | 1.00x |
| `h100_sxm` | `EMPIRICAL` | 1/1/1 | 1 | 412ms | **9712** | 25.9% | 2.82x | 1 | 1.73s | **18528** | 57.8% | 6.51x | 1 | 4.11s | **15552** | 56.6% | 6.57x |
| `b300_sxm` | `EMPIRICAL` | 1/1/1 | 1 | 105ms | **38116** | 22.4% | 11.07x | 1 | 487ms | **65664** | 51.6% | 23.06x | 1 | 1.24s | **51584** | 52.2% | 21.78x |
| `rtx_pro_5000` | `EMPIRICAL` | 1/1/1 | 1 | 721ms | **5548** | 33.1% | 1.61x | 1 | 4.40s | **7264** | 55.2% | 2.55x | 1 | 11.17s | **5760** | 54.1% | 2.43x |
| `gb300` | `EMPIRICAL` | 1/1/1 | 1 | 102ms | **39384** | 20.5% | 11.44x | 1 | 447ms | **71520** | 50.0% | 25.11x | 1 | 1.11s | **57408** | 51.9% | 24.24x |
| `gb200` | `EMPIRICAL` | 1/1/1 | 1 | 106ms | **37848** | 24.7% | 10.99x | 1 | 492ms | **65056** | 54.2% | 22.84x | 1 | 1.24s | **51456** | 53.4% | 21.73x |
| `h800_sxm` | `EMPIRICAL` | 1/1/1 | 1 | 412ms | **9712** | 25.9% | 2.82x | 1 | 1.72s | **18560** | 57.8% | 6.52x | 1 | 4.11s | **15552** | 56.6% | 6.57x |
| `rtx5090` | `EMPIRICAL` | 1/1/1 | 1 | 512ms | **7816** | 30.5% | 2.27x | 1 | 2.89s | **11072** | 55.0% | 3.89x | 1 | 7.34s | **8704** | 53.9% | 3.68x |
| `l20` | `EMPIRICAL` | 1/1/1 | 1 | 1.62s | **2468** | 27.2% | 0.72x | 1 | 7.12s | **4480** | 58.0% | 1.57x | 1 | 16.98s | **3776** | 56.7% | 1.59x |
| `vera_rubin` | `EMPIRICAL` | 1/1/1 | 1 | 36ms | **110936** | 16.9% | 32.21x | 1 | 139ms | **230944** | 47.0% | 81.09x | 1 | 328ms | **195328** | 51.2% | 82.49x |
| `b200_sxm` | `EMPIRICAL` | 1/1/1 | 1 | 109ms | **36608** | 26.6% | 10.63x | 1 | 544ms | **58848** | 54.5% | 20.66x | 1 | 1.38s | **46528** | 53.6% | 19.65x |
| `mi355x` | `EMPIRICAL` | 1/1/1 | 1 | 105ms | **37924** | 24.6% | 11.01x | 1 | 489ms | **65472** | 54.2% | 22.99x | 1 | 1.24s | **51776** | 53.4% | 21.86x |
| `rtx4090_48gb` | `EMPIRICAL` | 1/1/1 | 1 | 1.33s | **3012** | 24.0% | 0.87x | 1 | 5.18s | **6176** | 57.6% | 2.17x | 1 | 12.34s | **5184** | 56.4% | 2.19x |
| `ascend_950pr` | `EMPIRICAL` | 1/1/1 | 1 | 561ms | **7132** | 29.1% | 2.07x | 1 | 3.04s | **10528** | 54.8% | 3.70x | 1 | 7.71s | **8320** | 53.8% | 3.51x |
| `rtx4090` | `EMPIRICAL` | 1/1/1 | 1 | 1.33s | **3012** | 24.0% | 0.87x | 1 | 5.18s | **6176** | 57.6% | 2.17x | 1 | 12.34s | **5184** | 56.4% | 2.19x |
| `h200_sxm` | `EMPIRICAL` | 1/1/1 | 1 | 322ms | **12424** | 33.1% | 3.61x | 1 | 1.71s | **18720** | 58.4% | 6.57x | 1 | 4.08s | **15680** | 57.1% | 6.62x |
| `mi308x` | `EMPIRICAL` | 1/1/1 | 1 | 847ms | **4720** | 61.3% | 1.37x | 1 | 8.18s | **3904** | 59.5% | 1.37x | 1 | 19.58s | **3264** | 57.9% | 1.38x |
| `rtx_pro_6000` | `EMPIRICAL` | 1/1/1 | 1 | 521ms | **7676** | 25.1% | 2.23x | 1 | 2.45s | **13024** | 54.3% | 4.57x | 1 | 6.22s | **10304** | 53.4% | 4.35x |
| `ppu_zw810e` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | — | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |

# 执行总结 (prefill)

> **模型**:zai-org/GLM-5  **并行**:TP=1 DP=1 EP=1 MoE-TP=1  **量化 baseline**:`fp8` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TTFT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TTFT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TTFT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h800_sxm` | `SOL` | 1 | 296.8 ms | **13480** | 1 | 1040.3 ms | **30752** | 1 | 2410.6 ms | **26560** |
| `h20_96gb` | `SOL` | 1 | 717.5 ms | **5576** | 1 | 6703.8 ms | **4768** | 1 | 15617.7 ms | **4096** |
| `b300_sxm` | `SOL` | 1 | 73.4 ms | **54528** | 1 | 277.6 ms | **115264** | 1 | 683.4 ms | **93632** |
| `h20` | `SOL` | 1 | 717.5 ms | **5576** | 1 | 6703.8 ms | **4768** | 1 | 15617.7 ms | **4096** |
| `h100_sxm` | `SOL` | 1 | 296.8 ms | **13476** | 1 | 1040.8 ms | **30752** | 1 | 2411.7 ms | **26560** |
| `mi355x` | `SOL` | 1 | 73.7 ms | **54256** | 1 | 282.8 ms | **113184** | 1 | 695.2 ms | **92032** |
| `mi308x` | `SOL` | 1 | 523.3 ms | **7644** | 1 | 4889.1 ms | **6560** | 1 | 11389.3 ms | **5632** |
| `vera_rubin` | `SOL` | 1 | 25.0 ms | **160052** | 1 | 80.7 ms | **396480** | 1 | 180.9 ms | **353792** |
| `rtx_pro_5000` | `SOL` | 1 | 491.8 ms | **8132** | 1 | 2531.6 ms | **12640** | 1 | 6253.6 ms | **10240** |
| `ascend_950pr` | `SOL` | 1 | 389.8 ms | **10260** | 1 | 1753.6 ms | **18240** | 1 | 4323.8 ms | **14784** |
| `rtx5090` | `SOL` | 1 | 353.3 ms | **11324** | 1 | 1667.1 ms | **19200** | 1 | 4114.0 ms | **15552** |
| `rtx4090` | `SOL` | 1 | 967.0 ms | **4136** | 1 | 3129.9 ms | **10208** | 1 | 7247.6 ms | **8832** |
| `rtx4090_48gb` | `SOL` | 1 | 967.0 ms | **4136** | 1 | 3129.9 ms | **10208** | 1 | 7247.6 ms | **8832** |
| `rtx_pro_6000` | `SOL` | 1 | 369.7 ms | **10820** | 1 | 1422.6 ms | **22496** | 1 | 3498.2 ms | **18304** |
| `l20` | `SOL` | 1 | 1166.1 ms | **3432** | 1 | 4294.7 ms | **7456** | 1 | 9955.7 ms | **6400** |
| `h200_sxm` | `SOL` | 1 | 224.9 ms | **17788** | 1 | 1027.3 ms | **31136** | 1 | 2385.0 ms | **26816** |
| `gb200` | `SOL` | 1 | 73.8 ms | **54176** | 1 | 284.5 ms | **112480** | 1 | 699.6 ms | **91456** |
| `gb300` | `SOL` | 1 | 71.6 ms | **55848** | 1 | 257.4 ms | **124320** | 1 | 614.0 ms | **104256** |
| `b200_sxm` | `SOL` | 1 | 75.7 ms | **52860** | 1 | 313.9 ms | **101920** | 1 | 773.0 ms | **82816** |
| `h20_96gb` | `EMPIRICAL` | 1 | 1161.0 ms | **3444** | 1 | 11214.2 ms | **2848** | 1 | 26848.2 ms | **2368** |
| `h20` | `EMPIRICAL` | 1 | 1161.0 ms | **3444** | 1 | 11214.2 ms | **2848** | 1 | 26848.2 ms | **2368** |
| `h100_sxm` | `EMPIRICAL` | 1 | 411.9 ms | **9712** | 1 | 1725.7 ms | **18528** | 1 | 4111.6 ms | **15552** |
| `b300_sxm` | `EMPIRICAL` | 1 | 104.9 ms | **38116** | 1 | 487.2 ms | **65664** | 1 | 1241.4 ms | **51584** |
| `rtx_pro_5000` | `EMPIRICAL` | 1 | 720.7 ms | **5548** | 1 | 4395.7 ms | **7264** | 1 | 11172.6 ms | **5760** |
| `gb300` | `EMPIRICAL` | 1 | 101.6 ms | **39384** | 1 | 447.5 ms | **71520** | 1 | 1114.8 ms | **57408** |
| `gb200` | `EMPIRICAL` | 1 | 105.7 ms | **37848** | 1 | 491.8 ms | **65056** | 1 | 1243.5 ms | **51456** |
| `h800_sxm` | `EMPIRICAL` | 1 | 411.9 ms | **9712** | 1 | 1724.9 ms | **18560** | 1 | 4109.6 ms | **15552** |
| `rtx5090` | `EMPIRICAL` | 1 | 511.8 ms | **7816** | 1 | 2890.5 ms | **11072** | 1 | 7340.7 ms | **8704** |
| `l20` | `EMPIRICAL` | 1 | 1621.8 ms | **2468** | 1 | 7123.9 ms | **4480** | 1 | 16981.6 ms | **3776** |
| `vera_rubin` | `EMPIRICAL` | 1 | 36.1 ms | **110936** | 1 | 138.6 ms | **230944** | 1 | 327.7 ms | **195328** |
| `b200_sxm` | `EMPIRICAL` | 1 | 109.3 ms | **36608** | 1 | 543.6 ms | **58848** | 1 | 1376.2 ms | **46528** |
| `mi355x` | `EMPIRICAL` | 1 | 105.5 ms | **37924** | 1 | 488.8 ms | **65472** | 1 | 1235.7 ms | **51776** |
| `rtx4090_48gb` | `EMPIRICAL` | 1 | 1327.9 ms | **3012** | 1 | 5182.1 ms | **6176** | 1 | 12340.6 ms | **5184** |
| `ascend_950pr` | `EMPIRICAL` | 1 | 560.8 ms | **7132** | 1 | 3037.2 ms | **10528** | 1 | 7707.8 ms | **8320** |
| `rtx4090` | `EMPIRICAL` | 1 | 1327.9 ms | **3012** | 1 | 5182.1 ms | **6176** | 1 | 12340.6 ms | **5184** |
| `h200_sxm` | `EMPIRICAL` | 1 | 322.0 ms | **12424** | 1 | 1708.9 ms | **18720** | 1 | 4078.1 ms | **15680** |
| `mi308x` | `EMPIRICAL` | 1 | 847.3 ms | **4720** | 1 | 8178.0 ms | **3904** | 1 | 19578.0 ms | **3264** |
| `rtx_pro_6000` | `EMPIRICAL` | 1 | 521.2 ms | **7676** | 1 | 2454.5 ms | **13024** | 1 | 6215.3 ms | **10304** |
| `ppu_zw810e` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h800_sxm` | `SOL` | 35.9% | 83.2% | 0% | 95.9% | 33.8% | 0% | 96.5% | 19.6% | 0% |
| `h20_96gb` | `SOL` | 99.3% | 28.1% | 0% | 99.5% | 4.3% | 0% | 99.6% | 2.5% | 0% |
| `b300_sxm` | `SOL` | 32.0% | 81.7% | 0% | 90.5% | 33.9% | 0% | 94.8% | 19.5% | 0% |
| `h20` | `SOL` | 99.3% | 28.1% | 0% | 99.5% | 4.3% | 0% | 99.6% | 2.5% | 0% |
| `h100_sxm` | `SOL` | 35.9% | 83.2% | 0% | 95.9% | 33.8% | 0% | 96.5% | 19.6% | 0% |
| `mi355x` | `SOL` | 35.2% | 81.3% | 0% | 93.6% | 33.3% | 0% | 94.9% | 19.1% | 0% |
| `mi308x` | `SOL` | 99.3% | 29.8% | 0% | 99.5% | 4.6% | 0% | 99.5% | 2.6% | 0% |
| `vera_rubin` | `SOL` | 24.4% | 87.2% | 0% | 80.7% | 42.4% | 0% | 92.7% | 26.7% | 0% |
| `rtx_pro_5000` | `SOL` | 48.4% | 72.6% | 0% | 95.9% | 22.1% | 0% | 96.7% | 12.7% | 0% |
| `ascend_950pr` | `SOL` | 41.9% | 76.9% | 0% | 95.0% | 26.8% | 0% | 95.9% | 15.4% | 0% |
| `rtx5090` | `SOL` | 44.1% | 75.4% | 0% | 95.3% | 25.1% | 0% | 96.2% | 14.4% | 0% |
| `rtx4090` | `SOL` | 33.0% | 84.9% | 0% | 95.4% | 37.4% | 0% | 96.1% | 21.7% | 0% |
| `rtx4090_48gb` | `SOL` | 33.0% | 84.9% | 0% | 95.4% | 37.4% | 0% | 96.1% | 21.7% | 0% |
| `rtx_pro_6000` | `SOL` | 35.4% | 81.2% | 0% | 93.7% | 33.1% | 0% | 94.9% | 19.1% | 0% |
| `l20` | `SOL` | 37.9% | 82.1% | 0% | 96.2% | 31.8% | 0% | 96.7% | 18.4% | 0% |
| `h200_sxm` | `SOL` | 47.4% | 76.7% | 0% | 97.2% | 23.9% | 0% | 97.6% | 13.8% | 0% |
| `gb200` | `SOL` | 35.4% | 81.2% | 0% | 93.7% | 33.1% | 0% | 94.9% | 19.0% | 0% |
| `gb300` | `SOL` | 29.1% | 83.7% | 0% | 86.9% | 36.5% | 0% | 94.2% | 21.7% | 0% |
| `b200_sxm` | `SOL` | 38.4% | 79.2% | 0% | 94.3% | 30.0% | 0% | 95.4% | 17.2% | 0% |
| `h20_96gb` | `EMPIRICAL` | 61.4% | 17.4% | 0% | 59.5% | 2.6% | 0% | 57.9% | 1.4% | 0% |
| `h20` | `EMPIRICAL` | 61.4% | 17.4% | 0% | 59.5% | 2.6% | 0% | 57.9% | 1.4% | 0% |
| `h100_sxm` | `EMPIRICAL` | 25.9% | 60.0% | 0% | 57.8% | 20.4% | 0% | 56.6% | 11.5% | 0% |
| `b300_sxm` | `EMPIRICAL` | 22.4% | 57.1% | 0% | 51.6% | 19.3% | 0% | 52.2% | 10.7% | 0% |
| `rtx_pro_5000` | `EMPIRICAL` | 33.1% | 49.5% | 0% | 55.2% | 12.7% | 0% | 54.1% | 7.1% | 0% |
| `gb300` | `EMPIRICAL` | 20.5% | 59.0% | 0% | 50.0% | 21.0% | 0% | 51.9% | 11.9% | 0% |
| `gb200` | `EMPIRICAL` | 24.7% | 56.7% | 0% | 54.2% | 19.1% | 0% | 53.4% | 10.7% | 0% |
| `h800_sxm` | `EMPIRICAL` | 25.9% | 60.0% | 0% | 57.8% | 20.4% | 0% | 56.6% | 11.5% | 0% |
| `rtx5090` | `EMPIRICAL` | 30.5% | 52.1% | 0% | 55.0% | 14.5% | 0% | 53.9% | 8.1% | 0% |
| `l20` | `EMPIRICAL` | 27.2% | 59.1% | 0% | 58.0% | 19.2% | 0% | 56.7% | 10.8% | 0% |
| `vera_rubin` | `EMPIRICAL` | 16.9% | 60.5% | 0% | 47.0% | 24.7% | 0% | 51.2% | 14.8% | 0% |
| `b200_sxm` | `EMPIRICAL` | 26.6% | 54.9% | 0% | 54.5% | 17.3% | 0% | 53.6% | 9.7% | 0% |
| `mi355x` | `EMPIRICAL` | 24.6% | 56.8% | 0% | 54.2% | 19.2% | 0% | 53.4% | 10.8% | 0% |
| `rtx4090_48gb` | `EMPIRICAL` | 24.0% | 61.8% | 0% | 57.6% | 22.6% | 0% | 56.4% | 12.7% | 0% |
| `ascend_950pr` | `EMPIRICAL` | 29.1% | 53.5% | 0% | 54.8% | 15.5% | 0% | 53.8% | 8.6% | 0% |
| `rtx4090` | `EMPIRICAL` | 24.0% | 61.8% | 0% | 57.6% | 22.6% | 0% | 56.4% | 12.7% | 0% |
| `h200_sxm` | `EMPIRICAL` | 33.1% | 53.5% | 0% | 58.4% | 14.4% | 0% | 57.1% | 8.1% | 0% |
| `mi308x` | `EMPIRICAL` | 61.3% | 18.4% | 0% | 59.5% | 2.7% | 0% | 57.9% | 1.5% | 0% |
| `rtx_pro_6000` | `EMPIRICAL` | 25.1% | 57.6% | 0% | 54.3% | 19.2% | 0% | 53.4% | 10.7% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `h800_sxm` (SOL) BS | `h800_sxm` (SOL) TTFT ms | `h800_sxm` (SOL) tok/s/gpu | `h20_96gb` (SOL) BS | `h20_96gb` (SOL) TTFT ms | `h20_96gb` (SOL) tok/s/gpu | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TTFT ms | `b300_sxm` (SOL) tok/s/gpu | `h20` (SOL) BS | `h20` (SOL) TTFT ms | `h20` (SOL) tok/s/gpu | `h100_sxm` (SOL) BS | `h100_sxm` (SOL) TTFT ms | `h100_sxm` (SOL) tok/s/gpu | `mi355x` (SOL) BS | `mi355x` (SOL) TTFT ms | `mi355x` (SOL) tok/s/gpu | `mi308x` (SOL) BS | `mi308x` (SOL) TTFT ms | `mi308x` (SOL) tok/s/gpu | `vera_rubin` (SOL) BS | `vera_rubin` (SOL) TTFT ms | `vera_rubin` (SOL) tok/s/gpu | `rtx_pro_5000` (SOL) BS | `rtx_pro_5000` (SOL) TTFT ms | `rtx_pro_5000` (SOL) tok/s/gpu | `ascend_950pr` (SOL) BS | `ascend_950pr` (SOL) TTFT ms | `ascend_950pr` (SOL) tok/s/gpu | `rtx5090` (SOL) BS | `rtx5090` (SOL) TTFT ms | `rtx5090` (SOL) tok/s/gpu | `rtx4090` (SOL) BS | `rtx4090` (SOL) TTFT ms | `rtx4090` (SOL) tok/s/gpu | `rtx4090_48gb` (SOL) BS | `rtx4090_48gb` (SOL) TTFT ms | `rtx4090_48gb` (SOL) tok/s/gpu | `rtx_pro_6000` (SOL) BS | `rtx_pro_6000` (SOL) TTFT ms | `rtx_pro_6000` (SOL) tok/s/gpu | `l20` (SOL) BS | `l20` (SOL) TTFT ms | `l20` (SOL) tok/s/gpu | `h200_sxm` (SOL) BS | `h200_sxm` (SOL) TTFT ms | `h200_sxm` (SOL) tok/s/gpu | `gb200` (SOL) BS | `gb200` (SOL) TTFT ms | `gb200` (SOL) tok/s/gpu | `gb300` (SOL) BS | `gb300` (SOL) TTFT ms | `gb300` (SOL) tok/s/gpu | `b200_sxm` (SOL) BS | `b200_sxm` (SOL) TTFT ms | `b200_sxm` (SOL) tok/s/gpu | `h20_96gb` (EMPIRICAL) BS | `h20_96gb` (EMPIRICAL) TTFT ms | `h20_96gb` (EMPIRICAL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TTFT ms | `h20` (EMPIRICAL) tok/s/gpu | `h100_sxm` (EMPIRICAL) BS | `h100_sxm` (EMPIRICAL) TTFT ms | `h100_sxm` (EMPIRICAL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TTFT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `rtx_pro_5000` (EMPIRICAL) BS | `rtx_pro_5000` (EMPIRICAL) TTFT ms | `rtx_pro_5000` (EMPIRICAL) tok/s/gpu | `gb300` (EMPIRICAL) BS | `gb300` (EMPIRICAL) TTFT ms | `gb300` (EMPIRICAL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TTFT ms | `gb200` (EMPIRICAL) tok/s/gpu | `h800_sxm` (EMPIRICAL) BS | `h800_sxm` (EMPIRICAL) TTFT ms | `h800_sxm` (EMPIRICAL) tok/s/gpu | `rtx5090` (EMPIRICAL) BS | `rtx5090` (EMPIRICAL) TTFT ms | `rtx5090` (EMPIRICAL) tok/s/gpu | `l20` (EMPIRICAL) BS | `l20` (EMPIRICAL) TTFT ms | `l20` (EMPIRICAL) tok/s/gpu | `vera_rubin` (EMPIRICAL) BS | `vera_rubin` (EMPIRICAL) TTFT ms | `vera_rubin` (EMPIRICAL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TTFT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu | `mi355x` (EMPIRICAL) BS | `mi355x` (EMPIRICAL) TTFT ms | `mi355x` (EMPIRICAL) tok/s/gpu | `rtx4090_48gb` (EMPIRICAL) BS | `rtx4090_48gb` (EMPIRICAL) TTFT ms | `rtx4090_48gb` (EMPIRICAL) tok/s/gpu | `ascend_950pr` (EMPIRICAL) BS | `ascend_950pr` (EMPIRICAL) TTFT ms | `ascend_950pr` (EMPIRICAL) tok/s/gpu | `rtx4090` (EMPIRICAL) BS | `rtx4090` (EMPIRICAL) TTFT ms | `rtx4090` (EMPIRICAL) tok/s/gpu | `h200_sxm` (EMPIRICAL) BS | `h200_sxm` (EMPIRICAL) TTFT ms | `h200_sxm` (EMPIRICAL) tok/s/gpu | `mi308x` (EMPIRICAL) BS | `mi308x` (EMPIRICAL) TTFT ms | `mi308x` (EMPIRICAL) tok/s/gpu | `rtx_pro_6000` (EMPIRICAL) BS | `rtx_pro_6000` (EMPIRICAL) TTFT ms | `rtx_pro_6000` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 1 | 296.8 | **13480** | 1 | 717.5 | **5576** | 1 | 73.4 | **54528** | 1 | 717.5 | **5576** | 1 | 296.8 | **13476** | 1 | 73.7 | **54256** | 1 | 523.3 | **7644** | 1 | 25.0 | **160052** | 1 | 491.8 | **8132** | 1 | 389.8 | **10260** | 1 | 353.3 | **11324** | 1 | 967.0 | **4136** | 1 | 967.0 | **4136** | 1 | 369.7 | **10820** | 1 | 1166.1 | **3432** | 1 | 224.9 | **17788** | 1 | 73.8 | **54176** | 1 | 71.6 | **55848** | 1 | 75.7 | **52860** | 1 | 1161.0 | **3444** | 1 | 1161.0 | **3444** | 1 | 411.9 | **9712** | 1 | 104.9 | **38116** | 1 | 720.7 | **5548** | 1 | 101.6 | **39384** | 1 | 105.7 | **37848** | 1 | 411.9 | **9712** | 1 | 511.8 | **7816** | 1 | 1621.8 | **2468** | 1 | 36.1 | **110936** | 1 | 109.3 | **36608** | 1 | 105.5 | **37924** | 1 | 1327.9 | **3012** | 1 | 560.8 | **7132** | 1 | 1327.9 | **3012** | 1 | 322.0 | **12424** | 1 | 847.3 | **4720** | 1 | 521.2 | **7676** |
| 32000 | 1 | 1040.3 | **30752** | 1 | 6703.8 | **4768** | 1 | 277.6 | **115264** | 1 | 6703.8 | **4768** | 1 | 1040.8 | **30752** | 1 | 282.8 | **113184** | 1 | 4889.1 | **6560** | 1 | 80.7 | **396480** | 1 | 2531.6 | **12640** | 1 | 1753.6 | **18240** | 1 | 1667.1 | **19200** | 1 | 3129.9 | **10208** | 1 | 3129.9 | **10208** | 1 | 1422.6 | **22496** | 1 | 4294.7 | **7456** | 1 | 1027.3 | **31136** | 1 | 284.5 | **112480** | 1 | 257.4 | **124320** | 1 | 313.9 | **101920** | 1 | 11214.2 | **2848** | 1 | 11214.2 | **2848** | 1 | 1725.7 | **18528** | 1 | 487.2 | **65664** | 1 | 4395.7 | **7264** | 1 | 447.5 | **71520** | 1 | 491.8 | **65056** | 1 | 1724.9 | **18560** | 1 | 2890.5 | **11072** | 1 | 7123.9 | **4480** | 1 | 138.6 | **230944** | 1 | 543.6 | **58848** | 1 | 488.8 | **65472** | 1 | 5182.1 | **6176** | 1 | 3037.2 | **10528** | 1 | 5182.1 | **6176** | 1 | 1708.9 | **18720** | 1 | 8178.0 | **3904** | 1 | 2454.5 | **13024** |
| 64000 | 1 | 2410.6 | **26560** | 1 | 15617.7 | **4096** | 1 | 683.4 | **93632** | 1 | 15617.7 | **4096** | 1 | 2411.7 | **26560** | 1 | 695.2 | **92032** | 1 | 11389.3 | **5632** | 1 | 180.9 | **353792** | 1 | 6253.6 | **10240** | 1 | 4323.8 | **14784** | 1 | 4114.0 | **15552** | 1 | 7247.6 | **8832** | 1 | 7247.6 | **8832** | 1 | 3498.2 | **18304** | 1 | 9955.7 | **6400** | 1 | 2385.0 | **26816** | 1 | 699.6 | **91456** | 1 | 614.0 | **104256** | 1 | 773.0 | **82816** | 1 | 26848.2 | **2368** | 1 | 26848.2 | **2368** | 1 | 4111.6 | **15552** | 1 | 1241.4 | **51584** | 1 | 11172.6 | **5760** | 1 | 1114.8 | **57408** | 1 | 1243.5 | **51456** | 1 | 4109.6 | **15552** | 1 | 7340.7 | **8704** | 1 | 16981.6 | **3776** | 1 | 327.7 | **195328** | 1 | 1376.2 | **46528** | 1 | 1235.7 | **51776** | 1 | 12340.6 | **5184** | 1 | 7707.8 | **8320** | 1 | 12340.6 | **5184** | 1 | 4078.1 | **15680** | 1 | 19578.0 | **3264** | 1 | 6215.3 | **10304** |
# 各 ISL 详细拆解

## ISL=4000, `h800_sxm` (SOL), BS=1, TTFT=296.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 52.553 | 17.7% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **0.6738 ms** × 78 层 = **52.553 ms** |
| Logits + Other | 0.576 | 0.2% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5682 ms** × 1 层 = **0.568 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0073 ms** × 1 层 = **0.007 ms** |
| * Elementwise / Norm | 5.150 | 1.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0293 ms** × 78 层 = **2.289 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0293 ms** × 78 层 = **2.289 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0073 ms** × 78 层 = **0.572 ms** |
| * GEMM | 6.621 | 2.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 2000×4096×6144 (fp8)  → 单次 **0.0509 ms** × 78 层 = **3.968 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 2000×6144×2048 (fp8)  → 单次 **0.0254 ms** × 78 层 = **1.984 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 2000×256×6144 (float16)  → 单次 **0.0086 ms** × 78 层 = **0.669 ms** |
| * MoE Compute | 231.872 | 78.1% | `context_moe` (query_moe, memory): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **2.9727 ms** × 78 层 = **231.872 ms** |
| **总计** | **296.771** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:296.77 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h20_96gb` (SOL), BS=1, TTFT=717.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 351.361 | 49.0% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **4.5046 ms** × 78 层 = **351.361 ms** |
| Logits + Other | 0.470 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.4643 ms** × 1 层 = **0.464 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0060 ms** × 1 层 = **0.006 ms** |
| * Elementwise / Norm | 4.208 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0240 ms** × 78 层 = **1.870 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0240 ms** × 78 层 = **1.870 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0060 ms** × 78 层 = **0.468 ms** |
| * GEMM | 43.105 | 6.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 2000×4096×6144 (fp8)  → 单次 **0.3401 ms** × 78 层 = **26.526 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 2000×6144×2048 (fp8)  → 单次 **0.1700 ms** × 78 层 = **13.263 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 2000×256×6144 (float16)  → 单次 **0.0425 ms** × 78 层 = **3.316 ms** |
| * MoE Compute | 318.314 | 44.4% | `context_moe` (query_moe, compute): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **4.0809 ms** × 78 层 = **318.314 ms** |
| **总计** | **717.458** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:717.46 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `b300_sxm` (SOL), BS=1, TTFT=73.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.166 | 20.7% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **0.1944 ms** × 78 层 = **15.166 ms** |
| Logits + Other | 0.241 | 0.3% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 2.157 | 2.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0123 ms** × 78 层 = **0.958 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0123 ms** × 78 层 = **0.958 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0031 ms** × 78 层 = **0.240 ms** |
| * GEMM | 1.178 | 1.6% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 2000×4096×6144 (nvfp4)  → 单次 **0.0077 ms** × 78 层 = **0.598 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 2000×6144×2048 (nvfp4)  → 单次 **0.0038 ms** × 78 层 = **0.299 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 2000×256×6144 (float16)  → 单次 **0.0036 ms** × 78 层 = **0.280 ms** |
| * MoE Compute | 54.617 | 74.5% | `context_moe` (query_moe, memory): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.7002 ms** × 78 层 = **54.617 ms** |
| **总计** | **73.358** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:73.36 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h20` (SOL), BS=1, TTFT=717.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 351.361 | 49.0% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **4.5046 ms** × 78 层 = **351.361 ms** |
| Logits + Other | 0.470 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.4643 ms** × 1 层 = **0.464 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0060 ms** × 1 层 = **0.006 ms** |
| * Elementwise / Norm | 4.208 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0240 ms** × 78 层 = **1.870 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0240 ms** × 78 层 = **1.870 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0060 ms** × 78 层 = **0.468 ms** |
| * GEMM | 43.105 | 6.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 2000×4096×6144 (fp8)  → 单次 **0.3401 ms** × 78 层 = **26.526 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 2000×6144×2048 (fp8)  → 单次 **0.1700 ms** × 78 层 = **13.263 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 2000×256×6144 (float16)  → 单次 **0.0425 ms** × 78 层 = **3.316 ms** |
| * MoE Compute | 318.314 | 44.4% | `context_moe` (query_moe, compute): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **4.0809 ms** × 78 层 = **318.314 ms** |
| **总计** | **717.458** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:717.46 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h100_sxm` (SOL), BS=1, TTFT=296.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 52.580 | 17.7% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **0.6741 ms** × 78 层 = **52.580 ms** |
| Logits + Other | 0.576 | 0.2% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5682 ms** × 1 层 = **0.568 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0073 ms** × 1 层 = **0.007 ms** |
| * Elementwise / Norm | 5.150 | 1.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0293 ms** × 78 层 = **2.289 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0293 ms** × 78 层 = **2.289 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0073 ms** × 78 层 = **0.572 ms** |
| * GEMM | 6.624 | 2.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 2000×4096×6144 (fp8)  → 单次 **0.0509 ms** × 78 层 = **3.970 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 2000×6144×2048 (fp8)  → 单次 **0.0254 ms** × 78 层 = **1.985 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 2000×256×6144 (float16)  → 单次 **0.0086 ms** × 78 层 = **0.669 ms** |
| * MoE Compute | 231.872 | 78.1% | `context_moe` (query_moe, memory): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **2.9727 ms** × 78 层 = **231.872 ms** |
| **总计** | **296.800** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:296.80 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `mi355x` (SOL), BS=1, TTFT=73.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.259 | 20.7% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **0.1956 ms** × 78 层 = **15.259 ms** |
| Logits + Other | 0.241 | 0.3% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 2.157 | 2.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0123 ms** × 78 层 = **0.958 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0123 ms** × 78 层 = **0.958 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0031 ms** × 78 层 = **0.240 ms** |
| * GEMM | 1.450 | 2.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 2000×4096×6144 (nvfp4)  → 单次 **0.0100 ms** × 78 层 = **0.780 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 2000×6144×2048 (nvfp4)  → 单次 **0.0050 ms** × 78 层 = **0.390 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 2000×256×6144 (float16)  → 单次 **0.0036 ms** × 78 层 = **0.280 ms** |
| * MoE Compute | 54.617 | 74.1% | `context_moe` (query_moe, memory): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.7002 ms** × 78 层 = **54.617 ms** |
| **总计** | **73.723** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:73.72 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `mi308x` (SOL), BS=1, TTFT=523.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 256.165 | 49.0% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **3.2842 ms** × 78 层 = **256.165 ms** |
| Logits + Other | 0.364 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.3591 ms** × 1 层 = **0.359 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0046 ms** × 1 层 = **0.005 ms** |
| * Elementwise / Norm | 3.255 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0185 ms** × 78 层 = **1.447 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0185 ms** × 78 层 = **1.447 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0046 ms** × 78 层 = **0.362 ms** |
| * GEMM | 31.426 | 6.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 2000×4096×6144 (fp8)  → 单次 **0.2479 ms** × 78 层 = **19.339 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 2000×6144×2048 (fp8)  → 单次 **0.1240 ms** × 78 层 = **9.670 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 2000×256×6144 (float16)  → 单次 **0.0310 ms** × 78 层 = **2.417 ms** |
| * MoE Compute | 232.071 | 44.3% | `context_moe` (query_moe, compute): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **2.9753 ms** × 78 层 = **232.071 ms** |
| **总计** | **523.281** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:523.28 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `vera_rubin` (SOL), BS=1, TTFT=25.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.922 | 15.7% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **0.0503 ms** × 78 层 = **3.922 ms** |
| Logits + Other | 0.088 | 0.4% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.0865 ms** × 1 层 = **0.087 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0011 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 0.784 | 3.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0045 ms** × 78 层 = **0.349 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0045 ms** × 78 层 = **0.349 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0011 ms** × 78 层 = **0.087 ms** |
| * GEMM | 0.337 | 1.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 2000×4096×6144 (nvfp4)  → 单次 **0.0020 ms** × 78 层 = **0.157 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 2000×256×6144 (float16)  → 单次 **0.0013 ms** × 78 层 = **0.102 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 2000×6144×2048 (nvfp4)  → 单次 **0.0010 ms** × 78 层 = **0.079 ms** |
| * MoE Compute | 19.861 | 79.5% | `context_moe` (query_moe, memory): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.2546 ms** × 78 层 = **19.861 ms** |
| **总计** | **24.992** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:24.99 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx_pro_5000` (SOL), BS=1, TTFT=491.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 139.887 | 28.4% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **1.7934 ms** × 78 层 = **139.887 ms** |
| Logits + Other | 1.435 | 0.3% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.4163 ms** × 1 层 = **1.416 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0183 ms** × 1 层 = **0.018 ms** |
| * Elementwise / Norm | 12.837 | 2.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0731 ms** × 78 层 = **5.705 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0731 ms** × 78 层 = **5.705 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0183 ms** × 78 层 = **1.426 ms** |
| * GEMM | 12.517 | 2.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 2000×4096×6144 (nvfp4)  → 单次 **0.0917 ms** × 78 层 = **7.151 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 2000×6144×2048 (nvfp4)  → 单次 **0.0458 ms** × 78 层 = **3.575 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 2000×256×6144 (float16)  → 单次 **0.0230 ms** × 78 层 = **1.791 ms** |
| * MoE Compute | 325.099 | 66.1% | `context_moe` (query_moe, memory): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **4.1679 ms** × 78 层 = **325.099 ms** |
| **总计** | **491.774** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:491.77 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `ascend_950pr` (SOL), BS=1, TTFT=389.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 95.997 | 24.6% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **1.2307 ms** × 78 层 = **95.997 ms** |
| Logits + Other | 1.205 | 0.3% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.1897 ms** × 1 层 = **1.190 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0154 ms** × 1 层 = **0.015 ms** |
| * Elementwise / Norm | 10.783 | 2.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0614 ms** × 78 层 = **4.792 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0614 ms** × 78 层 = **4.792 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0154 ms** × 78 层 = **1.198 ms** |
| * GEMM | 8.762 | 2.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 2000×4096×6144 (nvfp4)  → 单次 **0.0629 ms** × 78 层 = **4.907 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 2000×6144×2048 (nvfp4)  → 单次 **0.0315 ms** × 78 层 = **2.454 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 2000×256×6144 (float16)  → 单次 **0.0180 ms** × 78 层 = **1.401 ms** |
| * MoE Compute | 273.083 | 70.1% | `context_moe` (query_moe, memory): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **3.5011 ms** × 78 层 = **273.083 ms** |
| **总计** | **389.831** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:389.83 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx5090` (SOL), BS=1, TTFT=353.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 91.605 | 25.9% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **1.1744 ms** × 78 层 = **91.605 ms** |
| Logits + Other | 1.071 | 0.3% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.0575 ms** × 1 层 = **1.057 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0137 ms** × 1 层 = **0.014 ms** |
| * Elementwise / Norm | 9.585 | 2.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0546 ms** × 78 层 = **4.260 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0546 ms** × 78 层 = **4.260 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0137 ms** × 78 层 = **1.065 ms** |
| * GEMM | 8.264 | 2.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 2000×4096×6144 (nvfp4)  → 单次 **0.0600 ms** × 78 层 = **4.679 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 2000×6144×2048 (nvfp4)  → 单次 **0.0300 ms** × 78 层 = **2.340 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 2000×256×6144 (float16)  → 单次 **0.0160 ms** × 78 层 = **1.246 ms** |
| * MoE Compute | 242.741 | 68.7% | `context_moe` (query_moe, memory): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **3.1121 ms** × 78 层 = **242.741 ms** |
| **总计** | **353.266** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:353.27 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx4090` (SOL), BS=1, TTFT=967.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 157.342 | 16.3% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **2.0172 ms** × 78 层 = **157.342 ms** |
| Logits + Other | 1.913 | 0.2% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.8884 ms** × 1 层 = **1.888 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0244 ms** × 1 层 = **0.024 ms** |
| * Elementwise / Norm | 17.115 | 1.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0975 ms** × 78 层 = **7.607 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0975 ms** × 78 层 = **7.607 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0244 ms** × 78 层 = **1.902 ms** |
| * GEMM | 20.042 | 2.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 2000×4096×6144 (fp8)  → 单次 **0.1523 ms** × 78 层 = **11.879 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 2000×6144×2048 (fp8)  → 单次 **0.0761 ms** × 78 层 = **5.939 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 2000×256×6144 (float16)  → 单次 **0.0285 ms** × 78 层 = **2.224 ms** |
| * MoE Compute | 770.605 | 79.7% | `context_moe` (query_moe, memory): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **9.8796 ms** × 78 层 = **770.605 ms** |
| **总计** | **967.017** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:967.02 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx4090_48gb` (SOL), BS=1, TTFT=967.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 157.342 | 16.3% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **2.0172 ms** × 78 层 = **157.342 ms** |
| Logits + Other | 1.913 | 0.2% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.8884 ms** × 1 层 = **1.888 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0244 ms** × 1 层 = **0.024 ms** |
| * Elementwise / Norm | 17.115 | 1.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0975 ms** × 78 层 = **7.607 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0975 ms** × 78 层 = **7.607 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0244 ms** × 78 层 = **1.902 ms** |
| * GEMM | 20.042 | 2.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 2000×4096×6144 (fp8)  → 单次 **0.1523 ms** × 78 层 = **11.879 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 2000×6144×2048 (fp8)  → 单次 **0.0761 ms** × 78 层 = **5.939 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 2000×256×6144 (float16)  → 单次 **0.0285 ms** × 78 层 = **2.224 ms** |
| * MoE Compute | 770.605 | 79.7% | `context_moe` (query_moe, memory): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **9.8796 ms** × 78 层 = **770.605 ms** |
| **总计** | **967.017** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:967.02 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx_pro_6000` (SOL), BS=1, TTFT=369.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 76.798 | 20.8% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **0.9846 ms** × 78 层 = **76.798 ms** |
| Logits + Other | 1.207 | 0.3% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.1919 ms** × 1 层 = **1.192 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0154 ms** × 1 层 = **0.015 ms** |
| * Elementwise / Norm | 10.803 | 2.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0616 ms** × 78 层 = **4.801 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0616 ms** × 78 层 = **4.801 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0154 ms** × 78 层 = **1.200 ms** |
| * GEMM | 7.293 | 2.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 2000×4096×6144 (nvfp4)  → 单次 **0.0503 ms** × 78 层 = **3.926 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 2000×6144×2048 (nvfp4)  → 单次 **0.0252 ms** × 78 层 = **1.963 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 2000×256×6144 (float16)  → 单次 **0.0180 ms** × 78 层 = **1.404 ms** |
| * MoE Compute | 273.596 | 74.0% | `context_moe` (query_moe, memory): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **3.5076 ms** × 78 层 = **273.596 ms** |
| **总计** | **369.697** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:369.70 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `l20` (SOL), BS=1, TTFT=1166.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 217.579 | 18.7% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **2.7895 ms** × 78 层 = **217.579 ms** |
| Logits + Other | 2.232 | 0.2% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **2.2031 ms** × 1 层 = **2.203 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0284 ms** × 1 层 = **0.028 ms** |
| * Elementwise / Norm | 19.968 | 1.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.1138 ms** × 78 层 = **8.875 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.1138 ms** × 78 层 = **8.875 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0284 ms** × 78 层 = **2.219 ms** |
| * GEMM | 27.234 | 2.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 2000×4096×6144 (fp8)  → 单次 **0.2106 ms** × 78 层 = **16.426 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 2000×6144×2048 (fp8)  → 单次 **0.1053 ms** × 78 层 = **8.213 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 2000×256×6144 (float16)  → 单次 **0.0333 ms** × 78 层 = **2.595 ms** |
| * MoE Compute | 899.039 | 77.1% | `context_moe` (query_moe, memory): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **11.5261 ms** × 78 层 = **899.039 ms** |
| **总计** | **1166.052** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1166.05 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h200_sxm` (SOL), BS=1, TTFT=224.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 52.580 | 23.4% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **0.6741 ms** × 78 层 = **52.580 ms** |
| Logits + Other | 0.402 | 0.2% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.3966 ms** × 1 层 = **0.397 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0051 ms** × 1 层 = **0.005 ms** |
| * Elementwise / Norm | 3.594 | 1.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0205 ms** × 78 层 = **1.597 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0205 ms** × 78 层 = **1.597 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0051 ms** × 78 层 = **0.399 ms** |
| * GEMM | 6.450 | 2.9% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 2000×4096×6144 (fp8)  → 单次 **0.0509 ms** × 78 层 = **3.970 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 2000×6144×2048 (fp8)  → 单次 **0.0254 ms** × 78 层 = **1.985 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 2000×256×6144 (float16)  → 单次 **0.0064 ms** × 78 层 = **0.496 ms** |
| * MoE Compute | 161.827 | 72.0% | `context_moe` (query_moe, memory): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **2.0747 ms** × 78 层 = **161.827 ms** |
| **总计** | **224.853** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:224.85 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `gb200` (SOL), BS=1, TTFT=73.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.360 | 20.8% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **0.1969 ms** × 78 层 = **15.360 ms** |
| Logits + Other | 0.241 | 0.3% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 2.157 | 2.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0123 ms** × 78 层 = **0.958 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0123 ms** × 78 层 = **0.958 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0031 ms** × 78 层 = **0.240 ms** |
| * GEMM | 1.458 | 2.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 2000×4096×6144 (nvfp4)  → 单次 **0.0101 ms** × 78 层 = **0.785 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 2000×6144×2048 (nvfp4)  → 单次 **0.0050 ms** × 78 层 = **0.393 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 2000×256×6144 (float16)  → 单次 **0.0036 ms** × 78 层 = **0.280 ms** |
| * MoE Compute | 54.617 | 74.0% | `context_moe` (query_moe, memory): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.7002 ms** × 78 层 = **54.617 ms** |
| **总计** | **73.832** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:73.83 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `gb300` (SOL), BS=1, TTFT=71.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.546 | 18.9% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **0.1737 ms** × 78 层 = **13.546 ms** |
| Logits + Other | 0.241 | 0.3% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 2.157 | 3.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0123 ms** × 78 层 = **0.958 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0123 ms** × 78 层 = **0.958 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0031 ms** × 78 层 = **0.240 ms** |
| * GEMM | 1.065 | 1.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 2000×4096×6144 (nvfp4)  → 单次 **0.0067 ms** × 78 层 = **0.523 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 2000×256×6144 (float16)  → 单次 **0.0036 ms** × 78 层 = **0.280 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 2000×6144×2048 (nvfp4)  → 单次 **0.0034 ms** × 78 层 = **0.262 ms** |
| * MoE Compute | 54.617 | 76.3% | `context_moe` (query_moe, memory): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.7002 ms** × 78 层 = **54.617 ms** |
| **总计** | **71.626** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:71.63 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `b200_sxm` (SOL), BS=1, TTFT=75.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.066 | 22.6% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **0.2188 ms** × 78 层 = **17.066 ms** |
| Logits + Other | 0.241 | 0.3% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 2.157 | 2.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0123 ms** × 78 层 = **0.958 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0123 ms** × 78 层 = **0.958 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0031 ms** × 78 层 = **0.240 ms** |
| * GEMM | 1.589 | 2.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 2000×4096×6144 (nvfp4)  → 单次 **0.0112 ms** × 78 层 = **0.872 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 2000×6144×2048 (nvfp4)  → 单次 **0.0056 ms** × 78 层 = **0.436 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 2000×256×6144 (float16)  → 单次 **0.0036 ms** × 78 层 = **0.280 ms** |
| * MoE Compute | 54.617 | 72.2% | `context_moe` (query_moe, memory): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.7002 ms** × 78 层 = **54.617 ms** |
| **总计** | **75.669** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:75.67 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `b300_sxm` (SOL), BS=1, TTFT=277.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 184.964 | 66.6% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **2.3713 ms** × 78 层 = **184.964 ms** |
| Logits + Other | 0.263 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0246 ms** × 1 层 = **0.025 ms** |
| * Elementwise / Norm | 17.252 | 6.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 78 层 = **7.668 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 78 层 = **7.668 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0246 ms** × 78 层 = **1.917 ms** |
| * GEMM | 9.206 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×4096×6144 (nvfp4)  → 单次 **0.0614 ms** × 78 层 = **4.786 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×6144×2048 (nvfp4)  → 单次 **0.0307 ms** × 78 层 = **2.393 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 16000×256×6144 (float16)  → 单次 **0.0260 ms** × 78 层 = **2.027 ms** |
| * MoE Compute | 65.938 | 23.8% | `context_moe` (query_moe, memory): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.8454 ms** × 78 层 = **65.938 ms** |
| **总计** | **277.624** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:277.62 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h20_96gb` (SOL), BS=1, TTFT=6703.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3778.317 | 56.4% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **48.4400 ms** × 78 层 = **3778.317 ms** |
| Logits + Other | 0.512 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.4643 ms** × 1 层 = **0.464 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0480 ms** × 1 层 = **0.048 ms** |
| * Elementwise / Norm | 33.663 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 78 层 = **14.961 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 78 层 = **14.961 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0480 ms** × 78 层 = **3.740 ms** |
| * GEMM | 344.840 | 5.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×4096×6144 (fp8)  → 单次 **2.7206 ms** × 78 层 = **212.209 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×6144×2048 (fp8)  → 单次 **1.3603 ms** × 78 层 = **106.105 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 16000×256×6144 (float16)  → 单次 **0.3401 ms** × 78 层 = **26.526 ms** |
| * MoE Compute | 2546.509 | 38.0% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **32.6476 ms** × 78 层 = **2546.509 ms** |
| **总计** | **6703.841** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:6703.84 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h200_sxm` (SOL), BS=1, TTFT=1027.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 565.410 | 55.0% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **7.2489 ms** × 78 层 = **565.410 ms** |
| Logits + Other | 0.438 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.3966 ms** × 1 层 = **0.397 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0410 ms** × 1 层 = **0.041 ms** |
| * Elementwise / Norm | 28.754 | 2.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1638 ms** × 78 层 = **12.780 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1638 ms** × 78 层 = **12.780 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0410 ms** × 78 层 = **3.195 ms** |
| * GEMM | 51.604 | 5.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×4096×6144 (fp8)  → 单次 **0.4071 ms** × 78 层 = **31.756 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×6144×2048 (fp8)  → 单次 **0.2036 ms** × 78 层 = **15.878 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 16000×256×6144 (float16)  → 单次 **0.0509 ms** × 78 层 = **3.970 ms** |
| * MoE Compute | 381.075 | 37.1% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **4.8856 ms** × 78 层 = **381.075 ms** |
| **总计** | **1027.281** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1027.28 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `b200_sxm` (SOL), BS=1, TTFT=313.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 200.165 | 63.8% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **2.5662 ms** × 78 层 = **200.165 ms** |
| Logits + Other | 0.263 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0246 ms** × 1 层 = **0.025 ms** |
| * Elementwise / Norm | 17.252 | 5.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 78 层 = **7.668 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 78 层 = **7.668 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0246 ms** × 78 层 = **1.917 ms** |
| * GEMM | 12.496 | 4.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×4096×6144 (nvfp4)  → 单次 **0.0895 ms** × 78 层 = **6.979 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×6144×2048 (nvfp4)  → 单次 **0.0447 ms** × 78 层 = **3.490 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 16000×256×6144 (float16)  → 单次 **0.0260 ms** × 78 层 = **2.027 ms** |
| * MoE Compute | 83.752 | 26.7% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **1.0737 ms** × 78 层 = **83.752 ms** |
| **总计** | **313.928** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:313.93 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h800_sxm` (SOL), BS=1, TTFT=1040.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 565.125 | 54.3% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **7.2452 ms** × 78 层 = **565.125 ms** |
| Logits + Other | 0.627 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5682 ms** × 1 层 = **0.568 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0587 ms** × 1 层 = **0.059 ms** |
| * Elementwise / Norm | 41.200 | 4.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.2348 ms** × 78 层 = **18.311 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.2348 ms** × 78 层 = **18.311 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0587 ms** × 78 层 = **4.578 ms** |
| * GEMM | 52.452 | 5.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×4096×6144 (fp8)  → 单次 **0.4069 ms** × 78 层 = **31.740 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×6144×2048 (fp8)  → 单次 **0.2035 ms** × 78 层 = **15.870 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 16000×256×6144 (float16)  → 单次 **0.0621 ms** × 78 层 = **4.842 ms** |
| * MoE Compute | 380.883 | 36.6% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **4.8831 ms** × 78 层 = **380.883 ms** |
| **总计** | **1040.286** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1040.29 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h100_sxm` (SOL), BS=1, TTFT=1040.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 565.410 | 54.3% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **7.2489 ms** × 78 层 = **565.410 ms** |
| Logits + Other | 0.627 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5682 ms** × 1 层 = **0.568 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0587 ms** × 1 层 = **0.059 ms** |
| * Elementwise / Norm | 41.200 | 4.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.2348 ms** × 78 层 = **18.311 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.2348 ms** × 78 层 = **18.311 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0587 ms** × 78 层 = **4.578 ms** |
| * GEMM | 52.476 | 5.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×4096×6144 (fp8)  → 单次 **0.4071 ms** × 78 层 = **31.756 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×6144×2048 (fp8)  → 单次 **0.2036 ms** × 78 层 = **15.878 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 16000×256×6144 (float16)  → 单次 **0.0621 ms** × 78 层 = **4.842 ms** |
| * MoE Compute | 381.075 | 36.6% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **4.8856 ms** × 78 层 = **381.075 ms** |
| **总计** | **1040.788** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1040.79 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h20` (SOL), BS=1, TTFT=6703.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3778.317 | 56.4% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **48.4400 ms** × 78 层 = **3778.317 ms** |
| Logits + Other | 0.512 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.4643 ms** × 1 层 = **0.464 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0480 ms** × 1 层 = **0.048 ms** |
| * Elementwise / Norm | 33.663 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 78 层 = **14.961 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 78 层 = **14.961 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0480 ms** × 78 层 = **3.740 ms** |
| * GEMM | 344.840 | 5.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×4096×6144 (fp8)  → 单次 **2.7206 ms** × 78 层 = **212.209 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×6144×2048 (fp8)  → 单次 **1.3603 ms** × 78 层 = **106.105 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 16000×256×6144 (float16)  → 单次 **0.3401 ms** × 78 层 = **26.526 ms** |
| * MoE Compute | 2546.509 | 38.0% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **32.6476 ms** × 78 层 = **2546.509 ms** |
| **总计** | **6703.841** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:6703.84 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `mi355x` (SOL), BS=1, TTFT=282.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 178.967 | 63.3% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **2.2945 ms** × 78 层 = **178.967 ms** |
| Logits + Other | 0.263 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0246 ms** × 1 层 = **0.025 ms** |
| * Elementwise / Norm | 17.252 | 6.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 78 层 = **7.668 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 78 层 = **7.668 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0246 ms** × 78 层 = **1.917 ms** |
| * GEMM | 11.388 | 4.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×4096×6144 (nvfp4)  → 单次 **0.0800 ms** × 78 层 = **6.240 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×6144×2048 (nvfp4)  → 单次 **0.0400 ms** × 78 层 = **3.120 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 16000×256×6144 (float16)  → 单次 **0.0260 ms** × 78 层 = **2.027 ms** |
| * MoE Compute | 74.882 | 26.5% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.9600 ms** × 78 层 = **74.882 ms** |
| **总计** | **282.752** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:282.75 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `gb200` (SOL), BS=1, TTFT=284.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 180.148 | 63.3% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **2.3096 ms** × 78 层 = **180.148 ms** |
| Logits + Other | 0.263 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0246 ms** × 1 层 = **0.025 ms** |
| * Elementwise / Norm | 17.252 | 6.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 78 层 = **7.668 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 78 层 = **7.668 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0246 ms** × 78 层 = **1.917 ms** |
| * GEMM | 11.450 | 4.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×4096×6144 (nvfp4)  → 单次 **0.0805 ms** × 78 层 = **6.281 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×6144×2048 (nvfp4)  → 单次 **0.0403 ms** × 78 层 = **3.141 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 16000×256×6144 (float16)  → 单次 **0.0260 ms** × 78 层 = **2.027 ms** |
| * MoE Compute | 75.377 | 26.5% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.9664 ms** × 78 层 = **75.377 ms** |
| **总计** | **284.489** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:284.49 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `l20` (SOL), BS=1, TTFT=4294.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2339.711 | 54.5% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **29.9963 ms** × 78 层 = **2339.711 ms** |
| Logits + Other | 2.431 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **2.2031 ms** × 1 层 = **2.203 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.2276 ms** × 1 层 = **0.228 ms** |
| * Elementwise / Norm | 159.744 | 3.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.9102 ms** × 78 层 = **70.997 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.9102 ms** × 78 层 = **70.997 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.2276 ms** × 78 层 = **17.749 ms** |
| * GEMM | 215.888 | 5.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×4096×6144 (fp8)  → 单次 **1.6847 ms** × 78 层 = **131.410 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×6144×2048 (fp8)  → 单次 **0.8424 ms** × 78 层 = **65.705 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 16000×256×6144 (float16)  → 单次 **0.2407 ms** × 78 层 = **18.773 ms** |
| * MoE Compute | 1576.918 | 36.7% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **20.2169 ms** × 78 层 = **1576.918 ms** |
| **总计** | **4294.691** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4294.69 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `gb300` (SOL), BS=1, TTFT=257.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 165.639 | 64.4% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **2.1236 ms** × 78 层 = **165.639 ms** |
| Logits + Other | 0.263 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0246 ms** × 1 层 = **0.025 ms** |
| * Elementwise / Norm | 17.252 | 6.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 78 层 = **7.668 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 78 层 = **7.668 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0246 ms** × 78 层 = **1.917 ms** |
| * GEMM | 8.309 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×4096×6144 (nvfp4)  → 单次 **0.0537 ms** × 78 层 = **4.188 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×6144×2048 (nvfp4)  → 单次 **0.0268 ms** × 78 层 = **2.094 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 16000×256×6144 (float16)  → 单次 **0.0260 ms** × 78 层 = **2.027 ms** |
| * MoE Compute | 65.938 | 25.6% | `context_moe` (query_moe, memory): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.8454 ms** × 78 层 = **65.938 ms** |
| **总计** | **257.401** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:257.40 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `ascend_950pr` (SOL), BS=1, TTFT=1753.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1125.927 | 64.2% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **14.4350 ms** × 78 层 = **1125.927 ms** |
| Logits + Other | 1.313 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.1897 ms** × 1 层 = **1.190 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1229 ms** × 1 层 = **0.123 ms** |
| * Elementwise / Norm | 86.262 | 4.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4915 ms** × 78 层 = **38.339 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4915 ms** × 78 层 = **38.339 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1229 ms** × 78 层 = **9.585 ms** |
| * GEMM | 69.025 | 3.9% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×4096×6144 (nvfp4)  → 单次 **0.5033 ms** × 78 层 = **39.259 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×6144×2048 (nvfp4)  → 单次 **0.2517 ms** × 78 层 = **19.629 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 16000×256×6144 (float16)  → 单次 **0.1300 ms** × 78 层 = **10.137 ms** |
| * MoE Compute | 471.104 | 26.9% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **6.0398 ms** × 78 层 = **471.104 ms** |
| **总计** | **1753.631** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1753.63 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `mi308x` (SOL), BS=1, TTFT=4889.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2754.635 | 56.3% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **35.3158 ms** × 78 层 = **2754.635 ms** |
| Logits + Other | 0.396 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.3591 ms** × 1 层 = **0.359 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0371 ms** × 1 层 = **0.037 ms** |
| * Elementwise / Norm | 26.041 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1484 ms** × 78 层 = **11.574 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1484 ms** × 78 层 = **11.574 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0371 ms** × 78 层 = **2.893 ms** |
| * GEMM | 251.410 | 5.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×4096×6144 (fp8)  → 单次 **1.9835 ms** × 78 层 = **154.714 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×6144×2048 (fp8)  → 单次 **0.9918 ms** × 78 层 = **77.357 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 16000×256×6144 (float16)  → 单次 **0.2479 ms** × 78 层 = **19.339 ms** |
| * MoE Compute | 1856.568 | 38.0% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **23.8022 ms** × 78 层 = **1856.568 ms** |
| **总计** | **4889.051** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4889.05 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx4090` (SOL), BS=1, TTFT=3129.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1691.954 | 54.1% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **21.6917 ms** × 78 层 = **1691.954 ms** |
| Logits + Other | 2.083 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.8884 ms** × 1 层 = **1.888 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1950 ms** × 1 层 = **0.195 ms** |
| * Elementwise / Norm | 136.923 | 4.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.7802 ms** × 78 层 = **60.855 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.7802 ms** × 78 层 = **60.855 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1950 ms** × 78 层 = **15.214 ms** |
| * GEMM | 158.634 | 5.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×4096×6144 (fp8)  → 单次 **1.2183 ms** × 78 层 = **95.029 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×6144×2048 (fp8)  → 单次 **0.6092 ms** × 78 层 = **47.514 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 16000×256×6144 (float16)  → 单次 **0.2063 ms** × 78 层 = **16.091 ms** |
| * MoE Compute | 1140.343 | 36.4% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **14.6198 ms** × 78 层 = **1140.343 ms** |
| **总计** | **3129.938** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3129.94 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx_pro_5000` (SOL), BS=1, TTFT=2531.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1640.695 | 64.8% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **21.0345 ms** × 78 层 = **1640.695 ms** |
| Logits + Other | 1.563 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.4163 ms** × 1 层 = **1.416 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1463 ms** × 1 层 = **0.146 ms** |
| * Elementwise / Norm | 102.693 | 4.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.5851 ms** × 78 层 = **45.641 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.5851 ms** × 78 层 = **45.641 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1463 ms** × 78 层 = **11.410 ms** |
| * GEMM | 100.139 | 4.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×4096×6144 (nvfp4)  → 单次 **0.7334 ms** × 78 层 = **57.208 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×6144×2048 (nvfp4)  → 单次 **0.3667 ms** × 78 层 = **28.604 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 16000×256×6144 (float16)  → 单次 **0.1837 ms** × 78 层 = **14.328 ms** |
| * MoE Compute | 686.491 | 27.1% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **8.8012 ms** × 78 层 = **686.491 ms** |
| **总计** | **2531.580** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2531.58 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx4090_48gb` (SOL), BS=1, TTFT=3129.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1691.954 | 54.1% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **21.6917 ms** × 78 层 = **1691.954 ms** |
| Logits + Other | 2.083 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.8884 ms** × 1 层 = **1.888 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1950 ms** × 1 层 = **0.195 ms** |
| * Elementwise / Norm | 136.923 | 4.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.7802 ms** × 78 层 = **60.855 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.7802 ms** × 78 层 = **60.855 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1950 ms** × 78 层 = **15.214 ms** |
| * GEMM | 158.634 | 5.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×4096×6144 (fp8)  → 单次 **1.2183 ms** × 78 层 = **95.029 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×6144×2048 (fp8)  → 单次 **0.6092 ms** × 78 层 = **47.514 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 16000×256×6144 (float16)  → 单次 **0.2063 ms** × 78 层 = **16.091 ms** |
| * MoE Compute | 1140.343 | 36.4% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **14.6198 ms** × 78 层 = **1140.343 ms** |
| **总计** | **3129.938** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3129.94 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx5090` (SOL), BS=1, TTFT=1667.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1074.561 | 64.5% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **13.7764 ms** × 78 层 = **1074.561 ms** |
| Logits + Other | 1.167 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.0575 ms** × 1 层 = **1.057 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1092 ms** × 1 层 = **0.109 ms** |
| * Elementwise / Norm | 76.677 | 4.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4369 ms** × 78 层 = **34.079 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4369 ms** × 78 层 = **34.079 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1092 ms** × 78 层 = **8.520 ms** |
| * GEMM | 65.520 | 3.9% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×4096×6144 (nvfp4)  → 单次 **0.4799 ms** × 78 层 = **37.434 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×6144×2048 (nvfp4)  → 单次 **0.2400 ms** × 78 层 = **18.717 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 16000×256×6144 (float16)  → 单次 **0.1201 ms** × 78 层 = **9.370 ms** |
| * MoE Compute | 449.205 | 26.9% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **5.7590 ms** × 78 层 = **449.205 ms** |
| **总计** | **1667.131** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1667.13 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx_pro_6000` (SOL), BS=1, TTFT=1422.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 900.741 | 63.3% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **11.5480 ms** × 78 层 = **900.741 ms** |
| Logits + Other | 1.315 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.1919 ms** × 1 层 = **1.192 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1231 ms** × 1 层 = **0.123 ms** |
| * Elementwise / Norm | 86.424 | 6.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4924 ms** × 78 层 = **38.411 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4924 ms** × 78 层 = **38.411 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1231 ms** × 78 层 = **9.603 ms** |
| * GEMM | 57.267 | 4.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×4096×6144 (nvfp4)  → 单次 **0.4027 ms** × 78 层 = **31.407 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×6144×2048 (nvfp4)  → 单次 **0.2013 ms** × 78 层 = **15.703 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 16000×256×6144 (float16)  → 单次 **0.1302 ms** × 78 层 = **10.156 ms** |
| * MoE Compute | 376.883 | 26.5% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **4.8318 ms** × 78 层 = **376.883 ms** |
| **总计** | **1422.630** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1422.63 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `vera_rubin` (SOL), BS=1, TTFT=80.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 47.740 | 59.2% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **0.6121 ms** × 78 层 = **47.740 ms** |
| Logits + Other | 0.095 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.0865 ms** × 1 层 = **0.087 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0089 ms** × 1 层 = **0.009 ms** |
| * Elementwise / Norm | 6.274 | 7.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0357 ms** × 78 层 = **2.788 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0357 ms** × 78 层 = **2.788 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0089 ms** × 78 层 = **0.697 ms** |
| * GEMM | 2.622 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×4096×6144 (nvfp4)  → 单次 **0.0161 ms** × 78 层 = **1.256 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 16000×256×6144 (float16)  → 单次 **0.0095 ms** × 78 层 = **0.737 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×6144×2048 (nvfp4)  → 单次 **0.0081 ms** × 78 层 = **0.628 ms** |
| * MoE Compute | 23.978 | 29.7% | `context_moe` (query_moe, memory): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.3074 ms** × 78 层 = **23.978 ms** |
| **总计** | **80.708** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:80.71 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h20` (SOL), BS=1, TTFT=15617.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9767.145 | 62.5% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **125.2198 ms** × 78 层 = **9767.145 ms** |
| Logits + Other | 0.560 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.4643 ms** × 1 层 = **0.464 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0959 ms** × 1 层 = **0.096 ms** |
| * Elementwise / Norm | 67.326 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.3836 ms** × 78 层 = **29.923 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.3836 ms** × 78 层 = **29.923 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0959 ms** × 78 层 = **7.481 ms** |
| * GEMM | 689.680 | 4.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (fp8)  → 单次 **5.4413 ms** × 78 层 = **424.418 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (fp8)  → 单次 **2.7206 ms** × 78 层 = **212.209 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×256×6144 (float16)  → 单次 **0.6802 ms** × 78 层 = **53.052 ms** |
| * MoE Compute | 5093.019 | 32.6% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **65.2951 ms** × 78 层 = **5093.019 ms** |
| **总计** | **15617.730** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:15617.73 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h20_96gb` (SOL), BS=1, TTFT=15617.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9767.145 | 62.5% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **125.2198 ms** × 78 层 = **9767.145 ms** |
| Logits + Other | 0.560 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.4643 ms** × 1 层 = **0.464 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0959 ms** × 1 层 = **0.096 ms** |
| * Elementwise / Norm | 67.326 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.3836 ms** × 78 层 = **29.923 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.3836 ms** × 78 层 = **29.923 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0959 ms** × 78 层 = **7.481 ms** |
| * GEMM | 689.680 | 4.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (fp8)  → 单次 **5.4413 ms** × 78 层 = **424.418 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (fp8)  → 单次 **2.7206 ms** × 78 层 = **212.209 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×256×6144 (float16)  → 单次 **0.6802 ms** × 78 层 = **53.052 ms** |
| * MoE Compute | 5093.019 | 32.6% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **65.2951 ms** × 78 层 = **5093.019 ms** |
| **总计** | **15617.730** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:15617.73 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `b300_sxm` (SOL), BS=1, TTFT=683.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 515.332 | 75.4% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **6.6068 ms** × 78 层 = **515.332 ms** |
| Logits + Other | 0.287 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 1 层 = **0.049 ms** |
| * Elementwise / Norm | 34.505 | 5.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 78 层 = **15.335 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 78 层 = **15.335 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 78 层 = **3.834 ms** |
| * GEMM | 18.382 | 2.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.1227 ms** × 78 层 = **9.572 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.0614 ms** × 78 层 = **4.786 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.0516 ms** × 78 层 = **4.024 ms** |
| * MoE Compute | 114.860 | 16.8% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **1.4726 ms** × 78 层 = **114.860 ms** |
| **总计** | **683.365** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:683.36 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h100_sxm` (SOL), BS=1, TTFT=2411.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1461.615 | 60.6% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **18.7387 ms** × 78 层 = **1461.615 ms** |
| Logits + Other | 0.686 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5682 ms** × 1 层 = **0.568 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1174 ms** × 1 层 = **0.117 ms** |
| * Elementwise / Norm | 82.399 | 3.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 78 层 = **36.622 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 78 层 = **36.622 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1174 ms** × 78 层 = **9.155 ms** |
| * GEMM | 104.879 | 4.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (fp8)  → 单次 **0.8143 ms** × 78 层 = **63.513 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (fp8)  → 单次 **0.4071 ms** × 78 层 = **31.756 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.1232 ms** × 78 层 = **9.610 ms** |
| * MoE Compute | 762.150 | 31.6% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **9.7712 ms** × 78 层 = **762.150 ms** |
| **总计** | **2411.730** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2411.73 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `gb200` (SOL), BS=1, TTFT=699.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 491.159 | 70.2% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **6.2969 ms** × 78 层 = **491.159 ms** |
| Logits + Other | 0.287 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 1 层 = **0.049 ms** |
| * Elementwise / Norm | 34.505 | 4.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 78 层 = **15.335 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 78 层 = **15.335 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 78 层 = **3.834 ms** |
| * GEMM | 22.868 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.1611 ms** × 78 层 = **12.563 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.0805 ms** × 78 层 = **6.281 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.0516 ms** × 78 层 = **4.024 ms** |
| * MoE Compute | 150.753 | 21.5% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **1.9327 ms** × 78 层 = **150.753 ms** |
| **总计** | **699.572** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:699.57 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h800_sxm` (SOL), BS=1, TTFT=2410.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1460.877 | 60.6% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **18.7292 ms** × 78 层 = **1460.877 ms** |
| Logits + Other | 0.686 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5682 ms** × 1 层 = **0.568 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1174 ms** × 1 层 = **0.117 ms** |
| * Elementwise / Norm | 82.399 | 3.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 78 层 = **36.622 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 78 层 = **36.622 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1174 ms** × 78 层 = **9.155 ms** |
| * GEMM | 104.831 | 4.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (fp8)  → 单次 **0.8139 ms** × 78 层 = **63.480 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (fp8)  → 单次 **0.4069 ms** × 78 层 = **31.740 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.1232 ms** × 78 层 = **9.610 ms** |
| * MoE Compute | 761.765 | 31.6% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **9.7662 ms** × 78 层 = **761.765 ms** |
| **总计** | **2410.558** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2410.56 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx4090` (SOL), BS=1, TTFT=7247.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4373.790 | 60.3% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **56.0742 ms** × 78 层 = **4373.790 ms** |
| Logits + Other | 2.278 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.8884 ms** × 1 层 = **1.888 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.3901 ms** × 1 层 = **0.390 ms** |
| * Elementwise / Norm | 273.847 | 3.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.5604 ms** × 78 层 = **121.710 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.5604 ms** × 78 层 = **121.710 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.3901 ms** × 78 层 = **30.427 ms** |
| * GEMM | 317.024 | 4.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (fp8)  → 单次 **2.4366 ms** × 78 层 = **190.057 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (fp8)  → 单次 **1.2183 ms** × 78 层 = **95.029 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.4095 ms** × 78 层 = **31.939 ms** |
| * MoE Compute | 2280.686 | 31.5% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **29.2396 ms** × 78 层 = **2280.686 ms** |
| **总计** | **7247.626** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:7247.63 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `b200_sxm` (SOL), BS=1, TTFT=773.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 545.732 | 70.6% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **6.9966 ms** × 78 层 = **545.732 ms** |
| Logits + Other | 0.287 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 1 层 = **0.049 ms** |
| * Elementwise / Norm | 34.505 | 4.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 78 层 = **15.335 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 78 层 = **15.335 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 78 层 = **3.834 ms** |
| * GEMM | 24.962 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.1790 ms** × 78 层 = **13.959 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.0895 ms** × 78 层 = **6.979 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.0516 ms** × 78 层 = **4.024 ms** |
| * MoE Compute | 167.504 | 21.7% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **2.1475 ms** × 78 层 = **167.504 ms** |
| **总计** | **772.990** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:772.99 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `l20` (SOL), BS=1, TTFT=9955.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6048.274 | 60.8% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **77.5420 ms** × 78 层 = **6048.274 ms** |
| Logits + Other | 2.658 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **2.2031 ms** × 1 层 = **2.203 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.4551 ms** × 1 层 = **0.455 ms** |
| * Elementwise / Norm | 319.488 | 3.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.8204 ms** × 78 层 = **141.995 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.8204 ms** × 78 层 = **141.995 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.4551 ms** × 78 层 = **35.499 ms** |
| * GEMM | 431.491 | 4.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (fp8)  → 单次 **3.3695 ms** × 78 层 = **262.820 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (fp8)  → 单次 **1.6847 ms** × 78 层 = **131.410 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.4777 ms** × 78 层 = **37.262 ms** |
| * MoE Compute | 3153.836 | 31.7% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **40.4338 ms** × 78 层 = **3153.836 ms** |
| **总计** | **9955.747** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:9955.75 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `gb300` (SOL), BS=1, TTFT=614.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 462.140 | 75.3% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **5.9249 ms** × 78 层 = **462.140 ms** |
| Logits + Other | 0.287 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 1 层 = **0.049 ms** |
| * Elementwise / Norm | 34.505 | 5.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 78 层 = **15.335 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 78 层 = **15.335 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 78 层 = **3.834 ms** |
| * GEMM | 16.587 | 2.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.1074 ms** × 78 层 = **8.375 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.0537 ms** × 78 层 = **4.188 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.0516 ms** × 78 层 = **4.024 ms** |
| * MoE Compute | 100.502 | 16.4% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **1.2885 ms** × 78 层 = **100.502 ms** |
| **总计** | **614.021** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:614.02 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `mi355x` (SOL), BS=1, TTFT=695.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 487.938 | 70.2% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **6.2556 ms** × 78 层 = **487.938 ms** |
| Logits + Other | 0.287 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 1 层 = **0.049 ms** |
| * Elementwise / Norm | 34.505 | 5.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 78 层 = **15.335 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 78 层 = **15.335 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 78 层 = **3.834 ms** |
| * GEMM | 22.745 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.1600 ms** × 78 层 = **12.480 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.0800 ms** × 78 层 = **6.240 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.0516 ms** × 78 层 = **4.024 ms** |
| * MoE Compute | 149.765 | 21.5% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **1.9201 ms** × 78 层 = **149.765 ms** |
| **总计** | **695.240** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:695.24 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h200_sxm` (SOL), BS=1, TTFT=2385.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1461.615 | 61.3% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **18.7387 ms** × 78 层 = **1461.615 ms** |
| Logits + Other | 0.478 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.3966 ms** × 1 层 = **0.397 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0819 ms** × 1 层 = **0.082 ms** |
| * Elementwise / Norm | 57.508 | 2.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.3277 ms** × 78 层 = **25.559 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.3277 ms** × 78 层 = **25.559 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0819 ms** × 78 层 = **6.390 ms** |
| * GEMM | 103.208 | 4.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (fp8)  → 单次 **0.8143 ms** × 78 层 = **63.513 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (fp8)  → 单次 **0.4071 ms** × 78 层 = **31.756 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×256×6144 (float16)  → 单次 **0.1018 ms** × 78 层 = **7.939 ms** |
| * MoE Compute | 762.150 | 32.0% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **9.7712 ms** × 78 层 = **762.150 ms** |
| **总计** | **2384.960** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2384.96 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx4090_48gb` (SOL), BS=1, TTFT=7247.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4373.790 | 60.3% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **56.0742 ms** × 78 层 = **4373.790 ms** |
| Logits + Other | 2.278 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.8884 ms** × 1 层 = **1.888 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.3901 ms** × 1 层 = **0.390 ms** |
| * Elementwise / Norm | 273.847 | 3.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.5604 ms** × 78 层 = **121.710 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.5604 ms** × 78 层 = **121.710 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.3901 ms** × 78 层 = **30.427 ms** |
| * GEMM | 317.024 | 4.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (fp8)  → 单次 **2.4366 ms** × 78 层 = **190.057 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (fp8)  → 单次 **1.2183 ms** × 78 层 = **95.029 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.4095 ms** × 78 层 = **31.939 ms** |
| * MoE Compute | 2280.686 | 31.5% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **29.2396 ms** × 78 层 = **2280.686 ms** |
| **总计** | **7247.626** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:7247.63 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx5090` (SOL), BS=1, TTFT=4114.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2929.923 | 71.2% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **37.5631 ms** × 78 层 = **2929.923 ms** |
| Logits + Other | 1.276 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.0575 ms** × 1 层 = **1.057 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2185 ms** × 1 层 = **0.218 ms** |
| * Elementwise / Norm | 153.354 | 3.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.8738 ms** × 78 层 = **68.157 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.8738 ms** × 78 层 = **68.157 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2185 ms** × 78 层 = **17.039 ms** |
| * GEMM | 131.041 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.9598 ms** × 78 层 = **74.868 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.4799 ms** × 78 层 = **37.434 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×256×6144 (float16)  → 单次 **0.2402 ms** × 78 层 = **18.739 ms** |
| * MoE Compute | 898.411 | 21.8% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **11.5181 ms** × 78 层 = **898.411 ms** |
| **总计** | **4114.005** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4114.00 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `mi308x` (SOL), BS=1, TTFT=11389.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7120.874 | 62.5% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **91.2933 ms** × 78 层 = **7120.874 ms** |
| Logits + Other | 0.433 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.3591 ms** × 1 层 = **0.359 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0742 ms** × 1 层 = **0.074 ms** |
| * Elementwise / Norm | 52.083 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.2968 ms** × 78 层 = **23.148 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.2968 ms** × 78 层 = **23.148 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0742 ms** × 78 层 = **5.787 ms** |
| * GEMM | 502.821 | 4.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (fp8)  → 单次 **3.9670 ms** × 78 层 = **309.428 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (fp8)  → 单次 **1.9835 ms** × 78 层 = **154.714 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×256×6144 (float16)  → 单次 **0.4959 ms** × 78 层 = **38.679 ms** |
| * MoE Compute | 3713.137 | 32.6% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **47.6043 ms** × 78 层 = **3713.137 ms** |
| **总计** | **11389.348** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:11389.35 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `ascend_950pr` (SOL), BS=1, TTFT=4323.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3069.743 | 71.0% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **39.3557 ms** × 78 层 = **3069.743 ms** |
| Logits + Other | 1.435 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.1897 ms** × 1 层 = **1.190 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2458 ms** × 1 层 = **0.246 ms** |
| * Elementwise / Norm | 172.524 | 4.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.9830 ms** × 78 层 = **76.677 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.9830 ms** × 78 层 = **76.677 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2458 ms** × 78 层 = **19.169 ms** |
| * GEMM | 137.897 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (nvfp4)  → 单次 **1.0066 ms** × 78 层 = **78.517 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.5033 ms** × 78 层 = **39.259 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.2580 ms** × 78 层 = **20.121 ms** |
| * MoE Compute | 942.208 | 21.8% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **12.0796 ms** × 78 层 = **942.208 ms** |
| **总计** | **4323.808** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4323.81 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `vera_rubin` (SOL), BS=1, TTFT=180.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 132.869 | 73.4% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **1.7035 ms** × 78 层 = **132.869 ms** |
| Logits + Other | 0.104 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.0865 ms** × 1 层 = **0.087 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0179 ms** × 1 层 = **0.018 ms** |
| * Elementwise / Norm | 12.547 | 6.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.0715 ms** × 78 层 = **5.577 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.0715 ms** × 78 层 = **5.577 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0179 ms** × 78 层 = **1.394 ms** |
| * GEMM | 5.232 | 2.9% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.0322 ms** × 78 层 = **2.513 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.0188 ms** × 78 层 = **1.463 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.0161 ms** × 78 层 = **1.256 ms** |
| * MoE Compute | 30.151 | 16.7% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.3865 ms** × 78 层 = **30.151 ms** |
| **总计** | **180.904** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:180.90 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx_pro_5000` (SOL), BS=1, TTFT=6253.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4473.214 | 71.5% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **57.3489 ms** × 78 层 = **4473.214 ms** |
| Logits + Other | 1.709 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.4163 ms** × 1 层 = **1.416 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2926 ms** × 1 层 = **0.293 ms** |
| * Elementwise / Norm | 205.385 | 3.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.1703 ms** × 78 层 = **91.282 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.1703 ms** × 78 层 = **91.282 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2926 ms** × 78 层 = **22.821 ms** |
| * GEMM | 200.279 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (nvfp4)  → 单次 **1.4669 ms** × 78 层 = **114.415 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.7334 ms** × 78 层 = **57.208 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×256×6144 (float16)  → 单次 **0.3674 ms** × 78 层 = **28.656 ms** |
| * MoE Compute | 1372.981 | 22.0% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **17.6023 ms** × 78 层 = **1372.981 ms** |
| **总计** | **6253.568** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:6253.57 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx_pro_6000` (SOL), BS=1, TTFT=3498.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2455.794 | 70.2% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **31.4845 ms** × 78 层 = **2455.794 ms** |
| Logits + Other | 1.438 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.1919 ms** × 1 层 = **1.192 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2462 ms** × 1 层 = **0.246 ms** |
| * Elementwise / Norm | 172.848 | 4.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.9849 ms** × 78 层 = **76.821 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.9849 ms** × 78 层 = **76.821 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2462 ms** × 78 层 = **19.205 ms** |
| * GEMM | 114.380 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.8053 ms** × 78 层 = **62.814 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.4027 ms** × 78 层 = **31.407 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.2585 ms** × 78 层 = **20.159 ms** |
| * MoE Compute | 753.767 | 21.5% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **9.6637 ms** × 78 层 = **753.767 ms** |
| **总计** | **3498.227** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3498.23 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=1161.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 702.722 | 60.5% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **9.0093 ms** × 78 层 = **702.722 ms** |
| Logits + Other | 0.591 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.5803 ms** × 1 层 = **0.580 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.57): mem-op 24,576,000B  → 单次 **0.0105 ms** × 1 层 = **0.010 ms** |
| * Elementwise / Norm | 5.962 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.73): mem-op 98,304,000B  → 单次 **0.0330 ms** × 78 层 = **2.572 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.73): mem-op 98,304,000B  → 单次 **0.0330 ms** × 78 层 = **2.572 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.57): mem-op 24,576,000B  → 单次 **0.0105 ms** × 78 层 = **0.818 ms** |
| * GEMM | 53.881 | 4.6% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×6144 (fp8)  → 单次 **0.4251 ms** × 78 层 = **33.158 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×6144×2048 (fp8)  → 单次 **0.2125 ms** × 78 层 = **16.579 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×256×6144 (float16)  → 单次 **0.0531 ms** × 78 层 = **4.145 ms** |
| * MoE Compute | 397.892 | 34.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **5.1012 ms** × 78 层 = **397.892 ms** |
| **总计** | **1161.048** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1161.05 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h20` (EMPIRICAL), BS=1, TTFT=1161.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 702.722 | 60.5% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **9.0093 ms** × 78 层 = **702.722 ms** |
| Logits + Other | 0.591 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.5803 ms** × 1 层 = **0.580 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.57): mem-op 24,576,000B  → 单次 **0.0105 ms** × 1 层 = **0.010 ms** |
| * Elementwise / Norm | 5.962 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.73): mem-op 98,304,000B  → 单次 **0.0330 ms** × 78 层 = **2.572 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.73): mem-op 98,304,000B  → 单次 **0.0330 ms** × 78 层 = **2.572 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.57): mem-op 24,576,000B  → 单次 **0.0105 ms** × 78 层 = **0.818 ms** |
| * GEMM | 53.881 | 4.6% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×6144 (fp8)  → 单次 **0.4251 ms** × 78 层 = **33.158 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×6144×2048 (fp8)  → 单次 **0.2125 ms** × 78 层 = **16.579 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×256×6144 (float16)  → 单次 **0.0531 ms** × 78 层 = **4.145 ms** |
| * MoE Compute | 397.892 | 34.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **5.1012 ms** × 78 层 = **397.892 ms** |
| **总计** | **1161.048** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1161.05 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=411.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 105.160 | 25.5% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **1.3482 ms** × 78 层 = **105.160 ms** |
| Logits + Other | 0.722 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.7103 ms** × 1 层 = **0.710 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.6): mem-op 24,576,000B  → 单次 **0.0122 ms** × 1 层 = **0.012 ms** |
| * Elementwise / Norm | 7.139 | 1.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.74): mem-op 98,304,000B  → 单次 **0.0397 ms** × 78 层 = **3.095 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.74): mem-op 98,304,000B  → 单次 **0.0397 ms** × 78 层 = **3.095 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.6): mem-op 24,576,000B  → 单次 **0.0122 ms** × 78 层 = **0.949 ms** |
| * GEMM | 9.060 | 2.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×6144 (fp8)  → 单次 **0.0636 ms** × 78 层 = **4.962 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×6144×2048 (fp8)  → 单次 **0.0368 ms** × 78 层 = **2.871 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2000×256×6144 (float16)  → 单次 **0.0157 ms** × 78 层 = **1.227 ms** |
| * MoE Compute | 289.840 | 70.4% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **3.7159 ms** × 78 层 = **289.840 ms** |
| **总计** | **411.920** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:411.92 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `b300_sxm` (EMPIRICAL), BS=1, TTFT=104.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.332 | 28.9% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **0.3889 ms** × 78 层 = **30.332 ms** |
| Logits + Other | 0.304 | 0.3% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.45): mem-op 24,576,000B  → 单次 **0.0068 ms** × 1 层 = **0.007 ms** |
| * Elementwise / Norm | 3.398 | 3.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.67): mem-op 98,304,000B  → 单次 **0.0184 ms** × 78 层 = **1.432 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.67): mem-op 98,304,000B  → 单次 **0.0184 ms** × 78 层 = **1.432 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.45): mem-op 24,576,000B  → 单次 **0.0068 ms** × 78 层 = **0.534 ms** |
| * GEMM | 2.642 | 2.5% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×6144 (nvfp4)  → 单次 **0.0146 ms** × 78 层 = **1.138 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×6144×2048 (nvfp4)  → 单次 **0.0098 ms** × 78 层 = **0.764 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2000×256×6144 (float16)  → 单次 **0.0095 ms** × 78 层 = **0.740 ms** |
| * MoE Compute | 68.271 | 65.1% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.8753 ms** × 78 层 = **68.271 ms** |
| **总计** | **104.947** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:104.95 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=720.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 279.773 | 38.8% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **3.5868 ms** × 78 层 = **279.773 ms** |
| Logits + Other | 1.796 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.7704 ms** × 1 层 = **1.770 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.71): mem-op 24,576,000B  → 单次 **0.0259 ms** × 1 层 = **0.026 ms** |
| * Elementwise / Norm | 16.748 | 2.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 98,304,000B  → 单次 **0.0944 ms** × 78 层 = **7.365 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.77): mem-op 98,304,000B  → 单次 **0.0944 ms** × 78 层 = **7.365 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.71): mem-op 24,576,000B  → 单次 **0.0259 ms** × 78 层 = **2.017 ms** |
| * GEMM | 16.037 | 2.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×6144 (nvfp4)  → 单次 **0.1146 ms** × 78 层 = **8.939 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×6144×2048 (nvfp4)  → 单次 **0.0573 ms** × 78 层 = **4.469 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×256×6144 (float16)  → 单次 **0.0337 ms** × 78 层 = **2.629 ms** |
| * MoE Compute | 406.374 | 56.4% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **5.2099 ms** × 78 层 = **406.374 ms** |
| **总计** | **720.728** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:720.73 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `gb300` (EMPIRICAL), BS=1, TTFT=101.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.092 | 26.7% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **0.3473 ms** × 78 层 = **27.092 ms** |
| Logits + Other | 0.304 | 0.3% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.45): mem-op 24,576,000B  → 单次 **0.0068 ms** × 1 层 = **0.007 ms** |
| * Elementwise / Norm | 3.398 | 3.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.67): mem-op 98,304,000B  → 单次 **0.0184 ms** × 78 层 = **1.432 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.67): mem-op 98,304,000B  → 单次 **0.0184 ms** × 78 层 = **1.432 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.45): mem-op 24,576,000B  → 单次 **0.0068 ms** × 78 层 = **0.534 ms** |
| * GEMM | 2.502 | 2.5% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×6144 (nvfp4)  → 单次 **0.0134 ms** × 78 层 = **1.044 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2000×256×6144 (float16)  → 单次 **0.0095 ms** × 78 层 = **0.740 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×6144×2048 (nvfp4)  → 单次 **0.0092 ms** × 78 层 = **0.717 ms** |
| * MoE Compute | 68.271 | 67.2% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.8753 ms** × 78 层 = **68.271 ms** |
| **总计** | **101.566** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:101.57 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `gb200` (EMPIRICAL), BS=1, TTFT=105.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.719 | 29.1% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **0.3938 ms** × 78 层 = **30.719 ms** |
| Logits + Other | 0.304 | 0.3% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.45): mem-op 24,576,000B  → 单次 **0.0068 ms** × 1 层 = **0.007 ms** |
| * Elementwise / Norm | 3.398 | 3.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.67): mem-op 98,304,000B  → 单次 **0.0184 ms** × 78 层 = **1.432 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.67): mem-op 98,304,000B  → 单次 **0.0184 ms** × 78 层 = **1.432 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.45): mem-op 24,576,000B  → 单次 **0.0068 ms** × 78 层 = **0.534 ms** |
| * GEMM | 2.993 | 2.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×6144 (nvfp4)  → 单次 **0.0176 ms** × 78 层 = **1.371 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×6144×2048 (nvfp4)  → 单次 **0.0113 ms** × 78 层 = **0.881 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2000×256×6144 (float16)  → 单次 **0.0095 ms** × 78 层 = **0.740 ms** |
| * MoE Compute | 68.271 | 64.6% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.8753 ms** × 78 层 = **68.271 ms** |
| **总计** | **105.684** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:105.68 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=411.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 105.106 | 25.5% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **1.3475 ms** × 78 层 = **105.106 ms** |
| Logits + Other | 0.722 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.7103 ms** × 1 层 = **0.710 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.6): mem-op 24,576,000B  → 单次 **0.0122 ms** × 1 层 = **0.012 ms** |
| * Elementwise / Norm | 7.139 | 1.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.74): mem-op 98,304,000B  → 单次 **0.0397 ms** × 78 层 = **3.095 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.74): mem-op 98,304,000B  → 单次 **0.0397 ms** × 78 层 = **3.095 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.6): mem-op 24,576,000B  → 单次 **0.0122 ms** × 78 层 = **0.949 ms** |
| * GEMM | 9.056 | 2.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×6144 (fp8)  → 单次 **0.0636 ms** × 78 层 = **4.959 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×6144×2048 (fp8)  → 单次 **0.0368 ms** × 78 层 = **2.870 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2000×256×6144 (float16)  → 单次 **0.0157 ms** × 78 层 = **1.227 ms** |
| * MoE Compute | 289.840 | 70.4% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **3.7159 ms** × 78 层 = **289.840 ms** |
| **总计** | **411.864** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:411.86 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx5090` (EMPIRICAL), BS=1, TTFT=511.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 183.211 | 35.8% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **2.3489 ms** × 78 层 = **183.211 ms** |
| Logits + Other | 1.342 | 0.3% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.3219 ms** × 1 层 = **1.322 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.68): mem-op 24,576,000B  → 单次 **0.0201 ms** × 1 层 = **0.020 ms** |
| * Elementwise / Norm | 12.683 | 2.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 98,304,000B  → 单次 **0.0713 ms** × 78 层 = **5.559 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.77): mem-op 98,304,000B  → 单次 **0.0713 ms** × 78 层 = **5.559 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.68): mem-op 24,576,000B  → 单次 **0.0201 ms** × 78 层 = **1.565 ms** |
| * GEMM | 11.111 | 2.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×6144 (nvfp4)  → 单次 **0.0750 ms** × 78 层 = **5.849 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×6144×2048 (nvfp4)  → 单次 **0.0425 ms** × 78 层 = **3.315 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2000×256×6144 (float16)  → 单次 **0.0250 ms** × 78 层 = **1.947 ms** |
| * MoE Compute | 303.426 | 59.3% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **3.8901 ms** × 78 层 = **303.426 ms** |
| **总计** | **511.772** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:511.77 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `l20` (EMPIRICAL), BS=1, TTFT=1621.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 435.158 | 26.8% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **5.5790 ms** × 78 层 = **435.158 ms** |
| Logits + Other | 2.792 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.7539 ms** × 1 层 = **2.754 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 24,576,000B  → 单次 **0.0386 ms** × 1 层 = **0.039 ms** |
| * Elementwise / Norm | 25.662 | 1.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 98,304,000B  → 单次 **0.1452 ms** × 78 层 = **11.327 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 98,304,000B  → 单次 **0.1452 ms** × 78 层 = **11.327 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.74): mem-op 24,576,000B  → 单次 **0.0386 ms** × 78 层 = **3.007 ms** |
| * GEMM | 34.433 | 2.1% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×6144 (fp8)  → 单次 **0.2632 ms** × 78 层 = **20.533 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×6144×2048 (fp8)  → 单次 **0.1316 ms** × 78 层 = **10.266 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2000×256×6144 (float16)  → 单次 **0.0466 ms** × 78 层 = **3.634 ms** |
| * MoE Compute | 1123.799 | 69.3% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **14.4077 ms** × 78 层 = **1123.799 ms** |
| **总计** | **1621.845** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1621.84 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `vera_rubin` (EMPIRICAL), BS=1, TTFT=36.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.844 | 21.8% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **0.1006 ms** × 78 层 = **7.844 ms** |
| Logits + Other | 0.113 | 0.3% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.1082 ms** × 1 层 = **0.108 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.25): mem-op 24,576,000B  → 单次 **0.0044 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 1.682 | 4.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.52): mem-op 98,304,000B  → 单次 **0.0086 ms** × 78 层 = **0.670 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.52): mem-op 98,304,000B  → 单次 **0.0086 ms** × 78 层 = **0.670 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.25): mem-op 24,576,000B  → 单次 **0.0044 ms** × 78 层 = **0.343 ms** |
| * GEMM | 1.592 | 4.4% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×6144 (nvfp4)  → 单次 **0.0075 ms** × 78 层 = **0.586 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2000×256×6144 (float16)  → 单次 **0.0066 ms** × 78 层 = **0.517 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×6144×2048 (nvfp4)  → 单次 **0.0063 ms** × 78 层 = **0.488 ms** |
| * MoE Compute | 24.826 | 68.9% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.3183 ms** × 78 层 = **24.826 ms** |
| **总计** | **36.057** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:36.06 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `b200_sxm` (EMPIRICAL), BS=1, TTFT=109.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 34.132 | 31.2% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **0.4376 ms** × 78 层 = **34.132 ms** |
| Logits + Other | 0.304 | 0.3% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.45): mem-op 24,576,000B  → 单次 **0.0068 ms** × 1 层 = **0.007 ms** |
| * Elementwise / Norm | 3.398 | 3.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.67): mem-op 98,304,000B  → 单次 **0.0184 ms** × 78 层 = **1.432 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.67): mem-op 98,304,000B  → 单次 **0.0184 ms** × 78 层 = **1.432 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.45): mem-op 24,576,000B  → 单次 **0.0068 ms** × 78 层 = **0.534 ms** |
| * GEMM | 3.156 | 2.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×6144 (nvfp4)  → 单次 **0.0190 ms** × 78 层 = **1.481 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×6144×2048 (nvfp4)  → 单次 **0.0120 ms** × 78 层 = **0.935 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2000×256×6144 (float16)  → 单次 **0.0095 ms** × 78 层 = **0.740 ms** |
| * MoE Compute | 68.271 | 62.5% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.8753 ms** × 78 层 = **68.271 ms** |
| **总计** | **109.261** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:109.26 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `mi355x` (EMPIRICAL), BS=1, TTFT=105.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.518 | 28.9% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **0.3913 ms** × 78 层 = **30.518 ms** |
| Logits + Other | 0.304 | 0.3% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.45): mem-op 24,576,000B  → 单次 **0.0068 ms** × 1 层 = **0.007 ms** |
| * Elementwise / Norm | 3.398 | 3.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.67): mem-op 98,304,000B  → 单次 **0.0184 ms** × 78 层 = **1.432 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.67): mem-op 98,304,000B  → 单次 **0.0184 ms** × 78 层 = **1.432 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.45): mem-op 24,576,000B  → 单次 **0.0068 ms** × 78 层 = **0.534 ms** |
| * GEMM | 2.983 | 2.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×6144 (nvfp4)  → 单次 **0.0175 ms** × 78 层 = **1.365 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×6144×2048 (nvfp4)  → 单次 **0.0113 ms** × 78 层 = **0.878 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2000×256×6144 (float16)  → 单次 **0.0095 ms** × 78 层 = **0.740 ms** |
| * MoE Compute | 68.271 | 64.7% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.8753 ms** × 78 层 = **68.271 ms** |
| **总计** | **105.473** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:105.47 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=1327.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 314.683 | 23.7% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **4.0344 ms** × 78 层 = **314.683 ms** |
| Logits + Other | 2.394 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.3605 ms** × 1 层 = **2.360 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.73): mem-op 24,576,000B  → 单次 **0.0335 ms** × 1 层 = **0.033 ms** |
| * Elementwise / Norm | 22.096 | 1.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 98,304,000B  → 单次 **0.1249 ms** × 78 层 = **9.743 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 98,304,000B  → 单次 **0.1249 ms** × 78 层 = **9.743 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.73): mem-op 24,576,000B  → 单次 **0.0335 ms** × 78 层 = **2.611 ms** |
| * GEMM | 25.443 | 1.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×6144 (fp8)  → 单次 **0.1904 ms** × 78 层 = **14.848 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×6144×2048 (fp8)  → 单次 **0.0952 ms** × 78 层 = **7.424 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2000×256×6144 (float16)  → 单次 **0.0406 ms** × 78 层 = **3.170 ms** |
| * MoE Compute | 963.256 | 72.5% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **12.3494 ms** × 78 层 = **963.256 ms** |
| **总计** | **1327.873** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1327.87 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=560.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 191.994 | 34.2% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **2.4615 ms** × 78 层 = **191.994 ms** |
| Logits + Other | 1.509 | 0.3% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.4871 ms** × 1 层 = **1.487 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.69): mem-op 24,576,000B  → 单次 **0.0222 ms** × 1 层 = **0.022 ms** |
| * Elementwise / Norm | 14.180 | 2.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 98,304,000B  → 单次 **0.0798 ms** × 78 层 = **6.224 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.77): mem-op 98,304,000B  → 单次 **0.0798 ms** × 78 层 = **6.224 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.69): mem-op 24,576,000B  → 单次 **0.0222 ms** × 78 层 = **1.732 ms** |
| * GEMM | 11.733 | 2.1% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×6144 (nvfp4)  → 单次 **0.0786 ms** × 78 层 = **6.134 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×6144×2048 (nvfp4)  → 单次 **0.0443 ms** × 78 层 = **3.457 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2000×256×6144 (float16)  → 单次 **0.0275 ms** × 78 层 = **2.142 ms** |
| * MoE Compute | 341.354 | 60.9% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **4.3763 ms** × 78 层 = **341.354 ms** |
| **总计** | **560.771** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:560.77 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx4090` (EMPIRICAL), BS=1, TTFT=1327.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 314.683 | 23.7% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **4.0344 ms** × 78 层 = **314.683 ms** |
| Logits + Other | 2.394 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.3605 ms** × 1 层 = **2.360 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.73): mem-op 24,576,000B  → 单次 **0.0335 ms** × 1 层 = **0.033 ms** |
| * Elementwise / Norm | 22.096 | 1.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 98,304,000B  → 单次 **0.1249 ms** × 78 层 = **9.743 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 98,304,000B  → 单次 **0.1249 ms** × 78 层 = **9.743 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.73): mem-op 24,576,000B  → 单次 **0.0335 ms** × 78 层 = **2.611 ms** |
| * GEMM | 25.443 | 1.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×6144 (fp8)  → 单次 **0.1904 ms** × 78 层 = **14.848 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×6144×2048 (fp8)  → 单次 **0.0952 ms** × 78 层 = **7.424 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2000×256×6144 (float16)  → 单次 **0.0406 ms** × 78 层 = **3.170 ms** |
| * MoE Compute | 963.256 | 72.5% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **12.3494 ms** × 78 层 = **963.256 ms** |
| **总计** | **1327.873** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1327.87 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h200_sxm` (EMPIRICAL), BS=1, TTFT=322.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 105.160 | 32.7% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **1.3482 ms** × 78 层 = **105.160 ms** |
| Logits + Other | 0.505 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.4957 ms** × 1 层 = **0.496 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.54): mem-op 24,576,000B  → 单次 **0.0094 ms** × 1 层 = **0.009 ms** |
| * Elementwise / Norm | 5.195 | 1.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.72): mem-op 98,304,000B  → 单次 **0.0286 ms** × 78 层 = **2.231 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.72): mem-op 98,304,000B  → 单次 **0.0286 ms** × 78 层 = **2.231 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.54): mem-op 24,576,000B  → 单次 **0.0094 ms** × 78 层 = **0.733 ms** |
| * GEMM | 8.843 | 2.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×6144 (fp8)  → 单次 **0.0636 ms** × 78 层 = **4.962 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×6144×2048 (fp8)  → 单次 **0.0368 ms** × 78 层 = **2.871 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×256×6144 (float16)  → 单次 **0.0130 ms** × 78 层 = **1.010 ms** |
| * MoE Compute | 202.284 | 62.8% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **2.5934 ms** × 78 层 = **202.284 ms** |
| **总计** | **321.986** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:321.99 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `mi308x` (EMPIRICAL), BS=1, TTFT=847.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 512.329 | 60.5% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **6.5683 ms** × 78 层 = **512.329 ms** |
| Logits + Other | 0.458 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.4489 ms** × 1 层 = **0.449 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.53): mem-op 24,576,000B  → 单次 **0.0088 ms** × 1 层 = **0.009 ms** |
| * Elementwise / Norm | 4.771 | 0.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.71): mem-op 98,304,000B  → 单次 **0.0262 ms** × 78 层 = **2.042 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.71): mem-op 98,304,000B  → 单次 **0.0262 ms** × 78 层 = **2.042 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.53): mem-op 24,576,000B  → 单次 **0.0088 ms** × 78 层 = **0.686 ms** |
| * GEMM | 39.673 | 4.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×6144 (fp8)  → 单次 **0.3099 ms** × 78 层 = **24.174 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×6144×2048 (fp8)  → 单次 **0.1550 ms** × 78 层 = **12.087 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×256×6144 (float16)  → 单次 **0.0437 ms** × 78 层 = **3.412 ms** |
| * MoE Compute | 290.089 | 34.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **3.7191 ms** × 78 层 = **290.089 ms** |
| **总计** | **847.319** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:847.32 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=521.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 153.596 | 29.5% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **1.9692 ms** × 78 层 = **153.596 ms** |
| Logits + Other | 1.512 | 0.3% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.4899 ms** × 1 层 = **1.490 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.69): mem-op 24,576,000B  → 单次 **0.0222 ms** × 1 层 = **0.022 ms** |
| * Elementwise / Norm | 14.206 | 2.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 98,304,000B  → 单次 **0.0799 ms** × 78 层 = **6.236 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.77): mem-op 98,304,000B  → 单次 **0.0799 ms** × 78 层 = **6.236 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.69): mem-op 24,576,000B  → 单次 **0.0222 ms** × 78 层 = **1.734 ms** |
| * GEMM | 9.896 | 1.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×6144 (nvfp4)  → 单次 **0.0629 ms** × 78 层 = **4.907 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×6144×2048 (nvfp4)  → 单次 **0.0365 ms** × 78 层 = **2.844 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2000×256×6144 (float16)  → 单次 **0.0275 ms** × 78 层 = **2.145 ms** |
| * MoE Compute | 341.995 | 65.6% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **4.3846 ms** × 78 层 = **341.995 ms** |
| **总计** | **521.205** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:521.20 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h20` (EMPIRICAL), BS=1, TTFT=11214.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7556.634 | 67.4% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **96.8799 ms** × 78 层 = **7556.634 ms** |
| Logits + Other | 0.643 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.5803 ms** × 1 层 = **0.580 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 196,608,000B  → 单次 **0.0629 ms** × 1 层 = **0.063 ms** |
| * Elementwise / Norm | 42.781 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2428 ms** × 78 层 = **18.936 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2428 ms** × 78 层 = **18.936 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 196,608,000B  → 单次 **0.0629 ms** × 78 层 = **4.909 ms** |
| * GEMM | 431.050 | 3.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×6144 (fp8)  → 单次 **3.4008 ms** × 78 层 = **265.261 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×6144×2048 (fp8)  → 单次 **1.7004 ms** × 78 层 = **132.631 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×256×6144 (float16)  → 单次 **0.4251 ms** × 78 层 = **33.158 ms** |
| * MoE Compute | 3183.137 | 28.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **40.8094 ms** × 78 层 = **3183.137 ms** |
| **总计** | **11214.244** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:11214.24 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `b300_sxm` (EMPIRICAL), BS=1, TTFT=487.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 369.929 | 75.9% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **4.7427 ms** × 78 层 = **369.929 ms** |
| Logits + Other | 0.331 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.73): mem-op 196,608,000B  → 单次 **0.0337 ms** × 1 层 = **0.034 ms** |
| * Elementwise / Norm | 22.267 | 4.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 78 层 = **9.819 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 78 层 = **9.819 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.73): mem-op 196,608,000B  → 单次 **0.0337 ms** × 78 层 = **2.630 ms** |
| * GEMM | 12.288 | 2.5% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×6144 (nvfp4)  → 单次 **0.0767 ms** × 78 层 = **5.982 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×6144×2048 (nvfp4)  → 单次 **0.0433 ms** × 78 层 = **3.381 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×256×6144 (float16)  → 单次 **0.0375 ms** × 78 层 = **2.924 ms** |
| * MoE Compute | 82.423 | 16.9% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **1.0567 ms** × 78 层 = **82.423 ms** |
| **总计** | **487.238** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:487.24 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=1725.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1130.821 | 65.5% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **14.4977 ms** × 78 层 = **1130.821 ms** |
| Logits + Other | 0.787 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.7103 ms** × 1 层 = **0.710 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 196,608,000B  → 单次 **0.0764 ms** × 1 层 = **0.076 ms** |
| * Elementwise / Norm | 52.202 | 3.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2964 ms** × 78 层 = **23.123 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2964 ms** × 78 层 = **23.123 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 196,608,000B  → 单次 **0.0764 ms** × 78 层 = **5.956 ms** |
| * GEMM | 65.595 | 3.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×6144 (fp8)  → 单次 **0.5089 ms** × 78 层 = **39.695 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×6144×2048 (fp8)  → 单次 **0.2545 ms** × 78 层 = **19.848 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×256×6144 (float16)  → 单次 **0.0776 ms** × 78 层 = **6.052 ms** |
| * MoE Compute | 476.344 | 27.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **6.1070 ms** × 78 层 = **476.344 ms** |
| **总计** | **1725.748** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1725.75 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=11214.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7556.634 | 67.4% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **96.8799 ms** × 78 层 = **7556.634 ms** |
| Logits + Other | 0.643 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.5803 ms** × 1 层 = **0.580 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 196,608,000B  → 单次 **0.0629 ms** × 1 层 = **0.063 ms** |
| * Elementwise / Norm | 42.781 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2428 ms** × 78 层 = **18.936 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2428 ms** × 78 层 = **18.936 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 196,608,000B  → 单次 **0.0629 ms** × 78 层 = **4.909 ms** |
| * GEMM | 431.050 | 3.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×6144 (fp8)  → 单次 **3.4008 ms** × 78 层 = **265.261 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×6144×2048 (fp8)  → 单次 **1.7004 ms** × 78 层 = **132.631 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×256×6144 (float16)  → 单次 **0.4251 ms** × 78 层 = **33.158 ms** |
| * MoE Compute | 3183.137 | 28.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **40.8094 ms** × 78 层 = **3183.137 ms** |
| **总计** | **11214.244** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:11214.24 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `gb300` (EMPIRICAL), BS=1, TTFT=447.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 331.278 | 74.0% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **4.2472 ms** × 78 层 = **331.278 ms** |
| Logits + Other | 0.331 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.73): mem-op 196,608,000B  → 单次 **0.0337 ms** × 1 层 = **0.034 ms** |
| * Elementwise / Norm | 22.267 | 5.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 78 层 = **9.819 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 78 层 = **9.819 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.73): mem-op 196,608,000B  → 单次 **0.0337 ms** × 78 层 = **2.630 ms** |
| * GEMM | 11.166 | 2.5% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×6144 (nvfp4)  → 单次 **0.0671 ms** × 78 层 = **5.234 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×6144×2048 (nvfp4)  → 单次 **0.0386 ms** × 78 层 = **3.007 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×256×6144 (float16)  → 单次 **0.0375 ms** × 78 层 = **2.924 ms** |
| * MoE Compute | 82.423 | 18.4% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **1.0567 ms** × 78 层 = **82.423 ms** |
| **总计** | **447.466** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:447.47 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `l20` (EMPIRICAL), BS=1, TTFT=7123.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4679.422 | 65.7% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **59.9926 ms** × 78 层 = **4679.422 ms** |
| Logits + Other | 3.041 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.7539 ms** × 1 层 = **2.754 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2874 ms** × 1 层 = **0.287 ms** |
| * Elementwise / Norm | 200.382 | 2.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **1.1408 ms** × 78 层 = **88.981 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **1.1408 ms** × 78 层 = **88.981 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2874 ms** × 78 层 = **22.421 ms** |
| * GEMM | 269.860 | 3.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×6144 (fp8)  → 单次 **2.1059 ms** × 78 层 = **164.262 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×6144×2048 (fp8)  → 单次 **1.0530 ms** × 78 层 = **82.131 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×256×6144 (float16)  → 单次 **0.3008 ms** × 78 层 = **23.466 ms** |
| * MoE Compute | 1971.147 | 27.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **25.2711 ms** × 78 层 = **1971.147 ms** |
| **总计** | **7123.852** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:7123.85 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `b200_sxm` (EMPIRICAL), BS=1, TTFT=543.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 400.330 | 73.6% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **5.1324 ms** × 78 层 = **400.330 ms** |
| Logits + Other | 0.331 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.73): mem-op 196,608,000B  → 单次 **0.0337 ms** × 1 层 = **0.034 ms** |
| * Elementwise / Norm | 22.267 | 4.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 78 层 = **9.819 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 78 层 = **9.819 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.73): mem-op 196,608,000B  → 单次 **0.0337 ms** × 78 层 = **2.630 ms** |
| * GEMM | 16.011 | 2.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×6144 (nvfp4)  → 单次 **0.1118 ms** × 78 层 = **8.724 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×6144×2048 (nvfp4)  → 单次 **0.0559 ms** × 78 层 = **4.362 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×256×6144 (float16)  → 单次 **0.0375 ms** × 78 层 = **2.924 ms** |
| * MoE Compute | 104.690 | 19.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **1.3422 ms** × 78 层 = **104.690 ms** |
| **总计** | **543.629** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:543.63 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `gb200` (EMPIRICAL), BS=1, TTFT=491.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 360.297 | 73.3% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **4.6192 ms** × 78 层 = **360.297 ms** |
| Logits + Other | 0.331 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.73): mem-op 196,608,000B  → 单次 **0.0337 ms** × 1 层 = **0.034 ms** |
| * Elementwise / Norm | 22.267 | 4.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 78 层 = **9.819 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 78 层 = **9.819 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.73): mem-op 196,608,000B  → 单次 **0.0337 ms** × 78 层 = **2.630 ms** |
| * GEMM | 14.702 | 3.0% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×6144 (nvfp4)  → 单次 **0.1007 ms** × 78 层 = **7.852 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×6144×2048 (nvfp4)  → 单次 **0.0503 ms** × 78 层 = **3.926 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×256×6144 (float16)  → 单次 **0.0375 ms** × 78 层 = **2.924 ms** |
| * MoE Compute | 94.221 | 19.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **1.2080 ms** × 78 层 = **94.221 ms** |
| **总计** | **491.818** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:491.82 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h200_sxm` (EMPIRICAL), BS=1, TTFT=1708.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1130.821 | 66.2% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **14.4977 ms** × 78 层 = **1130.821 ms** |
| Logits + Other | 0.550 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.4957 ms** × 1 层 = **0.496 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 196,608,000B  → 单次 **0.0542 ms** × 1 层 = **0.054 ms** |
| * Elementwise / Norm | 36.644 | 2.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2078 ms** × 78 层 = **16.208 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2078 ms** × 78 层 = **16.208 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 196,608,000B  → 单次 **0.0542 ms** × 78 层 = **4.228 ms** |
| * GEMM | 64.505 | 3.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×6144 (fp8)  → 单次 **0.5089 ms** × 78 层 = **39.695 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×6144×2048 (fp8)  → 单次 **0.2545 ms** × 78 层 = **19.848 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×256×6144 (float16)  → 单次 **0.0636 ms** × 78 层 = **4.962 ms** |
| * MoE Compute | 476.344 | 27.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **6.1070 ms** × 78 层 = **476.344 ms** |
| **总计** | **1708.864** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1708.86 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=3037.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2251.854 | 74.1% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **28.8699 ms** × 78 层 = **2251.854 ms** |
| Logits + Other | 1.644 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.4871 ms** × 1 层 = **1.487 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1566 ms** × 1 层 = **0.157 ms** |
| * Elementwise / Norm | 108.529 | 3.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.6174 ms** × 78 层 = **48.157 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.6174 ms** × 78 层 = **48.157 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1566 ms** × 78 层 = **12.215 ms** |
| * GEMM | 86.282 | 2.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×6144 (nvfp4)  → 单次 **0.6291 ms** × 78 层 = **49.073 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×6144×2048 (nvfp4)  → 单次 **0.3146 ms** × 78 层 = **24.537 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×256×6144 (float16)  → 单次 **0.1625 ms** × 78 层 = **12.672 ms** |
| * MoE Compute | 588.880 | 19.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **7.5497 ms** × 78 层 = **588.880 ms** |
| **总计** | **3037.189** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3037.19 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=1724.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1130.249 | 65.5% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **14.4904 ms** × 78 层 = **1130.249 ms** |
| Logits + Other | 0.787 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.7103 ms** × 1 层 = **0.710 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 196,608,000B  → 单次 **0.0764 ms** × 1 层 = **0.076 ms** |
| * Elementwise / Norm | 52.202 | 3.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2964 ms** × 78 层 = **23.123 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2964 ms** × 78 层 = **23.123 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 196,608,000B  → 单次 **0.0764 ms** × 78 层 = **5.956 ms** |
| * GEMM | 65.565 | 3.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×6144 (fp8)  → 单次 **0.5087 ms** × 78 层 = **39.675 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×6144×2048 (fp8)  → 单次 **0.2543 ms** × 78 层 = **19.838 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×256×6144 (float16)  → 单次 **0.0776 ms** × 78 层 = **6.052 ms** |
| * MoE Compute | 476.103 | 27.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **6.1039 ms** × 78 层 = **476.103 ms** |
| **总计** | **1724.906** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1724.91 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx5090` (EMPIRICAL), BS=1, TTFT=2890.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2149.122 | 74.4% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **27.5528 ms** × 78 层 = **2149.122 ms** |
| Logits + Other | 1.461 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.3219 ms** × 1 层 = **1.322 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1395 ms** × 1 层 = **0.140 ms** |
| * Elementwise / Norm | 96.548 | 3.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.5491 ms** × 78 层 = **42.832 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.5491 ms** × 78 层 = **42.832 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1395 ms** × 78 层 = **10.884 ms** |
| * GEMM | 81.900 | 2.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×6144 (nvfp4)  → 单次 **0.5999 ms** × 78 层 = **46.792 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×6144×2048 (nvfp4)  → 单次 **0.3000 ms** × 78 层 = **23.396 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×256×6144 (float16)  → 单次 **0.1502 ms** × 78 层 = **11.712 ms** |
| * MoE Compute | 561.507 | 19.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **7.1988 ms** × 78 层 = **561.507 ms** |
| **总计** | **2890.539** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2890.54 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=2454.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1801.483 | 73.4% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **23.0959 ms** × 78 层 = **1801.483 ms** |
| Logits + Other | 1.647 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.4899 ms** × 1 层 = **1.490 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1569 ms** × 1 层 = **0.157 ms** |
| * Elementwise / Norm | 108.732 | 4.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.6186 ms** × 78 层 = **48.247 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.6186 ms** × 78 层 = **48.247 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1569 ms** × 78 层 = **12.237 ms** |
| * GEMM | 71.584 | 2.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×6144 (nvfp4)  → 单次 **0.5033 ms** × 78 层 = **39.259 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×6144×2048 (nvfp4)  → 单次 **0.2517 ms** × 78 层 = **19.629 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×256×6144 (float16)  → 单次 **0.1628 ms** × 78 层 = **12.695 ms** |
| * MoE Compute | 471.104 | 19.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **6.0398 ms** × 78 层 = **471.104 ms** |
| **总计** | **2454.549** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2454.55 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `mi355x` (EMPIRICAL), BS=1, TTFT=488.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 357.934 | 73.2% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **4.5889 ms** × 78 层 = **357.934 ms** |
| Logits + Other | 0.331 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.73): mem-op 196,608,000B  → 单次 **0.0337 ms** × 1 层 = **0.034 ms** |
| * Elementwise / Norm | 22.267 | 4.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 78 层 = **9.819 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 78 层 = **9.819 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.73): mem-op 196,608,000B  → 单次 **0.0337 ms** × 78 层 = **2.630 ms** |
| * GEMM | 14.625 | 3.0% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×6144 (nvfp4)  → 单次 **0.1000 ms** × 78 层 = **7.800 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×6144×2048 (nvfp4)  → 单次 **0.0500 ms** × 78 层 = **3.900 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×256×6144 (float16)  → 单次 **0.0375 ms** × 78 层 = **2.924 ms** |
| * MoE Compute | 93.603 | 19.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **1.2000 ms** × 78 层 = **93.603 ms** |
| **总计** | **488.761** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:488.76 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=4395.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3281.390 | 74.6% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **42.0691 ms** × 78 层 = **3281.390 ms** |
| Logits + Other | 1.956 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.7704 ms** × 1 层 = **1.770 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.1859 ms** × 1 层 = **0.186 ms** |
| * Elementwise / Norm | 129.068 | 2.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.7344 ms** × 78 层 = **57.285 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.7344 ms** × 78 层 = **57.285 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.1859 ms** × 78 层 = **14.497 ms** |
| * GEMM | 125.174 | 2.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×6144 (nvfp4)  → 单次 **0.9168 ms** × 78 层 = **71.509 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×6144×2048 (nvfp4)  → 单次 **0.4584 ms** × 78 层 = **35.755 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×256×6144 (float16)  → 单次 **0.2296 ms** × 78 层 = **17.910 ms** |
| * MoE Compute | 858.113 | 19.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **11.0015 ms** × 78 层 = **858.113 ms** |
| **总计** | **4395.701** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4395.70 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `mi308x` (EMPIRICAL), BS=1, TTFT=8178.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5509.270 | 67.4% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **70.6317 ms** × 78 层 = **5509.270 ms** |
| Logits + Other | 0.498 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.4489 ms** × 1 层 = **0.449 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 196,608,000B  → 单次 **0.0494 ms** × 1 层 = **0.049 ms** |
| * Elementwise / Norm | 33.254 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.1885 ms** × 78 层 = **14.701 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.1885 ms** × 78 层 = **14.701 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.75): mem-op 196,608,000B  → 单次 **0.0494 ms** × 78 层 = **3.851 ms** |
| * GEMM | 314.263 | 3.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×6144 (fp8)  → 单次 **2.4794 ms** × 78 层 = **193.393 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×6144×2048 (fp8)  → 单次 **1.2397 ms** × 78 层 = **96.696 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×256×6144 (float16)  → 单次 **0.3099 ms** × 78 层 = **24.174 ms** |
| * MoE Compute | 2320.710 | 28.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **29.7527 ms** × 78 层 = **2320.710 ms** |
| **总计** | **8177.995** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:8178.00 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx4090` (EMPIRICAL), BS=1, TTFT=5182.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3383.909 | 65.3% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **43.3834 ms** × 78 层 = **3383.909 ms** |
| Logits + Other | 2.607 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.3605 ms** × 1 层 = **2.360 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2468 ms** × 1 层 = **0.247 ms** |
| * Elementwise / Norm | 171.856 | 3.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.9782 ms** × 78 层 = **76.303 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.9782 ms** × 78 层 = **76.303 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2468 ms** × 78 层 = **19.251 ms** |
| * GEMM | 198.292 | 3.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×6144 (fp8)  → 单次 **1.5229 ms** × 78 层 = **118.786 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×6144×2048 (fp8)  → 单次 **0.7614 ms** × 78 层 = **59.393 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×256×6144 (float16)  → 单次 **0.2579 ms** × 78 层 = **20.114 ms** |
| * MoE Compute | 1425.429 | 27.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **18.2747 ms** × 78 层 = **1425.429 ms** |
| **总计** | **5182.093** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5182.09 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=5182.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3383.909 | 65.3% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **43.3834 ms** × 78 层 = **3383.909 ms** |
| Logits + Other | 2.607 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.3605 ms** × 1 层 = **2.360 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2468 ms** × 1 层 = **0.247 ms** |
| * Elementwise / Norm | 171.856 | 3.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.9782 ms** × 78 层 = **76.303 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.9782 ms** × 78 层 = **76.303 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2468 ms** × 78 层 = **19.251 ms** |
| * GEMM | 198.292 | 3.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×6144 (fp8)  → 单次 **1.5229 ms** × 78 层 = **118.786 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×6144×2048 (fp8)  → 单次 **0.7614 ms** × 78 层 = **59.393 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×256×6144 (float16)  → 单次 **0.2579 ms** × 78 层 = **20.114 ms** |
| * MoE Compute | 1425.429 | 27.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **18.2747 ms** × 78 层 = **1425.429 ms** |
| **总计** | **5182.093** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5182.09 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `vera_rubin` (EMPIRICAL), BS=1, TTFT=138.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 95.480 | 68.9% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **1.2241 ms** × 78 层 = **95.480 ms** |
| Logits + Other | 0.122 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.1082 ms** × 1 层 = **0.108 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.63): mem-op 196,608,000B  → 单次 **0.0142 ms** × 1 层 = **0.014 ms** |
| * Elementwise / Norm | 8.544 | 6.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.75): mem-op 786,432,000B  → 单次 **0.0477 ms** × 78 层 = **3.719 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.75): mem-op 786,432,000B  → 单次 **0.0477 ms** × 78 层 = **3.719 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.63): mem-op 196,608,000B  → 单次 **0.0142 ms** × 78 层 = **1.105 ms** |
| * GEMM | 4.447 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×6144 (nvfp4)  → 单次 **0.0251 ms** × 78 层 = **1.960 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16000×256×6144 (float16)  → 单次 **0.0168 ms** × 78 层 = **1.312 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×6144×2048 (nvfp4)  → 单次 **0.0151 ms** × 78 层 = **1.175 ms** |
| * MoE Compute | 29.972 | 21.6% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=16000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.3843 ms** × 78 层 = **29.972 ms** |
| **总计** | **138.565** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:138.57 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h20` (EMPIRICAL), BS=1, TTFT=26848.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19534.291 | 72.8% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **250.4396 ms** × 78 层 = **19534.291 ms** |
| Logits + Other | 0.703 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.5803 ms** × 1 层 = **0.580 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1229 ms** × 1 层 = **0.123 ms** |
| * Elementwise / Norm | 84.860 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.4825 ms** × 78 层 = **37.637 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.4825 ms** × 78 层 = **37.637 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1229 ms** × 78 层 = **9.585 ms** |
| * GEMM | 862.100 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (fp8)  → 单次 **6.8016 ms** × 78 层 = **530.523 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (fp8)  → 单次 **3.4008 ms** × 78 层 = **265.261 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.8502 ms** × 78 层 = **66.315 ms** |
| * MoE Compute | 6366.273 | 23.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **81.6189 ms** × 78 层 = **6366.273 ms** |
| **总计** | **26848.227** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:26848.23 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `b200_sxm` (EMPIRICAL), BS=1, TTFT=1376.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1091.464 | 79.3% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **13.9931 ms** × 78 层 = **1091.464 ms** |
| Logits + Other | 0.362 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 1 层 = **0.064 ms** |
| * Elementwise / Norm | 43.833 | 3.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 78 层 = **19.403 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 78 层 = **19.403 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 78 层 = **5.026 ms** |
| * GEMM | 31.203 | 2.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.2237 ms** × 78 层 = **17.448 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.1118 ms** × 78 层 = **8.724 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.0645 ms** × 78 层 = **5.030 ms** |
| * MoE Compute | 209.380 | 15.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **2.6844 ms** × 78 层 = **209.380 ms** |
| **总计** | **1376.241** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1376.24 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=26848.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19534.291 | 72.8% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **250.4396 ms** × 78 层 = **19534.291 ms** |
| Logits + Other | 0.703 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.5803 ms** × 1 层 = **0.580 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1229 ms** × 1 层 = **0.123 ms** |
| * Elementwise / Norm | 84.860 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.4825 ms** × 78 层 = **37.637 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.4825 ms** × 78 层 = **37.637 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1229 ms** × 78 层 = **9.585 ms** |
| * GEMM | 862.100 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (fp8)  → 单次 **6.8016 ms** × 78 层 = **530.523 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (fp8)  → 单次 **3.4008 ms** × 78 层 = **265.261 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.8502 ms** × 78 层 = **66.315 ms** |
| * MoE Compute | 6366.273 | 23.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **81.6189 ms** × 78 层 = **6366.273 ms** |
| **总计** | **26848.227** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:26848.23 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=4109.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2921.753 | 71.1% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **37.4584 ms** × 78 层 = **2921.753 ms** |
| Logits + Other | 0.860 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.7103 ms** × 1 层 = **0.710 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1497 ms** × 1 层 = **0.150 ms** |
| * Elementwise / Norm | 103.701 | 2.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5899 ms** × 78 层 = **46.011 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5899 ms** × 78 层 = **46.011 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1497 ms** × 78 层 = **11.678 ms** |
| * GEMM | 131.039 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (fp8)  → 单次 **1.0173 ms** × 78 层 = **79.351 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (fp8)  → 单次 **0.5087 ms** × 78 层 = **39.675 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.1540 ms** × 78 层 = **12.013 ms** |
| * MoE Compute | 952.207 | 23.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **12.2078 ms** × 78 层 = **952.207 ms** |
| **总计** | **4109.560** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4109.56 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `gb200` (EMPIRICAL), BS=1, TTFT=1243.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 982.318 | 79.0% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **12.5938 ms** × 78 层 = **982.318 ms** |
| Logits + Other | 0.362 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 1 层 = **0.064 ms** |
| * Elementwise / Norm | 43.833 | 3.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 78 层 = **19.403 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 78 层 = **19.403 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 78 层 = **5.026 ms** |
| * GEMM | 28.586 | 2.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.2013 ms** × 78 层 = **15.703 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.1007 ms** × 78 层 = **7.852 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.0645 ms** × 78 层 = **5.030 ms** |
| * MoE Compute | 188.442 | 15.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **2.4159 ms** × 78 层 = **188.442 ms** |
| **总计** | **1243.540** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1243.54 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=4111.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2923.231 | 71.1% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **37.4773 ms** × 78 层 = **2923.231 ms** |
| Logits + Other | 0.860 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.7103 ms** × 1 层 = **0.710 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1497 ms** × 1 层 = **0.150 ms** |
| * Elementwise / Norm | 103.701 | 2.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5899 ms** × 78 层 = **46.011 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5899 ms** × 78 层 = **46.011 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1497 ms** × 78 层 = **11.678 ms** |
| * GEMM | 131.099 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (fp8)  → 单次 **1.0178 ms** × 78 层 = **79.391 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (fp8)  → 单次 **0.5089 ms** × 78 层 = **39.695 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.1540 ms** × 78 层 = **12.013 ms** |
| * MoE Compute | 952.688 | 23.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **12.2139 ms** × 78 层 = **952.688 ms** |
| **总计** | **4111.578** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4111.58 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `gb300` (EMPIRICAL), BS=1, TTFT=1114.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 924.280 | 82.9% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **11.8497 ms** × 78 层 = **924.280 ms** |
| Logits + Other | 0.362 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 1 层 = **0.064 ms** |
| * Elementwise / Norm | 43.833 | 3.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 78 层 = **19.403 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 78 层 = **19.403 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 78 层 = **5.026 ms** |
| * GEMM | 20.734 | 1.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.1342 ms** × 78 层 = **10.469 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.0671 ms** × 78 层 = **5.234 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.0645 ms** × 78 层 = **5.030 ms** |
| * MoE Compute | 125.628 | 11.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **1.6106 ms** × 78 层 = **125.628 ms** |
| **总计** | **1114.837** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1114.84 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `mi355x` (EMPIRICAL), BS=1, TTFT=1235.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 975.877 | 79.0% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **12.5112 ms** × 78 层 = **975.877 ms** |
| Logits + Other | 0.362 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 1 层 = **0.064 ms** |
| * Elementwise / Norm | 43.833 | 3.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 78 层 = **19.403 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 78 层 = **19.403 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 78 层 = **5.026 ms** |
| * GEMM | 28.431 | 2.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.2000 ms** × 78 层 = **15.601 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.1000 ms** × 78 层 = **7.800 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.0645 ms** × 78 层 = **5.030 ms** |
| * MoE Compute | 187.206 | 15.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **2.4001 ms** × 78 层 = **187.206 ms** |
| **总计** | **1235.709** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1235.71 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=7707.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6139.486 | 79.7% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **78.7114 ms** × 78 层 = **6139.486 ms** |
| Logits + Other | 1.797 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.4871 ms** × 1 层 = **1.487 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3102 ms** × 1 层 = **0.310 ms** |
| * Elementwise / Norm | 216.356 | 2.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.2318 ms** × 78 层 = **96.080 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.2318 ms** × 78 层 = **96.080 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3102 ms** × 78 层 = **24.196 ms** |
| * GEMM | 172.372 | 2.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (nvfp4)  → 单次 **1.2583 ms** × 78 层 = **98.147 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.6291 ms** × 78 层 = **49.073 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.3225 ms** × 78 层 = **25.152 ms** |
| * MoE Compute | 1177.761 | 15.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **15.0995 ms** × 78 层 = **1177.761 ms** |
| **总计** | **7707.772** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:7707.77 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `b300_sxm` (EMPIRICAL), BS=1, TTFT=1241.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1030.663 | 83.0% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **13.2136 ms** × 78 层 = **1030.663 ms** |
| Logits + Other | 0.362 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 1 层 = **0.064 ms** |
| * Elementwise / Norm | 43.833 | 3.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 78 层 = **19.403 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 78 层 = **19.403 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 78 层 = **5.026 ms** |
| * GEMM | 22.977 | 1.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.1534 ms** × 78 层 = **11.965 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.0767 ms** × 78 层 = **5.982 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.0645 ms** × 78 层 = **5.030 ms** |
| * MoE Compute | 143.575 | 11.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **1.8407 ms** × 78 层 = **143.575 ms** |
| **总计** | **1241.410** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1241.41 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `mi308x` (EMPIRICAL), BS=1, TTFT=19578.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14241.749 | 72.7% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **182.5865 ms** × 78 层 = **14241.749 ms** |
| Logits + Other | 0.545 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.4489 ms** × 1 层 = **0.449 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 393,216,000B  → 单次 **0.0957 ms** × 1 层 = **0.096 ms** |
| * Elementwise / Norm | 65.805 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.3740 ms** × 78 层 = **29.169 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.3740 ms** × 78 层 = **29.169 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 393,216,000B  → 单次 **0.0957 ms** × 78 层 = **7.468 ms** |
| * GEMM | 628.526 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (fp8)  → 单次 **4.9588 ms** × 78 层 = **386.785 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (fp8)  → 单次 **2.4794 ms** × 78 层 = **193.393 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.6198 ms** × 78 层 = **48.348 ms** |
| * MoE Compute | 4641.421 | 23.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **59.5054 ms** × 78 层 = **4641.421 ms** |
| **总计** | **19578.045** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:19578.05 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `l20` (EMPIRICAL), BS=1, TTFT=16981.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 12096.548 | 71.2% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **155.0840 ms** × 78 层 = **12096.548 ms** |
| Logits + Other | 3.326 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.7539 ms** × 1 层 = **2.754 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.5719 ms** × 1 层 = **0.572 ms** |
| * Elementwise / Norm | 400.062 | 2.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **2.2786 ms** × 78 层 = **177.727 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **2.2786 ms** × 78 层 = **177.727 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.5719 ms** × 78 层 = **44.607 ms** |
| * GEMM | 539.364 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (fp8)  → 单次 **4.2119 ms** × 78 层 = **328.525 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (fp8)  → 单次 **2.1059 ms** × 78 层 = **164.262 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.5971 ms** × 78 层 = **46.577 ms** |
| * MoE Compute | 3942.295 | 23.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **50.5422 ms** × 78 层 = **3942.295 ms** |
| **总计** | **16981.595** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:16981.59 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx4090` (EMPIRICAL), BS=1, TTFT=12340.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8747.580 | 70.9% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **112.1485 ms** × 78 层 = **8747.580 ms** |
| Logits + Other | 2.851 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.3605 ms** × 1 层 = **2.360 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.4906 ms** × 1 层 = **0.491 ms** |
| * Elementwise / Norm | 343.011 | 2.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.9535 ms** × 78 层 = **152.371 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.9535 ms** × 78 层 = **152.371 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.4906 ms** × 78 层 = **38.268 ms** |
| * GEMM | 396.281 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (fp8)  → 单次 **3.0458 ms** × 78 层 = **237.571 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (fp8)  → 单次 **1.5229 ms** × 78 层 = **118.786 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.5118 ms** × 78 层 = **39.923 ms** |
| * MoE Compute | 2850.858 | 23.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **36.5495 ms** × 78 层 = **2850.858 ms** |
| **总计** | **12340.579** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:12340.58 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=11172.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8946.428 | 80.1% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **114.6978 ms** × 78 层 = **8946.428 ms** |
| Logits + Other | 2.139 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.7704 ms** × 1 层 = **1.770 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3687 ms** × 1 层 = **0.369 ms** |
| * Elementwise / Norm | 257.433 | 2.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.4659 ms** × 78 层 = **114.337 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.4659 ms** × 78 层 = **114.337 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3687 ms** × 78 层 = **28.760 ms** |
| * GEMM | 250.348 | 2.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (nvfp4)  → 单次 **1.8336 ms** × 78 层 = **143.019 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.9168 ms** × 78 层 = **71.509 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.4592 ms** × 78 层 = **35.820 ms** |
| * MoE Compute | 1716.227 | 15.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **22.0029 ms** × 78 层 = **1716.227 ms** |
| **总计** | **11172.575** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:11172.58 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h200_sxm` (EMPIRICAL), BS=1, TTFT=4078.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2923.231 | 71.7% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **37.4773 ms** × 78 层 = **2923.231 ms** |
| Logits + Other | 0.601 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.4957 ms** × 1 层 = **0.496 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1054 ms** × 1 层 = **0.105 ms** |
| * Elementwise / Norm | 72.587 | 1.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.4126 ms** × 78 层 = **32.183 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.4126 ms** × 78 层 = **32.183 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1054 ms** × 78 层 = **8.221 ms** |
| * GEMM | 129.010 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (fp8)  → 单次 **1.0178 ms** × 78 层 = **79.391 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (fp8)  → 单次 **0.5089 ms** × 78 层 = **39.695 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.1272 ms** × 78 层 = **9.924 ms** |
| * MoE Compute | 952.688 | 23.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **12.2139 ms** × 78 层 = **952.688 ms** |
| **总计** | **4078.116** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4078.12 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=6215.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4911.589 | 79.0% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **62.9691 ms** × 78 层 = **4911.589 ms** |
| Logits + Other | 1.801 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.4899 ms** × 1 层 = **1.490 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3108 ms** × 1 层 = **0.311 ms** |
| * Elementwise / Norm | 216.762 | 3.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.2341 ms** × 78 层 = **96.260 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.2341 ms** × 78 层 = **96.260 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3108 ms** × 78 层 = **24.241 ms** |
| * GEMM | 142.975 | 2.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (nvfp4)  → 单次 **1.0066 ms** × 78 层 = **78.517 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.5033 ms** × 78 层 = **39.259 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.3231 ms** × 78 层 = **25.199 ms** |
| * MoE Compute | 942.208 | 15.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **12.0796 ms** × 78 层 = **942.208 ms** |
| **总计** | **6215.334** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:6215.33 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `vera_rubin` (EMPIRICAL), BS=1, TTFT=327.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 265.738 | 81.1% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **3.4069 ms** × 78 层 = **265.738 ms** |
| Logits + Other | 0.133 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.1082 ms** × 1 层 = **0.108 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.71): mem-op 393,216,000B  → 单次 **0.0253 ms** × 1 层 = **0.025 ms** |
| * Elementwise / Norm | 16.386 | 5.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 1,572,864,000B  → 单次 **0.0924 ms** × 78 层 = **7.205 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.77): mem-op 1,572,864,000B  → 单次 **0.0924 ms** × 78 层 = **7.205 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.71): mem-op 393,216,000B  → 单次 **0.0253 ms** × 78 层 = **1.977 ms** |
| * GEMM | 7.710 | 2.4% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.0453 ms** × 78 层 = **3.531 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.0285 ms** × 78 层 = **2.219 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.0251 ms** × 78 层 = **1.960 ms** |
| * MoE Compute | 37.688 | 11.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.4832 ms** × 78 层 = **37.688 ms** |
| **总计** | **327.656** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:327.66 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx5090` (EMPIRICAL), BS=1, TTFT=7340.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5859.846 | 79.8% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **75.1262 ms** × 78 层 = **5859.846 ms** |
| Logits + Other | 1.598 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.3219 ms** × 1 层 = **1.322 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.2761 ms** × 1 层 = **0.276 ms** |
| * Elementwise / Norm | 192.395 | 2.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.0953 ms** × 78 层 = **85.431 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.0953 ms** × 78 层 = **85.431 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.2761 ms** × 78 层 = **21.533 ms** |
| * GEMM | 163.801 | 2.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (nvfp4)  → 单次 **1.1998 ms** × 78 层 = **93.584 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.5999 ms** × 78 层 = **46.792 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.3003 ms** × 78 层 = **23.424 ms** |
| * MoE Compute | 1123.014 | 15.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **14.3976 ms** × 78 层 = **1123.014 ms** |
| **总计** | **7340.653** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:7340.65 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=12340.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8747.580 | 70.9% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **112.1485 ms** × 78 层 = **8747.580 ms** |
| Logits + Other | 2.851 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.3605 ms** × 1 层 = **2.360 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.4906 ms** × 1 层 = **0.491 ms** |
| * Elementwise / Norm | 343.011 | 2.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.9535 ms** × 78 层 = **152.371 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.9535 ms** × 78 层 = **152.371 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.4906 ms** × 78 层 = **38.268 ms** |
| * GEMM | 396.281 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (fp8)  → 单次 **3.0458 ms** × 78 层 = **237.571 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (fp8)  → 单次 **1.5229 ms** × 78 层 = **118.786 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.5118 ms** × 78 层 = **39.923 ms** |
| * MoE Compute | 2850.858 | 23.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **36.5495 ms** × 78 层 = **2850.858 ms** |
| **总计** | **12340.579** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:12340.58 ms(100.0%)  — 通信/计算 = 0.00×

## 通信 vs 计算汇总


**`h800_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 296.77 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 1040.29 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 2410.56 | 100.0% | 0.00× |

**`h20_96gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 717.46 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 6703.84 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 15617.73 | 100.0% | 0.00× |

**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 73.36 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 277.62 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 683.36 | 100.0% | 0.00× |

**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 717.46 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 6703.84 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 15617.73 | 100.0% | 0.00× |

**`h100_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 296.80 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 1040.79 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 2411.73 | 100.0% | 0.00× |

**`mi355x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 73.72 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 282.75 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 695.24 | 100.0% | 0.00× |

**`mi308x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 523.28 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 4889.05 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 11389.35 | 100.0% | 0.00× |

**`vera_rubin` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 24.99 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 80.71 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 180.90 | 100.0% | 0.00× |

**`rtx_pro_5000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 491.77 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2531.58 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 6253.57 | 100.0% | 0.00× |

**`ascend_950pr` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 389.83 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 1753.63 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 4323.81 | 100.0% | 0.00× |

**`rtx5090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 353.27 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 1667.13 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 4114.00 | 100.0% | 0.00× |

**`rtx4090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 967.02 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 3129.94 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 7247.63 | 100.0% | 0.00× |

**`rtx4090_48gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 967.02 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 3129.94 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 7247.63 | 100.0% | 0.00× |

**`rtx_pro_6000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 369.70 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 1422.63 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 3498.23 | 100.0% | 0.00× |

**`l20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 1166.05 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 4294.69 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 9955.75 | 100.0% | 0.00× |

**`h200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 224.85 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 1027.28 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 2384.96 | 100.0% | 0.00× |

**`gb200` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 73.83 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 284.49 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 699.57 | 100.0% | 0.00× |

**`gb300` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 71.63 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 257.40 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 614.02 | 100.0% | 0.00× |

**`b200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 75.67 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 313.93 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 772.99 | 100.0% | 0.00× |

**`h20_96gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 1161.05 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 11214.24 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 26848.23 | 100.0% | 0.00× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 1161.05 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 11214.24 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 26848.23 | 100.0% | 0.00× |

**`h100_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 411.92 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 1725.75 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 4111.58 | 100.0% | 0.00× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 104.95 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 487.24 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1241.41 | 100.0% | 0.00× |

**`rtx_pro_5000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 720.73 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 4395.70 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 11172.58 | 100.0% | 0.00× |

**`gb300` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 101.57 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 447.47 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1114.84 | 100.0% | 0.00× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 105.68 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 491.82 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1243.54 | 100.0% | 0.00× |

**`h800_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 411.86 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 1724.91 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 4109.56 | 100.0% | 0.00× |

**`rtx5090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 511.77 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2890.54 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 7340.65 | 100.0% | 0.00× |

**`l20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 1621.84 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 7123.85 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 16981.59 | 100.0% | 0.00× |

**`vera_rubin` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 36.06 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 138.57 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 327.66 | 100.0% | 0.00× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 109.26 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 543.63 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1376.24 | 100.0% | 0.00× |

**`mi355x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 105.47 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 488.76 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1235.71 | 100.0% | 0.00× |

**`rtx4090_48gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 1327.87 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 5182.09 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 12340.58 | 100.0% | 0.00× |

**`ascend_950pr` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 560.77 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 3037.19 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 7707.77 | 100.0% | 0.00× |

**`rtx4090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 1327.87 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 5182.09 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 12340.58 | 100.0% | 0.00× |

**`h200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 321.99 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 1708.86 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 4078.12 | 100.0% | 0.00× |

**`mi308x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 847.32 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 8178.00 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 19578.05 | 100.0% | 0.00× |

**`rtx_pro_6000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 521.20 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2454.55 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 6215.33 | 100.0% | 0.00× |

# 系统对比总览

## 硬件规格对比

| 指标 | h800_sxm | h20_96gb | b300_sxm | h20 | h100_sxm | mi355x | mi308x | vera_rubin | rtx_pro_5000 | ascend_950pr | rtx5090 | rtx4090 | rtx4090_48gb | rtx_pro_6000 | l20 | h200_sxm | gb200 | gb300 | b200_sxm | 对比(vs h800_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 80 GiB | 96 GiB | 288 GiB | 141 GiB | 80 GiB | 288 GiB | 192 GiB | 288 GiB | 72 GiB | 128 GiB | 32 GiB | 24 GiB | 48 GiB | 96 GiB | 48 GiB | 141 GiB | 185 GiB | 278 GiB | 180 GiB | h20_96gb=1.20×, b300_sxm=3.60×, h20=1.76×, h100_sxm=1.00×, mi355x=3.60×, mi308x=2.40×, vera_rubin=3.60×, rtx_pro_5000=0.90×, ascend_950pr=1.60×, rtx5090=0.40×, rtx4090=0.30×, rtx4090_48gb=0.60×, rtx_pro_6000=1.20×, l20=0.60×, h200_sxm=1.76×, gb200=2.31×, gb300=3.47×, b200_sxm=2.25× |
| HBM 带宽 | 3.4 TB/s | 4.1 TB/s | 8.0 TB/s | 4.1 TB/s | 3.4 TB/s | 8.0 TB/s | 5.3 TB/s | 22.0 TB/s | 1.3 TB/s | 1.6 TB/s | 1.8 TB/s | 1.0 TB/s | 1.0 TB/s | 1.6 TB/s | 0.9 TB/s | 4.8 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | h20_96gb=1.22×, b300_sxm=2.39×, h20=1.22×, h100_sxm=1.00×, mi355x=2.39×, mi308x=1.58×, vera_rubin=6.57×, rtx_pro_5000=0.40×, ascend_950pr=0.48×, rtx5090=0.54×, rtx4090=0.30×, rtx4090_48gb=0.30×, rtx_pro_6000=0.48×, l20=0.26×, h200_sxm=1.43×, gb200=2.39×, gb300=2.39×, b200_sxm=2.39× |
| BF16/FP16 TFLOPS | 989 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 989 TFLOPS | 2517 TFLOPS | 203 TFLOPS | 8750 TFLOPS | 274 TFLOPS | 425 TFLOPS | 419 TFLOPS | 330 TFLOPS | 330 TFLOPS | 468 TFLOPS | 239 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | h20_96gb=0.15×, b300_sxm=2.28×, h20=0.15×, h100_sxm=1.00×, mi355x=2.54×, mi308x=0.21×, vera_rubin=8.85×, rtx_pro_5000=0.28×, ascend_950pr=0.43×, rtx5090=0.42×, rtx4090=0.33×, rtx4090_48gb=0.33×, rtx_pro_6000=0.47×, l20=0.24×, h200_sxm=1.00×, gb200=2.53×, gb300=2.53×, b200_sxm=2.28× |
| FP8 TFLOPS | 1979 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 5033 TFLOPS | 406 TFLOPS | 17500 TFLOPS | 549 TFLOPS | 800 TFLOPS | 838 TFLOPS | 661 TFLOPS | 661 TFLOPS | 1000 TFLOPS | 478 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | h20_96gb=0.15×, b300_sxm=2.27×, h20=0.15×, h100_sxm=1.00×, mi355x=2.54×, mi308x=0.21×, vera_rubin=8.84×, rtx_pro_5000=0.28×, ascend_950pr=0.40×, rtx5090=0.42×, rtx4090=0.33×, rtx4090_48gb=0.33×, rtx_pro_6000=0.51×, l20=0.24×, h200_sxm=1.00×, gb200=2.53×, gb300=2.53×, b200_sxm=2.27× |
| FP4 TFLOPS | — | — | 13125 TFLOPS | — | — | 10066 TFLOPS | — | 50000 TFLOPS | 1098 TFLOPS | 1600 TFLOPS | 1678 TFLOPS | — | — | 2000 TFLOPS | — | — | 10000 TFLOPS | 15000 TFLOPS | 9000 TFLOPS | h20_96gb=—, b300_sxm=—, h20=—, h100_sxm=—, mi355x=—, mi308x=—, vera_rubin=—, rtx_pro_5000=—, ascend_950pr=—, rtx5090=—, rtx4090=—, rtx4090_48gb=—, rtx_pro_6000=—, l20=—, h200_sxm=—, gb200=—, gb300=—, b200_sxm=— |
| TDP | 700 W | 500 W | 1400 W | 400 W | 700 W | 750 W | 650 W | 1600 W | 250 W | 600 W | 575 W | 450 W | 450 W | 600 W | 275 W | 700 W | 1200 W | 1400 W | 1000 W | h20_96gb=0.71×, b300_sxm=2.00×, h20=0.57×, h100_sxm=1.00×, mi355x=1.07×, mi308x=0.93×, vera_rubin=2.29×, rtx_pro_5000=0.36×, ascend_950pr=0.86×, rtx5090=0.82×, rtx4090=0.64×, rtx4090_48gb=0.64×, rtx_pro_6000=0.86×, l20=0.39×, h200_sxm=1.00×, gb200=1.71×, gb300=2.00×, b200_sxm=1.43× |
| SM 架构版本 | 90 | 90 | 103 | 90 | 90 | 0 | 0 | 110 | 100 | 0 | 100 | 89 | 89 | 100 | 89 | 90 | 100 | 103 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | — |
| 节点内单 GPU 带宽 | 200 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 450 GB/s | 538 GB/s | 448 GB/s | 1800 GB/s | 48 GB/s | 150 GB/s | 48 GB/s | 28 GB/s | 28 GB/s | 48 GB/s | 25 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | h20_96gb=2.25×, b300_sxm=4.50×, h20=2.25×, h100_sxm=2.25×, mi355x=2.69×, mi308x=2.24×, vera_rubin=9.00×, rtx_pro_5000=0.24×, ascend_950pr=0.75×, rtx5090=0.24×, rtx4090=0.14×, rtx4090_48gb=0.14×, rtx_pro_6000=0.24×, l20=0.12×, h200_sxm=2.25×, gb200=4.50×, gb300=4.50×, b200_sxm=4.50× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 900 GB/s | 100 GB/s | h20_96gb=1.00×, b300_sxm=2.00×, h20=1.00×, h100_sxm=1.00×, mi355x=1.00×, mi308x=1.00×, vera_rubin=36.00×, rtx_pro_5000=1.00×, ascend_950pr=1.00×, rtx5090=1.00×, rtx4090=1.00×, rtx4090_48gb=1.00×, rtx_pro_6000=1.00×, l20=1.00×, h200_sxm=1.00×, gb200=18.00×, gb300=18.00×, b200_sxm=2.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | fullmesh | nvswitch | pcie | fullmesh | pcie | pcie | pcie | pcie | pcie | nvswitch | nvswitch | nvswitch | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | h20_96gb=1.00×, b300_sxm=2.00×, h20=1.00×, h100_sxm=1.00×, mi355x=1.00×, mi308x=1.00×, vera_rubin=2.00×, rtx_pro_5000=1.00×, ascend_950pr=1.00×, rtx5090=1.00×, rtx4090=0.50×, rtx4090_48gb=0.50×, rtx_pro_6000=1.00×, l20=0.50×, h200_sxm=1.00×, gb200=1.00×, gb300=1.00×, b200_sxm=2.00× |

## 端到端对比

| 指标 | h800_sxm | h20_96gb | b300_sxm | h20 | h100_sxm | mi355x | mi308x | vera_rubin | rtx_pro_5000 | ascend_950pr | rtx5090 | rtx4090 | rtx4090_48gb | rtx_pro_6000 | l20 | h200_sxm | gb200 | gb300 | b200_sxm | 对比(vs h800_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| TTFT | 296.771 ms | 717.458 ms | 73.358 ms | 717.458 ms | 296.800 ms | 73.723 ms | 523.281 ms | 24.992 ms | 491.774 ms | 389.831 ms | 353.266 ms | 967.017 ms | 967.017 ms | 369.697 ms | 1166.052 ms | 224.853 ms | 73.832 ms | 71.626 ms | 75.669 ms | h20_96gb=2.42×, b300_sxm=0.25×, h20=2.42×, h100_sxm=1.00×, mi355x=0.25×, mi308x=1.76×, vera_rubin=0.08×, rtx_pro_5000=1.66×, ascend_950pr=1.31×, rtx5090=1.19×, rtx4090=3.26×, rtx4090_48gb=3.26×, rtx_pro_6000=1.25×, l20=3.93×, h200_sxm=0.76×, gb200=0.25×, gb300=0.24×, b200_sxm=0.25×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20_96gb=—, b300_sxm=—, h20=—, h100_sxm=—, mi355x=—, mi308x=—, vera_rubin=—, rtx_pro_5000=—, ascend_950pr=—, rtx5090=—, rtx4090=—, rtx4090_48gb=—, rtx_pro_6000=—, l20=—, h200_sxm=—, gb200=—, gb300=—, b200_sxm=—  (越低越好) |
| tokens/s/gpu | 3.370 | 1.394 | 13.632 | 1.394 | 3.369 | 13.564 | 1.911 | 40.013 | 2.033 | 2.565 | 2.831 | 1.034 | 1.034 | 2.705 | 0.858 | 4.447 | 13.544 | 13.962 | 13.215 | h20_96gb=0.41×, b300_sxm=4.05×, h20=0.41×, h100_sxm=1.00×, mi355x=4.02×, mi308x=0.57×, vera_rubin=11.87×, rtx_pro_5000=0.60×, ascend_950pr=0.76×, rtx5090=0.84×, rtx4090=0.31×, rtx4090_48gb=0.31×, rtx_pro_6000=0.80×, l20=0.25×, h200_sxm=1.32×, gb200=4.02×, gb300=4.14×, b200_sxm=3.92×  (越高越好) |
| Σ sol_math(SDK 口径) | 106.613 ms | 712.792 ms | 23.461 ms | 712.792 ms | 106.667 ms | 25.985 ms | 519.671 ms | 6.098 ms | 238.222 ms | 163.405 ms | 155.951 ms | 319.195 ms | 319.195 ms | 130.850 ms | 441.394 ms | 106.667 ms | 26.156 ms | 20.810 ms | 29.063 ms | h20_96gb=6.69×, b300_sxm=0.22×, h20=6.69×, h100_sxm=1.00×, mi355x=0.24×, mi308x=4.87×, vera_rubin=0.06×, rtx_pro_5000=2.23×, ascend_950pr=1.53×, rtx5090=1.46×, rtx4090=2.99×, rtx4090_48gb=2.99×, rtx_pro_6000=1.23×, l20=4.14×, h200_sxm=1.00×, gb200=0.25×, gb300=0.20×, b200_sxm=0.27×  (越低越好) |
| Σ sol_mem(SDK 口径) | 247.018 ms | 201.832 ms | 59.960 ms | 201.832 ms | 247.018 ms | 59.960 ms | 156.134 ms | 21.804 ms | 356.904 ms | 299.799 ms | 266.488 ms | 820.944 ms | 820.944 ms | 300.362 ms | 957.768 ms | 172.398 ms | 59.960 ms | 59.960 ms | 59.960 ms | h20_96gb=0.82×, b300_sxm=0.24×, h20=0.82×, h100_sxm=1.00×, mi355x=0.24×, mi308x=0.63×, vera_rubin=0.09×, rtx_pro_5000=1.44×, ascend_950pr=1.21×, rtx5090=1.08×, rtx4090=3.32×, rtx4090_48gb=3.32×, rtx_pro_6000=1.22×, l20=3.88×, h200_sxm=0.70×, gb200=0.24×, gb300=0.24×, b200_sxm=0.24×  (越低越好) |
| MFU | 35.92 % | 99.35 % | 31.98 % | 99.35 % | 35.94 % | 35.25 % | 99.31 % | 24.40 % | 48.44 % | 41.92 % | 44.15 % | 33.01 % | 33.01 % | 35.39 % | 37.85 % | 47.44 % | 35.43 % | 29.05 % | 38.41 % | h20_96gb=2.77×, b300_sxm=0.89×, h20=2.77×, h100_sxm=1.00×, mi355x=0.98×, mi308x=2.76×, vera_rubin=0.68×, rtx_pro_5000=1.35×, ascend_950pr=1.17×, rtx5090=1.23×, rtx4090=0.92×, rtx4090_48gb=0.92×, rtx_pro_6000=0.99×, l20=1.05×, h200_sxm=1.32×, gb200=0.99×, gb300=0.81×, b200_sxm=1.07×  (越高越好) |
| MBU | 83.24 % | 28.13 % | 81.74 % | 28.13 % | 83.23 % | 81.33 % | 29.84 % | 87.24 % | 72.57 % | 76.90 % | 75.44 % | 84.89 % | 84.89 % | 81.25 % | 82.14 % | 76.67 % | 81.21 % | 83.71 % | 79.24 % | h20_96gb=0.34×, b300_sxm=0.98×, h20=0.34×, h100_sxm=1.00×, mi355x=0.98×, mi308x=0.36×, vera_rubin=1.05×, rtx_pro_5000=0.87×, ascend_950pr=0.92×, rtx5090=0.91×, rtx4090=1.02×, rtx4090_48gb=1.02×, rtx_pro_6000=0.98×, l20=0.99×, h200_sxm=0.92×, gb200=0.98×, gb300=1.01×, b200_sxm=0.95×  (越高越好) |
| 显存合计 / 容量 | 715.0 / 80 GiB (❌ OOM) | 715.0 / 96 GiB (❌ OOM) | 406.7 / 288 GiB (❌ OOM) | 715.0 / 141 GiB (❌ OOM) | 715.0 / 80 GiB (❌ OOM) | 406.7 / 288 GiB (❌ OOM) | 715.0 / 192 GiB (❌ OOM) | 406.7 / 288 GiB (❌ OOM) | 406.7 / 72 GiB (❌ OOM) | 406.7 / 128 GiB (❌ OOM) | 406.7 / 32 GiB (❌ OOM) | 715.0 / 24 GiB (❌ OOM) | 715.0 / 48 GiB (❌ OOM) | 406.7 / 96 GiB (❌ OOM) | 715.0 / 48 GiB (❌ OOM) | 715.0 / 141 GiB (❌ OOM) | 406.7 / 185 GiB (❌ OOM) | 406.7 / 278 GiB (❌ OOM) | 406.7 / 180 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | h800_sxm | h20_96gb | b300_sxm | h20 | h100_sxm | mi355x | mi308x | vera_rubin | rtx_pro_5000 | ascend_950pr | rtx5090 | rtx4090 | rtx4090_48gb | rtx_pro_6000 | l20 | h200_sxm | gb200 | gb300 | b200_sxm | 差值(vs h800_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 231.872 ms | 318.314 ms | 54.617 ms | 318.314 ms | 231.872 ms | 54.617 ms | 232.071 ms | 19.861 ms | 325.099 ms | 273.083 ms | 242.741 ms | 770.605 ms | 770.605 ms | 273.596 ms | 899.039 ms | 161.827 ms | 54.617 ms | 54.617 ms | 54.617 ms | +86.442 ms | 1.37× |
| Attention | 52.553 ms | 351.361 ms | 15.166 ms | 351.361 ms | 52.580 ms | 15.259 ms | 256.165 ms | 3.922 ms | 139.887 ms | 95.997 ms | 91.605 ms | 157.342 ms | 157.342 ms | 76.798 ms | 217.579 ms | 52.580 ms | 15.360 ms | 13.546 ms | 17.066 ms | +298.808 ms | 6.69× |
| GEMM | 7.189 ms | 43.569 ms | 1.416 ms | 43.569 ms | 7.192 ms | 1.688 ms | 31.785 ms | 0.424 ms | 13.934 ms | 9.952 ms | 9.322 ms | 21.931 ms | 21.931 ms | 8.485 ms | 29.438 ms | 6.847 ms | 1.696 ms | 1.303 ms | 1.827 ms | +36.380 ms | 6.06× |
| Elementwise / Norm | 5.157 ms | 4.214 ms | 2.160 ms | 4.214 ms | 5.157 ms | 2.160 ms | 3.260 ms | 0.785 ms | 12.855 ms | 10.798 ms | 9.598 ms | 17.140 ms | 17.140 ms | 10.818 ms | 19.996 ms | 3.599 ms | 2.160 ms | 2.160 ms | 2.160 ms | -0.943 ms | 0.82× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **1.4**,`h800_sxm` = **3.4**,后者高 **2.42×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TTFT?

| 算子大类 | `h20_96gb` ms(占比) | `h800_sxm` ms(占比) |
|---|---|---|
| Attention | 351.361  (49.0%) | 52.553  (17.7%) |
| MoE 计算 | 318.314  (44.4%) | 231.872  (78.1%) |
| GEMM | 43.569  (6.1%) | 7.189  (2.4%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **351.36 ms**,占 49%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 1.979e+15,`h800_sxm` = 2.960e+14(差 **0.15×**)。  若 `h20_96gb` 拥有 `h800_sxm` 的 tc_flops,这段延时会降到 ≈ 2349.13 ms(省 -1997.77 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20_96gb` 耗 **318.31 ms**,占 44%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 1.979e+15,`h800_sxm` = 2.960e+14(差 **0.15×**)。  若 `h20_96gb` 拥有 `h800_sxm` 的 tc_flops,这段延时会降到 ≈ 2128.18 ms(省 -1809.87 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20_96gb` 耗 **43.57 ms**,占 6%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 1.979e+15,`h800_sxm` = 2.960e+14(差 **0.15×**)。  若 `h20_96gb` 拥有 `h800_sxm` 的 tc_flops,这段延时会降到 ≈ 291.30 ms(省 -247.73 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 296.771 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 106.613 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 247.018 ms |
| MFU(Σ sol_math / 每步实测) | 35.92% |
| MBU(Σ sol_mem / 每步实测)  | 83.24% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **715.05** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 231.872 | 78.1% | 1 |
| Attention | 52.553 | 17.7% | 1 |
| GEMM | 7.189 | 2.4% | 4 |
| Elementwise / Norm | 5.157 | 1.7% | 4 |
| **合计** | **296.771** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,979,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,979,000,000,000,000` |
| `attn_tc_flops` | `1,979,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 717.458 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 712.792 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 201.832 ms |
| MFU(Σ sol_math / 每步实测) | 99.35% |
| MBU(Σ sol_mem / 每步实测)  | 28.13% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **715.05** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 351.361 | 49.0% | 1 |
| MoE 计算 | 318.314 | 44.4% | 1 |
| GEMM | 43.569 | 6.1% | 4 |
| Elementwise / Norm | 4.214 | 0.6% | 4 |
| **合计** | **717.458** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `296,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 73.358 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 13.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 23.461 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 59.960 ms |
| MFU(Σ sol_math / 每步实测) | 31.98% |
| MBU(Σ sol_mem / 每步实测)  | 81.74% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 54.617 | 74.5% | 1 |
| Attention | 15.166 | 20.7% | 1 |
| Elementwise / Norm | 2.160 | 2.9% | 4 |
| GEMM | 1.416 | 1.9% | 4 |
| **合计** | **73.358** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `13,125,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `4,500,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 717.458 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 712.792 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 201.832 ms |
| MFU(Σ sol_math / 每步实测) | 99.35% |
| MBU(Σ sol_mem / 每步实测)  | 28.13% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **715.05** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 351.361 | 49.0% | 1 |
| MoE 计算 | 318.314 | 44.4% | 1 |
| GEMM | 43.569 | 6.1% | 4 |
| Elementwise / Norm | 4.214 | 0.6% | 4 |
| **合计** | **717.458** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `296,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 296.800 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 106.667 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 247.018 ms |
| MFU(Σ sol_math / 每步实测) | 35.94% |
| MBU(Σ sol_mem / 每步实测)  | 83.23% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **715.05** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 231.872 | 78.1% | 1 |
| Attention | 52.580 | 17.7% | 1 |
| GEMM | 7.192 | 2.4% | 4 |
| Elementwise / Norm | 5.157 | 1.7% | 4 |
| **合计** | **296.800** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `1,978,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 73.723 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 13.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 25.985 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 59.960 ms |
| MFU(Σ sol_math / 每步实测) | 35.25% |
| MBU(Σ sol_mem / 每步实测)  | 81.33% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 54.617 | 74.1% | 1 |
| Attention | 15.259 | 20.7% | 1 |
| Elementwise / Norm | 2.160 | 2.9% | 4 |
| GEMM | 1.688 | 2.3% | 4 |
| **合计** | **73.723** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,066,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,033,000,000,000,000` |
| `attn_tc_flops` | `5,033,000,000,000,000` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 523.281 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 519.671 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 156.134 ms |
| MFU(Σ sol_math / 每步实测) | 99.31% |
| MBU(Σ sol_mem / 每步实测)  | 29.84% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **715.05** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 256.165 | 49.0% | 1 |
| MoE 计算 | 232.071 | 44.3% | 1 |
| GEMM | 31.785 | 6.1% | 4 |
| Elementwise / Norm | 3.260 | 0.6% | 4 |
| **合计** | **523.281** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `406,000,000,000,000` |
| `indexer_fp8_tc_flops` | `406,000,000,000,000` |
| `attn_tc_flops` | `406,000,000,000,000` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`vera_rubin`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 24.992 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 40.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.098 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 21.804 ms |
| MFU(Σ sol_math / 每步实测) | 24.40% |
| MBU(Σ sol_mem / 每步实测)  | 87.24% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 19.861 | 79.5% | 1 |
| Attention | 3.922 | 15.7% | 1 |
| Elementwise / Norm | 0.785 | 3.1% | 4 |
| GEMM | 0.424 | 1.7% | 4 |
| **合计** | **24.992** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `50,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `17,500,000,000,000,000` |
| `attn_tc_flops` | `17,500,000,000,000,000` |
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |
| `tc_flops_float16` | `8,750,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 491.774 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 238.222 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 356.904 ms |
| MFU(Σ sol_math / 每步实测) | 48.44% |
| MBU(Σ sol_mem / 每步实测)  | 72.57% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 325.099 | 66.1% | 1 |
| Attention | 139.887 | 28.4% | 1 |
| GEMM | 13.934 | 2.8% | 4 |
| Elementwise / Norm | 12.855 | 2.6% | 4 |
| **合计** | **491.774** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,098,000,000,000,000` |
| `indexer_fp8_tc_flops` | `549,000,000,000,000` |
| `attn_tc_flops` | `549,000,000,000,000` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 389.831 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 163.405 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 299.799 ms |
| MFU(Σ sol_math / 每步实测) | 41.92% |
| MBU(Σ sol_mem / 每步实测)  | 76.90% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 273.083 | 70.1% | 1 |
| Attention | 95.997 | 24.6% | 1 |
| Elementwise / Norm | 10.798 | 2.8% | 4 |
| GEMM | 9.952 | 2.6% | 4 |
| **合计** | **389.831** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,600,000,000,000,000` |
| `indexer_fp8_tc_flops` | `800,000,000,000,000` |
| `attn_tc_flops` | `800,000,000,000,000` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 353.266 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 155.951 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 266.488 ms |
| MFU(Σ sol_math / 每步实测) | 44.15% |
| MBU(Σ sol_mem / 每步实测)  | 75.44% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 242.741 | 68.7% | 1 |
| Attention | 91.605 | 25.9% | 1 |
| Elementwise / Norm | 9.598 | 2.7% | 4 |
| GEMM | 9.322 | 2.6% | 4 |
| **合计** | **353.266** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,678,000,000,000,000` |
| `indexer_fp8_tc_flops` | `838,000,000,000,000` |
| `attn_tc_flops` | `838,000,000,000,000` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 967.017 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 319.195 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 820.944 ms |
| MFU(Σ sol_math / 每步实测) | 33.01% |
| MBU(Σ sol_mem / 每步实测)  | 84.89% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **715.05** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 770.605 | 79.7% | 1 |
| Attention | 157.342 | 16.3% | 1 |
| GEMM | 21.931 | 2.3% | 4 |
| Elementwise / Norm | 17.140 | 1.8% | 4 |
| **合计** | **967.017** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `661,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 967.017 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 319.195 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 820.944 ms |
| MFU(Σ sol_math / 每步实测) | 33.01% |
| MBU(Σ sol_mem / 每步实测)  | 84.89% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **715.05** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 770.605 | 79.7% | 1 |
| Attention | 157.342 | 16.3% | 1 |
| GEMM | 21.931 | 2.3% | 4 |
| Elementwise / Norm | 17.140 | 1.8% | 4 |
| **合计** | **967.017** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `661,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 369.697 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 130.850 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 300.362 ms |
| MFU(Σ sol_math / 每步实测) | 35.39% |
| MBU(Σ sol_mem / 每步实测)  | 81.25% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 273.596 | 74.0% | 1 |
| Attention | 76.798 | 20.8% | 1 |
| Elementwise / Norm | 10.818 | 2.9% | 4 |
| GEMM | 8.485 | 2.3% | 4 |
| **合计** | **369.697** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `2,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,000,000,000,000,000` |
| `attn_tc_flops` | `1,000,000,000,000,000` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1166.052 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 441.394 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 957.768 ms |
| MFU(Σ sol_math / 每步实测) | 37.85% |
| MBU(Σ sol_mem / 每步实测)  | 82.14% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **715.05** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 899.039 | 77.1% | 1 |
| Attention | 217.579 | 18.7% | 1 |
| GEMM | 29.438 | 2.5% | 4 |
| Elementwise / Norm | 19.996 | 1.7% | 4 |
| **合计** | **1166.052** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `478,000,000,000,000` |
| `indexer_fp8_tc_flops` | `478,000,000,000,000` |
| `attn_tc_flops` | `478,000,000,000,000` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 224.853 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 4.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 106.667 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 172.398 ms |
| MFU(Σ sol_math / 每步实测) | 47.44% |
| MBU(Σ sol_mem / 每步实测)  | 76.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **715.05** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 161.827 | 72.0% | 1 |
| Attention | 52.580 | 23.4% | 1 |
| GEMM | 6.847 | 3.0% | 4 |
| Elementwise / Norm | 3.599 | 1.6% | 4 |
| **合计** | **224.853** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `1,978,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 73.832 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 13.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 26.156 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 59.960 ms |
| MFU(Σ sol_math / 每步实测) | 35.43% |
| MBU(Σ sol_mem / 每步实测)  | 81.21% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 185.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 54.617 | 74.0% | 1 |
| Attention | 15.360 | 20.8% | 1 |
| Elementwise / Norm | 2.160 | 2.9% | 4 |
| GEMM | 1.696 | 2.3% | 4 |
| **合计** | **73.832** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `5,000,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 71.626 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 14.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 20.810 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 59.960 ms |
| MFU(Σ sol_math / 每步实测) | 29.05% |
| MBU(Σ sol_mem / 每步实测)  | 83.71% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 277.5  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 54.617 | 76.3% | 1 |
| Attention | 13.546 | 18.9% | 1 |
| Elementwise / Norm | 2.160 | 3.0% | 4 |
| GEMM | 1.303 | 1.8% | 4 |
| **合计** | **71.626** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `15,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `5,000,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 75.669 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 13.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 29.063 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 59.960 ms |
| MFU(Σ sol_math / 每步实测) | 38.41% |
| MBU(Σ sol_mem / 每步实测)  | 79.24% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 180.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 54.617 | 72.2% | 1 |
| Attention | 17.066 | 22.6% | 1 |
| Elementwise / Norm | 2.160 | 2.9% | 4 |
| GEMM | 1.827 | 2.4% | 4 |
| **合计** | **75.669** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `9,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `4,500,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | b300_sxm | h20_96gb | h200_sxm | b200_sxm | h800_sxm | h100_sxm | h20 | mi355x | gb200 | l20 | gb300 | ascend_950pr | mi308x | rtx4090 | rtx_pro_5000 | rtx4090_48gb | rtx5090 | rtx_pro_6000 | vera_rubin | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 288 GiB | 96 GiB | 141 GiB | 180 GiB | 80 GiB | 80 GiB | 141 GiB | 288 GiB | 185 GiB | 48 GiB | 278 GiB | 128 GiB | 192 GiB | 24 GiB | 72 GiB | 48 GiB | 32 GiB | 96 GiB | 288 GiB | h20_96gb=0.33×, h200_sxm=0.49×, b200_sxm=0.62×, h800_sxm=0.28×, h100_sxm=0.28×, h20=0.49×, mi355x=1.00×, gb200=0.64×, l20=0.17×, gb300=0.96×, ascend_950pr=0.44×, mi308x=0.67×, rtx4090=0.08×, rtx_pro_5000=0.25×, rtx4090_48gb=0.17×, rtx5090=0.11×, rtx_pro_6000=0.33×, vera_rubin=1.00× |
| HBM 带宽 | 8.0 TB/s | 4.1 TB/s | 4.8 TB/s | 8.0 TB/s | 3.4 TB/s | 3.4 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 0.9 TB/s | 8.0 TB/s | 1.6 TB/s | 5.3 TB/s | 1.0 TB/s | 1.3 TB/s | 1.0 TB/s | 1.8 TB/s | 1.6 TB/s | 22.0 TB/s | h20_96gb=0.51×, h200_sxm=0.60×, b200_sxm=1.00×, h800_sxm=0.42×, h100_sxm=0.42×, h20=0.51×, mi355x=1.00×, gb200=1.00×, l20=0.11×, gb300=1.00×, ascend_950pr=0.20×, mi308x=0.66×, rtx4090=0.13×, rtx_pro_5000=0.17×, rtx4090_48gb=0.13×, rtx5090=0.23×, rtx_pro_6000=0.20×, vera_rubin=2.75× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 989 TFLOPS | 148 TFLOPS | 2517 TFLOPS | 2500 TFLOPS | 239 TFLOPS | 2500 TFLOPS | 425 TFLOPS | 203 TFLOPS | 330 TFLOPS | 274 TFLOPS | 330 TFLOPS | 419 TFLOPS | 468 TFLOPS | 8750 TFLOPS | h20_96gb=0.07×, h200_sxm=0.44×, b200_sxm=1.00×, h800_sxm=0.44×, h100_sxm=0.44×, h20=0.07×, mi355x=1.12×, gb200=1.11×, l20=0.11×, gb300=1.11×, ascend_950pr=0.19×, mi308x=0.09×, rtx4090=0.15×, rtx_pro_5000=0.12×, rtx4090_48gb=0.15×, rtx5090=0.19×, rtx_pro_6000=0.21×, vera_rubin=3.89× |
| FP8 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 1979 TFLOPS | 1978 TFLOPS | 296 TFLOPS | 5033 TFLOPS | 5000 TFLOPS | 478 TFLOPS | 5000 TFLOPS | 800 TFLOPS | 406 TFLOPS | 661 TFLOPS | 549 TFLOPS | 661 TFLOPS | 838 TFLOPS | 1000 TFLOPS | 17500 TFLOPS | h20_96gb=0.07×, h200_sxm=0.44×, b200_sxm=1.00×, h800_sxm=0.44×, h100_sxm=0.44×, h20=0.07×, mi355x=1.12×, gb200=1.11×, l20=0.11×, gb300=1.11×, ascend_950pr=0.18×, mi308x=0.09×, rtx4090=0.15×, rtx_pro_5000=0.12×, rtx4090_48gb=0.15×, rtx5090=0.19×, rtx_pro_6000=0.22×, vera_rubin=3.89× |
| FP4 TFLOPS | 13125 TFLOPS | — | — | 9000 TFLOPS | — | — | — | 10066 TFLOPS | 10000 TFLOPS | — | 15000 TFLOPS | 1600 TFLOPS | — | — | 1098 TFLOPS | — | 1678 TFLOPS | 2000 TFLOPS | 50000 TFLOPS | h20_96gb=—, h200_sxm=—, b200_sxm=0.69×, h800_sxm=—, h100_sxm=—, h20=—, mi355x=0.77×, gb200=0.76×, l20=—, gb300=1.14×, ascend_950pr=0.12×, mi308x=—, rtx4090=—, rtx_pro_5000=0.08×, rtx4090_48gb=—, rtx5090=0.13×, rtx_pro_6000=0.15×, vera_rubin=3.81× |
| TDP | 1400 W | 500 W | 700 W | 1000 W | 700 W | 700 W | 400 W | 750 W | 1200 W | 275 W | 1400 W | 600 W | 650 W | 450 W | 250 W | 450 W | 575 W | 600 W | 1600 W | h20_96gb=0.36×, h200_sxm=0.50×, b200_sxm=0.71×, h800_sxm=0.50×, h100_sxm=0.50×, h20=0.29×, mi355x=0.54×, gb200=0.86×, l20=0.20×, gb300=1.00×, ascend_950pr=0.43×, mi308x=0.46×, rtx4090=0.32×, rtx_pro_5000=0.18×, rtx4090_48gb=0.32×, rtx5090=0.41×, rtx_pro_6000=0.43×, vera_rubin=1.14× |
| SM 架构版本 | 103 | 90 | 90 | 100 | 90 | 90 | 90 | 0 | 100 | 89 | 103 | 0 | 0 | 89 | 100 | 89 | 100 | 100 | 110 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 450 GB/s | 450 GB/s | 900 GB/s | 200 GB/s | 450 GB/s | 450 GB/s | 538 GB/s | 900 GB/s | 25 GB/s | 900 GB/s | 150 GB/s | 448 GB/s | 28 GB/s | 48 GB/s | 28 GB/s | 48 GB/s | 48 GB/s | 1800 GB/s | h20_96gb=0.50×, h200_sxm=0.50×, b200_sxm=1.00×, h800_sxm=0.22×, h100_sxm=0.50×, h20=0.50×, mi355x=0.60×, gb200=1.00×, l20=0.03×, gb300=1.00×, ascend_950pr=0.17×, mi308x=0.50×, rtx4090=0.03×, rtx_pro_5000=0.05×, rtx4090_48gb=0.03×, rtx5090=0.05×, rtx_pro_6000=0.05×, vera_rubin=2.00× |
| 节点间单 GPU 带宽 | 100 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | h20_96gb=0.50×, h200_sxm=0.50×, b200_sxm=1.00×, h800_sxm=0.50×, h100_sxm=0.50×, h20=0.50×, mi355x=0.50×, gb200=9.00×, l20=0.50×, gb300=9.00×, ascend_950pr=0.50×, mi308x=0.50×, rtx4090=0.50×, rtx_pro_5000=0.50×, rtx4090_48gb=0.50×, rtx5090=0.50×, rtx_pro_6000=0.50×, vera_rubin=18.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | pcie | nvswitch | fullmesh | fullmesh | pcie | pcie | pcie | pcie | pcie | nvswitch | — |
| PCIe 带宽 | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | h20_96gb=0.50×, h200_sxm=0.50×, b200_sxm=1.00×, h800_sxm=0.50×, h100_sxm=0.50×, h20=0.50×, mi355x=0.50×, gb200=0.50×, l20=0.25×, gb300=0.50×, ascend_950pr=0.50×, mi308x=0.50×, rtx4090=0.25×, rtx_pro_5000=0.50×, rtx4090_48gb=0.25×, rtx5090=0.50×, rtx_pro_6000=0.50×, vera_rubin=1.00× |

## 端到端对比

| 指标 | b300_sxm | h20_96gb | h200_sxm | b200_sxm | h800_sxm | h100_sxm | h20 | mi355x | gb200 | l20 | gb300 | ascend_950pr | mi308x | rtx4090 | rtx_pro_5000 | rtx4090_48gb | rtx5090 | rtx_pro_6000 | vera_rubin | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| TTFT | 277.624 ms | 6703.841 ms | 1027.281 ms | 313.928 ms | 1040.286 ms | 1040.788 ms | 6703.841 ms | 282.752 ms | 284.489 ms | 4294.691 ms | 257.401 ms | 1753.631 ms | 4889.051 ms | 3129.938 ms | 2531.580 ms | 3129.938 ms | 1667.131 ms | 1422.630 ms | 80.708 ms | h20_96gb=24.15×, h200_sxm=3.70×, b200_sxm=1.13×, h800_sxm=3.75×, h100_sxm=3.75×, h20=24.15×, mi355x=1.02×, gb200=1.02×, l20=15.47×, gb300=0.93×, ascend_950pr=6.32×, mi308x=17.61×, rtx4090=11.27×, rtx_pro_5000=9.12×, rtx4090_48gb=11.27×, rtx5090=6.00×, rtx_pro_6000=5.12×, vera_rubin=0.29×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20_96gb=—, h200_sxm=—, b200_sxm=—, h800_sxm=—, h100_sxm=—, h20=—, mi355x=—, gb200=—, l20=—, gb300=—, ascend_950pr=—, mi308x=—, rtx4090=—, rtx_pro_5000=—, rtx4090_48gb=—, rtx5090=—, rtx_pro_6000=—, vera_rubin=—  (越低越好) |
| tokens/s/gpu | 3.602 | 0.149 | 0.973 | 3.185 | 0.961 | 0.961 | 0.149 | 3.537 | 3.515 | 0.233 | 3.885 | 0.570 | 0.205 | 0.319 | 0.395 | 0.319 | 0.600 | 0.703 | 12.390 | h20_96gb=0.04×, h200_sxm=0.27×, b200_sxm=0.88×, h800_sxm=0.27×, h100_sxm=0.27×, h20=0.04×, mi355x=0.98×, gb200=0.98×, l20=0.06×, gb300=1.08×, ascend_950pr=0.16×, mi308x=0.06×, rtx4090=0.09×, rtx_pro_5000=0.11×, rtx4090_48gb=0.09×, rtx5090=0.17×, rtx_pro_6000=0.20×, vera_rubin=3.44×  (越高越好) |
| Σ sol_math(SDK 口径) | 251.319 ms | 6669.679 ms | 998.091 ms | 296.131 ms | 997.589 ms | 998.091 ms | 6669.679 ms | 264.771 ms | 266.518 ms | 4130.178 ms | 223.743 ms | 1665.161 ms | 4862.623 ms | 2986.743 ms | 2427.332 ms | 2986.743 ms | 1589.291 ms | 1333.128 ms | 65.149 ms | h20_96gb=26.54×, h200_sxm=3.97×, b200_sxm=1.18×, h800_sxm=3.97×, h100_sxm=3.97×, h20=26.54×, mi355x=1.05×, gb200=1.06×, l20=16.43×, gb300=0.89×, ascend_950pr=6.63×, mi308x=19.35×, rtx4090=11.88×, rtx_pro_5000=9.66×, rtx4090_48gb=11.88×, rtx5090=6.32×, rtx_pro_6000=5.30×, vera_rubin=0.26×  (越低越好) |
| Σ sol_mem(SDK 口径) | 94.070 ms | 287.719 ms | 245.760 ms | 94.070 ms | 352.134 ms | 352.134 ms | 287.719 ms | 94.070 ms | 94.070 ms | 1365.334 ms | 94.070 ms | 470.351 ms | 222.575 ms | 1170.286 ms | 559.942 ms | 1170.286 ms | 418.090 ms | 471.235 ms | 34.207 ms | h20_96gb=3.06×, h200_sxm=2.61×, b200_sxm=1.00×, h800_sxm=3.74×, h100_sxm=3.74×, h20=3.06×, mi355x=1.00×, gb200=1.00×, l20=14.51×, gb300=1.00×, ascend_950pr=5.00×, mi308x=2.37×, rtx4090=12.44×, rtx_pro_5000=5.95×, rtx4090_48gb=12.44×, rtx5090=4.44×, rtx_pro_6000=5.01×, vera_rubin=0.36×  (越低越好) |
| MFU | 90.52 % | 99.49 % | 97.16 % | 94.33 % | 95.90 % | 95.90 % | 99.49 % | 93.64 % | 93.68 % | 96.17 % | 86.92 % | 94.96 % | 99.46 % | 95.42 % | 95.88 % | 95.42 % | 95.33 % | 93.71 % | 80.72 % | h20_96gb=1.10×, h200_sxm=1.07×, b200_sxm=1.04×, h800_sxm=1.06×, h100_sxm=1.06×, h20=1.10×, mi355x=1.03×, gb200=1.03×, l20=1.06×, gb300=0.96×, ascend_950pr=1.05×, mi308x=1.10×, rtx4090=1.05×, rtx_pro_5000=1.06×, rtx4090_48gb=1.05×, rtx5090=1.05×, rtx_pro_6000=1.04×, vera_rubin=0.89×  (越高越好) |
| MBU | 33.88 % | 4.29 % | 23.92 % | 29.97 % | 33.85 % | 33.83 % | 4.29 % | 33.27 % | 33.07 % | 31.79 % | 36.55 % | 26.82 % | 4.55 % | 37.39 % | 22.12 % | 37.39 % | 25.08 % | 33.12 % | 42.38 % | h20_96gb=0.13×, h200_sxm=0.71×, b200_sxm=0.88×, h800_sxm=1.00×, h100_sxm=1.00×, h20=0.13×, mi355x=0.98×, gb200=0.98×, l20=0.94×, gb300=1.08×, ascend_950pr=0.79×, mi308x=0.13×, rtx4090=1.10×, rtx_pro_5000=0.65×, rtx4090_48gb=1.10×, rtx5090=0.74×, rtx_pro_6000=0.98×, vera_rubin=1.25×  (越高越好) |
| 显存合计 / 容量 | 423.0 / 288 GiB (❌ OOM) | 731.4 / 96 GiB (❌ OOM) | 731.4 / 141 GiB (❌ OOM) | 423.0 / 180 GiB (❌ OOM) | 731.4 / 80 GiB (❌ OOM) | 731.4 / 80 GiB (❌ OOM) | 731.4 / 141 GiB (❌ OOM) | 423.0 / 288 GiB (❌ OOM) | 423.0 / 185 GiB (❌ OOM) | 731.4 / 48 GiB (❌ OOM) | 423.0 / 278 GiB (❌ OOM) | 423.0 / 128 GiB (❌ OOM) | 731.4 / 192 GiB (❌ OOM) | 731.4 / 24 GiB (❌ OOM) | 423.0 / 72 GiB (❌ OOM) | 731.4 / 48 GiB (❌ OOM) | 423.0 / 32 GiB (❌ OOM) | 423.0 / 96 GiB (❌ OOM) | 423.0 / 288 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | b300_sxm | h20_96gb | h200_sxm | b200_sxm | h800_sxm | h100_sxm | h20 | mi355x | gb200 | l20 | gb300 | ascend_950pr | mi308x | rtx4090 | rtx_pro_5000 | rtx4090_48gb | rtx5090 | rtx_pro_6000 | vera_rubin | 差值(vs b300_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 184.964 ms | 3778.317 ms | 565.410 ms | 200.165 ms | 565.125 ms | 565.410 ms | 3778.317 ms | 178.967 ms | 180.148 ms | 2339.711 ms | 165.639 ms | 1125.927 ms | 2754.635 ms | 1691.954 ms | 1640.695 ms | 1691.954 ms | 1074.561 ms | 900.741 ms | 47.740 ms | +3593.352 ms | 20.43× |
| MoE 计算 | 65.938 ms | 2546.509 ms | 381.075 ms | 83.752 ms | 380.883 ms | 381.075 ms | 2546.509 ms | 74.882 ms | 75.377 ms | 1576.918 ms | 65.938 ms | 471.104 ms | 1856.568 ms | 1140.343 ms | 686.491 ms | 1140.343 ms | 449.205 ms | 376.883 ms | 23.978 ms | +2480.571 ms | 38.62× |
| GEMM | 9.444 ms | 345.304 ms | 52.000 ms | 12.734 ms | 53.020 ms | 53.044 ms | 345.304 ms | 11.626 ms | 11.687 ms | 218.091 ms | 8.547 ms | 70.215 ms | 251.769 ms | 160.522 ms | 101.556 ms | 160.522 ms | 66.578 ms | 58.459 ms | 2.708 ms | +335.860 ms | 36.56× |
| Elementwise / Norm | 17.277 ms | 33.711 ms | 28.795 ms | 17.277 ms | 41.258 ms | 41.258 ms | 33.711 ms | 17.277 ms | 17.277 ms | 159.972 ms | 17.277 ms | 86.385 ms | 26.078 ms | 137.118 ms | 102.839 ms | 137.118 ms | 76.786 ms | 86.547 ms | 6.283 ms | +16.434 ms | 1.95× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **0.1**,`b300_sxm` = **3.6**,后者高 **24.17×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TTFT?

| 算子大类 | `h20_96gb` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| Attention | 3778.317  (56.4%) | 184.964  (66.6%) |
| MoE 计算 | 2546.509  (38.0%) | 65.938  (23.8%) |
| GEMM | 345.304  (5.2%) | 9.444  (3.4%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **3778.32 ms**,占 56%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 4.500e+15,`b300_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20_96gb` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 57440.63 ms(省 -53662.31 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20_96gb` 耗 **2546.51 ms**,占 38%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 4.500e+15,`b300_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20_96gb` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 38713.82 ms(省 -36167.31 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20_96gb` 耗 **345.30 ms**,占 5%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 4.500e+15,`b300_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20_96gb` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 5249.56 ms(省 -4904.25 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 277.624 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 251.319 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 94.070 ms |
| MFU(Σ sol_math / 每步实测) | 90.52% |
| MBU(Σ sol_mem / 每步实测)  | 33.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 184.964 | 66.6% | 1 |
| MoE 计算 | 65.938 | 23.8% | 1 |
| Elementwise / Norm | 17.277 | 6.2% | 4 |
| GEMM | 9.444 | 3.4% | 4 |
| **合计** | **277.624** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `13,125,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `4,500,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 6703.841 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6669.679 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 287.719 ms |
| MFU(Σ sol_math / 每步实测) | 99.49% |
| MBU(Σ sol_mem / 每步实测)  | 4.29% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **731.36** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3778.317 | 56.4% | 1 |
| MoE 计算 | 2546.509 | 38.0% | 1 |
| GEMM | 345.304 | 5.2% | 4 |
| Elementwise / Norm | 33.711 | 0.5% | 4 |
| **合计** | **6703.841** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `296,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1027.281 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 998.091 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 245.760 ms |
| MFU(Σ sol_math / 每步实测) | 97.16% |
| MBU(Σ sol_mem / 每步实测)  | 23.92% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **731.36** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 565.410 | 55.0% | 1 |
| MoE 计算 | 381.075 | 37.1% | 1 |
| GEMM | 52.000 | 5.1% | 4 |
| Elementwise / Norm | 28.795 | 2.8% | 4 |
| **合计** | **1027.281** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `1,978,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 313.928 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 296.131 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 94.070 ms |
| MFU(Σ sol_math / 每步实测) | 94.33% |
| MBU(Σ sol_mem / 每步实测)  | 29.97% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 180.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 200.165 | 63.8% | 1 |
| MoE 计算 | 83.752 | 26.7% | 1 |
| Elementwise / Norm | 17.277 | 5.5% | 4 |
| GEMM | 12.734 | 4.1% | 4 |
| **合计** | **313.928** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `9,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `4,500,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1040.286 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 997.589 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 352.134 ms |
| MFU(Σ sol_math / 每步实测) | 95.90% |
| MBU(Σ sol_mem / 每步实测)  | 33.85% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **731.36** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 565.125 | 54.3% | 1 |
| MoE 计算 | 380.883 | 36.6% | 1 |
| GEMM | 53.020 | 5.1% | 4 |
| Elementwise / Norm | 41.258 | 4.0% | 4 |
| **合计** | **1040.286** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,979,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,979,000,000,000,000` |
| `attn_tc_flops` | `1,979,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1040.788 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 998.091 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 352.134 ms |
| MFU(Σ sol_math / 每步实测) | 95.90% |
| MBU(Σ sol_mem / 每步实测)  | 33.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **731.36** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 565.410 | 54.3% | 1 |
| MoE 计算 | 381.075 | 36.6% | 1 |
| GEMM | 53.044 | 5.1% | 4 |
| Elementwise / Norm | 41.258 | 4.0% | 4 |
| **合计** | **1040.788** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `1,978,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 6703.841 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6669.679 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 287.719 ms |
| MFU(Σ sol_math / 每步实测) | 99.49% |
| MBU(Σ sol_mem / 每步实测)  | 4.29% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **731.36** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3778.317 | 56.4% | 1 |
| MoE 计算 | 2546.509 | 38.0% | 1 |
| GEMM | 345.304 | 5.2% | 4 |
| Elementwise / Norm | 33.711 | 0.5% | 4 |
| **合计** | **6703.841** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `296,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 282.752 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 264.771 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 94.070 ms |
| MFU(Σ sol_math / 每步实测) | 93.64% |
| MBU(Σ sol_mem / 每步实测)  | 33.27% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 178.967 | 63.3% | 1 |
| MoE 计算 | 74.882 | 26.5% | 1 |
| Elementwise / Norm | 17.277 | 6.1% | 4 |
| GEMM | 11.626 | 4.1% | 4 |
| **合计** | **282.752** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,066,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,033,000,000,000,000` |
| `attn_tc_flops` | `5,033,000,000,000,000` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 284.489 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 266.518 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 94.070 ms |
| MFU(Σ sol_math / 每步实测) | 93.68% |
| MBU(Σ sol_mem / 每步实测)  | 33.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 185.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 180.148 | 63.3% | 1 |
| MoE 计算 | 75.377 | 26.5% | 1 |
| Elementwise / Norm | 17.277 | 6.1% | 4 |
| GEMM | 11.687 | 4.1% | 4 |
| **合计** | **284.489** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `5,000,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 4294.691 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4130.178 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1365.334 ms |
| MFU(Σ sol_math / 每步实测) | 96.17% |
| MBU(Σ sol_mem / 每步实测)  | 31.79% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **731.36** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2339.711 | 54.5% | 1 |
| MoE 计算 | 1576.918 | 36.7% | 1 |
| GEMM | 218.091 | 5.1% | 4 |
| Elementwise / Norm | 159.972 | 3.7% | 4 |
| **合计** | **4294.691** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `478,000,000,000,000` |
| `indexer_fp8_tc_flops` | `478,000,000,000,000` |
| `attn_tc_flops` | `478,000,000,000,000` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 257.401 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 223.743 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 94.070 ms |
| MFU(Σ sol_math / 每步实测) | 86.92% |
| MBU(Σ sol_mem / 每步实测)  | 36.55% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 277.5  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 165.639 | 64.4% | 1 |
| MoE 计算 | 65.938 | 25.6% | 1 |
| Elementwise / Norm | 17.277 | 6.7% | 4 |
| GEMM | 8.547 | 3.3% | 4 |
| **合计** | **257.401** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `15,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `5,000,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 1753.631 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1665.161 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 470.351 ms |
| MFU(Σ sol_math / 每步实测) | 94.96% |
| MBU(Σ sol_mem / 每步实测)  | 26.82% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1125.927 | 64.2% | 1 |
| MoE 计算 | 471.104 | 26.9% | 1 |
| Elementwise / Norm | 86.385 | 4.9% | 4 |
| GEMM | 70.215 | 4.0% | 4 |
| **合计** | **1753.631** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,600,000,000,000,000` |
| `indexer_fp8_tc_flops` | `800,000,000,000,000` |
| `attn_tc_flops` | `800,000,000,000,000` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 4889.051 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4862.623 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 222.575 ms |
| MFU(Σ sol_math / 每步实测) | 99.46% |
| MBU(Σ sol_mem / 每步实测)  | 4.55% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **731.36** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2754.635 | 56.3% | 1 |
| MoE 计算 | 1856.568 | 38.0% | 1 |
| GEMM | 251.769 | 5.1% | 4 |
| Elementwise / Norm | 26.078 | 0.5% | 4 |
| **合计** | **4889.051** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `406,000,000,000,000` |
| `indexer_fp8_tc_flops` | `406,000,000,000,000` |
| `attn_tc_flops` | `406,000,000,000,000` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 3129.938 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2986.743 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1170.286 ms |
| MFU(Σ sol_math / 每步实测) | 95.42% |
| MBU(Σ sol_mem / 每步实测)  | 37.39% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **731.36** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1691.954 | 54.1% | 1 |
| MoE 计算 | 1140.343 | 36.4% | 1 |
| GEMM | 160.522 | 5.1% | 4 |
| Elementwise / Norm | 137.118 | 4.4% | 4 |
| **合计** | **3129.938** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `661,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 2531.580 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2427.332 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 559.942 ms |
| MFU(Σ sol_math / 每步实测) | 95.88% |
| MBU(Σ sol_mem / 每步实测)  | 22.12% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1640.695 | 64.8% | 1 |
| MoE 计算 | 686.491 | 27.1% | 1 |
| Elementwise / Norm | 102.839 | 4.1% | 4 |
| GEMM | 101.556 | 4.0% | 4 |
| **合计** | **2531.580** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,098,000,000,000,000` |
| `indexer_fp8_tc_flops` | `549,000,000,000,000` |
| `attn_tc_flops` | `549,000,000,000,000` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 3129.938 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2986.743 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1170.286 ms |
| MFU(Σ sol_math / 每步实测) | 95.42% |
| MBU(Σ sol_mem / 每步实测)  | 37.39% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **731.36** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1691.954 | 54.1% | 1 |
| MoE 计算 | 1140.343 | 36.4% | 1 |
| GEMM | 160.522 | 5.1% | 4 |
| Elementwise / Norm | 137.118 | 4.4% | 4 |
| **合计** | **3129.938** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `661,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 1667.131 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1589.291 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 418.090 ms |
| MFU(Σ sol_math / 每步实测) | 95.33% |
| MBU(Σ sol_mem / 每步实测)  | 25.08% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1074.561 | 64.5% | 1 |
| MoE 计算 | 449.205 | 26.9% | 1 |
| Elementwise / Norm | 76.786 | 4.6% | 4 |
| GEMM | 66.578 | 4.0% | 4 |
| **合计** | **1667.131** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,678,000,000,000,000` |
| `indexer_fp8_tc_flops` | `838,000,000,000,000` |
| `attn_tc_flops` | `838,000,000,000,000` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 1422.630 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1333.128 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 471.235 ms |
| MFU(Σ sol_math / 每步实测) | 93.71% |
| MBU(Σ sol_mem / 每步实测)  | 33.12% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 900.741 | 63.3% | 1 |
| MoE 计算 | 376.883 | 26.5% | 1 |
| Elementwise / Norm | 86.547 | 6.1% | 4 |
| GEMM | 58.459 | 4.1% | 4 |
| **合计** | **1422.630** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `2,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,000,000,000,000,000` |
| `attn_tc_flops` | `1,000,000,000,000,000` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`vera_rubin`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 80.708 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 12.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 65.149 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 34.207 ms |
| MFU(Σ sol_math / 每步实测) | 80.72% |
| MBU(Σ sol_mem / 每步实测)  | 42.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 47.740 | 59.2% | 1 |
| MoE 计算 | 23.978 | 29.7% | 1 |
| Elementwise / Norm | 6.283 | 7.8% | 4 |
| GEMM | 2.708 | 3.4% | 4 |
| **合计** | **80.708** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `50,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `17,500,000,000,000,000` |
| `attn_tc_flops` | `17,500,000,000,000,000` |
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |
| `tc_flops_float16` | `8,750,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h20_96gb | b300_sxm | h100_sxm | gb200 | h800_sxm | rtx4090 | b200_sxm | l20 | gb300 | mi355x | h200_sxm | rtx4090_48gb | rtx5090 | mi308x | ascend_950pr | vera_rubin | rtx_pro_5000 | rtx_pro_6000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 288 GiB | 80 GiB | 185 GiB | 80 GiB | 24 GiB | 180 GiB | 48 GiB | 278 GiB | 288 GiB | 141 GiB | 48 GiB | 32 GiB | 192 GiB | 128 GiB | 288 GiB | 72 GiB | 96 GiB | h20_96gb=0.68×, b300_sxm=2.04×, h100_sxm=0.57×, gb200=1.31×, h800_sxm=0.57×, rtx4090=0.17×, b200_sxm=1.28×, l20=0.34×, gb300=1.97×, mi355x=2.04×, h200_sxm=1.00×, rtx4090_48gb=0.34×, rtx5090=0.23×, mi308x=1.36×, ascend_950pr=0.91×, vera_rubin=2.04×, rtx_pro_5000=0.51×, rtx_pro_6000=0.68× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 3.4 TB/s | 1.0 TB/s | 8.0 TB/s | 0.9 TB/s | 8.0 TB/s | 8.0 TB/s | 4.8 TB/s | 1.0 TB/s | 1.8 TB/s | 5.3 TB/s | 1.6 TB/s | 22.0 TB/s | 1.3 TB/s | 1.6 TB/s | h20_96gb=1.00×, b300_sxm=1.95×, h100_sxm=0.82×, gb200=1.95×, h800_sxm=0.82×, rtx4090=0.25×, b200_sxm=1.95×, l20=0.21×, gb300=1.95×, mi355x=1.95×, h200_sxm=1.17×, rtx4090_48gb=0.25×, rtx5090=0.44×, mi308x=1.29×, ascend_950pr=0.39×, vera_rubin=5.37×, rtx_pro_5000=0.33×, rtx_pro_6000=0.39× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 330 TFLOPS | 2250 TFLOPS | 239 TFLOPS | 2500 TFLOPS | 2517 TFLOPS | 989 TFLOPS | 330 TFLOPS | 419 TFLOPS | 203 TFLOPS | 425 TFLOPS | 8750 TFLOPS | 274 TFLOPS | 468 TFLOPS | h20_96gb=1.00×, b300_sxm=15.20×, h100_sxm=6.68×, gb200=16.89×, h800_sxm=6.68×, rtx4090=2.23×, b200_sxm=15.20×, l20=1.61×, gb300=16.89×, mi355x=17.00×, h200_sxm=6.68×, rtx4090_48gb=2.23×, rtx5090=2.83×, mi308x=1.37×, ascend_950pr=2.87×, vera_rubin=59.12×, rtx_pro_5000=1.85×, rtx_pro_6000=3.16× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 1979 TFLOPS | 661 TFLOPS | 4500 TFLOPS | 478 TFLOPS | 5000 TFLOPS | 5033 TFLOPS | 1978 TFLOPS | 661 TFLOPS | 838 TFLOPS | 406 TFLOPS | 800 TFLOPS | 17500 TFLOPS | 549 TFLOPS | 1000 TFLOPS | h20_96gb=1.00×, b300_sxm=15.20×, h100_sxm=6.68×, gb200=16.89×, h800_sxm=6.69×, rtx4090=2.23×, b200_sxm=15.20×, l20=1.61×, gb300=16.89×, mi355x=17.00×, h200_sxm=6.68×, rtx4090_48gb=2.23×, rtx5090=2.83×, mi308x=1.37×, ascend_950pr=2.70×, vera_rubin=59.12×, rtx_pro_5000=1.85×, rtx_pro_6000=3.38× |
| FP4 TFLOPS | — | — | 13125 TFLOPS | — | 10000 TFLOPS | — | — | 9000 TFLOPS | — | 15000 TFLOPS | 10066 TFLOPS | — | — | 1678 TFLOPS | — | 1600 TFLOPS | 50000 TFLOPS | 1098 TFLOPS | 2000 TFLOPS | h20_96gb=—, b300_sxm=—, h100_sxm=—, gb200=—, h800_sxm=—, rtx4090=—, b200_sxm=—, l20=—, gb300=—, mi355x=—, h200_sxm=—, rtx4090_48gb=—, rtx5090=—, mi308x=—, ascend_950pr=—, vera_rubin=—, rtx_pro_5000=—, rtx_pro_6000=— |
| TDP | 400 W | 500 W | 1400 W | 700 W | 1200 W | 700 W | 450 W | 1000 W | 275 W | 1400 W | 750 W | 700 W | 450 W | 575 W | 650 W | 600 W | 1600 W | 250 W | 600 W | h20_96gb=1.25×, b300_sxm=3.50×, h100_sxm=1.75×, gb200=3.00×, h800_sxm=1.75×, rtx4090=1.12×, b200_sxm=2.50×, l20=0.69×, gb300=3.50×, mi355x=1.88×, h200_sxm=1.75×, rtx4090_48gb=1.12×, rtx5090=1.44×, mi308x=1.62×, ascend_950pr=1.50×, vera_rubin=4.00×, rtx_pro_5000=0.62×, rtx_pro_6000=1.50× |
| SM 架构版本 | 90 | 90 | 103 | 90 | 100 | 90 | 89 | 100 | 89 | 103 | 0 | 90 | 89 | 100 | 0 | 0 | 110 | 100 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 200 GB/s | 28 GB/s | 900 GB/s | 25 GB/s | 900 GB/s | 538 GB/s | 450 GB/s | 28 GB/s | 48 GB/s | 448 GB/s | 150 GB/s | 1800 GB/s | 48 GB/s | 48 GB/s | h20_96gb=1.00×, b300_sxm=2.00×, h100_sxm=1.00×, gb200=2.00×, h800_sxm=0.44×, rtx4090=0.06×, b200_sxm=2.00×, l20=0.06×, gb300=2.00×, mi355x=1.19×, h200_sxm=1.00×, rtx4090_48gb=0.06×, rtx5090=0.11×, mi308x=1.00×, ascend_950pr=0.33×, vera_rubin=4.00×, rtx_pro_5000=0.11×, rtx_pro_6000=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 50 GB/s | 50 GB/s | h20_96gb=1.00×, b300_sxm=2.00×, h100_sxm=1.00×, gb200=18.00×, h800_sxm=1.00×, rtx4090=1.00×, b200_sxm=2.00×, l20=1.00×, gb300=18.00×, mi355x=1.00×, h200_sxm=1.00×, rtx4090_48gb=1.00×, rtx5090=1.00×, mi308x=1.00×, ascend_950pr=1.00×, vera_rubin=36.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | nvswitch | pcie | nvswitch | fullmesh | nvswitch | pcie | pcie | fullmesh | fullmesh | nvswitch | pcie | pcie | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | h20_96gb=1.00×, b300_sxm=2.00×, h100_sxm=1.00×, gb200=1.00×, h800_sxm=1.00×, rtx4090=0.50×, b200_sxm=2.00×, l20=0.50×, gb300=1.00×, mi355x=1.00×, h200_sxm=1.00×, rtx4090_48gb=0.50×, rtx5090=1.00×, mi308x=1.00×, ascend_950pr=1.00×, vera_rubin=2.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00× |

## 端到端对比

| 指标 | h20 | h20_96gb | b300_sxm | h100_sxm | gb200 | h800_sxm | rtx4090 | b200_sxm | l20 | gb300 | mi355x | h200_sxm | rtx4090_48gb | rtx5090 | mi308x | ascend_950pr | vera_rubin | rtx_pro_5000 | rtx_pro_6000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| TTFT | 15617.730 ms | 15617.730 ms | 683.365 ms | 2411.730 ms | 699.572 ms | 2410.558 ms | 7247.626 ms | 772.990 ms | 9955.747 ms | 614.021 ms | 695.240 ms | 2384.960 ms | 7247.626 ms | 4114.005 ms | 11389.348 ms | 4323.808 ms | 180.904 ms | 6253.568 ms | 3498.227 ms | h20_96gb=1.00×, b300_sxm=0.04×, h100_sxm=0.15×, gb200=0.04×, h800_sxm=0.15×, rtx4090=0.46×, b200_sxm=0.05×, l20=0.64×, gb300=0.04×, mi355x=0.04×, h200_sxm=0.15×, rtx4090_48gb=0.46×, rtx5090=0.26×, mi308x=0.73×, ascend_950pr=0.28×, vera_rubin=0.01×, rtx_pro_5000=0.40×, rtx_pro_6000=0.22×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20_96gb=—, b300_sxm=—, h100_sxm=—, gb200=—, h800_sxm=—, rtx4090=—, b200_sxm=—, l20=—, gb300=—, mi355x=—, h200_sxm=—, rtx4090_48gb=—, rtx5090=—, mi308x=—, ascend_950pr=—, vera_rubin=—, rtx_pro_5000=—, rtx_pro_6000=—  (越低越好) |
| tokens/s/gpu | 0.064 | 0.064 | 1.463 | 0.415 | 1.429 | 0.415 | 0.138 | 1.294 | 0.100 | 1.629 | 1.438 | 0.419 | 0.138 | 0.243 | 0.088 | 0.231 | 5.528 | 0.160 | 0.286 | h20_96gb=1.00×, b300_sxm=22.86×, h100_sxm=6.48×, gb200=22.33×, h800_sxm=6.48×, rtx4090=2.16×, b200_sxm=20.22×, l20=1.56×, gb300=25.45×, mi355x=22.47×, h200_sxm=6.55×, rtx4090_48gb=2.16×, rtx5090=3.80×, mi308x=1.38×, ascend_950pr=3.61×, vera_rubin=86.37×, rtx_pro_5000=2.50×, rtx_pro_6000=4.47×  (越高越好) |
| Σ sol_math(SDK 口径) | 15549.856 ms | 15549.856 ms | 648.039 ms | 2326.975 ms | 663.898 ms | 2325.804 ms | 6963.361 ms | 737.664 ms | 9629.200 ms | 578.347 ms | 659.545 ms | 2326.975 ms | 6963.361 ms | 3959.379 ms | 11336.841 ms | 4148.207 ms | 167.686 ms | 6046.481 ms | 3320.563 ms | h20_96gb=1.00×, b300_sxm=0.04×, h100_sxm=0.15×, gb200=0.04×, h800_sxm=0.15×, rtx4090=0.45×, b200_sxm=0.05×, l20=0.62×, gb300=0.04×, mi355x=0.04×, h200_sxm=0.15×, rtx4090_48gb=0.45×, rtx5090=0.25×, mi308x=0.73×, ascend_950pr=0.27×, vera_rubin=0.01×, rtx_pro_5000=0.39×, rtx_pro_6000=0.21×  (越低越好) |
| Σ sol_mem(SDK 口径) | 385.876 ms | 385.876 ms | 133.054 ms | 472.266 ms | 133.054 ms | 472.266 ms | 1569.534 ms | 133.054 ms | 1831.123 ms | 133.054 ms | 133.054 ms | 329.602 ms | 1569.534 ms | 591.350 ms | 298.508 ms | 665.268 ms | 48.383 ms | 791.986 ms | 666.518 ms | h20_96gb=1.00×, b300_sxm=0.34×, h100_sxm=1.22×, gb200=0.34×, h800_sxm=1.22×, rtx4090=4.07×, b200_sxm=0.34×, l20=4.75×, gb300=0.34×, mi355x=0.34×, h200_sxm=0.85×, rtx4090_48gb=4.07×, rtx5090=1.53×, mi308x=0.77×, ascend_950pr=1.72×, vera_rubin=0.13×, rtx_pro_5000=2.05×, rtx_pro_6000=1.73×  (越低越好) |
| MFU | 99.57 % | 99.57 % | 94.83 % | 96.49 % | 94.90 % | 96.48 % | 96.08 % | 95.43 % | 96.72 % | 94.19 % | 94.87 % | 97.57 % | 96.08 % | 96.24 % | 99.54 % | 95.94 % | 92.69 % | 96.69 % | 94.92 % | h20_96gb=1.00×, b300_sxm=0.95×, h100_sxm=0.97×, gb200=0.95×, h800_sxm=0.97×, rtx4090=0.96×, b200_sxm=0.96×, l20=0.97×, gb300=0.95×, mi355x=0.95×, h200_sxm=0.98×, rtx4090_48gb=0.96×, rtx5090=0.97×, mi308x=1.00×, ascend_950pr=0.96×, vera_rubin=0.93×, rtx_pro_5000=0.97×, rtx_pro_6000=0.95×  (越高越好) |
| MBU | 2.47 % | 2.47 % | 19.47 % | 19.58 % | 19.02 % | 19.59 % | 21.66 % | 17.21 % | 18.39 % | 21.67 % | 19.14 % | 13.82 % | 21.66 % | 14.37 % | 2.62 % | 15.39 % | 26.75 % | 12.66 % | 19.05 % | h20_96gb=1.00×, b300_sxm=7.88×, h100_sxm=7.93×, gb200=7.70×, h800_sxm=7.93×, rtx4090=8.76×, b200_sxm=6.97×, l20=7.44×, gb300=8.77×, mi355x=7.75×, h200_sxm=5.59×, rtx4090_48gb=8.76×, rtx5090=5.82×, mi308x=1.06×, ascend_950pr=6.23×, vera_rubin=10.82×, rtx_pro_5000=5.13×, rtx_pro_6000=7.71×  (越高越好) |
| 显存合计 / 容量 | 750.0 / 141 GiB (❌ OOM) | 750.0 / 96 GiB (❌ OOM) | 441.7 / 288 GiB (❌ OOM) | 750.0 / 80 GiB (❌ OOM) | 441.7 / 185 GiB (❌ OOM) | 750.0 / 80 GiB (❌ OOM) | 750.0 / 24 GiB (❌ OOM) | 441.7 / 180 GiB (❌ OOM) | 750.0 / 48 GiB (❌ OOM) | 441.7 / 278 GiB (❌ OOM) | 441.7 / 288 GiB (❌ OOM) | 750.0 / 141 GiB (❌ OOM) | 750.0 / 48 GiB (❌ OOM) | 441.7 / 32 GiB (❌ OOM) | 750.0 / 192 GiB (❌ OOM) | 441.7 / 128 GiB (❌ OOM) | 441.7 / 288 GiB (❌ OOM) | 441.7 / 72 GiB (❌ OOM) | 441.7 / 96 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | b300_sxm | h100_sxm | gb200 | h800_sxm | rtx4090 | b200_sxm | l20 | gb300 | mi355x | h200_sxm | rtx4090_48gb | rtx5090 | mi308x | ascend_950pr | vera_rubin | rtx_pro_5000 | rtx_pro_6000 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 9767.145 ms | 9767.145 ms | 515.332 ms | 1461.615 ms | 491.159 ms | 1460.877 ms | 4373.790 ms | 545.732 ms | 6048.274 ms | 462.140 ms | 487.938 ms | 1461.615 ms | 4373.790 ms | 2929.923 ms | 7120.874 ms | 3069.743 ms | 132.869 ms | 4473.214 ms | 2455.794 ms | 0.000 ms | 1.00× |
| MoE 计算 | 5093.019 ms | 5093.019 ms | 114.860 ms | 762.150 ms | 150.753 ms | 761.765 ms | 2280.686 ms | 167.504 ms | 3153.836 ms | 100.502 ms | 149.765 ms | 762.150 ms | 2280.686 ms | 898.411 ms | 3713.137 ms | 942.208 ms | 30.151 ms | 1372.981 ms | 753.767 ms | 0.000 ms | 1.00× |
| GEMM | 690.144 ms | 690.144 ms | 18.620 ms | 105.447 ms | 23.106 ms | 105.399 ms | 318.913 ms | 25.200 ms | 433.694 ms | 16.825 ms | 22.983 ms | 103.604 ms | 318.913 ms | 132.098 ms | 503.180 ms | 139.087 ms | 5.319 ms | 201.695 ms | 115.572 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 67.422 ms | 67.422 ms | 34.554 ms | 82.517 ms | 34.554 ms | 82.517 ms | 274.237 ms | 34.554 ms | 319.943 ms | 34.554 ms | 34.554 ms | 57.590 ms | 274.237 ms | 153.573 ms | 52.157 ms | 172.769 ms | 12.565 ms | 205.678 ms | 173.094 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.1**,`h20_96gb` = **0.1**,后者高 **1.00×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `h20_96gb` ms(占比) |
|---|---|---|
| Attention | 9767.145  (62.5%) | 9767.145  (62.5%) |
| MoE 计算 | 5093.019  (32.6%) | 5093.019  (32.6%) |
| GEMM | 690.144  (4.4%) | 690.144  (4.4%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **9767.15 ms**,占 63%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 9767.15 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **5093.02 ms**,占 33%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 5093.02 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 15617.730 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15549.856 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 385.876 ms |
| MFU(Σ sol_math / 每步实测) | 99.57% |
| MBU(Σ sol_mem / 每步实测)  | 2.47% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **750.00** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 9767.145 | 62.5% | 1 |
| MoE 计算 | 5093.019 | 32.6% | 1 |
| GEMM | 690.144 | 4.4% | 4 |
| Elementwise / Norm | 67.422 | 0.4% | 4 |
| **合计** | **15617.730** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `296,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 15617.730 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15549.856 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 385.876 ms |
| MFU(Σ sol_math / 每步实测) | 99.57% |
| MBU(Σ sol_mem / 每步实测)  | 2.47% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **750.00** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 9767.145 | 62.5% | 1 |
| MoE 计算 | 5093.019 | 32.6% | 1 |
| GEMM | 690.144 | 4.4% | 4 |
| Elementwise / Norm | 67.422 | 0.4% | 4 |
| **合计** | **15617.730** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `296,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 683.365 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 648.039 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 133.054 ms |
| MFU(Σ sol_math / 每步实测) | 94.83% |
| MBU(Σ sol_mem / 每步实测)  | 19.47% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 515.332 | 75.4% | 1 |
| MoE 计算 | 114.860 | 16.8% | 1 |
| Elementwise / Norm | 34.554 | 5.1% | 4 |
| GEMM | 18.620 | 2.7% | 4 |
| **合计** | **683.365** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `13,125,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `4,500,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 2411.730 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2326.975 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 472.266 ms |
| MFU(Σ sol_math / 每步实测) | 96.49% |
| MBU(Σ sol_mem / 每步实测)  | 19.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **750.00** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1461.615 | 60.6% | 1 |
| MoE 计算 | 762.150 | 31.6% | 1 |
| GEMM | 105.447 | 4.4% | 4 |
| Elementwise / Norm | 82.517 | 3.4% | 4 |
| **合计** | **2411.730** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `1,978,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 699.572 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 663.898 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 133.054 ms |
| MFU(Σ sol_math / 每步实测) | 94.90% |
| MBU(Σ sol_mem / 每步实测)  | 19.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 185.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 491.159 | 70.2% | 1 |
| MoE 计算 | 150.753 | 21.5% | 1 |
| Elementwise / Norm | 34.554 | 4.9% | 4 |
| GEMM | 23.106 | 3.3% | 4 |
| **合计** | **699.572** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `5,000,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 2410.558 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2325.804 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 472.266 ms |
| MFU(Σ sol_math / 每步实测) | 96.48% |
| MBU(Σ sol_mem / 每步实测)  | 19.59% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **750.00** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1460.877 | 60.6% | 1 |
| MoE 计算 | 761.765 | 31.6% | 1 |
| GEMM | 105.399 | 4.4% | 4 |
| Elementwise / Norm | 82.517 | 3.4% | 4 |
| **合计** | **2410.558** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,979,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,979,000,000,000,000` |
| `attn_tc_flops` | `1,979,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 7247.626 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6963.361 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1569.534 ms |
| MFU(Σ sol_math / 每步实测) | 96.08% |
| MBU(Σ sol_mem / 每步实测)  | 21.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **750.00** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 4373.790 | 60.3% | 1 |
| MoE 计算 | 2280.686 | 31.5% | 1 |
| GEMM | 318.913 | 4.4% | 4 |
| Elementwise / Norm | 274.237 | 3.8% | 4 |
| **合计** | **7247.626** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `661,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 772.990 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 737.664 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 133.054 ms |
| MFU(Σ sol_math / 每步实测) | 95.43% |
| MBU(Σ sol_mem / 每步实测)  | 17.21% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 180.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 545.732 | 70.6% | 1 |
| MoE 计算 | 167.504 | 21.7% | 1 |
| Elementwise / Norm | 34.554 | 4.5% | 4 |
| GEMM | 25.200 | 3.3% | 4 |
| **合计** | **772.990** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `9,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `4,500,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 9955.747 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9629.200 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1831.123 ms |
| MFU(Σ sol_math / 每步实测) | 96.72% |
| MBU(Σ sol_mem / 每步实测)  | 18.39% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **750.00** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 6048.274 | 60.8% | 1 |
| MoE 计算 | 3153.836 | 31.7% | 1 |
| GEMM | 433.694 | 4.4% | 4 |
| Elementwise / Norm | 319.943 | 3.2% | 4 |
| **合计** | **9955.747** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `478,000,000,000,000` |
| `indexer_fp8_tc_flops` | `478,000,000,000,000` |
| `attn_tc_flops` | `478,000,000,000,000` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 614.021 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 578.347 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 133.054 ms |
| MFU(Σ sol_math / 每步实测) | 94.19% |
| MBU(Σ sol_mem / 每步实测)  | 21.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 277.5  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 462.140 | 75.3% | 1 |
| MoE 计算 | 100.502 | 16.4% | 1 |
| Elementwise / Norm | 34.554 | 5.6% | 4 |
| GEMM | 16.825 | 2.7% | 4 |
| **合计** | **614.021** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `15,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `5,000,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 695.240 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 659.545 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 133.054 ms |
| MFU(Σ sol_math / 每步实测) | 94.87% |
| MBU(Σ sol_mem / 每步实测)  | 19.14% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 487.938 | 70.2% | 1 |
| MoE 计算 | 149.765 | 21.5% | 1 |
| Elementwise / Norm | 34.554 | 5.0% | 4 |
| GEMM | 22.983 | 3.3% | 4 |
| **合计** | **695.240** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,066,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,033,000,000,000,000` |
| `attn_tc_flops` | `5,033,000,000,000,000` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 2384.960 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2326.975 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 329.602 ms |
| MFU(Σ sol_math / 每步实测) | 97.57% |
| MBU(Σ sol_mem / 每步实测)  | 13.82% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **750.00** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1461.615 | 61.3% | 1 |
| MoE 计算 | 762.150 | 32.0% | 1 |
| GEMM | 103.604 | 4.3% | 4 |
| Elementwise / Norm | 57.590 | 2.4% | 4 |
| **合计** | **2384.960** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `1,978,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 7247.626 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6963.361 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1569.534 ms |
| MFU(Σ sol_math / 每步实测) | 96.08% |
| MBU(Σ sol_mem / 每步实测)  | 21.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **750.00** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 4373.790 | 60.3% | 1 |
| MoE 计算 | 2280.686 | 31.5% | 1 |
| GEMM | 318.913 | 4.4% | 4 |
| Elementwise / Norm | 274.237 | 3.8% | 4 |
| **合计** | **7247.626** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `661,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 4114.005 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3959.379 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 591.350 ms |
| MFU(Σ sol_math / 每步实测) | 96.24% |
| MBU(Σ sol_mem / 每步实测)  | 14.37% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2929.923 | 71.2% | 1 |
| MoE 计算 | 898.411 | 21.8% | 1 |
| Elementwise / Norm | 153.573 | 3.7% | 4 |
| GEMM | 132.098 | 3.2% | 4 |
| **合计** | **4114.005** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,678,000,000,000,000` |
| `indexer_fp8_tc_flops` | `838,000,000,000,000` |
| `attn_tc_flops` | `838,000,000,000,000` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 11389.348 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11336.841 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 298.508 ms |
| MFU(Σ sol_math / 每步实测) | 99.54% |
| MBU(Σ sol_mem / 每步实测)  | 2.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **750.00** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 7120.874 | 62.5% | 1 |
| MoE 计算 | 3713.137 | 32.6% | 1 |
| GEMM | 503.180 | 4.4% | 4 |
| Elementwise / Norm | 52.157 | 0.5% | 4 |
| **合计** | **11389.348** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `406,000,000,000,000` |
| `indexer_fp8_tc_flops` | `406,000,000,000,000` |
| `attn_tc_flops` | `406,000,000,000,000` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 4323.808 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4148.207 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 665.268 ms |
| MFU(Σ sol_math / 每步实测) | 95.94% |
| MBU(Σ sol_mem / 每步实测)  | 15.39% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3069.743 | 71.0% | 1 |
| MoE 计算 | 942.208 | 21.8% | 1 |
| Elementwise / Norm | 172.769 | 4.0% | 4 |
| GEMM | 139.087 | 3.2% | 4 |
| **合计** | **4323.808** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,600,000,000,000,000` |
| `indexer_fp8_tc_flops` | `800,000,000,000,000` |
| `attn_tc_flops` | `800,000,000,000,000` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`vera_rubin`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 180.904 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 5.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 167.686 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 48.383 ms |
| MFU(Σ sol_math / 每步实测) | 92.69% |
| MBU(Σ sol_mem / 每步实测)  | 26.75% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 132.869 | 73.4% | 1 |
| MoE 计算 | 30.151 | 16.7% | 1 |
| Elementwise / Norm | 12.565 | 6.9% | 4 |
| GEMM | 5.319 | 2.9% | 4 |
| **合计** | **180.904** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `50,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `17,500,000,000,000,000` |
| `attn_tc_flops` | `17,500,000,000,000,000` |
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |
| `tc_flops_float16` | `8,750,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 6253.568 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6046.481 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 791.986 ms |
| MFU(Σ sol_math / 每步实测) | 96.69% |
| MBU(Σ sol_mem / 每步实测)  | 12.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 4473.214 | 71.5% | 1 |
| MoE 计算 | 1372.981 | 22.0% | 1 |
| Elementwise / Norm | 205.678 | 3.3% | 4 |
| GEMM | 201.695 | 3.2% | 4 |
| **合计** | **6253.568** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,098,000,000,000,000` |
| `indexer_fp8_tc_flops` | `549,000,000,000,000` |
| `attn_tc_flops` | `549,000,000,000,000` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 3498.227 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3320.563 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 666.518 ms |
| MFU(Σ sol_math / 每步实测) | 94.92% |
| MBU(Σ sol_mem / 每步实测)  | 19.05% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2455.794 | 70.2% | 1 |
| MoE 计算 | 753.767 | 21.5% | 1 |
| Elementwise / Norm | 173.094 | 4.9% | 4 |
| GEMM | 115.572 | 3.3% | 4 |
| **合计** | **3498.227** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `2,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,000,000,000,000,000` |
| `attn_tc_flops` | `1,000,000,000,000,000` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20_96gb | h20 | h100_sxm | b300_sxm | rtx_pro_5000 | gb300 | gb200 | h800_sxm | rtx5090 | l20 | vera_rubin | b200_sxm | mi355x | rtx4090_48gb | ascend_950pr | rtx4090 | h200_sxm | mi308x | rtx_pro_6000 | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 96 GiB | 141 GiB | 80 GiB | 288 GiB | 72 GiB | 278 GiB | 185 GiB | 80 GiB | 32 GiB | 48 GiB | 288 GiB | 180 GiB | 288 GiB | 48 GiB | 128 GiB | 24 GiB | 141 GiB | 192 GiB | 96 GiB | h20=1.47×, h100_sxm=0.83×, b300_sxm=3.00×, rtx_pro_5000=0.75×, gb300=2.89×, gb200=1.93×, h800_sxm=0.83×, rtx5090=0.33×, l20=0.50×, vera_rubin=3.00×, b200_sxm=1.88×, mi355x=3.00×, rtx4090_48gb=0.50×, ascend_950pr=1.33×, rtx4090=0.25×, h200_sxm=1.47×, mi308x=2.00×, rtx_pro_6000=1.00× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 3.4 TB/s | 8.0 TB/s | 1.3 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 1.8 TB/s | 0.9 TB/s | 22.0 TB/s | 8.0 TB/s | 8.0 TB/s | 1.0 TB/s | 1.6 TB/s | 1.0 TB/s | 4.8 TB/s | 5.3 TB/s | 1.6 TB/s | h20=1.00×, h100_sxm=0.82×, b300_sxm=1.95×, rtx_pro_5000=0.33×, gb300=1.95×, gb200=1.95×, h800_sxm=0.82×, rtx5090=0.44×, l20=0.21×, vera_rubin=5.37×, b200_sxm=1.95×, mi355x=1.95×, rtx4090_48gb=0.25×, ascend_950pr=0.39×, rtx4090=0.25×, h200_sxm=1.17×, mi308x=1.29×, rtx_pro_6000=0.39× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 274 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 419 TFLOPS | 239 TFLOPS | 8750 TFLOPS | 2250 TFLOPS | 2517 TFLOPS | 330 TFLOPS | 425 TFLOPS | 330 TFLOPS | 989 TFLOPS | 203 TFLOPS | 468 TFLOPS | h20=1.00×, h100_sxm=6.68×, b300_sxm=15.20×, rtx_pro_5000=1.85×, gb300=16.89×, gb200=16.89×, h800_sxm=6.68×, rtx5090=2.83×, l20=1.61×, vera_rubin=59.12×, b200_sxm=15.20×, mi355x=17.00×, rtx4090_48gb=2.23×, ascend_950pr=2.87×, rtx4090=2.23×, h200_sxm=6.68×, mi308x=1.37×, rtx_pro_6000=3.16× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 549 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 1979 TFLOPS | 838 TFLOPS | 478 TFLOPS | 17500 TFLOPS | 4500 TFLOPS | 5033 TFLOPS | 661 TFLOPS | 800 TFLOPS | 661 TFLOPS | 1978 TFLOPS | 406 TFLOPS | 1000 TFLOPS | h20=1.00×, h100_sxm=6.68×, b300_sxm=15.20×, rtx_pro_5000=1.85×, gb300=16.89×, gb200=16.89×, h800_sxm=6.69×, rtx5090=2.83×, l20=1.61×, vera_rubin=59.12×, b200_sxm=15.20×, mi355x=17.00×, rtx4090_48gb=2.23×, ascend_950pr=2.70×, rtx4090=2.23×, h200_sxm=6.68×, mi308x=1.37×, rtx_pro_6000=3.38× |
| FP4 TFLOPS | — | — | — | 13125 TFLOPS | 1098 TFLOPS | 15000 TFLOPS | 10000 TFLOPS | — | 1678 TFLOPS | — | 50000 TFLOPS | 9000 TFLOPS | 10066 TFLOPS | — | 1600 TFLOPS | — | — | — | 2000 TFLOPS | h20=—, h100_sxm=—, b300_sxm=—, rtx_pro_5000=—, gb300=—, gb200=—, h800_sxm=—, rtx5090=—, l20=—, vera_rubin=—, b200_sxm=—, mi355x=—, rtx4090_48gb=—, ascend_950pr=—, rtx4090=—, h200_sxm=—, mi308x=—, rtx_pro_6000=— |
| TDP | 500 W | 400 W | 700 W | 1400 W | 250 W | 1400 W | 1200 W | 700 W | 575 W | 275 W | 1600 W | 1000 W | 750 W | 450 W | 600 W | 450 W | 700 W | 650 W | 600 W | h20=0.80×, h100_sxm=1.40×, b300_sxm=2.80×, rtx_pro_5000=0.50×, gb300=2.80×, gb200=2.40×, h800_sxm=1.40×, rtx5090=1.15×, l20=0.55×, vera_rubin=3.20×, b200_sxm=2.00×, mi355x=1.50×, rtx4090_48gb=0.90×, ascend_950pr=1.20×, rtx4090=0.90×, h200_sxm=1.40×, mi308x=1.30×, rtx_pro_6000=1.20× |
| SM 架构版本 | 90 | 90 | 90 | 103 | 100 | 103 | 100 | 90 | 100 | 89 | 110 | 100 | 0 | 89 | 0 | 89 | 90 | 0 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 450 GB/s | 900 GB/s | 48 GB/s | 900 GB/s | 900 GB/s | 200 GB/s | 48 GB/s | 25 GB/s | 1800 GB/s | 900 GB/s | 538 GB/s | 28 GB/s | 150 GB/s | 28 GB/s | 450 GB/s | 448 GB/s | 48 GB/s | h20=1.00×, h100_sxm=1.00×, b300_sxm=2.00×, rtx_pro_5000=0.11×, gb300=2.00×, gb200=2.00×, h800_sxm=0.44×, rtx5090=0.11×, l20=0.06×, vera_rubin=4.00×, b200_sxm=2.00×, mi355x=1.19×, rtx4090_48gb=0.06×, ascend_950pr=0.33×, rtx4090=0.06×, h200_sxm=1.00×, mi308x=1.00×, rtx_pro_6000=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | h20=1.00×, h100_sxm=1.00×, b300_sxm=2.00×, rtx_pro_5000=1.00×, gb300=18.00×, gb200=18.00×, h800_sxm=1.00×, rtx5090=1.00×, l20=1.00×, vera_rubin=36.00×, b200_sxm=2.00×, mi355x=1.00×, rtx4090_48gb=1.00×, ascend_950pr=1.00×, rtx4090=1.00×, h200_sxm=1.00×, mi308x=1.00×, rtx_pro_6000=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | pcie | nvswitch | nvswitch | nvswitch | pcie | pcie | nvswitch | nvswitch | fullmesh | pcie | fullmesh | pcie | nvswitch | fullmesh | pcie | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | h20=1.00×, h100_sxm=1.00×, b300_sxm=2.00×, rtx_pro_5000=1.00×, gb300=1.00×, gb200=1.00×, h800_sxm=1.00×, rtx5090=1.00×, l20=0.50×, vera_rubin=2.00×, b200_sxm=2.00×, mi355x=1.00×, rtx4090_48gb=0.50×, ascend_950pr=1.00×, rtx4090=0.50×, h200_sxm=1.00×, mi308x=1.00×, rtx_pro_6000=1.00× |

## 端到端对比

| 指标 | h20_96gb | h20 | h100_sxm | b300_sxm | rtx_pro_5000 | gb300 | gb200 | h800_sxm | rtx5090 | l20 | vera_rubin | b200_sxm | mi355x | rtx4090_48gb | ascend_950pr | rtx4090 | h200_sxm | mi308x | rtx_pro_6000 | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| TTFT | 1161.048 ms | 1161.048 ms | 411.920 ms | 104.947 ms | 720.728 ms | 101.566 ms | 105.684 ms | 411.864 ms | 511.772 ms | 1621.845 ms | 36.057 ms | 109.261 ms | 105.473 ms | 1327.873 ms | 560.771 ms | 1327.873 ms | 321.986 ms | 847.319 ms | 521.205 ms | h20=1.00×, h100_sxm=0.35×, b300_sxm=0.09×, rtx_pro_5000=0.62×, gb300=0.09×, gb200=0.09×, h800_sxm=0.35×, rtx5090=0.44×, l20=1.40×, vera_rubin=0.03×, b200_sxm=0.09×, mi355x=0.09×, rtx4090_48gb=1.14×, ascend_950pr=0.48×, rtx4090=1.14×, h200_sxm=0.28×, mi308x=0.73×, rtx_pro_6000=0.45×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20=—, h100_sxm=—, b300_sxm=—, rtx_pro_5000=—, gb300=—, gb200=—, h800_sxm=—, rtx5090=—, l20=—, vera_rubin=—, b200_sxm=—, mi355x=—, rtx4090_48gb=—, ascend_950pr=—, rtx4090=—, h200_sxm=—, mi308x=—, rtx_pro_6000=—  (越低越好) |
| tokens/s/gpu | 0.861 | 0.861 | 2.428 | 9.529 | 1.387 | 9.846 | 9.462 | 2.428 | 1.954 | 0.617 | 27.734 | 9.152 | 9.481 | 0.753 | 1.783 | 0.753 | 3.106 | 1.180 | 1.919 | h20=1.00×, h100_sxm=2.82×, b300_sxm=11.07×, rtx_pro_5000=1.61×, gb300=11.44×, gb200=10.99×, h800_sxm=2.82×, rtx5090=2.27×, l20=0.72×, vera_rubin=32.21×, b200_sxm=10.63×, mi355x=11.01×, rtx4090_48gb=0.87×, ascend_950pr=2.07×, rtx4090=0.87×, h200_sxm=3.61×, mi308x=1.37×, rtx_pro_6000=2.23×  (越高越好) |
| Σ sol_math(SDK 口径) | 712.792 ms | 712.792 ms | 106.667 ms | 23.461 ms | 238.222 ms | 20.810 ms | 26.156 ms | 106.613 ms | 155.951 ms | 441.394 ms | 6.098 ms | 29.063 ms | 25.985 ms | 319.195 ms | 163.405 ms | 319.195 ms | 106.667 ms | 519.671 ms | 130.850 ms | h20=1.00×, h100_sxm=0.15×, b300_sxm=0.03×, rtx_pro_5000=0.33×, gb300=0.03×, gb200=0.04×, h800_sxm=0.15×, rtx5090=0.22×, l20=0.62×, vera_rubin=0.01×, b200_sxm=0.04×, mi355x=0.04×, rtx4090_48gb=0.45×, ascend_950pr=0.23×, rtx4090=0.45×, h200_sxm=0.15×, mi308x=0.73×, rtx_pro_6000=0.18×  (越低越好) |
| Σ sol_mem(SDK 口径) | 201.832 ms | 201.832 ms | 247.018 ms | 59.960 ms | 356.904 ms | 59.960 ms | 59.960 ms | 247.018 ms | 266.488 ms | 957.768 ms | 21.804 ms | 59.960 ms | 59.960 ms | 820.944 ms | 299.799 ms | 820.944 ms | 172.398 ms | 156.134 ms | 300.362 ms | h20=1.00×, h100_sxm=1.22×, b300_sxm=0.30×, rtx_pro_5000=1.77×, gb300=0.30×, gb200=0.30×, h800_sxm=1.22×, rtx5090=1.32×, l20=4.75×, vera_rubin=0.11×, b200_sxm=0.30×, mi355x=0.30×, rtx4090_48gb=4.07×, ascend_950pr=1.49×, rtx4090=4.07×, h200_sxm=0.85×, mi308x=0.77×, rtx_pro_6000=1.49×  (越低越好) |
| MFU | 61.39 % | 61.39 % | 25.89 % | 22.36 % | 33.05 % | 20.49 % | 24.75 % | 25.89 % | 30.47 % | 27.22 % | 16.91 % | 26.60 % | 24.64 % | 24.04 % | 29.14 % | 24.04 % | 33.13 % | 61.33 % | 25.11 % | h20=1.00×, h100_sxm=0.42×, b300_sxm=0.36×, rtx_pro_5000=0.54×, gb300=0.33×, gb200=0.40×, h800_sxm=0.42×, rtx5090=0.50×, l20=0.44×, vera_rubin=0.28×, b200_sxm=0.43×, mi355x=0.40×, rtx4090_48gb=0.39×, ascend_950pr=0.47×, rtx4090=0.39×, h200_sxm=0.54×, mi308x=1.00×, rtx_pro_6000=0.41×  (越高越好) |
| MBU | 17.38 % | 17.38 % | 59.97 % | 57.13 % | 49.52 % | 59.04 % | 56.73 % | 59.98 % | 52.07 % | 59.05 % | 60.47 % | 54.88 % | 56.85 % | 61.82 % | 53.46 % | 61.82 % | 53.54 % | 18.43 % | 57.63 % | h20=1.00×, h100_sxm=3.45×, b300_sxm=3.29×, rtx_pro_5000=2.85×, gb300=3.40×, gb200=3.26×, h800_sxm=3.45×, rtx5090=3.00×, l20=3.40×, vera_rubin=3.48×, b200_sxm=3.16×, mi355x=3.27×, rtx4090_48gb=3.56×, ascend_950pr=3.08×, rtx4090=3.56×, h200_sxm=3.08×, mi308x=1.06×, rtx_pro_6000=3.32×  (越高越好) |
| 显存合计 / 容量 | 715.0 / 96 GiB (❌ OOM) | 715.0 / 141 GiB (❌ OOM) | 715.0 / 80 GiB (❌ OOM) | 406.7 / 288 GiB (❌ OOM) | 406.7 / 72 GiB (❌ OOM) | 406.7 / 278 GiB (❌ OOM) | 406.7 / 185 GiB (❌ OOM) | 715.0 / 80 GiB (❌ OOM) | 406.7 / 32 GiB (❌ OOM) | 715.0 / 48 GiB (❌ OOM) | 406.7 / 288 GiB (❌ OOM) | 406.7 / 180 GiB (❌ OOM) | 406.7 / 288 GiB (❌ OOM) | 715.0 / 48 GiB (❌ OOM) | 406.7 / 128 GiB (❌ OOM) | 715.0 / 24 GiB (❌ OOM) | 715.0 / 141 GiB (❌ OOM) | 715.0 / 192 GiB (❌ OOM) | 406.7 / 96 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | h20_96gb | h20 | h100_sxm | b300_sxm | rtx_pro_5000 | gb300 | gb200 | h800_sxm | rtx5090 | l20 | vera_rubin | b200_sxm | mi355x | rtx4090_48gb | ascend_950pr | rtx4090 | h200_sxm | mi308x | rtx_pro_6000 | 差值(vs h20_96gb) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 397.892 ms | 397.892 ms | 289.840 ms | 68.271 ms | 406.374 ms | 68.271 ms | 68.271 ms | 289.840 ms | 303.426 ms | 1123.799 ms | 24.826 ms | 68.271 ms | 68.271 ms | 963.256 ms | 341.354 ms | 963.256 ms | 202.284 ms | 290.089 ms | 341.995 ms | 0.000 ms | 1.00× |
| Attention | 702.722 ms | 702.722 ms | 105.160 ms | 30.332 ms | 279.773 ms | 27.092 ms | 30.719 ms | 105.106 ms | 183.211 ms | 435.158 ms | 7.844 ms | 34.132 ms | 30.518 ms | 314.683 ms | 191.994 ms | 314.683 ms | 105.160 ms | 512.329 ms | 153.596 ms | 0.000 ms | 1.00× |
| GEMM | 54.462 ms | 54.462 ms | 9.770 ms | 2.939 ms | 17.807 ms | 2.799 ms | 3.290 ms | 9.766 ms | 12.432 ms | 37.187 ms | 1.700 ms | 3.454 ms | 3.280 ms | 27.803 ms | 13.220 ms | 27.803 ms | 9.339 ms | 40.122 ms | 11.386 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 5.972 ms | 5.972 ms | 7.152 ms | 3.405 ms | 16.774 ms | 3.405 ms | 3.405 ms | 7.152 ms | 12.703 ms | 25.701 ms | 1.687 ms | 3.405 ms | 3.405 ms | 22.130 ms | 14.203 ms | 22.130 ms | 5.204 ms | 4.780 ms | 14.228 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **0.9**,`h20` = **0.9**,后者高 **1.00×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TTFT?

| 算子大类 | `h20_96gb` ms(占比) | `h20` ms(占比) |
|---|---|---|
| Attention | 702.722  (60.5%) | 702.722  (60.5%) |
| MoE 计算 | 397.892  (34.3%) | 397.892  (34.3%) |
| GEMM | 54.462  (4.7%) | 54.462  (4.7%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **702.72 ms**,占 61%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 702.72 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20_96gb` 耗 **397.89 ms**,占 34%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 397.89 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1161.048 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 712.792 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 201.832 ms |
| MFU(Σ sol_math / 每步实测) | 61.39% |
| MBU(Σ sol_mem / 每步实测)  | 17.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **715.05** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 702.722 | 60.5% | 1 |
| MoE 计算 | 397.892 | 34.3% | 1 |
| GEMM | 54.462 | 4.7% | 4 |
| Elementwise / Norm | 5.972 | 0.5% | 4 |
| **合计** | **1161.048** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `296,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.571269` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.727208` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.727208` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.571269` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1161.048 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 712.792 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 201.832 ms |
| MFU(Σ sol_math / 每步实测) | 61.39% |
| MBU(Σ sol_mem / 每步实测)  | 17.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **715.05** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 702.722 | 60.5% | 1 |
| MoE 计算 | 397.892 | 34.3% | 1 |
| GEMM | 54.462 | 4.7% | 4 |
| Elementwise / Norm | 5.972 | 0.5% | 4 |
| **合计** | **1161.048** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `296,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.571269` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.727208` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.727208` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.571269` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 411.920 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 106.667 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 247.018 ms |
| MFU(Σ sol_math / 每步实测) | 25.89% |
| MBU(Σ sol_mem / 每步实测)  | 59.97% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **715.05** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 289.840 | 70.4% | 1 |
| Attention | 105.160 | 25.5% | 1 |
| GEMM | 9.770 | 2.4% | 4 |
| Elementwise / Norm | 7.152 | 1.7% | 4 |
| **合计** | **411.920** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `1,978,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.602796` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.739517` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.739517` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.602796` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 104.947 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 9.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 23.461 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 59.960 ms |
| MFU(Σ sol_math / 每步实测) | 22.36% |
| MBU(Σ sol_mem / 每步实测)  | 57.13% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 68.271 | 65.1% | 1 |
| Attention | 30.332 | 28.9% | 1 |
| Elementwise / Norm | 3.405 | 3.2% | 4 |
| GEMM | 2.939 | 2.8% | 4 |
| **合计** | **104.947** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `13,125,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `4,500,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.449123` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.669281` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.669281` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.449123` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 720.728 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 238.222 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 356.904 ms |
| MFU(Σ sol_math / 每步实测) | 33.05% |
| MBU(Σ sol_mem / 每步实测)  | 49.52% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 406.374 | 56.4% | 1 |
| Attention | 279.773 | 38.8% | 1 |
| GEMM | 17.807 | 2.5% | 4 |
| Elementwise / Norm | 16.774 | 2.3% | 4 |
| **合计** | **720.728** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,098,000,000,000,000` |
| `indexer_fp8_tc_flops` | `549,000,000,000,000` |
| `attn_tc_flops` | `549,000,000,000,000` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.707182` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.774584` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.774584` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.707182` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 101.566 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 9.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 20.810 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 59.960 ms |
| MFU(Σ sol_math / 每步实测) | 20.49% |
| MBU(Σ sol_mem / 每步实测)  | 59.04% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 277.5  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 68.271 | 67.2% | 1 |
| Attention | 27.092 | 26.7% | 1 |
| Elementwise / Norm | 3.405 | 3.4% | 4 |
| GEMM | 2.799 | 2.8% | 4 |
| **合计** | **101.566** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `15,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `5,000,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.449123` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.669281` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.669281` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.449123` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 105.684 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 9.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 26.156 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 59.960 ms |
| MFU(Σ sol_math / 每步实测) | 24.75% |
| MBU(Σ sol_mem / 每步实测)  | 56.73% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 185.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 68.271 | 64.6% | 1 |
| Attention | 30.719 | 29.1% | 1 |
| Elementwise / Norm | 3.405 | 3.2% | 4 |
| GEMM | 3.290 | 3.1% | 4 |
| **合计** | **105.684** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `5,000,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.449123` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.669281` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.669281` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.449123` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 411.864 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 106.613 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 247.018 ms |
| MFU(Σ sol_math / 每步实测) | 25.89% |
| MBU(Σ sol_mem / 每步实测)  | 59.98% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **715.05** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 289.840 | 70.4% | 1 |
| Attention | 105.106 | 25.5% | 1 |
| GEMM | 9.766 | 2.4% | 4 |
| Elementwise / Norm | 7.152 | 1.7% | 4 |
| **合计** | **411.864** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,979,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,979,000,000,000,000` |
| `attn_tc_flops` | `1,979,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.602796` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.739517` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.739517` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.602796` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 511.772 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 155.951 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 266.488 ms |
| MFU(Σ sol_math / 每步实测) | 30.47% |
| MBU(Σ sol_mem / 每步实测)  | 52.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 303.426 | 59.3% | 1 |
| Attention | 183.211 | 35.8% | 1 |
| Elementwise / Norm | 12.703 | 2.5% | 4 |
| GEMM | 12.432 | 2.4% | 4 |
| **合计** | **511.772** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,678,000,000,000,000` |
| `indexer_fp8_tc_flops` | `838,000,000,000,000` |
| `attn_tc_flops` | `838,000,000,000,000` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.680399` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.766324` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.766324` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.680399` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1621.845 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 441.394 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 957.768 ms |
| MFU(Σ sol_math / 每步实测) | 27.22% |
| MBU(Σ sol_mem / 每步实测)  | 59.05% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **715.05** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1123.799 | 69.3% | 1 |
| Attention | 435.158 | 26.8% | 1 |
| GEMM | 37.187 | 2.3% | 4 |
| Elementwise / Norm | 25.701 | 1.6% | 4 |
| **合计** | **1621.845** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `478,000,000,000,000` |
| `indexer_fp8_tc_flops` | `478,000,000,000,000` |
| `attn_tc_flops` | `478,000,000,000,000` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.737752` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.783474` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.783474` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.737752` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`vera_rubin`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 36.057 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 27.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.098 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 21.804 ms |
| MFU(Σ sol_math / 每步实测) | 16.91% |
| MBU(Σ sol_mem / 每步实测)  | 60.47% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 24.826 | 68.9% | 1 |
| Attention | 7.844 | 21.8% | 1 |
| GEMM | 1.700 | 4.7% | 4 |
| Elementwise / Norm | 1.687 | 4.7% | 4 |
| **合计** | **36.057** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `50,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `17,500,000,000,000,000` |
| `attn_tc_flops` | `17,500,000,000,000,000` |
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |
| `tc_flops_float16` | `8,750,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.254094` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.520457` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.520457` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.254094` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 109.261 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 9.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 29.063 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 59.960 ms |
| MFU(Σ sol_math / 每步实测) | 26.60% |
| MBU(Σ sol_mem / 每步实测)  | 54.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 180.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 68.271 | 62.5% | 1 |
| Attention | 34.132 | 31.2% | 1 |
| GEMM | 3.454 | 3.2% | 4 |
| Elementwise / Norm | 3.405 | 3.1% | 4 |
| **合计** | **109.261** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `9,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `4,500,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.449123` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.669281` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.669281` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.449123` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 105.473 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 9.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 25.985 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 59.960 ms |
| MFU(Σ sol_math / 每步实测) | 24.64% |
| MBU(Σ sol_mem / 每步实测)  | 56.85% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 68.271 | 64.7% | 1 |
| Attention | 30.518 | 28.9% | 1 |
| Elementwise / Norm | 3.405 | 3.2% | 4 |
| GEMM | 3.280 | 3.1% | 4 |
| **合计** | **105.473** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,066,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,033,000,000,000,000` |
| `attn_tc_flops` | `5,033,000,000,000,000` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.449123` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.669281` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.669281` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.449123` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1327.873 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 319.195 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 820.944 ms |
| MFU(Σ sol_math / 每步实测) | 24.04% |
| MBU(Σ sol_mem / 每步实测)  | 61.82% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **715.05** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 963.256 | 72.5% | 1 |
| Attention | 314.683 | 23.7% | 1 |
| GEMM | 27.803 | 2.1% | 4 |
| Elementwise / Norm | 22.130 | 1.7% | 4 |
| **合计** | **1327.873** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `661,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.728307` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.780785` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.780785` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.728307` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 560.771 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 163.405 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 299.799 ms |
| MFU(Σ sol_math / 每步实测) | 29.14% |
| MBU(Σ sol_mem / 每步实测)  | 53.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 341.354 | 60.9% | 1 |
| Attention | 191.994 | 34.2% | 1 |
| Elementwise / Norm | 14.203 | 2.5% | 4 |
| GEMM | 13.220 | 2.4% | 4 |
| **合计** | **560.771** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,600,000,000,000,000` |
| `indexer_fp8_tc_flops` | `800,000,000,000,000` |
| `attn_tc_flops` | `800,000,000,000,000` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.691892` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.769925` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.769925` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.691892` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 1327.873 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 319.195 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 820.944 ms |
| MFU(Σ sol_math / 每步实测) | 24.04% |
| MBU(Σ sol_mem / 每步实测)  | 61.82% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **715.05** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 963.256 | 72.5% | 1 |
| Attention | 314.683 | 23.7% | 1 |
| GEMM | 27.803 | 2.1% | 4 |
| Elementwise / Norm | 22.130 | 1.7% | 4 |
| **合计** | **1327.873** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `661,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.728307` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.780785` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.780785` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.728307` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 321.986 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 106.667 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 172.398 ms |
| MFU(Σ sol_math / 每步实测) | 33.13% |
| MBU(Σ sol_mem / 每步实测)  | 53.54% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **715.05** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 202.284 | 62.8% | 1 |
| Attention | 105.160 | 32.7% | 1 |
| GEMM | 9.339 | 2.9% | 4 |
| Elementwise / Norm | 5.204 | 1.6% | 4 |
| **合计** | **321.986** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `1,978,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.544681` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.716084` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.716084` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.544681` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 847.319 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 519.671 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 156.134 ms |
| MFU(Σ sol_math / 每步实测) | 61.33% |
| MBU(Σ sol_mem / 每步实测)  | 18.43% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **715.05** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 512.329 | 60.5% | 1 |
| MoE 计算 | 290.089 | 34.2% | 1 |
| GEMM | 40.122 | 4.7% | 4 |
| Elementwise / Norm | 4.780 | 0.6% | 4 |
| **合计** | **847.319** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `406,000,000,000,000` |
| `indexer_fp8_tc_flops` | `406,000,000,000,000` |
| `attn_tc_flops` | `406,000,000,000,000` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.527156` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.708344` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.708344` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.527156` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 521.205 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 130.850 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 300.362 ms |
| MFU(Σ sol_math / 每步实测) | 25.11% |
| MBU(Σ sol_mem / 每步实测)  | 57.63% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 341.995 | 65.6% | 1 |
| Attention | 153.596 | 29.5% | 1 |
| Elementwise / Norm | 14.228 | 2.7% | 4 |
| GEMM | 11.386 | 2.2% | 4 |
| **合计** | **521.205** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `2,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,000,000,000,000,000` |
| `attn_tc_flops` | `1,000,000,000,000,000` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.692067` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.769979` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.769979` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.692067` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b300_sxm | h100_sxm | h20_96gb | gb300 | l20 | b200_sxm | gb200 | h200_sxm | ascend_950pr | h800_sxm | rtx5090 | rtx_pro_6000 | mi355x | rtx_pro_5000 | mi308x | rtx4090 | rtx4090_48gb | vera_rubin | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 288 GiB | 80 GiB | 96 GiB | 278 GiB | 48 GiB | 180 GiB | 185 GiB | 141 GiB | 128 GiB | 80 GiB | 32 GiB | 96 GiB | 288 GiB | 72 GiB | 192 GiB | 24 GiB | 48 GiB | 288 GiB | b300_sxm=2.04×, h100_sxm=0.57×, h20_96gb=0.68×, gb300=1.97×, l20=0.34×, b200_sxm=1.28×, gb200=1.31×, h200_sxm=1.00×, ascend_950pr=0.91×, h800_sxm=0.57×, rtx5090=0.23×, rtx_pro_6000=0.68×, mi355x=2.04×, rtx_pro_5000=0.51×, mi308x=1.36×, rtx4090=0.17×, rtx4090_48gb=0.34×, vera_rubin=2.04× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 3.4 TB/s | 4.1 TB/s | 8.0 TB/s | 0.9 TB/s | 8.0 TB/s | 8.0 TB/s | 4.8 TB/s | 1.6 TB/s | 3.4 TB/s | 1.8 TB/s | 1.6 TB/s | 8.0 TB/s | 1.3 TB/s | 5.3 TB/s | 1.0 TB/s | 1.0 TB/s | 22.0 TB/s | b300_sxm=1.95×, h100_sxm=0.82×, h20_96gb=1.00×, gb300=1.95×, l20=0.21×, b200_sxm=1.95×, gb200=1.95×, h200_sxm=1.17×, ascend_950pr=0.39×, h800_sxm=0.82×, rtx5090=0.44×, rtx_pro_6000=0.39×, mi355x=1.95×, rtx_pro_5000=0.33×, mi308x=1.29×, rtx4090=0.25×, rtx4090_48gb=0.25×, vera_rubin=5.37× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 239 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 425 TFLOPS | 989 TFLOPS | 419 TFLOPS | 468 TFLOPS | 2517 TFLOPS | 274 TFLOPS | 203 TFLOPS | 330 TFLOPS | 330 TFLOPS | 8750 TFLOPS | b300_sxm=15.20×, h100_sxm=6.68×, h20_96gb=1.00×, gb300=16.89×, l20=1.61×, b200_sxm=15.20×, gb200=16.89×, h200_sxm=6.68×, ascend_950pr=2.87×, h800_sxm=6.68×, rtx5090=2.83×, rtx_pro_6000=3.16×, mi355x=17.00×, rtx_pro_5000=1.85×, mi308x=1.37×, rtx4090=2.23×, rtx4090_48gb=2.23×, vera_rubin=59.12× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 478 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 1979 TFLOPS | 838 TFLOPS | 1000 TFLOPS | 5033 TFLOPS | 549 TFLOPS | 406 TFLOPS | 661 TFLOPS | 661 TFLOPS | 17500 TFLOPS | b300_sxm=15.20×, h100_sxm=6.68×, h20_96gb=1.00×, gb300=16.89×, l20=1.61×, b200_sxm=15.20×, gb200=16.89×, h200_sxm=6.68×, ascend_950pr=2.70×, h800_sxm=6.69×, rtx5090=2.83×, rtx_pro_6000=3.38×, mi355x=17.00×, rtx_pro_5000=1.85×, mi308x=1.37×, rtx4090=2.23×, rtx4090_48gb=2.23×, vera_rubin=59.12× |
| FP4 TFLOPS | — | 13125 TFLOPS | — | — | 15000 TFLOPS | — | 9000 TFLOPS | 10000 TFLOPS | — | 1600 TFLOPS | — | 1678 TFLOPS | 2000 TFLOPS | 10066 TFLOPS | 1098 TFLOPS | — | — | — | 50000 TFLOPS | b300_sxm=—, h100_sxm=—, h20_96gb=—, gb300=—, l20=—, b200_sxm=—, gb200=—, h200_sxm=—, ascend_950pr=—, h800_sxm=—, rtx5090=—, rtx_pro_6000=—, mi355x=—, rtx_pro_5000=—, mi308x=—, rtx4090=—, rtx4090_48gb=—, vera_rubin=— |
| TDP | 400 W | 1400 W | 700 W | 500 W | 1400 W | 275 W | 1000 W | 1200 W | 700 W | 600 W | 700 W | 575 W | 600 W | 750 W | 250 W | 650 W | 450 W | 450 W | 1600 W | b300_sxm=3.50×, h100_sxm=1.75×, h20_96gb=1.25×, gb300=3.50×, l20=0.69×, b200_sxm=2.50×, gb200=3.00×, h200_sxm=1.75×, ascend_950pr=1.50×, h800_sxm=1.75×, rtx5090=1.44×, rtx_pro_6000=1.50×, mi355x=1.88×, rtx_pro_5000=0.62×, mi308x=1.62×, rtx4090=1.12×, rtx4090_48gb=1.12×, vera_rubin=4.00× |
| SM 架构版本 | 90 | 103 | 90 | 90 | 103 | 89 | 100 | 100 | 90 | 0 | 90 | 100 | 100 | 0 | 100 | 0 | 89 | 89 | 110 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 4 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 450 GB/s | 450 GB/s | 900 GB/s | 25 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 150 GB/s | 200 GB/s | 48 GB/s | 48 GB/s | 538 GB/s | 48 GB/s | 448 GB/s | 28 GB/s | 28 GB/s | 1800 GB/s | b300_sxm=2.00×, h100_sxm=1.00×, h20_96gb=1.00×, gb300=2.00×, l20=0.06×, b200_sxm=2.00×, gb200=2.00×, h200_sxm=1.00×, ascend_950pr=0.33×, h800_sxm=0.44×, rtx5090=0.11×, rtx_pro_6000=0.11×, mi355x=1.19×, rtx_pro_5000=0.11×, mi308x=1.00×, rtx4090=0.06×, rtx4090_48gb=0.06×, vera_rubin=4.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | b300_sxm=2.00×, h100_sxm=1.00×, h20_96gb=1.00×, gb300=18.00×, l20=1.00×, b200_sxm=2.00×, gb200=18.00×, h200_sxm=1.00×, ascend_950pr=1.00×, h800_sxm=1.00×, rtx5090=1.00×, rtx_pro_6000=1.00×, mi355x=1.00×, rtx_pro_5000=1.00×, mi308x=1.00×, rtx4090=1.00×, rtx4090_48gb=1.00×, vera_rubin=36.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | pcie | pcie | fullmesh | pcie | fullmesh | pcie | pcie | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 128 GB/s | b300_sxm=2.00×, h100_sxm=1.00×, h20_96gb=1.00×, gb300=1.00×, l20=0.50×, b200_sxm=2.00×, gb200=1.00×, h200_sxm=1.00×, ascend_950pr=1.00×, h800_sxm=1.00×, rtx5090=1.00×, rtx_pro_6000=1.00×, mi355x=1.00×, rtx_pro_5000=1.00×, mi308x=1.00×, rtx4090=0.50×, rtx4090_48gb=0.50×, vera_rubin=2.00× |

## 端到端对比

| 指标 | h20 | b300_sxm | h100_sxm | h20_96gb | gb300 | l20 | b200_sxm | gb200 | h200_sxm | ascend_950pr | h800_sxm | rtx5090 | rtx_pro_6000 | mi355x | rtx_pro_5000 | mi308x | rtx4090 | rtx4090_48gb | vera_rubin | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| TTFT | 11214.244 ms | 487.238 ms | 1725.748 ms | 11214.244 ms | 447.466 ms | 7123.852 ms | 543.629 ms | 491.818 ms | 1708.864 ms | 3037.189 ms | 1724.906 ms | 2890.539 ms | 2454.549 ms | 488.761 ms | 4395.701 ms | 8177.995 ms | 5182.093 ms | 5182.093 ms | 138.565 ms | b300_sxm=0.04×, h100_sxm=0.15×, h20_96gb=1.00×, gb300=0.04×, l20=0.64×, b200_sxm=0.05×, gb200=0.04×, h200_sxm=0.15×, ascend_950pr=0.27×, h800_sxm=0.15×, rtx5090=0.26×, rtx_pro_6000=0.22×, mi355x=0.04×, rtx_pro_5000=0.39×, mi308x=0.73×, rtx4090=0.46×, rtx4090_48gb=0.46×, vera_rubin=0.01×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | b300_sxm=—, h100_sxm=—, h20_96gb=—, gb300=—, l20=—, b200_sxm=—, gb200=—, h200_sxm=—, ascend_950pr=—, h800_sxm=—, rtx5090=—, rtx_pro_6000=—, mi355x=—, rtx_pro_5000=—, mi308x=—, rtx4090=—, rtx4090_48gb=—, vera_rubin=—  (越低越好) |
| tokens/s/gpu | 0.089 | 2.052 | 0.579 | 0.089 | 2.235 | 0.140 | 1.839 | 2.033 | 0.585 | 0.329 | 0.580 | 0.346 | 0.407 | 2.046 | 0.227 | 0.122 | 0.193 | 0.193 | 7.217 | b300_sxm=23.06×, h100_sxm=6.51×, h20_96gb=1.00×, gb300=25.11×, l20=1.57×, b200_sxm=20.66×, gb200=22.84×, h200_sxm=6.57×, ascend_950pr=3.70×, h800_sxm=6.52×, rtx5090=3.89×, rtx_pro_6000=4.57×, mi355x=22.99×, rtx_pro_5000=2.55×, mi308x=1.37×, rtx4090=2.17×, rtx4090_48gb=2.17×, vera_rubin=81.09×  (越高越好) |
| Σ sol_math(SDK 口径) | 6669.679 ms | 251.319 ms | 998.091 ms | 6669.679 ms | 223.743 ms | 4130.178 ms | 296.131 ms | 266.518 ms | 998.091 ms | 1665.161 ms | 997.589 ms | 1589.291 ms | 1333.128 ms | 264.771 ms | 2427.332 ms | 4862.623 ms | 2986.743 ms | 2986.743 ms | 65.149 ms | b300_sxm=0.04×, h100_sxm=0.15×, h20_96gb=1.00×, gb300=0.03×, l20=0.62×, b200_sxm=0.04×, gb200=0.04×, h200_sxm=0.15×, ascend_950pr=0.25×, h800_sxm=0.15×, rtx5090=0.24×, rtx_pro_6000=0.20×, mi355x=0.04×, rtx_pro_5000=0.36×, mi308x=0.73×, rtx4090=0.45×, rtx4090_48gb=0.45×, vera_rubin=0.01×  (越低越好) |
| Σ sol_mem(SDK 口径) | 287.719 ms | 94.070 ms | 352.134 ms | 287.719 ms | 94.070 ms | 1365.334 ms | 94.070 ms | 94.070 ms | 245.760 ms | 470.351 ms | 352.134 ms | 418.090 ms | 471.235 ms | 94.070 ms | 559.942 ms | 222.575 ms | 1170.286 ms | 1170.286 ms | 34.207 ms | b300_sxm=0.33×, h100_sxm=1.22×, h20_96gb=1.00×, gb300=0.33×, l20=4.75×, b200_sxm=0.33×, gb200=0.33×, h200_sxm=0.85×, ascend_950pr=1.63×, h800_sxm=1.22×, rtx5090=1.45×, rtx_pro_6000=1.64×, mi355x=0.33×, rtx_pro_5000=1.95×, mi308x=0.77×, rtx4090=4.07×, rtx4090_48gb=4.07×, vera_rubin=0.12×  (越低越好) |
| MFU | 59.48 % | 51.58 % | 57.84 % | 59.48 % | 50.00 % | 57.98 % | 54.47 % | 54.19 % | 58.41 % | 54.83 % | 57.83 % | 54.98 % | 54.31 % | 54.17 % | 55.22 % | 59.46 % | 57.64 % | 57.64 % | 47.02 % | b300_sxm=0.87×, h100_sxm=0.97×, h20_96gb=1.00×, gb300=0.84×, l20=0.97×, b200_sxm=0.92×, gb200=0.91×, h200_sxm=0.98×, ascend_950pr=0.92×, h800_sxm=0.97×, rtx5090=0.92×, rtx_pro_6000=0.91×, mi355x=0.91×, rtx_pro_5000=0.93×, mi308x=1.00×, rtx4090=0.97×, rtx4090_48gb=0.97×, vera_rubin=0.79×  (越高越好) |
| MBU | 2.57 % | 19.31 % | 20.40 % | 2.57 % | 21.02 % | 19.17 % | 17.30 % | 19.13 % | 14.38 % | 15.49 % | 20.41 % | 14.46 % | 19.20 % | 19.25 % | 12.74 % | 2.72 % | 22.58 % | 22.58 % | 24.69 % | b300_sxm=7.53×, h100_sxm=7.95×, h20_96gb=1.00×, gb300=8.19×, l20=7.47×, b200_sxm=6.74×, gb200=7.46×, h200_sxm=5.61×, ascend_950pr=6.04×, h800_sxm=7.96×, rtx5090=5.64×, rtx_pro_6000=7.48×, mi355x=7.50×, rtx_pro_5000=4.96×, mi308x=1.06×, rtx4090=8.80×, rtx4090_48gb=8.80×, vera_rubin=9.62×  (越高越好) |
| 显存合计 / 容量 | 731.4 / 141 GiB (❌ OOM) | 423.0 / 288 GiB (❌ OOM) | 731.4 / 80 GiB (❌ OOM) | 731.4 / 96 GiB (❌ OOM) | 423.0 / 278 GiB (❌ OOM) | 731.4 / 48 GiB (❌ OOM) | 423.0 / 180 GiB (❌ OOM) | 423.0 / 185 GiB (❌ OOM) | 731.4 / 141 GiB (❌ OOM) | 423.0 / 128 GiB (❌ OOM) | 731.4 / 80 GiB (❌ OOM) | 423.0 / 32 GiB (❌ OOM) | 423.0 / 96 GiB (❌ OOM) | 423.0 / 288 GiB (❌ OOM) | 423.0 / 72 GiB (❌ OOM) | 731.4 / 192 GiB (❌ OOM) | 731.4 / 24 GiB (❌ OOM) | 731.4 / 48 GiB (❌ OOM) | 423.0 / 288 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | h20 | b300_sxm | h100_sxm | h20_96gb | gb300 | l20 | b200_sxm | gb200 | h200_sxm | ascend_950pr | h800_sxm | rtx5090 | rtx_pro_6000 | mi355x | rtx_pro_5000 | mi308x | rtx4090 | rtx4090_48gb | vera_rubin | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 7556.634 ms | 369.929 ms | 1130.821 ms | 7556.634 ms | 331.278 ms | 4679.422 ms | 400.330 ms | 360.297 ms | 1130.821 ms | 2251.854 ms | 1130.249 ms | 2149.122 ms | 1801.483 ms | 357.934 ms | 3281.390 ms | 5509.270 ms | 3383.909 ms | 3383.909 ms | 95.480 ms | -7186.705 ms | 0.05× |
| MoE 计算 | 3183.137 ms | 82.423 ms | 476.344 ms | 3183.137 ms | 82.423 ms | 1971.147 ms | 104.690 ms | 94.221 ms | 476.344 ms | 588.880 ms | 476.103 ms | 561.507 ms | 471.104 ms | 93.603 ms | 858.113 ms | 2320.710 ms | 1425.429 ms | 1425.429 ms | 29.972 ms | -3100.714 ms | 0.03× |
| GEMM | 431.630 ms | 12.585 ms | 66.305 ms | 431.630 ms | 11.463 ms | 272.613 ms | 16.308 ms | 14.999 ms | 65.001 ms | 87.769 ms | 66.275 ms | 83.222 ms | 73.073 ms | 14.922 ms | 126.945 ms | 314.712 ms | 200.653 ms | 200.653 ms | 4.555 ms | -419.045 ms | 0.03× |
| Elementwise / Norm | 42.844 ms | 22.301 ms | 52.278 ms | 42.844 ms | 22.301 ms | 200.669 ms | 22.301 ms | 22.301 ms | 36.699 ms | 108.686 ms | 52.278 ms | 96.688 ms | 108.889 ms | 22.301 ms | 129.254 ms | 33.303 ms | 172.103 ms | 172.103 ms | 8.558 ms | -20.543 ms | 0.52× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.1**,`b300_sxm` = **2.1**,后者高 **23.06×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| Attention | 7556.634  (67.4%) | 369.929  (75.9%) |
| MoE 计算 | 3183.137  (28.4%) | 82.423  (16.9%) |
| GEMM | 431.630  (3.8%) | 12.585  (2.6%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **7556.63 ms**,占 67%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 497.06 ms(省 7059.58 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **3183.14 ms**,占 28%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 209.38 ms(省 2973.76 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 11214.244 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6669.679 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 287.719 ms |
| MFU(Σ sol_math / 每步实测) | 59.48% |
| MBU(Σ sol_mem / 每步实测)  | 2.57% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **731.36** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 7556.634 | 67.4% | 1 |
| MoE 计算 | 3183.137 | 28.4% | 1 |
| GEMM | 431.630 | 3.8% | 4 |
| Elementwise / Norm | 42.844 | 0.4% | 4 |
| **合计** | **11214.244** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `296,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.761869` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.790114` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.790114` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.761869` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 487.238 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 251.319 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 94.070 ms |
| MFU(Σ sol_math / 每步实测) | 51.58% |
| MBU(Σ sol_mem / 每步实测)  | 19.31% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 369.929 | 75.9% | 1 |
| MoE 计算 | 82.423 | 16.9% | 1 |
| Elementwise / Norm | 22.301 | 4.6% | 4 |
| GEMM | 12.585 | 2.6% | 4 |
| **合计** | **487.238** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `13,125,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `4,500,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.728826` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.728826` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 1725.748 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 998.091 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 352.134 ms |
| MFU(Σ sol_math / 每步实测) | 57.84% |
| MBU(Σ sol_mem / 每步实测)  | 20.40% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **731.36** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1130.821 | 65.5% | 1 |
| MoE 计算 | 476.344 | 27.6% | 1 |
| GEMM | 66.305 | 3.8% | 4 |
| Elementwise / Norm | 52.278 | 3.0% | 4 |
| **合计** | **1725.748** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `1,978,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.76857` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791904` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.791904` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.76857` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 11214.244 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6669.679 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 287.719 ms |
| MFU(Σ sol_math / 每步实测) | 59.48% |
| MBU(Σ sol_mem / 每步实测)  | 2.57% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **731.36** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 7556.634 | 67.4% | 1 |
| MoE 计算 | 3183.137 | 28.4% | 1 |
| GEMM | 431.630 | 3.8% | 4 |
| Elementwise / Norm | 42.844 | 0.4% | 4 |
| **合计** | **11214.244** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `296,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.761869` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.790114` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.790114` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.761869` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 447.466 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 223.743 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 94.070 ms |
| MFU(Σ sol_math / 每步实测) | 50.00% |
| MBU(Σ sol_mem / 每步实测)  | 21.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 277.5  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 331.278 | 74.0% | 1 |
| MoE 计算 | 82.423 | 18.4% | 1 |
| Elementwise / Norm | 22.301 | 5.0% | 4 |
| GEMM | 11.463 | 2.6% | 4 |
| **合计** | **447.466** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `15,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `5,000,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.728826` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.728826` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 7123.852 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4130.178 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1365.334 ms |
| MFU(Σ sol_math / 每步实测) | 57.98% |
| MBU(Σ sol_mem / 每步实测)  | 19.17% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **731.36** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 4679.422 | 65.7% | 1 |
| MoE 计算 | 1971.147 | 27.7% | 1 |
| GEMM | 272.613 | 3.8% | 4 |
| Elementwise / Norm | 200.669 | 2.8% | 4 |
| **合计** | **7123.852** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `478,000,000,000,000` |
| `indexer_fp8_tc_flops` | `478,000,000,000,000` |
| `attn_tc_flops` | `478,000,000,000,000` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.791651` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797896` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797896` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.791651` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 543.629 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 296.131 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 94.070 ms |
| MFU(Σ sol_math / 每步实测) | 54.47% |
| MBU(Σ sol_mem / 每步实测)  | 17.30% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 180.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 400.330 | 73.6% | 1 |
| MoE 计算 | 104.690 | 19.3% | 1 |
| Elementwise / Norm | 22.301 | 4.1% | 4 |
| GEMM | 16.308 | 3.0% | 4 |
| **合计** | **543.629** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `9,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `4,500,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.728826` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.728826` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 491.818 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 266.518 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 94.070 ms |
| MFU(Σ sol_math / 每步实测) | 54.19% |
| MBU(Σ sol_mem / 每步实测)  | 19.13% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 185.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 360.297 | 73.3% | 1 |
| MoE 计算 | 94.221 | 19.2% | 1 |
| Elementwise / Norm | 22.301 | 4.5% | 4 |
| GEMM | 14.999 | 3.0% | 4 |
| **合计** | **491.818** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `5,000,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.728826` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.728826` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1708.864 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 998.091 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 245.760 ms |
| MFU(Σ sol_math / 每步实测) | 58.41% |
| MBU(Σ sol_mem / 每步实测)  | 14.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **731.36** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1130.821 | 66.2% | 1 |
| MoE 计算 | 476.344 | 27.9% | 1 |
| GEMM | 65.001 | 3.8% | 4 |
| Elementwise / Norm | 36.699 | 2.1% | 4 |
| **合计** | **1708.864** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `1,978,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.75572` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.78845` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.78845` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.75572` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 3037.189 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1665.161 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 470.351 ms |
| MFU(Σ sol_math / 每步实测) | 54.83% |
| MBU(Σ sol_mem / 每步实测)  | 15.49% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2251.854 | 74.1% | 1 |
| MoE 计算 | 588.880 | 19.4% | 1 |
| Elementwise / Norm | 108.686 | 3.6% | 4 |
| GEMM | 87.769 | 2.9% | 4 |
| **合计** | **3037.189** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,600,000,000,000,000` |
| `indexer_fp8_tc_flops` | `800,000,000,000,000` |
| `attn_tc_flops` | `800,000,000,000,000` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.784674` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796113` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796113` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.784674` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 1724.906 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 997.589 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 352.134 ms |
| MFU(Σ sol_math / 每步实测) | 57.83% |
| MBU(Σ sol_mem / 每步实测)  | 20.41% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **731.36** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1130.249 | 65.5% | 1 |
| MoE 计算 | 476.103 | 27.6% | 1 |
| GEMM | 66.275 | 3.8% | 4 |
| Elementwise / Norm | 52.278 | 3.0% | 4 |
| **合计** | **1724.906** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,979,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,979,000,000,000,000` |
| `attn_tc_flops` | `1,979,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.76857` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791904` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.791904` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.76857` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 2890.539 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1589.291 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 418.090 ms |
| MFU(Σ sol_math / 每步实测) | 54.98% |
| MBU(Σ sol_mem / 每步实测)  | 14.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2149.122 | 74.4% | 1 |
| MoE 计算 | 561.507 | 19.4% | 1 |
| Elementwise / Norm | 96.688 | 3.3% | 4 |
| GEMM | 83.222 | 2.9% | 4 |
| **合计** | **2890.539** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,678,000,000,000,000` |
| `indexer_fp8_tc_flops` | `838,000,000,000,000` |
| `attn_tc_flops` | `838,000,000,000,000` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.7828` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795629` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795629` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.7828` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 2454.549 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1333.128 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 471.235 ms |
| MFU(Σ sol_math / 每步实测) | 54.31% |
| MBU(Σ sol_mem / 每步实测)  | 19.20% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1801.483 | 73.4% | 1 |
| MoE 计算 | 471.104 | 19.2% | 1 |
| Elementwise / Norm | 108.889 | 4.4% | 4 |
| GEMM | 73.073 | 3.0% | 4 |
| **合计** | **2454.549** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `2,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,000,000,000,000,000` |
| `attn_tc_flops` | `1,000,000,000,000,000` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.784703` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79612` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.79612` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.784703` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 488.761 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 264.771 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 94.070 ms |
| MFU(Σ sol_math / 每步实测) | 54.17% |
| MBU(Σ sol_mem / 每步实测)  | 19.25% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 357.934 | 73.2% | 1 |
| MoE 计算 | 93.603 | 19.2% | 1 |
| Elementwise / Norm | 22.301 | 4.6% | 4 |
| GEMM | 14.922 | 3.1% | 4 |
| **合计** | **488.761** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,066,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,033,000,000,000,000` |
| `attn_tc_flops` | `5,033,000,000,000,000` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.728826` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.728826` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 4395.701 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2427.332 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 559.942 ms |
| MFU(Σ sol_math / 每步实测) | 55.22% |
| MBU(Σ sol_mem / 每步实测)  | 12.74% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3281.390 | 74.6% | 1 |
| MoE 计算 | 858.113 | 19.5% | 1 |
| Elementwise / Norm | 129.254 | 2.9% | 4 |
| GEMM | 126.945 | 2.9% | 4 |
| **合计** | **4395.701** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,098,000,000,000,000` |
| `indexer_fp8_tc_flops` | `549,000,000,000,000` |
| `attn_tc_flops` | `549,000,000,000,000` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.787087` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796732` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796732` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.787087` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 8177.995 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4862.623 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 222.575 ms |
| MFU(Σ sol_math / 每步实测) | 59.46% |
| MBU(Σ sol_mem / 每步实测)  | 2.72% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **731.36** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 5509.270 | 67.4% | 1 |
| MoE 计算 | 2320.710 | 28.4% | 1 |
| GEMM | 314.712 | 3.8% | 4 |
| Elementwise / Norm | 33.303 | 0.4% | 4 |
| **合计** | **8177.995** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `406,000,000,000,000` |
| `indexer_fp8_tc_flops` | `406,000,000,000,000` |
| `attn_tc_flops` | `406,000,000,000,000` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.751387` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.787267` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.787267` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.751387` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 5182.093 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2986.743 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1170.286 ms |
| MFU(Σ sol_math / 每步实测) | 57.64% |
| MBU(Σ sol_mem / 每步实测)  | 22.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **731.36** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3383.909 | 65.3% | 1 |
| MoE 计算 | 1425.429 | 27.5% | 1 |
| GEMM | 200.653 | 3.9% | 4 |
| Elementwise / Norm | 172.103 | 3.3% | 4 |
| **合计** | **5182.093** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `661,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.790276` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797547` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797547` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.790276` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 5182.093 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2986.743 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1170.286 ms |
| MFU(Σ sol_math / 每步实测) | 57.64% |
| MBU(Σ sol_mem / 每步实测)  | 22.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **731.36** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3383.909 | 65.3% | 1 |
| MoE 计算 | 1425.429 | 27.5% | 1 |
| GEMM | 200.653 | 3.9% | 4 |
| Elementwise / Norm | 172.103 | 3.3% | 4 |
| **合计** | **5182.093** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `661,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.790276` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797547` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797547` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.790276` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`vera_rubin`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 138.565 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 7.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 65.149 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 34.207 ms |
| MFU(Σ sol_math / 每步实测) | 47.02% |
| MBU(Σ sol_mem / 每步实测)  | 24.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 95.480 | 68.9% | 1 |
| MoE 计算 | 29.972 | 21.6% | 1 |
| Elementwise / Norm | 8.558 | 6.2% | 4 |
| GEMM | 4.555 | 3.3% | 4 |
| **合计** | **138.565** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `50,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `17,500,000,000,000,000` |
| `attn_tc_flops` | `17,500,000,000,000,000` |
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |
| `tc_flops_float16` | `8,750,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.630639` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.749668` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.749668` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.630639` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b200_sxm | h20_96gb | h800_sxm | gb200 | h100_sxm | gb300 | mi355x | ascend_950pr | b300_sxm | mi308x | l20 | rtx4090 | rtx_pro_5000 | h200_sxm | rtx_pro_6000 | vera_rubin | rtx5090 | rtx4090_48gb | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 180 GiB | 96 GiB | 80 GiB | 185 GiB | 80 GiB | 278 GiB | 288 GiB | 128 GiB | 288 GiB | 192 GiB | 48 GiB | 24 GiB | 72 GiB | 141 GiB | 96 GiB | 288 GiB | 32 GiB | 48 GiB | b200_sxm=1.28×, h20_96gb=0.68×, h800_sxm=0.57×, gb200=1.31×, h100_sxm=0.57×, gb300=1.97×, mi355x=2.04×, ascend_950pr=0.91×, b300_sxm=2.04×, mi308x=1.36×, l20=0.34×, rtx4090=0.17×, rtx_pro_5000=0.51×, h200_sxm=1.00×, rtx_pro_6000=0.68×, vera_rubin=2.04×, rtx5090=0.23×, rtx4090_48gb=0.34× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 4.1 TB/s | 3.4 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 8.0 TB/s | 1.6 TB/s | 8.0 TB/s | 5.3 TB/s | 0.9 TB/s | 1.0 TB/s | 1.3 TB/s | 4.8 TB/s | 1.6 TB/s | 22.0 TB/s | 1.8 TB/s | 1.0 TB/s | b200_sxm=1.95×, h20_96gb=1.00×, h800_sxm=0.82×, gb200=1.95×, h100_sxm=0.82×, gb300=1.95×, mi355x=1.95×, ascend_950pr=0.39×, b300_sxm=1.95×, mi308x=1.29×, l20=0.21×, rtx4090=0.25×, rtx_pro_5000=0.33×, h200_sxm=1.17×, rtx_pro_6000=0.39×, vera_rubin=5.37×, rtx5090=0.44×, rtx4090_48gb=0.25× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 2517 TFLOPS | 425 TFLOPS | 2250 TFLOPS | 203 TFLOPS | 239 TFLOPS | 330 TFLOPS | 274 TFLOPS | 989 TFLOPS | 468 TFLOPS | 8750 TFLOPS | 419 TFLOPS | 330 TFLOPS | b200_sxm=15.20×, h20_96gb=1.00×, h800_sxm=6.68×, gb200=16.89×, h100_sxm=6.68×, gb300=16.89×, mi355x=17.00×, ascend_950pr=2.87×, b300_sxm=15.20×, mi308x=1.37×, l20=1.61×, rtx4090=2.23×, rtx_pro_5000=1.85×, h200_sxm=6.68×, rtx_pro_6000=3.16×, vera_rubin=59.12×, rtx5090=2.83×, rtx4090_48gb=2.23× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 1979 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 5033 TFLOPS | 800 TFLOPS | 4500 TFLOPS | 406 TFLOPS | 478 TFLOPS | 661 TFLOPS | 549 TFLOPS | 1978 TFLOPS | 1000 TFLOPS | 17500 TFLOPS | 838 TFLOPS | 661 TFLOPS | b200_sxm=15.20×, h20_96gb=1.00×, h800_sxm=6.69×, gb200=16.89×, h100_sxm=6.68×, gb300=16.89×, mi355x=17.00×, ascend_950pr=2.70×, b300_sxm=15.20×, mi308x=1.37×, l20=1.61×, rtx4090=2.23×, rtx_pro_5000=1.85×, h200_sxm=6.68×, rtx_pro_6000=3.38×, vera_rubin=59.12×, rtx5090=2.83×, rtx4090_48gb=2.23× |
| FP4 TFLOPS | — | 9000 TFLOPS | — | — | 10000 TFLOPS | — | 15000 TFLOPS | 10066 TFLOPS | 1600 TFLOPS | 13125 TFLOPS | — | — | — | 1098 TFLOPS | — | 2000 TFLOPS | 50000 TFLOPS | 1678 TFLOPS | — | b200_sxm=—, h20_96gb=—, h800_sxm=—, gb200=—, h100_sxm=—, gb300=—, mi355x=—, ascend_950pr=—, b300_sxm=—, mi308x=—, l20=—, rtx4090=—, rtx_pro_5000=—, h200_sxm=—, rtx_pro_6000=—, vera_rubin=—, rtx5090=—, rtx4090_48gb=— |
| TDP | 400 W | 1000 W | 500 W | 700 W | 1200 W | 700 W | 1400 W | 750 W | 600 W | 1400 W | 650 W | 275 W | 450 W | 250 W | 700 W | 600 W | 1600 W | 575 W | 450 W | b200_sxm=2.50×, h20_96gb=1.25×, h800_sxm=1.75×, gb200=3.00×, h100_sxm=1.75×, gb300=3.50×, mi355x=1.88×, ascend_950pr=1.50×, b300_sxm=3.50×, mi308x=1.62×, l20=0.69×, rtx4090=1.12×, rtx_pro_5000=0.62×, h200_sxm=1.75×, rtx_pro_6000=1.50×, vera_rubin=4.00×, rtx5090=1.44×, rtx4090_48gb=1.12× |
| SM 架构版本 | 90 | 100 | 90 | 90 | 100 | 90 | 103 | 0 | 0 | 103 | 0 | 89 | 89 | 100 | 90 | 100 | 110 | 100 | 89 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 450 GB/s | 200 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 538 GB/s | 150 GB/s | 900 GB/s | 448 GB/s | 25 GB/s | 28 GB/s | 48 GB/s | 450 GB/s | 48 GB/s | 1800 GB/s | 48 GB/s | 28 GB/s | b200_sxm=2.00×, h20_96gb=1.00×, h800_sxm=0.44×, gb200=2.00×, h100_sxm=1.00×, gb300=2.00×, mi355x=1.19×, ascend_950pr=0.33×, b300_sxm=2.00×, mi308x=1.00×, l20=0.06×, rtx4090=0.06×, rtx_pro_5000=0.11×, h200_sxm=1.00×, rtx_pro_6000=0.11×, vera_rubin=4.00×, rtx5090=0.11×, rtx4090_48gb=0.06× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 50 GB/s | 50 GB/s | b200_sxm=2.00×, h20_96gb=1.00×, h800_sxm=1.00×, gb200=18.00×, h100_sxm=1.00×, gb300=18.00×, mi355x=1.00×, ascend_950pr=1.00×, b300_sxm=2.00×, mi308x=1.00×, l20=1.00×, rtx4090=1.00×, rtx_pro_5000=1.00×, h200_sxm=1.00×, rtx_pro_6000=1.00×, vera_rubin=36.00×, rtx5090=1.00×, rtx4090_48gb=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | fullmesh | nvswitch | fullmesh | pcie | pcie | pcie | nvswitch | pcie | nvswitch | pcie | pcie | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | b200_sxm=2.00×, h20_96gb=1.00×, h800_sxm=1.00×, gb200=1.00×, h100_sxm=1.00×, gb300=1.00×, mi355x=1.00×, ascend_950pr=1.00×, b300_sxm=2.00×, mi308x=1.00×, l20=0.50×, rtx4090=0.50×, rtx_pro_5000=1.00×, h200_sxm=1.00×, rtx_pro_6000=1.00×, vera_rubin=2.00×, rtx5090=1.00×, rtx4090_48gb=0.50× |

## 端到端对比

| 指标 | h20 | b200_sxm | h20_96gb | h800_sxm | gb200 | h100_sxm | gb300 | mi355x | ascend_950pr | b300_sxm | mi308x | l20 | rtx4090 | rtx_pro_5000 | h200_sxm | rtx_pro_6000 | vera_rubin | rtx5090 | rtx4090_48gb | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| TTFT | 26848.227 ms | 1376.241 ms | 26848.227 ms | 4109.560 ms | 1243.540 ms | 4111.578 ms | 1114.837 ms | 1235.709 ms | 7707.772 ms | 1241.410 ms | 19578.045 ms | 16981.595 ms | 12340.579 ms | 11172.575 ms | 4078.116 ms | 6215.334 ms | 327.656 ms | 7340.653 ms | 12340.579 ms | b200_sxm=0.05×, h20_96gb=1.00×, h800_sxm=0.15×, gb200=0.05×, h100_sxm=0.15×, gb300=0.04×, mi355x=0.05×, ascend_950pr=0.29×, b300_sxm=0.05×, mi308x=0.73×, l20=0.63×, rtx4090=0.46×, rtx_pro_5000=0.42×, h200_sxm=0.15×, rtx_pro_6000=0.23×, vera_rubin=0.01×, rtx5090=0.27×, rtx4090_48gb=0.46×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | b200_sxm=—, h20_96gb=—, h800_sxm=—, gb200=—, h100_sxm=—, gb300=—, mi355x=—, ascend_950pr=—, b300_sxm=—, mi308x=—, l20=—, rtx4090=—, rtx_pro_5000=—, h200_sxm=—, rtx_pro_6000=—, vera_rubin=—, rtx5090=—, rtx4090_48gb=—  (越低越好) |
| tokens/s/gpu | 0.037 | 0.727 | 0.037 | 0.243 | 0.804 | 0.243 | 0.897 | 0.809 | 0.130 | 0.806 | 0.051 | 0.059 | 0.081 | 0.090 | 0.245 | 0.161 | 3.052 | 0.136 | 0.081 | b200_sxm=19.65×, h20_96gb=1.00×, h800_sxm=6.57×, gb200=21.73×, h100_sxm=6.57×, gb300=24.24×, mi355x=21.86×, ascend_950pr=3.51×, b300_sxm=21.78×, mi308x=1.38×, l20=1.59×, rtx4090=2.19×, rtx_pro_5000=2.43×, h200_sxm=6.62×, rtx_pro_6000=4.35×, vera_rubin=82.49×, rtx5090=3.68×, rtx4090_48gb=2.19×  (越高越好) |
| Σ sol_math(SDK 口径) | 15549.856 ms | 737.664 ms | 15549.856 ms | 2325.804 ms | 663.898 ms | 2326.975 ms | 578.347 ms | 659.545 ms | 4148.207 ms | 648.039 ms | 11336.841 ms | 9629.200 ms | 6963.361 ms | 6046.481 ms | 2326.975 ms | 3320.563 ms | 167.686 ms | 3959.379 ms | 6963.361 ms | b200_sxm=0.05×, h20_96gb=1.00×, h800_sxm=0.15×, gb200=0.04×, h100_sxm=0.15×, gb300=0.04×, mi355x=0.04×, ascend_950pr=0.27×, b300_sxm=0.04×, mi308x=0.73×, l20=0.62×, rtx4090=0.45×, rtx_pro_5000=0.39×, h200_sxm=0.15×, rtx_pro_6000=0.21×, vera_rubin=0.01×, rtx5090=0.25×, rtx4090_48gb=0.45×  (越低越好) |
| Σ sol_mem(SDK 口径) | 385.876 ms | 133.054 ms | 385.876 ms | 472.266 ms | 133.054 ms | 472.266 ms | 133.054 ms | 133.054 ms | 665.268 ms | 133.054 ms | 298.508 ms | 1831.123 ms | 1569.534 ms | 791.986 ms | 329.602 ms | 666.518 ms | 48.383 ms | 591.350 ms | 1569.534 ms | b200_sxm=0.34×, h20_96gb=1.00×, h800_sxm=1.22×, gb200=0.34×, h100_sxm=1.22×, gb300=0.34×, mi355x=0.34×, ascend_950pr=1.72×, b300_sxm=0.34×, mi308x=0.77×, l20=4.75×, rtx4090=4.07×, rtx_pro_5000=2.05×, h200_sxm=0.85×, rtx_pro_6000=1.73×, vera_rubin=0.13×, rtx5090=1.53×, rtx4090_48gb=4.07×  (越低越好) |
| MFU | 57.92 % | 53.60 % | 57.92 % | 56.59 % | 53.39 % | 56.60 % | 51.88 % | 53.37 % | 53.82 % | 52.20 % | 57.91 % | 56.70 % | 56.43 % | 54.12 % | 57.06 % | 53.43 % | 51.18 % | 53.94 % | 56.43 % | b200_sxm=0.93×, h20_96gb=1.00×, h800_sxm=0.98×, gb200=0.92×, h100_sxm=0.98×, gb300=0.90×, mi355x=0.92×, ascend_950pr=0.93×, b300_sxm=0.90×, mi308x=1.00×, l20=0.98×, rtx4090=0.97×, rtx_pro_5000=0.93×, h200_sxm=0.99×, rtx_pro_6000=0.92×, vera_rubin=0.88×, rtx5090=0.93×, rtx4090_48gb=0.97×  (越高越好) |
| MBU | 1.44 % | 9.67 % | 1.44 % | 11.49 % | 10.70 % | 11.49 % | 11.93 % | 10.77 % | 8.63 % | 10.72 % | 1.52 % | 10.78 % | 12.72 % | 7.09 % | 8.08 % | 10.72 % | 14.77 % | 8.06 % | 12.72 % | b200_sxm=6.73×, h20_96gb=1.00×, h800_sxm=8.00×, gb200=7.44×, h100_sxm=7.99×, gb300=8.30×, mi355x=7.49×, ascend_950pr=6.01×, b300_sxm=7.46×, mi308x=1.06×, l20=7.50×, rtx4090=8.85×, rtx_pro_5000=4.93×, h200_sxm=5.62×, rtx_pro_6000=7.46×, vera_rubin=10.27×, rtx5090=5.61×, rtx4090_48gb=8.85×  (越高越好) |
| 显存合计 / 容量 | 750.0 / 141 GiB (❌ OOM) | 441.7 / 180 GiB (❌ OOM) | 750.0 / 96 GiB (❌ OOM) | 750.0 / 80 GiB (❌ OOM) | 441.7 / 185 GiB (❌ OOM) | 750.0 / 80 GiB (❌ OOM) | 441.7 / 278 GiB (❌ OOM) | 441.7 / 288 GiB (❌ OOM) | 441.7 / 128 GiB (❌ OOM) | 441.7 / 288 GiB (❌ OOM) | 750.0 / 192 GiB (❌ OOM) | 750.0 / 48 GiB (❌ OOM) | 750.0 / 24 GiB (❌ OOM) | 441.7 / 72 GiB (❌ OOM) | 750.0 / 141 GiB (❌ OOM) | 441.7 / 96 GiB (❌ OOM) | 441.7 / 288 GiB (❌ OOM) | 441.7 / 32 GiB (❌ OOM) | 750.0 / 48 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | h20 | b200_sxm | h20_96gb | h800_sxm | gb200 | h100_sxm | gb300 | mi355x | ascend_950pr | b300_sxm | mi308x | l20 | rtx4090 | rtx_pro_5000 | h200_sxm | rtx_pro_6000 | vera_rubin | rtx5090 | rtx4090_48gb | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 19534.291 ms | 1091.464 ms | 19534.291 ms | 2921.753 ms | 982.318 ms | 2923.231 ms | 924.280 ms | 975.877 ms | 6139.486 ms | 1030.663 ms | 14241.749 ms | 12096.548 ms | 8747.580 ms | 8946.428 ms | 2923.231 ms | 4911.589 ms | 265.738 ms | 5859.846 ms | 8747.580 ms | -18442.827 ms | 0.06× |
| MoE 计算 | 6366.273 ms | 209.380 ms | 6366.273 ms | 952.207 ms | 188.442 ms | 952.688 ms | 125.628 ms | 187.206 ms | 1177.761 ms | 143.575 ms | 4641.421 ms | 3942.295 ms | 2850.858 ms | 1716.227 ms | 952.688 ms | 942.208 ms | 37.688 ms | 1123.014 ms | 2850.858 ms | -6156.894 ms | 0.03× |
| GEMM | 862.680 ms | 31.500 ms | 862.680 ms | 131.749 ms | 28.883 ms | 131.809 ms | 21.031 ms | 28.729 ms | 173.859 ms | 23.275 ms | 628.975 ms | 542.118 ms | 398.641 ms | 252.119 ms | 129.506 ms | 144.465 ms | 7.818 ms | 165.123 ms | 398.641 ms | -831.180 ms | 0.04× |
| Elementwise / Norm | 84.983 ms | 43.897 ms | 84.983 ms | 103.851 ms | 43.897 ms | 103.851 ms | 43.897 ms | 43.897 ms | 216.667 ms | 43.897 ms | 65.901 ms | 400.634 ms | 343.501 ms | 257.802 ms | 72.692 ms | 217.072 ms | 16.411 ms | 192.671 ms | 343.501 ms | -41.085 ms | 0.52× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.0**,`b200_sxm` = **0.7**,后者高 **19.65×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| Attention | 19534.291  (72.8%) | 1091.464  (79.3%) |
| MoE 计算 | 6366.273  (23.7%) | 209.380  (15.2%) |
| GEMM | 862.680  (3.2%) | 31.500  (2.3%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **19534.29 ms**,占 73%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 1284.92 ms(省 18249.37 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **6366.27 ms**,占 24%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 418.76 ms(省 5947.51 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 26848.227 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15549.856 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 385.876 ms |
| MFU(Σ sol_math / 每步实测) | 57.92% |
| MBU(Σ sol_mem / 每步实测)  | 1.44% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **750.00** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19534.291 | 72.8% | 1 |
| MoE 计算 | 6366.273 | 23.7% | 1 |
| GEMM | 862.680 | 3.2% | 4 |
| Elementwise / Norm | 84.983 | 0.3% | 4 |
| **合计** | **26848.227** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `296,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780469` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795026` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795026` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.780469` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 1376.241 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 737.664 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 133.054 ms |
| MFU(Σ sol_math / 每步实测) | 53.60% |
| MBU(Σ sol_mem / 每步实测)  | 9.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 180.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1091.464 | 79.3% | 1 |
| MoE 计算 | 209.380 | 15.2% | 1 |
| Elementwise / Norm | 43.897 | 3.2% | 4 |
| GEMM | 31.500 | 2.3% | 4 |
| **合计** | **1376.241** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `9,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `4,500,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.790352` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.790352` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 26848.227 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15549.856 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 385.876 ms |
| MFU(Σ sol_math / 每步实测) | 57.92% |
| MBU(Σ sol_mem / 每步实测)  | 1.44% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **750.00** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19534.291 | 72.8% | 1 |
| MoE 计算 | 6366.273 | 23.7% | 1 |
| GEMM | 862.680 | 3.2% | 4 |
| Elementwise / Norm | 84.983 | 0.3% | 4 |
| **合计** | **26848.227** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `296,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780469` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795026` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795026` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.780469` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 4109.560 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2325.804 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 472.266 ms |
| MFU(Σ sol_math / 每步实测) | 56.59% |
| MBU(Σ sol_mem / 每步实测)  | 11.49% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **750.00** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2921.753 | 71.1% | 1 |
| MoE 计算 | 952.207 | 23.2% | 1 |
| GEMM | 131.749 | 3.2% | 4 |
| Elementwise / Norm | 103.851 | 2.5% | 4 |
| **合计** | **4109.560** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,979,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,979,000,000,000,000` |
| `attn_tc_flops` | `1,979,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.78397` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795931` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795931` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.78397` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 1243.540 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 663.898 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 133.054 ms |
| MFU(Σ sol_math / 每步实测) | 53.39% |
| MBU(Σ sol_mem / 每步实测)  | 10.70% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 185.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 982.318 | 79.0% | 1 |
| MoE 计算 | 188.442 | 15.2% | 1 |
| Elementwise / Norm | 43.897 | 3.5% | 4 |
| GEMM | 28.883 | 2.3% | 4 |
| **合计** | **1243.540** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `5,000,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.790352` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.790352` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 4111.578 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2326.975 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 472.266 ms |
| MFU(Σ sol_math / 每步实测) | 56.60% |
| MBU(Σ sol_mem / 每步实测)  | 11.49% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **750.00** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2923.231 | 71.1% | 1 |
| MoE 计算 | 952.688 | 23.2% | 1 |
| GEMM | 131.809 | 3.2% | 4 |
| Elementwise / Norm | 103.851 | 2.5% | 4 |
| **合计** | **4111.578** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `1,978,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.78397` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795931` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795931` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.78397` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 1114.837 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 578.347 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 133.054 ms |
| MFU(Σ sol_math / 每步实测) | 51.88% |
| MBU(Σ sol_mem / 每步实测)  | 11.93% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 277.5  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 924.280 | 82.9% | 1 |
| MoE 计算 | 125.628 | 11.3% | 1 |
| Elementwise / Norm | 43.897 | 3.9% | 4 |
| GEMM | 21.031 | 1.9% | 4 |
| **合计** | **1114.837** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `15,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `5,000,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.790352` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.790352` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 1235.709 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 659.545 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 133.054 ms |
| MFU(Σ sol_math / 每步实测) | 53.37% |
| MBU(Σ sol_mem / 每步实测)  | 10.77% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 975.877 | 79.0% | 1 |
| MoE 计算 | 187.206 | 15.1% | 1 |
| Elementwise / Norm | 43.897 | 3.6% | 4 |
| GEMM | 28.729 | 2.3% | 4 |
| **合计** | **1235.709** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,066,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,033,000,000,000,000` |
| `attn_tc_flops` | `5,033,000,000,000,000` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.790352` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.790352` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 7707.772 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4148.207 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 665.268 ms |
| MFU(Σ sol_math / 每步实测) | 53.82% |
| MBU(Σ sol_mem / 每步实测)  | 8.63% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 6139.486 | 79.7% | 1 |
| MoE 计算 | 1177.761 | 15.3% | 1 |
| Elementwise / Norm | 216.667 | 2.8% | 4 |
| GEMM | 173.859 | 2.3% | 4 |
| **合计** | **7707.772** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,600,000,000,000,000` |
| `indexer_fp8_tc_flops` | `800,000,000,000,000` |
| `attn_tc_flops` | `800,000,000,000,000` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792263` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798052` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798052` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.792263` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 1241.410 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 648.039 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 133.054 ms |
| MFU(Σ sol_math / 每步实测) | 52.20% |
| MBU(Σ sol_mem / 每步实测)  | 10.72% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1030.663 | 83.0% | 1 |
| MoE 计算 | 143.575 | 11.6% | 1 |
| Elementwise / Norm | 43.897 | 3.5% | 4 |
| GEMM | 23.275 | 1.9% | 4 |
| **合计** | **1241.410** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `13,125,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `4,500,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.790352` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.790352` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 19578.045 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11336.841 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 298.508 ms |
| MFU(Σ sol_math / 每步实测) | 57.91% |
| MBU(Σ sol_mem / 每步实测)  | 1.52% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **750.00** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 14241.749 | 72.7% | 1 |
| MoE 计算 | 4641.421 | 23.7% | 1 |
| GEMM | 628.975 | 3.2% | 4 |
| Elementwise / Norm | 65.901 | 0.3% | 4 |
| **合计** | **19578.045** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `406,000,000,000,000` |
| `indexer_fp8_tc_flops` | `406,000,000,000,000` |
| `attn_tc_flops` | `406,000,000,000,000` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.774932` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.793582` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.793582` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.774932` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 16981.595 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9629.200 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1831.123 ms |
| MFU(Σ sol_math / 每步实测) | 56.70% |
| MBU(Σ sol_mem / 每步实测)  | 10.78% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **750.00** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 12096.548 | 71.2% | 1 |
| MoE 计算 | 3942.295 | 23.2% | 1 |
| GEMM | 542.118 | 3.2% | 4 |
| Elementwise / Norm | 400.634 | 2.4% | 4 |
| **合计** | **16981.595** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `478,000,000,000,000` |
| `indexer_fp8_tc_flops` | `478,000,000,000,000` |
| `attn_tc_flops` | `478,000,000,000,000` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.795803` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798947` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798947` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.795803` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 12340.579 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6963.361 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1569.534 ms |
| MFU(Σ sol_math / 每步实测) | 56.43% |
| MBU(Σ sol_mem / 每步实测)  | 12.72% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **750.00** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 8747.580 | 70.9% | 1 |
| MoE 计算 | 2850.858 | 23.1% | 1 |
| GEMM | 398.641 | 3.2% | 4 |
| Elementwise / Norm | 343.501 | 2.8% | 4 |
| **合计** | **12340.579** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `661,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.795108` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798771` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798771` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.795108` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 11172.575 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6046.481 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 791.986 ms |
| MFU(Σ sol_math / 每步实测) | 54.12% |
| MBU(Σ sol_mem / 每步实测)  | 7.09% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 8946.428 | 80.1% | 1 |
| MoE 计算 | 1716.227 | 15.4% | 1 |
| Elementwise / Norm | 257.802 | 2.3% | 4 |
| GEMM | 252.119 | 2.3% | 4 |
| **合计** | **11172.575** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,098,000,000,000,000` |
| `indexer_fp8_tc_flops` | `549,000,000,000,000` |
| `attn_tc_flops` | `549,000,000,000,000` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.793491` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798363` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798363` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.793491` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 4078.116 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2326.975 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 329.602 ms |
| MFU(Σ sol_math / 每步实测) | 57.06% |
| MBU(Σ sol_mem / 每步实测)  | 8.08% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **750.00** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2923.231 | 71.7% | 1 |
| MoE 计算 | 952.688 | 23.4% | 1 |
| GEMM | 129.506 | 3.2% | 4 |
| Elementwise / Norm | 72.692 | 1.8% | 4 |
| **合计** | **4078.116** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `1,978,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.77723` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.794183` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.794183` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.77723` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 6215.334 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3320.563 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 666.518 ms |
| MFU(Σ sol_math / 每步实测) | 53.43% |
| MBU(Σ sol_mem / 每步实测)  | 10.72% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 4911.589 | 79.0% | 1 |
| MoE 计算 | 942.208 | 15.2% | 1 |
| Elementwise / Norm | 217.072 | 3.5% | 4 |
| GEMM | 144.465 | 2.3% | 4 |
| **合计** | **6215.334** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `2,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,000,000,000,000,000` |
| `attn_tc_flops` | `1,000,000,000,000,000` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792277` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798055` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798055` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.792277` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`vera_rubin`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 327.656 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 167.686 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 48.383 ms |
| MFU(Σ sol_math / 每步实测) | 51.18% |
| MBU(Σ sol_mem / 每步实测)  | 14.77% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 265.738 | 81.1% | 1 |
| MoE 计算 | 37.688 | 11.5% | 1 |
| Elementwise / Norm | 16.411 | 5.0% | 4 |
| GEMM | 7.818 | 2.4% | 4 |
| **合计** | **327.656** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `50,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `17,500,000,000,000,000` |
| `attn_tc_flops` | `17,500,000,000,000,000` |
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |
| `tc_flops_float16` | `8,750,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.705295` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.774017` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.774017` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.705295` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 7340.653 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3959.379 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 591.350 ms |
| MFU(Σ sol_math / 每步实测) | 53.94% |
| MBU(Σ sol_mem / 每步实测)  | 8.06% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 5859.846 | 79.8% | 1 |
| MoE 计算 | 1123.014 | 15.3% | 1 |
| Elementwise / Norm | 192.671 | 2.6% | 4 |
| GEMM | 165.123 | 2.2% | 4 |
| **合计** | **7340.653** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,678,000,000,000,000` |
| `indexer_fp8_tc_flops` | `838,000,000,000,000` |
| `attn_tc_flops` | `838,000,000,000,000` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.791306` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797809` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797809` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.791306` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 12340.579 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6963.361 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1569.534 ms |
| MFU(Σ sol_math / 每步实测) | 56.43% |
| MBU(Σ sol_mem / 每步实测)  | 12.72% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **750.00** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 8747.580 | 70.9% | 1 |
| MoE 计算 | 2850.858 | 23.1% | 1 |
| GEMM | 398.641 | 3.2% | 4 |
| Elementwise / Norm | 343.501 | 2.8% | 4 |
| **合计** | **12340.579** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `661,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.795108` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798771` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798771` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.795108` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

