# Prefill 拆解分析

```bash
python -m tools.prefill_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e ppu_m890p ppu_m890l ppu_m530 --model zai-org/GLM-5 --best-parallel --wordy --quant best --db-mode sol empirical --ttft-slo 5 --isl 4000 32000 64000 --report results/llm-prefill-GLM5.md
```
# 紧凑汇总

> **模型**:zai-org/GLM-5  **量化**:`nvfp4`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k TTFT | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k TTFT | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k TTFT | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ppu_m890p` | `SOL` | 1/1/1 | 1 | 317ms | **12608** | 90.7% | 4.28x | 1 | 3.27s | **9792** | 97.5% | 4.08x | 1 | 8.13s | **7872** | 98.0% | 3.84x |
| `b300_sxm` | `SOL` | 1/1/1 | 1 | 88ms | **45252** | 47.4% | 15.35x | 1 | 533ms | **60064** | 93.4% | 25.03x | 1 | 1.36s | **47040** | 94.8% | 22.97x |
| `h100_sxm` | `SOL` | 1/1/1 | 1 | 356ms | **11220** | 56.6% | 3.81x | 1 | 2.07s | **15456** | 95.9% | 6.44x | 1 | 4.81s | **13312** | 96.5% | 6.50x |
| `rtx4090` | `SOL` | 1/1/1 | 1 | 1.15s | **3480** | 52.5% | 1.18x | 1 | 6.22s | **5152** | 95.4% | 2.15x | 1 | 14.46s | **4416** | 96.1% | 2.16x |
| `rtx_pro_6000` | `SOL` | 1/1/1 | 1 | 450ms | **8892** | 53.1% | 3.02x | 1 | 2.82s | **11328** | 93.7% | 4.72x | 1 | 6.97s | **9152** | 94.9% | 4.47x |
| `rtx5090` | `SOL` | 1/1/1 | 1 | 443ms | **9036** | 64.3% | 3.07x | 1 | 3.31s | **9664** | 95.3% | 4.03x | 1 | 8.20s | **7808** | 96.2% | 3.81x |
| `rtx_pro_5000` | `SOL` | 1/1/1 | 1 | 625ms | **6396** | 69.6% | 2.17x | 1 | 5.02s | **6368** | 95.9% | 2.65x | 1 | 12.46s | **5120** | 96.7% | 2.50x |
| `h20` | `SOL` | 1/1/1 | 1 | 1.36s | **2948** | 99.3% | 1.00x | 1 | 13.33s | **2400** | 99.5% | 1.00x | 1 | 31.16s | **2048** | 99.6% | 1.00x |
| `ascend_950pr` | `SOL` | 1/1/1 | 1 | 485ms | **8248** | 61.5% | 2.80x | 1 | 3.48s | **9216** | 95.0% | 3.84x | 1 | 8.62s | **7424** | 95.9% | 3.62x |
| `h20_96gb` | `SOL` | 1/1/1 | 1 | 1.36s | **2948** | 99.3% | 1.00x | 1 | 13.33s | **2400** | 99.5% | 1.00x | 1 | 31.16s | **2048** | 99.6% | 1.00x |
| `ppu_m530` | `SOL` | 1/1/1 | 1 | 502ms | **7976** | 97.0% | 2.71x | 1 | 5.50s | **5824** | 97.9% | 2.43x | 1 | 13.71s | **4672** | 98.3% | 2.28x |
| `h800_sxm` | `SOL` | 1/1/1 | 1 | 356ms | **11224** | 56.6% | 3.81x | 1 | 2.07s | **15456** | 95.9% | 6.44x | 1 | 4.81s | **13312** | 96.5% | 6.50x |
| `mi308x` | `SOL` | 1/1/1 | 1 | 990ms | **4040** | 99.3% | 1.37x | 1 | 9.72s | **3296** | 99.5% | 1.37x | 1 | 22.72s | **2816** | 99.5% | 1.38x |
| `ppu_m890l` | `SOL` | 1/1/1 | 1 | 332ms | **12056** | 94.0% | 4.09x | 1 | 3.53s | **9056** | 97.7% | 3.77x | 1 | 8.80s | **7296** | 98.1% | 3.56x |
| `mi355x` | `SOL` | 1/1/1 | 1 | 90ms | **44612** | 52.9% | 15.13x | 1 | 561ms | **57056** | 93.6% | 23.77x | 1 | 1.39s | **46208** | 94.9% | 22.56x |
| `l20` | `SOL` | 1/1/1 | 1 | 1.41s | **2836** | 59.2% | 0.96x | 1 | 8.54s | **3744** | 96.2% | 1.56x | 1 | 19.86s | **3200** | 96.7% | 1.56x |
| `h200_sxm` | `SOL` | 1/1/1 | 1 | 281ms | **14248** | 71.9% | 4.83x | 1 | 2.04s | **15680** | 97.2% | 6.53x | 1 | 4.76s | **13440** | 97.6% | 6.56x |
| `b200_sxm` | `SOL` | 1/1/1 | 1 | 93ms | **43004** | 57.1% | 14.59x | 1 | 623ms | **51392** | 94.3% | 21.41x | 1 | 1.54s | **41536** | 95.4% | 20.28x |
| `rtx4090_48gb` | `SOL` | 1/1/1 | 1 | 1.15s | **3480** | 52.5% | 1.18x | 1 | 6.22s | **5152** | 95.4% | 2.15x | 1 | 14.46s | **4416** | 96.1% | 2.16x |
| `gb300` | `SOL` | 1/1/1 | 1 | 85ms | **46820** | 43.4% | 15.88x | 1 | 479ms | **66848** | 92.5% | 27.85x | 1 | 1.22s | **52352** | 94.2% | 25.56x |
| `gb200` | `SOL` | 1/1/1 | 1 | 90ms | **44520** | 53.2% | 15.10x | 1 | 564ms | **56736** | 93.7% | 23.64x | 1 | 1.39s | **45888** | 94.9% | 22.41x |
| `b200_sxm` | `EMPIRICAL` | 1/1/1 | 1 | 140ms | **28580** | 37.9% | 15.50x | 1 | 1.08s | **29760** | 54.6% | 20.67x | 1 | 2.74s | **23360** | 53.6% | 19.21x |
| `h20` | `EMPIRICAL` | 1/1/1 | 1 | 2.17s | **1844** | 62.2% | 1.00x | 1 | 22.27s | **1440** | 59.5% | 1.00x | 1 | 53.54s | **1216** | 57.9% | 1.00x |
| `gb200` | `EMPIRICAL` | 1/1/1 | 1 | 134ms | **29892** | 35.7% | 16.21x | 1 | 973ms | **32896** | 54.3% | 22.84x | 1 | 2.48s | **25856** | 53.4% | 21.26x |
| `h20_96gb` | `EMPIRICAL` | 1/1/1 | 1 | 2.17s | **1844** | 62.2% | 1.00x | 1 | 22.27s | **1440** | 59.5% | 1.00x | 1 | 53.54s | **1216** | 57.9% | 1.00x |
| `rtx4090` | `EMPIRICAL` | 1/1/1 | 1 | 1.65s | **2428** | 36.6% | 1.32x | 1 | 10.29s | **3104** | 57.7% | 2.16x | 1 | 24.61s | **2624** | 56.5% | 2.16x |
| `gb300` | `EMPIRICAL` | 1/1/1 | 1 | 126ms | **31852** | 29.5% | 17.27x | 1 | 844ms | **37920** | 52.5% | 26.33x | 1 | 2.22s | **28864** | 51.9% | 23.74x |
| `h800_sxm` | `EMPIRICAL` | 1/1/1 | 1 | 517ms | **7740** | 39.0% | 4.20x | 1 | 3.43s | **9344** | 57.9% | 6.49x | 1 | 8.19s | **7808** | 56.6% | 6.42x |
| `mi355x` | `EMPIRICAL` | 1/1/1 | 1 | 133ms | **29976** | 35.6% | 16.26x | 1 | 967ms | **33088** | 54.3% | 22.98x | 1 | 2.46s | **25984** | 53.4% | 21.37x |
| `rtx_pro_5000` | `EMPIRICAL` | 1/1/1 | 1 | 961ms | **4164** | 45.3% | 2.26x | 1 | 8.71s | **3680** | 55.3% | 2.56x | 1 | 22.26s | **2880** | 54.1% | 2.37x |
| `h100_sxm` | `EMPIRICAL` | 1/1/1 | 1 | 517ms | **7740** | 39.0% | 4.20x | 1 | 3.43s | **9344** | 57.9% | 6.49x | 1 | 8.20s | **7808** | 56.6% | 6.42x |
| `mi308x` | `EMPIRICAL` | 1/1/1 | 1 | 1.58s | **2532** | 62.2% | 1.37x | 1 | 16.24s | **1984** | 59.5% | 1.38x | 1 | 39.04s | **1664** | 57.9% | 1.37x |
| `rtx5090` | `EMPIRICAL` | 1/1/1 | 1 | 671ms | **5956** | 42.4% | 3.23x | 1 | 5.72s | **5600** | 55.0% | 3.89x | 1 | 14.62s | **4352** | 54.0% | 3.58x |
| `rtx4090_48gb` | `EMPIRICAL` | 1/1/1 | 1 | 1.65s | **2428** | 36.6% | 1.32x | 1 | 10.29s | **3104** | 57.7% | 2.16x | 1 | 24.61s | **2624** | 56.5% | 2.16x |
| `ascend_950pr` | `EMPIRICAL` | 1/1/1 | 1 | 730ms | **5480** | 40.9% | 2.97x | 1 | 6.02s | **5312** | 54.9% | 3.69x | 1 | 15.36s | **4160** | 53.8% | 3.42x |
| `l20` | `EMPIRICAL` | 1/1/1 | 1 | 2.05s | **1948** | 40.7% | 1.06x | 1 | 14.15s | **2272** | 58.0% | 1.58x | 1 | 33.86s | **1920** | 56.7% | 1.58x |
| `ppu_m890l` | `EMPIRICAL` | 1/1/1 | 1 | 544ms | **7352** | 57.3% | 3.99x | 1 | 6.16s | **5184** | 56.0% | 3.60x | 1 | 15.79s | **4032** | 54.7% | 3.32x |
| `b300_sxm` | `EMPIRICAL` | 1/1/1 | 1 | 131ms | **30460** | 31.9% | 16.52x | 1 | 940ms | **34016** | 52.9% | 23.62x | 1 | 2.47s | **25920** | 52.2% | 21.32x |
| `h200_sxm` | `EMPIRICAL` | 1/1/1 | 1 | 422ms | **9472** | 47.8% | 5.14x | 1 | 3.39s | **9440** | 58.5% | 6.56x | 1 | 8.13s | **7872** | 57.1% | 6.47x |
| `rtx_pro_6000` | `EMPIRICAL` | 1/1/1 | 1 | 661ms | **6048** | 36.1% | 3.28x | 1 | 4.86s | **6592** | 54.4% | 4.58x | 1 | 12.38s | **5184** | 53.4% | 4.26x |
| `ppu_m530` | `EMPIRICAL` | 1/1/1 | 1 | 828ms | **4832** | 58.8% | 2.62x | 1 | 9.59s | **3328** | 56.1% | 2.31x | 1 | 24.60s | **2624** | 54.8% | 2.16x |
| `ppu_m890p` | `EMPIRICAL` | 1/1/1 | 1 | 516ms | **7752** | 55.8% | 4.20x | 1 | 5.69s | **5632** | 56.0% | 3.91x | 1 | 14.59s | **4416** | 54.6% | 3.63x |
| `ppu_zw810e` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | — | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |

# 执行总结 (prefill)

> **模型**:zai-org/GLM-5  **并行**:TP=1 DP=1 EP=1 MoE-TP=1  **量化 baseline**:`nvfp4` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TTFT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TTFT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TTFT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ppu_m890p` | `SOL` | 1 | 317.2 ms | **12608** | 1 | 3265.5 ms | **9792** | 1 | 8134.5 ms | **7872** |
| `b300_sxm` | `SOL` | 1 | 88.4 ms | **45252** | 1 | 532.9 ms | **60064** | 1 | 1361.4 ms | **47040** |
| `h100_sxm` | `SOL` | 1 | 356.5 ms | **11220** | 1 | 2069.4 ms | **15456** | 1 | 4811.3 ms | **13312** |
| `rtx4090` | `SOL` | 1 | 1149.7 ms | **3480** | 1 | 6223.3 ms | **5152** | 1 | 14458.7 ms | **4416** |
| `rtx_pro_6000` | `SOL` | 1 | 449.8 ms | **8892** | 1 | 2821.1 ms | **11328** | 1 | 6972.3 ms | **9152** |
| `rtx5090` | `SOL` | 1 | 442.6 ms | **9036** | 1 | 3306.0 ms | **9664** | 1 | 8199.8 ms | **7808** |
| `rtx_pro_5000` | `SOL` | 1 | 625.2 ms | **6396** | 1 | 5020.3 ms | **6368** | 1 | 12464.2 ms | **5120** |
| `h20` | `SOL` | 1 | 1357.6 ms | **2948** | 1 | 13330.3 ms | **2400** | 1 | 31158.1 ms | **2048** |
| `ascend_950pr` | `SOL` | 1 | 484.9 ms | **8248** | 1 | 3477.5 ms | **9216** | 1 | 8617.8 ms | **7424** |
| `h20_96gb` | `SOL` | 1 | 1357.6 ms | **2948** | 1 | 13330.3 ms | **2400** | 1 | 31158.1 ms | **2048** |
| `ppu_m530` | `SOL` | 1 | 501.6 ms | **7976** | 1 | 5497.6 ms | **5824** | 1 | 13706.0 ms | **4672** |
| `h800_sxm` | `SOL` | 1 | 356.4 ms | **11224** | 1 | 2068.4 ms | **15456** | 1 | 4809.0 ms | **13312** |
| `mi308x` | `SOL` | 1 | 990.2 ms | **4040** | 1 | 9721.7 ms | **3296** | 1 | 22722.3 ms | **2816** |
| `ppu_m890l` | `SOL` | 1 | 331.8 ms | **12056** | 1 | 3531.5 ms | **9056** | 1 | 8800.5 ms | **7296** |
| `mi355x` | `SOL` | 1 | 89.7 ms | **44612** | 1 | 560.7 ms | **57056** | 1 | 1385.7 ms | **46208** |
| `l20` | `SOL` | 1 | 1409.6 ms | **2836** | 1 | 8539.3 ms | **3744** | 1 | 19861.4 ms | **3200** |
| `h200_sxm` | `SOL` | 1 | 280.8 ms | **14248** | 1 | 2042.7 ms | **15680** | 1 | 4758.0 ms | **13440** |
| `b200_sxm` | `SOL` | 1 | 93.0 ms | **43004** | 1 | 622.5 ms | **51392** | 1 | 1540.7 ms | **41536** |
| `rtx4090_48gb` | `SOL` | 1 | 1149.7 ms | **3480** | 1 | 6223.3 ms | **5152** | 1 | 14458.7 ms | **4416** |
| `gb300` | `SOL` | 1 | 85.4 ms | **46820** | 1 | 478.6 ms | **66848** | 1 | 1223.2 ms | **52352** |
| `gb200` | `SOL` | 1 | 89.8 ms | **44520** | 1 | 564.2 ms | **56736** | 1 | 1394.3 ms | **45888** |
| `b200_sxm` | `EMPIRICAL` | 1 | 140.0 ms | **28580** | 1 | 1075.3 ms | **29760** | 1 | 2741.3 ms | **23360** |
| `h20` | `EMPIRICAL` | 1 | 2167.1 ms | **1844** | 1 | 22273.4 ms | **1440** | 1 | 53541.3 ms | **1216** |
| `gb200` | `EMPIRICAL` | 1 | 133.8 ms | **29892** | 1 | 972.7 ms | **32896** | 1 | 2476.9 ms | **25856** |
| `h20_96gb` | `EMPIRICAL` | 1 | 2167.1 ms | **1844** | 1 | 22273.4 ms | **1440** | 1 | 53541.3 ms | **1216** |
| `rtx4090` | `EMPIRICAL` | 1 | 1648.0 ms | **2428** | 1 | 10291.9 ms | **3104** | 1 | 24608.9 ms | **2624** |
| `gb300` | `EMPIRICAL` | 1 | 125.6 ms | **31852** | 1 | 844.0 ms | **37920** | 1 | 2219.5 ms | **28864** |
| `h800_sxm` | `EMPIRICAL` | 1 | 516.8 ms | **7740** | 1 | 3425.3 ms | **9344** | 1 | 8194.6 ms | **7808** |
| `mi355x` | `EMPIRICAL` | 1 | 133.4 ms | **29976** | 1 | 966.7 ms | **33088** | 1 | 2461.3 ms | **25984** |
| `rtx_pro_5000` | `EMPIRICAL` | 1 | 961.0 ms | **4164** | 1 | 8706.0 ms | **3680** | 1 | 22259.7 ms | **2880** |
| `h100_sxm` | `EMPIRICAL` | 1 | 516.9 ms | **7740** | 1 | 3427.0 ms | **9344** | 1 | 8198.6 ms | **7808** |
| `mi308x` | `EMPIRICAL` | 1 | 1580.7 ms | **2532** | 1 | 16242.7 ms | **1984** | 1 | 39042.8 ms | **1664** |
| `rtx5090` | `EMPIRICAL` | 1 | 671.5 ms | **5956** | 1 | 5724.7 ms | **5600** | 1 | 14624.9 ms | **4352** |
| `rtx4090_48gb` | `EMPIRICAL` | 1 | 1648.0 ms | **2428** | 1 | 10291.9 ms | **3104** | 1 | 24608.9 ms | **2624** |
| `ascend_950pr` | `EMPIRICAL` | 1 | 729.9 ms | **5480** | 1 | 6015.1 ms | **5312** | 1 | 15356.2 ms | **4160** |
| `l20` | `EMPIRICAL` | 1 | 2053.4 ms | **1948** | 1 | 14148.6 ms | **2272** | 1 | 33864.1 ms | **1920** |
| `ppu_m890l` | `EMPIRICAL` | 1 | 544.0 ms | **7352** | 1 | 6156.6 ms | **5184** | 1 | 15788.0 ms | **4032** |
| `b300_sxm` | `EMPIRICAL` | 1 | 131.3 ms | **30460** | 1 | 940.5 ms | **34016** | 1 | 2471.7 ms | **25920** |
| `h200_sxm` | `EMPIRICAL` | 1 | 422.3 ms | **9472** | 1 | 3393.5 ms | **9440** | 1 | 8132.0 ms | **7872** |
| `rtx_pro_6000` | `EMPIRICAL` | 1 | 661.5 ms | **6048** | 1 | 4861.2 ms | **6592** | 1 | 12382.7 ms | **5184** |
| `ppu_m530` | `EMPIRICAL` | 1 | 827.5 ms | **4832** | 1 | 9589.7 ms | **3328** | 1 | 24600.8 ms | **2624** |
| `ppu_m890p` | `EMPIRICAL` | 1 | 515.9 ms | **7752** | 1 | 5689.8 ms | **5632** | 1 | 14586.4 ms | **4416** |
| `ppu_zw810e` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ppu_m890p` | `SOL` | 90.7% | 48.1% | 0% | 97.5% | 9.6% | 0% | 98.0% | 6.1% | 0% |
| `b300_sxm` | `SOL` | 47.4% | 73.3% | 0% | 93.4% | 25.0% | 0% | 94.8% | 15.5% | 0% |
| `h100_sxm` | `SOL` | 56.6% | 73.5% | 0% | 95.9% | 22.8% | 0% | 96.5% | 14.8% | 0% |
| `rtx4090` | `SOL` | 52.5% | 75.7% | 0% | 95.4% | 25.2% | 0% | 96.1% | 16.4% | 0% |
| `rtx_pro_6000` | `SOL` | 53.1% | 72.2% | 0% | 93.7% | 23.6% | 0% | 94.9% | 15.2% | 0% |
| `rtx5090` | `SOL` | 64.3% | 65.1% | 0% | 95.3% | 17.9% | 0% | 96.2% | 11.4% | 0% |
| `rtx_pro_5000` | `SOL` | 69.6% | 61.7% | 0% | 95.9% | 15.8% | 0% | 96.7% | 10.1% | 0% |
| `h20` | `SOL` | 99.3% | 15.8% | 0% | 99.5% | 2.9% | 0% | 99.6% | 1.9% | 0% |
| `ascend_950pr` | `SOL` | 61.5% | 66.8% | 0% | 95.0% | 19.1% | 0% | 95.9% | 12.2% | 0% |
| `h20_96gb` | `SOL` | 99.3% | 15.8% | 0% | 99.5% | 2.9% | 0% | 99.6% | 1.9% | 0% |
| `ppu_m530` | `SOL` | 97.0% | 43.1% | 0% | 97.9% | 8.1% | 0% | 98.3% | 5.1% | 0% |
| `h800_sxm` | `SOL` | 56.6% | 73.5% | 0% | 95.9% | 22.8% | 0% | 96.5% | 14.8% | 0% |
| `mi308x` | `SOL` | 99.3% | 16.7% | 0% | 99.5% | 3.1% | 0% | 99.5% | 2.0% | 0% |
| `ppu_m890l` | `SOL` | 94.0% | 46.0% | 0% | 97.7% | 8.9% | 0% | 98.1% | 5.6% | 0% |
| `mi355x` | `SOL` | 52.9% | 72.3% | 0% | 93.6% | 23.7% | 0% | 94.9% | 15.2% | 0% |
| `l20` | `SOL` | 59.2% | 72.1% | 0% | 96.2% | 21.4% | 0% | 96.7% | 13.9% | 0% |
| `h200_sxm` | `SOL` | 71.9% | 65.1% | 0% | 97.2% | 16.1% | 0% | 97.6% | 10.4% | 0% |
| `b200_sxm` | `SOL` | 57.1% | 69.7% | 0% | 94.3% | 21.4% | 0% | 95.4% | 13.7% | 0% |
| `rtx4090_48gb` | `SOL` | 52.5% | 75.7% | 0% | 95.4% | 25.2% | 0% | 96.1% | 16.4% | 0% |
| `gb300` | `SOL` | 43.4% | 75.9% | 0% | 92.5% | 27.8% | 0% | 94.2% | 17.2% | 0% |
| `gb200` | `SOL` | 53.2% | 72.2% | 0% | 93.7% | 23.6% | 0% | 94.9% | 15.1% | 0% |
| `b200_sxm` | `EMPIRICAL` | 37.9% | 46.3% | 0% | 54.6% | 12.4% | 0% | 53.6% | 7.7% | 0% |
| `h20` | `EMPIRICAL` | 62.2% | 9.9% | 0% | 59.5% | 1.7% | 0% | 57.9% | 1.1% | 0% |
| `gb200` | `EMPIRICAL` | 35.7% | 48.4% | 0% | 54.3% | 13.7% | 0% | 53.4% | 8.5% | 0% |
| `h20_96gb` | `EMPIRICAL` | 62.2% | 9.9% | 0% | 59.5% | 1.7% | 0% | 57.9% | 1.1% | 0% |
| `rtx4090` | `EMPIRICAL` | 36.6% | 52.8% | 0% | 57.7% | 15.2% | 0% | 56.5% | 9.6% | 0% |
| `gb300` | `EMPIRICAL` | 29.5% | 51.6% | 0% | 52.5% | 15.8% | 0% | 51.9% | 9.5% | 0% |
| `h800_sxm` | `EMPIRICAL` | 39.0% | 50.7% | 0% | 57.9% | 13.8% | 0% | 56.6% | 8.7% | 0% |
| `mi355x` | `EMPIRICAL` | 35.6% | 48.6% | 0% | 54.3% | 13.8% | 0% | 53.4% | 8.6% | 0% |
| `rtx_pro_5000` | `EMPIRICAL` | 45.3% | 40.2% | 0% | 55.3% | 9.1% | 0% | 54.1% | 5.6% | 0% |
| `h100_sxm` | `EMPIRICAL` | 39.0% | 50.7% | 0% | 57.9% | 13.8% | 0% | 56.6% | 8.7% | 0% |
| `mi308x` | `EMPIRICAL` | 62.2% | 10.5% | 0% | 59.5% | 1.8% | 0% | 57.9% | 1.2% | 0% |
| `rtx5090` | `EMPIRICAL` | 42.4% | 42.9% | 0% | 55.0% | 10.3% | 0% | 54.0% | 6.4% | 0% |
| `rtx4090_48gb` | `EMPIRICAL` | 36.6% | 52.8% | 0% | 57.7% | 15.2% | 0% | 56.5% | 9.6% | 0% |
| `ascend_950pr` | `EMPIRICAL` | 40.9% | 44.4% | 0% | 54.9% | 11.1% | 0% | 53.8% | 6.9% | 0% |
| `l20` | `EMPIRICAL` | 40.7% | 49.5% | 0% | 58.0% | 12.9% | 0% | 56.7% | 8.2% | 0% |
| `ppu_m890l` | `EMPIRICAL` | 57.3% | 28.0% | 0% | 56.0% | 5.1% | 0% | 54.7% | 3.1% | 0% |
| `b300_sxm` | `EMPIRICAL` | 31.9% | 49.4% | 0% | 52.9% | 14.1% | 0% | 52.2% | 8.5% | 0% |
| `h200_sxm` | `EMPIRICAL` | 47.8% | 43.3% | 0% | 58.5% | 9.7% | 0% | 57.1% | 6.1% | 0% |
| `rtx_pro_6000` | `EMPIRICAL` | 36.1% | 49.1% | 0% | 54.4% | 13.7% | 0% | 53.4% | 8.5% | 0% |
| `ppu_m530` | `EMPIRICAL` | 58.8% | 26.1% | 0% | 56.1% | 4.6% | 0% | 54.8% | 2.9% | 0% |
| `ppu_m890p` | `EMPIRICAL` | 55.8% | 29.6% | 0% | 56.0% | 5.5% | 0% | 54.6% | 3.4% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `ppu_m890p` (SOL) BS | `ppu_m890p` (SOL) TTFT ms | `ppu_m890p` (SOL) tok/s/gpu | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TTFT ms | `b300_sxm` (SOL) tok/s/gpu | `h100_sxm` (SOL) BS | `h100_sxm` (SOL) TTFT ms | `h100_sxm` (SOL) tok/s/gpu | `rtx4090` (SOL) BS | `rtx4090` (SOL) TTFT ms | `rtx4090` (SOL) tok/s/gpu | `rtx_pro_6000` (SOL) BS | `rtx_pro_6000` (SOL) TTFT ms | `rtx_pro_6000` (SOL) tok/s/gpu | `rtx5090` (SOL) BS | `rtx5090` (SOL) TTFT ms | `rtx5090` (SOL) tok/s/gpu | `rtx_pro_5000` (SOL) BS | `rtx_pro_5000` (SOL) TTFT ms | `rtx_pro_5000` (SOL) tok/s/gpu | `h20` (SOL) BS | `h20` (SOL) TTFT ms | `h20` (SOL) tok/s/gpu | `ascend_950pr` (SOL) BS | `ascend_950pr` (SOL) TTFT ms | `ascend_950pr` (SOL) tok/s/gpu | `h20_96gb` (SOL) BS | `h20_96gb` (SOL) TTFT ms | `h20_96gb` (SOL) tok/s/gpu | `ppu_m530` (SOL) BS | `ppu_m530` (SOL) TTFT ms | `ppu_m530` (SOL) tok/s/gpu | `h800_sxm` (SOL) BS | `h800_sxm` (SOL) TTFT ms | `h800_sxm` (SOL) tok/s/gpu | `mi308x` (SOL) BS | `mi308x` (SOL) TTFT ms | `mi308x` (SOL) tok/s/gpu | `ppu_m890l` (SOL) BS | `ppu_m890l` (SOL) TTFT ms | `ppu_m890l` (SOL) tok/s/gpu | `mi355x` (SOL) BS | `mi355x` (SOL) TTFT ms | `mi355x` (SOL) tok/s/gpu | `l20` (SOL) BS | `l20` (SOL) TTFT ms | `l20` (SOL) tok/s/gpu | `h200_sxm` (SOL) BS | `h200_sxm` (SOL) TTFT ms | `h200_sxm` (SOL) tok/s/gpu | `b200_sxm` (SOL) BS | `b200_sxm` (SOL) TTFT ms | `b200_sxm` (SOL) tok/s/gpu | `rtx4090_48gb` (SOL) BS | `rtx4090_48gb` (SOL) TTFT ms | `rtx4090_48gb` (SOL) tok/s/gpu | `gb300` (SOL) BS | `gb300` (SOL) TTFT ms | `gb300` (SOL) tok/s/gpu | `gb200` (SOL) BS | `gb200` (SOL) TTFT ms | `gb200` (SOL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TTFT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TTFT ms | `h20` (EMPIRICAL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TTFT ms | `gb200` (EMPIRICAL) tok/s/gpu | `h20_96gb` (EMPIRICAL) BS | `h20_96gb` (EMPIRICAL) TTFT ms | `h20_96gb` (EMPIRICAL) tok/s/gpu | `rtx4090` (EMPIRICAL) BS | `rtx4090` (EMPIRICAL) TTFT ms | `rtx4090` (EMPIRICAL) tok/s/gpu | `gb300` (EMPIRICAL) BS | `gb300` (EMPIRICAL) TTFT ms | `gb300` (EMPIRICAL) tok/s/gpu | `h800_sxm` (EMPIRICAL) BS | `h800_sxm` (EMPIRICAL) TTFT ms | `h800_sxm` (EMPIRICAL) tok/s/gpu | `mi355x` (EMPIRICAL) BS | `mi355x` (EMPIRICAL) TTFT ms | `mi355x` (EMPIRICAL) tok/s/gpu | `rtx_pro_5000` (EMPIRICAL) BS | `rtx_pro_5000` (EMPIRICAL) TTFT ms | `rtx_pro_5000` (EMPIRICAL) tok/s/gpu | `h100_sxm` (EMPIRICAL) BS | `h100_sxm` (EMPIRICAL) TTFT ms | `h100_sxm` (EMPIRICAL) tok/s/gpu | `mi308x` (EMPIRICAL) BS | `mi308x` (EMPIRICAL) TTFT ms | `mi308x` (EMPIRICAL) tok/s/gpu | `rtx5090` (EMPIRICAL) BS | `rtx5090` (EMPIRICAL) TTFT ms | `rtx5090` (EMPIRICAL) tok/s/gpu | `rtx4090_48gb` (EMPIRICAL) BS | `rtx4090_48gb` (EMPIRICAL) TTFT ms | `rtx4090_48gb` (EMPIRICAL) tok/s/gpu | `ascend_950pr` (EMPIRICAL) BS | `ascend_950pr` (EMPIRICAL) TTFT ms | `ascend_950pr` (EMPIRICAL) tok/s/gpu | `l20` (EMPIRICAL) BS | `l20` (EMPIRICAL) TTFT ms | `l20` (EMPIRICAL) tok/s/gpu | `ppu_m890l` (EMPIRICAL) BS | `ppu_m890l` (EMPIRICAL) TTFT ms | `ppu_m890l` (EMPIRICAL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TTFT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `h200_sxm` (EMPIRICAL) BS | `h200_sxm` (EMPIRICAL) TTFT ms | `h200_sxm` (EMPIRICAL) tok/s/gpu | `rtx_pro_6000` (EMPIRICAL) BS | `rtx_pro_6000` (EMPIRICAL) TTFT ms | `rtx_pro_6000` (EMPIRICAL) tok/s/gpu | `ppu_m530` (EMPIRICAL) BS | `ppu_m530` (EMPIRICAL) TTFT ms | `ppu_m530` (EMPIRICAL) tok/s/gpu | `ppu_m890p` (EMPIRICAL) BS | `ppu_m890p` (EMPIRICAL) TTFT ms | `ppu_m890p` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 1 | 317.2 | **12608** | 1 | 88.4 | **45252** | 1 | 356.5 | **11220** | 1 | 1149.7 | **3480** | 1 | 449.8 | **8892** | 1 | 442.6 | **9036** | 1 | 625.2 | **6396** | 1 | 1357.6 | **2948** | 1 | 484.9 | **8248** | 1 | 1357.6 | **2948** | 1 | 501.6 | **7976** | 1 | 356.4 | **11224** | 1 | 990.2 | **4040** | 1 | 331.8 | **12056** | 1 | 89.7 | **44612** | 1 | 1409.6 | **2836** | 1 | 280.8 | **14248** | 1 | 93.0 | **43004** | 1 | 1149.7 | **3480** | 1 | 85.4 | **46820** | 1 | 89.8 | **44520** | 1 | 140.0 | **28580** | 1 | 2167.1 | **1844** | 1 | 133.8 | **29892** | 1 | 2167.1 | **1844** | 1 | 1648.0 | **2428** | 1 | 125.6 | **31852** | 1 | 516.8 | **7740** | 1 | 133.4 | **29976** | 1 | 961.0 | **4164** | 1 | 516.9 | **7740** | 1 | 1580.7 | **2532** | 1 | 671.5 | **5956** | 1 | 1648.0 | **2428** | 1 | 729.9 | **5480** | 1 | 2053.4 | **1948** | 1 | 544.0 | **7352** | 1 | 131.3 | **30460** | 1 | 422.3 | **9472** | 1 | 661.5 | **6048** | 1 | 827.5 | **4832** | 1 | 515.9 | **7752** |
| 32000 | 1 | 3265.5 | **9792** | 1 | 532.9 | **60064** | 1 | 2069.4 | **15456** | 1 | 6223.3 | **5152** | 1 | 2821.1 | **11328** | 1 | 3306.0 | **9664** | 1 | 5020.3 | **6368** | 1 | 13330.3 | **2400** | 1 | 3477.5 | **9216** | 1 | 13330.3 | **2400** | 1 | 5497.6 | **5824** | 1 | 2068.4 | **15456** | 1 | 9721.7 | **3296** | 1 | 3531.5 | **9056** | 1 | 560.7 | **57056** | 1 | 8539.3 | **3744** | 1 | 2042.7 | **15680** | 1 | 622.5 | **51392** | 1 | 6223.3 | **5152** | 1 | 478.6 | **66848** | 1 | 564.2 | **56736** | 1 | 1075.3 | **29760** | 1 | 22273.4 | **1440** | 1 | 972.7 | **32896** | 1 | 22273.4 | **1440** | 1 | 10291.9 | **3104** | 1 | 844.0 | **37920** | 1 | 3425.3 | **9344** | 1 | 966.7 | **33088** | 1 | 8706.0 | **3680** | 1 | 3427.0 | **9344** | 1 | 16242.7 | **1984** | 1 | 5724.7 | **5600** | 1 | 10291.9 | **3104** | 1 | 6015.1 | **5312** | 1 | 14148.6 | **2272** | 1 | 6156.6 | **5184** | 1 | 940.5 | **34016** | 1 | 3393.5 | **9440** | 1 | 4861.2 | **6592** | 1 | 9589.7 | **3328** | 1 | 5689.8 | **5632** |
| 64000 | 1 | 8134.5 | **7872** | 1 | 1361.4 | **47040** | 1 | 4811.3 | **13312** | 1 | 14458.7 | **4416** | 1 | 6972.3 | **9152** | 1 | 8199.8 | **7808** | 1 | 12464.2 | **5120** | 1 | 31158.1 | **2048** | 1 | 8617.8 | **7424** | 1 | 31158.1 | **2048** | 1 | 13706.0 | **4672** | 1 | 4809.0 | **13312** | 1 | 22722.3 | **2816** | 1 | 8800.5 | **7296** | 1 | 1385.7 | **46208** | 1 | 19861.4 | **3200** | 1 | 4758.0 | **13440** | 1 | 1540.7 | **41536** | 1 | 14458.7 | **4416** | 1 | 1223.2 | **52352** | 1 | 1394.3 | **45888** | 1 | 2741.3 | **23360** | 1 | 53541.3 | **1216** | 1 | 2476.9 | **25856** | 1 | 53541.3 | **1216** | 1 | 24608.9 | **2624** | 1 | 2219.5 | **28864** | 1 | 8194.6 | **7808** | 1 | 2461.3 | **25984** | 1 | 22259.7 | **2880** | 1 | 8198.6 | **7808** | 1 | 39042.8 | **1664** | 1 | 14624.9 | **4352** | 1 | 24608.9 | **2624** | 1 | 15356.2 | **4160** | 1 | 33864.1 | **1920** | 1 | 15788.0 | **4032** | 1 | 2471.7 | **25920** | 1 | 8132.0 | **7872** | 1 | 12382.7 | **5184** | 1 | 24600.8 | **2624** | 1 | 14586.4 | **4416** |
# 各 ISL 详细拆解

## ISL=4000, `ppu_m890p` (SOL), BS=1, TTFT=317.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 157.651 | 49.7% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **2.0212 ms** × 78 层 = **157.651 ms** |
| Logits + Other | 0.574 | 0.2% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5598 ms** × 1 层 = **0.560 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0145 ms** × 1 层 = **0.014 ms** |
| * Elementwise / Norm | 10.148 | 3.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0578 ms** × 78 层 = **4.510 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0578 ms** × 78 层 = **4.510 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0145 ms** × 78 层 = **1.128 ms** |
| * GEMM | 16.555 | 5.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.1213 ms** × 78 层 = **9.460 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.0606 ms** × 78 层 = **4.730 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×256×6144 (float16)  → 单次 **0.0303 ms** × 78 层 = **2.365 ms** |
| * MoE Compute | 132.315 | 41.7% | `context_moe` (query_moe, memory): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **1.6964 ms** × 78 层 = **132.315 ms** |
| **总计** | **317.244** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:317.24 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `b300_sxm` (SOL), BS=1, TTFT=88.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 25.278 | 28.6% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **0.3241 ms** × 78 层 = **25.278 ms** |
| Logits + Other | 0.244 | 0.3% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0061 ms** × 1 层 = **0.006 ms** |
| * Elementwise / Norm | 4.313 | 4.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0246 ms** × 78 层 = **1.917 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0246 ms** × 78 层 = **1.917 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0061 ms** × 78 层 = **0.479 ms** |
| * GEMM | 2.325 | 2.6% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.0153 ms** × 78 层 = **1.196 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.0077 ms** × 78 层 = **0.598 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 4000×256×6144 (float16)  → 单次 **0.0068 ms** × 78 层 = **0.530 ms** |
| * MoE Compute | 56.234 | 63.6% | `context_moe` (query_moe, memory): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.7209 ms** × 78 层 = **56.234 ms** |
| **总计** | **88.394** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:88.39 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h100_sxm` (SOL), BS=1, TTFT=356.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 93.661 | 26.3% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **1.2008 ms** × 78 层 = **93.661 ms** |
| Logits + Other | 0.583 | 0.2% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5682 ms** × 1 层 = **0.568 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0147 ms** × 1 层 = **0.015 ms** |
| * Elementwise / Norm | 10.300 | 2.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0587 ms** × 78 层 = **4.578 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0587 ms** × 78 层 = **4.578 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0147 ms** × 78 层 = **1.144 ms** |
| * GEMM | 13.174 | 3.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×6144 (fp8)  → 单次 **0.1018 ms** × 78 层 = **7.939 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×6144×2048 (fp8)  → 单次 **0.0509 ms** × 78 层 = **3.970 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 4000×256×6144 (float16)  → 单次 **0.0162 ms** × 78 层 = **1.265 ms** |
| * MoE Compute | 238.738 | 67.0% | `context_moe` (query_moe, memory): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **3.0607 ms** × 78 层 = **238.738 ms** |
| **总计** | **356.456** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:356.46 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx4090` (SOL), BS=1, TTFT=1149.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 280.273 | 24.4% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **3.5932 ms** × 78 层 = **280.273 ms** |
| Logits + Other | 1.937 | 0.2% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.8884 ms** × 1 层 = **1.888 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0488 ms** × 1 层 = **0.049 ms** |
| * Elementwise / Norm | 34.231 | 3.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1950 ms** × 78 层 = **15.214 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1950 ms** × 78 层 = **15.214 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0488 ms** × 78 层 = **3.803 ms** |
| * GEMM | 39.841 | 3.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×6144 (fp8)  → 单次 **0.3046 ms** × 78 层 = **23.757 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×6144×2048 (fp8)  → 单次 **0.1523 ms** × 78 层 = **11.879 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 4000×256×6144 (float16)  → 单次 **0.0539 ms** × 78 层 = **4.205 ms** |
| * MoE Compute | 793.426 | 69.0% | `context_moe` (query_moe, memory): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **10.1721 ms** × 78 层 = **793.426 ms** |
| **总计** | **1149.708** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1149.71 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx_pro_6000` (SOL), BS=1, TTFT=449.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 130.851 | 29.1% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **1.6776 ms** × 78 层 = **130.851 ms** |
| Logits + Other | 1.223 | 0.3% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.1919 ms** × 1 层 = **1.192 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0308 ms** × 1 层 = **0.031 ms** |
| * Elementwise / Norm | 21.606 | 4.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1231 ms** × 78 层 = **9.603 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1231 ms** × 78 层 = **9.603 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0308 ms** × 78 层 = **2.401 ms** |
| * GEMM | 14.432 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.1007 ms** × 78 层 = **7.852 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.0503 ms** × 78 层 = **3.926 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 4000×256×6144 (float16)  → 单次 **0.0340 ms** × 78 层 = **2.654 ms** |
| * MoE Compute | 281.698 | 62.6% | `context_moe` (query_moe, memory): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **3.6115 ms** × 78 层 = **281.698 ms** |
| **总计** | **449.810** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:449.81 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx5090` (SOL), BS=1, TTFT=442.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 156.069 | 35.3% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **2.0009 ms** × 78 层 = **156.069 ms** |
| Logits + Other | 1.085 | 0.2% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.0575 ms** × 1 层 = **1.057 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0273 ms** × 1 层 = **0.027 ms** |
| * Elementwise / Norm | 19.169 | 4.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1092 ms** × 78 层 = **8.520 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1092 ms** × 78 层 = **8.520 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0273 ms** × 78 层 = **2.130 ms** |
| * GEMM | 16.393 | 3.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.1200 ms** × 78 层 = **9.358 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.0600 ms** × 78 层 = **4.679 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 4000×256×6144 (float16)  → 单次 **0.0302 ms** × 78 层 = **2.355 ms** |
| * MoE Compute | 249.929 | 56.5% | `context_moe` (query_moe, memory): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **3.2042 ms** × 78 层 = **249.929 ms** |
| **总计** | **442.645** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:442.64 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx_pro_5000` (SOL), BS=1, TTFT=625.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 238.344 | 38.1% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **3.0557 ms** × 78 层 = **238.344 ms** |
| Logits + Other | 1.453 | 0.2% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.4163 ms** × 1 层 = **1.416 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0366 ms** × 1 层 = **0.037 ms** |
| * Elementwise / Norm | 25.673 | 4.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1463 ms** × 78 层 = **11.410 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1463 ms** × 78 层 = **11.410 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0366 ms** × 78 层 = **2.853 ms** |
| * GEMM | 25.035 | 4.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.1834 ms** × 78 层 = **14.302 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.0917 ms** × 78 层 = **7.151 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×256×6144 (float16)  → 单次 **0.0459 ms** × 78 层 = **3.582 ms** |
| * MoE Compute | 334.726 | 53.5% | `context_moe` (query_moe, memory): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **4.2914 ms** × 78 层 = **334.726 ms** |
| **总计** | **625.231** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:625.23 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h20` (SOL), BS=1, TTFT=1357.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 625.881 | 46.1% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **8.0241 ms** × 78 层 = **625.881 ms** |
| Logits + Other | 0.476 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.4643 ms** × 1 层 = **0.464 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0120 ms** × 1 层 = **0.012 ms** |
| * Elementwise / Norm | 8.416 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0480 ms** × 78 层 = **3.740 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0480 ms** × 78 层 = **3.740 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0120 ms** × 78 层 = **0.935 ms** |
| * GEMM | 86.210 | 6.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×6144 (fp8)  → 单次 **0.6802 ms** × 78 层 = **53.052 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×6144×2048 (fp8)  → 单次 **0.3401 ms** × 78 层 = **26.526 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×256×6144 (float16)  → 单次 **0.0850 ms** × 78 层 = **6.632 ms** |
| * MoE Compute | 636.627 | 46.9% | `context_moe` (query_moe, compute): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **8.1619 ms** × 78 层 = **636.627 ms** |
| **总计** | **1357.610** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1357.61 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `ascend_950pr` (SOL), BS=1, TTFT=484.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 163.563 | 33.7% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **2.0970 ms** × 78 层 = **163.563 ms** |
| Logits + Other | 1.220 | 0.3% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.1897 ms** × 1 层 = **1.190 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0307 ms** × 1 层 = **0.031 ms** |
| * Elementwise / Norm | 21.565 | 4.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1229 ms** × 78 层 = **9.585 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1229 ms** × 78 层 = **9.585 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0307 ms** × 78 层 = **2.396 ms** |
| * GEMM | 17.371 | 3.6% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.1258 ms** × 78 层 = **9.815 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.0629 ms** × 78 层 = **4.907 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 4000×256×6144 (float16)  → 单次 **0.0340 ms** × 78 层 = **2.649 ms** |
| * MoE Compute | 281.170 | 58.0% | `context_moe` (query_moe, memory): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **3.6047 ms** × 78 层 = **281.170 ms** |
| **总计** | **484.891** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:484.89 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h20_96gb` (SOL), BS=1, TTFT=1357.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 625.881 | 46.1% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **8.0241 ms** × 78 层 = **625.881 ms** |
| Logits + Other | 0.476 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.4643 ms** × 1 层 = **0.464 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0120 ms** × 1 层 = **0.012 ms** |
| * Elementwise / Norm | 8.416 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0480 ms** × 78 层 = **3.740 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0480 ms** × 78 层 = **3.740 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0120 ms** × 78 层 = **0.935 ms** |
| * GEMM | 86.210 | 6.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×6144 (fp8)  → 单次 **0.6802 ms** × 78 层 = **53.052 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×6144×2048 (fp8)  → 单次 **0.3401 ms** × 78 层 = **26.526 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×256×6144 (float16)  → 单次 **0.0850 ms** × 78 层 = **6.632 ms** |
| * MoE Compute | 636.627 | 46.9% | `context_moe` (query_moe, compute): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **8.1619 ms** × 78 层 = **636.627 ms** |
| **总计** | **1357.610** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1357.61 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `ppu_m530` (SOL), BS=1, TTFT=501.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 266.498 | 53.1% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **3.4166 ms** × 78 层 = **266.498 ms** |
| Logits + Other | 0.814 | 0.2% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.7931 ms** × 1 层 = **0.793 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0205 ms** × 1 层 = **0.020 ms** |
| * Elementwise / Norm | 14.377 | 2.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0819 ms** × 78 层 = **6.390 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0819 ms** × 78 层 = **6.390 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0205 ms** × 78 层 = **1.597 ms** |
| * GEMM | 27.977 | 5.6% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.2050 ms** × 78 层 = **15.991 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.1025 ms** × 78 层 = **7.996 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×256×6144 (float16)  → 单次 **0.0512 ms** × 78 层 = **3.990 ms** |
| * MoE Compute | 191.896 | 38.3% | `context_moe` (query_moe, compute): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **2.4602 ms** × 78 层 = **191.896 ms** |
| **总计** | **501.561** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:501.56 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h800_sxm` (SOL), BS=1, TTFT=356.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 93.613 | 26.3% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **1.2002 ms** × 78 层 = **93.613 ms** |
| Logits + Other | 0.583 | 0.2% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5682 ms** × 1 层 = **0.568 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0147 ms** × 1 层 = **0.015 ms** |
| * Elementwise / Norm | 10.300 | 2.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0587 ms** × 78 层 = **4.578 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0587 ms** × 78 层 = **4.578 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0147 ms** × 78 层 = **1.144 ms** |
| * GEMM | 13.168 | 3.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×6144 (fp8)  → 单次 **0.1017 ms** × 78 层 = **7.935 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×6144×2048 (fp8)  → 单次 **0.0509 ms** × 78 层 = **3.968 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 4000×256×6144 (float16)  → 单次 **0.0162 ms** × 78 层 = **1.265 ms** |
| * MoE Compute | 238.738 | 67.0% | `context_moe` (query_moe, memory): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **3.0607 ms** × 78 层 = **238.738 ms** |
| **总计** | **356.402** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:356.40 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `mi308x` (SOL), BS=1, TTFT=990.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 456.307 | 46.1% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **5.8501 ms** × 78 层 = **456.307 ms** |
| Logits + Other | 0.368 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.3591 ms** × 1 层 = **0.359 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0093 ms** × 1 层 = **0.009 ms** |
| * Elementwise / Norm | 6.510 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0371 ms** × 78 层 = **2.893 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0371 ms** × 78 层 = **2.893 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0093 ms** × 78 层 = **0.723 ms** |
| * GEMM | 62.853 | 6.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×6144 (fp8)  → 单次 **0.4959 ms** × 78 层 = **38.679 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×6144×2048 (fp8)  → 单次 **0.2479 ms** × 78 层 = **19.339 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×256×6144 (float16)  → 单次 **0.0620 ms** × 78 层 = **4.835 ms** |
| * MoE Compute | 464.142 | 46.9% | `context_moe` (query_moe, compute): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **5.9505 ms** × 78 层 = **464.142 ms** |
| **总计** | **990.181** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:990.18 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `ppu_m890l` (SOL), BS=1, TTFT=331.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 170.823 | 51.5% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **2.1900 ms** × 78 层 = **170.823 ms** |
| Logits + Other | 0.574 | 0.2% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5598 ms** × 1 层 = **0.560 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0145 ms** × 1 层 = **0.014 ms** |
| * Elementwise / Norm | 10.148 | 3.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0578 ms** × 78 层 = **4.510 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0578 ms** × 78 层 = **4.510 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0145 ms** × 78 层 = **1.128 ms** |
| * GEMM | 17.938 | 5.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.1314 ms** × 78 层 = **10.250 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.0657 ms** × 78 层 = **5.125 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×256×6144 (float16)  → 单次 **0.0329 ms** × 78 层 = **2.563 ms** |
| * MoE Compute | 132.315 | 39.9% | `context_moe` (query_moe, memory): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **1.6964 ms** × 78 层 = **132.315 ms** |
| **总计** | **331.800** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:331.80 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `mi355x` (SOL), BS=1, TTFT=89.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 25.999 | 29.0% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **0.3333 ms** × 78 层 = **25.999 ms** |
| Logits + Other | 0.244 | 0.3% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0061 ms** × 1 层 = **0.006 ms** |
| * Elementwise / Norm | 4.313 | 4.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0246 ms** × 78 层 = **1.917 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0246 ms** × 78 层 = **1.917 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0061 ms** × 78 层 = **0.479 ms** |
| * GEMM | 2.870 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.0200 ms** × 78 层 = **1.560 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.0100 ms** × 78 层 = **0.780 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 4000×256×6144 (float16)  → 单次 **0.0068 ms** × 78 层 = **0.530 ms** |
| * MoE Compute | 56.234 | 62.7% | `context_moe` (query_moe, memory): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.7209 ms** × 78 层 = **56.234 ms** |
| **总计** | **89.660** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:89.66 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `l20` (SOL), BS=1, TTFT=1409.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 387.575 | 27.5% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **4.9689 ms** × 78 层 = **387.575 ms** |
| Logits + Other | 2.260 | 0.2% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **2.2031 ms** × 1 层 = **2.203 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0569 ms** × 1 层 = **0.057 ms** |
| * Elementwise / Norm | 39.936 | 2.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.2276 ms** × 78 层 = **17.749 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.2276 ms** × 78 层 = **17.749 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0569 ms** × 78 层 = **4.437 ms** |
| * GEMM | 54.185 | 3.8% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×6144 (fp8)  → 单次 **0.4212 ms** × 78 层 = **32.852 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×6144×2048 (fp8)  → 单次 **0.2106 ms** × 78 层 = **16.426 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 4000×256×6144 (float16)  → 单次 **0.0629 ms** × 78 层 = **4.906 ms** |
| * MoE Compute | 925.663 | 65.7% | `context_moe` (query_moe, memory): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **11.8675 ms** × 78 层 = **925.663 ms** |
| **总计** | **1409.619** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1409.62 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h200_sxm` (SOL), BS=1, TTFT=280.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 93.661 | 33.4% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **1.2008 ms** × 78 层 = **93.661 ms** |
| Logits + Other | 0.407 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.3966 ms** × 1 层 = **0.397 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0102 ms** × 1 层 = **0.010 ms** |
| * Elementwise / Norm | 7.188 | 2.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0410 ms** × 78 层 = **3.195 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0410 ms** × 78 层 = **3.195 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0102 ms** × 78 层 = **0.799 ms** |
| * GEMM | 12.901 | 4.6% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×6144 (fp8)  → 单次 **0.1018 ms** × 78 层 = **7.939 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×6144×2048 (fp8)  → 单次 **0.0509 ms** × 78 层 = **3.970 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×256×6144 (float16)  → 单次 **0.0127 ms** × 78 层 = **0.992 ms** |
| * MoE Compute | 166.619 | 59.3% | `context_moe` (query_moe, memory): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **2.1361 ms** × 78 层 = **166.619 ms** |
| **总计** | **280.776** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:280.78 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `b200_sxm` (SOL), BS=1, TTFT=93.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.078 | 31.3% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **0.3728 ms** × 78 层 = **29.078 ms** |
| Logits + Other | 0.244 | 0.3% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0061 ms** × 1 层 = **0.006 ms** |
| * Elementwise / Norm | 4.313 | 4.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0246 ms** × 78 层 = **1.917 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0246 ms** × 78 层 = **1.917 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0061 ms** × 78 层 = **0.479 ms** |
| * GEMM | 3.147 | 3.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.0224 ms** × 78 层 = **1.745 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.0112 ms** × 78 层 = **0.872 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 4000×256×6144 (float16)  → 单次 **0.0068 ms** × 78 层 = **0.530 ms** |
| * MoE Compute | 56.234 | 60.5% | `context_moe` (query_moe, memory): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.7209 ms** × 78 层 = **56.234 ms** |
| **总计** | **93.016** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:93.02 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx4090_48gb` (SOL), BS=1, TTFT=1149.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 280.273 | 24.4% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **3.5932 ms** × 78 层 = **280.273 ms** |
| Logits + Other | 1.937 | 0.2% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.8884 ms** × 1 层 = **1.888 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0488 ms** × 1 层 = **0.049 ms** |
| * Elementwise / Norm | 34.231 | 3.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1950 ms** × 78 层 = **15.214 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1950 ms** × 78 层 = **15.214 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0488 ms** × 78 层 = **3.803 ms** |
| * GEMM | 39.841 | 3.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×6144 (fp8)  → 单次 **0.3046 ms** × 78 层 = **23.757 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×6144×2048 (fp8)  → 单次 **0.1523 ms** × 78 层 = **11.879 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 4000×256×6144 (float16)  → 单次 **0.0539 ms** × 78 层 = **4.205 ms** |
| * MoE Compute | 793.426 | 69.0% | `context_moe` (query_moe, memory): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **10.1721 ms** × 78 层 = **793.426 ms** |
| **总计** | **1149.708** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1149.71 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `gb300` (SOL), BS=1, TTFT=85.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 22.543 | 26.4% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **0.2890 ms** × 78 层 = **22.543 ms** |
| Logits + Other | 0.244 | 0.3% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0061 ms** × 1 层 = **0.006 ms** |
| * Elementwise / Norm | 4.313 | 5.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0246 ms** × 78 层 = **1.917 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0246 ms** × 78 层 = **1.917 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0061 ms** × 78 层 = **0.479 ms** |
| * GEMM | 2.100 | 2.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.0134 ms** × 78 层 = **1.047 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 4000×256×6144 (float16)  → 单次 **0.0068 ms** × 78 层 = **0.530 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.0067 ms** × 78 层 = **0.523 ms** |
| * MoE Compute | 56.234 | 65.8% | `context_moe` (query_moe, memory): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.7209 ms** × 78 层 = **56.234 ms** |
| **总计** | **85.434** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:85.43 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `gb200` (SOL), BS=1, TTFT=89.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 26.170 | 29.1% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **0.3355 ms** × 78 层 = **26.170 ms** |
| Logits + Other | 0.244 | 0.3% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0061 ms** × 1 层 = **0.006 ms** |
| * Elementwise / Norm | 4.313 | 4.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0246 ms** × 78 层 = **1.917 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0246 ms** × 78 层 = **1.917 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0061 ms** × 78 层 = **0.479 ms** |
| * GEMM | 2.885 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.0201 ms** × 78 层 = **1.570 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.0101 ms** × 78 层 = **0.785 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 4000×256×6144 (float16)  → 单次 **0.0068 ms** × 78 层 = **0.530 ms** |
| * MoE Compute | 56.234 | 62.6% | `context_moe` (query_moe, memory): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.7209 ms** × 78 层 = **56.234 ms** |
| **总计** | **89.847** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:89.85 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `b200_sxm` (SOL), BS=1, TTFT=622.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 395.270 | 63.5% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **5.0676 ms** × 78 层 = **395.270 ms** |
| Logits + Other | 0.287 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 1 层 = **0.049 ms** |
| * Elementwise / Norm | 34.505 | 5.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 78 层 = **15.335 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 78 层 = **15.335 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 78 层 = **3.834 ms** |
| * GEMM | 24.962 | 4.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.1790 ms** × 78 层 = **13.959 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.0895 ms** × 78 层 = **6.979 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.0516 ms** × 78 层 = **4.024 ms** |
| * MoE Compute | 167.504 | 26.9% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **2.1475 ms** × 78 层 = **167.504 ms** |
| **总计** | **622.527** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:622.53 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h20_96gb` (SOL), BS=1, TTFT=13330.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7479.710 | 56.1% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **95.8937 ms** × 78 层 = **7479.710 ms** |
| Logits + Other | 0.560 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.4643 ms** × 1 层 = **0.464 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0959 ms** × 1 层 = **0.096 ms** |
| * Elementwise / Norm | 67.326 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.3836 ms** × 78 层 = **29.923 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.3836 ms** × 78 层 = **29.923 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0959 ms** × 78 层 = **7.481 ms** |
| * GEMM | 689.680 | 5.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (fp8)  → 单次 **5.4413 ms** × 78 层 = **424.418 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (fp8)  → 单次 **2.7206 ms** × 78 层 = **212.209 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×256×6144 (float16)  → 单次 **0.6802 ms** × 78 层 = **53.052 ms** |
| * MoE Compute | 5093.019 | 38.2% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **65.2951 ms** × 78 层 = **5093.019 ms** |
| **总计** | **13330.295** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:13330.29 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `b300_sxm` (SOL), BS=1, TTFT=532.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 364.869 | 68.5% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **4.6778 ms** × 78 层 = **364.869 ms** |
| Logits + Other | 0.287 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 1 层 = **0.049 ms** |
| * Elementwise / Norm | 34.505 | 6.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 78 层 = **15.335 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 78 层 = **15.335 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 78 层 = **3.834 ms** |
| * GEMM | 18.382 | 3.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.1227 ms** × 78 层 = **9.572 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.0614 ms** × 78 层 = **4.786 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.0516 ms** × 78 层 = **4.024 ms** |
| * MoE Compute | 114.860 | 21.6% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **1.4726 ms** × 78 层 = **114.860 ms** |
| **总计** | **532.902** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:532.90 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `l20` (SOL), BS=1, TTFT=8539.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4631.787 | 54.2% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **59.3819 ms** × 78 层 = **4631.787 ms** |
| Logits + Other | 2.658 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **2.2031 ms** × 1 层 = **2.203 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.4551 ms** × 1 层 = **0.455 ms** |
| * Elementwise / Norm | 319.488 | 3.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.8204 ms** × 78 层 = **141.995 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.8204 ms** × 78 层 = **141.995 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.4551 ms** × 78 层 = **35.499 ms** |
| * GEMM | 431.491 | 5.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (fp8)  → 单次 **3.3695 ms** × 78 层 = **262.820 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (fp8)  → 单次 **1.6847 ms** × 78 层 = **131.410 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.4777 ms** × 78 层 = **37.262 ms** |
| * MoE Compute | 3153.836 | 36.9% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **40.4338 ms** × 78 层 = **3153.836 ms** |
| **总计** | **8539.260** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:8539.26 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h20` (SOL), BS=1, TTFT=13330.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7479.710 | 56.1% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **95.8937 ms** × 78 层 = **7479.710 ms** |
| Logits + Other | 0.560 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.4643 ms** × 1 层 = **0.464 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0959 ms** × 1 层 = **0.096 ms** |
| * Elementwise / Norm | 67.326 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.3836 ms** × 78 层 = **29.923 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.3836 ms** × 78 层 = **29.923 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0959 ms** × 78 层 = **7.481 ms** |
| * GEMM | 689.680 | 5.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (fp8)  → 单次 **5.4413 ms** × 78 层 = **424.418 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (fp8)  → 单次 **2.7206 ms** × 78 层 = **212.209 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×256×6144 (float16)  → 单次 **0.6802 ms** × 78 层 = **53.052 ms** |
| * MoE Compute | 5093.019 | 38.2% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **65.2951 ms** × 78 层 = **5093.019 ms** |
| **总计** | **13330.295** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:13330.29 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h100_sxm` (SOL), BS=1, TTFT=2069.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1119.310 | 54.1% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **14.3501 ms** × 78 层 = **1119.310 ms** |
| Logits + Other | 0.686 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5682 ms** × 1 层 = **0.568 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1174 ms** × 1 层 = **0.117 ms** |
| * Elementwise / Norm | 82.399 | 4.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 78 层 = **36.622 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 78 层 = **36.622 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1174 ms** × 78 层 = **9.155 ms** |
| * GEMM | 104.879 | 5.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (fp8)  → 单次 **0.8143 ms** × 78 层 = **63.513 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (fp8)  → 单次 **0.4071 ms** × 78 层 = **31.756 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.1232 ms** × 78 层 = **9.610 ms** |
| * MoE Compute | 762.150 | 36.8% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **9.7712 ms** × 78 层 = **762.150 ms** |
| **总计** | **2069.424** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2069.42 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h800_sxm` (SOL), BS=1, TTFT=2068.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1118.744 | 54.1% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **14.3429 ms** × 78 层 = **1118.744 ms** |
| Logits + Other | 0.686 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5682 ms** × 1 层 = **0.568 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1174 ms** × 1 层 = **0.117 ms** |
| * Elementwise / Norm | 82.399 | 4.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 78 层 = **36.622 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 78 层 = **36.622 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1174 ms** × 78 层 = **9.155 ms** |
| * GEMM | 104.831 | 5.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (fp8)  → 单次 **0.8139 ms** × 78 层 = **63.480 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (fp8)  → 单次 **0.4069 ms** × 78 层 = **31.740 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.1232 ms** × 78 层 = **9.610 ms** |
| * MoE Compute | 761.765 | 36.8% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **9.7662 ms** × 78 层 = **761.765 ms** |
| **总计** | **2068.425** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2068.42 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `gb300` (SOL), BS=1, TTFT=478.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 326.724 | 68.3% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **4.1888 ms** × 78 层 = **326.724 ms** |
| Logits + Other | 0.287 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 1 层 = **0.049 ms** |
| * Elementwise / Norm | 34.505 | 7.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 78 层 = **15.335 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 78 层 = **15.335 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 78 层 = **3.834 ms** |
| * GEMM | 16.587 | 3.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.1074 ms** × 78 层 = **8.375 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.0537 ms** × 78 层 = **4.188 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.0516 ms** × 78 层 = **4.024 ms** |
| * MoE Compute | 100.502 | 21.0% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **1.2885 ms** × 78 层 = **100.502 ms** |
| **总计** | **478.605** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:478.61 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx_pro_6000` (SOL), BS=1, TTFT=2821.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1778.714 | 63.0% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **22.8040 ms** × 78 层 = **1778.714 ms** |
| Logits + Other | 1.438 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.1919 ms** × 1 层 = **1.192 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2462 ms** × 1 层 = **0.246 ms** |
| * Elementwise / Norm | 172.848 | 6.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.9849 ms** × 78 层 = **76.821 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.9849 ms** × 78 层 = **76.821 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2462 ms** × 78 层 = **19.205 ms** |
| * GEMM | 114.380 | 4.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.8053 ms** × 78 层 = **62.814 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.4027 ms** × 78 层 = **31.407 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.2585 ms** × 78 层 = **20.159 ms** |
| * MoE Compute | 753.767 | 26.7% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **9.6637 ms** × 78 层 = **753.767 ms** |
| **总计** | **2821.146** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2821.15 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx_pro_5000` (SOL), BS=1, TTFT=5020.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3239.915 | 64.5% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **41.5374 ms** × 78 层 = **3239.915 ms** |
| Logits + Other | 1.709 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.4163 ms** × 1 层 = **1.416 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2926 ms** × 1 层 = **0.293 ms** |
| * Elementwise / Norm | 205.385 | 4.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.1703 ms** × 78 层 = **91.282 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.1703 ms** × 78 层 = **91.282 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2926 ms** × 78 层 = **22.821 ms** |
| * GEMM | 200.279 | 4.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (nvfp4)  → 单次 **1.4669 ms** × 78 层 = **114.415 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.7334 ms** × 78 层 = **57.208 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×256×6144 (float16)  → 单次 **0.3674 ms** × 78 层 = **28.656 ms** |
| * MoE Compute | 1372.981 | 27.3% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **17.6023 ms** × 78 层 = **1372.981 ms** |
| **总计** | **5020.269** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5020.27 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `mi355x` (SOL), BS=1, TTFT=560.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 353.410 | 63.0% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **4.5309 ms** × 78 层 = **353.410 ms** |
| Logits + Other | 0.287 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 1 层 = **0.049 ms** |
| * Elementwise / Norm | 34.505 | 6.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 78 层 = **15.335 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 78 层 = **15.335 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 78 层 = **3.834 ms** |
| * GEMM | 22.745 | 4.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.1600 ms** × 78 层 = **12.480 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.0800 ms** × 78 层 = **6.240 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.0516 ms** × 78 层 = **4.024 ms** |
| * MoE Compute | 149.765 | 26.7% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **1.9201 ms** × 78 层 = **149.765 ms** |
| **总计** | **560.712** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:560.71 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `ppu_m890p` (SOL), BS=1, TTFT=3265.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2143.028 | 65.6% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **27.4747 ms** × 78 层 = **2143.028 ms** |
| Logits + Other | 0.676 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5598 ms** × 1 层 = **0.560 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1157 ms** × 1 层 = **0.116 ms** |
| * Elementwise / Norm | 81.188 | 2.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4626 ms** × 78 层 = **36.083 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4626 ms** × 78 层 = **36.083 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1157 ms** × 78 层 = **9.021 ms** |
| * GEMM | 132.439 | 4.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.9702 ms** × 78 层 = **75.679 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.4851 ms** × 78 层 = **37.840 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×256×6144 (float16)  → 单次 **0.2426 ms** × 78 层 = **18.920 ms** |
| * MoE Compute | 908.153 | 27.8% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **11.6430 ms** × 78 层 = **908.153 ms** |
| **总计** | **3265.483** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3265.48 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h200_sxm` (SOL), BS=1, TTFT=2042.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1119.310 | 54.8% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **14.3501 ms** × 78 层 = **1119.310 ms** |
| Logits + Other | 0.478 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.3966 ms** × 1 层 = **0.397 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0819 ms** × 1 层 = **0.082 ms** |
| * Elementwise / Norm | 57.508 | 2.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.3277 ms** × 78 层 = **25.559 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.3277 ms** × 78 层 = **25.559 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0819 ms** × 78 层 = **6.390 ms** |
| * GEMM | 103.208 | 5.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (fp8)  → 单次 **0.8143 ms** × 78 层 = **63.513 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (fp8)  → 单次 **0.4071 ms** × 78 层 = **31.756 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×256×6144 (float16)  → 单次 **0.1018 ms** × 78 层 = **7.939 ms** |
| * MoE Compute | 762.150 | 37.3% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **9.7712 ms** × 78 层 = **762.150 ms** |
| **总计** | **2042.654** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2042.65 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `ascend_950pr` (SOL), BS=1, TTFT=3477.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2223.392 | 63.9% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **28.5050 ms** × 78 层 = **2223.392 ms** |
| Logits + Other | 1.435 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.1897 ms** × 1 层 = **1.190 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2458 ms** × 1 层 = **0.246 ms** |
| * Elementwise / Norm | 172.524 | 5.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.9830 ms** × 78 层 = **76.677 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.9830 ms** × 78 层 = **76.677 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2458 ms** × 78 层 = **19.169 ms** |
| * GEMM | 137.897 | 4.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (nvfp4)  → 单次 **1.0066 ms** × 78 层 = **78.517 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.5033 ms** × 78 层 = **39.259 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.2580 ms** × 78 层 = **20.121 ms** |
| * MoE Compute | 942.208 | 27.1% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **12.0796 ms** × 78 层 = **942.208 ms** |
| **总计** | **3477.457** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3477.46 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `gb200` (SOL), BS=1, TTFT=564.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 355.743 | 63.1% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **4.5608 ms** × 78 层 = **355.743 ms** |
| Logits + Other | 0.287 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 1 层 = **0.049 ms** |
| * Elementwise / Norm | 34.505 | 6.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 78 层 = **15.335 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 78 层 = **15.335 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 78 层 = **3.834 ms** |
| * GEMM | 22.868 | 4.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.1611 ms** × 78 层 = **12.563 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.0805 ms** × 78 层 = **6.281 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.0516 ms** × 78 层 = **4.024 ms** |
| * MoE Compute | 150.753 | 26.7% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **1.9327 ms** × 78 层 = **150.753 ms** |
| **总计** | **564.156** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:564.16 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `mi308x` (SOL), BS=1, TTFT=9721.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5453.188 | 56.1% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **69.9127 ms** × 78 层 = **5453.188 ms** |
| Logits + Other | 0.433 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.3591 ms** × 1 层 = **0.359 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0742 ms** × 1 层 = **0.074 ms** |
| * Elementwise / Norm | 52.083 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.2968 ms** × 78 层 = **23.148 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.2968 ms** × 78 层 = **23.148 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0742 ms** × 78 层 = **5.787 ms** |
| * GEMM | 502.821 | 5.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (fp8)  → 单次 **3.9670 ms** × 78 层 = **309.428 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (fp8)  → 单次 **1.9835 ms** × 78 层 = **154.714 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×256×6144 (float16)  → 单次 **0.4959 ms** × 78 层 = **38.679 ms** |
| * MoE Compute | 3713.137 | 38.2% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **47.6043 ms** × 78 层 = **3713.137 ms** |
| **总计** | **9721.661** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:9721.66 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx4090` (SOL), BS=1, TTFT=6223.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3349.462 | 53.8% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **42.9418 ms** × 78 层 = **3349.462 ms** |
| Logits + Other | 2.278 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.8884 ms** × 1 层 = **1.888 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.3901 ms** × 1 层 = **0.390 ms** |
| * Elementwise / Norm | 273.847 | 4.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.5604 ms** × 78 层 = **121.710 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.5604 ms** × 78 层 = **121.710 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.3901 ms** × 78 层 = **30.427 ms** |
| * GEMM | 317.024 | 5.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (fp8)  → 单次 **2.4366 ms** × 78 层 = **190.057 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (fp8)  → 单次 **1.2183 ms** × 78 层 = **95.029 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.4095 ms** × 78 层 = **31.939 ms** |
| * MoE Compute | 2280.686 | 36.6% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **29.2396 ms** × 78 层 = **2280.686 ms** |
| **总计** | **6223.298** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:6223.30 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx5090` (SOL), BS=1, TTFT=3306.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2121.951 | 64.2% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **27.2045 ms** × 78 层 = **2121.951 ms** |
| Logits + Other | 1.276 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.0575 ms** × 1 层 = **1.057 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2185 ms** × 1 层 = **0.218 ms** |
| * Elementwise / Norm | 153.354 | 4.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.8738 ms** × 78 层 = **68.157 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.8738 ms** × 78 层 = **68.157 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2185 ms** × 78 层 = **17.039 ms** |
| * GEMM | 131.041 | 4.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.9598 ms** × 78 层 = **74.868 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.4799 ms** × 78 层 = **37.434 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×256×6144 (float16)  → 单次 **0.2402 ms** × 78 层 = **18.739 ms** |
| * MoE Compute | 898.411 | 27.2% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **11.5181 ms** × 78 层 = **898.411 ms** |
| **总计** | **3306.032** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3306.03 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `ppu_m890l` (SOL), BS=1, TTFT=3531.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2322.080 | 65.8% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **29.7703 ms** × 78 层 = **2322.080 ms** |
| Logits + Other | 0.676 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5598 ms** × 1 层 = **0.560 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1157 ms** × 1 层 = **0.116 ms** |
| * Elementwise / Norm | 81.188 | 2.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4626 ms** × 78 层 = **36.083 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4626 ms** × 78 层 = **36.083 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1157 ms** × 78 层 = **9.021 ms** |
| * GEMM | 143.504 | 4.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (nvfp4)  → 单次 **1.0513 ms** × 78 层 = **82.002 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.5257 ms** × 78 层 = **41.001 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×256×6144 (float16)  → 单次 **0.2628 ms** × 78 层 = **20.501 ms** |
| * MoE Compute | 984.030 | 27.9% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **12.6158 ms** × 78 层 = **984.030 ms** |
| **总计** | **3531.477** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3531.48 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx4090_48gb` (SOL), BS=1, TTFT=6223.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3349.462 | 53.8% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **42.9418 ms** × 78 层 = **3349.462 ms** |
| Logits + Other | 2.278 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.8884 ms** × 1 层 = **1.888 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.3901 ms** × 1 层 = **0.390 ms** |
| * Elementwise / Norm | 273.847 | 4.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.5604 ms** × 78 层 = **121.710 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.5604 ms** × 78 层 = **121.710 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.3901 ms** × 78 层 = **30.427 ms** |
| * GEMM | 317.024 | 5.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (fp8)  → 单次 **2.4366 ms** × 78 层 = **190.057 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (fp8)  → 单次 **1.2183 ms** × 78 层 = **95.029 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 32000×256×6144 (float16)  → 单次 **0.4095 ms** × 78 层 = **31.939 ms** |
| * MoE Compute | 2280.686 | 36.6% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **29.2396 ms** × 78 层 = **2280.686 ms** |
| **总计** | **6223.298** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:6223.30 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `ppu_m530` (SOL), BS=1, TTFT=5497.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3622.635 | 65.9% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **46.4440 ms** × 78 层 = **3622.635 ms** |
| Logits + Other | 0.957 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.7931 ms** × 1 层 = **0.793 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1638 ms** × 1 层 = **0.164 ms** |
| * Elementwise / Norm | 115.016 | 2.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.6554 ms** × 78 层 = **51.118 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.6554 ms** × 78 层 = **51.118 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1638 ms** × 78 层 = **12.780 ms** |
| * GEMM | 223.813 | 4.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×6144 (nvfp4)  → 单次 **1.6401 ms** × 78 层 = **127.931 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.8201 ms** × 78 层 = **63.965 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×256×6144 (float16)  → 单次 **0.4092 ms** × 78 层 = **31.918 ms** |
| * MoE Compute | 1535.167 | 27.9% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **19.6816 ms** × 78 层 = **1535.167 ms** |
| **总计** | **5497.587** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5497.59 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h20` (SOL), BS=1, TTFT=31158.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19457.367 | 62.4% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **249.4534 ms** × 78 层 = **19457.367 ms** |
| Logits + Other | 0.656 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.4643 ms** × 1 层 = **0.464 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 1 层 = **0.192 ms** |
| * Elementwise / Norm | 134.653 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.7673 ms** × 78 层 = **59.846 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.7673 ms** × 78 层 = **59.846 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 78 层 = **14.961 ms** |
| * GEMM | 1379.359 | 4.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×6144 (fp8)  → 单次 **10.8825 ms** × 78 层 = **848.836 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×6144×2048 (fp8)  → 单次 **5.4413 ms** × 78 层 = **424.418 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×256×6144 (float16)  → 单次 **1.3603 ms** × 78 层 = **106.105 ms** |
| * MoE Compute | 10186.037 | 32.7% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **130.5902 ms** × 78 层 = **10186.037 ms** |
| **总计** | **31158.072** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:31158.07 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `b200_sxm` (SOL), BS=1, TTFT=1540.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1086.404 | 70.5% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **13.9283 ms** × 78 层 = **1086.404 ms** |
| Logits + Other | 0.336 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 1 层 = **0.098 ms** |
| * Elementwise / Norm | 69.009 | 4.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 78 层 = **30.671 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 78 层 = **30.671 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 78 层 = **7.668 ms** |
| * GEMM | 49.894 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×6144 (nvfp4)  → 单次 **0.3579 ms** × 78 层 = **27.917 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×6144×2048 (nvfp4)  → 单次 **0.1790 ms** × 78 层 = **13.959 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 64000×256×6144 (float16)  → 单次 **0.1028 ms** × 78 层 = **8.018 ms** |
| * MoE Compute | 335.007 | 21.7% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **4.2950 ms** × 78 层 = **335.007 ms** |
| **总计** | **1540.651** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1540.65 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `b300_sxm` (SOL), BS=1, TTFT=1361.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1025.603 | 75.3% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **13.1488 ms** × 78 层 = **1025.603 ms** |
| Logits + Other | 0.336 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 1 层 = **0.098 ms** |
| * Elementwise / Norm | 69.009 | 5.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 78 层 = **30.671 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 78 层 = **30.671 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 78 层 = **7.668 ms** |
| * GEMM | 36.733 | 2.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×6144 (nvfp4)  → 单次 **0.2454 ms** × 78 层 = **19.143 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×6144×2048 (nvfp4)  → 单次 **0.1227 ms** × 78 层 = **9.572 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 64000×256×6144 (float16)  → 单次 **0.1028 ms** × 78 层 = **8.018 ms** |
| * MoE Compute | 229.719 | 16.9% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **2.9451 ms** × 78 层 = **229.719 ms** |
| **总计** | **1361.401** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1361.40 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `gb200` (SOL), BS=1, TTFT=1394.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 977.764 | 70.1% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **12.5354 ms** × 78 层 = **977.764 ms** |
| Logits + Other | 0.336 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 1 层 = **0.098 ms** |
| * Elementwise / Norm | 69.009 | 4.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 78 层 = **30.671 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 78 层 = **30.671 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 78 层 = **7.668 ms** |
| * GEMM | 45.706 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×6144 (nvfp4)  → 单次 **0.3221 ms** × 78 层 = **25.126 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×6144×2048 (nvfp4)  → 单次 **0.1611 ms** × 78 层 = **12.563 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 64000×256×6144 (float16)  → 单次 **0.1028 ms** × 78 层 = **8.018 ms** |
| * MoE Compute | 301.507 | 21.6% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **3.8655 ms** × 78 层 = **301.507 ms** |
| **总计** | **1394.322** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1394.32 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h20_96gb` (SOL), BS=1, TTFT=31158.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19457.367 | 62.4% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **249.4534 ms** × 78 层 = **19457.367 ms** |
| Logits + Other | 0.656 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.4643 ms** × 1 层 = **0.464 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 1 层 = **0.192 ms** |
| * Elementwise / Norm | 134.653 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.7673 ms** × 78 层 = **59.846 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.7673 ms** × 78 层 = **59.846 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 78 层 = **14.961 ms** |
| * GEMM | 1379.359 | 4.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×6144 (fp8)  → 单次 **10.8825 ms** × 78 层 = **848.836 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×6144×2048 (fp8)  → 单次 **5.4413 ms** × 78 层 = **424.418 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×256×6144 (float16)  → 单次 **1.3603 ms** × 78 层 = **106.105 ms** |
| * MoE Compute | 10186.037 | 32.7% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **130.5902 ms** × 78 层 = **10186.037 ms** |
| **总计** | **31158.072** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:31158.07 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `gb300` (SOL), BS=1, TTFT=1223.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 919.726 | 75.2% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **11.7914 ms** × 78 层 = **919.726 ms** |
| Logits + Other | 0.336 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 1 层 = **0.098 ms** |
| * Elementwise / Norm | 69.009 | 5.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 78 层 = **30.671 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 78 层 = **30.671 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 78 层 = **7.668 ms** |
| * GEMM | 33.143 | 2.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×6144 (nvfp4)  → 单次 **0.2147 ms** × 78 层 = **16.750 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×6144×2048 (nvfp4)  → 单次 **0.1074 ms** × 78 层 = **8.375 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 64000×256×6144 (float16)  → 单次 **0.1028 ms** × 78 层 = **8.018 ms** |
| * MoE Compute | 201.004 | 16.4% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **2.5770 ms** × 78 层 = **201.004 ms** |
| **总计** | **1223.220** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1223.22 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h100_sxm` (SOL), BS=1, TTFT=4811.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2911.719 | 60.5% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **37.3297 ms** × 78 层 = **2911.719 ms** |
| Logits + Other | 0.803 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5682 ms** × 1 层 = **0.568 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.2348 ms** × 1 层 = **0.235 ms** |
| * Elementwise / Norm | 164.799 | 3.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.9390 ms** × 78 层 = **73.244 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.9390 ms** × 78 层 = **73.244 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.2348 ms** × 78 层 = **18.311 ms** |
| * GEMM | 209.685 | 4.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×6144 (fp8)  → 单次 **1.6285 ms** × 78 层 = **127.025 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×6144×2048 (fp8)  → 单次 **0.8143 ms** × 78 层 = **63.513 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 64000×256×6144 (float16)  → 单次 **0.2455 ms** × 78 层 = **19.147 ms** |
| * MoE Compute | 1524.301 | 31.7% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **19.5423 ms** × 78 层 = **1524.301 ms** |
| **总计** | **4811.306** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4811.31 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h800_sxm` (SOL), BS=1, TTFT=4809.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2910.248 | 60.5% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **37.3109 ms** × 78 层 = **2910.248 ms** |
| Logits + Other | 0.803 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5682 ms** × 1 层 = **0.568 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.2348 ms** × 1 层 = **0.235 ms** |
| * Elementwise / Norm | 164.799 | 3.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.9390 ms** × 78 层 = **73.244 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.9390 ms** × 78 层 = **73.244 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.2348 ms** × 78 层 = **18.311 ms** |
| * GEMM | 209.588 | 4.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×6144 (fp8)  → 单次 **1.6277 ms** × 78 层 = **126.961 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×6144×2048 (fp8)  → 单次 **0.8139 ms** × 78 层 = **63.480 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 64000×256×6144 (float16)  → 单次 **0.2455 ms** × 78 层 = **19.147 ms** |
| * MoE Compute | 1523.531 | 31.7% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **19.5324 ms** × 78 层 = **1523.531 ms** |
| **总计** | **4808.969** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4808.97 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `mi355x` (SOL), BS=1, TTFT=1385.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 971.353 | 70.1% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **12.4532 ms** × 78 层 = **971.353 ms** |
| Logits + Other | 0.336 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 1 层 = **0.098 ms** |
| * Elementwise / Norm | 69.009 | 5.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 78 层 = **30.671 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 78 层 = **30.671 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 78 层 = **7.668 ms** |
| * GEMM | 45.459 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×6144 (nvfp4)  → 单次 **0.3200 ms** × 78 层 = **24.961 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×6144×2048 (nvfp4)  → 单次 **0.1600 ms** × 78 层 = **12.480 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 64000×256×6144 (float16)  → 单次 **0.1028 ms** × 78 层 = **8.018 ms** |
| * MoE Compute | 299.530 | 21.6% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **3.8401 ms** × 78 层 = **299.530 ms** |
| **总计** | **1385.687** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1385.69 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `ascend_950pr` (SOL), BS=1, TTFT=8617.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6111.024 | 70.9% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **78.3465 ms** × 78 层 = **6111.024 ms** |
| Logits + Other | 1.681 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.1897 ms** × 1 层 = **1.190 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4915 ms** × 1 层 = **0.492 ms** |
| * Elementwise / Norm | 345.047 | 4.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **1.9661 ms** × 78 层 = **153.354 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **1.9661 ms** × 78 层 = **153.354 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4915 ms** × 78 层 = **38.339 ms** |
| * GEMM | 275.641 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×6144 (nvfp4)  → 单次 **2.0133 ms** × 78 层 = **157.035 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×6144×2048 (nvfp4)  → 单次 **1.0066 ms** × 78 层 = **78.517 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 64000×256×6144 (float16)  → 单次 **0.5140 ms** × 78 层 = **40.089 ms** |
| * MoE Compute | 1884.417 | 21.9% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **24.1592 ms** × 78 层 = **1884.417 ms** |
| **总计** | **8617.811** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:8617.81 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `ppu_m890p` (SOL), BS=1, TTFT=8134.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5890.144 | 72.4% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **75.5147 ms** × 78 层 = **5890.144 ms** |
| Logits + Other | 0.791 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5598 ms** × 1 层 = **0.560 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.2313 ms** × 1 层 = **0.231 ms** |
| * Elementwise / Norm | 162.375 | 2.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.9252 ms** × 78 层 = **72.167 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.9252 ms** × 78 层 = **72.167 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.2313 ms** × 78 层 = **18.042 ms** |
| * GEMM | 264.878 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×6144 (nvfp4)  → 单次 **1.9405 ms** × 78 层 = **151.359 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×6144×2048 (nvfp4)  → 单次 **0.9702 ms** × 78 层 = **75.679 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×256×6144 (float16)  → 单次 **0.4851 ms** × 78 层 = **37.840 ms** |
| * MoE Compute | 1816.305 | 22.3% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **23.2860 ms** × 78 层 = **1816.305 ms** |
| **总计** | **8134.493** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:8134.49 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx_pro_5000` (SOL), BS=1, TTFT=12464.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8904.953 | 71.4% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **114.1661 ms** × 78 层 = **8904.953 ms** |
| Logits + Other | 2.001 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.4163 ms** × 1 层 = **1.416 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.5851 ms** × 1 层 = **0.585 ms** |
| * Elementwise / Norm | 410.770 | 3.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **2.3406 ms** × 78 层 = **182.565 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **2.3406 ms** × 78 层 = **182.565 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.5851 ms** × 78 层 = **45.641 ms** |
| * GEMM | 400.557 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×6144 (nvfp4)  → 单次 **2.9337 ms** × 78 层 = **228.830 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×6144×2048 (nvfp4)  → 单次 **1.4669 ms** × 78 层 = **114.415 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×256×6144 (float16)  → 单次 **0.7348 ms** × 78 层 = **57.312 ms** |
| * MoE Compute | 2745.963 | 22.0% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **35.2046 ms** × 78 层 = **2745.963 ms** |
| **总计** | **12464.245** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:12464.24 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx_pro_6000` (SOL), BS=1, TTFT=6972.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4888.819 | 70.1% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **62.6772 ms** × 78 层 = **4888.819 ms** |
| Logits + Other | 1.684 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.1919 ms** × 1 层 = **1.192 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4924 ms** × 1 层 = **0.492 ms** |
| * Elementwise / Norm | 345.695 | 5.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **1.9698 ms** × 78 层 = **153.642 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **1.9698 ms** × 78 层 = **153.642 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4924 ms** × 78 层 = **38.411 ms** |
| * GEMM | 228.606 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×6144 (nvfp4)  → 单次 **1.6106 ms** × 78 层 = **125.628 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×6144×2048 (nvfp4)  → 单次 **0.8053 ms** × 78 层 = **62.814 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 64000×256×6144 (float16)  → 单次 **0.5149 ms** × 78 层 = **40.165 ms** |
| * MoE Compute | 1507.534 | 21.6% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **19.3274 ms** × 78 层 = **1507.534 ms** |
| **总计** | **6972.339** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:6972.34 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx4090_48gb` (SOL), BS=1, TTFT=14458.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8713.133 | 60.3% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **111.7068 ms** × 78 层 = **8713.133 ms** |
| Logits + Other | 2.669 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.8884 ms** × 1 层 = **1.888 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.7802 ms** × 1 层 = **0.780 ms** |
| * Elementwise / Norm | 547.694 | 3.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **3.1208 ms** × 78 层 = **243.419 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **3.1208 ms** × 78 层 = **243.419 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.7802 ms** × 78 层 = **60.855 ms** |
| * GEMM | 633.805 | 4.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×6144 (fp8)  → 单次 **4.8733 ms** × 78 层 = **380.114 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×6144×2048 (fp8)  → 单次 **2.4366 ms** × 78 层 = **190.057 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 64000×256×6144 (float16)  → 单次 **0.8158 ms** × 78 层 = **63.634 ms** |
| * MoE Compute | 4561.372 | 31.5% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **58.4791 ms** × 78 层 = **4561.372 ms** |
| **总计** | **14458.673** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:14458.67 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx5090` (SOL), BS=1, TTFT=8199.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5832.675 | 71.1% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **74.7779 ms** × 78 层 = **5832.675 ms** |
| Logits + Other | 1.494 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.0575 ms** × 1 层 = **1.057 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4369 ms** × 1 层 = **0.437 ms** |
| * Elementwise / Norm | 306.708 | 3.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **1.7476 ms** × 78 层 = **136.315 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **1.7476 ms** × 78 层 = **136.315 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4369 ms** × 78 层 = **34.079 ms** |
| * GEMM | 262.081 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×6144 (nvfp4)  → 单次 **1.9197 ms** × 78 层 = **149.735 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×6144×2048 (nvfp4)  → 单次 **0.9598 ms** × 78 层 = **74.868 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×256×6144 (float16)  → 单次 **0.4805 ms** × 78 层 = **37.478 ms** |
| * MoE Compute | 1796.822 | 21.9% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **23.0362 ms** × 78 层 = **1796.822 ms** |
| **总计** | **8199.781** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:8199.78 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `mi308x` (SOL), BS=1, TTFT=22722.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14185.667 | 62.4% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **181.8675 ms** × 78 层 = **14185.667 ms** |
| Logits + Other | 0.508 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.3591 ms** × 1 层 = **0.359 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1484 ms** × 1 层 = **0.148 ms** |
| * Elementwise / Norm | 104.165 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.5935 ms** × 78 层 = **46.296 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.5935 ms** × 78 层 = **46.296 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1484 ms** × 78 层 = **11.574 ms** |
| * GEMM | 1005.641 | 4.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×6144 (fp8)  → 单次 **7.9341 ms** × 78 层 = **618.856 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×6144×2048 (fp8)  → 单次 **3.9670 ms** × 78 层 = **309.428 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×256×6144 (float16)  → 单次 **0.9918 ms** × 78 层 = **77.357 ms** |
| * MoE Compute | 7426.274 | 32.7% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **95.2086 ms** × 78 层 = **7426.274 ms** |
| **总计** | **22722.254** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:22722.25 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `ppu_m890l` (SOL), BS=1, TTFT=8800.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6382.271 | 72.5% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **81.8240 ms** × 78 层 = **6382.271 ms** |
| Logits + Other | 0.791 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5598 ms** × 1 层 = **0.560 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.2313 ms** × 1 层 = **0.231 ms** |
| * Elementwise / Norm | 162.375 | 1.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.9252 ms** × 78 层 = **72.167 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.9252 ms** × 78 层 = **72.167 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.2313 ms** × 78 层 = **18.042 ms** |
| * GEMM | 287.009 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×6144 (nvfp4)  → 单次 **2.1026 ms** × 78 层 = **164.005 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×6144×2048 (nvfp4)  → 单次 **1.0513 ms** × 78 层 = **82.002 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×256×6144 (float16)  → 单次 **0.5257 ms** × 78 层 = **41.001 ms** |
| * MoE Compute | 1968.059 | 22.4% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **25.2315 ms** × 78 层 = **1968.059 ms** |
| **总计** | **8800.505** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:8800.50 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `ppu_m530` (SOL), BS=1, TTFT=13706.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9956.862 | 72.6% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **127.6521 ms** × 78 层 = **9956.862 ms** |
| Logits + Other | 1.121 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.7931 ms** × 1 层 = **0.793 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.3277 ms** × 1 层 = **0.328 ms** |
| * Elementwise / Norm | 230.031 | 1.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **1.3107 ms** × 78 层 = **102.236 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **1.3107 ms** × 78 层 = **102.236 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.3277 ms** × 78 层 = **25.559 ms** |
| * GEMM | 447.627 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×6144 (nvfp4)  → 单次 **3.2803 ms** × 78 层 = **255.861 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×6144×2048 (nvfp4)  → 单次 **1.6401 ms** × 78 层 = **127.931 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×256×6144 (float16)  → 单次 **0.8184 ms** × 78 层 = **63.835 ms** |
| * MoE Compute | 3070.333 | 22.4% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **39.3632 ms** × 78 层 = **3070.333 ms** |
| **总计** | **13705.974** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:13705.97 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h200_sxm` (SOL), BS=1, TTFT=4758.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2911.719 | 61.2% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **37.3297 ms** × 78 层 = **2911.719 ms** |
| Logits + Other | 0.560 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.3966 ms** × 1 层 = **0.397 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1638 ms** × 1 层 = **0.164 ms** |
| * Elementwise / Norm | 115.016 | 2.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.6554 ms** × 78 层 = **51.118 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.6554 ms** × 78 层 = **51.118 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1638 ms** × 78 层 = **12.780 ms** |
| * GEMM | 206.416 | 4.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×6144 (fp8)  → 单次 **1.6285 ms** × 78 层 = **127.025 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×6144×2048 (fp8)  → 单次 **0.8143 ms** × 78 层 = **63.513 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×256×6144 (float16)  → 单次 **0.2036 ms** × 78 层 = **15.878 ms** |
| * MoE Compute | 1524.301 | 32.0% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **19.5423 ms** × 78 层 = **1524.301 ms** |
| **总计** | **4758.012** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4758.01 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx4090` (SOL), BS=1, TTFT=14458.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8713.133 | 60.3% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **111.7068 ms** × 78 层 = **8713.133 ms** |
| Logits + Other | 2.669 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.8884 ms** × 1 层 = **1.888 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.7802 ms** × 1 层 = **0.780 ms** |
| * Elementwise / Norm | 547.694 | 3.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **3.1208 ms** × 78 层 = **243.419 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **3.1208 ms** × 78 层 = **243.419 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.7802 ms** × 78 层 = **60.855 ms** |
| * GEMM | 633.805 | 4.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×6144 (fp8)  → 单次 **4.8733 ms** × 78 层 = **380.114 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×6144×2048 (fp8)  → 单次 **2.4366 ms** × 78 层 = **190.057 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 64000×256×6144 (float16)  → 单次 **0.8158 ms** × 78 层 = **63.634 ms** |
| * MoE Compute | 4561.372 | 31.5% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **58.4791 ms** × 78 层 = **4561.372 ms** |
| **总计** | **14458.673** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:14458.67 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `l20` (SOL), BS=1, TTFT=19861.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 12048.914 | 60.7% | `context_attention` (query_context_dsa_module, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **154.4733 ms** × 78 层 = **12048.914 ms** |
| Logits + Other | 3.113 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **2.2031 ms** × 1 层 = **2.203 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.9102 ms** × 1 层 = **0.910 ms** |
| * Elementwise / Norm | 638.976 | 3.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **3.6409 ms** × 78 层 = **283.989 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **3.6409 ms** × 78 层 = **283.989 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.9102 ms** × 78 层 = **70.997 ms** |
| * GEMM | 862.698 | 4.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×6144 (fp8)  → 单次 **6.7390 ms** × 78 层 = **525.639 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×6144×2048 (fp8)  → 单次 **3.3695 ms** × 78 层 = **262.820 ms**<br>`context_router_gemm` (query_gemm, memory): GEMM 64000×256×6144 (float16)  → 单次 **0.9518 ms** × 78 层 = **74.240 ms** |
| * MoE Compute | 6307.672 | 31.8% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **80.8676 ms** × 78 层 = **6307.672 ms** |
| **总计** | **19861.373** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:19861.37 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `b200_sxm` (EMPIRICAL), BS=1, TTFT=140.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 58.156 | 41.6% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **0.7456 ms** × 78 层 = **58.156 ms** |
| Logits + Other | 0.308 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.58): mem-op 49,152,000B  → 单次 **0.0107 ms** × 1 层 = **0.011 ms** |
| * Elementwise / Norm | 6.093 | 4.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.73): mem-op 196,608,000B  → 单次 **0.0337 ms** × 78 层 = **2.630 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.73): mem-op 196,608,000B  → 单次 **0.0337 ms** × 78 层 = **2.630 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.58): mem-op 49,152,000B  → 单次 **0.0107 ms** × 78 层 = **0.833 ms** |
| * GEMM | 5.104 | 3.6% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.0330 ms** × 78 层 = **2.571 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.0190 ms** × 78 层 = **1.481 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4000×256×6144 (float16)  → 单次 **0.0135 ms** × 78 层 = **1.052 ms** |
| * MoE Compute | 70.293 | 50.2% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.9012 ms** × 78 层 = **70.293 ms** |
| **总计** | **139.954** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:139.95 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h20` (EMPIRICAL), BS=1, TTFT=2167.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1251.762 | 57.8% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **16.0482 ms** × 78 层 = **1251.762 ms** |
| Logits + Other | 0.598 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.5803 ms** × 1 层 = **0.580 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.67): mem-op 49,152,000B  → 单次 **0.0180 ms** × 1 层 = **0.018 ms** |
| * Elementwise / Norm | 11.222 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.76): mem-op 196,608,000B  → 单次 **0.0629 ms** × 78 层 = **4.909 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.76): mem-op 196,608,000B  → 单次 **0.0629 ms** × 78 层 = **4.909 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.67): mem-op 49,152,000B  → 单次 **0.0180 ms** × 78 层 = **1.403 ms** |
| * GEMM | 107.762 | 5.0% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×6144 (fp8)  → 单次 **0.8502 ms** × 78 层 = **66.315 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×2048 (fp8)  → 单次 **0.4251 ms** × 78 层 = **33.158 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×256×6144 (float16)  → 单次 **0.1063 ms** × 78 层 = **8.289 ms** |
| * MoE Compute | 795.784 | 36.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **10.2024 ms** × 78 层 = **795.784 ms** |
| **总计** | **2167.129** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2167.13 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `gb200` (EMPIRICAL), BS=1, TTFT=133.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 52.340 | 39.1% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **0.6710 ms** × 78 层 = **52.340 ms** |
| Logits + Other | 0.308 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.58): mem-op 49,152,000B  → 单次 **0.0107 ms** × 1 层 = **0.011 ms** |
| * Elementwise / Norm | 6.093 | 4.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.73): mem-op 196,608,000B  → 单次 **0.0337 ms** × 78 层 = **2.630 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.73): mem-op 196,608,000B  → 单次 **0.0337 ms** × 78 层 = **2.630 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.58): mem-op 49,152,000B  → 单次 **0.0107 ms** × 78 层 = **0.833 ms** |
| * GEMM | 4.777 | 3.6% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.0302 ms** × 78 层 = **2.353 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.0176 ms** × 78 层 = **1.371 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4000×256×6144 (float16)  → 单次 **0.0135 ms** × 78 层 = **1.052 ms** |
| * MoE Compute | 70.293 | 52.5% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.9012 ms** × 78 层 = **70.293 ms** |
| **总计** | **133.811** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:133.81 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=2167.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1251.762 | 57.8% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **16.0482 ms** × 78 层 = **1251.762 ms** |
| Logits + Other | 0.598 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.5803 ms** × 1 层 = **0.580 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.67): mem-op 49,152,000B  → 单次 **0.0180 ms** × 1 层 = **0.018 ms** |
| * Elementwise / Norm | 11.222 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.76): mem-op 196,608,000B  → 单次 **0.0629 ms** × 78 层 = **4.909 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.76): mem-op 196,608,000B  → 单次 **0.0629 ms** × 78 层 = **4.909 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.67): mem-op 49,152,000B  → 单次 **0.0180 ms** × 78 层 = **1.403 ms** |
| * GEMM | 107.762 | 5.0% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×6144 (fp8)  → 单次 **0.8502 ms** × 78 层 = **66.315 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×2048 (fp8)  → 单次 **0.4251 ms** × 78 层 = **33.158 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×256×6144 (float16)  → 单次 **0.1063 ms** × 78 层 = **8.289 ms** |
| * MoE Compute | 795.784 | 36.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **10.2024 ms** × 78 层 = **795.784 ms** |
| **总计** | **2167.129** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2167.13 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx4090` (EMPIRICAL), BS=1, TTFT=1648.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 560.547 | 34.0% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **7.1865 ms** × 78 层 = **560.547 ms** |
| Logits + Other | 2.424 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.3605 ms** × 1 层 = **2.360 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 49,152,000B  → 单次 **0.0640 ms** × 1 层 = **0.064 ms** |
| * Elementwise / Norm | 43.491 | 2.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2468 ms** × 78 层 = **19.251 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2468 ms** × 78 层 = **19.251 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 49,152,000B  → 单次 **0.0640 ms** × 78 层 = **4.988 ms** |
| * GEMM | 49.801 | 3.0% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×6144 (fp8)  → 单次 **0.3807 ms** × 78 层 = **29.696 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×2048 (fp8)  → 单次 **0.1904 ms** × 78 层 = **14.848 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4000×256×6144 (float16)  → 单次 **0.0674 ms** × 78 层 = **5.257 ms** |
| * MoE Compute | 991.782 | 60.2% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **12.7152 ms** × 78 层 = **991.782 ms** |
| **总计** | **1648.045** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1648.05 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `gb300` (EMPIRICAL), BS=1, TTFT=125.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 45.086 | 35.9% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **0.5780 ms** × 78 层 = **45.086 ms** |
| Logits + Other | 0.308 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.58): mem-op 49,152,000B  → 单次 **0.0107 ms** × 1 层 = **0.011 ms** |
| * Elementwise / Norm | 6.093 | 4.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.73): mem-op 196,608,000B  → 单次 **0.0337 ms** × 78 层 = **2.630 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.73): mem-op 196,608,000B  → 单次 **0.0337 ms** × 78 层 = **2.630 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.58): mem-op 49,152,000B  → 单次 **0.0107 ms** × 78 层 = **0.833 ms** |
| * GEMM | 3.795 | 3.0% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.0218 ms** × 78 层 = **1.699 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4000×256×6144 (float16)  → 单次 **0.0135 ms** × 78 层 = **1.052 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.0134 ms** × 78 层 = **1.044 ms** |
| * MoE Compute | 70.293 | 56.0% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.9012 ms** × 78 层 = **70.293 ms** |
| **总计** | **125.575** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:125.57 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=516.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 187.227 | 36.2% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **2.4003 ms** × 78 层 = **187.227 ms** |
| Logits + Other | 0.732 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.7103 ms** × 1 层 = **0.710 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.69): mem-op 49,152,000B  → 单次 **0.0213 ms** × 1 层 = **0.021 ms** |
| * Elementwise / Norm | 13.577 | 2.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 196,608,000B  → 单次 **0.0764 ms** × 78 层 = **5.956 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.77): mem-op 196,608,000B  → 单次 **0.0764 ms** × 78 层 = **5.956 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.69): mem-op 49,152,000B  → 单次 **0.0213 ms** × 78 层 = **1.665 ms** |
| * GEMM | 16.850 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×6144 (fp8)  → 单次 **0.1272 ms** × 78 层 = **9.919 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×2048 (fp8)  → 单次 **0.0636 ms** × 78 层 = **4.959 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4000×256×6144 (float16)  → 单次 **0.0253 ms** × 78 层 = **1.972 ms** |
| * MoE Compute | 298.423 | 57.7% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **3.8259 ms** × 78 层 = **298.423 ms** |
| **总计** | **516.808** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:516.81 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `mi355x` (EMPIRICAL), BS=1, TTFT=133.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 51.997 | 39.0% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **0.6666 ms** × 78 层 = **51.997 ms** |
| Logits + Other | 0.308 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.58): mem-op 49,152,000B  → 单次 **0.0107 ms** × 1 层 = **0.011 ms** |
| * Elementwise / Norm | 6.093 | 4.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.73): mem-op 196,608,000B  → 单次 **0.0337 ms** × 78 层 = **2.630 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.73): mem-op 196,608,000B  → 单次 **0.0337 ms** × 78 层 = **2.630 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.58): mem-op 49,152,000B  → 单次 **0.0107 ms** × 78 层 = **0.833 ms** |
| * GEMM | 4.757 | 3.6% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.0300 ms** × 78 层 = **2.340 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.0175 ms** × 78 层 = **1.365 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4000×256×6144 (float16)  → 单次 **0.0135 ms** × 78 层 = **1.052 ms** |
| * MoE Compute | 70.293 | 52.7% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.9012 ms** × 78 层 = **70.293 ms** |
| **总计** | **133.449** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:133.45 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=961.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 476.687 | 49.6% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **6.1114 ms** × 78 层 = **476.687 ms** |
| Logits + Other | 1.819 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.7704 ms** × 1 层 = **1.770 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 49,152,000B  → 单次 **0.0487 ms** × 1 层 = **0.049 ms** |
| * Elementwise / Norm | 32.793 | 3.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.1859 ms** × 78 层 = **14.497 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.1859 ms** × 78 层 = **14.497 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.75): mem-op 49,152,000B  → 单次 **0.0487 ms** × 78 层 = **3.800 ms** |
| * GEMM | 31.294 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.2292 ms** × 78 层 = **17.877 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.1146 ms** × 78 层 = **8.939 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×256×6144 (float16)  → 单次 **0.0574 ms** × 78 层 = **4.477 ms** |
| * MoE Compute | 418.408 | 43.5% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **5.3642 ms** × 78 层 = **418.408 ms** |
| **总计** | **961.001** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:961.00 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=516.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 187.321 | 36.2% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **2.4016 ms** × 78 层 = **187.321 ms** |
| Logits + Other | 0.732 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.7103 ms** × 1 层 = **0.710 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.69): mem-op 49,152,000B  → 单次 **0.0213 ms** × 1 层 = **0.021 ms** |
| * Elementwise / Norm | 13.577 | 2.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 196,608,000B  → 单次 **0.0764 ms** × 78 层 = **5.956 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.77): mem-op 196,608,000B  → 单次 **0.0764 ms** × 78 层 = **5.956 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.69): mem-op 49,152,000B  → 单次 **0.0213 ms** × 78 层 = **1.665 ms** |
| * GEMM | 16.857 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×6144 (fp8)  → 单次 **0.1272 ms** × 78 层 = **9.924 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×2048 (fp8)  → 单次 **0.0636 ms** × 78 层 = **4.962 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4000×256×6144 (float16)  → 单次 **0.0253 ms** × 78 层 = **1.972 ms** |
| * MoE Compute | 298.423 | 57.7% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **3.8259 ms** × 78 层 = **298.423 ms** |
| **总计** | **516.910** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:516.91 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `mi308x` (EMPIRICAL), BS=1, TTFT=1580.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 912.615 | 57.7% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **11.7002 ms** × 78 层 = **912.615 ms** |
| Logits + Other | 0.464 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.4489 ms** × 1 层 = **0.449 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.64): mem-op 49,152,000B  → 单次 **0.0146 ms** × 1 层 = **0.015 ms** |
| * Elementwise / Norm | 8.840 | 0.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.75): mem-op 196,608,000B  → 单次 **0.0494 ms** × 78 层 = **3.851 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.75): mem-op 196,608,000B  → 单次 **0.0494 ms** × 78 层 = **3.851 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.64): mem-op 49,152,000B  → 单次 **0.0146 ms** × 78 层 = **1.138 ms** |
| * GEMM | 78.566 | 5.0% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×6144 (fp8)  → 单次 **0.6198 ms** × 78 层 = **48.348 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×2048 (fp8)  → 单次 **0.3099 ms** × 78 层 = **24.174 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×256×6144 (float16)  → 单次 **0.0775 ms** × 78 层 = **6.044 ms** |
| * MoE Compute | 580.178 | 36.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **7.4382 ms** × 78 层 = **580.178 ms** |
| **总计** | **1580.661** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1580.66 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx5090` (EMPIRICAL), BS=1, TTFT=671.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 312.138 | 46.5% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **4.0018 ms** × 78 层 = **312.138 ms** |
| Logits + Other | 1.359 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.3219 ms** × 1 层 = **1.322 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 49,152,000B  → 单次 **0.0371 ms** × 1 层 = **0.037 ms** |
| * Elementwise / Norm | 24.664 | 3.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1395 ms** × 78 层 = **10.884 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1395 ms** × 78 层 = **10.884 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.74): mem-op 49,152,000B  → 单次 **0.0371 ms** × 78 层 = **2.896 ms** |
| * GEMM | 20.881 | 3.1% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.1500 ms** × 78 层 = **11.698 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.0750 ms** × 78 层 = **5.849 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4000×256×6144 (float16)  → 单次 **0.0427 ms** × 78 层 = **3.334 ms** |
| * MoE Compute | 312.411 | 46.5% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **4.0053 ms** × 78 层 = **312.411 ms** |
| **总计** | **671.453** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:671.45 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=1648.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 560.547 | 34.0% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **7.1865 ms** × 78 层 = **560.547 ms** |
| Logits + Other | 2.424 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.3605 ms** × 1 层 = **2.360 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 49,152,000B  → 单次 **0.0640 ms** × 1 层 = **0.064 ms** |
| * Elementwise / Norm | 43.491 | 2.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2468 ms** × 78 层 = **19.251 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2468 ms** × 78 层 = **19.251 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 49,152,000B  → 单次 **0.0640 ms** × 78 层 = **4.988 ms** |
| * GEMM | 49.801 | 3.0% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×6144 (fp8)  → 单次 **0.3807 ms** × 78 层 = **29.696 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×2048 (fp8)  → 单次 **0.1904 ms** × 78 层 = **14.848 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4000×256×6144 (float16)  → 单次 **0.0674 ms** × 78 层 = **5.257 ms** |
| * MoE Compute | 991.782 | 60.2% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **12.7152 ms** × 78 层 = **991.782 ms** |
| **总计** | **1648.045** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1648.05 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=729.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 327.127 | 44.8% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **4.1939 ms** × 78 层 = **327.127 ms** |
| Logits + Other | 1.528 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.4871 ms** × 1 层 = **1.487 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 49,152,000B  → 单次 **0.0414 ms** × 1 层 = **0.041 ms** |
| * Elementwise / Norm | 27.659 | 3.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1566 ms** × 78 层 = **12.215 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1566 ms** × 78 层 = **12.215 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.74): mem-op 49,152,000B  → 单次 **0.0414 ms** × 78 层 = **3.229 ms** |
| * GEMM | 22.104 | 3.0% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.1573 ms** × 78 层 = **12.268 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.0786 ms** × 78 层 = **6.134 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4000×256×6144 (float16)  → 单次 **0.0475 ms** × 78 层 = **3.702 ms** |
| * MoE Compute | 351.463 | 48.2% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **4.5059 ms** × 78 层 = **351.463 ms** |
| **总计** | **729.881** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:729.88 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `l20` (EMPIRICAL), BS=1, TTFT=2053.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 775.150 | 37.7% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **9.9378 ms** × 78 层 = **775.150 ms** |
| Logits + Other | 2.828 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.7539 ms** × 1 层 = **2.754 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 49,152,000B  → 单次 **0.0741 ms** × 1 层 = **0.074 ms** |
| * Elementwise / Norm | 50.622 | 2.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2874 ms** × 78 层 = **22.421 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2874 ms** × 78 层 = **22.421 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 49,152,000B  → 单次 **0.0741 ms** × 78 层 = **5.781 ms** |
| * GEMM | 67.731 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×6144 (fp8)  → 单次 **0.5265 ms** × 78 层 = **41.066 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×2048 (fp8)  → 单次 **0.2632 ms** × 78 层 = **20.533 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4000×256×6144 (float16)  → 单次 **0.0786 ms** × 78 层 = **6.133 ms** |
| * MoE Compute | 1157.079 | 56.3% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **14.8343 ms** × 78 层 = **1157.079 ms** |
| **总计** | **2053.410** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2053.41 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `ppu_m890l` (EMPIRICAL), BS=1, TTFT=544.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 341.647 | 62.8% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **4.3801 ms** × 78 层 = **341.647 ms** |
| Logits + Other | 0.721 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.6998 ms** × 1 层 = **0.700 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.69): mem-op 49,152,000B  → 单次 **0.0211 ms** × 1 层 = **0.021 ms** |
| * Elementwise / Norm | 13.388 | 2.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 196,608,000B  → 单次 **0.0753 ms** × 78 层 = **5.872 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.77): mem-op 196,608,000B  → 单次 **0.0753 ms** × 78 层 = **5.872 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.69): mem-op 49,152,000B  → 单次 **0.0211 ms** × 78 层 = **1.644 ms** |
| * GEMM | 22.813 | 4.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.1643 ms** × 78 层 = **12.813 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.0821 ms** × 78 层 = **6.406 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×256×6144 (float16)  → 单次 **0.0461 ms** × 78 层 = **3.593 ms** |
| * MoE Compute | 165.394 | 30.4% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **2.1204 ms** × 78 层 = **165.394 ms** |
| **总计** | **543.962** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:543.96 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `b300_sxm` (EMPIRICAL), BS=1, TTFT=131.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 50.556 | 38.5% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **0.6482 ms** × 78 层 = **50.556 ms** |
| Logits + Other | 0.308 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.58): mem-op 49,152,000B  → 单次 **0.0107 ms** × 1 层 = **0.011 ms** |
| * Elementwise / Norm | 6.093 | 4.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.73): mem-op 196,608,000B  → 单次 **0.0337 ms** × 78 层 = **2.630 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.73): mem-op 196,608,000B  → 单次 **0.0337 ms** × 78 层 = **2.630 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.58): mem-op 49,152,000B  → 单次 **0.0107 ms** × 78 层 = **0.833 ms** |
| * GEMM | 4.076 | 3.1% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.0242 ms** × 78 层 = **1.886 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.0146 ms** × 78 层 = **1.138 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4000×256×6144 (float16)  → 单次 **0.0135 ms** × 78 层 = **1.052 ms** |
| * MoE Compute | 70.293 | 53.5% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.9012 ms** × 78 层 = **70.293 ms** |
| **总计** | **131.325** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:131.33 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h200_sxm` (EMPIRICAL), BS=1, TTFT=422.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 187.321 | 44.4% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **2.4016 ms** × 78 层 = **187.321 ms** |
| Logits + Other | 0.511 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.4957 ms** × 1 层 = **0.496 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.65): mem-op 49,152,000B  → 单次 **0.0158 ms** × 1 层 = **0.016 ms** |
| * Elementwise / Norm | 9.688 | 2.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.76): mem-op 196,608,000B  → 单次 **0.0542 ms** × 78 层 = **4.228 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.76): mem-op 196,608,000B  → 单次 **0.0542 ms** × 78 层 = **4.228 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.65): mem-op 49,152,000B  → 单次 **0.0158 ms** × 78 层 = **1.232 ms** |
| * GEMM | 16.516 | 3.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×6144 (fp8)  → 单次 **0.1272 ms** × 78 层 = **9.924 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×2048 (fp8)  → 单次 **0.0636 ms** × 78 层 = **4.962 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×256×6144 (float16)  → 单次 **0.0209 ms** × 78 层 = **1.630 ms** |
| * MoE Compute | 208.274 | 49.3% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **2.6702 ms** × 78 层 = **208.274 ms** |
| **总计** | **422.311** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:422.31 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=661.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 261.701 | 39.6% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **3.3551 ms** × 78 层 = **261.701 ms** |
| Logits + Other | 1.531 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.4899 ms** × 1 层 = **1.490 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 49,152,000B  → 单次 **0.0415 ms** × 1 层 = **0.041 ms** |
| * Elementwise / Norm | 27.709 | 4.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1569 ms** × 78 层 = **12.237 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1569 ms** × 78 层 = **12.237 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.74): mem-op 49,152,000B  → 单次 **0.0415 ms** × 78 层 = **3.235 ms** |
| * GEMM | 18.430 | 2.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.1258 ms** × 78 层 = **9.815 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.0629 ms** × 78 层 = **4.907 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4000×256×6144 (float16)  → 单次 **0.0475 ms** × 78 层 = **3.708 ms** |
| * MoE Compute | 352.123 | 53.2% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **4.5144 ms** × 78 层 = **352.123 ms** |
| **总计** | **661.495** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:661.50 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `ppu_m530` (EMPIRICAL), BS=1, TTFT=827.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 532.997 | 64.4% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **6.8333 ms** × 78 层 = **532.997 ms** |
| Logits + Other | 1.020 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.9914 ms** × 1 层 = **0.991 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.72): mem-op 49,152,000B  → 单次 **0.0286 ms** × 1 层 = **0.029 ms** |
| * Elementwise / Norm | 18.673 | 2.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1054 ms** × 78 层 = **8.221 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1054 ms** × 78 层 = **8.221 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.72): mem-op 49,152,000B  → 单次 **0.0286 ms** × 78 层 = **2.231 ms** |
| * GEMM | 34.971 | 4.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.2563 ms** × 78 层 = **19.989 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.1281 ms** × 78 层 = **9.995 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×256×6144 (float16)  → 单次 **0.0639 ms** × 78 层 = **4.987 ms** |
| * MoE Compute | 239.870 | 29.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **3.0753 ms** × 78 层 = **239.870 ms** |
| **总计** | **827.530** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:827.53 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `ppu_m890p` (EMPIRICAL), BS=1, TTFT=515.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 315.303 | 61.1% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **4.0423 ms** × 78 层 = **315.303 ms** |
| Logits + Other | 0.721 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.6998 ms** × 1 层 = **0.700 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.69): mem-op 49,152,000B  → 单次 **0.0211 ms** × 1 层 = **0.021 ms** |
| * Elementwise / Norm | 13.388 | 2.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 196,608,000B  → 单次 **0.0753 ms** × 78 层 = **5.872 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.77): mem-op 196,608,000B  → 单次 **0.0753 ms** × 78 层 = **5.872 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.69): mem-op 49,152,000B  → 单次 **0.0211 ms** × 78 层 = **1.644 ms** |
| * GEMM | 21.084 | 4.1% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×6144 (nvfp4)  → 单次 **0.1516 ms** × 78 层 = **11.825 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×2048 (nvfp4)  → 单次 **0.0758 ms** × 78 层 = **5.912 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×256×6144 (float16)  → 单次 **0.0429 ms** × 78 层 = **3.346 ms** |
| * MoE Compute | 165.394 | 32.1% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **2.1204 ms** × 78 层 = **165.394 ms** |
| **总计** | **515.889** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:515.89 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `b200_sxm` (EMPIRICAL), BS=1, TTFT=1075.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 790.539 | 73.5% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **10.1351 ms** × 78 层 = **790.539 ms** |
| Logits + Other | 0.362 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 1 层 = **0.064 ms** |
| * Elementwise / Norm | 43.833 | 4.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 78 层 = **19.403 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 78 层 = **19.403 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 78 层 = **5.026 ms** |
| * GEMM | 31.203 | 2.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.2237 ms** × 78 层 = **17.448 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.1118 ms** × 78 层 = **8.724 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.0645 ms** × 78 层 = **5.030 ms** |
| * MoE Compute | 209.380 | 19.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **2.6844 ms** × 78 层 = **209.380 ms** |
| **总计** | **1075.317** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1075.32 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=22273.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14959.420 | 67.2% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **191.7874 ms** × 78 层 = **14959.420 ms** |
| Logits + Other | 0.703 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.5803 ms** × 1 层 = **0.580 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1229 ms** × 1 层 = **0.123 ms** |
| * Elementwise / Norm | 84.860 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.4825 ms** × 78 层 = **37.637 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.4825 ms** × 78 层 = **37.637 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1229 ms** × 78 层 = **9.585 ms** |
| * GEMM | 862.100 | 3.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (fp8)  → 单次 **6.8016 ms** × 78 层 = **530.523 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (fp8)  → 单次 **3.4008 ms** × 78 层 = **265.261 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.8502 ms** × 78 层 = **66.315 ms** |
| * MoE Compute | 6366.273 | 28.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **81.6189 ms** × 78 层 = **6366.273 ms** |
| **总计** | **22273.356** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:22273.36 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h20` (EMPIRICAL), BS=1, TTFT=22273.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14959.420 | 67.2% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **191.7874 ms** × 78 层 = **14959.420 ms** |
| Logits + Other | 0.703 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.5803 ms** × 1 层 = **0.580 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1229 ms** × 1 层 = **0.123 ms** |
| * Elementwise / Norm | 84.860 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.4825 ms** × 78 层 = **37.637 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.4825 ms** × 78 层 = **37.637 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1229 ms** × 78 层 = **9.585 ms** |
| * GEMM | 862.100 | 3.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (fp8)  → 单次 **6.8016 ms** × 78 层 = **530.523 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (fp8)  → 单次 **3.4008 ms** × 78 层 = **265.261 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.8502 ms** × 78 层 = **66.315 ms** |
| * MoE Compute | 6366.273 | 28.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **81.6189 ms** × 78 层 = **6366.273 ms** |
| **总计** | **22273.356** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:22273.36 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h200_sxm` (EMPIRICAL), BS=1, TTFT=3393.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2238.619 | 66.0% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **28.7002 ms** × 78 层 = **2238.619 ms** |
| Logits + Other | 0.601 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.4957 ms** × 1 层 = **0.496 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1054 ms** × 1 层 = **0.105 ms** |
| * Elementwise / Norm | 72.587 | 2.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.4126 ms** × 78 层 = **32.183 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.4126 ms** × 78 层 = **32.183 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1054 ms** × 78 层 = **8.221 ms** |
| * GEMM | 129.010 | 3.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (fp8)  → 单次 **1.0178 ms** × 78 层 = **79.391 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (fp8)  → 单次 **0.5089 ms** × 78 层 = **39.695 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.1272 ms** × 78 层 = **9.924 ms** |
| * MoE Compute | 952.688 | 28.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **12.2139 ms** × 78 层 = **952.688 ms** |
| **总计** | **3393.505** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3393.50 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `gb300` (EMPIRICAL), BS=1, TTFT=844.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 653.448 | 77.4% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **8.3775 ms** × 78 层 = **653.448 ms** |
| Logits + Other | 0.362 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 1 层 = **0.064 ms** |
| * Elementwise / Norm | 43.833 | 5.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 78 层 = **19.403 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 78 层 = **19.403 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 78 层 = **5.026 ms** |
| * GEMM | 20.734 | 2.5% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.1342 ms** × 78 层 = **10.469 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.0671 ms** × 78 层 = **5.234 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.0645 ms** × 78 层 = **5.030 ms** |
| * MoE Compute | 125.628 | 14.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **1.6106 ms** × 78 层 = **125.628 ms** |
| **总计** | **844.004** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:844.00 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `gb200` (EMPIRICAL), BS=1, TTFT=972.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 711.485 | 73.1% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **9.1216 ms** × 78 层 = **711.485 ms** |
| Logits + Other | 0.362 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 1 层 = **0.064 ms** |
| * Elementwise / Norm | 43.833 | 4.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 78 层 = **19.403 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 78 层 = **19.403 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 78 层 = **5.026 ms** |
| * GEMM | 28.586 | 2.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.2013 ms** × 78 层 = **15.703 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.1007 ms** × 78 层 = **7.852 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.0645 ms** × 78 层 = **5.030 ms** |
| * MoE Compute | 188.442 | 19.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **2.4159 ms** × 78 层 = **188.442 ms** |
| **总计** | **972.707** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:972.71 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `l20` (EMPIRICAL), BS=1, TTFT=14148.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9263.574 | 65.5% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **118.7638 ms** × 78 层 = **9263.574 ms** |
| Logits + Other | 3.326 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.7539 ms** × 1 层 = **2.754 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.5719 ms** × 1 层 = **0.572 ms** |
| * Elementwise / Norm | 400.062 | 2.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **2.2786 ms** × 78 层 = **177.727 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **2.2786 ms** × 78 层 = **177.727 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.5719 ms** × 78 层 = **44.607 ms** |
| * GEMM | 539.364 | 3.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (fp8)  → 单次 **4.2119 ms** × 78 层 = **328.525 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (fp8)  → 单次 **2.1059 ms** × 78 层 = **164.262 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.5971 ms** × 78 层 = **46.577 ms** |
| * MoE Compute | 3942.295 | 27.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **50.5422 ms** × 78 层 = **3942.295 ms** |
| **总计** | **14148.621** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:14148.62 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=6015.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4446.784 | 73.9% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **57.0100 ms** × 78 层 = **4446.784 ms** |
| Logits + Other | 1.797 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.4871 ms** × 1 层 = **1.487 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3102 ms** × 1 层 = **0.310 ms** |
| * Elementwise / Norm | 216.356 | 3.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.2318 ms** × 78 层 = **96.080 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.2318 ms** × 78 层 = **96.080 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3102 ms** × 78 层 = **24.196 ms** |
| * GEMM | 172.372 | 2.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (nvfp4)  → 单次 **1.2583 ms** × 78 层 = **98.147 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.6291 ms** × 78 层 = **49.073 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.3225 ms** × 78 层 = **25.152 ms** |
| * MoE Compute | 1177.761 | 19.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **15.0995 ms** × 78 层 = **1177.761 ms** |
| **总计** | **6015.070** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:6015.07 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `b300_sxm` (EMPIRICAL), BS=1, TTFT=940.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 729.738 | 77.6% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **9.3556 ms** × 78 层 = **729.738 ms** |
| Logits + Other | 0.362 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 1 层 = **0.064 ms** |
| * Elementwise / Norm | 43.833 | 4.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 78 层 = **19.403 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 78 层 = **19.403 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 78 层 = **5.026 ms** |
| * GEMM | 22.977 | 2.4% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.1534 ms** × 78 层 = **11.965 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.0767 ms** × 78 层 = **5.982 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.0645 ms** × 78 层 = **5.030 ms** |
| * MoE Compute | 143.575 | 15.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **1.8407 ms** × 78 层 = **143.575 ms** |
| **总计** | **940.485** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:940.48 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=3427.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2238.619 | 65.3% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **28.7002 ms** × 78 层 = **2238.619 ms** |
| Logits + Other | 0.860 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.7103 ms** × 1 层 = **0.710 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1497 ms** × 1 层 = **0.150 ms** |
| * Elementwise / Norm | 103.701 | 3.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5899 ms** × 78 层 = **46.011 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5899 ms** × 78 层 = **46.011 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1497 ms** × 78 层 = **11.678 ms** |
| * GEMM | 131.099 | 3.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (fp8)  → 单次 **1.0178 ms** × 78 层 = **79.391 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (fp8)  → 单次 **0.5089 ms** × 78 层 = **39.695 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.1540 ms** × 78 层 = **12.013 ms** |
| * MoE Compute | 952.688 | 27.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **12.2139 ms** × 78 层 = **952.688 ms** |
| **总计** | **3426.967** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3426.97 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=3425.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2237.488 | 65.3% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **28.6857 ms** × 78 层 = **2237.488 ms** |
| Logits + Other | 0.860 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.7103 ms** × 1 层 = **0.710 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1497 ms** × 1 层 = **0.150 ms** |
| * Elementwise / Norm | 103.701 | 3.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5899 ms** × 78 层 = **46.011 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5899 ms** × 78 层 = **46.011 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1497 ms** × 78 层 = **11.678 ms** |
| * GEMM | 131.039 | 3.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (fp8)  → 单次 **1.0173 ms** × 78 层 = **79.351 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (fp8)  → 单次 **0.5087 ms** × 78 层 = **39.675 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.1540 ms** × 78 层 = **12.013 ms** |
| * MoE Compute | 952.207 | 27.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **12.2078 ms** × 78 层 = **952.207 ms** |
| **总计** | **3425.294** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3425.29 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=8706.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6479.831 | 74.4% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **83.0748 ms** × 78 层 = **6479.831 ms** |
| Logits + Other | 2.139 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.7704 ms** × 1 层 = **1.770 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3687 ms** × 1 层 = **0.369 ms** |
| * Elementwise / Norm | 257.433 | 3.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.4659 ms** × 78 层 = **114.337 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.4659 ms** × 78 层 = **114.337 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3687 ms** × 78 层 = **28.760 ms** |
| * GEMM | 250.348 | 2.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (nvfp4)  → 单次 **1.8336 ms** × 78 层 = **143.019 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.9168 ms** × 78 层 = **71.509 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.4592 ms** × 78 层 = **35.820 ms** |
| * MoE Compute | 1716.227 | 19.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **22.0029 ms** × 78 层 = **1716.227 ms** |
| **总计** | **8705.978** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:8705.98 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx5090` (EMPIRICAL), BS=1, TTFT=5724.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4243.902 | 74.1% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **54.4090 ms** × 78 层 = **4243.902 ms** |
| Logits + Other | 1.598 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.3219 ms** × 1 层 = **1.322 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.2761 ms** × 1 层 = **0.276 ms** |
| * Elementwise / Norm | 192.395 | 3.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.0953 ms** × 78 层 = **85.431 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.0953 ms** × 78 层 = **85.431 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.2761 ms** × 78 层 = **21.533 ms** |
| * GEMM | 163.801 | 2.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (nvfp4)  → 单次 **1.1998 ms** × 78 层 = **93.584 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.5999 ms** × 78 层 = **46.792 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.3003 ms** × 78 层 = **23.424 ms** |
| * MoE Compute | 1123.014 | 19.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **14.3976 ms** × 78 层 = **1123.014 ms** |
| **总计** | **5724.709** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5724.71 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx4090` (EMPIRICAL), BS=1, TTFT=10291.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6698.924 | 65.1% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **85.8836 ms** × 78 层 = **6698.924 ms** |
| Logits + Other | 2.851 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.3605 ms** × 1 层 = **2.360 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.4906 ms** × 1 层 = **0.491 ms** |
| * Elementwise / Norm | 343.011 | 3.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.9535 ms** × 78 层 = **152.371 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.9535 ms** × 78 层 = **152.371 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.4906 ms** × 78 层 = **38.268 ms** |
| * GEMM | 396.281 | 3.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (fp8)  → 单次 **3.0458 ms** × 78 层 = **237.571 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (fp8)  → 单次 **1.5229 ms** × 78 层 = **118.786 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.5118 ms** × 78 层 = **39.923 ms** |
| * MoE Compute | 2850.858 | 27.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **36.5495 ms** × 78 层 = **2850.858 ms** |
| **总计** | **10291.923** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:10291.92 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `ppu_m530` (EMPIRICAL), BS=1, TTFT=9589.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7245.269 | 75.6% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **92.8881 ms** × 78 层 = **7245.269 ms** |
| Logits + Other | 1.199 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.9914 ms** × 1 层 = **0.991 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.2078 ms** × 1 层 = **0.208 ms** |
| * Elementwise / Norm | 144.472 | 1.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.8222 ms** × 78 层 = **64.132 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.8222 ms** × 78 层 = **64.132 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.2078 ms** × 78 层 = **16.208 ms** |
| * GEMM | 279.767 | 2.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (nvfp4)  → 单次 **2.0502 ms** × 78 层 = **159.913 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (nvfp4)  → 单次 **1.0251 ms** × 78 层 = **79.957 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.5115 ms** × 78 层 = **39.897 ms** |
| * MoE Compute | 1918.958 | 20.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **24.6020 ms** × 78 层 = **1918.958 ms** |
| **总计** | **9589.665** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:9589.66 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `ppu_m890p` (EMPIRICAL), BS=1, TTFT=5689.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4286.057 | 75.3% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **54.9494 ms** × 78 层 = **4286.057 ms** |
| Logits + Other | 0.847 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.6998 ms** × 1 层 = **0.700 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1476 ms** × 1 层 = **0.148 ms** |
| * Elementwise / Norm | 102.186 | 1.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5813 ms** × 78 层 = **45.338 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5813 ms** × 78 层 = **45.338 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1476 ms** × 78 层 = **11.510 ms** |
| * GEMM | 165.549 | 2.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (nvfp4)  → 单次 **1.2128 ms** × 78 层 = **94.599 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.6064 ms** × 78 层 = **47.300 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.3032 ms** × 78 层 = **23.650 ms** |
| * MoE Compute | 1135.191 | 20.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **14.5537 ms** × 78 层 = **1135.191 ms** |
| **总计** | **5689.830** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5689.83 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=10291.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6698.924 | 65.1% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **85.8836 ms** × 78 层 = **6698.924 ms** |
| Logits + Other | 2.851 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.3605 ms** × 1 层 = **2.360 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.4906 ms** × 1 层 = **0.491 ms** |
| * Elementwise / Norm | 343.011 | 3.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.9535 ms** × 78 层 = **152.371 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.9535 ms** × 78 层 = **152.371 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.4906 ms** × 78 层 = **38.268 ms** |
| * GEMM | 396.281 | 3.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (fp8)  → 单次 **3.0458 ms** × 78 层 = **237.571 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (fp8)  → 单次 **1.5229 ms** × 78 层 = **118.786 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.5118 ms** × 78 层 = **39.923 ms** |
| * MoE Compute | 2850.858 | 27.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **36.5495 ms** × 78 层 = **2850.858 ms** |
| **总计** | **10291.923** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:10291.92 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=4861.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3557.427 | 73.2% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **45.6080 ms** × 78 层 = **3557.427 ms** |
| Logits + Other | 1.801 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.4899 ms** × 1 层 = **1.490 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3108 ms** × 1 层 = **0.311 ms** |
| * Elementwise / Norm | 216.762 | 4.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.2341 ms** × 78 层 = **96.260 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.2341 ms** × 78 层 = **96.260 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3108 ms** × 78 层 = **24.241 ms** |
| * GEMM | 142.975 | 2.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (nvfp4)  → 单次 **1.0066 ms** × 78 层 = **78.517 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.5033 ms** × 78 层 = **39.259 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.3231 ms** × 78 层 = **25.199 ms** |
| * MoE Compute | 942.208 | 19.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **12.0796 ms** × 78 层 = **942.208 ms** |
| **总计** | **4861.173** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4861.17 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `mi308x` (EMPIRICAL), BS=1, TTFT=16242.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 10906.375 | 67.1% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **139.8253 ms** × 78 层 = **10906.375 ms** |
| Logits + Other | 0.545 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.4489 ms** × 1 层 = **0.449 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 393,216,000B  → 单次 **0.0957 ms** × 1 层 = **0.096 ms** |
| * Elementwise / Norm | 65.805 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.3740 ms** × 78 层 = **29.169 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.3740 ms** × 78 层 = **29.169 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 393,216,000B  → 单次 **0.0957 ms** × 78 层 = **7.468 ms** |
| * GEMM | 628.526 | 3.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (fp8)  → 单次 **4.9588 ms** × 78 层 = **386.785 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (fp8)  → 单次 **2.4794 ms** × 78 层 = **193.393 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.6198 ms** × 78 层 = **48.348 ms** |
| * MoE Compute | 4641.421 | 28.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **59.5054 ms** × 78 层 = **4641.421 ms** |
| **总计** | **16242.672** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:16242.67 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `mi355x` (EMPIRICAL), BS=1, TTFT=966.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 706.820 | 73.1% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **9.0618 ms** × 78 层 = **706.820 ms** |
| Logits + Other | 0.362 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 1 层 = **0.064 ms** |
| * Elementwise / Norm | 43.833 | 4.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 78 层 = **19.403 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 78 层 = **19.403 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 78 层 = **5.026 ms** |
| * GEMM | 28.431 | 2.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (nvfp4)  → 单次 **0.2000 ms** × 78 层 = **15.601 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.1000 ms** × 78 层 = **7.800 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.0645 ms** × 78 层 = **5.030 ms** |
| * MoE Compute | 187.206 | 19.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **2.4001 ms** × 78 层 = **187.206 ms** |
| **总计** | **966.652** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:966.65 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `ppu_m890l` (EMPIRICAL), BS=1, TTFT=6156.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4644.161 | 75.4% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **59.5405 ms** × 78 层 = **4644.161 ms** |
| Logits + Other | 0.847 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.6998 ms** × 1 层 = **0.700 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1476 ms** × 1 层 = **0.148 ms** |
| * Elementwise / Norm | 102.186 | 1.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5813 ms** × 78 层 = **45.338 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5813 ms** × 78 层 = **45.338 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1476 ms** × 78 层 = **11.510 ms** |
| * GEMM | 179.380 | 2.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×6144 (nvfp4)  → 单次 **1.3141 ms** × 78 层 = **102.503 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×2048 (nvfp4)  → 单次 **0.6571 ms** × 78 层 = **51.252 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×6144 (float16)  → 单次 **0.3285 ms** × 78 层 = **25.626 ms** |
| * MoE Compute | 1230.037 | 20.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **15.7697 ms** × 78 层 = **1230.037 ms** |
| **总计** | **6156.612** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:6156.61 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h20` (EMPIRICAL), BS=1, TTFT=53541.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 38914.734 | 72.7% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **498.9068 ms** × 78 层 = **38914.734 ms** |
| Logits + Other | 0.823 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.5803 ms** × 1 层 = **0.580 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2428 ms** × 1 层 = **0.243 ms** |
| * Elementwise / Norm | 169.018 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.9621 ms** × 78 层 = **75.041 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.9621 ms** × 78 层 = **75.041 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2428 ms** × 78 层 = **18.936 ms** |
| * GEMM | 1724.199 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×6144 (fp8)  → 单次 **13.6031 ms** × 78 层 = **1061.046 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×2048 (fp8)  → 单次 **6.8016 ms** × 78 层 = **530.523 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×256×6144 (float16)  → 单次 **1.7004 ms** × 78 层 = **132.631 ms** |
| * MoE Compute | 12732.547 | 23.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **163.2378 ms** × 78 层 = **12732.547 ms** |
| **总计** | **53541.321** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:53541.32 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `gb300` (EMPIRICAL), BS=1, TTFT=2219.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1839.453 | 82.9% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **23.5827 ms** × 78 层 = **1839.453 ms** |
| Logits + Other | 0.423 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 1 层 = **0.126 ms** |
| * Elementwise / Norm | 86.964 | 3.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 78 层 = **38.573 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 78 层 = **38.573 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 78 层 = **9.819 ms** |
| * GEMM | 41.429 | 1.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×6144 (nvfp4)  → 单次 **0.2684 ms** × 78 层 = **20.938 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×2048 (nvfp4)  → 单次 **0.1342 ms** × 78 层 = **10.469 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×256×6144 (float16)  → 单次 **0.1285 ms** × 78 层 = **10.022 ms** |
| * MoE Compute | 251.256 | 11.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **3.2212 ms** × 78 层 = **251.256 ms** |
| **总计** | **2219.525** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2219.52 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=53541.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 38914.734 | 72.7% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **498.9068 ms** × 78 层 = **38914.734 ms** |
| Logits + Other | 0.823 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.5803 ms** × 1 层 = **0.580 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2428 ms** × 1 层 = **0.243 ms** |
| * Elementwise / Norm | 169.018 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.9621 ms** × 78 层 = **75.041 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.9621 ms** × 78 层 = **75.041 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2428 ms** × 78 层 = **18.936 ms** |
| * GEMM | 1724.199 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×6144 (fp8)  → 单次 **13.6031 ms** × 78 层 = **1061.046 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×2048 (fp8)  → 单次 **6.8016 ms** × 78 层 = **530.523 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×256×6144 (float16)  → 单次 **1.7004 ms** × 78 层 = **132.631 ms** |
| * MoE Compute | 12732.547 | 23.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **163.2378 ms** × 78 层 = **12732.547 ms** |
| **总计** | **53541.321** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:53541.32 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `b200_sxm` (EMPIRICAL), BS=1, TTFT=2741.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2172.809 | 79.3% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **27.8565 ms** × 78 层 = **2172.809 ms** |
| Logits + Other | 0.423 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 1 层 = **0.126 ms** |
| * Elementwise / Norm | 86.964 | 3.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 78 层 = **38.573 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 78 层 = **38.573 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 78 层 = **9.819 ms** |
| * GEMM | 62.367 | 2.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×6144 (nvfp4)  → 单次 **0.4474 ms** × 78 层 = **34.897 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×2048 (nvfp4)  → 单次 **0.2237 ms** × 78 层 = **17.448 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×256×6144 (float16)  → 单次 **0.1285 ms** × 78 层 = **10.022 ms** |
| * MoE Compute | 418.759 | 15.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **5.3687 ms** × 78 层 = **418.759 ms** |
| **总计** | **2741.322** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2741.32 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `gb200` (EMPIRICAL), BS=1, TTFT=2476.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1955.528 | 78.9% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **25.0709 ms** × 78 层 = **1955.528 ms** |
| Logits + Other | 0.423 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 1 层 = **0.126 ms** |
| * Elementwise / Norm | 86.964 | 3.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 78 层 = **38.573 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 78 层 = **38.573 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 78 层 = **9.819 ms** |
| * GEMM | 57.133 | 2.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×6144 (nvfp4)  → 单次 **0.4027 ms** × 78 层 = **31.407 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×2048 (nvfp4)  → 单次 **0.2013 ms** × 78 层 = **15.703 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×256×6144 (float16)  → 单次 **0.1285 ms** × 78 层 = **10.022 ms** |
| * MoE Compute | 376.883 | 15.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **4.8318 ms** × 78 层 = **376.883 ms** |
| **总计** | **2476.931** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2476.93 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h200_sxm` (EMPIRICAL), BS=1, TTFT=8132.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5823.438 | 71.6% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **74.6595 ms** × 78 层 = **5823.438 ms** |
| Logits + Other | 0.703 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.4957 ms** × 1 层 = **0.496 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2078 ms** × 1 层 = **0.208 ms** |
| * Elementwise / Norm | 144.472 | 1.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.8222 ms** × 78 层 = **64.132 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.8222 ms** × 78 层 = **64.132 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2078 ms** × 78 层 = **16.208 ms** |
| * GEMM | 258.020 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×6144 (fp8)  → 单次 **2.0357 ms** × 78 层 = **158.781 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×2048 (fp8)  → 单次 **1.0178 ms** × 78 层 = **79.391 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×256×6144 (float16)  → 单次 **0.2545 ms** × 78 层 = **19.848 ms** |
| * MoE Compute | 1905.376 | 23.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **24.4279 ms** × 78 层 = **1905.376 ms** |
| **总计** | **8132.009** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:8132.01 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=24608.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17426.265 | 70.8% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **223.4137 ms** × 78 层 = **17426.265 ms** |
| Logits + Other | 3.339 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.3605 ms** × 1 层 = **2.360 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.9782 ms** × 1 层 = **0.978 ms** |
| * Elementwise / Norm | 685.319 | 2.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **3.9040 ms** × 78 层 = **304.508 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **3.9040 ms** × 78 层 = **304.508 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.9782 ms** × 78 层 = **76.303 ms** |
| * GEMM | 792.257 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×6144 (fp8)  → 单次 **6.0916 ms** × 78 层 = **475.143 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×2048 (fp8)  → 单次 **3.0458 ms** × 78 层 = **237.571 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×256×6144 (float16)  → 单次 **1.0198 ms** × 78 层 = **79.542 ms** |
| * MoE Compute | 5701.715 | 23.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **73.0989 ms** × 78 层 = **5701.715 ms** |
| **总计** | **24608.895** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:24608.90 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `mi308x` (EMPIRICAL), BS=1, TTFT=39042.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 28371.333 | 72.7% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **363.7350 ms** × 78 层 = **28371.333 ms** |
| Logits + Other | 0.637 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.4489 ms** × 1 层 = **0.449 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.1885 ms** × 1 层 = **0.188 ms** |
| * Elementwise / Norm | 130.908 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.7449 ms** × 78 层 = **58.104 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.7449 ms** × 78 层 = **58.104 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.1885 ms** × 78 层 = **14.701 ms** |
| * GEMM | 1257.052 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×6144 (fp8)  → 单次 **9.9176 ms** × 78 层 = **773.570 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×2048 (fp8)  → 单次 **4.9588 ms** × 78 层 = **386.785 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×256×6144 (float16)  → 单次 **1.2397 ms** × 78 层 = **96.696 ms** |
| * MoE Compute | 9282.842 | 23.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **119.0108 ms** × 78 层 = **9282.842 ms** |
| **总计** | **39042.773** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:39042.77 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `l20` (EMPIRICAL), BS=1, TTFT=33864.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24097.827 | 71.2% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **308.9465 ms** × 78 层 = **24097.827 ms** |
| Logits + Other | 3.895 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.7539 ms** × 1 层 = **2.754 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **1.1408 ms** × 1 层 = **1.141 ms** |
| * Elementwise / Norm | 799.422 | 2.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **4.5541 ms** × 78 层 = **355.221 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **4.5541 ms** × 78 层 = **355.221 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **1.1408 ms** × 78 层 = **88.981 ms** |
| * GEMM | 1078.373 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×6144 (fp8)  → 单次 **8.4237 ms** × 78 层 = **657.049 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×2048 (fp8)  → 单次 **4.2119 ms** × 78 层 = **328.525 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×256×6144 (float16)  → 单次 **1.1897 ms** × 78 层 = **92.799 ms** |
| * MoE Compute | 7884.590 | 23.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **101.0845 ms** × 78 层 = **7884.590 ms** |
| **总计** | **33864.106** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:33864.11 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `b300_sxm` (EMPIRICAL), BS=1, TTFT=2471.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2051.206 | 83.0% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **26.2975 ms** × 78 层 = **2051.206 ms** |
| Logits + Other | 0.423 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 1 层 = **0.126 ms** |
| * Elementwise / Norm | 86.964 | 3.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 78 层 = **38.573 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 78 层 = **38.573 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 78 层 = **9.819 ms** |
| * GEMM | 45.916 | 1.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×6144 (nvfp4)  → 单次 **0.3068 ms** × 78 层 = **23.929 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×2048 (nvfp4)  → 单次 **0.1534 ms** × 78 层 = **11.965 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×256×6144 (float16)  → 单次 **0.1285 ms** × 78 层 = **10.022 ms** |
| * MoE Compute | 287.149 | 11.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **3.6814 ms** × 78 层 = **287.149 ms** |
| **总计** | **2471.659** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2471.66 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=8194.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5820.496 | 71.0% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **74.6217 ms** × 78 层 = **5820.496 ms** |
| Logits + Other | 1.007 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.7103 ms** × 1 层 = **0.710 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2964 ms** × 1 层 = **0.296 ms** |
| * Elementwise / Norm | 206.700 | 2.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **1.1768 ms** × 78 层 = **91.789 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **1.1768 ms** × 78 层 = **91.789 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2964 ms** × 78 层 = **23.123 ms** |
| * GEMM | 261.986 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×6144 (fp8)  → 单次 **2.0346 ms** × 78 层 = **158.701 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×2048 (fp8)  → 单次 **1.0173 ms** × 78 层 = **79.351 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×256×6144 (float16)  → 单次 **0.3068 ms** × 78 层 = **23.934 ms** |
| * MoE Compute | 1904.413 | 23.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **24.4156 ms** × 78 层 = **1904.413 ms** |
| **总计** | **8194.602** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:8194.60 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=12382.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9777.639 | 79.0% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **125.3543 ms** × 78 层 = **9777.639 ms** |
| Logits + Other | 2.108 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.4899 ms** × 1 层 = **1.490 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.6186 ms** × 1 层 = **0.619 ms** |
| * Elementwise / Norm | 432.821 | 3.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **2.4652 ms** × 78 层 = **192.287 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **2.4652 ms** × 78 层 = **192.287 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.6186 ms** × 78 层 = **48.247 ms** |
| * GEMM | 285.758 | 2.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×6144 (nvfp4)  → 单次 **2.0133 ms** × 78 层 = **157.035 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×2048 (nvfp4)  → 单次 **1.0066 ms** × 78 层 = **78.517 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×256×6144 (float16)  → 单次 **0.6437 ms** × 78 层 = **50.206 ms** |
| * MoE Compute | 1884.417 | 15.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **24.1592 ms** × 78 层 = **1884.417 ms** |
| **总计** | **12382.743** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:12382.74 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=8198.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5823.438 | 71.0% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **74.6595 ms** × 78 层 = **5823.438 ms** |
| Logits + Other | 1.007 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.7103 ms** × 1 层 = **0.710 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2964 ms** × 1 层 = **0.296 ms** |
| * Elementwise / Norm | 206.700 | 2.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **1.1768 ms** × 78 层 = **91.789 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **1.1768 ms** × 78 层 = **91.789 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2964 ms** × 78 层 = **23.123 ms** |
| * GEMM | 262.106 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×6144 (fp8)  → 单次 **2.0357 ms** × 78 层 = **158.781 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×2048 (fp8)  → 单次 **1.0178 ms** × 78 层 = **79.391 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×256×6144 (float16)  → 单次 **0.3068 ms** × 78 层 = **23.934 ms** |
| * MoE Compute | 1905.376 | 23.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **24.4279 ms** × 78 层 = **1905.376 ms** |
| **总计** | **8198.627** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:8198.63 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=15356.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 12222.048 | 79.6% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **156.6929 ms** × 78 层 = **12222.048 ms** |
| Logits + Other | 2.104 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.4871 ms** × 1 层 = **1.487 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.6174 ms** × 1 层 = **0.617 ms** |
| * Elementwise / Norm | 432.011 | 2.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **2.4606 ms** × 78 层 = **191.927 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **2.4606 ms** × 78 层 = **191.927 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.6174 ms** × 78 层 = **48.157 ms** |
| * GEMM | 344.552 | 2.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×6144 (nvfp4)  → 单次 **2.5166 ms** × 78 层 = **196.293 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×2048 (nvfp4)  → 单次 **1.2583 ms** × 78 层 = **98.147 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×256×6144 (float16)  → 单次 **0.6425 ms** × 78 层 = **50.112 ms** |
| * MoE Compute | 2355.521 | 15.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **30.1990 ms** × 78 层 = **2355.521 ms** |
| **总计** | **15356.237** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:15356.24 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx4090` (EMPIRICAL), BS=1, TTFT=24608.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17426.265 | 70.8% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **223.4137 ms** × 78 层 = **17426.265 ms** |
| Logits + Other | 3.339 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.3605 ms** × 1 层 = **2.360 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.9782 ms** × 1 层 = **0.978 ms** |
| * Elementwise / Norm | 685.319 | 2.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **3.9040 ms** × 78 层 = **304.508 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **3.9040 ms** × 78 层 = **304.508 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.9782 ms** × 78 层 = **76.303 ms** |
| * GEMM | 792.257 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×6144 (fp8)  → 单次 **6.0916 ms** × 78 层 = **475.143 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×2048 (fp8)  → 单次 **3.0458 ms** × 78 层 = **237.571 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×256×6144 (float16)  → 单次 **1.0198 ms** × 78 层 = **79.542 ms** |
| * MoE Compute | 5701.715 | 23.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **73.0989 ms** × 78 层 = **5701.715 ms** |
| **总计** | **24608.895** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:24608.90 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `ppu_m890l` (EMPIRICAL), BS=1, TTFT=15788.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 12764.541 | 80.8% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **163.6480 ms** × 78 层 = **12764.541 ms** |
| Logits + Other | 0.992 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.6998 ms** × 1 层 = **0.700 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2921 ms** × 1 层 = **0.292 ms** |
| * Elementwise / Norm | 203.671 | 1.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **1.1595 ms** × 78 层 = **90.442 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **1.1595 ms** × 78 层 = **90.442 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2921 ms** × 78 层 = **22.786 ms** |
| * GEMM | 358.761 | 2.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×6144 (nvfp4)  → 单次 **2.6283 ms** × 78 层 = **205.006 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×2048 (nvfp4)  → 单次 **1.3141 ms** × 78 层 = **102.503 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×256×6144 (float16)  → 单次 **0.6571 ms** × 78 层 = **51.252 ms** |
| * MoE Compute | 2460.074 | 15.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **31.5394 ms** × 78 层 = **2460.074 ms** |
| **总计** | **15788.039** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:15788.04 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=22259.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17809.906 | 80.0% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **228.3321 ms** × 78 层 = **17809.906 ms** |
| Logits + Other | 2.505 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.7704 ms** × 1 层 = **1.770 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.7344 ms** × 1 层 = **0.734 ms** |
| * Elementwise / Norm | 514.165 | 2.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **2.9287 ms** × 78 层 = **228.440 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **2.9287 ms** × 78 层 = **228.440 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.7344 ms** × 78 层 = **57.285 ms** |
| * GEMM | 500.697 | 2.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×6144 (nvfp4)  → 单次 **3.6672 ms** × 78 层 = **286.038 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×2048 (nvfp4)  → 单次 **1.8336 ms** × 78 层 = **143.019 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×256×6144 (float16)  → 单次 **0.9185 ms** × 78 层 = **71.640 ms** |
| * MoE Compute | 3432.453 | 15.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **44.0058 ms** × 78 层 = **3432.453 ms** |
| **总计** | **22259.726** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:22259.73 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx5090` (EMPIRICAL), BS=1, TTFT=14624.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11665.350 | 79.8% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **149.5558 ms** × 78 层 = **11665.350 ms** |
| Logits + Other | 1.871 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.3219 ms** × 1 层 = **1.322 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.5491 ms** × 1 层 = **0.549 ms** |
| * Elementwise / Norm | 384.088 | 2.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **2.1875 ms** × 78 层 = **170.628 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **2.1875 ms** × 78 层 = **170.628 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.5491 ms** × 78 层 = **42.832 ms** |
| * GEMM | 327.601 | 2.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×6144 (nvfp4)  → 单次 **2.3996 ms** × 78 层 = **187.169 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×2048 (nvfp4)  → 单次 **1.1998 ms** × 78 层 = **93.584 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×256×6144 (float16)  → 单次 **0.6006 ms** × 78 层 = **46.848 ms** |
| * MoE Compute | 2246.027 | 15.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **28.7952 ms** × 78 层 = **2246.027 ms** |
| **总计** | **14624.938** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:14624.94 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `ppu_m530` (EMPIRICAL), BS=1, TTFT=24600.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19913.724 | 80.9% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **255.3042 ms** × 78 层 = **19913.724 ms** |
| Logits + Other | 1.404 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.9914 ms** × 1 层 = **0.991 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.4126 ms** × 1 层 = **0.413 ms** |
| * Elementwise / Norm | 288.241 | 1.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **1.6414 ms** × 78 层 = **128.029 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **1.6414 ms** × 78 层 = **128.029 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.4126 ms** × 78 层 = **32.183 ms** |
| * GEMM | 559.534 | 2.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×6144 (nvfp4)  → 单次 **4.1003 ms** × 78 层 = **319.826 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×2048 (nvfp4)  → 单次 **2.0502 ms** × 78 层 = **159.913 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×256×6144 (float16)  → 单次 **1.0230 ms** × 78 层 = **79.794 ms** |
| * MoE Compute | 3837.916 | 15.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **49.2041 ms** × 78 层 = **3837.916 ms** |
| **总计** | **24600.819** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:24600.82 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `mi355x` (EMPIRICAL), BS=1, TTFT=2461.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1942.706 | 78.9% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **24.9065 ms** × 78 层 = **1942.706 ms** |
| Logits + Other | 0.423 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 1 层 = **0.126 ms** |
| * Elementwise / Norm | 86.964 | 3.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 78 层 = **38.573 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 78 层 = **38.573 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 78 层 = **9.819 ms** |
| * GEMM | 56.824 | 2.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×6144 (nvfp4)  → 单次 **0.4000 ms** × 78 层 = **31.201 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×2048 (nvfp4)  → 单次 **0.2000 ms** × 78 层 = **15.601 ms**<br>`context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×256×6144 (float16)  → 单次 **0.1285 ms** × 78 层 = **10.022 ms** |
| * MoE Compute | 374.412 | 15.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **4.8002 ms** × 78 层 = **374.412 ms** |
| **总计** | **2461.329** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2461.33 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `ppu_m890p` (EMPIRICAL), BS=1, TTFT=14586.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11780.288 | 80.8% | `context_attention` (query_context_dsa_module, compute, empirical ÷0.5): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **151.0293 ms** × 78 层 = **11780.288 ms** |
| Logits + Other | 0.992 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.6998 ms** × 1 层 = **0.700 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2921 ms** × 1 层 = **0.292 ms** |
| * Elementwise / Norm | 203.671 | 1.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **1.1595 ms** × 78 层 = **90.442 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **1.1595 ms** × 78 层 = **90.442 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2921 ms** × 78 层 = **22.786 ms** |
| * GEMM | 331.097 | 2.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×6144 (nvfp4)  → 单次 **2.4256 ms** × 78 层 = **189.198 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×2048 (nvfp4)  → 单次 **1.2128 ms** × 78 层 = **94.599 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×256×6144 (float16)  → 单次 **0.6064 ms** × 78 层 = **47.300 ms** |
| * MoE Compute | 2270.382 | 15.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **29.1075 ms** × 78 层 = **2270.382 ms** |
| **总计** | **14586.429** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:14586.43 ms(100.0%)  — 通信/计算 = 0.00×

## 通信 vs 计算汇总


**`ppu_m890p` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 317.24 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 3265.48 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 8134.49 | 100.0% | 0.00× |

**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 88.39 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 532.90 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1361.40 | 100.0% | 0.00× |

**`h100_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 356.46 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2069.42 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 4811.31 | 100.0% | 0.00× |

**`rtx4090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 1149.71 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 6223.30 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 14458.67 | 100.0% | 0.00× |

**`rtx_pro_6000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 449.81 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2821.15 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 6972.34 | 100.0% | 0.00× |

**`rtx5090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 442.64 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 3306.03 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 8199.78 | 100.0% | 0.00× |

**`rtx_pro_5000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 625.23 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 5020.27 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 12464.24 | 100.0% | 0.00× |

**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 1357.61 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 13330.29 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 31158.07 | 100.0% | 0.00× |

**`ascend_950pr` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 484.89 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 3477.46 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 8617.81 | 100.0% | 0.00× |

**`h20_96gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 1357.61 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 13330.29 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 31158.07 | 100.0% | 0.00× |

**`ppu_m530` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 501.56 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 5497.59 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 13705.97 | 100.0% | 0.00× |

**`h800_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 356.40 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2068.42 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 4808.97 | 100.0% | 0.00× |

**`mi308x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 990.18 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 9721.66 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 22722.25 | 100.0% | 0.00× |

**`ppu_m890l` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 331.80 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 3531.48 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 8800.50 | 100.0% | 0.00× |

**`mi355x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 89.66 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 560.71 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1385.69 | 100.0% | 0.00× |

**`l20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 1409.62 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 8539.26 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 19861.37 | 100.0% | 0.00× |

**`h200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 280.78 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2042.65 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 4758.01 | 100.0% | 0.00× |

**`b200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 93.02 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 622.53 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1540.65 | 100.0% | 0.00× |

**`rtx4090_48gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 1149.71 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 6223.30 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 14458.67 | 100.0% | 0.00× |

**`gb300` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 85.43 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 478.61 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1223.22 | 100.0% | 0.00× |

**`gb200` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 89.85 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 564.16 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1394.32 | 100.0% | 0.00× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 139.95 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 1075.32 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 2741.32 | 100.0% | 0.00× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 2167.13 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 22273.36 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 53541.32 | 100.0% | 0.00× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 133.81 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 972.71 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 2476.93 | 100.0% | 0.00× |

**`h20_96gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 2167.13 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 22273.36 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 53541.32 | 100.0% | 0.00× |

**`rtx4090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 1648.05 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 10291.92 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 24608.90 | 100.0% | 0.00× |

**`gb300` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 125.57 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 844.00 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 2219.52 | 100.0% | 0.00× |

**`h800_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 516.81 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 3425.29 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 8194.60 | 100.0% | 0.00× |

**`mi355x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 133.45 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 966.65 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 2461.33 | 100.0% | 0.00× |

**`rtx_pro_5000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 961.00 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 8705.98 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 22259.73 | 100.0% | 0.00× |

**`h100_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 516.91 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 3426.97 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 8198.63 | 100.0% | 0.00× |

**`mi308x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 1580.66 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 16242.67 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 39042.77 | 100.0% | 0.00× |

**`rtx5090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 671.45 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 5724.71 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 14624.94 | 100.0% | 0.00× |

**`rtx4090_48gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 1648.05 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 10291.92 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 24608.90 | 100.0% | 0.00× |

**`ascend_950pr` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 729.88 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 6015.07 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 15356.24 | 100.0% | 0.00× |

**`l20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 2053.41 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 14148.62 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 33864.11 | 100.0% | 0.00× |

**`ppu_m890l` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 543.96 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 6156.61 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 15788.04 | 100.0% | 0.00× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 131.33 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 940.48 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 2471.66 | 100.0% | 0.00× |

**`h200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 422.31 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 3393.50 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 8132.01 | 100.0% | 0.00× |

**`rtx_pro_6000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 661.50 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 4861.17 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 12382.74 | 100.0% | 0.00× |

**`ppu_m530` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 827.53 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 9589.66 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 24600.82 | 100.0% | 0.00× |

**`ppu_m890p` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 515.89 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 5689.83 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 14586.43 | 100.0% | 0.00× |

# 系统对比总览

## 硬件规格对比

| 指标 | ppu_m890p | b300_sxm | h100_sxm | rtx4090 | rtx_pro_6000 | rtx5090 | rtx_pro_5000 | h20 | ascend_950pr | h20_96gb | ppu_m530 | h800_sxm | mi308x | ppu_m890l | mi355x | l20 | h200_sxm | b200_sxm | rtx4090_48gb | gb300 | gb200 | 对比(vs ppu_m890p) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 144 GiB | 288 GiB | 80 GiB | 24 GiB | 96 GiB | 32 GiB | 72 GiB | 141 GiB | 128 GiB | 96 GiB | 64 GiB | 80 GiB | 192 GiB | 96 GiB | 288 GiB | 48 GiB | 141 GiB | 180 GiB | 48 GiB | 278 GiB | 185 GiB | b300_sxm=2.00×, h100_sxm=0.56×, rtx4090=0.17×, rtx_pro_6000=0.67×, rtx5090=0.22×, rtx_pro_5000=0.50×, h20=0.98×, ascend_950pr=0.89×, h20_96gb=0.67×, ppu_m530=0.44×, h800_sxm=0.56×, mi308x=1.33×, ppu_m890l=0.67×, mi355x=2.00×, l20=0.33×, h200_sxm=0.98×, b200_sxm=1.25×, rtx4090_48gb=0.33×, gb300=1.93×, gb200=1.28× |
| HBM 带宽 | 3.4 TB/s | 8.0 TB/s | 3.4 TB/s | 1.0 TB/s | 1.6 TB/s | 1.8 TB/s | 1.3 TB/s | 4.1 TB/s | 1.6 TB/s | 4.1 TB/s | 2.4 TB/s | 3.4 TB/s | 5.3 TB/s | 3.4 TB/s | 8.0 TB/s | 0.9 TB/s | 4.8 TB/s | 8.0 TB/s | 1.0 TB/s | 8.0 TB/s | 8.0 TB/s | b300_sxm=2.35×, h100_sxm=0.99×, rtx4090=0.30×, rtx_pro_6000=0.47×, rtx5090=0.53×, rtx_pro_5000=0.40×, h20=1.21×, ascend_950pr=0.47×, h20_96gb=1.21×, ppu_m530=0.71×, h800_sxm=0.99×, mi308x=1.56×, ppu_m890l=1.00×, mi355x=2.35×, l20=0.25×, h200_sxm=1.41×, b200_sxm=2.35×, rtx4090_48gb=0.30×, gb300=2.35×, gb200=2.35× |
| BF16/FP16 TFLOPS | 415 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 330 TFLOPS | 468 TFLOPS | 419 TFLOPS | 274 TFLOPS | 148 TFLOPS | 425 TFLOPS | 148 TFLOPS | 246 TFLOPS | 989 TFLOPS | 203 TFLOPS | 383 TFLOPS | 2517 TFLOPS | 239 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 330 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | b300_sxm=5.42×, h100_sxm=2.38×, rtx4090=0.80×, rtx_pro_6000=1.13×, rtx5090=1.01×, rtx_pro_5000=0.66×, h20=0.36×, ascend_950pr=1.02×, h20_96gb=0.36×, ppu_m530=0.59×, h800_sxm=2.38×, mi308x=0.49×, ppu_m890l=0.92×, mi355x=6.06×, l20=0.58×, h200_sxm=2.38×, b200_sxm=5.42×, rtx4090_48gb=0.80×, gb300=6.02×, gb200=6.02× |
| FP8 TFLOPS | 830 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 661 TFLOPS | 1000 TFLOPS | 838 TFLOPS | 549 TFLOPS | 296 TFLOPS | 800 TFLOPS | 296 TFLOPS | 491 TFLOPS | 1979 TFLOPS | 406 TFLOPS | 766 TFLOPS | 5033 TFLOPS | 478 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 661 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | b300_sxm=5.42×, h100_sxm=2.38×, rtx4090=0.80×, rtx_pro_6000=1.20×, rtx5090=1.01×, rtx_pro_5000=0.66×, h20=0.36×, ascend_950pr=0.96×, h20_96gb=0.36×, ppu_m530=0.59×, h800_sxm=2.38×, mi308x=0.49×, ppu_m890l=0.92×, mi355x=6.06×, l20=0.58×, h200_sxm=2.38×, b200_sxm=5.42×, rtx4090_48gb=0.80×, gb300=6.02×, gb200=6.02× |
| FP4 TFLOPS | 1660 TFLOPS | 13125 TFLOPS | — | — | 2000 TFLOPS | 1678 TFLOPS | 1098 TFLOPS | — | 1600 TFLOPS | — | 982 TFLOPS | — | — | 1532 TFLOPS | 10066 TFLOPS | — | — | 9000 TFLOPS | — | 15000 TFLOPS | 10000 TFLOPS | b300_sxm=7.91×, h100_sxm=—, rtx4090=—, rtx_pro_6000=1.20×, rtx5090=1.01×, rtx_pro_5000=0.66×, h20=—, ascend_950pr=0.96×, h20_96gb=—, ppu_m530=0.59×, h800_sxm=—, mi308x=—, ppu_m890l=0.92×, mi355x=6.06×, l20=—, h200_sxm=—, b200_sxm=5.42×, rtx4090_48gb=—, gb300=9.04×, gb200=6.02× |
| TDP | 1000 W | 1400 W | 700 W | 450 W | 600 W | 575 W | 250 W | 400 W | 600 W | 500 W | 450 W | 700 W | 650 W | 850 W | 750 W | 275 W | 700 W | 1000 W | 450 W | 1400 W | 1200 W | b300_sxm=1.40×, h100_sxm=0.70×, rtx4090=0.45×, rtx_pro_6000=0.60×, rtx5090=0.57×, rtx_pro_5000=0.25×, h20=0.40×, ascend_950pr=0.60×, h20_96gb=0.50×, ppu_m530=0.45×, h800_sxm=0.70×, mi308x=0.65×, ppu_m890l=0.85×, mi355x=0.75×, l20=0.28×, h200_sxm=0.70×, b200_sxm=1.00×, rtx4090_48gb=0.45×, gb300=1.40×, gb200=1.20× |
| SM 架构版本 | 0 | 103 | 90 | 89 | 100 | 100 | 100 | 90 | 0 | 90 | 0 | 90 | 0 | 0 | 0 | 89 | 90 | 100 | 89 | 103 | 100 | — |
| 每节点 GPU 数 | 64 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 64 | 8 | 8 | 64 | 8 | 8 | 8 | 8 | 8 | 4 | 4 | — |
| 节点内单 GPU 带宽 | 800 GB/s | 900 GB/s | 450 GB/s | 28 GB/s | 48 GB/s | 48 GB/s | 48 GB/s | 450 GB/s | 150 GB/s | 450 GB/s | 400 GB/s | 200 GB/s | 448 GB/s | 800 GB/s | 538 GB/s | 25 GB/s | 450 GB/s | 900 GB/s | 28 GB/s | 900 GB/s | 900 GB/s | b300_sxm=1.12×, h100_sxm=0.56×, rtx4090=0.04×, rtx_pro_6000=0.06×, rtx5090=0.06×, rtx_pro_5000=0.06×, h20=0.56×, ascend_950pr=0.19×, h20_96gb=0.56×, ppu_m530=0.50×, h800_sxm=0.25×, mi308x=0.56×, ppu_m890l=1.00×, mi355x=0.67×, l20=0.03×, h200_sxm=0.56×, b200_sxm=1.12×, rtx4090_48gb=0.04×, gb300=1.12×, gb200=1.12× |
| 节点间单 GPU 带宽 | 800 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 900 GB/s | b300_sxm=0.12×, h100_sxm=0.06×, rtx4090=0.06×, rtx_pro_6000=0.06×, rtx5090=0.06×, rtx_pro_5000=0.06×, h20=0.06×, ascend_950pr=0.06×, h20_96gb=0.06×, ppu_m530=0.50×, h800_sxm=0.06×, mi308x=0.06×, ppu_m890l=1.00×, mi355x=0.06×, l20=0.06×, h200_sxm=0.06×, b200_sxm=0.12×, rtx4090_48gb=0.06×, gb300=1.12×, gb200=1.12× |
| 互联拓扑 | icn_switch | nvswitch | nvswitch | pcie | pcie | pcie | pcie | nvswitch | fullmesh | nvswitch | icn_switch | nvswitch | fullmesh | icn_switch | fullmesh | pcie | nvswitch | nvswitch | pcie | nvswitch | nvswitch | — |
| PCIe 带宽 | 128 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | b300_sxm=1.00×, h100_sxm=0.50×, rtx4090=0.25×, rtx_pro_6000=0.50×, rtx5090=0.50×, rtx_pro_5000=0.50×, h20=0.50×, ascend_950pr=0.50×, h20_96gb=0.50×, ppu_m530=1.00×, h800_sxm=0.50×, mi308x=0.50×, ppu_m890l=1.00×, mi355x=0.50×, l20=0.25×, h200_sxm=0.50×, b200_sxm=1.00×, rtx4090_48gb=0.25×, gb300=0.50×, gb200=0.50× |

## 端到端对比

| 指标 | ppu_m890p | b300_sxm | h100_sxm | rtx4090 | rtx_pro_6000 | rtx5090 | rtx_pro_5000 | h20 | ascend_950pr | h20_96gb | ppu_m530 | h800_sxm | mi308x | ppu_m890l | mi355x | l20 | h200_sxm | b200_sxm | rtx4090_48gb | gb300 | gb200 | 对比(vs ppu_m890p) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| TTFT | 317.244 ms | 88.394 ms | 356.456 ms | 1149.708 ms | 449.810 ms | 442.645 ms | 625.231 ms | 1357.610 ms | 484.891 ms | 1357.610 ms | 501.561 ms | 356.402 ms | 990.181 ms | 331.800 ms | 89.660 ms | 1409.619 ms | 280.776 ms | 93.016 ms | 1149.708 ms | 85.434 ms | 89.847 ms | b300_sxm=0.28×, h100_sxm=1.12×, rtx4090=3.62×, rtx_pro_6000=1.42×, rtx5090=1.40×, rtx_pro_5000=1.97×, h20=4.28×, ascend_950pr=1.53×, h20_96gb=4.28×, ppu_m530=1.58×, h800_sxm=1.12×, mi308x=3.12×, ppu_m890l=1.05×, mi355x=0.28×, l20=4.44×, h200_sxm=0.89×, b200_sxm=0.29×, rtx4090_48gb=3.62×, gb300=0.27×, gb200=0.28×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | b300_sxm=—, h100_sxm=—, rtx4090=—, rtx_pro_6000=—, rtx5090=—, rtx_pro_5000=—, h20=—, ascend_950pr=—, h20_96gb=—, ppu_m530=—, h800_sxm=—, mi308x=—, ppu_m890l=—, mi355x=—, l20=—, h200_sxm=—, b200_sxm=—, rtx4090_48gb=—, gb300=—, gb200=—  (越低越好) |
| tokens/s/gpu | 3.152 | 11.313 | 2.805 | 0.870 | 2.223 | 2.259 | 1.599 | 0.737 | 2.062 | 0.737 | 1.994 | 2.806 | 1.010 | 3.014 | 11.153 | 0.709 | 3.562 | 10.751 | 0.870 | 11.705 | 11.130 | b300_sxm=3.59×, h100_sxm=0.89×, rtx4090=0.28×, rtx_pro_6000=0.71×, rtx5090=0.72×, rtx_pro_5000=0.51×, h20=0.23×, ascend_950pr=0.65×, h20_96gb=0.23×, ppu_m530=0.63×, h800_sxm=0.89×, mi308x=0.32×, ppu_m890l=0.96×, mi355x=3.54×, l20=0.22×, h200_sxm=1.13×, b200_sxm=3.41×, rtx4090_48gb=0.28×, gb300=3.71×, gb200=3.53×  (越高越好) |
| Σ sol_math(SDK 口径) | 287.730 ms | 41.867 ms | 201.832 ms | 603.975 ms | 238.950 ms | 284.755 ms | 435.008 ms | 1348.731 ms | 298.375 ms | 1348.731 ms | 486.379 ms | 201.731 ms | 983.311 ms | 311.770 ms | 47.450 ms | 835.197 ms | 201.832 ms | 53.070 ms | 603.975 ms | 37.069 ms | 47.763 ms | b300_sxm=0.15×, h100_sxm=0.70×, rtx4090=2.10×, rtx_pro_6000=0.83×, rtx5090=0.99×, rtx_pro_5000=1.51×, h20=4.69×, ascend_950pr=1.04×, h20_96gb=4.69×, ppu_m530=1.69×, h800_sxm=0.70×, mi308x=3.42×, ppu_m890l=1.08×, mi355x=0.16×, l20=2.90×, h200_sxm=0.70×, b200_sxm=0.18×, rtx4090_48gb=2.10×, gb300=0.13×, gb200=0.17×  (越低越好) |
| Σ sol_mem(SDK 口径) | 152.535 ms | 64.828 ms | 262.023 ms | 870.809 ms | 324.747 ms | 288.123 ms | 385.878 ms | 214.092 ms | 324.138 ms | 214.092 ms | 216.092 ms | 262.023 ms | 165.618 ms | 152.535 ms | 64.828 ms | 1015.944 ms | 182.870 ms | 64.828 ms | 870.809 ms | 64.828 ms | 64.828 ms | b300_sxm=0.43×, h100_sxm=1.72×, rtx4090=5.71×, rtx_pro_6000=2.13×, rtx5090=1.89×, rtx_pro_5000=2.53×, h20=1.40×, ascend_950pr=2.13×, h20_96gb=1.40×, ppu_m530=1.42×, h800_sxm=1.72×, mi308x=1.09×, ppu_m890l=1.00×, mi355x=0.43×, l20=6.66×, h200_sxm=1.20×, b200_sxm=0.43×, rtx4090_48gb=5.71×, gb300=0.43×, gb200=0.43×  (越低越好) |
| MFU | 90.70 % | 47.36 % | 56.62 % | 52.53 % | 53.12 % | 64.33 % | 69.58 % | 99.35 % | 61.53 % | 99.35 % | 96.97 % | 56.60 % | 99.31 % | 93.96 % | 52.92 % | 59.25 % | 71.88 % | 57.05 % | 52.53 % | 43.39 % | 53.16 % | b300_sxm=0.52×, h100_sxm=0.62×, rtx4090=0.58×, rtx_pro_6000=0.59×, rtx5090=0.71×, rtx_pro_5000=0.77×, h20=1.10×, ascend_950pr=0.68×, h20_96gb=1.10×, ppu_m530=1.07×, h800_sxm=0.62×, mi308x=1.09×, ppu_m890l=1.04×, mi355x=0.58×, l20=0.65×, h200_sxm=0.79×, b200_sxm=0.63×, rtx4090_48gb=0.58×, gb300=0.48×, gb200=0.59×  (越高越好) |
| MBU | 48.08 % | 73.34 % | 73.51 % | 75.74 % | 72.20 % | 65.09 % | 61.72 % | 15.77 % | 66.85 % | 15.77 % | 43.08 % | 73.52 % | 16.73 % | 45.97 % | 72.30 % | 72.07 % | 65.13 % | 69.69 % | 75.74 % | 75.88 % | 72.15 % | b300_sxm=1.53×, h100_sxm=1.53×, rtx4090=1.58×, rtx_pro_6000=1.50×, rtx5090=1.35×, rtx_pro_5000=1.28×, h20=0.33×, ascend_950pr=1.39×, h20_96gb=0.33×, ppu_m530=0.90×, h800_sxm=1.53×, mi308x=0.35×, ppu_m890l=0.96×, mi355x=1.50×, l20=1.50×, h200_sxm=1.35×, b200_sxm=1.45×, rtx4090_48gb=1.58×, gb300=1.58×, gb200=1.50×  (越高越好) |
| 显存合计 / 容量 | 406.7 / 144 GiB (❌ OOM) | 406.7 / 288 GiB (❌ OOM) | 715.0 / 80 GiB (❌ OOM) | 715.0 / 24 GiB (❌ OOM) | 406.7 / 96 GiB (❌ OOM) | 406.7 / 32 GiB (❌ OOM) | 406.7 / 72 GiB (❌ OOM) | 715.0 / 141 GiB (❌ OOM) | 406.7 / 128 GiB (❌ OOM) | 715.0 / 96 GiB (❌ OOM) | 406.7 / 64 GiB (❌ OOM) | 715.0 / 80 GiB (❌ OOM) | 715.0 / 192 GiB (❌ OOM) | 406.7 / 96 GiB (❌ OOM) | 406.7 / 288 GiB (❌ OOM) | 715.0 / 48 GiB (❌ OOM) | 715.0 / 141 GiB (❌ OOM) | 406.7 / 180 GiB (❌ OOM) | 715.0 / 48 GiB (❌ OOM) | 406.7 / 278 GiB (❌ OOM) | 406.7 / 185 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | ppu_m890p | b300_sxm | h100_sxm | rtx4090 | rtx_pro_6000 | rtx5090 | rtx_pro_5000 | h20 | ascend_950pr | h20_96gb | ppu_m530 | h800_sxm | mi308x | ppu_m890l | mi355x | l20 | h200_sxm | b200_sxm | rtx4090_48gb | gb300 | gb200 | 差值(vs ppu_m890p) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 132.315 ms | 56.234 ms | 238.738 ms | 793.426 ms | 281.698 ms | 249.929 ms | 334.726 ms | 636.627 ms | 281.170 ms | 636.627 ms | 191.896 ms | 238.738 ms | 464.142 ms | 132.315 ms | 56.234 ms | 925.663 ms | 166.619 ms | 56.234 ms | 793.426 ms | 56.234 ms | 56.234 ms | -76.081 ms | 0.43× |
| Attention | 157.651 ms | 25.278 ms | 93.661 ms | 280.273 ms | 130.851 ms | 156.069 ms | 238.344 ms | 625.881 ms | 163.563 ms | 625.881 ms | 266.498 ms | 93.613 ms | 456.307 ms | 170.823 ms | 25.999 ms | 387.575 ms | 93.661 ms | 29.078 ms | 280.273 ms | 22.543 ms | 26.170 ms | -132.374 ms | 0.16× |
| GEMM | 17.115 ms | 2.562 ms | 13.742 ms | 41.729 ms | 15.624 ms | 17.450 ms | 26.451 ms | 86.674 ms | 18.561 ms | 86.674 ms | 28.770 ms | 13.736 ms | 63.212 ms | 18.498 ms | 3.108 ms | 56.388 ms | 13.298 ms | 3.385 ms | 41.729 ms | 2.338 ms | 3.123 ms | -14.552 ms | 0.15× |
| Elementwise / Norm | 10.163 ms | 4.319 ms | 10.315 ms | 34.280 ms | 21.637 ms | 19.197 ms | 25.710 ms | 8.428 ms | 21.596 ms | 8.428 ms | 14.397 ms | 10.315 ms | 6.520 ms | 10.163 ms | 4.319 ms | 39.993 ms | 7.199 ms | 4.319 ms | 34.280 ms | 4.319 ms | 4.319 ms | -5.844 ms | 0.42× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`ppu_m890p` 单卡吞吐(tokens/s/gpu)= **3.2**,`b300_sxm` = **11.3**,后者高 **3.59×**。问:为什么 `ppu_m890p` 吞吐更低?

### 第一步:`ppu_m890p` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `ppu_m890p` 的 TTFT?

| 算子大类 | `ppu_m890p` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| Attention | 157.651  (49.7%) | 25.278  (28.6%) |
| MoE 计算 | 132.315  (41.7%) | 56.234  (63.6%) |
| GEMM | 17.115  (5.4%) | 2.562  (2.9%) |
| Elementwise / Norm | 10.163  (3.2%) | 4.319  (4.9%) |

### 第三步:根因 —— 哪个硬件轴让 `ppu_m890p` 受限?

- **Attention**(`ppu_m890p` 耗 **157.65 ms**,占 50%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `ppu_m890p` 此轴 = 8.300e+14,`b300_sxm` = 4.500e+15(差 **5.42×**)。  若 `ppu_m890p` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 29.08 ms(省 128.57 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`ppu_m890p` 耗 **132.32 ms**,占 42%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `ppu_m890p` 此轴 = 3.400e+12,`b300_sxm` = 8.000e+12(差 **2.35×**)。  若 `ppu_m890p` 拥有 `b300_sxm` 的 mem_bw,这段延时会降到 ≈ 56.23 ms(省 76.08 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`ppu_m890p` 耗 **17.11 ms**,占 5%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `ppu_m890p` 此轴 = 3.400e+12,`b300_sxm` = 8.000e+12(差 **2.35×**)。  若 `ppu_m890p` 拥有 `b300_sxm` 的 mem_bw,这段延时会降到 ≈ 7.27 ms(省 9.84 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 144 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 415 TFLOPS |
| FP8 TFLOPS | 830 TFLOPS |
| FP4 TFLOPS | 1660 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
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
| TTFT(单请求 prefill) | 317.244 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 287.730 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 152.535 ms |
| MFU(Σ sol_math / 每步实测) | 90.70% |
| MBU(Σ sol_mem / 每步实测)  | 48.08% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 144.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 157.651 | 49.7% | 1 |
| MoE 计算 | 132.315 | 41.7% | 1 |
| GEMM | 17.115 | 5.4% | 4 |
| Elementwise / Norm | 10.163 | 3.2% | 4 |
| **合计** | **317.244** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,660,000,000,000,000` |
| `indexer_fp8_tc_flops` | `830,000,000,000,000` |
| `attn_tc_flops` | `830,000,000,000,000` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |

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
| TTFT(单请求 prefill) | 88.394 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 11.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 41.867 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 64.828 ms |
| MFU(Σ sol_math / 每步实测) | 47.36% |
| MBU(Σ sol_mem / 每步实测)  | 73.34% |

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
| MoE 计算 | 56.234 | 63.6% | 1 |
| Attention | 25.278 | 28.6% | 1 |
| Elementwise / Norm | 4.319 | 4.9% | 4 |
| GEMM | 2.562 | 2.9% | 4 |
| **合计** | **88.394** | 100.0% | 10 |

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

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 356.456 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 201.832 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 262.023 ms |
| MFU(Σ sol_math / 每步实测) | 56.62% |
| MBU(Σ sol_mem / 每步实测)  | 73.51% |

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
| MoE 计算 | 238.738 | 67.0% | 1 |
| Attention | 93.661 | 26.3% | 1 |
| GEMM | 13.742 | 3.9% | 4 |
| Elementwise / Norm | 10.315 | 2.9% | 4 |
| **合计** | **356.456** | 100.0% | 10 |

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


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1149.708 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 603.975 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 870.809 ms |
| MFU(Σ sol_math / 每步实测) | 52.53% |
| MBU(Σ sol_mem / 每步实测)  | 75.74% |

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
| MoE 计算 | 793.426 | 69.0% | 1 |
| Attention | 280.273 | 24.4% | 1 |
| GEMM | 41.729 | 3.6% | 4 |
| Elementwise / Norm | 34.280 | 3.0% | 4 |
| **合计** | **1149.708** | 100.0% | 10 |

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


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 449.810 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 238.950 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 324.747 ms |
| MFU(Σ sol_math / 每步实测) | 53.12% |
| MBU(Σ sol_mem / 每步实测)  | 72.20% |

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
| MoE 计算 | 281.698 | 62.6% | 1 |
| Attention | 130.851 | 29.1% | 1 |
| Elementwise / Norm | 21.637 | 4.8% | 4 |
| GEMM | 15.624 | 3.5% | 4 |
| **合计** | **449.810** | 100.0% | 10 |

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


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 442.645 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 284.755 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 288.123 ms |
| MFU(Σ sol_math / 每步实测) | 64.33% |
| MBU(Σ sol_mem / 每步实测)  | 65.09% |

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
| MoE 计算 | 249.929 | 56.5% | 1 |
| Attention | 156.069 | 35.3% | 1 |
| Elementwise / Norm | 19.197 | 4.3% | 4 |
| GEMM | 17.450 | 3.9% | 4 |
| **合计** | **442.645** | 100.0% | 10 |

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


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 625.231 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 435.008 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 385.878 ms |
| MFU(Σ sol_math / 每步实测) | 69.58% |
| MBU(Σ sol_mem / 每步实测)  | 61.72% |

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
| MoE 计算 | 334.726 | 53.5% | 1 |
| Attention | 238.344 | 38.1% | 1 |
| GEMM | 26.451 | 4.2% | 4 |
| Elementwise / Norm | 25.710 | 4.1% | 4 |
| **合计** | **625.231** | 100.0% | 10 |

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


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1357.610 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1348.731 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 214.092 ms |
| MFU(Σ sol_math / 每步实测) | 99.35% |
| MBU(Σ sol_mem / 每步实测)  | 15.77% |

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
| MoE 计算 | 636.627 | 46.9% | 1 |
| Attention | 625.881 | 46.1% | 1 |
| GEMM | 86.674 | 6.4% | 4 |
| Elementwise / Norm | 8.428 | 0.6% | 4 |
| **合计** | **1357.610** | 100.0% | 10 |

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


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 484.891 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 298.375 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 324.138 ms |
| MFU(Σ sol_math / 每步实测) | 61.53% |
| MBU(Σ sol_mem / 每步实测)  | 66.85% |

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
| MoE 计算 | 281.170 | 58.0% | 1 |
| Attention | 163.563 | 33.7% | 1 |
| Elementwise / Norm | 21.596 | 4.5% | 4 |
| GEMM | 18.561 | 3.8% | 4 |
| **合计** | **484.891** | 100.0% | 10 |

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


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1357.610 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1348.731 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 214.092 ms |
| MFU(Σ sol_math / 每步实测) | 99.35% |
| MBU(Σ sol_mem / 每步实测)  | 15.77% |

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
| MoE 计算 | 636.627 | 46.9% | 1 |
| Attention | 625.881 | 46.1% | 1 |
| GEMM | 86.674 | 6.4% | 4 |
| Elementwise / Norm | 8.428 | 0.6% | 4 |
| **合计** | **1357.610** | 100.0% | 10 |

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


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 64 GiB |
| HBM 带宽 | 2.4 TB/s |
| BF16/FP16 TFLOPS | 246 TFLOPS |
| FP8 TFLOPS | 491 TFLOPS |
| FP4 TFLOPS | 982 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 400 GB/s |
| 节点间单 GPU 带宽 | 400 GB/s |
| 互联拓扑 | icn_switch |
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
| TTFT(单请求 prefill) | 501.561 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 486.379 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 216.092 ms |
| MFU(Σ sol_math / 每步实测) | 96.97% |
| MBU(Σ sol_mem / 每步实测)  | 43.08% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 64.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 266.498 | 53.1% | 1 |
| MoE 计算 | 191.896 | 38.3% | 1 |
| GEMM | 28.770 | 5.7% | 4 |
| Elementwise / Norm | 14.397 | 2.9% | 4 |
| **合计** | **501.561** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `982,000,000,000,000` |
| `indexer_fp8_tc_flops` | `491,000,000,000,000` |
| `attn_tc_flops` | `491,000,000,000,000` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 356.402 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 201.731 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 262.023 ms |
| MFU(Σ sol_math / 每步实测) | 56.60% |
| MBU(Σ sol_mem / 每步实测)  | 73.52% |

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
| MoE 计算 | 238.738 | 67.0% | 1 |
| Attention | 93.613 | 26.3% | 1 |
| GEMM | 13.736 | 3.9% | 4 |
| Elementwise / Norm | 10.315 | 2.9% | 4 |
| **合计** | **356.402** | 100.0% | 10 |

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


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 990.181 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 983.311 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 165.618 ms |
| MFU(Σ sol_math / 每步实测) | 99.31% |
| MBU(Σ sol_mem / 每步实测)  | 16.73% |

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
| MoE 计算 | 464.142 | 46.9% | 1 |
| Attention | 456.307 | 46.1% | 1 |
| GEMM | 63.212 | 6.4% | 4 |
| Elementwise / Norm | 6.520 | 0.7% | 4 |
| **合计** | **990.181** | 100.0% | 10 |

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


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 383 TFLOPS |
| FP8 TFLOPS | 766 TFLOPS |
| FP4 TFLOPS | 1532 TFLOPS |
| TDP | 850 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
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
| TTFT(单请求 prefill) | 331.800 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 311.770 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 152.535 ms |
| MFU(Σ sol_math / 每步实测) | 93.96% |
| MBU(Σ sol_mem / 每步实测)  | 45.97% |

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
| Attention | 170.823 | 51.5% | 1 |
| MoE 计算 | 132.315 | 39.9% | 1 |
| GEMM | 18.498 | 5.6% | 4 |
| Elementwise / Norm | 10.163 | 3.1% | 4 |
| **合计** | **331.800** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,532,000,000,000,000` |
| `indexer_fp8_tc_flops` | `766,000,000,000,000` |
| `attn_tc_flops` | `766,000,000,000,000` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |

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
| TTFT(单请求 prefill) | 89.660 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 11.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 47.450 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 64.828 ms |
| MFU(Σ sol_math / 每步实测) | 52.92% |
| MBU(Σ sol_mem / 每步实测)  | 72.30% |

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
| MoE 计算 | 56.234 | 62.7% | 1 |
| Attention | 25.999 | 29.0% | 1 |
| Elementwise / Norm | 4.319 | 4.8% | 4 |
| GEMM | 3.108 | 3.5% | 4 |
| **合计** | **89.660** | 100.0% | 10 |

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


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1409.619 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 835.197 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1015.944 ms |
| MFU(Σ sol_math / 每步实测) | 59.25% |
| MBU(Σ sol_mem / 每步实测)  | 72.07% |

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
| MoE 计算 | 925.663 | 65.7% | 1 |
| Attention | 387.575 | 27.5% | 1 |
| GEMM | 56.388 | 4.0% | 4 |
| Elementwise / Norm | 39.993 | 2.8% | 4 |
| **合计** | **1409.619** | 100.0% | 10 |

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


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 280.776 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 201.832 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 182.870 ms |
| MFU(Σ sol_math / 每步实测) | 71.88% |
| MBU(Σ sol_mem / 每步实测)  | 65.13% |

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
| MoE 计算 | 166.619 | 59.3% | 1 |
| Attention | 93.661 | 33.4% | 1 |
| GEMM | 13.298 | 4.7% | 4 |
| Elementwise / Norm | 7.199 | 2.6% | 4 |
| **合计** | **280.776** | 100.0% | 10 |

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

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 93.016 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 10.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 53.070 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 64.828 ms |
| MFU(Σ sol_math / 每步实测) | 57.05% |
| MBU(Σ sol_mem / 每步实测)  | 69.69% |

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
| MoE 计算 | 56.234 | 60.5% | 1 |
| Attention | 29.078 | 31.3% | 1 |
| Elementwise / Norm | 4.319 | 4.6% | 4 |
| GEMM | 3.385 | 3.6% | 4 |
| **合计** | **93.016** | 100.0% | 10 |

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


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1149.708 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 603.975 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 870.809 ms |
| MFU(Σ sol_math / 每步实测) | 52.53% |
| MBU(Σ sol_mem / 每步实测)  | 75.74% |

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
| MoE 计算 | 793.426 | 69.0% | 1 |
| Attention | 280.273 | 24.4% | 1 |
| GEMM | 41.729 | 3.6% | 4 |
| Elementwise / Norm | 34.280 | 3.0% | 4 |
| **合计** | **1149.708** | 100.0% | 10 |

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


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 85.434 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 11.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 37.069 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 64.828 ms |
| MFU(Σ sol_math / 每步实测) | 43.39% |
| MBU(Σ sol_mem / 每步实测)  | 75.88% |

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
| MoE 计算 | 56.234 | 65.8% | 1 |
| Attention | 22.543 | 26.4% | 1 |
| Elementwise / Norm | 4.319 | 5.1% | 4 |
| GEMM | 2.338 | 2.7% | 4 |
| **合计** | **85.434** | 100.0% | 10 |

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


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 89.847 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 11.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 47.763 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 64.828 ms |
| MFU(Σ sol_math / 每步实测) | 53.16% |
| MBU(Σ sol_mem / 每步实测)  | 72.15% |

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
| MoE 计算 | 56.234 | 62.6% | 1 |
| Attention | 26.170 | 29.1% | 1 |
| Elementwise / Norm | 4.319 | 4.8% | 4 |
| GEMM | 3.123 | 3.5% | 4 |
| **合计** | **89.847** | 100.0% | 10 |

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

# 系统对比总览

## 硬件规格对比

| 指标 | b200_sxm | h20_96gb | b300_sxm | l20 | h20 | h100_sxm | h800_sxm | gb300 | rtx_pro_6000 | rtx_pro_5000 | mi355x | ppu_m890p | h200_sxm | ascend_950pr | gb200 | mi308x | rtx4090 | rtx5090 | ppu_m890l | rtx4090_48gb | ppu_m530 | 对比(vs b200_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 180 GiB | 96 GiB | 288 GiB | 48 GiB | 141 GiB | 80 GiB | 80 GiB | 278 GiB | 96 GiB | 72 GiB | 288 GiB | 144 GiB | 141 GiB | 128 GiB | 185 GiB | 192 GiB | 24 GiB | 32 GiB | 96 GiB | 48 GiB | 64 GiB | h20_96gb=0.53×, b300_sxm=1.60×, l20=0.27×, h20=0.78×, h100_sxm=0.44×, h800_sxm=0.44×, gb300=1.54×, rtx_pro_6000=0.53×, rtx_pro_5000=0.40×, mi355x=1.60×, ppu_m890p=0.80×, h200_sxm=0.78×, ascend_950pr=0.71×, gb200=1.03×, mi308x=1.07×, rtx4090=0.13×, rtx5090=0.18×, ppu_m890l=0.53×, rtx4090_48gb=0.27×, ppu_m530=0.36× |
| HBM 带宽 | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 0.9 TB/s | 4.1 TB/s | 3.4 TB/s | 3.4 TB/s | 8.0 TB/s | 1.6 TB/s | 1.3 TB/s | 8.0 TB/s | 3.4 TB/s | 4.8 TB/s | 1.6 TB/s | 8.0 TB/s | 5.3 TB/s | 1.0 TB/s | 1.8 TB/s | 3.4 TB/s | 1.0 TB/s | 2.4 TB/s | h20_96gb=0.51×, b300_sxm=1.00×, l20=0.11×, h20=0.51×, h100_sxm=0.42×, h800_sxm=0.42×, gb300=1.00×, rtx_pro_6000=0.20×, rtx_pro_5000=0.17×, mi355x=1.00×, ppu_m890p=0.42×, h200_sxm=0.60×, ascend_950pr=0.20×, gb200=1.00×, mi308x=0.66×, rtx4090=0.13×, rtx5090=0.23×, ppu_m890l=0.42×, rtx4090_48gb=0.13×, ppu_m530=0.30× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 239 TFLOPS | 148 TFLOPS | 989 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 468 TFLOPS | 274 TFLOPS | 2517 TFLOPS | 415 TFLOPS | 989 TFLOPS | 425 TFLOPS | 2500 TFLOPS | 203 TFLOPS | 330 TFLOPS | 419 TFLOPS | 383 TFLOPS | 330 TFLOPS | 246 TFLOPS | h20_96gb=0.07×, b300_sxm=1.00×, l20=0.11×, h20=0.07×, h100_sxm=0.44×, h800_sxm=0.44×, gb300=1.11×, rtx_pro_6000=0.21×, rtx_pro_5000=0.12×, mi355x=1.12×, ppu_m890p=0.18×, h200_sxm=0.44×, ascend_950pr=0.19×, gb200=1.11×, mi308x=0.09×, rtx4090=0.15×, rtx5090=0.19×, ppu_m890l=0.17×, rtx4090_48gb=0.15×, ppu_m530=0.11× |
| FP8 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 478 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 1979 TFLOPS | 5000 TFLOPS | 1000 TFLOPS | 549 TFLOPS | 5033 TFLOPS | 830 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 5000 TFLOPS | 406 TFLOPS | 661 TFLOPS | 838 TFLOPS | 766 TFLOPS | 661 TFLOPS | 491 TFLOPS | h20_96gb=0.07×, b300_sxm=1.00×, l20=0.11×, h20=0.07×, h100_sxm=0.44×, h800_sxm=0.44×, gb300=1.11×, rtx_pro_6000=0.22×, rtx_pro_5000=0.12×, mi355x=1.12×, ppu_m890p=0.18×, h200_sxm=0.44×, ascend_950pr=0.18×, gb200=1.11×, mi308x=0.09×, rtx4090=0.15×, rtx5090=0.19×, ppu_m890l=0.17×, rtx4090_48gb=0.15×, ppu_m530=0.11× |
| FP4 TFLOPS | 9000 TFLOPS | — | 13125 TFLOPS | — | — | — | — | 15000 TFLOPS | 2000 TFLOPS | 1098 TFLOPS | 10066 TFLOPS | 1660 TFLOPS | — | 1600 TFLOPS | 10000 TFLOPS | — | — | 1678 TFLOPS | 1532 TFLOPS | — | 982 TFLOPS | h20_96gb=—, b300_sxm=1.46×, l20=—, h20=—, h100_sxm=—, h800_sxm=—, gb300=1.67×, rtx_pro_6000=0.22×, rtx_pro_5000=0.12×, mi355x=1.12×, ppu_m890p=0.18×, h200_sxm=—, ascend_950pr=0.18×, gb200=1.11×, mi308x=—, rtx4090=—, rtx5090=0.19×, ppu_m890l=0.17×, rtx4090_48gb=—, ppu_m530=0.11× |
| TDP | 1000 W | 500 W | 1400 W | 275 W | 400 W | 700 W | 700 W | 1400 W | 600 W | 250 W | 750 W | 1000 W | 700 W | 600 W | 1200 W | 650 W | 450 W | 575 W | 850 W | 450 W | 450 W | h20_96gb=0.50×, b300_sxm=1.40×, l20=0.28×, h20=0.40×, h100_sxm=0.70×, h800_sxm=0.70×, gb300=1.40×, rtx_pro_6000=0.60×, rtx_pro_5000=0.25×, mi355x=0.75×, ppu_m890p=1.00×, h200_sxm=0.70×, ascend_950pr=0.60×, gb200=1.20×, mi308x=0.65×, rtx4090=0.45×, rtx5090=0.57×, ppu_m890l=0.85×, rtx4090_48gb=0.45×, ppu_m530=0.45× |
| SM 架构版本 | 100 | 90 | 103 | 89 | 90 | 90 | 90 | 103 | 100 | 100 | 0 | 0 | 90 | 0 | 100 | 0 | 89 | 100 | 0 | 89 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 64 | 8 | 4 | 4 | 8 | 8 | 8 | 64 | 8 | 64 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 450 GB/s | 900 GB/s | 25 GB/s | 450 GB/s | 450 GB/s | 200 GB/s | 900 GB/s | 48 GB/s | 48 GB/s | 538 GB/s | 800 GB/s | 450 GB/s | 150 GB/s | 900 GB/s | 448 GB/s | 28 GB/s | 48 GB/s | 800 GB/s | 28 GB/s | 400 GB/s | h20_96gb=0.50×, b300_sxm=1.00×, l20=0.03×, h20=0.50×, h100_sxm=0.50×, h800_sxm=0.22×, gb300=1.00×, rtx_pro_6000=0.05×, rtx_pro_5000=0.05×, mi355x=0.60×, ppu_m890p=0.89×, h200_sxm=0.50×, ascend_950pr=0.17×, gb200=1.00×, mi308x=0.50×, rtx4090=0.03×, rtx5090=0.05×, ppu_m890l=0.89×, rtx4090_48gb=0.03×, ppu_m530=0.44× |
| 节点间单 GPU 带宽 | 100 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 400 GB/s | h20_96gb=0.50×, b300_sxm=1.00×, l20=0.50×, h20=0.50×, h100_sxm=0.50×, h800_sxm=0.50×, gb300=9.00×, rtx_pro_6000=0.50×, rtx_pro_5000=0.50×, mi355x=0.50×, ppu_m890p=8.00×, h200_sxm=0.50×, ascend_950pr=0.50×, gb200=9.00×, mi308x=0.50×, rtx4090=0.50×, rtx5090=0.50×, ppu_m890l=8.00×, rtx4090_48gb=0.50×, ppu_m530=4.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | pcie | nvswitch | nvswitch | nvswitch | nvswitch | pcie | pcie | fullmesh | icn_switch | nvswitch | fullmesh | nvswitch | fullmesh | pcie | pcie | icn_switch | pcie | icn_switch | — |
| PCIe 带宽 | 128 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 128 GB/s | h20_96gb=0.50×, b300_sxm=1.00×, l20=0.25×, h20=0.50×, h100_sxm=0.50×, h800_sxm=0.50×, gb300=0.50×, rtx_pro_6000=0.50×, rtx_pro_5000=0.50×, mi355x=0.50×, ppu_m890p=1.00×, h200_sxm=0.50×, ascend_950pr=0.50×, gb200=0.50×, mi308x=0.50×, rtx4090=0.25×, rtx5090=0.50×, ppu_m890l=1.00×, rtx4090_48gb=0.25×, ppu_m530=1.00× |

## 端到端对比

| 指标 | b200_sxm | h20_96gb | b300_sxm | l20 | h20 | h100_sxm | h800_sxm | gb300 | rtx_pro_6000 | rtx_pro_5000 | mi355x | ppu_m890p | h200_sxm | ascend_950pr | gb200 | mi308x | rtx4090 | rtx5090 | ppu_m890l | rtx4090_48gb | ppu_m530 | 对比(vs b200_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| TTFT | 622.527 ms | 13330.295 ms | 532.902 ms | 8539.260 ms | 13330.295 ms | 2069.424 ms | 2068.425 ms | 478.605 ms | 2821.146 ms | 5020.269 ms | 560.712 ms | 3265.483 ms | 2042.654 ms | 3477.457 ms | 564.156 ms | 9721.661 ms | 6223.298 ms | 3306.032 ms | 3531.477 ms | 6223.298 ms | 5497.587 ms | h20_96gb=21.41×, b300_sxm=0.86×, l20=13.72×, h20=21.41×, h100_sxm=3.32×, h800_sxm=3.32×, gb300=0.77×, rtx_pro_6000=4.53×, rtx_pro_5000=8.06×, mi355x=0.90×, ppu_m890p=5.25×, h200_sxm=3.28×, ascend_950pr=5.59×, gb200=0.91×, mi308x=15.62×, rtx4090=10.00×, rtx5090=5.31×, ppu_m890l=5.67×, rtx4090_48gb=10.00×, ppu_m530=8.83×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20_96gb=—, b300_sxm=—, l20=—, h20=—, h100_sxm=—, h800_sxm=—, gb300=—, rtx_pro_6000=—, rtx_pro_5000=—, mi355x=—, ppu_m890p=—, h200_sxm=—, ascend_950pr=—, gb200=—, mi308x=—, rtx4090=—, rtx5090=—, ppu_m890l=—, rtx4090_48gb=—, ppu_m530=—  (越低越好) |
| tokens/s/gpu | 1.606 | 0.075 | 1.877 | 0.117 | 0.075 | 0.483 | 0.483 | 2.089 | 0.354 | 0.199 | 1.783 | 0.306 | 0.490 | 0.288 | 1.773 | 0.103 | 0.161 | 0.302 | 0.283 | 0.161 | 0.182 | h20_96gb=0.05×, b300_sxm=1.17×, l20=0.07×, h20=0.05×, h100_sxm=0.30×, h800_sxm=0.30×, gb300=1.30×, rtx_pro_6000=0.22×, rtx_pro_5000=0.12×, mi355x=1.11×, ppu_m890p=0.19×, h200_sxm=0.31×, ascend_950pr=0.18×, gb200=1.10×, mi308x=0.06×, rtx4090=0.10×, rtx5090=0.19×, ppu_m890l=0.18×, rtx4090_48gb=0.10×, ppu_m530=0.11×  (越高越好) |
| Σ sol_math(SDK 口径) | 587.202 ms | 13262.421 ms | 497.577 ms | 8212.713 ms | 13262.421 ms | 1984.670 ms | 1983.671 ms | 442.930 ms | 2643.482 ms | 4813.182 ms | 525.016 ms | 3183.625 ms | 1984.670 ms | 3301.856 ms | 528.482 ms | 9669.154 ms | 5939.033 ms | 3151.407 ms | 3449.619 ms | 5939.033 ms | 5381.622 ms | h20_96gb=22.59×, b300_sxm=0.85×, l20=13.99×, h20=22.59×, h100_sxm=3.38×, h800_sxm=3.38×, gb300=0.75×, rtx_pro_6000=4.50×, rtx_pro_5000=8.20×, mi355x=0.89×, ppu_m890p=5.42×, h200_sxm=3.38×, ascend_950pr=5.62×, gb200=0.90×, mi308x=16.47×, rtx4090=10.11×, rtx5090=5.37×, ppu_m890l=5.87×, rtx4090_48gb=10.11×, ppu_m530=9.16×  (越低越好) |
| Σ sol_mem(SDK 口径) | 133.012 ms | 385.795 ms | 133.012 ms | 1830.742 ms | 385.795 ms | 472.167 ms | 472.167 ms | 133.012 ms | 666.312 ms | 791.741 ms | 133.012 ms | 312.971 ms | 329.533 ms | 665.062 ms | 133.012 ms | 298.445 ms | 1569.207 ms | 591.167 ms | 312.971 ms | 1569.207 ms | 443.375 ms | h20_96gb=2.90×, b300_sxm=1.00×, l20=13.76×, h20=2.90×, h100_sxm=3.55×, h800_sxm=3.55×, gb300=1.00×, rtx_pro_6000=5.01×, rtx_pro_5000=5.95×, mi355x=1.00×, ppu_m890p=2.35×, h200_sxm=2.48×, ascend_950pr=5.00×, gb200=1.00×, mi308x=2.24×, rtx4090=11.80×, rtx5090=4.44×, ppu_m890l=2.35×, rtx4090_48gb=11.80×, ppu_m530=3.33×  (越低越好) |
| MFU | 94.33 % | 99.49 % | 93.37 % | 96.18 % | 99.49 % | 95.90 % | 95.90 % | 92.55 % | 93.70 % | 95.87 % | 93.63 % | 97.49 % | 97.16 % | 94.95 % | 93.68 % | 99.46 % | 95.43 % | 95.32 % | 97.68 % | 95.43 % | 97.89 % | h20_96gb=1.05×, b300_sxm=0.99×, l20=1.02×, h20=1.05×, h100_sxm=1.02×, h800_sxm=1.02×, gb300=0.98×, rtx_pro_6000=0.99×, rtx_pro_5000=1.02×, mi355x=0.99×, ppu_m890p=1.03×, h200_sxm=1.03×, ascend_950pr=1.01×, gb200=0.99×, mi308x=1.05×, rtx4090=1.01×, rtx5090=1.01×, ppu_m890l=1.04×, rtx4090_48gb=1.01×, ppu_m530=1.04×  (越高越好) |
| MBU | 21.37 % | 2.89 % | 24.96 % | 21.44 % | 2.89 % | 22.82 % | 22.83 % | 27.79 % | 23.62 % | 15.77 % | 23.72 % | 9.58 % | 16.13 % | 19.12 % | 23.58 % | 3.07 % | 25.22 % | 17.88 % | 8.86 % | 25.22 % | 8.06 % | h20_96gb=0.14×, b300_sxm=1.17×, l20=1.00×, h20=0.14×, h100_sxm=1.07×, h800_sxm=1.07×, gb300=1.30×, rtx_pro_6000=1.11×, rtx_pro_5000=0.74×, mi355x=1.11×, ppu_m890p=0.45×, h200_sxm=0.76×, ascend_950pr=0.90×, gb200=1.10×, mi308x=0.14×, rtx4090=1.18×, rtx5090=0.84×, ppu_m890l=0.41×, rtx4090_48gb=1.18×, ppu_m530=0.38×  (越高越好) |
| 显存合计 / 容量 | 423.0 / 180 GiB (❌ OOM) | 731.4 / 96 GiB (❌ OOM) | 423.0 / 288 GiB (❌ OOM) | 731.4 / 48 GiB (❌ OOM) | 731.4 / 141 GiB (❌ OOM) | 731.4 / 80 GiB (❌ OOM) | 731.4 / 80 GiB (❌ OOM) | 423.0 / 278 GiB (❌ OOM) | 423.0 / 96 GiB (❌ OOM) | 423.0 / 72 GiB (❌ OOM) | 423.0 / 288 GiB (❌ OOM) | 423.0 / 144 GiB (❌ OOM) | 731.4 / 141 GiB (❌ OOM) | 423.0 / 128 GiB (❌ OOM) | 423.0 / 185 GiB (❌ OOM) | 731.4 / 192 GiB (❌ OOM) | 731.4 / 24 GiB (❌ OOM) | 423.0 / 32 GiB (❌ OOM) | 423.0 / 96 GiB (❌ OOM) | 731.4 / 48 GiB (❌ OOM) | 423.0 / 64 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | b200_sxm | h20_96gb | b300_sxm | l20 | h20 | h100_sxm | h800_sxm | gb300 | rtx_pro_6000 | rtx_pro_5000 | mi355x | ppu_m890p | h200_sxm | ascend_950pr | gb200 | mi308x | rtx4090 | rtx5090 | ppu_m890l | rtx4090_48gb | ppu_m530 | 差值(vs b200_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 395.270 ms | 7479.710 ms | 364.869 ms | 4631.787 ms | 7479.710 ms | 1119.310 ms | 1118.744 ms | 326.724 ms | 1778.714 ms | 3239.915 ms | 353.410 ms | 2143.028 ms | 1119.310 ms | 2223.392 ms | 355.743 ms | 5453.188 ms | 3349.462 ms | 2121.951 ms | 2322.080 ms | 3349.462 ms | 3622.635 ms | +7084.441 ms | 18.92× |
| MoE 计算 | 167.504 ms | 5093.019 ms | 114.860 ms | 3153.836 ms | 5093.019 ms | 762.150 ms | 761.765 ms | 100.502 ms | 753.767 ms | 1372.981 ms | 149.765 ms | 908.153 ms | 762.150 ms | 942.208 ms | 150.753 ms | 3713.137 ms | 2280.686 ms | 898.411 ms | 984.030 ms | 2280.686 ms | 1535.167 ms | +4925.515 ms | 30.41× |
| GEMM | 25.200 ms | 690.144 ms | 18.620 ms | 433.694 ms | 690.144 ms | 105.447 ms | 105.399 ms | 16.825 ms | 115.572 ms | 201.695 ms | 22.983 ms | 132.999 ms | 103.604 ms | 139.087 ms | 23.106 ms | 503.180 ms | 318.913 ms | 132.098 ms | 144.064 ms | 318.913 ms | 224.607 ms | +664.944 ms | 27.39× |
| Elementwise / Norm | 34.554 ms | 67.422 ms | 34.554 ms | 319.943 ms | 67.422 ms | 82.517 ms | 82.517 ms | 34.554 ms | 173.094 ms | 205.678 ms | 34.554 ms | 81.303 ms | 57.590 ms | 172.769 ms | 34.554 ms | 52.157 ms | 274.237 ms | 153.573 ms | 81.303 ms | 274.237 ms | 115.180 ms | +32.868 ms | 1.95× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **0.1**,`b200_sxm` = **1.6**,后者高 **21.41×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TTFT?

| 算子大类 | `h20_96gb` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| Attention | 7479.710  (56.1%) | 395.270  (63.5%) |
| MoE 计算 | 5093.019  (38.2%) | 167.504  (26.9%) |
| GEMM | 690.144  (5.2%) | 25.200  (4.0%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **7479.71 ms**,占 56%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 4.500e+15,`b200_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20_96gb` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 113711.81 ms(省 -106232.10 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20_96gb` 耗 **5093.02 ms**,占 38%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 4.500e+15,`b200_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20_96gb` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 77427.65 ms(省 -72334.63 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20_96gb` 耗 **690.14 ms**,占 5%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 4.500e+15,`b200_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20_96gb` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 10492.05 ms(省 -9801.91 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 622.527 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 587.202 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 133.012 ms |
| MFU(Σ sol_math / 每步实测) | 94.33% |
| MBU(Σ sol_mem / 每步实测)  | 21.37% |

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
| Attention | 395.270 | 63.5% | 1 |
| MoE 计算 | 167.504 | 26.9% | 1 |
| Elementwise / Norm | 34.554 | 5.6% | 4 |
| GEMM | 25.200 | 4.0% | 4 |
| **合计** | **622.527** | 100.0% | 10 |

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

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 13330.295 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 13262.421 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 385.795 ms |
| MFU(Σ sol_math / 每步实测) | 99.49% |
| MBU(Σ sol_mem / 每步实测)  | 2.89% |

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
| Attention | 7479.710 | 56.1% | 1 |
| MoE 计算 | 5093.019 | 38.2% | 1 |
| GEMM | 690.144 | 5.2% | 4 |
| Elementwise / Norm | 67.422 | 0.5% | 4 |
| **合计** | **13330.295** | 100.0% | 10 |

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


# 系统 `ppu_zw810` 详细拆解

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
| TTFT(单请求 prefill) | 532.902 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 497.577 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 133.012 ms |
| MFU(Σ sol_math / 每步实测) | 93.37% |
| MBU(Σ sol_mem / 每步实测)  | 24.96% |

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
| Attention | 364.869 | 68.5% | 1 |
| MoE 计算 | 114.860 | 21.6% | 1 |
| Elementwise / Norm | 34.554 | 6.5% | 4 |
| GEMM | 18.620 | 3.5% | 4 |
| **合计** | **532.902** | 100.0% | 10 |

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


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 8539.260 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8212.713 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1830.742 ms |
| MFU(Σ sol_math / 每步实测) | 96.18% |
| MBU(Σ sol_mem / 每步实测)  | 21.44% |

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
| Attention | 4631.787 | 54.2% | 1 |
| MoE 计算 | 3153.836 | 36.9% | 1 |
| GEMM | 433.694 | 5.1% | 4 |
| Elementwise / Norm | 319.943 | 3.7% | 4 |
| **合计** | **8539.260** | 100.0% | 10 |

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


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 13330.295 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 13262.421 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 385.795 ms |
| MFU(Σ sol_math / 每步实测) | 99.49% |
| MBU(Σ sol_mem / 每步实测)  | 2.89% |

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
| Attention | 7479.710 | 56.1% | 1 |
| MoE 计算 | 5093.019 | 38.2% | 1 |
| GEMM | 690.144 | 5.2% | 4 |
| Elementwise / Norm | 67.422 | 0.5% | 4 |
| **合计** | **13330.295** | 100.0% | 10 |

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

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 2069.424 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1984.670 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 472.167 ms |
| MFU(Σ sol_math / 每步实测) | 95.90% |
| MBU(Σ sol_mem / 每步实测)  | 22.82% |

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
| Attention | 1119.310 | 54.1% | 1 |
| MoE 计算 | 762.150 | 36.8% | 1 |
| GEMM | 105.447 | 5.1% | 4 |
| Elementwise / Norm | 82.517 | 4.0% | 4 |
| **合计** | **2069.424** | 100.0% | 10 |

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


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 2068.425 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1983.671 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 472.167 ms |
| MFU(Σ sol_math / 每步实测) | 95.90% |
| MBU(Σ sol_mem / 每步实测)  | 22.83% |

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
| Attention | 1118.744 | 54.1% | 1 |
| MoE 计算 | 761.765 | 36.8% | 1 |
| GEMM | 105.399 | 5.1% | 4 |
| Elementwise / Norm | 82.517 | 4.0% | 4 |
| **合计** | **2068.425** | 100.0% | 10 |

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


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 478.605 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 442.930 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 133.012 ms |
| MFU(Σ sol_math / 每步实测) | 92.55% |
| MBU(Σ sol_mem / 每步实测)  | 27.79% |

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
| Attention | 326.724 | 68.3% | 1 |
| MoE 计算 | 100.502 | 21.0% | 1 |
| Elementwise / Norm | 34.554 | 7.2% | 4 |
| GEMM | 16.825 | 3.5% | 4 |
| **合计** | **478.605** | 100.0% | 10 |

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


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 2821.146 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2643.482 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 666.312 ms |
| MFU(Σ sol_math / 每步实测) | 93.70% |
| MBU(Σ sol_mem / 每步实测)  | 23.62% |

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
| Attention | 1778.714 | 63.0% | 1 |
| MoE 计算 | 753.767 | 26.7% | 1 |
| Elementwise / Norm | 173.094 | 6.1% | 4 |
| GEMM | 115.572 | 4.1% | 4 |
| **合计** | **2821.146** | 100.0% | 10 |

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


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 5020.269 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4813.182 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 791.741 ms |
| MFU(Σ sol_math / 每步实测) | 95.87% |
| MBU(Σ sol_mem / 每步实测)  | 15.77% |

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
| Attention | 3239.915 | 64.5% | 1 |
| MoE 计算 | 1372.981 | 27.3% | 1 |
| Elementwise / Norm | 205.678 | 4.1% | 4 |
| GEMM | 201.695 | 4.0% | 4 |
| **合计** | **5020.269** | 100.0% | 10 |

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


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 560.712 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 525.016 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 133.012 ms |
| MFU(Σ sol_math / 每步实测) | 93.63% |
| MBU(Σ sol_mem / 每步实测)  | 23.72% |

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
| Attention | 353.410 | 63.0% | 1 |
| MoE 计算 | 149.765 | 26.7% | 1 |
| Elementwise / Norm | 34.554 | 6.2% | 4 |
| GEMM | 22.983 | 4.1% | 4 |
| **合计** | **560.712** | 100.0% | 10 |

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


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 144 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 415 TFLOPS |
| FP8 TFLOPS | 830 TFLOPS |
| FP4 TFLOPS | 1660 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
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
| TTFT(单请求 prefill) | 3265.483 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3183.625 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 312.971 ms |
| MFU(Σ sol_math / 每步实测) | 97.49% |
| MBU(Σ sol_mem / 每步实测)  | 9.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 144.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2143.028 | 65.6% | 1 |
| MoE 计算 | 908.153 | 27.8% | 1 |
| GEMM | 132.999 | 4.1% | 4 |
| Elementwise / Norm | 81.303 | 2.5% | 4 |
| **合计** | **3265.483** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,660,000,000,000,000` |
| `indexer_fp8_tc_flops` | `830,000,000,000,000` |
| `attn_tc_flops` | `830,000,000,000,000` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |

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
| TTFT(单请求 prefill) | 2042.654 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1984.670 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 329.533 ms |
| MFU(Σ sol_math / 每步实测) | 97.16% |
| MBU(Σ sol_mem / 每步实测)  | 16.13% |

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
| Attention | 1119.310 | 54.8% | 1 |
| MoE 计算 | 762.150 | 37.3% | 1 |
| GEMM | 103.604 | 5.1% | 4 |
| Elementwise / Norm | 57.590 | 2.8% | 4 |
| **合计** | **2042.654** | 100.0% | 10 |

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


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 3477.457 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3301.856 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 665.062 ms |
| MFU(Σ sol_math / 每步实测) | 94.95% |
| MBU(Σ sol_mem / 每步实测)  | 19.12% |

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
| Attention | 2223.392 | 63.9% | 1 |
| MoE 计算 | 942.208 | 27.1% | 1 |
| Elementwise / Norm | 172.769 | 5.0% | 4 |
| GEMM | 139.087 | 4.0% | 4 |
| **合计** | **3477.457** | 100.0% | 10 |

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


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 564.156 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 528.482 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 133.012 ms |
| MFU(Σ sol_math / 每步实测) | 93.68% |
| MBU(Σ sol_mem / 每步实测)  | 23.58% |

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
| Attention | 355.743 | 63.1% | 1 |
| MoE 计算 | 150.753 | 26.7% | 1 |
| Elementwise / Norm | 34.554 | 6.1% | 4 |
| GEMM | 23.106 | 4.1% | 4 |
| **合计** | **564.156** | 100.0% | 10 |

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


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 9721.661 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9669.154 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 298.445 ms |
| MFU(Σ sol_math / 每步实测) | 99.46% |
| MBU(Σ sol_mem / 每步实测)  | 3.07% |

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
| Attention | 5453.188 | 56.1% | 1 |
| MoE 计算 | 3713.137 | 38.2% | 1 |
| GEMM | 503.180 | 5.2% | 4 |
| Elementwise / Norm | 52.157 | 0.5% | 4 |
| **合计** | **9721.661** | 100.0% | 10 |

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
| TTFT(单请求 prefill) | 6223.298 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5939.033 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1569.207 ms |
| MFU(Σ sol_math / 每步实测) | 95.43% |
| MBU(Σ sol_mem / 每步实测)  | 25.22% |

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
| Attention | 3349.462 | 53.8% | 1 |
| MoE 计算 | 2280.686 | 36.6% | 1 |
| GEMM | 318.913 | 5.1% | 4 |
| Elementwise / Norm | 274.237 | 4.4% | 4 |
| **合计** | **6223.298** | 100.0% | 10 |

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
| TTFT(单请求 prefill) | 3306.032 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3151.407 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 591.167 ms |
| MFU(Σ sol_math / 每步实测) | 95.32% |
| MBU(Σ sol_mem / 每步实测)  | 17.88% |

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
| Attention | 2121.951 | 64.2% | 1 |
| MoE 计算 | 898.411 | 27.2% | 1 |
| Elementwise / Norm | 153.573 | 4.6% | 4 |
| GEMM | 132.098 | 4.0% | 4 |
| **合计** | **3306.032** | 100.0% | 10 |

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


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 383 TFLOPS |
| FP8 TFLOPS | 766 TFLOPS |
| FP4 TFLOPS | 1532 TFLOPS |
| TDP | 850 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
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
| TTFT(单请求 prefill) | 3531.477 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3449.619 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 312.971 ms |
| MFU(Σ sol_math / 每步实测) | 97.68% |
| MBU(Σ sol_mem / 每步实测)  | 8.86% |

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
| Attention | 2322.080 | 65.8% | 1 |
| MoE 计算 | 984.030 | 27.9% | 1 |
| GEMM | 144.064 | 4.1% | 4 |
| Elementwise / Norm | 81.303 | 2.3% | 4 |
| **合计** | **3531.477** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,532,000,000,000,000` |
| `indexer_fp8_tc_flops` | `766,000,000,000,000` |
| `attn_tc_flops` | `766,000,000,000,000` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |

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
| TTFT(单请求 prefill) | 6223.298 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5939.033 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1569.207 ms |
| MFU(Σ sol_math / 每步实测) | 95.43% |
| MBU(Σ sol_mem / 每步实测)  | 25.22% |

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
| Attention | 3349.462 | 53.8% | 1 |
| MoE 计算 | 2280.686 | 36.6% | 1 |
| GEMM | 318.913 | 5.1% | 4 |
| Elementwise / Norm | 274.237 | 4.4% | 4 |
| **合计** | **6223.298** | 100.0% | 10 |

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


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 64 GiB |
| HBM 带宽 | 2.4 TB/s |
| BF16/FP16 TFLOPS | 246 TFLOPS |
| FP8 TFLOPS | 491 TFLOPS |
| FP4 TFLOPS | 982 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 400 GB/s |
| 节点间单 GPU 带宽 | 400 GB/s |
| 互联拓扑 | icn_switch |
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
| TTFT(单请求 prefill) | 5497.587 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5381.622 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 443.375 ms |
| MFU(Σ sol_math / 每步实测) | 97.89% |
| MBU(Σ sol_mem / 每步实测)  | 8.06% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 64.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3622.635 | 65.9% | 1 |
| MoE 计算 | 1535.167 | 27.9% | 1 |
| GEMM | 224.607 | 4.1% | 4 |
| Elementwise / Norm | 115.180 | 2.1% | 4 |
| **合计** | **5497.587** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `982,000,000,000,000` |
| `indexer_fp8_tc_flops` | `491,000,000,000,000` |
| `attn_tc_flops` | `491,000,000,000,000` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b200_sxm | b300_sxm | gb200 | h20_96gb | gb300 | h100_sxm | h800_sxm | mi355x | ascend_950pr | ppu_m890p | rtx_pro_5000 | rtx_pro_6000 | rtx4090_48gb | rtx5090 | mi308x | ppu_m890l | ppu_m530 | h200_sxm | rtx4090 | l20 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 180 GiB | 288 GiB | 185 GiB | 96 GiB | 278 GiB | 80 GiB | 80 GiB | 288 GiB | 128 GiB | 144 GiB | 72 GiB | 96 GiB | 48 GiB | 32 GiB | 192 GiB | 96 GiB | 64 GiB | 141 GiB | 24 GiB | 48 GiB | b200_sxm=1.28×, b300_sxm=2.04×, gb200=1.31×, h20_96gb=0.68×, gb300=1.97×, h100_sxm=0.57×, h800_sxm=0.57×, mi355x=2.04×, ascend_950pr=0.91×, ppu_m890p=1.02×, rtx_pro_5000=0.51×, rtx_pro_6000=0.68×, rtx4090_48gb=0.34×, rtx5090=0.23×, mi308x=1.36×, ppu_m890l=0.68×, ppu_m530=0.45×, h200_sxm=1.00×, rtx4090=0.17×, l20=0.34× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 3.4 TB/s | 3.4 TB/s | 8.0 TB/s | 1.6 TB/s | 3.4 TB/s | 1.3 TB/s | 1.6 TB/s | 1.0 TB/s | 1.8 TB/s | 5.3 TB/s | 3.4 TB/s | 2.4 TB/s | 4.8 TB/s | 1.0 TB/s | 0.9 TB/s | b200_sxm=1.95×, b300_sxm=1.95×, gb200=1.95×, h20_96gb=1.00×, gb300=1.95×, h100_sxm=0.82×, h800_sxm=0.82×, mi355x=1.95×, ascend_950pr=0.39×, ppu_m890p=0.83×, rtx_pro_5000=0.33×, rtx_pro_6000=0.39×, rtx4090_48gb=0.25×, rtx5090=0.44×, mi308x=1.29×, ppu_m890l=0.83×, ppu_m530=0.59×, h200_sxm=1.17×, rtx4090=0.25×, l20=0.21× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 989 TFLOPS | 2517 TFLOPS | 425 TFLOPS | 415 TFLOPS | 274 TFLOPS | 468 TFLOPS | 330 TFLOPS | 419 TFLOPS | 203 TFLOPS | 383 TFLOPS | 246 TFLOPS | 989 TFLOPS | 330 TFLOPS | 239 TFLOPS | b200_sxm=15.20×, b300_sxm=15.20×, gb200=16.89×, h20_96gb=1.00×, gb300=16.89×, h100_sxm=6.68×, h800_sxm=6.68×, mi355x=17.00×, ascend_950pr=2.87×, ppu_m890p=2.80×, rtx_pro_5000=1.85×, rtx_pro_6000=3.16×, rtx4090_48gb=2.23×, rtx5090=2.83×, mi308x=1.37×, ppu_m890l=2.59×, ppu_m530=1.66×, h200_sxm=6.68×, rtx4090=2.23×, l20=1.61× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 1979 TFLOPS | 5033 TFLOPS | 800 TFLOPS | 830 TFLOPS | 549 TFLOPS | 1000 TFLOPS | 661 TFLOPS | 838 TFLOPS | 406 TFLOPS | 766 TFLOPS | 491 TFLOPS | 1978 TFLOPS | 661 TFLOPS | 478 TFLOPS | b200_sxm=15.20×, b300_sxm=15.20×, gb200=16.89×, h20_96gb=1.00×, gb300=16.89×, h100_sxm=6.68×, h800_sxm=6.69×, mi355x=17.00×, ascend_950pr=2.70×, ppu_m890p=2.80×, rtx_pro_5000=1.85×, rtx_pro_6000=3.38×, rtx4090_48gb=2.23×, rtx5090=2.83×, mi308x=1.37×, ppu_m890l=2.59×, ppu_m530=1.66×, h200_sxm=6.68×, rtx4090=2.23×, l20=1.61× |
| FP4 TFLOPS | — | 9000 TFLOPS | 13125 TFLOPS | 10000 TFLOPS | — | 15000 TFLOPS | — | — | 10066 TFLOPS | 1600 TFLOPS | 1660 TFLOPS | 1098 TFLOPS | 2000 TFLOPS | — | 1678 TFLOPS | — | 1532 TFLOPS | 982 TFLOPS | — | — | — | b200_sxm=—, b300_sxm=—, gb200=—, h20_96gb=—, gb300=—, h100_sxm=—, h800_sxm=—, mi355x=—, ascend_950pr=—, ppu_m890p=—, rtx_pro_5000=—, rtx_pro_6000=—, rtx4090_48gb=—, rtx5090=—, mi308x=—, ppu_m890l=—, ppu_m530=—, h200_sxm=—, rtx4090=—, l20=— |
| TDP | 400 W | 1000 W | 1400 W | 1200 W | 500 W | 1400 W | 700 W | 700 W | 750 W | 600 W | 1000 W | 250 W | 600 W | 450 W | 575 W | 650 W | 850 W | 450 W | 700 W | 450 W | 275 W | b200_sxm=2.50×, b300_sxm=3.50×, gb200=3.00×, h20_96gb=1.25×, gb300=3.50×, h100_sxm=1.75×, h800_sxm=1.75×, mi355x=1.88×, ascend_950pr=1.50×, ppu_m890p=2.50×, rtx_pro_5000=0.62×, rtx_pro_6000=1.50×, rtx4090_48gb=1.12×, rtx5090=1.44×, mi308x=1.62×, ppu_m890l=2.12×, ppu_m530=1.12×, h200_sxm=1.75×, rtx4090=1.12×, l20=0.69× |
| SM 架构版本 | 90 | 100 | 103 | 100 | 90 | 103 | 90 | 90 | 0 | 0 | 0 | 100 | 100 | 89 | 100 | 0 | 0 | 0 | 90 | 89 | 89 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 4 | 8 | 4 | 8 | 8 | 8 | 4 | 64 | 8 | 8 | 8 | 8 | 8 | 64 | 64 | 8 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 200 GB/s | 538 GB/s | 150 GB/s | 800 GB/s | 48 GB/s | 48 GB/s | 28 GB/s | 48 GB/s | 448 GB/s | 800 GB/s | 400 GB/s | 450 GB/s | 28 GB/s | 25 GB/s | b200_sxm=2.00×, b300_sxm=2.00×, gb200=2.00×, h20_96gb=1.00×, gb300=2.00×, h100_sxm=1.00×, h800_sxm=0.44×, mi355x=1.19×, ascend_950pr=0.33×, ppu_m890p=1.78×, rtx_pro_5000=0.11×, rtx_pro_6000=0.11×, rtx4090_48gb=0.06×, rtx5090=0.11×, mi308x=1.00×, ppu_m890l=1.78×, ppu_m530=0.89×, h200_sxm=1.00×, rtx4090=0.06×, l20=0.06× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | b200_sxm=2.00×, b300_sxm=2.00×, gb200=18.00×, h20_96gb=1.00×, gb300=18.00×, h100_sxm=1.00×, h800_sxm=1.00×, mi355x=1.00×, ascend_950pr=1.00×, ppu_m890p=16.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, rtx4090_48gb=1.00×, rtx5090=1.00×, mi308x=1.00×, ppu_m890l=16.00×, ppu_m530=8.00×, h200_sxm=1.00×, rtx4090=1.00×, l20=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | fullmesh | icn_switch | pcie | pcie | pcie | pcie | fullmesh | icn_switch | icn_switch | nvswitch | pcie | pcie | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | b200_sxm=2.00×, b300_sxm=2.00×, gb200=1.00×, h20_96gb=1.00×, gb300=1.00×, h100_sxm=1.00×, h800_sxm=1.00×, mi355x=1.00×, ascend_950pr=1.00×, ppu_m890p=2.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, rtx4090_48gb=0.50×, rtx5090=1.00×, mi308x=1.00×, ppu_m890l=2.00×, ppu_m530=2.00×, h200_sxm=1.00×, rtx4090=0.50×, l20=0.50× |

## 端到端对比

| 指标 | h20 | b200_sxm | b300_sxm | gb200 | h20_96gb | gb300 | h100_sxm | h800_sxm | mi355x | ascend_950pr | ppu_m890p | rtx_pro_5000 | rtx_pro_6000 | rtx4090_48gb | rtx5090 | mi308x | ppu_m890l | ppu_m530 | h200_sxm | rtx4090 | l20 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| TTFT | 31158.072 ms | 1540.651 ms | 1361.401 ms | 1394.322 ms | 31158.072 ms | 1223.220 ms | 4811.306 ms | 4808.969 ms | 1385.687 ms | 8617.811 ms | 8134.493 ms | 12464.245 ms | 6972.339 ms | 14458.673 ms | 8199.781 ms | 22722.254 ms | 8800.505 ms | 13705.974 ms | 4758.012 ms | 14458.673 ms | 19861.373 ms | b200_sxm=0.05×, b300_sxm=0.04×, gb200=0.04×, h20_96gb=1.00×, gb300=0.04×, h100_sxm=0.15×, h800_sxm=0.15×, mi355x=0.04×, ascend_950pr=0.28×, ppu_m890p=0.26×, rtx_pro_5000=0.40×, rtx_pro_6000=0.22×, rtx4090_48gb=0.46×, rtx5090=0.26×, mi308x=0.73×, ppu_m890l=0.28×, ppu_m530=0.44×, h200_sxm=0.15×, rtx4090=0.46×, l20=0.64×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | b200_sxm=—, b300_sxm=—, gb200=—, h20_96gb=—, gb300=—, h100_sxm=—, h800_sxm=—, mi355x=—, ascend_950pr=—, ppu_m890p=—, rtx_pro_5000=—, rtx_pro_6000=—, rtx4090_48gb=—, rtx5090=—, mi308x=—, ppu_m890l=—, ppu_m530=—, h200_sxm=—, rtx4090=—, l20=—  (越低越好) |
| tokens/s/gpu | 0.032 | 0.649 | 0.735 | 0.717 | 0.032 | 0.818 | 0.208 | 0.208 | 0.722 | 0.116 | 0.123 | 0.080 | 0.143 | 0.069 | 0.122 | 0.044 | 0.114 | 0.073 | 0.210 | 0.069 | 0.050 | b200_sxm=20.28×, b300_sxm=22.97×, gb200=22.41×, h20_96gb=1.00×, gb300=25.56×, h100_sxm=6.50×, h800_sxm=6.50×, mi355x=22.56×, ascend_950pr=3.62×, ppu_m890p=3.84×, rtx_pro_5000=2.50×, rtx_pro_6000=4.47×, rtx4090_48gb=2.16×, rtx5090=3.81×, mi308x=1.38×, ppu_m890l=3.56×, ppu_m530=2.28×, h200_sxm=6.56×, rtx4090=2.16×, l20=1.56×  (越高越好) |
| Σ sol_math(SDK 口径) | 31022.777 ms | 1470.268 ms | 1291.018 ms | 1323.241 ms | 31022.777 ms | 1152.139 ms | 4642.438 ms | 4640.100 ms | 1314.565 ms | 8267.947 ms | 7971.332 ms | 12051.480 ms | 6618.353 ms | 13892.268 ms | 7891.583 ms | 22617.591 ms | 8637.344 ms | 13474.830 ms | 4642.438 ms | 13892.268 ms | 19210.757 ms | b200_sxm=0.05×, b300_sxm=0.04×, gb200=0.04×, h20_96gb=1.00×, gb300=0.04×, h100_sxm=0.15×, h800_sxm=0.15×, mi355x=0.04×, ascend_950pr=0.27×, ppu_m890p=0.26×, rtx_pro_5000=0.39×, rtx_pro_6000=0.21×, rtx4090_48gb=0.45×, rtx5090=0.25×, mi308x=0.73×, ppu_m890l=0.28×, ppu_m530=0.43×, h200_sxm=0.15×, rtx4090=0.45×, l20=0.62×  (越低越好) |
| Σ sol_mem(SDK 口径) | 582.028 ms | 210.938 ms | 210.938 ms | 210.938 ms | 582.028 ms | 210.938 ms | 712.333 ms | 712.333 ms | 210.938 ms | 1054.690 ms | 496.325 ms | 1255.584 ms | 1056.672 ms | 2367.376 ms | 937.503 ms | 450.248 ms | 496.325 ms | 703.127 ms | 497.149 ms | 2367.376 ms | 2761.939 ms | b200_sxm=0.36×, b300_sxm=0.36×, gb200=0.36×, h20_96gb=1.00×, gb300=0.36×, h100_sxm=1.22×, h800_sxm=1.22×, mi355x=0.36×, ascend_950pr=1.81×, ppu_m890p=0.85×, rtx_pro_5000=2.16×, rtx_pro_6000=1.82×, rtx4090_48gb=4.07×, rtx5090=1.61×, mi308x=0.77×, ppu_m890l=0.85×, ppu_m530=1.21×, h200_sxm=0.85×, rtx4090=4.07×, l20=4.75×  (越低越好) |
| MFU | 99.57 % | 95.43 % | 94.83 % | 94.90 % | 99.57 % | 94.19 % | 96.49 % | 96.49 % | 94.87 % | 95.94 % | 97.99 % | 96.69 % | 94.92 % | 96.08 % | 96.24 % | 99.54 % | 98.15 % | 98.31 % | 97.57 % | 96.08 % | 96.72 % | b200_sxm=0.96×, b300_sxm=0.95×, gb200=0.95×, h20_96gb=1.00×, gb300=0.95×, h100_sxm=0.97×, h800_sxm=0.97×, mi355x=0.95×, ascend_950pr=0.96×, ppu_m890p=0.98×, rtx_pro_5000=0.97×, rtx_pro_6000=0.95×, rtx4090_48gb=0.97×, rtx5090=0.97×, mi308x=1.00×, ppu_m890l=0.99×, ppu_m530=0.99×, h200_sxm=0.98×, rtx4090=0.97×, l20=0.97×  (越高越好) |
| MBU | 1.87 % | 13.69 % | 15.49 % | 15.13 % | 1.87 % | 17.24 % | 14.81 % | 14.81 % | 15.22 % | 12.24 % | 6.10 % | 10.07 % | 15.16 % | 16.37 % | 11.43 % | 1.98 % | 5.64 % | 5.13 % | 10.45 % | 16.37 % | 13.91 % | b200_sxm=7.33×, b300_sxm=8.29×, gb200=8.10×, h20_96gb=1.00×, gb300=9.23×, h100_sxm=7.93×, h800_sxm=7.93×, mi355x=8.15×, ascend_950pr=6.55×, ppu_m890p=3.27×, rtx_pro_5000=5.39×, rtx_pro_6000=8.11×, rtx4090_48gb=8.77×, rtx5090=6.12×, mi308x=1.06×, ppu_m890l=3.02×, ppu_m530=2.75×, h200_sxm=5.59×, rtx4090=8.77×, l20=7.44×  (越高越好) |
| 显存合计 / 容量 | 750.0 / 141 GiB (❌ OOM) | 441.7 / 180 GiB (❌ OOM) | 441.7 / 288 GiB (❌ OOM) | 441.7 / 185 GiB (❌ OOM) | 750.0 / 96 GiB (❌ OOM) | 441.7 / 278 GiB (❌ OOM) | 750.0 / 80 GiB (❌ OOM) | 750.0 / 80 GiB (❌ OOM) | 441.7 / 288 GiB (❌ OOM) | 441.7 / 128 GiB (❌ OOM) | 441.7 / 144 GiB (❌ OOM) | 441.7 / 72 GiB (❌ OOM) | 441.7 / 96 GiB (❌ OOM) | 750.0 / 48 GiB (❌ OOM) | 441.7 / 32 GiB (❌ OOM) | 750.0 / 192 GiB (❌ OOM) | 441.7 / 96 GiB (❌ OOM) | 441.7 / 64 GiB (❌ OOM) | 750.0 / 141 GiB (❌ OOM) | 750.0 / 24 GiB (❌ OOM) | 750.0 / 48 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | h20 | b200_sxm | b300_sxm | gb200 | h20_96gb | gb300 | h100_sxm | h800_sxm | mi355x | ascend_950pr | ppu_m890p | rtx_pro_5000 | rtx_pro_6000 | rtx4090_48gb | rtx5090 | mi308x | ppu_m890l | ppu_m530 | h200_sxm | rtx4090 | l20 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 19457.367 ms | 1086.404 ms | 1025.603 ms | 977.764 ms | 19457.367 ms | 919.726 ms | 2911.719 ms | 2910.248 ms | 971.353 ms | 6111.024 ms | 5890.144 ms | 8904.953 ms | 4888.819 ms | 8713.133 ms | 5832.675 ms | 14185.667 ms | 6382.271 ms | 9956.862 ms | 2911.719 ms | 8713.133 ms | 12048.914 ms | -18370.963 ms | 0.06× |
| MoE 计算 | 10186.037 ms | 335.007 ms | 229.719 ms | 301.507 ms | 10186.037 ms | 201.004 ms | 1524.301 ms | 1523.531 ms | 299.530 ms | 1884.417 ms | 1816.305 ms | 2745.963 ms | 1507.534 ms | 4561.372 ms | 1796.822 ms | 7426.274 ms | 1968.059 ms | 3070.333 ms | 1524.301 ms | 4561.372 ms | 6307.672 ms | -9851.030 ms | 0.03× |
| GEMM | 1379.823 ms | 50.132 ms | 36.971 ms | 45.944 ms | 1379.823 ms | 33.381 ms | 210.253 ms | 210.157 ms | 45.697 ms | 276.831 ms | 265.438 ms | 401.974 ms | 229.798 ms | 635.694 ms | 263.139 ms | 1006.000 ms | 287.569 ms | 448.420 ms | 206.812 ms | 635.694 ms | 864.902 ms | -1329.692 ms | 0.04× |
| Elementwise / Norm | 134.844 ms | 69.108 ms | 69.108 ms | 69.108 ms | 134.844 ms | 69.108 ms | 165.033 ms | 165.033 ms | 69.108 ms | 345.539 ms | 162.606 ms | 411.355 ms | 346.188 ms | 548.474 ms | 307.145 ms | 104.314 ms | 162.606 ms | 230.359 ms | 115.180 ms | 548.474 ms | 639.886 ms | -65.737 ms | 0.51× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.0**,`b200_sxm` = **0.6**,后者高 **20.28×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| Attention | 19457.367  (62.4%) | 1086.404  (70.5%) |
| MoE 计算 | 10186.037  (32.7%) | 335.007  (21.7%) |
| GEMM | 1379.823  (4.4%) | 50.132  (3.3%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **19457.37 ms**,占 62%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 1279.86 ms(省 18177.50 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **10186.04 ms**,占 33%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 670.01 ms(省 9516.02 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 31158.072 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 31022.777 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 582.028 ms |
| MFU(Σ sol_math / 每步实测) | 99.57% |
| MBU(Σ sol_mem / 每步实测)  | 1.87% |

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
| Attention | 19457.367 | 62.4% | 1 |
| MoE 计算 | 10186.037 | 32.7% | 1 |
| GEMM | 1379.823 | 4.4% | 4 |
| Elementwise / Norm | 134.844 | 0.4% | 4 |
| **合计** | **31158.072** | 100.0% | 10 |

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


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1540.651 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1470.268 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 210.938 ms |
| MFU(Σ sol_math / 每步实测) | 95.43% |
| MBU(Σ sol_mem / 每步实测)  | 13.69% |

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
| Attention | 1086.404 | 70.5% | 1 |
| MoE 计算 | 335.007 | 21.7% | 1 |
| Elementwise / Norm | 69.108 | 4.5% | 4 |
| GEMM | 50.132 | 3.3% | 4 |
| **合计** | **1540.651** | 100.0% | 10 |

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


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1361.401 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1291.018 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 210.938 ms |
| MFU(Σ sol_math / 每步实测) | 94.83% |
| MBU(Σ sol_mem / 每步实测)  | 15.49% |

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
| Attention | 1025.603 | 75.3% | 1 |
| MoE 计算 | 229.719 | 16.9% | 1 |
| Elementwise / Norm | 69.108 | 5.1% | 4 |
| GEMM | 36.971 | 2.7% | 4 |
| **合计** | **1361.401** | 100.0% | 10 |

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


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1394.322 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1323.241 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 210.938 ms |
| MFU(Σ sol_math / 每步实测) | 94.90% |
| MBU(Σ sol_mem / 每步实测)  | 15.13% |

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
| Attention | 977.764 | 70.1% | 1 |
| MoE 计算 | 301.507 | 21.6% | 1 |
| Elementwise / Norm | 69.108 | 5.0% | 4 |
| GEMM | 45.944 | 3.3% | 4 |
| **合计** | **1394.322** | 100.0% | 10 |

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


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 31158.072 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 31022.777 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 582.028 ms |
| MFU(Σ sol_math / 每步实测) | 99.57% |
| MBU(Σ sol_mem / 每步实测)  | 1.87% |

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
| Attention | 19457.367 | 62.4% | 1 |
| MoE 计算 | 10186.037 | 32.7% | 1 |
| GEMM | 1379.823 | 4.4% | 4 |
| Elementwise / Norm | 134.844 | 0.4% | 4 |
| **合计** | **31158.072** | 100.0% | 10 |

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


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1223.220 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1152.139 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 210.938 ms |
| MFU(Σ sol_math / 每步实测) | 94.19% |
| MBU(Σ sol_mem / 每步实测)  | 17.24% |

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
| Attention | 919.726 | 75.2% | 1 |
| MoE 计算 | 201.004 | 16.4% | 1 |
| Elementwise / Norm | 69.108 | 5.6% | 4 |
| GEMM | 33.381 | 2.7% | 4 |
| **合计** | **1223.220** | 100.0% | 10 |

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


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 4811.306 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4642.438 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 712.333 ms |
| MFU(Σ sol_math / 每步实测) | 96.49% |
| MBU(Σ sol_mem / 每步实测)  | 14.81% |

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
| Attention | 2911.719 | 60.5% | 1 |
| MoE 计算 | 1524.301 | 31.7% | 1 |
| GEMM | 210.253 | 4.4% | 4 |
| Elementwise / Norm | 165.033 | 3.4% | 4 |
| **合计** | **4811.306** | 100.0% | 10 |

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


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 4808.969 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4640.100 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 712.333 ms |
| MFU(Σ sol_math / 每步实测) | 96.49% |
| MBU(Σ sol_mem / 每步实测)  | 14.81% |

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
| Attention | 2910.248 | 60.5% | 1 |
| MoE 计算 | 1523.531 | 31.7% | 1 |
| GEMM | 210.157 | 4.4% | 4 |
| Elementwise / Norm | 165.033 | 3.4% | 4 |
| **合计** | **4808.969** | 100.0% | 10 |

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


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1385.687 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1314.565 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 210.938 ms |
| MFU(Σ sol_math / 每步实测) | 94.87% |
| MBU(Σ sol_mem / 每步实测)  | 15.22% |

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
| Attention | 971.353 | 70.1% | 1 |
| MoE 计算 | 299.530 | 21.6% | 1 |
| Elementwise / Norm | 69.108 | 5.0% | 4 |
| GEMM | 45.697 | 3.3% | 4 |
| **合计** | **1385.687** | 100.0% | 10 |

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


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 8617.811 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8267.947 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1054.690 ms |
| MFU(Σ sol_math / 每步实测) | 95.94% |
| MBU(Σ sol_mem / 每步实测)  | 12.24% |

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
| Attention | 6111.024 | 70.9% | 1 |
| MoE 计算 | 1884.417 | 21.9% | 1 |
| Elementwise / Norm | 345.539 | 4.0% | 4 |
| GEMM | 276.831 | 3.2% | 4 |
| **合计** | **8617.811** | 100.0% | 10 |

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


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 144 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 415 TFLOPS |
| FP8 TFLOPS | 830 TFLOPS |
| FP4 TFLOPS | 1660 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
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
| TTFT(单请求 prefill) | 8134.493 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7971.332 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 496.325 ms |
| MFU(Σ sol_math / 每步实测) | 97.99% |
| MBU(Σ sol_mem / 每步实测)  | 6.10% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 144.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 5890.144 | 72.4% | 1 |
| MoE 计算 | 1816.305 | 22.3% | 1 |
| GEMM | 265.438 | 3.3% | 4 |
| Elementwise / Norm | 162.606 | 2.0% | 4 |
| **合计** | **8134.493** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,660,000,000,000,000` |
| `indexer_fp8_tc_flops` | `830,000,000,000,000` |
| `attn_tc_flops` | `830,000,000,000,000` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |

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
| TTFT(单请求 prefill) | 12464.245 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12051.480 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1255.584 ms |
| MFU(Σ sol_math / 每步实测) | 96.69% |
| MBU(Σ sol_mem / 每步实测)  | 10.07% |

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
| Attention | 8904.953 | 71.4% | 1 |
| MoE 计算 | 2745.963 | 22.0% | 1 |
| Elementwise / Norm | 411.355 | 3.3% | 4 |
| GEMM | 401.974 | 3.2% | 4 |
| **合计** | **12464.245** | 100.0% | 10 |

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
| TTFT(单请求 prefill) | 6972.339 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6618.353 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1056.672 ms |
| MFU(Σ sol_math / 每步实测) | 94.92% |
| MBU(Σ sol_mem / 每步实测)  | 15.16% |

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
| Attention | 4888.819 | 70.1% | 1 |
| MoE 计算 | 1507.534 | 21.6% | 1 |
| Elementwise / Norm | 346.188 | 5.0% | 4 |
| GEMM | 229.798 | 3.3% | 4 |
| **合计** | **6972.339** | 100.0% | 10 |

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


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 14458.673 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 13892.268 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2367.376 ms |
| MFU(Σ sol_math / 每步实测) | 96.08% |
| MBU(Σ sol_mem / 每步实测)  | 16.37% |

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
| Attention | 8713.133 | 60.3% | 1 |
| MoE 计算 | 4561.372 | 31.5% | 1 |
| GEMM | 635.694 | 4.4% | 4 |
| Elementwise / Norm | 548.474 | 3.8% | 4 |
| **合计** | **14458.673** | 100.0% | 10 |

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
| TTFT(单请求 prefill) | 8199.781 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7891.583 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 937.503 ms |
| MFU(Σ sol_math / 每步实测) | 96.24% |
| MBU(Σ sol_mem / 每步实测)  | 11.43% |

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
| Attention | 5832.675 | 71.1% | 1 |
| MoE 计算 | 1796.822 | 21.9% | 1 |
| Elementwise / Norm | 307.145 | 3.7% | 4 |
| GEMM | 263.139 | 3.2% | 4 |
| **合计** | **8199.781** | 100.0% | 10 |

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
| TTFT(单请求 prefill) | 22722.254 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 22617.591 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 450.248 ms |
| MFU(Σ sol_math / 每步实测) | 99.54% |
| MBU(Σ sol_mem / 每步实测)  | 1.98% |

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
| Attention | 14185.667 | 62.4% | 1 |
| MoE 计算 | 7426.274 | 32.7% | 1 |
| GEMM | 1006.000 | 4.4% | 4 |
| Elementwise / Norm | 104.314 | 0.5% | 4 |
| **合计** | **22722.254** | 100.0% | 10 |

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


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 383 TFLOPS |
| FP8 TFLOPS | 766 TFLOPS |
| FP4 TFLOPS | 1532 TFLOPS |
| TDP | 850 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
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
| TTFT(单请求 prefill) | 8800.505 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8637.344 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 496.325 ms |
| MFU(Σ sol_math / 每步实测) | 98.15% |
| MBU(Σ sol_mem / 每步实测)  | 5.64% |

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
| Attention | 6382.271 | 72.5% | 1 |
| MoE 计算 | 1968.059 | 22.4% | 1 |
| GEMM | 287.569 | 3.3% | 4 |
| Elementwise / Norm | 162.606 | 1.8% | 4 |
| **合计** | **8800.505** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,532,000,000,000,000` |
| `indexer_fp8_tc_flops` | `766,000,000,000,000` |
| `attn_tc_flops` | `766,000,000,000,000` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 64 GiB |
| HBM 带宽 | 2.4 TB/s |
| BF16/FP16 TFLOPS | 246 TFLOPS |
| FP8 TFLOPS | 491 TFLOPS |
| FP4 TFLOPS | 982 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 400 GB/s |
| 节点间单 GPU 带宽 | 400 GB/s |
| 互联拓扑 | icn_switch |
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
| TTFT(单请求 prefill) | 13705.974 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 13474.830 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 703.127 ms |
| MFU(Σ sol_math / 每步实测) | 98.31% |
| MBU(Σ sol_mem / 每步实测)  | 5.13% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 64.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 9956.862 | 72.6% | 1 |
| MoE 计算 | 3070.333 | 22.4% | 1 |
| GEMM | 448.420 | 3.3% | 4 |
| Elementwise / Norm | 230.359 | 1.7% | 4 |
| **合计** | **13705.974** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `982,000,000,000,000` |
| `indexer_fp8_tc_flops` | `491,000,000,000,000` |
| `attn_tc_flops` | `491,000,000,000,000` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |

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
| TTFT(单请求 prefill) | 4758.012 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4642.438 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 497.149 ms |
| MFU(Σ sol_math / 每步实测) | 97.57% |
| MBU(Σ sol_mem / 每步实测)  | 10.45% |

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
| Attention | 2911.719 | 61.2% | 1 |
| MoE 计算 | 1524.301 | 32.0% | 1 |
| GEMM | 206.812 | 4.3% | 4 |
| Elementwise / Norm | 115.180 | 2.4% | 4 |
| **合计** | **4758.012** | 100.0% | 10 |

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


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 14458.673 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 13892.268 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2367.376 ms |
| MFU(Σ sol_math / 每步实测) | 96.08% |
| MBU(Σ sol_mem / 每步实测)  | 16.37% |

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
| Attention | 8713.133 | 60.3% | 1 |
| MoE 计算 | 4561.372 | 31.5% | 1 |
| GEMM | 635.694 | 4.4% | 4 |
| Elementwise / Norm | 548.474 | 3.8% | 4 |
| **合计** | **14458.673** | 100.0% | 10 |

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


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 19861.373 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 19210.757 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2761.939 ms |
| MFU(Σ sol_math / 每步实测) | 96.72% |
| MBU(Σ sol_mem / 每步实测)  | 13.91% |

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
| Attention | 12048.914 | 60.7% | 1 |
| MoE 计算 | 6307.672 | 31.8% | 1 |
| GEMM | 864.902 | 4.4% | 4 |
| Elementwise / Norm | 639.886 | 3.2% | 4 |
| **合计** | **19861.373** | 100.0% | 10 |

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

# 系统对比总览

## 硬件规格对比

| 指标 | b200_sxm | h20 | gb200 | h20_96gb | rtx4090 | gb300 | h800_sxm | mi355x | rtx_pro_5000 | h100_sxm | mi308x | rtx5090 | rtx4090_48gb | ascend_950pr | l20 | ppu_m890l | b300_sxm | h200_sxm | rtx_pro_6000 | ppu_m530 | ppu_m890p | 对比(vs b200_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 180 GiB | 141 GiB | 185 GiB | 96 GiB | 24 GiB | 278 GiB | 80 GiB | 288 GiB | 72 GiB | 80 GiB | 192 GiB | 32 GiB | 48 GiB | 128 GiB | 48 GiB | 96 GiB | 288 GiB | 141 GiB | 96 GiB | 64 GiB | 144 GiB | h20=0.78×, gb200=1.03×, h20_96gb=0.53×, rtx4090=0.13×, gb300=1.54×, h800_sxm=0.44×, mi355x=1.60×, rtx_pro_5000=0.40×, h100_sxm=0.44×, mi308x=1.07×, rtx5090=0.18×, rtx4090_48gb=0.27×, ascend_950pr=0.71×, l20=0.27×, ppu_m890l=0.53×, b300_sxm=1.60×, h200_sxm=0.78×, rtx_pro_6000=0.53×, ppu_m530=0.36×, ppu_m890p=0.80× |
| HBM 带宽 | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 4.1 TB/s | 1.0 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 1.3 TB/s | 3.4 TB/s | 5.3 TB/s | 1.8 TB/s | 1.0 TB/s | 1.6 TB/s | 0.9 TB/s | 3.4 TB/s | 8.0 TB/s | 4.8 TB/s | 1.6 TB/s | 2.4 TB/s | 3.4 TB/s | h20=0.51×, gb200=1.00×, h20_96gb=0.51×, rtx4090=0.13×, gb300=1.00×, h800_sxm=0.42×, mi355x=1.00×, rtx_pro_5000=0.17×, h100_sxm=0.42×, mi308x=0.66×, rtx5090=0.23×, rtx4090_48gb=0.13×, ascend_950pr=0.20×, l20=0.11×, ppu_m890l=0.42×, b300_sxm=1.00×, h200_sxm=0.60×, rtx_pro_6000=0.20×, ppu_m530=0.30×, ppu_m890p=0.42× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 148 TFLOPS | 330 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 2517 TFLOPS | 274 TFLOPS | 989 TFLOPS | 203 TFLOPS | 419 TFLOPS | 330 TFLOPS | 425 TFLOPS | 239 TFLOPS | 383 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 468 TFLOPS | 246 TFLOPS | 415 TFLOPS | h20=0.07×, gb200=1.11×, h20_96gb=0.07×, rtx4090=0.15×, gb300=1.11×, h800_sxm=0.44×, mi355x=1.12×, rtx_pro_5000=0.12×, h100_sxm=0.44×, mi308x=0.09×, rtx5090=0.19×, rtx4090_48gb=0.15×, ascend_950pr=0.19×, l20=0.11×, ppu_m890l=0.17×, b300_sxm=1.00×, h200_sxm=0.44×, rtx_pro_6000=0.21×, ppu_m530=0.11×, ppu_m890p=0.18× |
| FP8 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 296 TFLOPS | 661 TFLOPS | 5000 TFLOPS | 1979 TFLOPS | 5033 TFLOPS | 549 TFLOPS | 1978 TFLOPS | 406 TFLOPS | 838 TFLOPS | 661 TFLOPS | 800 TFLOPS | 478 TFLOPS | 766 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 1000 TFLOPS | 491 TFLOPS | 830 TFLOPS | h20=0.07×, gb200=1.11×, h20_96gb=0.07×, rtx4090=0.15×, gb300=1.11×, h800_sxm=0.44×, mi355x=1.12×, rtx_pro_5000=0.12×, h100_sxm=0.44×, mi308x=0.09×, rtx5090=0.19×, rtx4090_48gb=0.15×, ascend_950pr=0.18×, l20=0.11×, ppu_m890l=0.17×, b300_sxm=1.00×, h200_sxm=0.44×, rtx_pro_6000=0.22×, ppu_m530=0.11×, ppu_m890p=0.18× |
| FP4 TFLOPS | 9000 TFLOPS | — | 10000 TFLOPS | — | — | 15000 TFLOPS | — | 10066 TFLOPS | 1098 TFLOPS | — | — | 1678 TFLOPS | — | 1600 TFLOPS | — | 1532 TFLOPS | 13125 TFLOPS | — | 2000 TFLOPS | 982 TFLOPS | 1660 TFLOPS | h20=—, gb200=1.11×, h20_96gb=—, rtx4090=—, gb300=1.67×, h800_sxm=—, mi355x=1.12×, rtx_pro_5000=0.12×, h100_sxm=—, mi308x=—, rtx5090=0.19×, rtx4090_48gb=—, ascend_950pr=0.18×, l20=—, ppu_m890l=0.17×, b300_sxm=1.46×, h200_sxm=—, rtx_pro_6000=0.22×, ppu_m530=0.11×, ppu_m890p=0.18× |
| TDP | 1000 W | 400 W | 1200 W | 500 W | 450 W | 1400 W | 700 W | 750 W | 250 W | 700 W | 650 W | 575 W | 450 W | 600 W | 275 W | 850 W | 1400 W | 700 W | 600 W | 450 W | 1000 W | h20=0.40×, gb200=1.20×, h20_96gb=0.50×, rtx4090=0.45×, gb300=1.40×, h800_sxm=0.70×, mi355x=0.75×, rtx_pro_5000=0.25×, h100_sxm=0.70×, mi308x=0.65×, rtx5090=0.57×, rtx4090_48gb=0.45×, ascend_950pr=0.60×, l20=0.28×, ppu_m890l=0.85×, b300_sxm=1.40×, h200_sxm=0.70×, rtx_pro_6000=0.60×, ppu_m530=0.45×, ppu_m890p=1.00× |
| SM 架构版本 | 100 | 90 | 100 | 90 | 89 | 103 | 90 | 0 | 100 | 90 | 0 | 100 | 89 | 0 | 89 | 0 | 103 | 90 | 100 | 0 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 64 | 8 | 8 | 8 | 64 | 64 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 28 GB/s | 900 GB/s | 200 GB/s | 538 GB/s | 48 GB/s | 450 GB/s | 448 GB/s | 48 GB/s | 28 GB/s | 150 GB/s | 25 GB/s | 800 GB/s | 900 GB/s | 450 GB/s | 48 GB/s | 400 GB/s | 800 GB/s | h20=0.50×, gb200=1.00×, h20_96gb=0.50×, rtx4090=0.03×, gb300=1.00×, h800_sxm=0.22×, mi355x=0.60×, rtx_pro_5000=0.05×, h100_sxm=0.50×, mi308x=0.50×, rtx5090=0.05×, rtx4090_48gb=0.03×, ascend_950pr=0.17×, l20=0.03×, ppu_m890l=0.89×, b300_sxm=1.00×, h200_sxm=0.50×, rtx_pro_6000=0.05×, ppu_m530=0.44×, ppu_m890p=0.89× |
| 节点间单 GPU 带宽 | 100 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 800 GB/s | h20=0.50×, gb200=9.00×, h20_96gb=0.50×, rtx4090=0.50×, gb300=9.00×, h800_sxm=0.50×, mi355x=0.50×, rtx_pro_5000=0.50×, h100_sxm=0.50×, mi308x=0.50×, rtx5090=0.50×, rtx4090_48gb=0.50×, ascend_950pr=0.50×, l20=0.50×, ppu_m890l=8.00×, b300_sxm=1.00×, h200_sxm=0.50×, rtx_pro_6000=0.50×, ppu_m530=4.00×, ppu_m890p=8.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | pcie | nvswitch | nvswitch | fullmesh | pcie | nvswitch | fullmesh | pcie | pcie | fullmesh | pcie | icn_switch | nvswitch | nvswitch | pcie | icn_switch | icn_switch | — |
| PCIe 带宽 | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | h20=0.50×, gb200=0.50×, h20_96gb=0.50×, rtx4090=0.25×, gb300=0.50×, h800_sxm=0.50×, mi355x=0.50×, rtx_pro_5000=0.50×, h100_sxm=0.50×, mi308x=0.50×, rtx5090=0.50×, rtx4090_48gb=0.25×, ascend_950pr=0.50×, l20=0.25×, ppu_m890l=1.00×, b300_sxm=1.00×, h200_sxm=0.50×, rtx_pro_6000=0.50×, ppu_m530=1.00×, ppu_m890p=1.00× |

## 端到端对比

| 指标 | b200_sxm | h20 | gb200 | h20_96gb | rtx4090 | gb300 | h800_sxm | mi355x | rtx_pro_5000 | h100_sxm | mi308x | rtx5090 | rtx4090_48gb | ascend_950pr | l20 | ppu_m890l | b300_sxm | h200_sxm | rtx_pro_6000 | ppu_m530 | ppu_m890p | 对比(vs b200_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| TTFT | 139.954 ms | 2167.129 ms | 133.811 ms | 2167.129 ms | 1648.045 ms | 125.575 ms | 516.808 ms | 133.449 ms | 961.001 ms | 516.910 ms | 1580.661 ms | 671.453 ms | 1648.045 ms | 729.881 ms | 2053.410 ms | 543.962 ms | 131.325 ms | 422.311 ms | 661.495 ms | 827.530 ms | 515.889 ms | h20=15.48×, gb200=0.96×, h20_96gb=15.48×, rtx4090=11.78×, gb300=0.90×, h800_sxm=3.69×, mi355x=0.95×, rtx_pro_5000=6.87×, h100_sxm=3.69×, mi308x=11.29×, rtx5090=4.80×, rtx4090_48gb=11.78×, ascend_950pr=5.22×, l20=14.67×, ppu_m890l=3.89×, b300_sxm=0.94×, h200_sxm=3.02×, rtx_pro_6000=4.73×, ppu_m530=5.91×, ppu_m890p=3.69×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20=—, gb200=—, h20_96gb=—, rtx4090=—, gb300=—, h800_sxm=—, mi355x=—, rtx_pro_5000=—, h100_sxm=—, mi308x=—, rtx5090=—, rtx4090_48gb=—, ascend_950pr=—, l20=—, ppu_m890l=—, b300_sxm=—, h200_sxm=—, rtx_pro_6000=—, ppu_m530=—, ppu_m890p=—  (越低越好) |
| tokens/s/gpu | 7.145 | 0.461 | 7.473 | 0.461 | 0.607 | 7.963 | 1.935 | 7.494 | 1.041 | 1.935 | 0.633 | 1.489 | 0.607 | 1.370 | 0.487 | 1.838 | 7.615 | 2.368 | 1.512 | 1.208 | 1.938 | h20=0.06×, gb200=1.05×, h20_96gb=0.06×, rtx4090=0.08×, gb300=1.11×, h800_sxm=0.27×, mi355x=1.05×, rtx_pro_5000=0.15×, h100_sxm=0.27×, mi308x=0.09×, rtx5090=0.21×, rtx4090_48gb=0.08×, ascend_950pr=0.19×, l20=0.07×, ppu_m890l=0.26×, b300_sxm=1.07×, h200_sxm=0.33×, rtx_pro_6000=0.21×, ppu_m530=0.17×, ppu_m890p=0.27×  (越高越好) |
| Σ sol_math(SDK 口径) | 53.070 ms | 1348.731 ms | 47.763 ms | 1348.731 ms | 603.975 ms | 37.069 ms | 201.731 ms | 47.450 ms | 435.008 ms | 201.832 ms | 983.311 ms | 284.755 ms | 603.975 ms | 298.375 ms | 835.197 ms | 311.770 ms | 41.867 ms | 201.832 ms | 238.950 ms | 486.379 ms | 287.730 ms | h20=25.41×, gb200=0.90×, h20_96gb=25.41×, rtx4090=11.38×, gb300=0.70×, h800_sxm=3.80×, mi355x=0.89×, rtx_pro_5000=8.20×, h100_sxm=3.80×, mi308x=18.53×, rtx5090=5.37×, rtx4090_48gb=11.38×, ascend_950pr=5.62×, l20=15.74×, ppu_m890l=5.87×, b300_sxm=0.79×, h200_sxm=3.80×, rtx_pro_6000=4.50×, ppu_m530=9.16×, ppu_m890p=5.42×  (越低越好) |
| Σ sol_mem(SDK 口径) | 64.828 ms | 214.092 ms | 64.828 ms | 214.092 ms | 870.809 ms | 64.828 ms | 262.023 ms | 64.828 ms | 385.878 ms | 262.023 ms | 165.618 ms | 288.123 ms | 870.809 ms | 324.138 ms | 1015.944 ms | 152.535 ms | 64.828 ms | 182.870 ms | 324.747 ms | 216.092 ms | 152.535 ms | h20=3.30×, gb200=1.00×, h20_96gb=3.30×, rtx4090=13.43×, gb300=1.00×, h800_sxm=4.04×, mi355x=1.00×, rtx_pro_5000=5.95×, h100_sxm=4.04×, mi308x=2.55×, rtx5090=4.44×, rtx4090_48gb=13.43×, ascend_950pr=5.00×, l20=15.67×, ppu_m890l=2.35×, b300_sxm=1.00×, h200_sxm=2.82×, rtx_pro_6000=5.01×, ppu_m530=3.33×, ppu_m890p=2.35×  (越低越好) |
| MFU | 37.92 % | 62.24 % | 35.69 % | 62.24 % | 36.65 % | 29.52 % | 39.03 % | 35.56 % | 45.27 % | 39.05 % | 62.21 % | 42.41 % | 36.65 % | 40.88 % | 40.67 % | 57.31 % | 31.88 % | 47.79 % | 36.12 % | 58.77 % | 55.77 % | h20=1.64×, gb200=0.94×, h20_96gb=1.64×, rtx4090=0.97×, gb300=0.78×, h800_sxm=1.03×, mi355x=0.94×, rtx_pro_5000=1.19×, h100_sxm=1.03×, mi308x=1.64×, rtx5090=1.12×, rtx4090_48gb=0.97×, ascend_950pr=1.08×, l20=1.07×, ppu_m890l=1.51×, b300_sxm=0.84×, h200_sxm=1.26×, rtx_pro_6000=0.95×, ppu_m530=1.55×, ppu_m890p=1.47×  (越高越好) |
| MBU | 46.32 % | 9.88 % | 48.45 % | 9.88 % | 52.84 % | 51.62 % | 50.70 % | 48.58 % | 40.15 % | 50.69 % | 10.48 % | 42.91 % | 52.84 % | 44.41 % | 49.48 % | 28.04 % | 49.36 % | 43.30 % | 49.09 % | 26.11 % | 29.57 % | h20=0.21×, gb200=1.05×, h20_96gb=0.21×, rtx4090=1.14×, gb300=1.11×, h800_sxm=1.09×, mi355x=1.05×, rtx_pro_5000=0.87×, h100_sxm=1.09×, mi308x=0.23×, rtx5090=0.93×, rtx4090_48gb=1.14×, ascend_950pr=0.96×, l20=1.07×, ppu_m890l=0.61×, b300_sxm=1.07×, h200_sxm=0.93×, rtx_pro_6000=1.06×, ppu_m530=0.56×, ppu_m890p=0.64×  (越高越好) |
| 显存合计 / 容量 | 406.7 / 180 GiB (❌ OOM) | 715.0 / 141 GiB (❌ OOM) | 406.7 / 185 GiB (❌ OOM) | 715.0 / 96 GiB (❌ OOM) | 715.0 / 24 GiB (❌ OOM) | 406.7 / 278 GiB (❌ OOM) | 715.0 / 80 GiB (❌ OOM) | 406.7 / 288 GiB (❌ OOM) | 406.7 / 72 GiB (❌ OOM) | 715.0 / 80 GiB (❌ OOM) | 715.0 / 192 GiB (❌ OOM) | 406.7 / 32 GiB (❌ OOM) | 715.0 / 48 GiB (❌ OOM) | 406.7 / 128 GiB (❌ OOM) | 715.0 / 48 GiB (❌ OOM) | 406.7 / 96 GiB (❌ OOM) | 406.7 / 288 GiB (❌ OOM) | 715.0 / 141 GiB (❌ OOM) | 406.7 / 96 GiB (❌ OOM) | 406.7 / 64 GiB (❌ OOM) | 406.7 / 144 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | b200_sxm | h20 | gb200 | h20_96gb | rtx4090 | gb300 | h800_sxm | mi355x | rtx_pro_5000 | h100_sxm | mi308x | rtx5090 | rtx4090_48gb | ascend_950pr | l20 | ppu_m890l | b300_sxm | h200_sxm | rtx_pro_6000 | ppu_m530 | ppu_m890p | 差值(vs b200_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 58.156 ms | 1251.762 ms | 52.340 ms | 1251.762 ms | 560.547 ms | 45.086 ms | 187.227 ms | 51.997 ms | 476.687 ms | 187.321 ms | 912.615 ms | 312.138 ms | 560.547 ms | 327.127 ms | 775.150 ms | 341.647 ms | 50.556 ms | 187.321 ms | 261.701 ms | 532.997 ms | 315.303 ms | +1193.606 ms | 21.52× |
| MoE 计算 | 70.293 ms | 795.784 ms | 70.293 ms | 795.784 ms | 991.782 ms | 70.293 ms | 298.423 ms | 70.293 ms | 418.408 ms | 298.423 ms | 580.178 ms | 312.411 ms | 991.782 ms | 351.463 ms | 1157.079 ms | 165.394 ms | 70.293 ms | 208.274 ms | 352.123 ms | 239.870 ms | 165.394 ms | +725.492 ms | 11.32× |
| GEMM | 5.401 ms | 108.343 ms | 5.074 ms | 108.343 ms | 52.162 ms | 4.093 ms | 17.560 ms | 5.055 ms | 33.064 ms | 17.568 ms | 79.015 ms | 22.203 ms | 52.162 ms | 23.591 ms | 70.485 ms | 23.512 ms | 4.373 ms | 17.012 ms | 19.920 ms | 35.962 ms | 21.783 ms | +102.941 ms | 20.06× |
| Elementwise / Norm | 6.104 ms | 11.240 ms | 6.104 ms | 11.240 ms | 43.555 ms | 6.104 ms | 13.598 ms | 6.104 ms | 32.842 ms | 13.598 ms | 8.854 ms | 24.701 ms | 43.555 ms | 27.700 ms | 50.696 ms | 13.409 ms | 6.104 ms | 9.703 ms | 27.751 ms | 18.702 ms | 13.409 ms | +5.136 ms | 1.84× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.5**,`b200_sxm` = **7.1**,后者高 **15.50×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| Attention | 1251.762  (57.8%) | 58.156  (41.6%) |
| MoE 计算 | 795.784  (36.7%) | 70.293  (50.2%) |
| GEMM | 108.343  (5.0%) | 5.401  (3.9%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **1251.76 ms**,占 58%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b200_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 19030.16 ms(省 -17778.40 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **795.78 ms**,占 37%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b200_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 12098.07 ms(省 -11302.29 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 139.954 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 7.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 53.070 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 64.828 ms |
| MFU(Σ sol_math / 每步实测) | 37.92% |
| MBU(Σ sol_mem / 每步实测)  | 46.32% |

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
| MoE 计算 | 70.293 | 50.2% | 1 |
| Attention | 58.156 | 41.6% | 1 |
| Elementwise / Norm | 6.104 | 4.4% | 4 |
| GEMM | 5.401 | 3.9% | 4 |
| **合计** | **139.954** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.575281` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.728826` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.728826` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.575281` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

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
| TTFT(单请求 prefill) | 2167.129 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1348.731 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 214.092 ms |
| MFU(Σ sol_math / 每步实测) | 62.24% |
| MBU(Σ sol_mem / 每步实测)  | 9.88% |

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
| Attention | 1251.762 | 57.8% | 1 |
| MoE 计算 | 795.784 | 36.7% | 1 |
| GEMM | 108.343 | 5.0% | 4 |
| Elementwise / Norm | 11.240 | 0.5% | 4 |
| **合计** | **2167.129** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.666558` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.761869` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.761869` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.666558` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 133.811 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 7.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 47.763 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 64.828 ms |
| MFU(Σ sol_math / 每步实测) | 35.69% |
| MBU(Σ sol_mem / 每步实测)  | 48.45% |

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
| MoE 计算 | 70.293 | 52.5% | 1 |
| Attention | 52.340 | 39.1% | 1 |
| Elementwise / Norm | 6.104 | 4.6% | 4 |
| GEMM | 5.074 | 3.8% | 4 |
| **合计** | **133.811** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.575281` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.728826` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.728826` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.575281` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 2167.129 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1348.731 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 214.092 ms |
| MFU(Σ sol_math / 每步实测) | 62.24% |
| MBU(Σ sol_mem / 每步实测)  | 9.88% |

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
| Attention | 1251.762 | 57.8% | 1 |
| MoE 计算 | 795.784 | 36.7% | 1 |
| GEMM | 108.343 | 5.0% | 4 |
| Elementwise / Norm | 11.240 | 0.5% | 4 |
| **合计** | **2167.129** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.666558` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.761869` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.761869` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.666558` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 1648.045 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 603.975 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 870.809 ms |
| MFU(Σ sol_math / 每步实测) | 36.65% |
| MBU(Σ sol_mem / 每步实测)  | 52.84% |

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
| MoE 计算 | 991.782 | 60.2% | 1 |
| Attention | 560.547 | 34.0% | 1 |
| GEMM | 52.162 | 3.2% | 4 |
| Elementwise / Norm | 43.555 | 2.6% | 4 |
| **合计** | **1648.045** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.762472` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.790276` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.790276` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.762472` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 125.575 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 8.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 37.069 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 64.828 ms |
| MFU(Σ sol_math / 每步实测) | 29.52% |
| MBU(Σ sol_mem / 每步实测)  | 51.62% |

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
| MoE 计算 | 70.293 | 56.0% | 1 |
| Attention | 45.086 | 35.9% | 1 |
| Elementwise / Norm | 6.104 | 4.9% | 4 |
| GEMM | 4.093 | 3.3% | 4 |
| **合计** | **125.575** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.575281` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.728826` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.728826` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.575281` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 516.808 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 201.731 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 262.023 ms |
| MFU(Σ sol_math / 每步实测) | 39.03% |
| MBU(Σ sol_mem / 每步实测)  | 50.70% |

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
| MoE 计算 | 298.423 | 57.7% | 1 |
| Attention | 187.227 | 36.2% | 1 |
| GEMM | 17.560 | 3.4% | 4 |
| Elementwise / Norm | 13.598 | 2.6% | 4 |
| **合计** | **516.808** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.687537` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.76857` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.76857` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.687537` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 133.449 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 7.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 47.450 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 64.828 ms |
| MFU(Σ sol_math / 每步实测) | 35.56% |
| MBU(Σ sol_mem / 每步实测)  | 48.58% |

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
| MoE 计算 | 70.293 | 52.7% | 1 |
| Attention | 51.997 | 39.0% | 1 |
| Elementwise / Norm | 6.104 | 4.6% | 4 |
| GEMM | 5.055 | 3.8% | 4 |
| **合计** | **133.449** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.575281` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.728826` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.728826` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.575281` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 961.001 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 435.008 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 385.878 ms |
| MFU(Σ sol_math / 每步实测) | 45.27% |
| MBU(Σ sol_mem / 每步实测)  | 40.15% |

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
| Attention | 476.687 | 49.6% | 1 |
| MoE 计算 | 418.408 | 43.5% | 1 |
| GEMM | 33.064 | 3.4% | 4 |
| Elementwise / Norm | 32.842 | 3.4% | 4 |
| **合计** | **961.001** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.750733` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.787087` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.787087` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.750733` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 516.910 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 201.832 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 262.023 ms |
| MFU(Σ sol_math / 每步实测) | 39.05% |
| MBU(Σ sol_mem / 每步实测)  | 50.69% |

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
| MoE 计算 | 298.423 | 57.7% | 1 |
| Attention | 187.321 | 36.2% | 1 |
| GEMM | 17.568 | 3.4% | 4 |
| Elementwise / Norm | 13.598 | 2.6% | 4 |
| **合计** | **516.910** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.687537` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.76857` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.76857` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.687537` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 1580.661 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 983.311 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 165.618 ms |
| MFU(Σ sol_math / 每步实测) | 62.21% |
| MBU(Σ sol_mem / 每步实测)  | 10.48% |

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
| Attention | 912.615 | 57.7% | 1 |
| MoE 计算 | 580.178 | 36.7% | 1 |
| GEMM | 79.015 | 5.0% | 4 |
| Elementwise / Norm | 8.854 | 0.6% | 4 |
| **合计** | **1580.661** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.635531` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.751387` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.751387` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.635531` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 671.453 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 284.755 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 288.123 ms |
| MFU(Σ sol_math / 每步实测) | 42.41% |
| MBU(Σ sol_mem / 每步实测)  | 42.91% |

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
| MoE 计算 | 312.411 | 46.5% | 1 |
| Attention | 312.138 | 46.5% | 1 |
| Elementwise / Norm | 24.701 | 3.7% | 4 |
| GEMM | 22.203 | 3.3% | 4 |
| **合计** | **671.453** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.735368` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.7828` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.7828` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.735368` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 1648.045 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 603.975 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 870.809 ms |
| MFU(Σ sol_math / 每步实测) | 36.65% |
| MBU(Σ sol_mem / 每步实测)  | 52.84% |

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
| MoE 计算 | 991.782 | 60.2% | 1 |
| Attention | 560.547 | 34.0% | 1 |
| GEMM | 52.162 | 3.2% | 4 |
| Elementwise / Norm | 43.555 | 2.6% | 4 |
| **合计** | **1648.045** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.762472` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.790276` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.790276` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.762472` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 729.881 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 298.375 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 324.138 ms |
| MFU(Σ sol_math / 每步实测) | 40.88% |
| MBU(Σ sol_mem / 每步实测)  | 44.41% |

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
| MoE 计算 | 351.463 | 48.2% | 1 |
| Attention | 327.127 | 44.8% | 1 |
| Elementwise / Norm | 27.700 | 3.8% | 4 |
| GEMM | 23.591 | 3.2% | 4 |
| **合计** | **729.881** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.742029` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.784674` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.784674` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.742029` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 2053.410 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 835.197 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1015.944 ms |
| MFU(Σ sol_math / 每步实测) | 40.67% |
| MBU(Σ sol_mem / 每步实测)  | 49.48% |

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
| MoE 计算 | 1157.079 | 56.3% | 1 |
| Attention | 775.150 | 37.7% | 1 |
| GEMM | 70.485 | 3.4% | 4 |
| Elementwise / Norm | 50.696 | 2.5% | 4 |
| **合计** | **2053.410** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767616` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791651` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.791651` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.767616` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 383 TFLOPS |
| FP8 TFLOPS | 766 TFLOPS |
| FP4 TFLOPS | 1532 TFLOPS |
| TDP | 850 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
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
| TTFT(单请求 prefill) | 543.962 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 311.770 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 152.535 ms |
| MFU(Σ sol_math / 每步实测) | 57.31% |
| MBU(Σ sol_mem / 每步实测)  | 28.04% |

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
| Attention | 341.647 | 62.8% | 1 |
| MoE 计算 | 165.394 | 30.4% | 1 |
| GEMM | 23.512 | 4.3% | 4 |
| Elementwise / Norm | 13.409 | 2.5% | 4 |
| **合计** | **543.962** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,532,000,000,000,000` |
| `indexer_fp8_tc_flops` | `766,000,000,000,000` |
| `attn_tc_flops` | `766,000,000,000,000` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.686097` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.76812` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.76812` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.686097` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 131.325 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 7.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 41.867 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 64.828 ms |
| MFU(Σ sol_math / 每步实测) | 31.88% |
| MBU(Σ sol_mem / 每步实测)  | 49.36% |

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
| MoE 计算 | 70.293 | 53.5% | 1 |
| Attention | 50.556 | 38.5% | 1 |
| Elementwise / Norm | 6.104 | 4.6% | 4 |
| GEMM | 4.373 | 3.3% | 4 |
| **合计** | **131.325** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.575281` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.728826` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.728826` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.575281` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 422.311 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 201.832 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 182.870 ms |
| MFU(Σ sol_math / 每步实测) | 47.79% |
| MBU(Σ sol_mem / 每步实测)  | 43.30% |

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
| MoE 计算 | 208.274 | 49.3% | 1 |
| Attention | 187.321 | 44.4% | 1 |
| GEMM | 17.012 | 4.0% | 4 |
| Elementwise / Norm | 9.703 | 2.3% | 4 |
| **合计** | **422.311** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.648101` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.75572` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.75572` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.648101` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 661.495 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 238.950 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 324.747 ms |
| MFU(Σ sol_math / 每步实测) | 36.12% |
| MBU(Σ sol_mem / 每步实测)  | 49.09% |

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
| MoE 计算 | 352.123 | 53.2% | 1 |
| Attention | 261.701 | 39.6% | 1 |
| Elementwise / Norm | 27.751 | 4.2% | 4 |
| GEMM | 19.920 | 3.0% | 4 |
| **合计** | **661.495** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.74213` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.784703` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.784703` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.74213` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 64 GiB |
| HBM 带宽 | 2.4 TB/s |
| BF16/FP16 TFLOPS | 246 TFLOPS |
| FP8 TFLOPS | 491 TFLOPS |
| FP4 TFLOPS | 982 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 400 GB/s |
| 节点间单 GPU 带宽 | 400 GB/s |
| 互联拓扑 | icn_switch |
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
| TTFT(单请求 prefill) | 827.530 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 486.379 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 216.092 ms |
| MFU(Σ sol_math / 每步实测) | 58.77% |
| MBU(Σ sol_mem / 每步实测)  | 26.11% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 64.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 532.997 | 64.4% | 1 |
| MoE 计算 | 239.870 | 29.0% | 1 |
| GEMM | 35.962 | 4.3% | 4 |
| Elementwise / Norm | 18.702 | 2.3% | 4 |
| **合计** | **827.530** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `982,000,000,000,000` |
| `indexer_fp8_tc_flops` | `491,000,000,000,000` |
| `attn_tc_flops` | `491,000,000,000,000` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.716084` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.77723` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.77723` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.716084` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 144 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 415 TFLOPS |
| FP8 TFLOPS | 830 TFLOPS |
| FP4 TFLOPS | 1660 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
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
| TTFT(单请求 prefill) | 515.889 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 287.730 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 152.535 ms |
| MFU(Σ sol_math / 每步实测) | 55.77% |
| MBU(Σ sol_mem / 每步实测)  | 29.57% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.22 |
| 激活 activations  | 2.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.72** / 144.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 315.303 | 61.1% | 1 |
| MoE 计算 | 165.394 | 32.1% | 1 |
| GEMM | 21.783 | 4.2% | 4 |
| Elementwise / Norm | 13.409 | 2.6% | 4 |
| **合计** | **515.889** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,660,000,000,000,000` |
| `indexer_fp8_tc_flops` | `830,000,000,000,000` |
| `attn_tc_flops` | `830,000,000,000,000` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.686097` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.76812` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.76812` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.686097` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | b200_sxm | h20_96gb | h20 | h200_sxm | gb300 | gb200 | l20 | ascend_950pr | b300_sxm | h100_sxm | h800_sxm | rtx_pro_5000 | rtx5090 | rtx4090 | ppu_m530 | ppu_m890p | rtx4090_48gb | rtx_pro_6000 | mi308x | mi355x | ppu_m890l | 对比(vs b200_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 180 GiB | 96 GiB | 141 GiB | 141 GiB | 278 GiB | 185 GiB | 48 GiB | 128 GiB | 288 GiB | 80 GiB | 80 GiB | 72 GiB | 32 GiB | 24 GiB | 64 GiB | 144 GiB | 48 GiB | 96 GiB | 192 GiB | 288 GiB | 96 GiB | h20_96gb=0.53×, h20=0.78×, h200_sxm=0.78×, gb300=1.54×, gb200=1.03×, l20=0.27×, ascend_950pr=0.71×, b300_sxm=1.60×, h100_sxm=0.44×, h800_sxm=0.44×, rtx_pro_5000=0.40×, rtx5090=0.18×, rtx4090=0.13×, ppu_m530=0.36×, ppu_m890p=0.80×, rtx4090_48gb=0.27×, rtx_pro_6000=0.53×, mi308x=1.07×, mi355x=1.60×, ppu_m890l=0.53× |
| HBM 带宽 | 8.0 TB/s | 4.1 TB/s | 4.1 TB/s | 4.8 TB/s | 8.0 TB/s | 8.0 TB/s | 0.9 TB/s | 1.6 TB/s | 8.0 TB/s | 3.4 TB/s | 3.4 TB/s | 1.3 TB/s | 1.8 TB/s | 1.0 TB/s | 2.4 TB/s | 3.4 TB/s | 1.0 TB/s | 1.6 TB/s | 5.3 TB/s | 8.0 TB/s | 3.4 TB/s | h20_96gb=0.51×, h20=0.51×, h200_sxm=0.60×, gb300=1.00×, gb200=1.00×, l20=0.11×, ascend_950pr=0.20×, b300_sxm=1.00×, h100_sxm=0.42×, h800_sxm=0.42×, rtx_pro_5000=0.17×, rtx5090=0.23×, rtx4090=0.13×, ppu_m530=0.30×, ppu_m890p=0.42×, rtx4090_48gb=0.13×, rtx_pro_6000=0.20×, mi308x=0.66×, mi355x=1.00×, ppu_m890l=0.42× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 148 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 239 TFLOPS | 425 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 989 TFLOPS | 274 TFLOPS | 419 TFLOPS | 330 TFLOPS | 246 TFLOPS | 415 TFLOPS | 330 TFLOPS | 468 TFLOPS | 203 TFLOPS | 2517 TFLOPS | 383 TFLOPS | h20_96gb=0.07×, h20=0.07×, h200_sxm=0.44×, gb300=1.11×, gb200=1.11×, l20=0.11×, ascend_950pr=0.19×, b300_sxm=1.00×, h100_sxm=0.44×, h800_sxm=0.44×, rtx_pro_5000=0.12×, rtx5090=0.19×, rtx4090=0.15×, ppu_m530=0.11×, ppu_m890p=0.18×, rtx4090_48gb=0.15×, rtx_pro_6000=0.21×, mi308x=0.09×, mi355x=1.12×, ppu_m890l=0.17× |
| FP8 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 478 TFLOPS | 800 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 1979 TFLOPS | 549 TFLOPS | 838 TFLOPS | 661 TFLOPS | 491 TFLOPS | 830 TFLOPS | 661 TFLOPS | 1000 TFLOPS | 406 TFLOPS | 5033 TFLOPS | 766 TFLOPS | h20_96gb=0.07×, h20=0.07×, h200_sxm=0.44×, gb300=1.11×, gb200=1.11×, l20=0.11×, ascend_950pr=0.18×, b300_sxm=1.00×, h100_sxm=0.44×, h800_sxm=0.44×, rtx_pro_5000=0.12×, rtx5090=0.19×, rtx4090=0.15×, ppu_m530=0.11×, ppu_m890p=0.18×, rtx4090_48gb=0.15×, rtx_pro_6000=0.22×, mi308x=0.09×, mi355x=1.12×, ppu_m890l=0.17× |
| FP4 TFLOPS | 9000 TFLOPS | — | — | — | 15000 TFLOPS | 10000 TFLOPS | — | 1600 TFLOPS | 13125 TFLOPS | — | — | 1098 TFLOPS | 1678 TFLOPS | — | 982 TFLOPS | 1660 TFLOPS | — | 2000 TFLOPS | — | 10066 TFLOPS | 1532 TFLOPS | h20_96gb=—, h20=—, h200_sxm=—, gb300=1.67×, gb200=1.11×, l20=—, ascend_950pr=0.18×, b300_sxm=1.46×, h100_sxm=—, h800_sxm=—, rtx_pro_5000=0.12×, rtx5090=0.19×, rtx4090=—, ppu_m530=0.11×, ppu_m890p=0.18×, rtx4090_48gb=—, rtx_pro_6000=0.22×, mi308x=—, mi355x=1.12×, ppu_m890l=0.17× |
| TDP | 1000 W | 500 W | 400 W | 700 W | 1400 W | 1200 W | 275 W | 600 W | 1400 W | 700 W | 700 W | 250 W | 575 W | 450 W | 450 W | 1000 W | 450 W | 600 W | 650 W | 750 W | 850 W | h20_96gb=0.50×, h20=0.40×, h200_sxm=0.70×, gb300=1.40×, gb200=1.20×, l20=0.28×, ascend_950pr=0.60×, b300_sxm=1.40×, h100_sxm=0.70×, h800_sxm=0.70×, rtx_pro_5000=0.25×, rtx5090=0.57×, rtx4090=0.45×, ppu_m530=0.45×, ppu_m890p=1.00×, rtx4090_48gb=0.45×, rtx_pro_6000=0.60×, mi308x=0.65×, mi355x=0.75×, ppu_m890l=0.85× |
| SM 架构版本 | 100 | 90 | 90 | 90 | 103 | 100 | 89 | 0 | 103 | 90 | 90 | 100 | 100 | 89 | 0 | 0 | 89 | 100 | 0 | 0 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 64 | 8 | 8 | 8 | 8 | 64 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 450 GB/s | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 25 GB/s | 150 GB/s | 900 GB/s | 450 GB/s | 200 GB/s | 48 GB/s | 48 GB/s | 28 GB/s | 400 GB/s | 800 GB/s | 28 GB/s | 48 GB/s | 448 GB/s | 538 GB/s | 800 GB/s | h20_96gb=0.50×, h20=0.50×, h200_sxm=0.50×, gb300=1.00×, gb200=1.00×, l20=0.03×, ascend_950pr=0.17×, b300_sxm=1.00×, h100_sxm=0.50×, h800_sxm=0.22×, rtx_pro_5000=0.05×, rtx5090=0.05×, rtx4090=0.03×, ppu_m530=0.44×, ppu_m890p=0.89×, rtx4090_48gb=0.03×, rtx_pro_6000=0.05×, mi308x=0.50×, mi355x=0.60×, ppu_m890l=0.89× |
| 节点间单 GPU 带宽 | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | h20_96gb=0.50×, h20=0.50×, h200_sxm=0.50×, gb300=9.00×, gb200=9.00×, l20=0.50×, ascend_950pr=0.50×, b300_sxm=1.00×, h100_sxm=0.50×, h800_sxm=0.50×, rtx_pro_5000=0.50×, rtx5090=0.50×, rtx4090=0.50×, ppu_m530=4.00×, ppu_m890p=8.00×, rtx4090_48gb=0.50×, rtx_pro_6000=0.50×, mi308x=0.50×, mi355x=0.50×, ppu_m890l=8.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | fullmesh | nvswitch | nvswitch | nvswitch | pcie | pcie | pcie | icn_switch | icn_switch | pcie | pcie | fullmesh | fullmesh | icn_switch | — |
| PCIe 带宽 | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | h20_96gb=0.50×, h20=0.50×, h200_sxm=0.50×, gb300=0.50×, gb200=0.50×, l20=0.25×, ascend_950pr=0.50×, b300_sxm=1.00×, h100_sxm=0.50×, h800_sxm=0.50×, rtx_pro_5000=0.50×, rtx5090=0.50×, rtx4090=0.25×, ppu_m530=1.00×, ppu_m890p=1.00×, rtx4090_48gb=0.25×, rtx_pro_6000=0.50×, mi308x=0.50×, mi355x=0.50×, ppu_m890l=1.00× |

## 端到端对比

| 指标 | b200_sxm | h20_96gb | h20 | h200_sxm | gb300 | gb200 | l20 | ascend_950pr | b300_sxm | h100_sxm | h800_sxm | rtx_pro_5000 | rtx5090 | rtx4090 | ppu_m530 | ppu_m890p | rtx4090_48gb | rtx_pro_6000 | mi308x | mi355x | ppu_m890l | 对比(vs b200_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| TTFT | 1075.317 ms | 22273.356 ms | 22273.356 ms | 3393.505 ms | 844.004 ms | 972.707 ms | 14148.621 ms | 6015.070 ms | 940.485 ms | 3426.967 ms | 3425.294 ms | 8705.978 ms | 5724.709 ms | 10291.923 ms | 9589.665 ms | 5689.830 ms | 10291.923 ms | 4861.173 ms | 16242.672 ms | 966.652 ms | 6156.612 ms | h20_96gb=20.71×, h20=20.71×, h200_sxm=3.16×, gb300=0.78×, gb200=0.90×, l20=13.16×, ascend_950pr=5.59×, b300_sxm=0.87×, h100_sxm=3.19×, h800_sxm=3.19×, rtx_pro_5000=8.10×, rtx5090=5.32×, rtx4090=9.57×, ppu_m530=8.92×, ppu_m890p=5.29×, rtx4090_48gb=9.57×, rtx_pro_6000=4.52×, mi308x=15.11×, mi355x=0.90×, ppu_m890l=5.73×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20_96gb=—, h20=—, h200_sxm=—, gb300=—, gb200=—, l20=—, ascend_950pr=—, b300_sxm=—, h100_sxm=—, h800_sxm=—, rtx_pro_5000=—, rtx5090=—, rtx4090=—, ppu_m530=—, ppu_m890p=—, rtx4090_48gb=—, rtx_pro_6000=—, mi308x=—, mi355x=—, ppu_m890l=—  (越低越好) |
| tokens/s/gpu | 0.930 | 0.045 | 0.045 | 0.295 | 1.185 | 1.028 | 0.071 | 0.166 | 1.063 | 0.292 | 0.292 | 0.115 | 0.175 | 0.097 | 0.104 | 0.176 | 0.097 | 0.206 | 0.062 | 1.034 | 0.162 | h20_96gb=0.05×, h20=0.05×, h200_sxm=0.32×, gb300=1.27×, gb200=1.11×, l20=0.08×, ascend_950pr=0.18×, b300_sxm=1.14×, h100_sxm=0.31×, h800_sxm=0.31×, rtx_pro_5000=0.12×, rtx5090=0.19×, rtx4090=0.10×, ppu_m530=0.11×, ppu_m890p=0.19×, rtx4090_48gb=0.10×, rtx_pro_6000=0.22×, mi308x=0.07×, mi355x=1.11×, ppu_m890l=0.17×  (越高越好) |
| Σ sol_math(SDK 口径) | 587.202 ms | 13262.421 ms | 13262.421 ms | 1984.670 ms | 442.930 ms | 528.482 ms | 8212.713 ms | 3301.856 ms | 497.577 ms | 1984.670 ms | 1983.671 ms | 4813.182 ms | 3151.407 ms | 5939.033 ms | 5381.622 ms | 3183.625 ms | 5939.033 ms | 2643.482 ms | 9669.154 ms | 525.016 ms | 3449.619 ms | h20_96gb=22.59×, h20=22.59×, h200_sxm=3.38×, gb300=0.75×, gb200=0.90×, l20=13.99×, ascend_950pr=5.62×, b300_sxm=0.85×, h100_sxm=3.38×, h800_sxm=3.38×, rtx_pro_5000=8.20×, rtx5090=5.37×, rtx4090=10.11×, ppu_m530=9.16×, ppu_m890p=5.42×, rtx4090_48gb=10.11×, rtx_pro_6000=4.50×, mi308x=16.47×, mi355x=0.89×, ppu_m890l=5.87×  (越低越好) |
| Σ sol_mem(SDK 口径) | 133.012 ms | 385.795 ms | 385.795 ms | 329.533 ms | 133.012 ms | 133.012 ms | 1830.742 ms | 665.062 ms | 133.012 ms | 472.167 ms | 472.167 ms | 791.741 ms | 591.167 ms | 1569.207 ms | 443.375 ms | 312.971 ms | 1569.207 ms | 666.312 ms | 298.445 ms | 133.012 ms | 312.971 ms | h20_96gb=2.90×, h20=2.90×, h200_sxm=2.48×, gb300=1.00×, gb200=1.00×, l20=13.76×, ascend_950pr=5.00×, b300_sxm=1.00×, h100_sxm=3.55×, h800_sxm=3.55×, rtx_pro_5000=5.95×, rtx5090=4.44×, rtx4090=11.80×, ppu_m530=3.33×, ppu_m890p=2.35×, rtx4090_48gb=11.80×, rtx_pro_6000=5.01×, mi308x=2.24×, mi355x=1.00×, ppu_m890l=2.35×  (越低越好) |
| MFU | 54.61 % | 59.54 % | 59.54 % | 58.48 % | 52.48 % | 54.33 % | 58.05 % | 54.89 % | 52.91 % | 57.91 % | 57.91 % | 55.29 % | 55.05 % | 57.71 % | 56.12 % | 55.95 % | 57.71 % | 54.38 % | 59.53 % | 54.31 % | 56.03 % | h20_96gb=1.09×, h20=1.09×, h200_sxm=1.07×, gb300=0.96×, gb200=0.99×, l20=1.06×, ascend_950pr=1.01×, b300_sxm=0.97×, h100_sxm=1.06×, h800_sxm=1.06×, rtx_pro_5000=1.01×, rtx5090=1.01×, rtx4090=1.06×, ppu_m530=1.03×, ppu_m890p=1.02×, rtx4090_48gb=1.06×, rtx_pro_6000=1.00×, mi308x=1.09×, mi355x=0.99×, ppu_m890l=1.03×  (越高越好) |
| MBU | 12.37 % | 1.73 % | 1.73 % | 9.71 % | 15.76 % | 13.67 % | 12.94 % | 11.06 % | 14.14 % | 13.78 % | 13.78 % | 9.09 % | 10.33 % | 15.25 % | 4.62 % | 5.50 % | 15.25 % | 13.71 % | 1.84 % | 13.76 % | 5.08 % | h20_96gb=0.14×, h20=0.14×, h200_sxm=0.79×, gb300=1.27×, gb200=1.11×, l20=1.05×, ascend_950pr=0.89×, b300_sxm=1.14×, h100_sxm=1.11×, h800_sxm=1.11×, rtx_pro_5000=0.74×, rtx5090=0.83×, rtx4090=1.23×, ppu_m530=0.37×, ppu_m890p=0.44×, rtx4090_48gb=1.23×, rtx_pro_6000=1.11×, mi308x=0.15×, mi355x=1.11×, ppu_m890l=0.41×  (越高越好) |
| 显存合计 / 容量 | 423.0 / 180 GiB (❌ OOM) | 731.4 / 96 GiB (❌ OOM) | 731.4 / 141 GiB (❌ OOM) | 731.4 / 141 GiB (❌ OOM) | 423.0 / 278 GiB (❌ OOM) | 423.0 / 185 GiB (❌ OOM) | 731.4 / 48 GiB (❌ OOM) | 423.0 / 128 GiB (❌ OOM) | 423.0 / 288 GiB (❌ OOM) | 731.4 / 80 GiB (❌ OOM) | 731.4 / 80 GiB (❌ OOM) | 423.0 / 72 GiB (❌ OOM) | 423.0 / 32 GiB (❌ OOM) | 731.4 / 24 GiB (❌ OOM) | 423.0 / 64 GiB (❌ OOM) | 423.0 / 144 GiB (❌ OOM) | 731.4 / 48 GiB (❌ OOM) | 423.0 / 96 GiB (❌ OOM) | 731.4 / 192 GiB (❌ OOM) | 423.0 / 288 GiB (❌ OOM) | 423.0 / 96 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | b200_sxm | h20_96gb | h20 | h200_sxm | gb300 | gb200 | l20 | ascend_950pr | b300_sxm | h100_sxm | h800_sxm | rtx_pro_5000 | rtx5090 | rtx4090 | ppu_m530 | ppu_m890p | rtx4090_48gb | rtx_pro_6000 | mi308x | mi355x | ppu_m890l | 差值(vs b200_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 790.539 ms | 14959.420 ms | 14959.420 ms | 2238.619 ms | 653.448 ms | 711.485 ms | 9263.574 ms | 4446.784 ms | 729.738 ms | 2238.619 ms | 2237.488 ms | 6479.831 ms | 4243.902 ms | 6698.924 ms | 7245.269 ms | 4286.057 ms | 6698.924 ms | 3557.427 ms | 10906.375 ms | 706.820 ms | 4644.161 ms | +14168.881 ms | 18.92× |
| MoE 计算 | 209.380 ms | 6366.273 ms | 6366.273 ms | 952.688 ms | 125.628 ms | 188.442 ms | 3942.295 ms | 1177.761 ms | 143.575 ms | 952.688 ms | 952.207 ms | 1716.227 ms | 1123.014 ms | 2850.858 ms | 1918.958 ms | 1135.191 ms | 2850.858 ms | 942.208 ms | 4641.421 ms | 187.206 ms | 1230.037 ms | +6156.894 ms | 30.41× |
| GEMM | 31.500 ms | 862.680 ms | 862.680 ms | 129.506 ms | 21.031 ms | 28.883 ms | 542.118 ms | 173.859 ms | 23.275 ms | 131.809 ms | 131.749 ms | 252.119 ms | 165.123 ms | 398.641 ms | 280.758 ms | 166.248 ms | 398.641 ms | 144.465 ms | 628.975 ms | 28.729 ms | 180.080 ms | +831.180 ms | 27.39× |
| Elementwise / Norm | 43.897 ms | 84.983 ms | 84.983 ms | 72.692 ms | 43.897 ms | 43.897 ms | 400.634 ms | 216.667 ms | 43.897 ms | 103.851 ms | 103.851 ms | 257.802 ms | 192.671 ms | 343.501 ms | 144.679 ms | 102.334 ms | 343.501 ms | 217.072 ms | 65.901 ms | 43.897 ms | 102.334 ms | +41.085 ms | 1.94× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **0.0**,`b200_sxm` = **0.9**,后者高 **20.67×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TTFT?

| 算子大类 | `h20_96gb` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| Attention | 14959.420  (67.2%) | 790.539  (73.5%) |
| MoE 计算 | 6366.273  (28.6%) | 209.380  (19.5%) |
| GEMM | 862.680  (3.9%) | 31.500  (2.9%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **14959.42 ms**,占 67%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 4.500e+15,`b200_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20_96gb` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 227423.62 ms(省 -212464.20 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20_96gb` 耗 **6366.27 ms**,占 29%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 4.500e+15,`b200_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20_96gb` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 96784.56 ms(省 -90418.29 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1075.317 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 587.202 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 133.012 ms |
| MFU(Σ sol_math / 每步实测) | 54.61% |
| MBU(Σ sol_mem / 每步实测)  | 12.37% |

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
| Attention | 790.539 | 73.5% | 1 |
| MoE 计算 | 209.380 | 19.5% | 1 |
| Elementwise / Norm | 43.897 | 4.1% | 4 |
| GEMM | 31.500 | 2.9% | 4 |
| **合计** | **1075.317** | 100.0% | 10 |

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

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 22273.356 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 13262.421 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 385.795 ms |
| MFU(Σ sol_math / 每步实测) | 59.54% |
| MBU(Σ sol_mem / 每步实测)  | 1.73% |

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
| Attention | 14959.420 | 67.2% | 1 |
| MoE 计算 | 6366.273 | 28.6% | 1 |
| GEMM | 862.680 | 3.9% | 4 |
| Elementwise / Norm | 84.983 | 0.4% | 4 |
| **合计** | **22273.356** | 100.0% | 10 |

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


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 22273.356 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 13262.421 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 385.795 ms |
| MFU(Σ sol_math / 每步实测) | 59.54% |
| MBU(Σ sol_mem / 每步实测)  | 1.73% |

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
| Attention | 14959.420 | 67.2% | 1 |
| MoE 计算 | 6366.273 | 28.6% | 1 |
| GEMM | 862.680 | 3.9% | 4 |
| Elementwise / Norm | 84.983 | 0.4% | 4 |
| **合计** | **22273.356** | 100.0% | 10 |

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


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 3393.505 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1984.670 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 329.533 ms |
| MFU(Σ sol_math / 每步实测) | 58.48% |
| MBU(Σ sol_mem / 每步实测)  | 9.71% |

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
| Attention | 2238.619 | 66.0% | 1 |
| MoE 计算 | 952.688 | 28.1% | 1 |
| GEMM | 129.506 | 3.8% | 4 |
| Elementwise / Norm | 72.692 | 2.1% | 4 |
| **合计** | **3393.505** | 100.0% | 10 |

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


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 844.004 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 442.930 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 133.012 ms |
| MFU(Σ sol_math / 每步实测) | 52.48% |
| MBU(Σ sol_mem / 每步实测)  | 15.76% |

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
| Attention | 653.448 | 77.4% | 1 |
| MoE 计算 | 125.628 | 14.9% | 1 |
| Elementwise / Norm | 43.897 | 5.2% | 4 |
| GEMM | 21.031 | 2.5% | 4 |
| **合计** | **844.004** | 100.0% | 10 |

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


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 972.707 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 528.482 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 133.012 ms |
| MFU(Σ sol_math / 每步实测) | 54.33% |
| MBU(Σ sol_mem / 每步实测)  | 13.67% |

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
| Attention | 711.485 | 73.1% | 1 |
| MoE 计算 | 188.442 | 19.4% | 1 |
| Elementwise / Norm | 43.897 | 4.5% | 4 |
| GEMM | 28.883 | 3.0% | 4 |
| **合计** | **972.707** | 100.0% | 10 |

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


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 14148.621 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8212.713 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1830.742 ms |
| MFU(Σ sol_math / 每步实测) | 58.05% |
| MBU(Σ sol_mem / 每步实测)  | 12.94% |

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
| Attention | 9263.574 | 65.5% | 1 |
| MoE 计算 | 3942.295 | 27.9% | 1 |
| GEMM | 542.118 | 3.8% | 4 |
| Elementwise / Norm | 400.634 | 2.8% | 4 |
| **合计** | **14148.621** | 100.0% | 10 |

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


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 6015.070 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3301.856 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 665.062 ms |
| MFU(Σ sol_math / 每步实测) | 54.89% |
| MBU(Σ sol_mem / 每步实测)  | 11.06% |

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
| Attention | 4446.784 | 73.9% | 1 |
| MoE 计算 | 1177.761 | 19.6% | 1 |
| Elementwise / Norm | 216.667 | 3.6% | 4 |
| GEMM | 173.859 | 2.9% | 4 |
| **合计** | **6015.070** | 100.0% | 10 |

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

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 940.485 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 497.577 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 133.012 ms |
| MFU(Σ sol_math / 每步实测) | 52.91% |
| MBU(Σ sol_mem / 每步实测)  | 14.14% |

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
| Attention | 729.738 | 77.6% | 1 |
| MoE 计算 | 143.575 | 15.3% | 1 |
| Elementwise / Norm | 43.897 | 4.7% | 4 |
| GEMM | 23.275 | 2.5% | 4 |
| **合计** | **940.485** | 100.0% | 10 |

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


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 3426.967 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1984.670 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 472.167 ms |
| MFU(Σ sol_math / 每步实测) | 57.91% |
| MBU(Σ sol_mem / 每步实测)  | 13.78% |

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
| Attention | 2238.619 | 65.3% | 1 |
| MoE 计算 | 952.688 | 27.8% | 1 |
| GEMM | 131.809 | 3.8% | 4 |
| Elementwise / Norm | 103.851 | 3.0% | 4 |
| **合计** | **3426.967** | 100.0% | 10 |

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


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 3425.294 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1983.671 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 472.167 ms |
| MFU(Σ sol_math / 每步实测) | 57.91% |
| MBU(Σ sol_mem / 每步实测)  | 13.78% |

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
| Attention | 2237.488 | 65.3% | 1 |
| MoE 计算 | 952.207 | 27.8% | 1 |
| GEMM | 131.749 | 3.8% | 4 |
| Elementwise / Norm | 103.851 | 3.0% | 4 |
| **合计** | **3425.294** | 100.0% | 10 |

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


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 8705.978 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4813.182 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 791.741 ms |
| MFU(Σ sol_math / 每步实测) | 55.29% |
| MBU(Σ sol_mem / 每步实测)  | 9.09% |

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
| Attention | 6479.831 | 74.4% | 1 |
| MoE 计算 | 1716.227 | 19.7% | 1 |
| Elementwise / Norm | 257.802 | 3.0% | 4 |
| GEMM | 252.119 | 2.9% | 4 |
| **合计** | **8705.978** | 100.0% | 10 |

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


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 5724.709 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3151.407 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 591.167 ms |
| MFU(Σ sol_math / 每步实测) | 55.05% |
| MBU(Σ sol_mem / 每步实测)  | 10.33% |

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
| Attention | 4243.902 | 74.1% | 1 |
| MoE 计算 | 1123.014 | 19.6% | 1 |
| Elementwise / Norm | 192.671 | 3.4% | 4 |
| GEMM | 165.123 | 2.9% | 4 |
| **合计** | **5724.709** | 100.0% | 10 |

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


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 10291.923 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5939.033 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1569.207 ms |
| MFU(Σ sol_math / 每步实测) | 57.71% |
| MBU(Σ sol_mem / 每步实测)  | 15.25% |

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
| Attention | 6698.924 | 65.1% | 1 |
| MoE 计算 | 2850.858 | 27.7% | 1 |
| GEMM | 398.641 | 3.9% | 4 |
| Elementwise / Norm | 343.501 | 3.3% | 4 |
| **合计** | **10291.923** | 100.0% | 10 |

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


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 64 GiB |
| HBM 带宽 | 2.4 TB/s |
| BF16/FP16 TFLOPS | 246 TFLOPS |
| FP8 TFLOPS | 491 TFLOPS |
| FP4 TFLOPS | 982 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 400 GB/s |
| 节点间单 GPU 带宽 | 400 GB/s |
| 互联拓扑 | icn_switch |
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
| TTFT(单请求 prefill) | 9589.665 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5381.622 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 443.375 ms |
| MFU(Σ sol_math / 每步实测) | 56.12% |
| MBU(Σ sol_mem / 每步实测)  | 4.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 64.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 7245.269 | 75.6% | 1 |
| MoE 计算 | 1918.958 | 20.0% | 1 |
| GEMM | 280.758 | 2.9% | 4 |
| Elementwise / Norm | 144.679 | 1.5% | 4 |
| **合计** | **9589.665** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `982,000,000,000,000` |
| `indexer_fp8_tc_flops` | `491,000,000,000,000` |
| `attn_tc_flops` | `491,000,000,000,000` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.78845` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797081` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797081` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.78845` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 144 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 415 TFLOPS |
| FP8 TFLOPS | 830 TFLOPS |
| FP4 TFLOPS | 1660 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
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
| TTFT(单请求 prefill) | 5689.830 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3183.625 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 312.971 ms |
| MFU(Σ sol_math / 每步实测) | 55.95% |
| MBU(Σ sol_mem / 每步实测)  | 5.50% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.79 |
| 激活 activations  | 16.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **423.03** / 144.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 4286.057 | 75.3% | 1 |
| MoE 计算 | 1135.191 | 20.0% | 1 |
| GEMM | 166.248 | 2.9% | 4 |
| Elementwise / Norm | 102.334 | 1.8% | 4 |
| **合计** | **5689.830** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,660,000,000,000,000` |
| `indexer_fp8_tc_flops` | `830,000,000,000,000` |
| `attn_tc_flops` | `830,000,000,000,000` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783736` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795871` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795871` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.783736` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 10291.923 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5939.033 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1569.207 ms |
| MFU(Σ sol_math / 每步实测) | 57.71% |
| MBU(Σ sol_mem / 每步实测)  | 15.25% |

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
| Attention | 6698.924 | 65.1% | 1 |
| MoE 计算 | 2850.858 | 27.7% | 1 |
| GEMM | 398.641 | 3.9% | 4 |
| Elementwise / Norm | 343.501 | 3.3% | 4 |
| **合计** | **10291.923** | 100.0% | 10 |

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


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 4861.173 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2643.482 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 666.312 ms |
| MFU(Σ sol_math / 每步实测) | 54.38% |
| MBU(Σ sol_mem / 每步实测)  | 13.71% |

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
| Attention | 3557.427 | 73.2% | 1 |
| MoE 计算 | 942.208 | 19.4% | 1 |
| Elementwise / Norm | 217.072 | 4.5% | 4 |
| GEMM | 144.465 | 3.0% | 4 |
| **合计** | **4861.173** | 100.0% | 10 |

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


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 16242.672 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9669.154 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 298.445 ms |
| MFU(Σ sol_math / 每步实测) | 59.53% |
| MBU(Σ sol_mem / 每步实测)  | 1.84% |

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
| Attention | 10906.375 | 67.1% | 1 |
| MoE 计算 | 4641.421 | 28.6% | 1 |
| GEMM | 628.975 | 3.9% | 4 |
| Elementwise / Norm | 65.901 | 0.4% | 4 |
| **合计** | **16242.672** | 100.0% | 10 |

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


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 966.652 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 525.016 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 133.012 ms |
| MFU(Σ sol_math / 每步实测) | 54.31% |
| MBU(Σ sol_mem / 每步实测)  | 13.76% |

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
| Attention | 706.820 | 73.1% | 1 |
| MoE 计算 | 187.206 | 19.4% | 1 |
| Elementwise / Norm | 43.897 | 4.5% | 4 |
| GEMM | 28.729 | 3.0% | 4 |
| **合计** | **966.652** | 100.0% | 10 |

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


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 383 TFLOPS |
| FP8 TFLOPS | 766 TFLOPS |
| FP4 TFLOPS | 1532 TFLOPS |
| TDP | 850 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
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
| TTFT(单请求 prefill) | 6156.612 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3449.619 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 312.971 ms |
| MFU(Σ sol_math / 每步实测) | 56.03% |
| MBU(Σ sol_mem / 每步实测)  | 5.08% |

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
| Attention | 4644.161 | 75.4% | 1 |
| MoE 计算 | 1230.037 | 20.0% | 1 |
| GEMM | 180.080 | 2.9% | 4 |
| Elementwise / Norm | 102.334 | 1.7% | 4 |
| **合计** | **6156.612** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,532,000,000,000,000` |
| `indexer_fp8_tc_flops` | `766,000,000,000,000` |
| `attn_tc_flops` | `766,000,000,000,000` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783736` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795871` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795871` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.783736` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | gb300 | h20_96gb | b200_sxm | gb200 | h200_sxm | rtx4090_48gb | mi308x | l20 | b300_sxm | h800_sxm | rtx_pro_6000 | h100_sxm | ascend_950pr | rtx4090 | ppu_m890l | rtx_pro_5000 | rtx5090 | ppu_m530 | mi355x | ppu_m890p | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 278 GiB | 96 GiB | 180 GiB | 185 GiB | 141 GiB | 48 GiB | 192 GiB | 48 GiB | 288 GiB | 80 GiB | 96 GiB | 80 GiB | 128 GiB | 24 GiB | 96 GiB | 72 GiB | 32 GiB | 64 GiB | 288 GiB | 144 GiB | gb300=1.97×, h20_96gb=0.68×, b200_sxm=1.28×, gb200=1.31×, h200_sxm=1.00×, rtx4090_48gb=0.34×, mi308x=1.36×, l20=0.34×, b300_sxm=2.04×, h800_sxm=0.57×, rtx_pro_6000=0.68×, h100_sxm=0.57×, ascend_950pr=0.91×, rtx4090=0.17×, ppu_m890l=0.68×, rtx_pro_5000=0.51×, rtx5090=0.23×, ppu_m530=0.45×, mi355x=2.04×, ppu_m890p=1.02× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 4.8 TB/s | 1.0 TB/s | 5.3 TB/s | 0.9 TB/s | 8.0 TB/s | 3.4 TB/s | 1.6 TB/s | 3.4 TB/s | 1.6 TB/s | 1.0 TB/s | 3.4 TB/s | 1.3 TB/s | 1.8 TB/s | 2.4 TB/s | 8.0 TB/s | 3.4 TB/s | gb300=1.95×, h20_96gb=1.00×, b200_sxm=1.95×, gb200=1.95×, h200_sxm=1.17×, rtx4090_48gb=0.25×, mi308x=1.29×, l20=0.21×, b300_sxm=1.95×, h800_sxm=0.82×, rtx_pro_6000=0.39×, h100_sxm=0.82×, ascend_950pr=0.39×, rtx4090=0.25×, ppu_m890l=0.83×, rtx_pro_5000=0.33×, rtx5090=0.44×, ppu_m530=0.59×, mi355x=1.95×, ppu_m890p=0.83× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 330 TFLOPS | 203 TFLOPS | 239 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 468 TFLOPS | 989 TFLOPS | 425 TFLOPS | 330 TFLOPS | 383 TFLOPS | 274 TFLOPS | 419 TFLOPS | 246 TFLOPS | 2517 TFLOPS | 415 TFLOPS | gb300=16.89×, h20_96gb=1.00×, b200_sxm=15.20×, gb200=16.89×, h200_sxm=6.68×, rtx4090_48gb=2.23×, mi308x=1.37×, l20=1.61×, b300_sxm=15.20×, h800_sxm=6.68×, rtx_pro_6000=3.16×, h100_sxm=6.68×, ascend_950pr=2.87×, rtx4090=2.23×, ppu_m890l=2.59×, rtx_pro_5000=1.85×, rtx5090=2.83×, ppu_m530=1.66×, mi355x=17.00×, ppu_m890p=2.80× |
| FP8 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 661 TFLOPS | 406 TFLOPS | 478 TFLOPS | 4500 TFLOPS | 1979 TFLOPS | 1000 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 661 TFLOPS | 766 TFLOPS | 549 TFLOPS | 838 TFLOPS | 491 TFLOPS | 5033 TFLOPS | 830 TFLOPS | gb300=16.89×, h20_96gb=1.00×, b200_sxm=15.20×, gb200=16.89×, h200_sxm=6.68×, rtx4090_48gb=2.23×, mi308x=1.37×, l20=1.61×, b300_sxm=15.20×, h800_sxm=6.69×, rtx_pro_6000=3.38×, h100_sxm=6.68×, ascend_950pr=2.70×, rtx4090=2.23×, ppu_m890l=2.59×, rtx_pro_5000=1.85×, rtx5090=2.83×, ppu_m530=1.66×, mi355x=17.00×, ppu_m890p=2.80× |
| FP4 TFLOPS | — | 15000 TFLOPS | — | 9000 TFLOPS | 10000 TFLOPS | — | — | — | — | 13125 TFLOPS | — | 2000 TFLOPS | — | 1600 TFLOPS | — | 1532 TFLOPS | 1098 TFLOPS | 1678 TFLOPS | 982 TFLOPS | 10066 TFLOPS | 1660 TFLOPS | gb300=—, h20_96gb=—, b200_sxm=—, gb200=—, h200_sxm=—, rtx4090_48gb=—, mi308x=—, l20=—, b300_sxm=—, h800_sxm=—, rtx_pro_6000=—, h100_sxm=—, ascend_950pr=—, rtx4090=—, ppu_m890l=—, rtx_pro_5000=—, rtx5090=—, ppu_m530=—, mi355x=—, ppu_m890p=— |
| TDP | 400 W | 1400 W | 500 W | 1000 W | 1200 W | 700 W | 450 W | 650 W | 275 W | 1400 W | 700 W | 600 W | 700 W | 600 W | 450 W | 850 W | 250 W | 575 W | 450 W | 750 W | 1000 W | gb300=3.50×, h20_96gb=1.25×, b200_sxm=2.50×, gb200=3.00×, h200_sxm=1.75×, rtx4090_48gb=1.12×, mi308x=1.62×, l20=0.69×, b300_sxm=3.50×, h800_sxm=1.75×, rtx_pro_6000=1.50×, h100_sxm=1.75×, ascend_950pr=1.50×, rtx4090=1.12×, ppu_m890l=2.12×, rtx_pro_5000=0.62×, rtx5090=1.44×, ppu_m530=1.12×, mi355x=1.88×, ppu_m890p=2.50× |
| SM 架构版本 | 90 | 103 | 90 | 100 | 100 | 90 | 89 | 0 | 89 | 103 | 90 | 100 | 90 | 0 | 89 | 0 | 100 | 100 | 0 | 0 | 0 | — |
| 每节点 GPU 数 | 8 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 64 | 8 | 8 | 64 | 8 | 64 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 28 GB/s | 448 GB/s | 25 GB/s | 900 GB/s | 200 GB/s | 48 GB/s | 450 GB/s | 150 GB/s | 28 GB/s | 800 GB/s | 48 GB/s | 48 GB/s | 400 GB/s | 538 GB/s | 800 GB/s | gb300=2.00×, h20_96gb=1.00×, b200_sxm=2.00×, gb200=2.00×, h200_sxm=1.00×, rtx4090_48gb=0.06×, mi308x=1.00×, l20=0.06×, b300_sxm=2.00×, h800_sxm=0.44×, rtx_pro_6000=0.11×, h100_sxm=1.00×, ascend_950pr=0.33×, rtx4090=0.06×, ppu_m890l=1.78×, rtx_pro_5000=0.11×, rtx5090=0.11×, ppu_m530=0.89×, mi355x=1.19×, ppu_m890p=1.78× |
| 节点间单 GPU 带宽 | 50 GB/s | 900 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 800 GB/s | gb300=18.00×, h20_96gb=1.00×, b200_sxm=2.00×, gb200=18.00×, h200_sxm=1.00×, rtx4090_48gb=1.00×, mi308x=1.00×, l20=1.00×, b300_sxm=2.00×, h800_sxm=1.00×, rtx_pro_6000=1.00×, h100_sxm=1.00×, ascend_950pr=1.00×, rtx4090=1.00×, ppu_m890l=16.00×, rtx_pro_5000=1.00×, rtx5090=1.00×, ppu_m530=8.00×, mi355x=1.00×, ppu_m890p=16.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | fullmesh | pcie | nvswitch | nvswitch | pcie | nvswitch | fullmesh | pcie | icn_switch | pcie | pcie | icn_switch | fullmesh | icn_switch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | gb300=1.00×, h20_96gb=1.00×, b200_sxm=2.00×, gb200=1.00×, h200_sxm=1.00×, rtx4090_48gb=0.50×, mi308x=1.00×, l20=0.50×, b300_sxm=2.00×, h800_sxm=1.00×, rtx_pro_6000=1.00×, h100_sxm=1.00×, ascend_950pr=1.00×, rtx4090=0.50×, ppu_m890l=2.00×, rtx_pro_5000=1.00×, rtx5090=1.00×, ppu_m530=2.00×, mi355x=1.00×, ppu_m890p=2.00× |

## 端到端对比

| 指标 | h20 | gb300 | h20_96gb | b200_sxm | gb200 | h200_sxm | rtx4090_48gb | mi308x | l20 | b300_sxm | h800_sxm | rtx_pro_6000 | h100_sxm | ascend_950pr | rtx4090 | ppu_m890l | rtx_pro_5000 | rtx5090 | ppu_m530 | mi355x | ppu_m890p | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| TTFT | 53541.321 ms | 2219.525 ms | 53541.321 ms | 2741.322 ms | 2476.931 ms | 8132.009 ms | 24608.895 ms | 39042.773 ms | 33864.106 ms | 2471.659 ms | 8194.602 ms | 12382.743 ms | 8198.627 ms | 15356.237 ms | 24608.895 ms | 15788.039 ms | 22259.726 ms | 14624.938 ms | 24600.819 ms | 2461.329 ms | 14586.429 ms | gb300=0.04×, h20_96gb=1.00×, b200_sxm=0.05×, gb200=0.05×, h200_sxm=0.15×, rtx4090_48gb=0.46×, mi308x=0.73×, l20=0.63×, b300_sxm=0.05×, h800_sxm=0.15×, rtx_pro_6000=0.23×, h100_sxm=0.15×, ascend_950pr=0.29×, rtx4090=0.46×, ppu_m890l=0.29×, rtx_pro_5000=0.42×, rtx5090=0.27×, ppu_m530=0.46×, mi355x=0.05×, ppu_m890p=0.27×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | gb300=—, h20_96gb=—, b200_sxm=—, gb200=—, h200_sxm=—, rtx4090_48gb=—, mi308x=—, l20=—, b300_sxm=—, h800_sxm=—, rtx_pro_6000=—, h100_sxm=—, ascend_950pr=—, rtx4090=—, ppu_m890l=—, rtx_pro_5000=—, rtx5090=—, ppu_m530=—, mi355x=—, ppu_m890p=—  (越低越好) |
| tokens/s/gpu | 0.019 | 0.451 | 0.019 | 0.365 | 0.404 | 0.123 | 0.041 | 0.026 | 0.030 | 0.405 | 0.122 | 0.081 | 0.122 | 0.065 | 0.041 | 0.063 | 0.045 | 0.068 | 0.041 | 0.406 | 0.069 | gb300=23.74×, h20_96gb=1.00×, b200_sxm=19.21×, gb200=21.26×, h200_sxm=6.47×, rtx4090_48gb=2.16×, mi308x=1.37×, l20=1.58×, b300_sxm=21.32×, h800_sxm=6.42×, rtx_pro_6000=4.26×, h100_sxm=6.42×, ascend_950pr=3.42×, rtx4090=2.16×, ppu_m890l=3.32×, rtx_pro_5000=2.37×, rtx5090=3.58×, ppu_m530=2.16×, mi355x=21.37×, ppu_m890p=3.63×  (越高越好) |
| Σ sol_math(SDK 口径) | 31022.777 ms | 1152.139 ms | 31022.777 ms | 1470.268 ms | 1323.241 ms | 4642.438 ms | 13892.268 ms | 22617.591 ms | 19210.757 ms | 1291.018 ms | 4640.100 ms | 6618.353 ms | 4642.438 ms | 8267.947 ms | 13892.268 ms | 8637.344 ms | 12051.480 ms | 7891.583 ms | 13474.830 ms | 1314.565 ms | 7971.332 ms | gb300=0.04×, h20_96gb=1.00×, b200_sxm=0.05×, gb200=0.04×, h200_sxm=0.15×, rtx4090_48gb=0.45×, mi308x=0.73×, l20=0.62×, b300_sxm=0.04×, h800_sxm=0.15×, rtx_pro_6000=0.21×, h100_sxm=0.15×, ascend_950pr=0.27×, rtx4090=0.45×, ppu_m890l=0.28×, rtx_pro_5000=0.39×, rtx5090=0.25×, ppu_m530=0.43×, mi355x=0.04×, ppu_m890p=0.26×  (越低越好) |
| Σ sol_mem(SDK 口径) | 582.028 ms | 210.938 ms | 582.028 ms | 210.938 ms | 210.938 ms | 497.149 ms | 2367.376 ms | 450.248 ms | 2761.939 ms | 210.938 ms | 712.333 ms | 1056.672 ms | 712.333 ms | 1054.690 ms | 2367.376 ms | 496.325 ms | 1255.584 ms | 937.503 ms | 703.127 ms | 210.938 ms | 496.325 ms | gb300=0.36×, h20_96gb=1.00×, b200_sxm=0.36×, gb200=0.36×, h200_sxm=0.85×, rtx4090_48gb=4.07×, mi308x=0.77×, l20=4.75×, b300_sxm=0.36×, h800_sxm=1.22×, rtx_pro_6000=1.82×, h100_sxm=1.22×, ascend_950pr=1.81×, rtx4090=4.07×, ppu_m890l=0.85×, rtx_pro_5000=2.16×, rtx5090=1.61×, ppu_m530=1.21×, mi355x=0.36×, ppu_m890p=0.85×  (越低越好) |
| MFU | 57.94 % | 51.91 % | 57.94 % | 53.63 % | 53.42 % | 57.09 % | 56.45 % | 57.93 % | 56.73 % | 52.23 % | 56.62 % | 53.45 % | 56.62 % | 53.84 % | 56.45 % | 54.71 % | 54.14 % | 53.96 % | 54.77 % | 53.41 % | 54.65 % | gb300=0.90×, h20_96gb=1.00×, b200_sxm=0.93×, gb200=0.92×, h200_sxm=0.99×, rtx4090_48gb=0.97×, mi308x=1.00×, l20=0.98×, b300_sxm=0.90×, h800_sxm=0.98×, rtx_pro_6000=0.92×, h100_sxm=0.98×, ascend_950pr=0.93×, rtx4090=0.97×, ppu_m890l=0.94×, rtx_pro_5000=0.93×, rtx5090=0.93×, ppu_m530=0.95×, mi355x=0.92×, ppu_m890p=0.94×  (越高越好) |
| MBU | 1.09 % | 9.50 % | 1.09 % | 7.69 % | 8.52 % | 6.11 % | 9.62 % | 1.15 % | 8.16 % | 8.53 % | 8.69 % | 8.53 % | 8.69 % | 6.87 % | 9.62 % | 3.14 % | 5.64 % | 6.41 % | 2.86 % | 8.57 % | 3.40 % | gb300=8.74×, h20_96gb=1.00×, b200_sxm=7.08×, gb200=7.83×, h200_sxm=5.62×, rtx4090_48gb=8.85×, mi308x=1.06×, l20=7.50×, b300_sxm=7.85×, h800_sxm=8.00×, rtx_pro_6000=7.85×, h100_sxm=7.99×, ascend_950pr=6.32×, rtx4090=8.85×, ppu_m890l=2.89×, rtx_pro_5000=5.19×, rtx5090=5.90×, ppu_m530=2.63×, mi355x=7.88×, ppu_m890p=3.13×  (越高越好) |
| 显存合计 / 容量 | 750.0 / 141 GiB (❌ OOM) | 441.7 / 278 GiB (❌ OOM) | 750.0 / 96 GiB (❌ OOM) | 441.7 / 180 GiB (❌ OOM) | 441.7 / 185 GiB (❌ OOM) | 750.0 / 141 GiB (❌ OOM) | 750.0 / 48 GiB (❌ OOM) | 750.0 / 192 GiB (❌ OOM) | 750.0 / 48 GiB (❌ OOM) | 441.7 / 288 GiB (❌ OOM) | 750.0 / 80 GiB (❌ OOM) | 441.7 / 96 GiB (❌ OOM) | 750.0 / 80 GiB (❌ OOM) | 441.7 / 128 GiB (❌ OOM) | 750.0 / 24 GiB (❌ OOM) | 441.7 / 96 GiB (❌ OOM) | 441.7 / 72 GiB (❌ OOM) | 441.7 / 32 GiB (❌ OOM) | 441.7 / 64 GiB (❌ OOM) | 441.7 / 288 GiB (❌ OOM) | 441.7 / 144 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | h20 | gb300 | h20_96gb | b200_sxm | gb200 | h200_sxm | rtx4090_48gb | mi308x | l20 | b300_sxm | h800_sxm | rtx_pro_6000 | h100_sxm | ascend_950pr | rtx4090 | ppu_m890l | rtx_pro_5000 | rtx5090 | ppu_m530 | mi355x | ppu_m890p | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 38914.734 ms | 1839.453 ms | 38914.734 ms | 2172.809 ms | 1955.528 ms | 5823.438 ms | 17426.265 ms | 28371.333 ms | 24097.827 ms | 2051.206 ms | 5820.496 ms | 9777.639 ms | 5823.438 ms | 12222.048 ms | 17426.265 ms | 12764.541 ms | 17809.906 ms | 11665.350 ms | 19913.724 ms | 1942.706 ms | 11780.288 ms | -37075.281 ms | 0.05× |
| MoE 计算 | 12732.547 ms | 251.256 ms | 12732.547 ms | 418.759 ms | 376.883 ms | 1905.376 ms | 5701.715 ms | 9282.842 ms | 7884.590 ms | 287.149 ms | 1904.413 ms | 1884.417 ms | 1905.376 ms | 2355.521 ms | 5701.715 ms | 2460.074 ms | 3432.453 ms | 2246.027 ms | 3837.916 ms | 374.412 ms | 2270.382 ms | -12481.291 ms | 0.02× |
| GEMM | 1724.779 ms | 41.727 ms | 1724.779 ms | 62.665 ms | 57.430 ms | 258.515 ms | 794.617 ms | 1257.500 ms | 1081.127 ms | 46.213 ms | 262.696 ms | 287.248 ms | 262.816 ms | 346.039 ms | 794.617 ms | 359.461 ms | 502.467 ms | 328.923 ms | 560.525 ms | 57.121 ms | 331.797 ms | -1683.053 ms | 0.02× |
| Elementwise / Norm | 169.260 ms | 87.090 ms | 169.260 ms | 87.090 ms | 87.090 ms | 144.679 ms | 686.297 ms | 131.097 ms | 800.563 ms | 87.090 ms | 206.997 ms | 433.440 ms | 206.997 ms | 432.628 ms | 686.297 ms | 203.963 ms | 514.899 ms | 384.637 ms | 288.654 ms | 87.090 ms | 203.963 ms | -82.171 ms | 0.51× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.0**,`gb300` = **0.5**,后者高 **23.74×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `gb300` ms(占比) |
|---|---|---|
| Attention | 38914.734  (72.7%) | 1839.453  (82.9%) |
| MoE 计算 | 12732.547  (23.8%) | 251.256  (11.3%) |
| GEMM | 1724.779  (3.2%) | 41.727  (1.9%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **38914.73 ms**,占 73%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`gb300` = 5.000e+15(差 **16.89×**)。  若 `h20` 拥有 `gb300` 的 tc_flops,这段延时会降到 ≈ 2303.75 ms(省 36610.98 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **12732.55 ms**,占 24%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`gb300` = 5.000e+15(差 **16.89×**)。  若 `h20` 拥有 `gb300` 的 tc_flops,这段延时会降到 ≈ 753.77 ms(省 11978.78 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 53541.321 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 31022.777 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 582.028 ms |
| MFU(Σ sol_math / 每步实测) | 57.94% |
| MBU(Σ sol_mem / 每步实测)  | 1.09% |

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
| Attention | 38914.734 | 72.7% | 1 |
| MoE 计算 | 12732.547 | 23.8% | 1 |
| GEMM | 1724.779 | 3.2% | 4 |
| Elementwise / Norm | 169.260 | 0.3% | 4 |
| **合计** | **53541.321** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.790114` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797505` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797505` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.790114` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 2219.525 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1152.139 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 210.938 ms |
| MFU(Σ sol_math / 每步实测) | 51.91% |
| MBU(Σ sol_mem / 每步实测)  | 9.50% |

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
| Attention | 1839.453 | 82.9% | 1 |
| MoE 计算 | 251.256 | 11.3% | 1 |
| Elementwise / Norm | 87.090 | 3.9% | 4 |
| GEMM | 41.727 | 1.9% | 4 |
| **合计** | **2219.525** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 53541.321 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 31022.777 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 582.028 ms |
| MFU(Σ sol_math / 每步实测) | 57.94% |
| MBU(Σ sol_mem / 每步实测)  | 1.09% |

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
| Attention | 38914.734 | 72.7% | 1 |
| MoE 计算 | 12732.547 | 23.8% | 1 |
| GEMM | 1724.779 | 3.2% | 4 |
| Elementwise / Norm | 169.260 | 0.3% | 4 |
| **合计** | **53541.321** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.790114` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797505` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797505` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.790114` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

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
| TTFT(单请求 prefill) | 2741.322 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1470.268 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 210.938 ms |
| MFU(Σ sol_math / 每步实测) | 53.63% |
| MBU(Σ sol_mem / 每步实测)  | 7.69% |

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
| Attention | 2172.809 | 79.3% | 1 |
| MoE 计算 | 418.759 | 15.3% | 1 |
| Elementwise / Norm | 87.090 | 3.2% | 4 |
| GEMM | 62.665 | 2.3% | 4 |
| **合计** | **2741.322** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 2476.931 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1323.241 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 210.938 ms |
| MFU(Σ sol_math / 每步实测) | 53.42% |
| MBU(Σ sol_mem / 每步实测)  | 8.52% |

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
| Attention | 1955.528 | 78.9% | 1 |
| MoE 计算 | 376.883 | 15.2% | 1 |
| Elementwise / Norm | 87.090 | 3.5% | 4 |
| GEMM | 57.430 | 2.3% | 4 |
| **合计** | **2476.931** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 8132.009 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4642.438 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 497.149 ms |
| MFU(Σ sol_math / 每步实测) | 57.09% |
| MBU(Σ sol_mem / 每步实测)  | 6.11% |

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
| Attention | 5823.438 | 71.6% | 1 |
| MoE 计算 | 1905.376 | 23.4% | 1 |
| GEMM | 258.515 | 3.2% | 4 |
| Elementwise / Norm | 144.679 | 1.8% | 4 |
| **合计** | **8132.009** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.78845` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797081` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797081` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.78845` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 24608.895 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 13892.268 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2367.376 ms |
| MFU(Σ sol_math / 每步实测) | 56.45% |
| MBU(Σ sol_mem / 每步实测)  | 9.62% |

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
| Attention | 17426.265 | 70.8% | 1 |
| MoE 计算 | 5701.715 | 23.2% | 1 |
| GEMM | 794.617 | 3.2% | 4 |
| Elementwise / Norm | 686.297 | 2.8% | 4 |
| **合计** | **24608.895** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.797547` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799385` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.799385` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.797547` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 39042.773 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 22617.591 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 450.248 ms |
| MFU(Σ sol_math / 每步实测) | 57.93% |
| MBU(Σ sol_mem / 每步实测)  | 1.15% |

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
| Attention | 28371.333 | 72.7% | 1 |
| MoE 计算 | 9282.842 | 23.8% | 1 |
| GEMM | 1257.500 | 3.2% | 4 |
| Elementwise / Norm | 131.097 | 0.3% | 4 |
| **合计** | **39042.773** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.787267` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796778` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796778` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.787267` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 33864.106 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 19210.757 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2761.939 ms |
| MFU(Σ sol_math / 每步实测) | 56.73% |
| MBU(Σ sol_mem / 每步实测)  | 8.16% |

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
| Attention | 24097.827 | 71.2% | 1 |
| MoE 计算 | 7884.590 | 23.3% | 1 |
| GEMM | 1081.127 | 3.2% | 4 |
| Elementwise / Norm | 800.563 | 2.4% | 4 |
| **合计** | **33864.106** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.797896` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799473` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.799473` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.797896` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 2471.659 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1291.018 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 210.938 ms |
| MFU(Σ sol_math / 每步实测) | 52.23% |
| MBU(Σ sol_mem / 每步实测)  | 8.53% |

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
| Attention | 2051.206 | 83.0% | 1 |
| MoE 计算 | 287.149 | 11.6% | 1 |
| Elementwise / Norm | 87.090 | 3.5% | 4 |
| GEMM | 46.213 | 1.9% | 4 |
| **合计** | **2471.659** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 8194.602 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4640.100 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 712.333 ms |
| MFU(Σ sol_math / 每步实测) | 56.62% |
| MBU(Σ sol_mem / 每步实测)  | 8.69% |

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
| Attention | 5820.496 | 71.0% | 1 |
| MoE 计算 | 1904.413 | 23.2% | 1 |
| GEMM | 262.696 | 3.2% | 4 |
| Elementwise / Norm | 206.997 | 2.5% | 4 |
| **合计** | **8194.602** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.791904` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797961` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797961` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.791904` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 12382.743 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6618.353 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1056.672 ms |
| MFU(Σ sol_math / 每步实测) | 53.45% |
| MBU(Σ sol_mem / 每步实测)  | 8.53% |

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
| Attention | 9777.639 | 79.0% | 1 |
| MoE 计算 | 1884.417 | 15.2% | 1 |
| Elementwise / Norm | 433.440 | 3.5% | 4 |
| GEMM | 287.248 | 2.3% | 4 |
| **合计** | **12382.743** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.79612` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799026` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.799026` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.79612` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 8198.627 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4642.438 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 712.333 ms |
| MFU(Σ sol_math / 每步实测) | 56.62% |
| MBU(Σ sol_mem / 每步实测)  | 8.69% |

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
| Attention | 5823.438 | 71.0% | 1 |
| MoE 计算 | 1905.376 | 23.2% | 1 |
| GEMM | 262.816 | 3.2% | 4 |
| Elementwise / Norm | 206.997 | 2.5% | 4 |
| **合计** | **8198.627** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.791904` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797961` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797961` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.791904` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 15356.237 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8267.947 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1054.690 ms |
| MFU(Σ sol_math / 每步实测) | 53.84% |
| MBU(Σ sol_mem / 每步实测)  | 6.87% |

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
| Attention | 12222.048 | 79.6% | 1 |
| MoE 计算 | 2355.521 | 15.3% | 1 |
| Elementwise / Norm | 432.628 | 2.8% | 4 |
| GEMM | 346.039 | 2.3% | 4 |
| **合计** | **15356.237** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.796113` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799025` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.799025` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.796113` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 24608.895 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 13892.268 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2367.376 ms |
| MFU(Σ sol_math / 每步实测) | 56.45% |
| MBU(Σ sol_mem / 每步实测)  | 9.62% |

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
| Attention | 17426.265 | 70.8% | 1 |
| MoE 计算 | 5701.715 | 23.2% | 1 |
| GEMM | 794.617 | 3.2% | 4 |
| Elementwise / Norm | 686.297 | 2.8% | 4 |
| **合计** | **24608.895** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.797547` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799385` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.799385` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.797547` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 383 TFLOPS |
| FP8 TFLOPS | 766 TFLOPS |
| FP4 TFLOPS | 1532 TFLOPS |
| TDP | 850 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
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
| TTFT(单请求 prefill) | 15788.039 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8637.344 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 496.325 ms |
| MFU(Σ sol_math / 每步实测) | 54.71% |
| MBU(Σ sol_mem / 每步实测)  | 3.14% |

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
| Attention | 12764.541 | 80.8% | 1 |
| MoE 计算 | 2460.074 | 15.6% | 1 |
| GEMM | 359.461 | 2.3% | 4 |
| Elementwise / Norm | 203.963 | 1.3% | 4 |
| **合计** | **15788.039** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,532,000,000,000,000` |
| `indexer_fp8_tc_flops` | `766,000,000,000,000` |
| `attn_tc_flops` | `766,000,000,000,000` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.791784` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79793` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.79793` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.791784` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 22259.726 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12051.480 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1255.584 ms |
| MFU(Σ sol_math / 每步实测) | 54.14% |
| MBU(Σ sol_mem / 每步实测)  | 5.64% |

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
| Attention | 17809.906 | 80.0% | 1 |
| MoE 计算 | 3432.453 | 15.4% | 1 |
| Elementwise / Norm | 514.899 | 2.3% | 4 |
| GEMM | 502.467 | 2.3% | 4 |
| **合计** | **22259.726** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.796732` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799181` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.799181` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.796732` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 14624.938 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7891.583 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 937.503 ms |
| MFU(Σ sol_math / 每步实测) | 53.96% |
| MBU(Σ sol_mem / 每步实测)  | 6.41% |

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
| Attention | 11665.350 | 79.8% | 1 |
| MoE 计算 | 2246.027 | 15.4% | 1 |
| Elementwise / Norm | 384.637 | 2.6% | 4 |
| GEMM | 328.923 | 2.2% | 4 |
| **合计** | **14624.938** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.795629` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798903` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798903` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.795629` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 64 GiB |
| HBM 带宽 | 2.4 TB/s |
| BF16/FP16 TFLOPS | 246 TFLOPS |
| FP8 TFLOPS | 491 TFLOPS |
| FP4 TFLOPS | 982 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 400 GB/s |
| 节点间单 GPU 带宽 | 400 GB/s |
| 互联拓扑 | icn_switch |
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
| TTFT(单请求 prefill) | 24600.819 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 13474.830 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 703.127 ms |
| MFU(Σ sol_math / 每步实测) | 54.77% |
| MBU(Σ sol_mem / 每步实测)  | 2.86% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 64.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19913.724 | 80.9% | 1 |
| MoE 计算 | 3837.916 | 15.6% | 1 |
| GEMM | 560.525 | 2.3% | 4 |
| Elementwise / Norm | 288.654 | 1.2% | 4 |
| **合计** | **24600.819** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `982,000,000,000,000` |
| `indexer_fp8_tc_flops` | `491,000,000,000,000` |
| `attn_tc_flops` | `491,000,000,000,000` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.794183` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798538` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798538` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.794183` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 2461.329 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1314.565 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 210.938 ms |
| MFU(Σ sol_math / 每步实测) | 53.41% |
| MBU(Σ sol_mem / 每步实测)  | 8.57% |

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
| Attention | 1942.706 | 78.9% | 1 |
| MoE 计算 | 374.412 | 15.2% | 1 |
| Elementwise / Norm | 87.090 | 3.5% | 4 |
| GEMM | 57.121 | 2.3% | 4 |
| **合计** | **2461.329** | 100.0% | 10 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 144 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 415 TFLOPS |
| FP8 TFLOPS | 830 TFLOPS |
| FP4 TFLOPS | 1660 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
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
| TTFT(单请求 prefill) | 14586.429 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7971.332 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 496.325 ms |
| MFU(Σ sol_math / 每步实测) | 54.65% |
| MBU(Σ sol_mem / 每步实测)  | 3.40% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.59 |
| 激活 activations  | 33.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **441.67** / 144.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 11780.288 | 80.8% | 1 |
| MoE 计算 | 2270.382 | 15.6% | 1 |
| GEMM | 331.797 | 2.3% | 4 |
| Elementwise / Norm | 203.963 | 1.4% | 4 |
| **合计** | **14586.429** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,660,000,000,000,000` |
| `indexer_fp8_tc_flops` | `830,000,000,000,000` |
| `attn_tc_flops` | `830,000,000,000,000` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.791784` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79793` | `final = sol_time / scale` |
| `query_context_dsa_module/context_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.79793` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.791784` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

