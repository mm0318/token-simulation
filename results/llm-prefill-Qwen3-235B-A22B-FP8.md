# Prefill 拆解分析

```bash
python -m tools.prefill_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e ppu_m890p ppu_m890l ppu_m530 --model Qwen/Qwen3-235B-A22B-FP8 --best-parallel --wordy --quant best --db-mode sol empirical --ttft-slo 5 --isl 4000 32000 64000 --report results/llm-prefill-Qwen3-235B-A22B-FP8.md
```
# 紧凑汇总

> **模型**:Qwen/Qwen3-235B-A22B-FP8  **量化**:`nvfp4`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k TTFT | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k TTFT | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k TTFT | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `b300_sxm` | `SOL` | 1/8/8 | 64 | 4.48s | **57110** | 95.0% | 10.76x | 5 | 4.34s | **36904** | 95.5% | 12.33x | 2 | 4.87s | **26280** | 96.0% | 13.14x |
| `ppu_m530` | `SOL` | 1/64/64 | 14 | 4.78s | **11725** | 96.6% | 2.21x | 1 | 5.54s | **5776** | 97.2% | 1.93x | 1 | 17.50s | **3657** | 97.7% | 1.83x |
| `rtx4090_48gb` | `SOL` | 1/8/8 | 2 | 3.74s | **2137** | 98.6% | 0.40x | 1 | 17.06s | **1876** | 98.6% | 0.63x | 1 | 38.88s | **1648** | 98.6% | 0.82x |
| `l20` | `SOL` | 1/8/8 | 2 | 4.35s | **1840** | 98.6% | 0.35x | 1 | 20.27s | **1580** | 98.6% | 0.53x | 1 | 47.14s | **1360** | 98.7% | 0.68x |
| `ppu_m890p` | `SOL` | 1/64/64 | 25 | 4.83s | **20722** | 95.7% | 3.90x | 1 | 3.21s | **9975** | 96.6% | 3.33x | 1 | 10.21s | **6266** | 97.2% | 3.13x |
| `h20_96gb` | `SOL` | 1/8/8 | 6 | 4.52s | **5308** | 99.1% | 1.00x | 1 | 10.69s | **2992** | 99.3% | 1.00x | 1 | 32.03s | **2000** | 99.4% | 1.00x |
| `h20` | `SOL` | 1/8/8 | 6 | 4.52s | **5308** | 99.1% | 1.00x | 1 | 10.69s | **2992** | 99.3% | 1.00x | 1 | 32.03s | **2000** | 99.4% | 1.00x |
| `ascend_950pr` | `SOL` | 1/4/4 | 9 | 4.54s | **7922** | 96.6% | 1.49x | 1 | 5.76s | **5552** | 96.9% | 1.86x | 1 | 15.47s | **4144** | 97.1% | 2.07x |
| `h800_sxm` | `SOL` | 1/8/8 | 15 | 4.84s | **12392** | 97.5% | 2.33x | 1 | 3.28s | **9756** | 97.6% | 3.26x | 1 | 8.15s | **7848** | 97.7% | 3.92x |
| `ppu_m890l` | `SOL` | 1/64/64 | 24 | 4.90s | **19607** | 95.9% | 3.69x | 1 | 3.43s | **9316** | 96.8% | 3.11x | 1 | 10.99s | **5826** | 97.4% | 2.91x |
| `mi355x` | `SOL` | 1/8/8 | 40 | 4.93s | **32449** | 97.2% | 6.11x | 3 | 3.78s | **25384** | 97.4% | 8.48x | 1 | 3.15s | **20328** | 97.5% | 10.16x |
| `rtx_pro_5000` | `SOL` | 1/8/8 | 4 | 4.50s | **3558** | 98.2% | 0.67x | 1 | 11.51s | **2780** | 98.3% | 0.93x | 1 | 28.75s | **2224** | 98.4% | 1.11x |
| `mi308x` | `SOL` | 1/8/8 | 8 | 4.78s | **6698** | 99.2% | 1.26x | 1 | 8.18s | **3912** | 99.3% | 1.31x | 1 | 24.12s | **2656** | 99.4% | 1.33x |
| `h200_sxm` | `SOL` | 1/8/8 | 25 | 4.99s | **20052** | 97.1% | 3.78x | 2 | 4.59s | **13952** | 97.4% | 4.66x | 1 | 6.18s | **10352** | 97.6% | 5.18x |
| `h100_sxm` | `SOL` | 1/8/8 | 18 | 3.64s | **19800** | 95.9% | 3.73x | 2 | 4.63s | **13828** | 96.2% | 4.62x | 1 | 6.22s | **10288** | 96.5% | 5.14x |
| `rtx_pro_6000` | `SOL` | 1/8/8 | 4 | 4.13s | **3876** | 98.4% | 0.73x | 1 | 9.63s | **3320** | 98.4% | 1.11x | 1 | 22.42s | **2856** | 98.5% | 1.43x |
| `rtx5090` | `SOL` | 1/8/8 | 3 | 3.15s | **3806** | 98.6% | 0.72x | 1 | 10.05s | **3184** | 98.6% | 1.06x | 1 | 23.87s | **2680** | 98.7% | 1.34x |
| `rtx4090` | `SOL` | 1/8/8 | 1 | 1.87s | **2136** | 98.6% | 0.40x | 1 | 17.06s | **1876** | 98.6% | 0.63x | 1 | 38.88s | **1648** | 98.6% | 0.82x |
| `b200_sxm` | `SOL` | 1/8/8 | 64 | 4.86s | **52716** | 95.4% | 9.93x | 5 | 4.57s | **35020** | 95.8% | 11.70x | 1 | 2.53s | **25296** | 96.2% | 12.65x |
| `gb200` | `SOL` | 1/64/64 | 64 | 4.70s | **54442** | 95.2% | 10.26x | 5 | 4.32s | **37041** | 95.7% | 12.38x | 2 | 4.72s | **27132** | 96.1% | 13.57x |
| `gb300` | `SOL` | 1/64/64 | 64 | 4.35s | **58910** | 94.8% | 11.10x | 6 | 4.92s | **39059** | 95.3% | 13.05x | 2 | 4.54s | **28198** | 95.8% | 14.10x |
| `h20` | `EMPIRICAL` | 1/8/8 | 4 | 4.20s | **3806** | 72.5% | 1.00x | 1 | 16.17s | **1980** | 70.4% | 1.00x | 1 | 50.09s | **1280** | 68.7% | 1.00x |
| `h20_96gb` | `EMPIRICAL` | 1/8/8 | 4 | 4.20s | **3806** | 72.5% | 1.00x | 1 | 16.17s | **1980** | 70.4% | 1.00x | 1 | 50.09s | **1280** | 68.7% | 1.00x |
| `b200_sxm` | `EMPIRICAL` | 1/8/8 | 37 | 4.94s | **29952** | 54.1% | 7.87x | 3 | 4.74s | **20248** | 54.6% | 10.23x | 1 | 4.33s | **14776** | 55.1% | 11.54x |
| `b300_sxm` | `EMPIRICAL` | 1/8/8 | 39 | 4.92s | **31686** | 52.5% | 8.32x | 3 | 4.57s | **21024** | 53.2% | 10.62x | 1 | 4.21s | **15184** | 53.9% | 11.86x |
| `gb200` | `EMPIRICAL` | 1/64/64 | 38 | 4.95s | **30697** | 53.6% | 8.06x | 3 | 4.51s | **21284** | 54.1% | 10.75x | 1 | 4.06s | **15760** | 54.6% | 12.31x |
| `h800_sxm` | `EMPIRICAL` | 1/8/8 | 8 | 4.58s | **6986** | 54.9% | 1.84x | 1 | 5.74s | **5572** | 55.2% | 2.81x | 1 | 14.13s | **4528** | 55.4% | 3.54x |
| `gb300` | `EMPIRICAL` | 1/64/64 | 40 | 4.93s | **32433** | 52.0% | 8.52x | 3 | 4.34s | **22104** | 52.7% | 11.16x | 1 | 3.95s | **16205** | 53.4% | 12.66x |
| `ascend_950pr` | `EMPIRICAL` | 1/4/4 | 5 | 4.55s | **4399** | 53.5% | 1.16x | 1 | 10.14s | **3152** | 54.0% | 1.59x | 1 | 26.85s | **2384** | 54.5% | 1.86x |
| `h100_sxm` | `EMPIRICAL` | 1/8/8 | 15 | 4.96s | **12099** | 58.7% | 3.18x | 1 | 3.81s | **8396** | 58.8% | 4.24x | 1 | 10.27s | **6232** | 58.9% | 4.87x |
| `rtx4090_48gb` | `EMPIRICAL` | 1/8/8 | 1 | 3.53s | **1134** | 52.3% | 0.30x | 1 | 31.64s | **1012** | 52.5% | 0.51x | 1 | 71.22s | **896** | 52.7% | 0.70x |
| `rtx_pro_5000` | `EMPIRICAL` | 1/8/8 | 2 | 4.21s | **1898** | 52.3% | 0.50x | 1 | 21.02s | **1524** | 52.7% | 0.77x | 1 | 51.61s | **1240** | 53.1% | 0.97x |
| `mi355x` | `EMPIRICAL` | 1/8/8 | 21 | 4.83s | **17382** | 51.9% | 4.57x | 2 | 4.60s | **13920** | 52.3% | 7.03x | 1 | 5.64s | **11344** | 52.7% | 8.86x |
| `h200_sxm` | `EMPIRICAL` | 1/8/8 | 15 | 4.91s | **12215** | 59.3% | 3.21x | 1 | 3.79s | **8452** | 59.3% | 4.27x | 1 | 10.22s | **6264** | 59.4% | 4.89x |
| `mi308x` | `EMPIRICAL` | 1/8/8 | 5 | 4.31s | **4644** | 69.8% | 1.22x | 1 | 12.55s | **2548** | 68.3% | 1.29x | 1 | 38.04s | **1680** | 67.0% | 1.31x |
| `ppu_m890l` | `EMPIRICAL` | 1/64/64 | 16 | 4.95s | **12920** | 64.2% | 3.39x | 1 | 5.48s | **5836** | 63.3% | 2.95x | 1 | 17.82s | **3591** | 62.6% | 2.81x |
| `rtx4090` | `EMPIRICAL` | 1/8/8 | 1 | 3.53s | **1134** | 52.3% | 0.30x | 1 | 31.64s | **1012** | 52.5% | 0.51x | 1 | 71.22s | **896** | 52.7% | 0.70x |
| `ppu_m890p` | `EMPIRICAL` | 1/64/64 | 16 | 4.72s | **13567** | 63.5% | 3.56x | 1 | 5.13s | **6234** | 62.8% | 3.15x | 1 | 16.59s | **3857** | 62.2% | 3.01x |
| `ppu_m530` | `EMPIRICAL` | 1/64/64 | 9 | 4.77s | **7553** | 62.9% | 1.98x | 1 | 8.92s | **3586** | 62.3% | 1.81x | 1 | 28.54s | **2242** | 61.9% | 1.75x |
| `rtx5090` | `EMPIRICAL` | 1/8/8 | 2 | 4.02s | **1991** | 51.5% | 0.52x | 1 | 18.79s | **1704** | 51.8% | 0.86x | 1 | 43.85s | **1456** | 52.1% | 1.14x |
| `rtx_pro_6000` | `EMPIRICAL` | 1/8/8 | 2 | 3.97s | **2017** | 51.1% | 0.53x | 1 | 18.14s | **1764** | 51.4% | 0.89x | 1 | 41.53s | **1544** | 51.7% | 1.21x |
| `l20` | `EMPIRICAL` | 1/8/8 | 1 | 4.05s | **988** | 52.9% | 0.26x | 1 | 37.16s | **860** | 53.1% | 0.43x | 1 | 85.30s | **752** | 53.3% | 0.59x |
| `ppu_zw610` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | — | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |

# 执行总结 (prefill)

> **模型**:Qwen/Qwen3-235B-A22B-FP8  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`nvfp4` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TTFT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TTFT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TTFT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `b300_sxm` | `SOL` | 64 | 4482.6 ms | **57110** | 5 | 4335.6 ms | **36904** | 2 | 4870.7 ms | **26280** |
| `ppu_m530` | `SOL` | 14 | 4776.1 ms | **11725** | 1 | 5540.4 ms | **5776** | 1 | 17502.9 ms | **3657** |
| `rtx4090_48gb` | `SOL` | 2 | 3743.7 ms | **2137** | 1 | 17056.4 ms | **1876** | 1 | 38882.6 ms | **1648** |
| `l20` | `SOL` | 2 | 4347.8 ms | **1840** | 1 | 20272.2 ms | **1580** | 1 | 47140.9 ms | **1360** |
| `ppu_m890p` | `SOL` | 25 | 4825.8 ms | **20722** | 1 | 3208.1 ms | **9975** | 1 | 10214.4 ms | **6266** |
| `h20_96gb` | `SOL` | 6 | 4521.8 ms | **5308** | 1 | 10690.4 ms | **2992** | 1 | 32034.6 ms | **2000** |
| `h20` | `SOL` | 6 | 4521.8 ms | **5308** | 1 | 10690.4 ms | **2992** | 1 | 32034.6 ms | **2000** |
| `ascend_950pr` | `SOL` | 9 | 4544.3 ms | **7922** | 1 | 5764.5 ms | **5552** | 1 | 15469.8 ms | **4144** |
| `h800_sxm` | `SOL` | 15 | 4841.8 ms | **12392** | 1 | 3280.5 ms | **9756** | 1 | 8152.9 ms | **7848** |
| `ppu_m890l` | `SOL` | 24 | 4896.2 ms | **19607** | 1 | 3434.8 ms | **9316** | 1 | 10985.3 ms | **5826** |
| `mi355x` | `SOL` | 40 | 4930.8 ms | **32449** | 3 | 3781.8 ms | **25384** | 1 | 3148.5 ms | **20328** |
| `rtx_pro_5000` | `SOL` | 4 | 4497.1 ms | **3558** | 1 | 11505.8 ms | **2780** | 1 | 28754.9 ms | **2224** |
| `mi308x` | `SOL` | 8 | 4777.1 ms | **6698** | 1 | 8175.9 ms | **3912** | 1 | 24118.7 ms | **2656** |
| `h200_sxm` | `SOL` | 25 | 4987.1 ms | **20052** | 2 | 4587.7 ms | **13952** | 1 | 6182.3 ms | **10352** |
| `h100_sxm` | `SOL` | 18 | 3636.4 ms | **19800** | 2 | 4627.9 ms | **13828** | 1 | 6222.5 ms | **10288** |
| `rtx_pro_6000` | `SOL` | 4 | 4128.4 ms | **3876** | 1 | 9634.7 ms | **3320** | 1 | 22421.6 ms | **2856** |
| `rtx5090` | `SOL` | 3 | 3153.3 ms | **3806** | 1 | 10052.2 ms | **3184** | 1 | 23866.2 ms | **2680** |
| `rtx4090` | `SOL` | 1 | 1872.8 ms | **2136** | 1 | 17056.4 ms | **1876** | 1 | 38882.6 ms | **1648** |
| `b200_sxm` | `SOL` | 64 | 4856.2 ms | **52716** | 5 | 4569.1 ms | **35020** | 1 | 2529.7 ms | **25296** |
| `gb200` | `SOL` | 64 | 4702.3 ms | **54442** | 5 | 4319.5 ms | **37041** | 2 | 4717.7 ms | **27132** |
| `gb300` | `SOL` | 64 | 4345.6 ms | **58910** | 6 | 4915.6 ms | **39059** | 2 | 4539.4 ms | **28198** |
| `h20` | `EMPIRICAL` | 4 | 4203.3 ms | **3806** | 1 | 16168.4 ms | **1980** | 1 | 50088.4 ms | **1280** |
| `h20_96gb` | `EMPIRICAL` | 4 | 4203.3 ms | **3806** | 1 | 16168.4 ms | **1980** | 1 | 50088.4 ms | **1280** |
| `b200_sxm` | `EMPIRICAL` | 37 | 4941.3 ms | **29952** | 3 | 4741.2 ms | **20248** | 1 | 4331.7 ms | **14776** |
| `b300_sxm` | `EMPIRICAL` | 39 | 4923.3 ms | **31686** | 3 | 4566.1 ms | **21024** | 1 | 4214.9 ms | **15184** |
| `gb200` | `EMPIRICAL` | 38 | 4951.7 ms | **30697** | 3 | 4510.3 ms | **21284** | 1 | 4060.9 ms | **15760** |
| `h800_sxm` | `EMPIRICAL` | 8 | 4580.8 ms | **6986** | 1 | 5742.9 ms | **5572** | 1 | 14134.0 ms | **4528** |
| `gb300` | `EMPIRICAL` | 40 | 4933.3 ms | **32433** | 3 | 4343.1 ms | **22104** | 1 | 3949.5 ms | **16205** |
| `ascend_950pr` | `EMPIRICAL` | 5 | 4546.8 ms | **4399** | 1 | 10144.9 ms | **3152** | 1 | 26852.7 ms | **2384** |
| `h100_sxm` | `EMPIRICAL` | 15 | 4959.1 ms | **12099** | 1 | 3811.3 ms | **8396** | 1 | 10272.2 ms | **6232** |
| `rtx4090_48gb` | `EMPIRICAL` | 1 | 3527.5 ms | **1134** | 1 | 31638.6 ms | **1012** | 1 | 71221.8 ms | **896** |
| `rtx_pro_5000` | `EMPIRICAL` | 2 | 4213.9 ms | **1898** | 1 | 21020.5 ms | **1524** | 1 | 51608.3 ms | **1240** |
| `mi355x` | `EMPIRICAL` | 21 | 4832.8 ms | **17382** | 2 | 4598.0 ms | **13920** | 1 | 5642.4 ms | **11344** |
| `h200_sxm` | `EMPIRICAL` | 15 | 4912.0 ms | **12215** | 1 | 3786.2 ms | **8452** | 1 | 10222.0 ms | **6264** |
| `mi308x` | `EMPIRICAL` | 5 | 4307.1 ms | **4644** | 1 | 12551.3 ms | **2548** | 1 | 38042.4 ms | **1680** |
| `ppu_m890l` | `EMPIRICAL` | 16 | 4953.4 ms | **12920** | 1 | 5483.2 ms | **5836** | 1 | 17821.0 ms | **3591** |
| `rtx4090` | `EMPIRICAL` | 1 | 3527.5 ms | **1134** | 1 | 31638.6 ms | **1012** | 1 | 71221.8 ms | **896** |
| `ppu_m890p` | `EMPIRICAL` | 16 | 4717.4 ms | **13567** | 1 | 5133.6 ms | **6234** | 1 | 16592.8 ms | **3857** |
| `ppu_m530` | `EMPIRICAL` | 9 | 4766.5 ms | **7553** | 1 | 8921.8 ms | **3586** | 1 | 28542.1 ms | **2242** |
| `rtx5090` | `EMPIRICAL` | 2 | 4018.1 ms | **1991** | 1 | 18790.7 ms | **1704** | 1 | 43846.3 ms | **1456** |
| `rtx_pro_6000` | `EMPIRICAL` | 2 | 3966.6 ms | **2017** | 1 | 18141.8 ms | **1764** | 1 | 41532.4 ms | **1544** |
| `l20` | `EMPIRICAL` | 1 | 4050.4 ms | **988** | 1 | 37157.0 ms | **860** | 1 | 85303.5 ms | **752** |
| `ppu_zw610` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `b300_sxm` | `SOL` | 95.0% | 11.0% | 0% | 95.5% | 9.9% | 0% | 96.0% | 8.8% | 0% |
| `ppu_m530` | `SOL` | 96.6% | 8.0% | 0% | 97.2% | 6.5% | 0% | 97.7% | 5.3% | 0% |
| `rtx4090_48gb` | `SOL` | 98.6% | 5.2% | 0% | 98.6% | 4.3% | 0% | 98.6% | 4.1% | 0% |
| `l20` | `SOL` | 98.6% | 5.2% | 0% | 98.6% | 4.4% | 0% | 98.7% | 4.1% | 0% |
| `ppu_m890p` | `SOL` | 95.7% | 10.0% | 0% | 96.6% | 8.1% | 0% | 97.2% | 6.6% | 0% |
| `h20_96gb` | `SOL` | 99.1% | 3.0% | 0% | 99.3% | 2.5% | 0% | 99.4% | 2.1% | 0% |
| `h20` | `SOL` | 99.1% | 3.0% | 0% | 99.3% | 2.5% | 0% | 99.4% | 2.1% | 0% |
| `ascend_950pr` | `SOL` | 96.6% | 8.0% | 0% | 96.9% | 7.4% | 0% | 97.1% | 6.5% | 0% |
| `h800_sxm` | `SOL` | 97.5% | 7.7% | 0% | 97.6% | 7.5% | 0% | 97.7% | 6.9% | 0% |
| `ppu_m890l` | `SOL` | 95.9% | 9.5% | 0% | 96.8% | 7.7% | 0% | 97.4% | 6.2% | 0% |
| `mi355x` | `SOL` | 97.2% | 6.1% | 0% | 97.4% | 5.8% | 0% | 97.5% | 5.5% | 0% |
| `rtx_pro_5000` | `SOL` | 98.2% | 4.3% | 0% | 98.3% | 3.9% | 0% | 98.4% | 3.6% | 0% |
| `mi308x` | `SOL` | 99.2% | 2.9% | 0% | 99.3% | 2.5% | 0% | 99.4% | 2.1% | 0% |
| `h200_sxm` | `SOL` | 97.1% | 8.8% | 0% | 97.4% | 8.1% | 0% | 97.6% | 7.4% | 0% |
| `h100_sxm` | `SOL` | 95.9% | 12.5% | 0% | 96.2% | 11.5% | 0% | 96.5% | 10.5% | 0% |
| `rtx_pro_6000` | `SOL` | 98.4% | 3.9% | 0% | 98.4% | 3.6% | 0% | 98.5% | 3.4% | 0% |
| `rtx5090` | `SOL` | 98.6% | 3.5% | 0% | 98.6% | 3.1% | 0% | 98.7% | 2.9% | 0% |
| `rtx4090` | `SOL` | 98.6% | 6.1% | 0% | 98.6% | 4.3% | 0% | 98.6% | 4.1% | 0% |
| `b200_sxm` | `SOL` | 95.4% | 10.1% | 0% | 95.8% | 9.1% | 0% | 96.2% | 8.3% | 0% |
| `gb200` | `SOL` | 95.2% | 10.3% | 0% | 95.7% | 9.4% | 0% | 96.1% | 8.5% | 0% |
| `gb300` | `SOL` | 94.8% | 11.2% | 0% | 95.3% | 10.2% | 0% | 95.8% | 9.1% | 0% |
| `h20` | `EMPIRICAL` | 72.5% | 2.3% | 0% | 70.4% | 1.8% | 0% | 68.7% | 1.5% | 0% |
| `h20_96gb` | `EMPIRICAL` | 72.5% | 2.3% | 0% | 70.4% | 1.8% | 0% | 68.7% | 1.5% | 0% |
| `b200_sxm` | `EMPIRICAL` | 54.1% | 5.7% | 0% | 54.6% | 5.2% | 0% | 55.1% | 4.8% | 0% |
| `b300_sxm` | `EMPIRICAL` | 52.5% | 6.1% | 0% | 53.2% | 5.5% | 0% | 53.9% | 5.0% | 0% |
| `gb200` | `EMPIRICAL` | 53.6% | 5.8% | 0% | 54.1% | 5.3% | 0% | 54.6% | 4.9% | 0% |
| `h800_sxm` | `EMPIRICAL` | 54.9% | 4.5% | 0% | 55.2% | 4.2% | 0% | 55.4% | 3.9% | 0% |
| `gb300` | `EMPIRICAL` | 52.0% | 6.2% | 0% | 52.7% | 5.6% | 0% | 53.4% | 5.1% | 0% |
| `ascend_950pr` | `EMPIRICAL` | 53.5% | 4.7% | 0% | 54.0% | 4.1% | 0% | 54.5% | 3.7% | 0% |
| `h100_sxm` | `EMPIRICAL` | 58.7% | 7.7% | 0% | 58.8% | 7.2% | 0% | 58.9% | 6.4% | 0% |
| `rtx4090_48gb` | `EMPIRICAL` | 52.3% | 3.2% | 0% | 52.5% | 2.3% | 0% | 52.7% | 2.2% | 0% |
| `rtx_pro_5000` | `EMPIRICAL` | 52.3% | 2.5% | 0% | 52.7% | 2.1% | 0% | 53.1% | 1.9% | 0% |
| `mi355x` | `EMPIRICAL` | 51.9% | 3.3% | 0% | 52.3% | 3.1% | 0% | 52.7% | 3.0% | 0% |
| `h200_sxm` | `EMPIRICAL` | 59.3% | 5.4% | 0% | 59.3% | 5.1% | 0% | 59.4% | 4.5% | 0% |
| `mi308x` | `EMPIRICAL` | 69.8% | 2.1% | 0% | 68.3% | 1.7% | 0% | 67.0% | 1.4% | 0% |
| `ppu_m890l` | `EMPIRICAL` | 64.2% | 6.4% | 0% | 63.3% | 5.0% | 0% | 62.6% | 4.0% | 0% |
| `rtx4090` | `EMPIRICAL` | 52.3% | 3.2% | 0% | 52.5% | 2.3% | 0% | 52.7% | 2.2% | 0% |
| `ppu_m890p` | `EMPIRICAL` | 63.5% | 6.7% | 0% | 62.8% | 5.3% | 0% | 62.2% | 4.2% | 0% |
| `ppu_m530` | `EMPIRICAL` | 62.9% | 5.2% | 0% | 62.3% | 4.2% | 0% | 61.9% | 3.4% | 0% |
| `rtx5090` | `EMPIRICAL` | 51.5% | 1.9% | 0% | 51.8% | 1.6% | 0% | 52.1% | 1.5% | 0% |
| `rtx_pro_6000` | `EMPIRICAL` | 51.1% | 2.2% | 0% | 51.4% | 1.9% | 0% | 51.7% | 1.8% | 0% |
| `l20` | `EMPIRICAL` | 52.9% | 3.3% | 0% | 53.1% | 2.3% | 0% | 53.3% | 2.2% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TTFT ms | `b300_sxm` (SOL) tok/s/gpu | `ppu_m530` (SOL) BS | `ppu_m530` (SOL) TTFT ms | `ppu_m530` (SOL) tok/s/gpu | `rtx4090_48gb` (SOL) BS | `rtx4090_48gb` (SOL) TTFT ms | `rtx4090_48gb` (SOL) tok/s/gpu | `l20` (SOL) BS | `l20` (SOL) TTFT ms | `l20` (SOL) tok/s/gpu | `ppu_m890p` (SOL) BS | `ppu_m890p` (SOL) TTFT ms | `ppu_m890p` (SOL) tok/s/gpu | `h20_96gb` (SOL) BS | `h20_96gb` (SOL) TTFT ms | `h20_96gb` (SOL) tok/s/gpu | `h20` (SOL) BS | `h20` (SOL) TTFT ms | `h20` (SOL) tok/s/gpu | `ascend_950pr` (SOL) BS | `ascend_950pr` (SOL) TTFT ms | `ascend_950pr` (SOL) tok/s/gpu | `h800_sxm` (SOL) BS | `h800_sxm` (SOL) TTFT ms | `h800_sxm` (SOL) tok/s/gpu | `ppu_m890l` (SOL) BS | `ppu_m890l` (SOL) TTFT ms | `ppu_m890l` (SOL) tok/s/gpu | `mi355x` (SOL) BS | `mi355x` (SOL) TTFT ms | `mi355x` (SOL) tok/s/gpu | `rtx_pro_5000` (SOL) BS | `rtx_pro_5000` (SOL) TTFT ms | `rtx_pro_5000` (SOL) tok/s/gpu | `mi308x` (SOL) BS | `mi308x` (SOL) TTFT ms | `mi308x` (SOL) tok/s/gpu | `h200_sxm` (SOL) BS | `h200_sxm` (SOL) TTFT ms | `h200_sxm` (SOL) tok/s/gpu | `h100_sxm` (SOL) BS | `h100_sxm` (SOL) TTFT ms | `h100_sxm` (SOL) tok/s/gpu | `rtx_pro_6000` (SOL) BS | `rtx_pro_6000` (SOL) TTFT ms | `rtx_pro_6000` (SOL) tok/s/gpu | `rtx5090` (SOL) BS | `rtx5090` (SOL) TTFT ms | `rtx5090` (SOL) tok/s/gpu | `rtx4090` (SOL) BS | `rtx4090` (SOL) TTFT ms | `rtx4090` (SOL) tok/s/gpu | `b200_sxm` (SOL) BS | `b200_sxm` (SOL) TTFT ms | `b200_sxm` (SOL) tok/s/gpu | `gb200` (SOL) BS | `gb200` (SOL) TTFT ms | `gb200` (SOL) tok/s/gpu | `gb300` (SOL) BS | `gb300` (SOL) TTFT ms | `gb300` (SOL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TTFT ms | `h20` (EMPIRICAL) tok/s/gpu | `h20_96gb` (EMPIRICAL) BS | `h20_96gb` (EMPIRICAL) TTFT ms | `h20_96gb` (EMPIRICAL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TTFT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TTFT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TTFT ms | `gb200` (EMPIRICAL) tok/s/gpu | `h800_sxm` (EMPIRICAL) BS | `h800_sxm` (EMPIRICAL) TTFT ms | `h800_sxm` (EMPIRICAL) tok/s/gpu | `gb300` (EMPIRICAL) BS | `gb300` (EMPIRICAL) TTFT ms | `gb300` (EMPIRICAL) tok/s/gpu | `ascend_950pr` (EMPIRICAL) BS | `ascend_950pr` (EMPIRICAL) TTFT ms | `ascend_950pr` (EMPIRICAL) tok/s/gpu | `h100_sxm` (EMPIRICAL) BS | `h100_sxm` (EMPIRICAL) TTFT ms | `h100_sxm` (EMPIRICAL) tok/s/gpu | `rtx4090_48gb` (EMPIRICAL) BS | `rtx4090_48gb` (EMPIRICAL) TTFT ms | `rtx4090_48gb` (EMPIRICAL) tok/s/gpu | `rtx_pro_5000` (EMPIRICAL) BS | `rtx_pro_5000` (EMPIRICAL) TTFT ms | `rtx_pro_5000` (EMPIRICAL) tok/s/gpu | `mi355x` (EMPIRICAL) BS | `mi355x` (EMPIRICAL) TTFT ms | `mi355x` (EMPIRICAL) tok/s/gpu | `h200_sxm` (EMPIRICAL) BS | `h200_sxm` (EMPIRICAL) TTFT ms | `h200_sxm` (EMPIRICAL) tok/s/gpu | `mi308x` (EMPIRICAL) BS | `mi308x` (EMPIRICAL) TTFT ms | `mi308x` (EMPIRICAL) tok/s/gpu | `ppu_m890l` (EMPIRICAL) BS | `ppu_m890l` (EMPIRICAL) TTFT ms | `ppu_m890l` (EMPIRICAL) tok/s/gpu | `rtx4090` (EMPIRICAL) BS | `rtx4090` (EMPIRICAL) TTFT ms | `rtx4090` (EMPIRICAL) tok/s/gpu | `ppu_m890p` (EMPIRICAL) BS | `ppu_m890p` (EMPIRICAL) TTFT ms | `ppu_m890p` (EMPIRICAL) tok/s/gpu | `ppu_m530` (EMPIRICAL) BS | `ppu_m530` (EMPIRICAL) TTFT ms | `ppu_m530` (EMPIRICAL) tok/s/gpu | `rtx5090` (EMPIRICAL) BS | `rtx5090` (EMPIRICAL) TTFT ms | `rtx5090` (EMPIRICAL) tok/s/gpu | `rtx_pro_6000` (EMPIRICAL) BS | `rtx_pro_6000` (EMPIRICAL) TTFT ms | `rtx_pro_6000` (EMPIRICAL) tok/s/gpu | `l20` (EMPIRICAL) BS | `l20` (EMPIRICAL) TTFT ms | `l20` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 64 | 4482.6 | **57110** | 14 | 4776.1 | **11725** | 2 | 3743.7 | **2137** | 2 | 4347.8 | **1840** | 25 | 4825.8 | **20722** | 6 | 4521.8 | **5308** | 6 | 4521.8 | **5308** | 9 | 4544.3 | **7922** | 15 | 4841.8 | **12392** | 24 | 4896.2 | **19607** | 40 | 4930.8 | **32449** | 4 | 4497.1 | **3558** | 8 | 4777.1 | **6698** | 25 | 4987.1 | **20052** | 18 | 3636.4 | **19800** | 4 | 4128.4 | **3876** | 3 | 3153.3 | **3806** | 1 | 1872.8 | **2136** | 64 | 4856.2 | **52716** | 64 | 4702.3 | **54442** | 64 | 4345.6 | **58910** | 4 | 4203.3 | **3806** | 4 | 4203.3 | **3806** | 37 | 4941.3 | **29952** | 39 | 4923.3 | **31686** | 38 | 4951.7 | **30697** | 8 | 4580.8 | **6986** | 40 | 4933.3 | **32433** | 5 | 4546.8 | **4399** | 15 | 4959.1 | **12099** | 1 | 3527.5 | **1134** | 2 | 4213.9 | **1898** | 21 | 4832.8 | **17382** | 15 | 4912.0 | **12215** | 5 | 4307.1 | **4644** | 16 | 4953.4 | **12920** | 1 | 3527.5 | **1134** | 16 | 4717.4 | **13567** | 9 | 4766.5 | **7553** | 2 | 4018.1 | **1991** | 2 | 3966.6 | **2017** | 1 | 4050.4 | **988** |
| 32000 | 5 | 4335.6 | **36904** | 1 | 5540.4 | **5776** | 1 | 17056.4 | **1876** | 1 | 20272.2 | **1580** | 1 | 3208.1 | **9975** | 1 | 10690.4 | **2992** | 1 | 10690.4 | **2992** | 1 | 5764.5 | **5552** | 1 | 3280.5 | **9756** | 1 | 3434.8 | **9316** | 3 | 3781.8 | **25384** | 1 | 11505.8 | **2780** | 1 | 8175.9 | **3912** | 2 | 4587.7 | **13952** | 2 | 4627.9 | **13828** | 1 | 9634.7 | **3320** | 1 | 10052.2 | **3184** | 1 | 17056.4 | **1876** | 5 | 4569.1 | **35020** | 5 | 4319.5 | **37041** | 6 | 4915.6 | **39059** | 1 | 16168.4 | **1980** | 1 | 16168.4 | **1980** | 3 | 4741.2 | **20248** | 3 | 4566.1 | **21024** | 3 | 4510.3 | **21284** | 1 | 5742.9 | **5572** | 3 | 4343.1 | **22104** | 1 | 10144.9 | **3152** | 1 | 3811.3 | **8396** | 1 | 31638.6 | **1012** | 1 | 21020.5 | **1524** | 2 | 4598.0 | **13920** | 1 | 3786.2 | **8452** | 1 | 12551.3 | **2548** | 1 | 5483.2 | **5836** | 1 | 31638.6 | **1012** | 1 | 5133.6 | **6234** | 1 | 8921.8 | **3586** | 1 | 18790.7 | **1704** | 1 | 18141.8 | **1764** | 1 | 37157.0 | **860** |
| 64000 | 2 | 4870.7 | **26280** | 1 | 17502.9 | **3657** | 1 | 38882.6 | **1648** | 1 | 47140.9 | **1360** | 1 | 10214.4 | **6266** | 1 | 32034.6 | **2000** | 1 | 32034.6 | **2000** | 1 | 15469.8 | **4144** | 1 | 8152.9 | **7848** | 1 | 10985.3 | **5826** | 1 | 3148.5 | **20328** | 1 | 28754.9 | **2224** | 1 | 24118.7 | **2656** | 1 | 6182.3 | **10352** | 1 | 6222.5 | **10288** | 1 | 22421.6 | **2856** | 1 | 23866.2 | **2680** | 1 | 38882.6 | **1648** | 1 | 2529.7 | **25296** | 2 | 4717.7 | **27132** | 2 | 4539.4 | **28198** | 1 | 50088.4 | **1280** | 1 | 50088.4 | **1280** | 1 | 4331.7 | **14776** | 1 | 4214.9 | **15184** | 1 | 4060.9 | **15760** | 1 | 14134.0 | **4528** | 1 | 3949.5 | **16205** | 1 | 26852.7 | **2384** | 1 | 10272.2 | **6232** | 1 | 71221.8 | **896** | 1 | 51608.3 | **1240** | 1 | 5642.4 | **11344** | 1 | 10222.0 | **6264** | 1 | 38042.4 | **1680** | 1 | 17821.0 | **3591** | 1 | 71221.8 | **896** | 1 | 16592.8 | **3857** | 1 | 28542.1 | **2242** | 1 | 43846.3 | **1456** | 1 | 41532.4 | **1544** | 1 | 85303.5 | **752** |
# 各 ISL 详细拆解

## ISL=4000, `b300_sxm` (SOL), BS=64, TTFT=4482.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 331.553 | 7.9% | `context_qkv_gemm` (query_gemm, compute): GEMM 256000×9216×4096 (nvfp4)  → 单次 **1.4726 ms** × 94 层 = **138.421 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 256000×4096×8192 (nvfp4)  → 单次 **1.3089 ms** × 94 层 = **123.041 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.7457 ms** × 94 层 = **70.092 ms** |
| Logits + Other | 0.262 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.2621 ms** × 1 层 = **0.262 ms** |
| * Elementwise / Norm | 197.132 | 4.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 8,388,608,000B  → 单次 **1.0486 ms** × 94 层 = **98.566 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 8,388,608,000B  → 单次 **1.0486 ms** × 94 层 = **98.566 ms** |
| * GEMM | 25.424 | 0.6% | `context_router_gemm` (query_gemm, memory): GEMM 256000×128×4096 (float16)  → 单次 **0.2705 ms** × 94 层 = **25.424 ms** |
| * MoE Communication | 3094.151 | 73.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=4096, D+C=8,388,608,000+16,777,216,000B, intra on bw=900,000,000,000B/s  → 单次 **32.9165 ms** × 94 层 = **3094.151 ms** |
| * MoE Compute | 553.683 | 13.2% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **5.8902 ms** × 94 层 = **553.683 ms** |
| **总计** | **4202.205** | **100%** | |

> 通信合计:3094.15 ms(73.6%)  — 计算合计:1108.05 ms(26.4%)  — 通信/计算 = 2.79×

## ISL=4000, `ppu_m530` (SOL), BS=14, TTFT=4776.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 904.962 | 21.5% | `context_qkv_gemm` (query_gemm, compute): GEMM 56000×9216×4096 (nvfp4)  → 单次 **4.3054 ms** × 94 层 = **404.703 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 56000×4096×8192 (nvfp4)  → 单次 **3.8270 ms** × 94 层 = **359.736 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **1.4949 ms** × 94 层 = **140.522 ms** |
| Logits + Other | 0.191 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1911 ms** × 1 层 = **0.191 ms** |
| * Elementwise / Norm | 143.742 | 3.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.7646 ms** × 94 层 = **71.871 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.7646 ms** × 94 层 = **71.871 ms** |
| * GEMM | 22.438 | 0.5% | `context_router_gemm` (query_gemm, compute): GEMM 56000×128×4096 (float16)  → 单次 **0.2387 ms** × 94 层 = **22.438 ms** |
| * MoE Communication | 1523.857 | 36.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=56000·topk=8, H=4096, D+C=1,835,008,000+3,670,016,000B, intra on bw=400,000,000,000B/s  → 单次 **16.2112 ms** × 94 层 = **1523.857 ms** |
| * MoE Compute | 1618.813 | 38.4% | `context_moe` (query_moe, compute): MoE tok=3584000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **17.2214 ms** × 94 层 = **1618.813 ms** |
| **总计** | **4214.004** | **100%** | |

> 通信合计:1523.86 ms(36.2%)  — 计算合计:2690.15 ms(63.8%)  — 通信/计算 = 0.57×

## ISL=4000, `rtx4090_48gb` (SOL), BS=2, TTFT=3743.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 177.151 | 4.8% | `context_qkv_gemm` (query_gemm, compute): GEMM 8000×9216×4096 (fp8)  → 单次 **0.9137 ms** × 94 层 = **85.891 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 8000×4096×8192 (fp8)  → 单次 **0.8122 ms** × 94 层 = **76.348 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.1586 ms** × 94 层 = **14.912 ms** |
| Logits + Other | 0.065 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 65,536,000B  → 单次 **0.0650 ms** × 1 层 = **0.065 ms** |
| * Elementwise / Norm | 48.892 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.2601 ms** × 94 层 = **24.446 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.2601 ms** × 94 层 = **24.446 ms** |
| * GEMM | 6.400 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 8000×128×4096 (float16)  → 单次 **0.0681 ms** × 94 层 = **6.400 ms** |
| * MoE Communication | 3107.956 | 84.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=8000·topk=8, H=4096, D+C=262,144,000+524,288,000B, intra on bw=28,000,000,000B/s  → 单次 **33.0634 ms** × 94 层 = **3107.956 ms** |
| * MoE Compute | 343.565 | 9.3% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **3.6549 ms** × 94 层 = **343.565 ms** |
| **总计** | **3684.029** | **100%** | |

> 通信合计:3107.96 ms(84.4%)  — 计算合计:576.07 ms(15.6%)  — 通信/计算 = 5.40×

## ISL=4000, `l20` (SOL), BS=2, TTFT=4347.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 244.973 | 5.7% | `context_qkv_gemm` (query_gemm, compute): GEMM 8000×9216×4096 (fp8)  → 单次 **1.2636 ms** × 94 层 = **118.774 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 8000×4096×8192 (fp8)  → 单次 **1.1232 ms** × 94 层 = **105.577 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.2194 ms** × 94 层 = **20.621 ms** |
| Logits + Other | 0.076 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 65,536,000B  → 单次 **0.0759 ms** × 1 层 = **0.076 ms** |
| * Elementwise / Norm | 57.041 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.3034 ms** × 94 层 = **28.520 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.3034 ms** × 94 层 = **28.520 ms** |
| * GEMM | 7.467 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 8000×128×4096 (float16)  → 单次 **0.0794 ms** × 94 层 = **7.467 ms** |
| * MoE Communication | 3480.685 | 81.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=8000·topk=8, H=4096, D+C=262,144,000+524,288,000B, intra on bw=25,000,000,000B/s  → 单次 **37.0286 ms** × 94 层 = **3480.685 ms** |
| * MoE Compute | 475.097 | 11.1% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **5.0542 ms** × 94 层 = **475.097 ms** |
| **总计** | **4265.338** | **100%** | |

> 通信合计:3480.69 ms(81.6%)  — 计算合计:784.65 ms(18.4%)  — 通信/计算 = 4.44×

## ISL=4000, `ppu_m890p` (SOL), BS=25, TTFT=4825.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 955.973 | 22.6% | `context_qkv_gemm` (query_gemm, compute): GEMM 100000×9216×4096 (nvfp4)  → 单次 **4.5480 ms** × 94 层 = **427.516 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 100000×4096×8192 (nvfp4)  → 单次 **4.0427 ms** × 94 层 = **380.014 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **1.5792 ms** × 94 层 = **148.443 ms** |
| Logits + Other | 0.241 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 819,200,000B  → 单次 **0.2409 ms** × 1 层 = **0.241 ms** |
| * Elementwise / Norm | 181.188 | 4.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,276,800,000B  → 单次 **0.9638 ms** × 94 层 = **90.594 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,276,800,000B  → 单次 **0.9638 ms** × 94 层 = **90.594 ms** |
| * GEMM | 23.751 | 0.6% | `context_router_gemm` (query_gemm, compute): GEMM 100000×128×4096 (float16)  → 单次 **0.2527 ms** × 94 层 = **23.751 ms** |
| * MoE Communication | 1360.788 | 32.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=100000·topk=8, H=4096, D+C=3,276,800,000+6,553,600,000B, intra on bw=800,000,000,000B/s  → 单次 **14.4765 ms** × 94 层 = **1360.788 ms** |
| * MoE Compute | 1710.063 | 40.4% | `context_moe` (query_moe, compute): MoE tok=6400000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **18.1922 ms** × 94 层 = **1710.063 ms** |
| **总计** | **4232.004** | **100%** | |

> 通信合计:1360.79 ms(32.2%)  — 计算合计:2871.22 ms(67.8%)  — 通信/计算 = 0.47×

## ISL=4000, `h20_96gb` (SOL), BS=6, TTFT=4521.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1186.790 | 28.8% | `context_qkv_gemm` (query_gemm, compute): GEMM 24000×9216×4096 (fp8)  → 单次 **6.1214 ms** × 94 层 = **575.413 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 24000×4096×8192 (fp8)  → 单次 **5.4413 ms** × 94 层 = **511.478 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **1.0627 ms** × 94 层 = **99.898 ms** |
| Logits + Other | 0.048 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0480 ms** × 1 层 = **0.048 ms** |
| * Elementwise / Norm | 36.061 | 0.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 94 层 = **18.030 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 94 层 = **18.030 ms** |
| * GEMM | 15.984 | 0.4% | `context_router_gemm` (query_gemm, compute): GEMM 24000×128×4096 (float16)  → 单次 **0.1700 ms** × 94 层 = **15.984 ms** |
| * MoE Communication | 581.681 | 14.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=24000·topk=8, H=4096, D+C=786,432,000+1,572,864,000B, intra on bw=450,000,000,000B/s  → 单次 **6.1881 ms** × 94 层 = **581.681 ms** |
| * MoE Compute | 2301.653 | 55.8% | `context_moe` (query_moe, compute): MoE tok=192000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **24.4857 ms** × 94 层 = **2301.653 ms** |
| **总计** | **4122.216** | **100%** | |

> 通信合计:581.68 ms(14.1%)  — 计算合计:3540.53 ms(85.9%)  — 通信/计算 = 0.16×

## ISL=4000, `h20` (SOL), BS=6, TTFT=4521.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1186.790 | 28.8% | `context_qkv_gemm` (query_gemm, compute): GEMM 24000×9216×4096 (fp8)  → 单次 **6.1214 ms** × 94 层 = **575.413 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 24000×4096×8192 (fp8)  → 单次 **5.4413 ms** × 94 层 = **511.478 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **1.0627 ms** × 94 层 = **99.898 ms** |
| Logits + Other | 0.048 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0480 ms** × 1 层 = **0.048 ms** |
| * Elementwise / Norm | 36.061 | 0.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 94 层 = **18.030 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 94 层 = **18.030 ms** |
| * GEMM | 15.984 | 0.4% | `context_router_gemm` (query_gemm, compute): GEMM 24000×128×4096 (float16)  → 单次 **0.1700 ms** × 94 层 = **15.984 ms** |
| * MoE Communication | 581.681 | 14.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=24000·topk=8, H=4096, D+C=786,432,000+1,572,864,000B, intra on bw=450,000,000,000B/s  → 单次 **6.1881 ms** × 94 层 = **581.681 ms** |
| * MoE Compute | 2301.653 | 55.8% | `context_moe` (query_moe, compute): MoE tok=192000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **24.4857 ms** × 94 层 = **2301.653 ms** |
| **总计** | **4122.216** | **100%** | |

> 通信合计:581.68 ms(14.1%)  — 计算合计:3540.53 ms(85.9%)  — 通信/计算 = 0.16×

## ISL=4000, `ascend_950pr` (SOL), BS=9, TTFT=4544.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 357.056 | 8.3% | `context_qkv_gemm` (query_gemm, compute): GEMM 36000×9216×4096 (nvfp4)  → 单次 **1.6987 ms** × 94 层 = **159.677 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 36000×4096×8192 (nvfp4)  → 单次 **1.5099 ms** × 94 层 = **141.935 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.5898 ms** × 94 层 = **55.444 ms** |
| Logits + Other | 0.184 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 294,912,000B  → 单次 **0.1843 ms** × 1 层 = **0.184 ms** |
| * Elementwise / Norm | 138.609 | 3.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.7373 ms** × 94 层 = **69.304 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.7373 ms** × 94 层 = **69.304 ms** |
| * GEMM | 17.929 | 0.4% | `context_router_gemm` (query_gemm, memory): GEMM 36000×128×4096 (float16)  → 单次 **0.1907 ms** × 94 层 = **17.929 ms** |
| * MoE Communication | 3170.077 | 73.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=36000·topk=8, H=4096, D+C=1,179,648,000+2,359,296,000B, intra on bw=1.500e+11B/s  → 单次 **33.7242 ms** × 94 层 = **3170.077 ms** |
| * MoE Compute | 638.709 | 14.8% | `context_moe` (query_moe, compute): MoE tok=144000·topk=8, H=4096, I=1536, E=128/EP=4  → 单次 **6.7948 ms** × 94 层 = **638.709 ms** |
| **总计** | **4322.564** | **100%** | |

> 通信合计:3170.08 ms(73.3%)  — 计算合计:1152.49 ms(26.7%)  — 通信/计算 = 2.75×

## ISL=4000, `h800_sxm` (SOL), BS=15, TTFT=4841.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 443.772 | 9.5% | `context_qkv_gemm` (query_gemm, compute): GEMM 60000×9216×4096 (fp8)  → 单次 **2.2890 ms** × 94 层 = **215.162 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 60000×4096×8192 (fp8)  → 单次 **2.0346 ms** × 94 层 = **191.255 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.3974 ms** × 94 层 = **37.355 ms** |
| Logits + Other | 0.147 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 491,520,000B  → 单次 **0.1467 ms** × 1 层 = **0.147 ms** |
| * Elementwise / Norm | 110.335 | 2.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,966,080,000B  → 单次 **0.5869 ms** × 94 层 = **55.168 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,966,080,000B  → 单次 **0.5869 ms** × 94 层 = **55.168 ms** |
| * GEMM | 14.252 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 60000×128×4096 (float16)  → 单次 **0.1516 ms** × 94 层 = **14.252 ms** |
| * MoE Communication | 3263.260 | 69.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=60000·topk=8, H=4096, D+C=1,966,080,000+3,932,160,000B, intra on bw=200,000,000,000B/s  → 单次 **34.7155 ms** × 94 层 = **3263.260 ms** |
| * MoE Compute | 860.648 | 18.3% | `context_moe` (query_moe, compute): MoE tok=480000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **9.1558 ms** × 94 层 = **860.648 ms** |
| **总计** | **4692.414** | **100%** | |

> 通信合计:3263.26 ms(69.5%)  — 计算合计:1429.15 ms(30.5%)  — 通信/计算 = 2.28×

## ISL=4000, `ppu_m890l` (SOL), BS=24, TTFT=4896.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 994.412 | 23.2% | `context_qkv_gemm` (query_gemm, compute): GEMM 96000×9216×4096 (nvfp4)  → 单次 **4.7309 ms** × 94 层 = **444.706 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 96000×4096×8192 (nvfp4)  → 单次 **4.2053 ms** × 94 层 = **395.294 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **1.6427 ms** × 94 层 = **154.412 ms** |
| Logits + Other | 0.231 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.2313 ms** × 1 层 = **0.231 ms** |
| * Elementwise / Norm | 173.940 | 4.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.9252 ms** × 94 层 = **86.970 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.9252 ms** × 94 层 = **86.970 ms** |
| * GEMM | 24.706 | 0.6% | `context_router_gemm` (query_gemm, compute): GEMM 96000×128×4096 (float16)  → 单次 **0.2628 ms** × 94 层 = **24.706 ms** |
| * MoE Communication | 1306.432 | 30.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=96000·topk=8, H=4096, D+C=3,145,728,000+6,291,456,000B, intra on bw=800,000,000,000B/s  → 单次 **13.8982 ms** × 94 层 = **1306.432 ms** |
| * MoE Compute | 1778.823 | 41.6% | `context_moe` (query_moe, compute): MoE tok=6144000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **18.9236 ms** × 94 层 = **1778.823 ms** |
| **总计** | **4278.544** | **100%** | |

> 通信合计:1306.43 ms(30.5%)  — 计算合计:2972.11 ms(69.5%)  — 通信/计算 = 0.44×

## ISL=4000, `mi355x` (SOL), BS=40, TTFT=4930.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 252.242 | 5.3% | `context_qkv_gemm` (query_gemm, compute): GEMM 160000×9216×4096 (nvfp4)  → 单次 **1.2000 ms** × 94 层 = **112.804 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 160000×4096×8192 (nvfp4)  → 单次 **1.0667 ms** × 94 层 = **100.270 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.4167 ms** × 94 层 = **39.168 ms** |
| Logits + Other | 0.164 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.1638 ms** × 1 层 = **0.164 ms** |
| * Elementwise / Norm | 123.208 | 2.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **0.6554 ms** × 94 层 = **61.604 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **0.6554 ms** × 94 层 = **61.604 ms** |
| * GEMM | 15.895 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 160000×128×4096 (float16)  → 单次 **0.1691 ms** × 94 层 = **15.895 ms** |
| * MoE Communication | 3931.427 | 82.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=160000·topk=8, H=4096, D+C=5,242,880,000+10,485,760,000B, intra on bw=5.375e+11B/s  → 单次 **41.8237 ms** × 94 层 = **3931.427 ms** |
| * MoE Compute | 451.215 | 9.5% | `context_moe` (query_moe, compute): MoE tok=1280000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **4.8002 ms** × 94 层 = **451.215 ms** |
| **总计** | **4774.150** | **100%** | |

> 通信合计:3931.43 ms(82.3%)  — 计算合计:842.72 ms(17.7%)  — 通信/计算 = 4.67×

## ISL=4000, `rtx_pro_5000` (SOL), BS=4, TTFT=4497.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 231.245 | 5.3% | `context_qkv_gemm` (query_gemm, compute): GEMM 16000×9216×4096 (nvfp4)  → 单次 **1.1001 ms** × 94 层 = **103.414 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×4096×8192 (nvfp4)  → 单次 **0.9779 ms** × 94 层 = **91.923 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.3820 ms** × 94 层 = **35.908 ms** |
| Logits + Other | 0.098 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 131,072,000B  → 单次 **0.0975 ms** × 1 层 = **0.098 ms** |
| * Elementwise / Norm | 73.338 | 1.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.3901 ms** × 94 层 = **36.669 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.3901 ms** × 94 层 = **36.669 ms** |
| * GEMM | 9.527 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 16000×128×4096 (float16)  → 单次 **0.1014 ms** × 94 层 = **9.527 ms** |
| * MoE Communication | 3625.635 | 83.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=48,000,000,000B/s  → 单次 **38.5706 ms** × 94 层 = **3625.635 ms** |
| * MoE Compute | 413.655 | 9.5% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **4.4006 ms** × 94 层 = **413.655 ms** |
| **总计** | **4353.497** | **100%** | |

> 通信合计:3625.64 ms(83.3%)  — 计算合计:727.86 ms(16.7%)  — 通信/计算 = 4.98×

## ISL=4000, `mi308x` (SOL), BS=8, TTFT=4777.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1153.661 | 26.3% | `context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (fp8)  → 单次 **5.9505 ms** × 94 层 = **559.351 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (fp8)  → 单次 **5.2894 ms** × 94 层 = **497.201 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **1.0331 ms** × 94 层 = **97.110 ms** |
| Logits + Other | 0.049 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.0495 ms** × 1 层 = **0.049 ms** |
| * Elementwise / Norm | 37.195 | 0.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.1978 ms** × 94 层 = **18.597 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.1978 ms** × 94 层 = **18.597 ms** |
| * GEMM | 15.538 | 0.4% | `context_router_gemm` (query_gemm, compute): GEMM 32000×128×4096 (float16)  → 单次 **0.1653 ms** × 94 层 = **15.538 ms** |
| * MoE Communication | 944.796 | 21.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=4.480e+11B/s  → 单次 **10.0510 ms** × 94 层 = **944.796 ms** |
| * MoE Compute | 2237.403 | 51.0% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **23.8022 ms** × 94 层 = **2237.403 ms** |
| **总计** | **4388.642** | **100%** | |

> 通信合计:944.80 ms(21.5%)  — 计算合计:3443.85 ms(78.5%)  — 通信/计算 = 0.27×

## ISL=4000, `h200_sxm` (SOL), BS=25, TTFT=4987.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 739.994 | 15.6% | `context_qkv_gemm` (query_gemm, compute): GEMM 100000×9216×4096 (fp8)  → 单次 **3.8169 ms** × 94 层 = **358.785 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 100000×4096×8192 (fp8)  → 单次 **3.3928 ms** × 94 层 = **318.920 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.6627 ms** × 94 层 = **62.289 ms** |
| Logits + Other | 0.171 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 819,200,000B  → 单次 **0.1707 ms** × 1 层 = **0.171 ms** |
| * Elementwise / Norm | 128.341 | 2.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,276,800,000B  → 单次 **0.6827 ms** × 94 层 = **64.171 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,276,800,000B  → 单次 **0.6827 ms** × 94 层 = **64.171 ms** |
| * GEMM | 16.565 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 100000×128×4096 (float16)  → 单次 **0.1762 ms** × 94 层 = **16.565 ms** |
| * MoE Communication | 2417.717 | 51.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=100000·topk=8, H=4096, D+C=3,276,800,000+6,553,600,000B, intra on bw=450,000,000,000B/s  → 单次 **25.7204 ms** × 94 层 = **2417.717 ms** |
| * MoE Compute | 1435.139 | 30.3% | `context_moe` (query_moe, compute): MoE tok=800000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **15.2674 ms** × 94 层 = **1435.139 ms** |
| **总计** | **4737.926** | **100%** | |

> 通信合计:2417.72 ms(51.0%)  — 计算合计:2320.21 ms(49.0%)  — 通信/计算 = 1.04×

## ISL=4000, `h100_sxm` (SOL), BS=18, TTFT=3636.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 532.796 | 15.4% | `context_qkv_gemm` (query_gemm, compute): GEMM 72000×9216×4096 (fp8)  → 单次 **2.7481 ms** × 94 层 = **258.325 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 72000×4096×8192 (fp8)  → 单次 **2.4428 ms** × 94 层 = **229.622 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.4771 ms** × 94 层 = **44.848 ms** |
| Logits + Other | 0.176 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.1761 ms** × 1 层 = **0.176 ms** |
| * Elementwise / Norm | 132.402 | 3.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,359,296,000B  → 单次 **0.7043 ms** × 94 层 = **66.201 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,359,296,000B  → 单次 **0.7043 ms** × 94 层 = **66.201 ms** |
| * GEMM | 17.097 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 72000×128×4096 (float16)  → 单次 **0.1819 ms** × 94 层 = **17.097 ms** |
| * MoE Communication | 1741.283 | 50.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=72000·topk=8, H=4096, D+C=2,359,296,000+4,718,592,000B, intra on bw=450,000,000,000B/s  → 单次 **18.5243 ms** × 94 层 = **1741.283 ms** |
| * MoE Compute | 1033.300 | 29.9% | `context_moe` (query_moe, compute): MoE tok=576000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **10.9926 ms** × 94 层 = **1033.300 ms** |
| **总计** | **3457.053** | **100%** | |

> 通信合计:1741.28 ms(50.4%)  — 计算合计:1715.77 ms(49.6%)  — 通信/计算 = 1.01×

## ISL=4000, `rtx_pro_6000` (SOL), BS=4, TTFT=4128.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 126.954 | 3.1% | `context_qkv_gemm` (query_gemm, compute): GEMM 16000×9216×4096 (nvfp4)  → 单次 **0.6040 ms** × 94 层 = **56.774 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×4096×8192 (nvfp4)  → 单次 **0.5369 ms** × 94 层 = **50.466 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.2097 ms** × 94 层 = **19.714 ms** |
| Logits + Other | 0.082 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 131,072,000B  → 单次 **0.0821 ms** × 1 层 = **0.082 ms** |
| * Elementwise / Norm | 61.720 | 1.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.3283 ms** × 94 层 = **30.860 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.3283 ms** × 94 层 = **30.860 ms** |
| * GEMM | 8.018 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 16000×128×4096 (float16)  → 单次 **0.0853 ms** × 94 层 = **8.018 ms** |
| * MoE Communication | 3625.635 | 89.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=48,000,000,000B/s  → 单次 **38.5706 ms** × 94 层 = **3625.635 ms** |
| * MoE Compute | 227.096 | 5.6% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **2.4159 ms** × 94 层 = **227.096 ms** |
| **总计** | **4049.505** | **100%** | |

> 通信合计:3625.64 ms(89.5%)  — 计算合计:423.87 ms(10.5%)  — 通信/计算 = 8.55×

## ISL=4000, `rtx5090` (SOL), BS=3, TTFT=3153.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 113.508 | 3.7% | `context_qkv_gemm` (query_gemm, compute): GEMM 12000×9216×4096 (nvfp4)  → 单次 **0.5399 ms** × 94 层 = **50.752 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 12000×4096×8192 (nvfp4)  → 单次 **0.4799 ms** × 94 层 = **45.113 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.1877 ms** × 94 层 = **17.643 ms** |
| Logits + Other | 0.055 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0546 ms** × 1 层 = **0.055 ms** |
| * Elementwise / Norm | 41.069 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2185 ms** × 94 层 = **20.535 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2185 ms** × 94 层 = **20.535 ms** |
| * GEMM | 5.349 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 12000×128×4096 (float16)  → 单次 **0.0569 ms** × 94 层 = **5.349 ms** |
| * MoE Communication | 2719.696 | 88.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=12000·topk=8, H=4096, D+C=393,216,000+786,432,000B, intra on bw=48,000,000,000B/s  → 单次 **28.9329 ms** × 94 层 = **2719.696 ms** |
| * MoE Compute | 203.006 | 6.6% | `context_moe` (query_moe, compute): MoE tok=96000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **2.1596 ms** × 94 层 = **203.006 ms** |
| **总计** | **3082.683** | **100%** | |

> 通信合计:2719.70 ms(88.2%)  — 计算合计:362.99 ms(11.8%)  — 通信/计算 = 7.49×

## ISL=4000, `rtx4090` (SOL), BS=1, TTFT=1872.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 88.576 | 4.8% | `context_qkv_gemm` (query_gemm, compute): GEMM 4000×9216×4096 (fp8)  → 单次 **0.4569 ms** × 94 层 = **42.946 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 4000×4096×8192 (fp8)  → 单次 **0.4061 ms** × 94 层 = **38.174 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.0793 ms** × 94 层 = **7.456 ms** |
| Logits + Other | 0.033 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 32,768,000B  → 单次 **0.0325 ms** × 1 层 = **0.033 ms** |
| * Elementwise / Norm | 24.446 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 131,072,000B  → 单次 **0.1300 ms** × 94 层 = **12.223 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 131,072,000B  → 单次 **0.1300 ms** × 94 层 = **12.223 ms** |
| * GEMM | 3.249 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 4000×128×4096 (float16)  → 单次 **0.0346 ms** × 94 层 = **3.249 ms** |
| * MoE Communication | 1554.918 | 84.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=4000·topk=8, H=4096, D+C=131,072,000+262,144,000B, intra on bw=28,000,000,000B/s  → 单次 **16.5417 ms** × 94 层 = **1554.918 ms** |
| * MoE Compute | 171.782 | 9.3% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **1.8275 ms** × 94 层 = **171.782 ms** |
| **总计** | **1843.004** | **100%** | |

> 通信合计:1554.92 ms(84.4%)  — 计算合计:288.09 ms(15.6%)  — 通信/计算 = 5.40×

## ISL=4000, `b200_sxm` (SOL), BS=64, TTFT=4856.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 451.389 | 9.9% | `context_qkv_gemm` (query_gemm, compute): GEMM 256000×9216×4096 (nvfp4)  → 单次 **2.1475 ms** × 94 层 = **201.863 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 256000×4096×8192 (nvfp4)  → 单次 **1.9089 ms** × 94 层 = **179.434 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.7457 ms** × 94 层 = **70.092 ms** |
| Logits + Other | 0.262 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.2621 ms** × 1 层 = **0.262 ms** |
| * Elementwise / Norm | 197.132 | 4.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 8,388,608,000B  → 单次 **1.0486 ms** × 94 层 = **98.566 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 8,388,608,000B  → 单次 **1.0486 ms** × 94 层 = **98.566 ms** |
| * GEMM | 25.424 | 0.6% | `context_router_gemm` (query_gemm, memory): GEMM 256000×128×4096 (float16)  → 单次 **0.2705 ms** × 94 层 = **25.424 ms** |
| * MoE Communication | 3094.151 | 67.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=4096, D+C=8,388,608,000+16,777,216,000B, intra on bw=900,000,000,000B/s  → 单次 **32.9165 ms** × 94 层 = **3094.151 ms** |
| * MoE Compute | 807.454 | 17.6% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **8.5899 ms** × 94 层 = **807.454 ms** |
| **总计** | **4575.813** | **100%** | |

> 通信合计:3094.15 ms(67.6%)  — 计算合计:1481.66 ms(32.4%)  — 通信/计算 = 2.09×

## ISL=4000, `gb200` (SOL), BS=64, TTFT=4702.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 406.250 | 9.1% | `context_qkv_gemm` (query_gemm, compute): GEMM 256000×9216×4096 (nvfp4)  → 单次 **1.9327 ms** × 94 层 = **181.677 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 256000×4096×8192 (nvfp4)  → 单次 **1.7180 ms** × 94 层 = **161.491 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.6711 ms** × 94 层 = **63.082 ms** |
| Logits + Other | 0.262 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.2621 ms** × 1 层 = **0.262 ms** |
| * Elementwise / Norm | 197.132 | 4.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 8,388,608,000B  → 单次 **1.0486 ms** × 94 层 = **98.566 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 8,388,608,000B  → 单次 **1.0486 ms** × 94 层 = **98.566 ms** |
| * GEMM | 25.424 | 0.6% | `context_router_gemm` (query_gemm, memory): GEMM 256000×128×4096 (float16)  → 单次 **0.2705 ms** × 94 层 = **25.424 ms** |
| * MoE Communication | 3094.151 | 69.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=4096, D+C=8,388,608,000+16,777,216,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **32.9165 ms** × 94 层 = **3094.151 ms** |
| * MoE Compute | 726.708 | 16.3% | `context_moe` (query_moe, compute): MoE tok=16384000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **7.7309 ms** × 94 层 = **726.708 ms** |
| **总计** | **4449.928** | **100%** | |

> 通信合计:3094.15 ms(69.5%)  — 计算合计:1355.78 ms(30.5%)  — 通信/计算 = 2.28×

## ISL=4000, `gb300` (SOL), BS=64, TTFT=4345.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 291.861 | 7.1% | `context_qkv_gemm` (query_gemm, compute): GEMM 256000×9216×4096 (nvfp4)  → 单次 **1.2885 ms** × 94 层 = **121.118 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 256000×4096×8192 (nvfp4)  → 单次 **1.1453 ms** × 94 层 = **107.661 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.6711 ms** × 94 层 = **63.082 ms** |
| Logits + Other | 0.262 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.2621 ms** × 1 层 = **0.262 ms** |
| * Elementwise / Norm | 197.132 | 4.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 8,388,608,000B  → 单次 **1.0486 ms** × 94 层 = **98.566 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 8,388,608,000B  → 单次 **1.0486 ms** × 94 层 = **98.566 ms** |
| * GEMM | 25.424 | 0.6% | `context_router_gemm` (query_gemm, memory): GEMM 256000×128×4096 (float16)  → 单次 **0.2705 ms** × 94 层 = **25.424 ms** |
| * MoE Communication | 3094.151 | 75.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=4096, D+C=8,388,608,000+16,777,216,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **32.9165 ms** × 94 层 = **3094.151 ms** |
| * MoE Compute | 484.472 | 11.8% | `context_moe` (query_moe, compute): MoE tok=16384000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **5.1540 ms** × 94 层 = **484.472 ms** |
| **总计** | **4093.303** | **100%** | |

> 通信合计:3094.15 ms(75.6%)  — 计算合计:999.15 ms(24.4%)  — 通信/计算 = 3.10×

## ISL=32000, `h20_96gb` (SOL), BS=1, TTFT=10690.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2514.769 | 39.1% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **11.3360 ms** × 94 层 = **1065.580 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (fp8)  → 单次 **8.1619 ms** × 94 层 = **767.218 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (fp8)  → 单次 **7.2550 ms** × 94 层 = **681.971 ms** |
| Logits + Other | 0.064 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.0639 ms** × 1 层 = **0.064 ms** |
| * Elementwise / Norm | 48.081 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.2558 ms** × 94 层 = **24.041 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.2558 ms** × 94 层 = **24.041 ms** |
| * GEMM | 21.312 | 0.3% | `context_router_gemm` (query_gemm, compute): GEMM 32000×128×4096 (float16)  → 单次 **0.2267 ms** × 94 层 = **21.312 ms** |
| * MoE Communication | 774.948 | 12.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=450,000,000,000B/s  → 单次 **8.2441 ms** × 94 层 = **774.948 ms** |
| * MoE Compute | 3068.870 | 47.7% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **32.6476 ms** × 94 层 = **3068.870 ms** |
| **总计** | **6428.043** | **100%** | |

> 通信合计:774.95 ms(12.1%)  — 计算合计:5653.10 ms(87.9%)  — 通信/计算 = 0.14×

## ISL=32000, `b300_sxm` (SOL), BS=5, TTFT=4335.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 513.871 | 17.5% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **3.7283 ms** × 94 层 = **350.457 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 160000×9216×4096 (nvfp4)  → 单次 **0.9204 ms** × 94 层 = **86.513 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 160000×4096×8192 (nvfp4)  → 单次 **0.8181 ms** × 94 层 = **76.900 ms** |
| Logits + Other | 0.164 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.1638 ms** × 1 层 = **0.164 ms** |
| * Elementwise / Norm | 123.208 | 4.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **0.6554 ms** × 94 层 = **61.604 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **0.6554 ms** × 94 层 = **61.604 ms** |
| * GEMM | 15.895 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 160000×128×4096 (float16)  → 单次 **0.1691 ms** × 94 层 = **15.895 ms** |
| * MoE Communication | 1934.549 | 65.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=160000·topk=8, H=4096, D+C=5,242,880,000+10,485,760,000B, intra on bw=900,000,000,000B/s  → 单次 **20.5803 ms** × 94 层 = **1934.549 ms** |
| * MoE Compute | 346.052 | 11.8% | `context_moe` (query_moe, compute): MoE tok=1280000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **3.6814 ms** × 94 层 = **346.052 ms** |
| **总计** | **2933.738** | **100%** | |

> 通信合计:1934.55 ms(65.9%)  — 计算合计:999.19 ms(34.1%)  — 通信/计算 = 1.94×

## ISL=32000, `gb200` (SOL), BS=5, TTFT=4319.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 529.892 | 17.3% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **3.3554 ms** × 94 层 = **315.412 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 160000×9216×4096 (nvfp4)  → 单次 **1.2080 ms** × 94 层 = **113.548 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 160000×4096×8192 (nvfp4)  → 单次 **1.0737 ms** × 94 层 = **100.932 ms** |
| Logits + Other | 0.164 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.1638 ms** × 1 层 = **0.164 ms** |
| * Elementwise / Norm | 123.208 | 4.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **0.6554 ms** × 94 层 = **61.604 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **0.6554 ms** × 94 层 = **61.604 ms** |
| * GEMM | 15.895 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 160000×128×4096 (float16)  → 单次 **0.1691 ms** × 94 层 = **15.895 ms** |
| * MoE Communication | 1934.549 | 63.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=160000·topk=8, H=4096, D+C=5,242,880,000+10,485,760,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **20.5803 ms** × 94 层 = **1934.549 ms** |
| * MoE Compute | 454.193 | 14.9% | `context_moe` (query_moe, compute): MoE tok=10240000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **4.8318 ms** × 94 层 = **454.193 ms** |
| **总计** | **3057.900** | **100%** | |

> 通信合计:1934.55 ms(63.3%)  — 计算合计:1123.35 ms(36.7%)  — 通信/计算 = 1.72×

## ISL=32000, `b200_sxm` (SOL), BS=5, TTFT=4569.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 588.769 | 18.6% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **3.7283 ms** × 94 层 = **350.457 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 160000×9216×4096 (nvfp4)  → 单次 **1.3422 ms** × 94 层 = **126.165 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 160000×4096×8192 (nvfp4)  → 单次 **1.1930 ms** × 94 层 = **112.146 ms** |
| Logits + Other | 0.164 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.1638 ms** × 1 层 = **0.164 ms** |
| * Elementwise / Norm | 123.208 | 3.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **0.6554 ms** × 94 层 = **61.604 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **0.6554 ms** × 94 层 = **61.604 ms** |
| * GEMM | 15.895 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 160000×128×4096 (float16)  → 单次 **0.1691 ms** × 94 层 = **15.895 ms** |
| * MoE Communication | 1934.549 | 61.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=160000·topk=8, H=4096, D+C=5,242,880,000+10,485,760,000B, intra on bw=900,000,000,000B/s  → 单次 **20.5803 ms** × 94 层 = **1934.549 ms** |
| * MoE Compute | 504.659 | 15.9% | `context_moe` (query_moe, compute): MoE tok=1280000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **5.3687 ms** × 94 层 = **504.659 ms** |
| **总计** | **3167.243** | **100%** | |

> 通信合计:1934.55 ms(61.1%)  — 计算合计:1232.69 ms(38.9%)  — 通信/计算 = 1.57×

## ISL=32000, `h800_sxm` (SOL), BS=1, TTFT=3280.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 376.135 | 14.2% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **1.6955 ms** × 94 层 = **159.380 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (fp8)  → 单次 **1.2208 ms** × 94 层 = **114.753 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (fp8)  → 单次 **1.0851 ms** × 94 层 = **102.003 ms** |
| Logits + Other | 0.078 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.0783 ms** × 1 层 = **0.078 ms** |
| * Elementwise / Norm | 58.845 | 2.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.3130 ms** × 94 层 = **29.423 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.3130 ms** × 94 层 = **29.423 ms** |
| * GEMM | 7.615 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 32000×128×4096 (float16)  → 单次 **0.0810 ms** × 94 层 = **7.615 ms** |
| * MoE Communication | 1741.283 | 65.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=200,000,000,000B/s  → 单次 **18.5243 ms** × 94 层 = **1741.283 ms** |
| * MoE Compute | 459.012 | 17.4% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **4.8831 ms** × 94 层 = **459.012 ms** |
| **总计** | **2642.969** | **100%** | |

> 通信合计:1741.28 ms(65.9%)  — 计算合计:901.69 ms(34.1%)  — 通信/计算 = 1.93×

## ISL=32000, `gb300` (SOL), BS=6, TTFT=4915.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 550.078 | 16.2% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **4.0265 ms** × 94 层 = **378.494 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 192000×9216×4096 (nvfp4)  → 单次 **0.9664 ms** × 94 层 = **90.839 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 192000×4096×8192 (nvfp4)  → 单次 **0.8590 ms** × 94 层 = **80.745 ms** |
| Logits + Other | 0.197 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 1 层 = **0.197 ms** |
| * Elementwise / Norm | 147.849 | 4.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 94 层 = **73.925 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 94 层 = **73.925 ms** |
| * GEMM | 19.071 | 0.6% | `context_router_gemm` (query_gemm, memory): GEMM 192000×128×4096 (float16)  → 单次 **0.2029 ms** × 94 层 = **19.071 ms** |
| * MoE Communication | 2321.083 | 68.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=192000·topk=8, H=4096, D+C=6,291,456,000+12,582,912,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **24.6924 ms** × 94 层 = **2321.083 ms** |
| * MoE Compute | 363.354 | 10.7% | `context_moe` (query_moe, compute): MoE tok=12288000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **3.8655 ms** × 94 层 = **363.354 ms** |
| **总计** | **3401.632** | **100%** | |

> 通信合计:2321.08 ms(68.2%)  — 计算合计:1080.55 ms(31.8%)  — 通信/计算 = 2.15×

## ISL=32000, `ascend_950pr` (SOL), BS=1, TTFT=5764.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 662.365 | 15.8% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **4.1943 ms** × 94 层 = **394.265 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (nvfp4)  → 单次 **1.5099 ms** × 94 层 = **141.935 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (nvfp4)  → 单次 **1.3422 ms** × 94 层 = **126.165 ms** |
| Logits + Other | 0.164 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.1638 ms** × 1 层 = **0.164 ms** |
| * Elementwise / Norm | 123.208 | 2.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.6554 ms** × 94 层 = **61.604 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.6554 ms** × 94 层 = **61.604 ms** |
| * GEMM | 15.944 | 0.4% | `context_router_gemm` (query_gemm, memory): GEMM 32000×128×4096 (float16)  → 单次 **0.1696 ms** × 94 层 = **15.944 ms** |
| * MoE Communication | 2818.056 | 67.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=1.500e+11B/s  → 单次 **29.9793 ms** × 94 层 = **2818.056 ms** |
| * MoE Compute | 567.741 | 13.6% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=4  → 单次 **6.0398 ms** × 94 层 = **567.741 ms** |
| **总计** | **4187.477** | **100%** | |

> 通信合计:2818.06 ms(67.3%)  — 计算合计:1369.42 ms(32.7%)  — 通信/计算 = 2.06×

## ISL=32000, `h20` (SOL), BS=1, TTFT=10690.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2514.769 | 39.1% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **11.3360 ms** × 94 层 = **1065.580 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (fp8)  → 单次 **8.1619 ms** × 94 层 = **767.218 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (fp8)  → 单次 **7.2550 ms** × 94 层 = **681.971 ms** |
| Logits + Other | 0.064 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.0639 ms** × 1 层 = **0.064 ms** |
| * Elementwise / Norm | 48.081 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.2558 ms** × 94 层 = **24.041 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.2558 ms** × 94 层 = **24.041 ms** |
| * GEMM | 21.312 | 0.3% | `context_router_gemm` (query_gemm, compute): GEMM 32000×128×4096 (float16)  → 单次 **0.2267 ms** × 94 层 = **21.312 ms** |
| * MoE Communication | 774.948 | 12.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=450,000,000,000B/s  → 单次 **8.2441 ms** × 94 层 = **774.948 ms** |
| * MoE Compute | 3068.870 | 47.7% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **32.6476 ms** × 94 层 = **3068.870 ms** |
| **总计** | **6428.043** | **100%** | |

> 通信合计:774.95 ms(12.1%)  — 计算合计:5653.10 ms(87.9%)  — 通信/计算 = 0.14×

## ISL=32000, `h100_sxm` (SOL), BS=2, TTFT=4627.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 752.651 | 22.5% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **3.3928 ms** × 94 层 = **318.920 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×9216×4096 (fp8)  → 单次 **2.4428 ms** × 94 层 = **229.622 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×4096×8192 (fp8)  → 单次 **2.1714 ms** × 94 层 = **204.109 ms** |
| Logits + Other | 0.157 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.1565 ms** × 1 层 = **0.157 ms** |
| * Elementwise / Norm | 117.691 | 3.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.6260 ms** × 94 层 = **58.845 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.6260 ms** × 94 层 = **58.845 ms** |
| * GEMM | 15.201 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 64000×128×4096 (float16)  → 单次 **0.1617 ms** × 94 层 = **15.201 ms** |
| * MoE Communication | 1548.016 | 46.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=450,000,000,000B/s  → 单次 **16.4683 ms** × 94 层 = **1548.016 ms** |
| * MoE Compute | 918.489 | 27.4% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **9.7712 ms** × 94 层 = **918.489 ms** |
| **总计** | **3352.203** | **100%** | |

> 通信合计:1548.02 ms(46.2%)  — 计算合计:1804.19 ms(53.8%)  — 通信/计算 = 0.86×

## ISL=32000, `mi308x` (SOL), BS=1, TTFT=8175.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1833.428 | 36.2% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **8.2646 ms** × 94 层 = **776.876 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (fp8)  → 单次 **5.9505 ms** × 94 层 = **559.351 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (fp8)  → 单次 **5.2894 ms** × 94 层 = **497.201 ms** |
| Logits + Other | 0.049 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.0495 ms** × 1 层 = **0.049 ms** |
| * Elementwise / Norm | 37.195 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.1978 ms** × 94 层 = **18.597 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.1978 ms** × 94 层 = **18.597 ms** |
| * GEMM | 15.538 | 0.3% | `context_router_gemm` (query_gemm, compute): GEMM 32000×128×4096 (float16)  → 单次 **0.1653 ms** × 94 层 = **15.538 ms** |
| * MoE Communication | 944.796 | 18.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=4.480e+11B/s  → 单次 **10.0510 ms** × 94 层 = **944.796 ms** |
| * MoE Compute | 2237.403 | 44.1% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **23.8022 ms** × 94 层 = **2237.403 ms** |
| **总计** | **5068.408** | **100%** | |

> 通信合计:944.80 ms(18.6%)  — 计算合计:4123.61 ms(81.4%)  — 通信/计算 = 0.23×

## ISL=32000, `ppu_m890p` (SOL), BS=1, TTFT=3208.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 638.424 | 37.8% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **4.0427 ms** × 94 层 = **380.014 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (nvfp4)  → 单次 **1.4554 ms** × 94 层 = **136.805 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (nvfp4)  → 单次 **1.2937 ms** × 94 层 = **121.604 ms** |
| Logits + Other | 0.077 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.0771 ms** × 1 层 = **0.077 ms** |
| * Elementwise / Norm | 57.980 | 3.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.3084 ms** × 94 层 = **28.990 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.3084 ms** × 94 层 = **28.990 ms** |
| * GEMM | 7.600 | 0.5% | `context_router_gemm` (query_gemm, compute): GEMM 32000×128×4096 (float16)  → 单次 **0.0809 ms** × 94 层 = **7.600 ms** |
| * MoE Communication | 436.731 | 25.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=800,000,000,000B/s  → 单次 **4.6461 ms** × 94 层 = **436.731 ms** |
| * MoE Compute | 547.220 | 32.4% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **5.8215 ms** × 94 层 = **547.220 ms** |
| **总计** | **1688.032** | **100%** | |

> 通信合计:436.73 ms(25.9%)  — 计算合计:1251.30 ms(74.1%)  — 通信/计算 = 0.35×

## ISL=32000, `rtx5090` (SOL), BS=1, TTFT=10052.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 632.024 | 7.4% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **4.0041 ms** × 94 层 = **376.387 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (nvfp4)  → 单次 **1.4398 ms** × 94 层 = **135.338 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (nvfp4)  → 单次 **1.2798 ms** × 94 层 = **120.300 ms** |
| Logits + Other | 0.146 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.1456 ms** × 1 层 = **0.146 ms** |
| * Elementwise / Norm | 109.518 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.5825 ms** × 94 层 = **54.759 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.5825 ms** × 94 层 = **54.759 ms** |
| * GEMM | 14.172 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 32000×128×4096 (float16)  → 单次 **0.1508 ms** × 94 层 = **14.172 ms** |
| * MoE Communication | 7249.391 | 84.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=48,000,000,000B/s  → 单次 **77.1212 ms** × 94 层 = **7249.391 ms** |
| * MoE Compute | 541.350 | 6.3% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **5.7590 ms** × 94 层 = **541.350 ms** |
| **总计** | **8546.601** | **100%** | |

> 通信合计:7249.39 ms(84.8%)  — 计算合计:1297.21 ms(15.2%)  — 通信/计算 = 5.59×

## ISL=32000, `l20` (SOL), BS=1, TTFT=20272.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1557.263 | 8.8% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **7.0198 ms** × 94 层 = **659.858 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (fp8)  → 单次 **5.0542 ms** × 94 层 = **475.097 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (fp8)  → 单次 **4.4926 ms** × 94 层 = **422.308 ms** |
| Logits + Other | 0.303 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.3034 ms** × 1 层 = **0.303 ms** |
| * Elementwise / Norm | 228.162 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **1.2136 ms** × 94 层 = **114.081 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **1.2136 ms** × 94 层 = **114.081 ms** |
| * GEMM | 29.526 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 32000×128×4096 (float16)  → 单次 **0.3141 ms** × 94 层 = **29.526 ms** |
| * MoE Communication | 13917.100 | 78.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=25,000,000,000B/s  → 单次 **148.0543 ms** × 94 层 = **13917.100 ms** |
| * MoE Compute | 1900.388 | 10.8% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **20.2169 ms** × 94 层 = **1900.388 ms** |
| **总计** | **17632.743** | **100%** | |

> 通信合计:13917.10 ms(78.9%)  — 计算合计:3715.64 ms(21.1%)  — 通信/计算 = 3.75×

## ISL=32000, `mi355x` (SOL), BS=3, TTFT=3781.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 315.850 | 10.4% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **2.0001 ms** × 94 层 = **188.006 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 96000×9216×4096 (nvfp4)  → 单次 **0.7200 ms** × 94 层 = **67.682 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 96000×4096×8192 (nvfp4)  → 单次 **0.6400 ms** × 94 层 = **60.162 ms** |
| Logits + Other | 0.098 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 1 层 = **0.098 ms** |
| * Elementwise / Norm | 73.925 | 2.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 94 层 = **36.962 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.3932 ms** × 94 层 = **36.962 ms** |
| * GEMM | 9.542 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 96000×128×4096 (float16)  → 单次 **0.1015 ms** × 94 层 = **9.542 ms** |
| * MoE Communication | 2359.608 | 77.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=96000·topk=8, H=4096, D+C=3,145,728,000+6,291,456,000B, intra on bw=5.375e+11B/s  → 单次 **25.1022 ms** × 94 层 = **2359.608 ms** |
| * MoE Compute | 270.729 | 8.9% | `context_moe` (query_moe, compute): MoE tok=768000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **2.8801 ms** × 94 层 = **270.729 ms** |
| **总计** | **3029.752** | **100%** | |

> 通信合计:2359.61 ms(77.9%)  — 计算合计:670.14 ms(22.1%)  — 通信/计算 = 3.52×

## ISL=32000, `h200_sxm` (SOL), BS=2, TTFT=4587.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 752.651 | 22.7% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **3.3928 ms** × 94 层 = **318.920 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×9216×4096 (fp8)  → 单次 **2.4428 ms** × 94 层 = **229.622 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×4096×8192 (fp8)  → 单次 **2.1714 ms** × 94 层 = **204.109 ms** |
| Logits + Other | 0.109 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.1092 ms** × 1 层 = **0.109 ms** |
| * Elementwise / Norm | 82.138 | 2.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.4369 ms** × 94 层 = **41.069 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.4369 ms** × 94 层 = **41.069 ms** |
| * GEMM | 10.609 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 64000×128×4096 (float16)  → 单次 **0.1129 ms** × 94 层 = **10.609 ms** |
| * MoE Communication | 1548.016 | 46.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=450,000,000,000B/s  → 单次 **16.4683 ms** × 94 层 = **1548.016 ms** |
| * MoE Compute | 918.489 | 27.7% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **9.7712 ms** × 94 层 = **918.489 ms** |
| **总计** | **3312.012** | **100%** | |

> 通信合计:1548.02 ms(46.7%)  — 计算合计:1764.00 ms(53.3%)  — 通信/计算 = 0.88×

## ISL=32000, `rtx4090` (SOL), BS=1, TTFT=17056.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1126.130 | 7.4% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **5.0763 ms** × 94 层 = **477.174 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (fp8)  → 单次 **3.6549 ms** × 94 层 = **343.565 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (fp8)  → 单次 **3.2488 ms** × 94 层 = **305.391 ms** |
| Logits + Other | 0.260 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.2601 ms** × 1 层 = **0.260 ms** |
| * Elementwise / Norm | 195.568 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **1.0403 ms** × 94 层 = **97.784 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **1.0403 ms** × 94 层 = **97.784 ms** |
| * GEMM | 25.308 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 32000×128×4096 (float16)  → 单次 **0.2692 ms** × 94 层 = **25.308 ms** |
| * MoE Communication | 12426.184 | 82.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=28,000,000,000B/s  → 单次 **132.1934 ms** × 94 层 = **12426.184 ms** |
| * MoE Compute | 1374.260 | 9.1% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **14.6198 ms** × 94 层 = **1374.260 ms** |
| **总计** | **15147.709** | **100%** | |

> 通信合计:12426.18 ms(82.0%)  — 计算合计:2721.53 ms(18.0%)  — 通信/计算 = 4.57×

## ISL=32000, `ppu_m890l` (SOL), BS=1, TTFT=3434.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 691.765 | 38.7% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **4.3805 ms** × 94 层 = **411.765 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (nvfp4)  → 单次 **1.5770 ms** × 94 层 = **148.235 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (nvfp4)  → 单次 **1.4018 ms** × 94 层 = **131.765 ms** |
| Logits + Other | 0.077 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.0771 ms** × 1 层 = **0.077 ms** |
| * Elementwise / Norm | 57.980 | 3.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.3084 ms** × 94 层 = **28.990 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.3084 ms** × 94 层 = **28.990 ms** |
| * GEMM | 8.235 | 0.5% | `context_router_gemm` (query_gemm, compute): GEMM 32000×128×4096 (float16)  → 单次 **0.0876 ms** × 94 层 = **8.235 ms** |
| * MoE Communication | 436.731 | 24.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=800,000,000,000B/s  → 单次 **4.6461 ms** × 94 层 = **436.731 ms** |
| * MoE Compute | 592.941 | 33.2% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **6.3079 ms** × 94 层 = **592.941 ms** |
| **总计** | **1787.729** | **100%** | |

> 通信合计:436.73 ms(24.4%)  — 计算合计:1351.00 ms(75.6%)  — 通信/计算 = 0.32×

## ISL=32000, `rtx_pro_5000` (SOL), BS=1, TTFT=11505.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 965.195 | 10.5% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **6.1119 ms** × 94 层 = **574.521 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (nvfp4)  → 单次 **2.2003 ms** × 94 层 = **206.827 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (nvfp4)  → 单次 **1.9558 ms** × 94 层 = **183.847 ms** |
| Logits + Other | 0.195 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.1950 ms** × 1 层 = **0.195 ms** |
| * Elementwise / Norm | 146.676 | 1.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.7802 ms** × 94 层 = **73.338 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.7802 ms** × 94 层 = **73.338 ms** |
| * GEMM | 18.981 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 32000×128×4096 (float16)  → 单次 **0.2019 ms** × 94 层 = **18.981 ms** |
| * MoE Communication | 7249.391 | 78.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=48,000,000,000B/s  → 单次 **77.1212 ms** × 94 层 = **7249.391 ms** |
| * MoE Compute | 827.309 | 9.0% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **8.8012 ms** × 94 层 = **827.309 ms** |
| **总计** | **9207.746** | **100%** | |

> 通信合计:7249.39 ms(78.7%)  — 计算合计:1958.36 ms(21.3%)  — 通信/计算 = 3.70×

## ISL=32000, `rtx_pro_6000` (SOL), BS=1, TTFT=9634.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 529.892 | 6.3% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **3.3554 ms** × 94 层 = **315.412 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (nvfp4)  → 单次 **1.2080 ms** × 94 层 = **113.548 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (nvfp4)  → 单次 **1.0737 ms** × 94 层 = **100.932 ms** |
| Logits + Other | 0.164 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.1641 ms** × 1 层 = **0.164 ms** |
| * Elementwise / Norm | 123.439 | 1.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.6566 ms** × 94 层 = **61.720 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.6566 ms** × 94 层 = **61.720 ms** |
| * GEMM | 15.974 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 32000×128×4096 (float16)  → 单次 **0.1699 ms** × 94 层 = **15.974 ms** |
| * MoE Communication | 7249.391 | 86.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=48,000,000,000B/s  → 单次 **77.1212 ms** × 94 层 = **7249.391 ms** |
| * MoE Compute | 454.193 | 5.4% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **4.8318 ms** × 94 层 = **454.193 ms** |
| **总计** | **8373.052** | **100%** | |

> 通信合计:7249.39 ms(86.6%)  — 计算合计:1123.66 ms(13.4%)  — 通信/计算 = 6.45×

## ISL=32000, `ppu_m530` (SOL), BS=1, TTFT=5540.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1079.209 | 36.3% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **6.8339 ms** × 94 层 = **642.387 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (nvfp4)  → 单次 **2.4602 ms** × 94 层 = **231.259 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (nvfp4)  → 单次 **2.1868 ms** × 94 层 = **205.564 ms** |
| Logits + Other | 0.109 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.1092 ms** × 1 层 = **0.109 ms** |
| * Elementwise / Norm | 82.138 | 2.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.4369 ms** × 94 层 = **41.069 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.4369 ms** × 94 层 = **41.069 ms** |
| * GEMM | 12.822 | 0.4% | `context_router_gemm` (query_gemm, compute): GEMM 32000×128×4096 (float16)  → 单次 **0.1364 ms** × 94 层 = **12.822 ms** |
| * MoE Communication | 871.581 | 29.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=400,000,000,000B/s  → 单次 **9.2721 ms** × 94 层 = **871.581 ms** |
| * MoE Compute | 925.036 | 31.1% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **9.8408 ms** × 94 层 = **925.036 ms** |
| **总计** | **2970.896** | **100%** | |

> 通信合计:871.58 ms(29.3%)  — 计算合计:2099.31 ms(70.7%)  — 通信/计算 = 0.42×

## ISL=32000, `rtx4090_48gb` (SOL), BS=1, TTFT=17056.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1126.130 | 7.4% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **5.0763 ms** × 94 层 = **477.174 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×9216×4096 (fp8)  → 单次 **3.6549 ms** × 94 层 = **343.565 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×4096×8192 (fp8)  → 单次 **3.2488 ms** × 94 层 = **305.391 ms** |
| Logits + Other | 0.260 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.2601 ms** × 1 层 = **0.260 ms** |
| * Elementwise / Norm | 195.568 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **1.0403 ms** × 94 层 = **97.784 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **1.0403 ms** × 94 层 = **97.784 ms** |
| * GEMM | 25.308 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 32000×128×4096 (float16)  → 单次 **0.2692 ms** × 94 层 = **25.308 ms** |
| * MoE Communication | 12426.184 | 82.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=28,000,000,000B/s  → 单次 **132.1934 ms** × 94 层 = **12426.184 ms** |
| * MoE Compute | 1374.260 | 9.1% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **14.6198 ms** × 94 层 = **1374.260 ms** |
| **总计** | **15147.709** | **100%** | |

> 通信合计:12426.18 ms(82.0%)  — 计算合计:2721.53 ms(18.0%)  — 通信/计算 = 4.57×

## ISL=64000, `gb300` (SOL), BS=2, TTFT=4539.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 619.048 | 24.6% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **5.3687 ms** × 94 层 = **504.659 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 128000×9216×4096 (nvfp4)  → 单次 **0.6442 ms** × 94 层 = **60.559 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×4096×8192 (nvfp4)  → 单次 **0.5727 ms** × 94 层 = **53.830 ms** |
| Logits + Other | 0.131 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.1311 ms** × 1 层 = **0.131 ms** |
| * Elementwise / Norm | 98.566 | 3.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **0.5243 ms** × 94 层 = **49.283 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **0.5243 ms** × 94 层 = **49.283 ms** |
| * GEMM | 12.718 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 128000×128×4096 (float16)  → 单次 **0.1353 ms** × 94 层 = **12.718 ms** |
| * MoE Communication | 1548.016 | 61.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=4096, D+C=4,194,304,000+8,388,608,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **16.4683 ms** × 94 层 = **1548.016 ms** |
| * MoE Compute | 242.236 | 9.6% | `context_moe` (query_moe, compute): MoE tok=8192000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **2.5770 ms** × 94 层 = **242.236 ms** |
| **总计** | **2520.715** | **100%** | |

> 通信合计:1548.02 ms(61.4%)  — 计算合计:972.70 ms(38.6%)  — 通信/计算 = 1.59×

## ISL=64000, `h20` (SOL), BS=1, TTFT=32034.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7160.697 | 47.8% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **45.3438 ms** × 94 层 = **4262.320 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×9216×4096 (fp8)  → 单次 **16.3238 ms** × 94 层 = **1534.435 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×4096×8192 (fp8)  → 单次 **14.5100 ms** × 94 层 = **1363.942 ms** |
| Logits + Other | 0.128 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.1279 ms** × 1 层 = **0.128 ms** |
| * Elementwise / Norm | 96.162 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.5115 ms** × 94 层 = **48.081 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.5115 ms** × 94 层 = **48.081 ms** |
| * GEMM | 42.623 | 0.3% | `context_router_gemm` (query_gemm, compute): GEMM 64000×128×4096 (float16)  → 单次 **0.4534 ms** × 94 层 = **42.623 ms** |
| * MoE Communication | 1548.016 | 10.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=450,000,000,000B/s  → 单次 **16.4683 ms** × 94 层 = **1548.016 ms** |
| * MoE Compute | 6137.740 | 41.0% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **65.2951 ms** × 94 层 = **6137.740 ms** |
| **总计** | **14985.367** | **100%** | |

> 通信合计:1548.02 ms(10.3%)  — 计算合计:13437.35 ms(89.7%)  — 通信/计算 = 0.12×

## ISL=64000, `h20_96gb` (SOL), BS=1, TTFT=32034.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7160.697 | 47.8% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **45.3438 ms** × 94 层 = **4262.320 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×9216×4096 (fp8)  → 单次 **16.3238 ms** × 94 层 = **1534.435 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×4096×8192 (fp8)  → 单次 **14.5100 ms** × 94 层 = **1363.942 ms** |
| Logits + Other | 0.128 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.1279 ms** × 1 层 = **0.128 ms** |
| * Elementwise / Norm | 96.162 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.5115 ms** × 94 层 = **48.081 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.5115 ms** × 94 层 = **48.081 ms** |
| * GEMM | 42.623 | 0.3% | `context_router_gemm` (query_gemm, compute): GEMM 64000×128×4096 (float16)  → 单次 **0.4534 ms** × 94 层 = **42.623 ms** |
| * MoE Communication | 1548.016 | 10.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=450,000,000,000B/s  → 单次 **16.4683 ms** × 94 层 = **1548.016 ms** |
| * MoE Compute | 6137.740 | 41.0% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **65.2951 ms** × 94 层 = **6137.740 ms** |
| **总计** | **14985.367** | **100%** | |

> 通信合计:1548.02 ms(10.3%)  — 计算合计:13437.35 ms(89.7%)  — 通信/计算 = 0.12×

## ISL=64000, `b300_sxm` (SOL), BS=2, TTFT=4870.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 691.463 | 26.3% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **5.9652 ms** × 94 层 = **560.732 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 128000×9216×4096 (nvfp4)  → 单次 **0.7363 ms** × 94 层 = **69.210 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×4096×8192 (nvfp4)  → 单次 **0.6545 ms** × 94 层 = **61.520 ms** |
| Logits + Other | 0.131 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.1311 ms** × 1 层 = **0.131 ms** |
| * Elementwise / Norm | 98.566 | 3.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **0.5243 ms** × 94 层 = **49.283 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **0.5243 ms** × 94 层 = **49.283 ms** |
| * GEMM | 12.718 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 128000×128×4096 (float16)  → 单次 **0.1353 ms** × 94 层 = **12.718 ms** |
| * MoE Communication | 1548.016 | 58.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=4096, D+C=4,194,304,000+8,388,608,000B, intra on bw=900,000,000,000B/s  → 单次 **16.4683 ms** × 94 层 = **1548.016 ms** |
| * MoE Compute | 276.841 | 10.5% | `context_moe` (query_moe, compute): MoE tok=1024000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **2.9451 ms** × 94 层 = **276.841 ms** |
| **总计** | **2627.735** | **100%** | |

> 通信合计:1548.02 ms(58.9%)  — 计算合计:1079.72 ms(41.1%)  — 通信/计算 = 1.43×

## ISL=64000, `h100_sxm` (SOL), BS=1, TTFT=6222.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1071.571 | 29.2% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **6.7855 ms** × 94 层 = **637.840 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×9216×4096 (fp8)  → 单次 **2.4428 ms** × 94 层 = **229.622 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×4096×8192 (fp8)  → 单次 **2.1714 ms** × 94 层 = **204.109 ms** |
| Logits + Other | 0.157 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.1565 ms** × 1 层 = **0.157 ms** |
| * Elementwise / Norm | 117.691 | 3.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.6260 ms** × 94 层 = **58.845 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.6260 ms** × 94 层 = **58.845 ms** |
| * GEMM | 15.201 | 0.4% | `context_router_gemm` (query_gemm, memory): GEMM 64000×128×4096 (float16)  → 单次 **0.1617 ms** × 94 层 = **15.201 ms** |
| * MoE Communication | 1548.016 | 42.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=450,000,000,000B/s  → 单次 **16.4683 ms** × 94 层 = **1548.016 ms** |
| * MoE Compute | 918.489 | 25.0% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **9.7712 ms** × 94 层 = **918.489 ms** |
| **总计** | **3671.123** | **100%** | |

> 通信合计:1548.02 ms(42.2%)  — 计算合计:2123.11 ms(57.8%)  — 通信/计算 = 0.73×

## ISL=64000, `gb200` (SOL), BS=2, TTFT=4717.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 676.243 | 25.1% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **5.3687 ms** × 94 层 = **504.659 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 128000×9216×4096 (nvfp4)  → 单次 **0.9664 ms** × 94 层 = **90.839 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×4096×8192 (nvfp4)  → 单次 **0.8590 ms** × 94 层 = **80.745 ms** |
| Logits + Other | 0.131 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.1311 ms** × 1 层 = **0.131 ms** |
| * Elementwise / Norm | 98.566 | 3.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **0.5243 ms** × 94 层 = **49.283 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **0.5243 ms** × 94 层 = **49.283 ms** |
| * GEMM | 12.718 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 128000×128×4096 (float16)  → 单次 **0.1353 ms** × 94 层 = **12.718 ms** |
| * MoE Communication | 1548.016 | 57.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=4096, D+C=4,194,304,000+8,388,608,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **16.4683 ms** × 94 层 = **1548.016 ms** |
| * MoE Compute | 363.354 | 13.5% | `context_moe` (query_moe, compute): MoE tok=8192000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **3.8655 ms** × 94 层 = **363.354 ms** |
| **总计** | **2699.028** | **100%** | |

> 通信合计:1548.02 ms(57.4%)  — 计算合计:1151.01 ms(42.6%)  — 通信/计算 = 1.34×

## ISL=64000, `b200_sxm` (SOL), BS=1, TTFT=2529.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 375.690 | 26.7% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **2.9826 ms** × 94 层 = **280.366 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×9216×4096 (nvfp4)  → 单次 **0.5369 ms** × 94 层 = **50.466 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×4096×8192 (nvfp4)  → 单次 **0.4772 ms** × 94 层 = **44.859 ms** |
| Logits + Other | 0.066 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.0655 ms** × 1 层 = **0.066 ms** |
| * Elementwise / Norm | 49.283 | 3.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.2621 ms** × 94 层 = **24.642 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.2621 ms** × 94 层 = **24.642 ms** |
| * GEMM | 6.365 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 64000×128×4096 (float16)  → 单次 **0.0677 ms** × 94 层 = **6.365 ms** |
| * MoE Communication | 774.948 | 55.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=900,000,000,000B/s  → 单次 **8.2441 ms** × 94 层 = **774.948 ms** |
| * MoE Compute | 201.863 | 14.3% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **2.1475 ms** × 94 层 = **201.863 ms** |
| **总计** | **1408.216** | **100%** | |

> 通信合计:774.95 ms(55.0%)  — 计算合计:633.27 ms(45.0%)  — 通信/计算 = 1.22×

## ISL=64000, `h800_sxm` (SOL), BS=1, TTFT=8152.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1071.029 | 19.1% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **6.7821 ms** × 94 层 = **637.517 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×9216×4096 (fp8)  → 单次 **2.4416 ms** × 94 层 = **229.506 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×4096×8192 (fp8)  → 单次 **2.1703 ms** × 94 层 = **204.006 ms** |
| Logits + Other | 0.157 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.1565 ms** × 1 层 = **0.157 ms** |
| * Elementwise / Norm | 117.691 | 2.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.6260 ms** × 94 层 = **58.845 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.6260 ms** × 94 层 = **58.845 ms** |
| * GEMM | 15.201 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 64000×128×4096 (float16)  → 单次 **0.1617 ms** × 94 层 = **15.201 ms** |
| * MoE Communication | 3480.685 | 62.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=200,000,000,000B/s  → 单次 **37.0286 ms** × 94 层 = **3480.685 ms** |
| * MoE Compute | 918.025 | 16.4% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **9.7662 ms** × 94 层 = **918.025 ms** |
| **总计** | **5602.787** | **100%** | |

> 通信合计:3480.69 ms(62.1%)  — 计算合计:2122.10 ms(37.9%)  — 通信/计算 = 1.64×

## ISL=64000, `mi308x` (SOL), BS=1, TTFT=24118.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5220.607 | 44.7% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **33.0586 ms** × 94 层 = **3107.504 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×9216×4096 (fp8)  → 单次 **11.9011 ms** × 94 层 = **1118.701 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×4096×8192 (fp8)  → 单次 **10.5787 ms** × 94 层 = **994.401 ms** |
| Logits + Other | 0.099 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.0989 ms** × 1 层 = **0.099 ms** |
| * Elementwise / Norm | 74.390 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.3957 ms** × 94 层 = **37.195 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.3957 ms** × 94 层 = **37.195 ms** |
| * GEMM | 31.075 | 0.3% | `context_router_gemm` (query_gemm, compute): GEMM 64000×128×4096 (float16)  → 单次 **0.3306 ms** × 94 层 = **31.075 ms** |
| * MoE Communication | 1887.712 | 16.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=4.480e+11B/s  → 单次 **20.0820 ms** × 94 层 = **1887.712 ms** |
| * MoE Compute | 4474.806 | 38.3% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **47.6043 ms** × 94 层 = **4474.806 ms** |
| **总计** | **11688.688** | **100%** | |

> 通信合计:1887.71 ms(16.1%)  — 计算合计:9800.98 ms(83.9%)  — 通信/计算 = 0.19×

## ISL=64000, `mi355x` (SOL), BS=1, TTFT=3148.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 335.904 | 15.7% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **2.6668 ms** × 94 层 = **250.675 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×9216×4096 (nvfp4)  → 单次 **0.4800 ms** × 94 层 = **45.121 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×4096×8192 (nvfp4)  → 单次 **0.4267 ms** × 94 层 = **40.108 ms** |
| Logits + Other | 0.066 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.0655 ms** × 1 层 = **0.066 ms** |
| * Elementwise / Norm | 49.283 | 2.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.2621 ms** × 94 层 = **24.642 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.2621 ms** × 94 层 = **24.642 ms** |
| * GEMM | 6.365 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 64000×128×4096 (float16)  → 单次 **0.0677 ms** × 94 层 = **6.365 ms** |
| * MoE Communication | 1573.699 | 73.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=5.375e+11B/s  → 单次 **16.7415 ms** × 94 层 = **1573.699 ms** |
| * MoE Compute | 180.486 | 8.4% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **1.9201 ms** × 94 层 = **180.486 ms** |
| **总计** | **2145.803** | **100%** | |

> 通信合计:1573.70 ms(73.3%)  — 计算合计:572.10 ms(26.7%)  — 通信/计算 = 2.75×

## ISL=64000, `h200_sxm` (SOL), BS=1, TTFT=6182.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1071.571 | 29.5% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **6.7855 ms** × 94 层 = **637.840 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×9216×4096 (fp8)  → 单次 **2.4428 ms** × 94 层 = **229.622 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×4096×8192 (fp8)  → 单次 **2.1714 ms** × 94 层 = **204.109 ms** |
| Logits + Other | 0.109 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.1092 ms** × 1 层 = **0.109 ms** |
| * Elementwise / Norm | 82.138 | 2.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.4369 ms** × 94 层 = **41.069 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.4369 ms** × 94 层 = **41.069 ms** |
| * GEMM | 10.609 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 64000×128×4096 (float16)  → 单次 **0.1129 ms** × 94 层 = **10.609 ms** |
| * MoE Communication | 1548.016 | 42.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=450,000,000,000B/s  → 单次 **16.4683 ms** × 94 层 = **1548.016 ms** |
| * MoE Compute | 918.489 | 25.3% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **9.7712 ms** × 94 层 = **918.489 ms** |
| **总计** | **3630.932** | **100%** | |

> 通信合计:1548.02 ms(42.6%)  — 计算合计:2082.92 ms(57.4%)  — 通信/计算 = 0.74×

## ISL=64000, `l20` (SOL), BS=1, TTFT=47140.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4434.240 | 12.1% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **28.0790 ms** × 94 层 = **2639.429 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×9216×4096 (fp8)  → 单次 **10.1084 ms** × 94 层 = **950.194 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×4096×8192 (fp8)  → 单次 **8.9853 ms** × 94 层 = **844.617 ms** |
| Logits + Other | 0.607 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.6068 ms** × 1 层 = **0.607 ms** |
| * Elementwise / Norm | 456.325 | 1.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **2.4273 ms** × 94 层 = **228.162 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **2.4273 ms** × 94 层 = **228.162 ms** |
| * GEMM | 58.937 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 64000×128×4096 (float16)  → 单次 **0.6270 ms** × 94 层 = **58.937 ms** |
| * MoE Communication | 27832.321 | 76.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=25,000,000,000B/s  → 单次 **296.0885 ms** × 94 层 = **27832.321 ms** |
| * MoE Compute | 3800.776 | 10.4% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **40.4338 ms** × 94 层 = **3800.776 ms** |
| **总计** | **36583.206** | **100%** | |

> 通信合计:27832.32 ms(76.1%)  — 计算合计:8750.89 ms(23.9%)  — 通信/计算 = 3.18×

## ISL=64000, `ascend_950pr` (SOL), BS=1, TTFT=15469.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2113.259 | 23.1% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **16.7772 ms** × 94 层 = **1577.059 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×9216×4096 (nvfp4)  → 单次 **3.0199 ms** × 94 层 = **283.870 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×4096×8192 (nvfp4)  → 单次 **2.6844 ms** × 94 层 = **252.329 ms** |
| Logits + Other | 0.328 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.3277 ms** × 1 层 = **0.328 ms** |
| * Elementwise / Norm | 246.415 | 2.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **1.3107 ms** × 94 层 = **123.208 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **1.3107 ms** × 94 层 = **123.208 ms** |
| * GEMM | 31.826 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 64000×128×4096 (float16)  → 单次 **0.3386 ms** × 94 层 = **31.826 ms** |
| * MoE Communication | 5634.231 | 61.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=1.500e+11B/s  → 单次 **59.9386 ms** × 94 层 = **5634.231 ms** |
| * MoE Compute | 1135.482 | 12.4% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=4  → 单次 **12.0796 ms** × 94 层 = **1135.482 ms** |
| **总计** | **9161.541** | **100%** | |

> 通信合计:5634.23 ms(61.5%)  — 计算合计:3527.31 ms(38.5%)  — 通信/计算 = 1.60×

## ISL=64000, `rtx_pro_6000` (SOL), BS=1, TTFT=22421.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1690.607 | 9.7% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **13.4218 ms** × 94 层 = **1261.647 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×9216×4096 (nvfp4)  → 单次 **2.4159 ms** × 94 层 = **227.096 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×4096×8192 (nvfp4)  → 单次 **2.1475 ms** × 94 层 = **201.863 ms** |
| Logits + Other | 0.328 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.3283 ms** × 1 层 = **0.328 ms** |
| * Elementwise / Norm | 246.878 | 1.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **1.3132 ms** × 94 层 = **123.439 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **1.3132 ms** × 94 层 = **123.439 ms** |
| * GEMM | 31.886 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 64000×128×4096 (float16)  → 单次 **0.3392 ms** × 94 层 = **31.886 ms** |
| * MoE Communication | 14496.901 | 83.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=48,000,000,000B/s  → 单次 **154.2224 ms** × 94 层 = **14496.901 ms** |
| * MoE Compute | 908.386 | 5.2% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **9.6637 ms** × 94 层 = **908.386 ms** |
| **总计** | **17374.986** | **100%** | |

> 通信合计:14496.90 ms(83.4%)  — 计算合计:2878.08 ms(16.6%)  — 通信/计算 = 5.04×

## ISL=64000, `rtx4090_48gb` (SOL), BS=1, TTFT=38882.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3206.606 | 10.3% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **20.3053 ms** × 94 层 = **1908.695 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×9216×4096 (fp8)  → 单次 **7.3099 ms** × 94 层 = **687.130 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×4096×8192 (fp8)  → 单次 **6.4977 ms** × 94 层 = **610.782 ms** |
| Logits + Other | 0.520 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.5201 ms** × 1 层 = **0.520 ms** |
| * Elementwise / Norm | 391.135 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **2.0805 ms** × 94 层 = **195.568 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **2.0805 ms** × 94 层 = **195.568 ms** |
| * GEMM | 50.518 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 64000×128×4096 (float16)  → 单次 **0.5374 ms** × 94 层 = **50.518 ms** |
| * MoE Communication | 24850.488 | 79.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=28,000,000,000B/s  → 单次 **264.3669 ms** × 94 层 = **24850.488 ms** |
| * MoE Compute | 2748.519 | 8.8% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **29.2396 ms** × 94 层 = **2748.519 ms** |
| **总计** | **31247.786** | **100%** | |

> 通信合计:24850.49 ms(79.5%)  — 计算合计:6397.30 ms(20.5%)  — 通信/计算 = 3.88×

## ISL=64000, `rtx_pro_5000` (SOL), BS=1, TTFT=28754.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3079.429 | 15.7% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **24.4477 ms** × 94 层 = **2298.082 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×9216×4096 (nvfp4)  → 单次 **4.4006 ms** × 94 层 = **413.655 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×4096×8192 (nvfp4)  → 单次 **3.9116 ms** × 94 层 = **367.693 ms** |
| Logits + Other | 0.390 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.3901 ms** × 1 层 = **0.390 ms** |
| * Elementwise / Norm | 293.352 | 1.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **1.5604 ms** × 94 层 = **146.676 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **1.5604 ms** × 94 层 = **146.676 ms** |
| * GEMM | 37.888 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 64000×128×4096 (float16)  → 单次 **0.4031 ms** × 94 层 = **37.888 ms** |
| * MoE Communication | 14496.901 | 74.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=48,000,000,000B/s  → 单次 **154.2224 ms** × 94 层 = **14496.901 ms** |
| * MoE Compute | 1654.619 | 8.5% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **17.6023 ms** × 94 层 = **1654.619 ms** |
| **总计** | **19562.579** | **100%** | |

> 通信合计:14496.90 ms(74.1%)  — 计算合计:5065.68 ms(25.9%)  — 通信/计算 = 2.86×

## ISL=64000, `rtx4090` (SOL), BS=1, TTFT=38882.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3206.606 | 10.3% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **20.3053 ms** × 94 层 = **1908.695 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×9216×4096 (fp8)  → 单次 **7.3099 ms** × 94 层 = **687.130 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×4096×8192 (fp8)  → 单次 **6.4977 ms** × 94 层 = **610.782 ms** |
| Logits + Other | 0.520 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.5201 ms** × 1 层 = **0.520 ms** |
| * Elementwise / Norm | 391.135 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **2.0805 ms** × 94 层 = **195.568 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **2.0805 ms** × 94 层 = **195.568 ms** |
| * GEMM | 50.518 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 64000×128×4096 (float16)  → 单次 **0.5374 ms** × 94 层 = **50.518 ms** |
| * MoE Communication | 24850.488 | 79.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=28,000,000,000B/s  → 单次 **264.3669 ms** × 94 层 = **24850.488 ms** |
| * MoE Compute | 2748.519 | 8.8% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **29.2396 ms** × 94 层 = **2748.519 ms** |
| **总计** | **31247.786** | **100%** | |

> 通信合计:24850.49 ms(79.5%)  — 计算合计:6397.30 ms(20.5%)  — 通信/计算 = 3.88×

## ISL=64000, `rtx5090` (SOL), BS=1, TTFT=23866.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2016.820 | 11.3% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **16.0164 ms** × 94 层 = **1505.545 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×9216×4096 (nvfp4)  → 单次 **2.8795 ms** × 94 层 = **270.675 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×4096×8192 (nvfp4)  → 单次 **2.5596 ms** × 94 层 = **240.600 ms** |
| Logits + Other | 0.291 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.2913 ms** × 1 层 = **0.291 ms** |
| * Elementwise / Norm | 219.036 | 1.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **1.1651 ms** × 94 层 = **109.518 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **1.1651 ms** × 94 层 = **109.518 ms** |
| * GEMM | 28.290 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 64000×128×4096 (float16)  → 单次 **0.3010 ms** × 94 层 = **28.290 ms** |
| * MoE Communication | 14496.901 | 81.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=48,000,000,000B/s  → 单次 **154.2224 ms** × 94 层 = **14496.901 ms** |
| * MoE Compute | 1082.700 | 6.1% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **11.5181 ms** × 94 层 = **1082.700 ms** |
| **总计** | **17844.039** | **100%** | |

> 通信合计:14496.90 ms(81.2%)  — 计算合计:3347.14 ms(18.8%)  — 通信/计算 = 4.33×

## ISL=64000, `ppu_m530` (SOL), BS=1, TTFT=17502.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3443.191 | 47.7% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **27.3356 ms** × 94 层 = **2569.545 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×9216×4096 (nvfp4)  → 单次 **4.9204 ms** × 94 层 = **462.518 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×4096×8192 (nvfp4)  → 单次 **4.3737 ms** × 94 层 = **411.127 ms** |
| Logits + Other | 0.218 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.2185 ms** × 1 层 = **0.218 ms** |
| * Elementwise / Norm | 164.277 | 2.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.8738 ms** × 94 层 = **82.138 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.8738 ms** × 94 层 = **82.138 ms** |
| * GEMM | 25.643 | 0.4% | `context_router_gemm` (query_gemm, compute): GEMM 64000×128×4096 (float16)  → 单次 **0.2728 ms** × 94 层 = **25.643 ms** |
| * MoE Communication | 1741.283 | 24.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=400,000,000,000B/s  → 单次 **18.5243 ms** × 94 层 = **1741.283 ms** |
| * MoE Compute | 1850.072 | 25.6% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **19.6816 ms** × 94 层 = **1850.072 ms** |
| **总计** | **7224.684** | **100%** | |

> 通信合计:1741.28 ms(24.1%)  — 计算合计:5483.40 ms(75.9%)  — 通信/计算 = 0.32×

## ISL=64000, `ppu_m890p` (SOL), BS=1, TTFT=10214.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2036.875 | 49.3% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **16.1708 ms** × 94 层 = **1520.056 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×9216×4096 (nvfp4)  → 单次 **2.9107 ms** × 94 层 = **273.610 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×4096×8192 (nvfp4)  → 单次 **2.5873 ms** × 94 层 = **243.209 ms** |
| Logits + Other | 0.154 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.1542 ms** × 1 层 = **0.154 ms** |
| * Elementwise / Norm | 115.960 | 2.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.6168 ms** × 94 层 = **57.980 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.6168 ms** × 94 层 = **57.980 ms** |
| * GEMM | 15.201 | 0.4% | `context_router_gemm` (query_gemm, compute): GEMM 64000×128×4096 (float16)  → 单次 **0.1617 ms** × 94 层 = **15.201 ms** |
| * MoE Communication | 871.581 | 21.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=800,000,000,000B/s  → 单次 **9.2721 ms** × 94 层 = **871.581 ms** |
| * MoE Compute | 1094.440 | 26.5% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **11.6430 ms** × 94 层 = **1094.440 ms** |
| **总计** | **4134.212** | **100%** | |

> 通信合计:871.58 ms(21.1%)  — 计算合计:3262.63 ms(78.9%)  — 通信/计算 = 0.27×

## ISL=64000, `ppu_m890l` (SOL), BS=1, TTFT=10985.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2207.058 | 50.2% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **17.5219 ms** × 94 层 = **1647.058 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×9216×4096 (nvfp4)  → 单次 **3.1539 ms** × 94 层 = **296.470 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×4096×8192 (nvfp4)  → 单次 **2.8035 ms** × 94 层 = **263.529 ms** |
| Logits + Other | 0.154 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.1542 ms** × 1 层 = **0.154 ms** |
| * Elementwise / Norm | 115.960 | 2.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.6168 ms** × 94 层 = **57.980 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.6168 ms** × 94 层 = **57.980 ms** |
| * GEMM | 16.471 | 0.4% | `context_router_gemm` (query_gemm, compute): GEMM 64000×128×4096 (float16)  → 单次 **0.1752 ms** × 94 层 = **16.471 ms** |
| * MoE Communication | 871.581 | 19.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=800,000,000,000B/s  → 单次 **9.2721 ms** × 94 层 = **871.581 ms** |
| * MoE Compute | 1185.882 | 27.0% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **12.6158 ms** × 94 层 = **1185.882 ms** |
| **总计** | **4397.106** | **100%** | |

> 通信合计:871.58 ms(19.8%)  — 计算合计:3525.53 ms(80.2%)  — 通信/计算 = 0.25×

## ISL=4000, `h20` (EMPIRICAL), BS=4, TTFT=4203.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1016.967 | 27.1% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×9216×4096 (fp8)  → 单次 **5.1012 ms** × 94 层 = **479.511 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×8192 (fp8)  → 单次 **4.5344 ms** × 94 层 = **426.232 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.2e-05): mem-op 512B  → 单次 **1.1832 ms** × 94 层 = **111.224 ms** |
| Logits + Other | 0.043 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 131,072,000B  → 单次 **0.0430 ms** × 1 层 = **0.043 ms** |
| * Elementwise / Norm | 30.615 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1628 ms** × 94 层 = **15.307 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1628 ms** × 94 层 = **15.307 ms** |
| * GEMM | 13.320 | 0.4% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×128×4096 (float16)  → 单次 **0.1417 ms** × 94 层 = **13.320 ms** |
| * MoE Communication | 776.828 | 20.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=450,000,000,000B/s  → 单次 **8.2641 ms** × 94 层 = **776.828 ms** |
| * MoE Compute | 1918.044 | 51.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **20.4047 ms** × 94 层 = **1918.044 ms** |
| **总计** | **3755.816** | **100%** | |

> 通信合计:776.83 ms(20.7%)  — 计算合计:2978.99 ms(79.3%)  — 通信/计算 = 0.26×

## ISL=4000, `h20_96gb` (EMPIRICAL), BS=4, TTFT=4203.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1016.967 | 27.1% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×9216×4096 (fp8)  → 单次 **5.1012 ms** × 94 层 = **479.511 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×8192 (fp8)  → 单次 **4.5344 ms** × 94 层 = **426.232 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.2e-05): mem-op 512B  → 单次 **1.1832 ms** × 94 层 = **111.224 ms** |
| Logits + Other | 0.043 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 131,072,000B  → 单次 **0.0430 ms** × 1 层 = **0.043 ms** |
| * Elementwise / Norm | 30.615 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1628 ms** × 94 层 = **15.307 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1628 ms** × 94 层 = **15.307 ms** |
| * GEMM | 13.320 | 0.4% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×128×4096 (float16)  → 单次 **0.1417 ms** × 94 层 = **13.320 ms** |
| * MoE Communication | 776.828 | 20.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=4096, D+C=524,288,000+1,048,576,000B, intra on bw=450,000,000,000B/s  → 单次 **8.2641 ms** × 94 层 = **776.828 ms** |
| * MoE Compute | 1918.044 | 51.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **20.4047 ms** × 94 层 = **1918.044 ms** |
| **总计** | **3755.816** | **100%** | |

> 通信合计:776.83 ms(20.7%)  — 计算合计:2978.99 ms(79.3%)  — 通信/计算 = 0.26×

## ISL=4000, `b200_sxm` (EMPIRICAL), BS=37, TTFT=4941.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 343.309 | 7.4% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 148000×9216×4096 (nvfp4)  → 单次 **1.5519 ms** × 94 层 = **145.878 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 148000×4096×8192 (nvfp4)  → 单次 **1.3795 ms** × 94 层 = **129.669 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **0.7209 ms** × 94 层 = **67.762 ms** |
| Logits + Other | 0.192 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,212,416,000B  → 单次 **0.1924 ms** × 1 层 = **0.192 ms** |
| * Elementwise / Norm | 143.023 | 3.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 4,849,664,000B  → 单次 **0.7608 ms** × 94 层 = **71.511 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 4,849,664,000B  → 单次 **0.7608 ms** × 94 层 = **71.511 ms** |
| * GEMM | 18.379 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 148000×128×4096 (float16)  → 单次 **0.1955 ms** × 94 层 = **18.379 ms** |
| * MoE Communication | 3579.199 | 76.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=148000·topk=8, H=4096, D+C=4,849,664,000+9,699,328,000B, intra on bw=900,000,000,000B/s  → 单次 **38.0766 ms** × 94 层 = **3579.199 ms** |
| * MoE Compute | 583.512 | 12.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1184000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **6.2076 ms** × 94 层 = **583.512 ms** |
| **总计** | **4667.614** | **100%** | |

> 通信合计:3579.20 ms(76.7%)  — 计算合计:1088.42 ms(23.3%)  — 通信/计算 = 3.29×

## ISL=4000, `b300_sxm` (EMPIRICAL), BS=39, TTFT=4923.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 270.572 | 5.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 156000×9216×4096 (nvfp4)  → 单次 **1.1217 ms** × 94 层 = **105.438 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 156000×4096×8192 (nvfp4)  → 单次 **0.9970 ms** × 94 层 = **93.722 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **0.7597 ms** × 94 层 = **71.412 ms** |
| Logits + Other | 0.203 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,277,952,000B  → 单次 **0.2027 ms** × 1 层 = **0.203 ms** |
| * Elementwise / Norm | 150.723 | 3.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 5,111,808,000B  → 单次 **0.8017 ms** × 94 层 = **75.362 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 5,111,808,000B  → 单次 **0.8017 ms** × 94 层 = **75.362 ms** |
| * GEMM | 19.372 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 156000×128×4096 (float16)  → 单次 **0.2061 ms** × 94 层 = **19.372 ms** |
| * MoE Communication | 3772.466 | 81.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=156000·topk=8, H=4096, D+C=5,111,808,000+10,223,616,000B, intra on bw=900,000,000,000B/s  → 单次 **40.1326 ms** × 94 层 = **3772.466 ms** |
| * MoE Compute | 421.750 | 9.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1248000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **4.4867 ms** × 94 层 = **421.750 ms** |
| **总计** | **4635.086** | **100%** | |

> 通信合计:3772.47 ms(81.4%)  — 计算合计:862.62 ms(18.6%)  — 通信/计算 = 4.37×

## ISL=4000, `gb200` (EMPIRICAL), BS=38, TTFT=4951.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 317.346 | 6.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 152000×9216×4096 (nvfp4)  → 单次 **1.4345 ms** × 94 层 = **134.838 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 152000×4096×8192 (nvfp4)  → 单次 **1.2751 ms** × 94 层 = **119.856 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **0.6665 ms** × 94 层 = **62.651 ms** |
| Logits + Other | 0.198 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,245,184,000B  → 单次 **0.1976 ms** × 1 层 = **0.198 ms** |
| * Elementwise / Norm | 146.873 | 3.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 4,980,736,000B  → 单次 **0.7812 ms** × 94 层 = **73.437 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 4,980,736,000B  → 单次 **0.7812 ms** × 94 层 = **73.437 ms** |
| * GEMM | 18.876 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 152000×128×4096 (float16)  → 单次 **0.2008 ms** × 94 层 = **18.876 ms** |
| * MoE Communication | 3675.832 | 78.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=152000·topk=8, H=4096, D+C=4,980,736,000+9,961,472,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **39.1046 ms** × 94 层 = **3675.832 ms** |
| * MoE Compute | 539.354 | 11.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=9728000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **5.7378 ms** × 94 层 = **539.354 ms** |
| **总计** | **4698.478** | **100%** | |

> 通信合计:3675.83 ms(78.2%)  — 计算合计:1022.65 ms(21.8%)  — 通信/计算 = 3.59×

## ISL=4000, `h800_sxm` (EMPIRICAL), BS=8, TTFT=4580.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 304.375 | 6.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (fp8)  → 单次 **1.5260 ms** × 94 层 = **143.441 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (fp8)  → 单次 **1.3564 ms** × 94 层 = **127.503 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷5.1e-05): mem-op 512B  → 单次 **0.3556 ms** × 94 层 = **33.430 ms** |
| Logits + Other | 0.101 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 262,144,000B  → 单次 **0.1008 ms** × 1 层 = **0.101 ms** |
| * Elementwise / Norm | 74.121 | 1.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3943 ms** × 94 层 = **37.060 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3943 ms** × 94 层 = **37.060 ms** |
| * GEMM | 9.519 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.1013 ms** × 94 层 = **9.519 ms** |
| * MoE Communication | 3482.565 | 78.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=200,000,000,000B/s  → 单次 **37.0486 ms** × 94 层 = **3482.565 ms** |
| * MoE Compute | 573.766 | 12.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **6.1039 ms** × 94 层 = **573.766 ms** |
| **总计** | **4444.446** | **100%** | |

> 通信合计:3482.57 ms(78.4%)  — 计算合计:961.88 ms(21.6%)  — 通信/计算 = 3.62×

## ISL=4000, `gb300` (EMPIRICAL), BS=40, TTFT=4933.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 244.670 | 5.2% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 160000×9216×4096 (nvfp4)  → 单次 **1.0066 ms** × 94 层 = **94.623 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 160000×4096×8192 (nvfp4)  → 单次 **0.8948 ms** × 94 层 = **84.110 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **0.7015 ms** × 94 层 = **65.936 ms** |
| Logits + Other | 0.208 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,310,720,000B  → 单次 **0.2078 ms** × 1 层 = **0.208 ms** |
| * Elementwise / Norm | 154.574 | 3.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 5,242,880,000B  → 单次 **0.8222 ms** × 94 层 = **77.287 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 5,242,880,000B  → 单次 **0.8222 ms** × 94 层 = **77.287 ms** |
| * GEMM | 19.868 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 160000×128×4096 (float16)  → 单次 **0.2114 ms** × 94 层 = **19.868 ms** |
| * MoE Communication | 3869.099 | 82.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=160000·topk=8, H=4096, D+C=5,242,880,000+10,485,760,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **41.1606 ms** × 94 层 = **3869.099 ms** |
| * MoE Compute | 378.494 | 8.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=10240000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **4.0265 ms** × 94 层 = **378.494 ms** |
| **总计** | **4666.912** | **100%** | |

> 通信合计:3869.10 ms(82.9%)  — 计算合计:797.81 ms(17.1%)  — 通信/计算 = 4.85×

## ISL=4000, `ascend_950pr` (EMPIRICAL), BS=5, TTFT=4546.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 261.016 | 6.0% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 20000×9216×4096 (nvfp4)  → 单次 **1.1796 ms** × 94 层 = **110.887 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 20000×4096×8192 (nvfp4)  → 单次 **1.0486 ms** × 94 层 = **98.566 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00011): mem-op 512B  → 单次 **0.5485 ms** × 94 层 = **51.563 ms** |
| Logits + Other | 0.131 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 163,840,000B  → 单次 **0.1310 ms** × 1 层 = **0.131 ms** |
| * Elementwise / Norm | 96.820 | 2.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 655,360,000B  → 单次 **0.5150 ms** × 94 层 = **48.410 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 655,360,000B  → 单次 **0.5150 ms** × 94 层 = **48.410 ms** |
| * GEMM | 12.485 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 20000×128×4096 (float16)  → 单次 **0.1328 ms** × 94 层 = **12.485 ms** |
| * MoE Communication | 3523.979 | 81.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=20000·topk=8, H=4096, D+C=655,360,000+1,310,720,000B, intra on bw=1.500e+11B/s  → 单次 **37.4891 ms** × 94 层 = **3523.979 ms** |
| * MoE Compute | 443.548 | 10.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=80000·topk=8, H=4096, I=1536, E=128/EP=4  → 单次 **4.7186 ms** × 94 层 = **443.548 ms** |
| **总计** | **4337.979** | **100%** | |

> 通信合计:3523.98 ms(81.2%)  — 计算合计:814.00 ms(18.8%)  — 通信/计算 = 4.33×

## ISL=4000, `h100_sxm` (EMPIRICAL), BS=15, TTFT=4959.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 570.793 | 12.1% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 60000×9216×4096 (fp8)  → 单次 **2.8626 ms** × 94 层 = **269.089 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 60000×4096×8192 (fp8)  → 单次 **2.5446 ms** × 94 层 = **239.190 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷5.1e-05): mem-op 512B  → 单次 **0.6651 ms** × 94 层 = **62.515 ms** |
| Logits + Other | 0.186 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 491,520,000B  → 单次 **0.1864 ms** × 1 层 = **0.186 ms** |
| * Elementwise / Norm | 138.483 | 2.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,966,080,000B  → 单次 **0.7366 ms** × 94 层 = **69.242 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,966,080,000B  → 单次 **0.7366 ms** × 94 层 = **69.242 ms** |
| * GEMM | 17.815 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 60000×128×4096 (float16)  → 单次 **0.1895 ms** × 94 层 = **17.815 ms** |
| * MoE Communication | 2902.764 | 61.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=60000·topk=8, H=4096, D+C=1,966,080,000+3,932,160,000B, intra on bw=450,000,000,000B/s  → 单次 **30.8805 ms** × 94 层 = **2902.764 ms** |
| * MoE Compute | 1076.354 | 22.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=480000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **11.4506 ms** × 94 层 = **1076.354 ms** |
| **总计** | **4706.397** | **100%** | |

> 通信合计:2902.76 ms(61.7%)  — 计算合计:1803.63 ms(38.3%)  — 通信/计算 = 1.61×

## ISL=4000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=3527.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 114.052 | 3.3% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×9216×4096 (fp8)  → 单次 **0.5711 ms** × 94 层 = **53.682 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×8192 (fp8)  → 单次 **0.5076 ms** × 94 层 = **47.717 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00017): mem-op 512B  → 单次 **0.1346 ms** × 94 层 = **12.653 ms** |
| Logits + Other | 0.044 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 32,768,000B  → 单次 **0.0436 ms** × 1 层 = **0.044 ms** |
| * Elementwise / Norm | 31.121 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 131,072,000B  → 单次 **0.1655 ms** × 94 层 = **15.561 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 131,072,000B  → 单次 **0.1655 ms** × 94 层 = **15.561 ms** |
| * GEMM | 4.531 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4000×128×4096 (float16)  → 单次 **0.0482 ms** × 94 层 = **4.531 ms** |
| * MoE Communication | 3109.836 | 89.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=4000·topk=8, H=4096, D+C=131,072,000+262,144,000B, intra on bw=28,000,000,000B/s  → 单次 **33.0834 ms** × 94 层 = **3109.836 ms** |
| * MoE Compute | 214.728 | 6.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **2.2843 ms** × 94 层 = **214.728 ms** |
| **总计** | **3474.313** | **100%** | |

> 通信合计:3109.84 ms(89.5%)  — 计算合计:364.48 ms(10.5%)  — 通信/计算 = 8.53×

## ISL=4000, `rtx_pro_5000` (EMPIRICAL), BS=2, TTFT=4213.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 152.235 | 3.7% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×9216×4096 (nvfp4)  → 单次 **0.6876 ms** × 94 层 = **64.634 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×4096×8192 (nvfp4)  → 单次 **0.6112 ms** × 94 层 = **57.452 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00013): mem-op 512B  → 单次 **0.3207 ms** × 94 层 = **30.149 ms** |
| Logits + Other | 0.064 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 65,536,000B  → 单次 **0.0640 ms** × 1 层 = **0.064 ms** |
| * Elementwise / Norm | 46.400 | 1.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.2468 ms** × 94 层 = **23.200 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.2468 ms** × 94 层 = **23.200 ms** |
| * GEMM | 6.000 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8000×128×4096 (float16)  → 单次 **0.0638 ms** × 94 层 = **6.000 ms** |
| * MoE Communication | 3627.515 | 88.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=8000·topk=8, H=4096, D+C=262,144,000+524,288,000B, intra on bw=48,000,000,000B/s  → 单次 **38.5906 ms** × 94 层 = **3627.515 ms** |
| * MoE Compute | 258.534 | 6.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **2.7504 ms** × 94 层 = **258.534 ms** |
| **总计** | **4090.749** | **100%** | |

> 通信合计:3627.52 ms(88.7%)  — 计算合计:463.23 ms(11.3%)  — 通信/计算 = 7.83×

## ISL=4000, `mi355x` (EMPIRICAL), BS=21, TTFT=4832.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 174.327 | 3.7% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 84000×9216×4096 (nvfp4)  → 单次 **0.7875 ms** × 94 层 = **74.027 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 84000×4096×8192 (nvfp4)  → 单次 **0.7000 ms** × 94 层 = **65.802 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **0.3670 ms** × 94 层 = **34.498 ms** |
| Logits + Other | 0.111 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 688,128,000B  → 单次 **0.1105 ms** × 1 层 = **0.111 ms** |
| * Elementwise / Norm | 81.419 | 1.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 2,752,512,000B  → 单次 **0.4331 ms** × 94 层 = **40.710 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 2,752,512,000B  → 单次 **0.4331 ms** × 94 层 = **40.710 ms** |
| * GEMM | 10.438 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 84000×128×4096 (float16)  → 单次 **0.1110 ms** × 94 层 = **10.438 ms** |
| * MoE Communication | 4129.785 | 88.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=84000·topk=8, H=4096, D+C=2,752,512,000+5,505,024,000B, intra on bw=5.375e+11B/s  → 单次 **43.9339 ms** × 94 层 = **4129.785 ms** |
| * MoE Compute | 296.110 | 6.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=672000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **3.1501 ms** × 94 层 = **296.110 ms** |
| **总计** | **4692.189** | **100%** | |

> 通信合计:4129.78 ms(88.0%)  — 计算合计:562.40 ms(12.0%)  — 通信/计算 = 7.34×

## ISL=4000, `h200_sxm` (EMPIRICAL), BS=15, TTFT=4912.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 570.793 | 12.3% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 60000×9216×4096 (fp8)  → 单次 **2.8626 ms** × 94 层 = **269.089 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 60000×4096×8192 (fp8)  → 单次 **2.5446 ms** × 94 层 = **239.190 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷3.6e-05): mem-op 512B  → 单次 **0.6651 ms** × 94 层 = **62.515 ms** |
| Logits + Other | 0.131 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 491,520,000B  → 单次 **0.1310 ms** × 1 层 = **0.131 ms** |
| * Elementwise / Norm | 96.820 | 2.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,966,080,000B  → 单次 **0.5150 ms** × 94 层 = **48.410 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,966,080,000B  → 单次 **0.5150 ms** × 94 层 = **48.410 ms** |
| * GEMM | 12.434 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 60000×128×4096 (float16)  → 单次 **0.1323 ms** × 94 层 = **12.434 ms** |
| * MoE Communication | 2902.764 | 62.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=60000·topk=8, H=4096, D+C=1,966,080,000+3,932,160,000B, intra on bw=450,000,000,000B/s  → 单次 **30.8805 ms** × 94 层 = **2902.764 ms** |
| * MoE Compute | 1076.354 | 23.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=480000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **11.4506 ms** × 94 层 = **1076.354 ms** |
| **总计** | **4659.296** | **100%** | |

> 通信合计:2902.76 ms(62.3%)  — 计算合计:1756.53 ms(37.7%)  — 通信/计算 = 1.65×

## ISL=4000, `mi308x` (EMPIRICAL), BS=5, TTFT=4307.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 926.812 | 23.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 20000×9216×4096 (fp8)  → 单次 **4.6489 ms** × 94 层 = **436.993 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 20000×4096×8192 (fp8)  → 单次 **4.1323 ms** × 94 层 = **388.438 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷3.2e-05): mem-op 512B  → 单次 **1.0785 ms** × 94 层 = **101.381 ms** |
| Logits + Other | 0.042 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 163,840,000B  → 单次 **0.0416 ms** × 1 层 = **0.042 ms** |
| * Elementwise / Norm | 29.622 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 655,360,000B  → 单次 **0.1576 ms** × 94 层 = **14.811 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 655,360,000B  → 单次 **0.1576 ms** × 94 层 = **14.811 ms** |
| * GEMM | 12.139 | 0.3% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 20000×128×4096 (float16)  → 单次 **0.1291 ms** × 94 层 = **12.139 ms** |
| * MoE Communication | 1182.405 | 30.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=20000·topk=8, H=4096, D+C=655,360,000+1,310,720,000B, intra on bw=4.480e+11B/s  → 单次 **12.5788 ms** × 94 层 = **1182.405 ms** |
| * MoE Compute | 1747.971 | 44.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=160000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **18.5954 ms** × 94 层 = **1747.971 ms** |
| **总计** | **3898.991** | **100%** | |

> 通信合计:1182.40 ms(30.3%)  — 计算合计:2716.59 ms(69.7%)  — 通信/计算 = 0.44×

## ISL=4000, `ppu_m890l` (EMPIRICAL), BS=16, TTFT=4953.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 871.794 | 20.4% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (nvfp4)  → 单次 **3.9424 ms** × 94 层 = **370.588 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (nvfp4)  → 单次 **3.5044 ms** × 94 层 = **329.412 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷5e-05): mem-op 512B  → 单次 **1.8276 ms** × 94 层 = **171.794 ms** |
| Logits + Other | 0.196 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1958 ms** × 1 层 = **0.196 ms** |
| * Elementwise / Norm | 145.514 | 3.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **0.7740 ms** × 94 层 = **72.757 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **0.7740 ms** × 94 层 = **72.757 ms** |
| * GEMM | 20.588 | 0.5% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.2190 ms** × 94 层 = **20.588 ms** |
| * MoE Communication | 1743.163 | 40.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=800,000,000,000B/s  → 单次 **18.5443 ms** × 94 层 = **1743.163 ms** |
| * MoE Compute | 1482.352 | 34.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **15.7697 ms** × 94 层 = **1482.352 ms** |
| **总计** | **4263.607** | **100%** | |

> 通信合计:1743.16 ms(40.9%)  — 计算合计:2520.44 ms(59.1%)  — 通信/计算 = 0.69×

## ISL=4000, `rtx4090` (EMPIRICAL), BS=1, TTFT=3527.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 114.052 | 3.3% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×9216×4096 (fp8)  → 单次 **0.5711 ms** × 94 层 = **53.682 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×8192 (fp8)  → 单次 **0.5076 ms** × 94 层 = **47.717 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00017): mem-op 512B  → 单次 **0.1346 ms** × 94 层 = **12.653 ms** |
| Logits + Other | 0.044 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 32,768,000B  → 单次 **0.0436 ms** × 1 层 = **0.044 ms** |
| * Elementwise / Norm | 31.121 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 131,072,000B  → 单次 **0.1655 ms** × 94 层 = **15.561 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 131,072,000B  → 单次 **0.1655 ms** × 94 层 = **15.561 ms** |
| * GEMM | 4.531 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4000×128×4096 (float16)  → 单次 **0.0482 ms** × 94 层 = **4.531 ms** |
| * MoE Communication | 3109.836 | 89.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=4000·topk=8, H=4096, D+C=131,072,000+262,144,000B, intra on bw=28,000,000,000B/s  → 单次 **33.0834 ms** × 94 层 = **3109.836 ms** |
| * MoE Compute | 214.728 | 6.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **2.2843 ms** × 94 层 = **214.728 ms** |
| **总计** | **3474.313** | **100%** | |

> 通信合计:3109.84 ms(89.5%)  — 计算合计:364.48 ms(10.5%)  — 通信/计算 = 8.53×

## ISL=4000, `ppu_m890p` (EMPIRICAL), BS=16, TTFT=4717.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 804.589 | 19.7% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (nvfp4)  → 单次 **3.6384 ms** × 94 层 = **342.013 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (nvfp4)  → 单次 **3.2342 ms** × 94 层 = **304.011 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷5e-05): mem-op 512B  → 单次 **1.6869 ms** × 94 层 = **158.565 ms** |
| Logits + Other | 0.196 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1958 ms** × 1 层 = **0.196 ms** |
| * Elementwise / Norm | 145.514 | 3.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **0.7740 ms** × 94 层 = **72.757 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **0.7740 ms** × 94 层 = **72.757 ms** |
| * GEMM | 19.001 | 0.5% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.2021 ms** × 94 层 = **19.001 ms** |
| * MoE Communication | 1743.163 | 42.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=800,000,000,000B/s  → 单次 **18.5443 ms** × 94 层 = **1743.163 ms** |
| * MoE Compute | 1368.051 | 33.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **14.5537 ms** × 94 层 = **1368.051 ms** |
| **总计** | **4080.513** | **100%** | |

> 通信合计:1743.16 ms(42.7%)  — 计算合计:2337.35 ms(57.3%)  — 通信/计算 = 0.75×

## ISL=4000, `ppu_m530` (EMPIRICAL), BS=9, TTFT=4766.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 765.067 | 18.4% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 36000×9216×4096 (nvfp4)  → 单次 **3.4597 ms** × 94 层 = **325.208 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 36000×4096×8192 (nvfp4)  → 单次 **3.0753 ms** × 94 层 = **289.074 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷7.1e-05): mem-op 512B  → 单次 **1.6041 ms** × 94 层 = **150.785 ms** |
| Logits + Other | 0.157 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 294,912,000B  → 单次 **0.1566 ms** × 1 层 = **0.157 ms** |
| * Elementwise / Norm | 116.071 | 2.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,179,648,000B  → 单次 **0.6174 ms** × 94 层 = **58.036 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,179,648,000B  → 单次 **0.6174 ms** × 94 层 = **58.036 ms** |
| * GEMM | 18.030 | 0.4% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 36000×128×4096 (float16)  → 单次 **0.1918 ms** × 94 层 = **18.030 ms** |
| * MoE Communication | 1960.588 | 47.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=36000·topk=8, H=4096, D+C=1,179,648,000+2,359,296,000B, intra on bw=400,000,000,000B/s  → 单次 **20.8573 ms** × 94 层 = **1960.588 ms** |
| * MoE Compute | 1300.832 | 31.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2304000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **13.8386 ms** × 94 层 = **1300.832 ms** |
| **总计** | **4160.745** | **100%** | |

> 通信合计:1960.59 ms(47.1%)  — 计算合计:2200.16 ms(52.9%)  — 通信/计算 = 0.89×

## ISL=4000, `rtx5090` (EMPIRICAL), BS=2, TTFT=4018.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 99.716 | 2.5% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×9216×4096 (nvfp4)  → 单次 **0.4499 ms** × 94 层 = **42.293 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×4096×8192 (nvfp4)  → 单次 **0.3999 ms** × 94 层 = **37.594 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷9.5e-05): mem-op 512B  → 单次 **0.2110 ms** × 94 层 = **19.830 ms** |
| Logits + Other | 0.049 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 65,536,000B  → 单次 **0.0485 ms** × 1 层 = **0.049 ms** |
| * Elementwise / Norm | 34.788 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.1850 ms** × 94 层 = **17.394 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.1850 ms** × 94 层 = **17.394 ms** |
| * GEMM | 4.950 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8000×128×4096 (float16)  → 单次 **0.0527 ms** × 94 层 = **4.950 ms** |
| * MoE Communication | 3627.515 | 92.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=8000·topk=8, H=4096, D+C=262,144,000+524,288,000B, intra on bw=48,000,000,000B/s  → 单次 **38.5906 ms** × 94 层 = **3627.515 ms** |
| * MoE Compute | 169.172 | 4.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **1.7997 ms** × 94 层 = **169.172 ms** |
| **总计** | **3936.191** | **100%** | |

> 通信合计:3627.52 ms(92.2%)  — 计算合计:308.68 ms(7.8%)  — 通信/计算 = 11.75×

## ISL=4000, `rtx_pro_6000` (EMPIRICAL), BS=2, TTFT=3966.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 83.679 | 2.1% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×9216×4096 (nvfp4)  → 单次 **0.3775 ms** × 94 层 = **35.484 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×4096×8192 (nvfp4)  → 单次 **0.3355 ms** × 94 层 = **31.541 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00011): mem-op 512B  → 单次 **0.1772 ms** × 94 层 = **16.654 ms** |
| Logits + Other | 0.054 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 65,536,000B  → 单次 **0.0543 ms** × 1 层 = **0.054 ms** |
| * Elementwise / Norm | 39.139 | 1.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.2082 ms** × 94 层 = **19.569 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.2082 ms** × 94 层 = **19.569 ms** |
| * GEMM | 5.050 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8000×128×4096 (float16)  → 单次 **0.0537 ms** × 94 层 = **5.050 ms** |
| * MoE Communication | 3627.515 | 93.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=8000·topk=8, H=4096, D+C=262,144,000+524,288,000B, intra on bw=48,000,000,000B/s  → 单次 **38.5906 ms** × 94 层 = **3627.515 ms** |
| * MoE Compute | 141.935 | 3.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **1.5099 ms** × 94 层 = **141.935 ms** |
| **总计** | **3897.372** | **100%** | |

> 通信合计:3627.52 ms(93.1%)  — 计算合计:269.86 ms(6.9%)  — 通信/计算 = 13.44×

## ISL=4000, `l20` (EMPIRICAL), BS=1, TTFT=4050.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 157.630 | 4.0% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×9216×4096 (fp8)  → 单次 **0.7897 ms** × 94 层 = **74.234 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×8192 (fp8)  → 单次 **0.7020 ms** × 94 层 = **65.986 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.0002): mem-op 512B  → 单次 **0.1852 ms** × 94 层 = **17.410 ms** |
| Logits + Other | 0.050 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 32,768,000B  → 单次 **0.0504 ms** × 1 层 = **0.050 ms** |
| * Elementwise / Norm | 36.214 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 131,072,000B  → 单次 **0.1926 ms** × 94 层 = **18.107 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 131,072,000B  → 单次 **0.1926 ms** × 94 层 = **18.107 ms** |
| * GEMM | 4.738 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4000×128×4096 (float16)  → 单次 **0.0504 ms** × 94 层 = **4.738 ms** |
| * MoE Communication | 3482.565 | 87.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=4000·topk=8, H=4096, D+C=131,072,000+262,144,000B, intra on bw=25,000,000,000B/s  → 单次 **37.0486 ms** × 94 层 = **3482.565 ms** |
| * MoE Compute | 296.936 | 7.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **3.1589 ms** × 94 层 = **296.936 ms** |
| **总计** | **3978.134** | **100%** | |

> 通信合计:3482.57 ms(87.5%)  — 计算合计:495.57 ms(12.5%)  — 通信/计算 = 7.03×

## ISL=32000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=3811.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 537.074 | 19.6% | `context_attention` (query_mem_op, memory, empirical ÷5.1e-05): mem-op 512B  → 单次 **2.8297 ms** × 94 层 = **265.992 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (fp8)  → 单次 **1.5267 ms** × 94 层 = **143.514 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (fp8)  → 单次 **1.3571 ms** × 94 层 = **127.568 ms** |
| Logits + Other | 0.101 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 262,144,000B  → 单次 **0.1008 ms** × 1 层 = **0.101 ms** |
| * Elementwise / Norm | 74.121 | 2.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3943 ms** × 94 层 = **37.060 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3943 ms** × 94 层 = **37.060 ms** |
| * GEMM | 9.519 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.1013 ms** × 94 层 = **9.519 ms** |
| * MoE Communication | 1549.896 | 56.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=450,000,000,000B/s  → 单次 **16.4883 ms** × 94 层 = **1549.896 ms** |
| * MoE Compute | 574.056 | 20.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **6.1070 ms** × 94 层 = **574.056 ms** |
| **总计** | **2744.766** | **100%** | |

> 通信合计:1549.90 ms(56.5%)  — 计算合计:1194.87 ms(43.5%)  — 通信/计算 = 1.30×

## ISL=32000, `h200_sxm` (EMPIRICAL), BS=1, TTFT=3786.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 537.074 | 19.7% | `context_attention` (query_mem_op, memory, empirical ÷3.6e-05): mem-op 512B  → 单次 **2.8297 ms** × 94 层 = **265.992 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (fp8)  → 单次 **1.5267 ms** × 94 层 = **143.514 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (fp8)  → 单次 **1.3571 ms** × 94 层 = **127.568 ms** |
| Logits + Other | 0.071 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 262,144,000B  → 单次 **0.0713 ms** × 1 层 = **0.071 ms** |
| * Elementwise / Norm | 51.901 | 1.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.2761 ms** × 94 层 = **25.950 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.2761 ms** × 94 层 = **25.950 ms** |
| * GEMM | 6.643 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.0707 ms** × 94 层 = **6.643 ms** |
| * MoE Communication | 1549.896 | 57.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=450,000,000,000B/s  → 单次 **16.4883 ms** × 94 层 = **1549.896 ms** |
| * MoE Compute | 574.056 | 21.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **6.1070 ms** × 94 层 = **574.056 ms** |
| **总计** | **2719.640** | **100%** | |

> 通信合计:1549.90 ms(57.0%)  — 计算合计:1169.74 ms(43.0%)  — 通信/计算 = 1.32×

## ISL=32000, `gb300` (EMPIRICAL), BS=3, TTFT=4343.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 422.877 | 13.7% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **3.3578 ms** × 94 层 = **315.637 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×9216×4096 (nvfp4)  → 单次 **0.6040 ms** × 94 层 = **56.774 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×4096×8192 (nvfp4)  → 单次 **0.5369 ms** × 94 层 = **50.466 ms** |
| Logits + Other | 0.126 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 1 层 = **0.126 ms** |
| * Elementwise / Norm | 92.970 | 3.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 94 层 = **46.485 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 94 层 = **46.485 ms** |
| * GEMM | 11.927 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 96000×128×4096 (float16)  → 单次 **0.1269 ms** × 94 层 = **11.927 ms** |
| * MoE Communication | 2322.963 | 75.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=96000·topk=8, H=4096, D+C=3,145,728,000+6,291,456,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **24.7124 ms** × 94 层 = **2322.963 ms** |
| * MoE Compute | 227.096 | 7.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=6144000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **2.4159 ms** × 94 层 = **227.096 ms** |
| **总计** | **3077.960** | **100%** | |

> 通信合计:2322.96 ms(75.5%)  — 计算合计:755.00 ms(24.5%)  — 通信/计算 = 3.08×

## ISL=32000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=16168.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3587.678 | 39.6% | `context_attention` (query_mem_op, memory, empirical ÷4.2e-05): mem-op 512B  → 单次 **18.8957 ms** × 94 层 = **1776.192 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (fp8)  → 单次 **10.2024 ms** × 94 层 = **959.022 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (fp8)  → 单次 **9.0688 ms** × 94 层 = **852.464 ms** |
| Logits + Other | 0.083 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 262,144,000B  → 单次 **0.0829 ms** × 1 层 = **0.083 ms** |
| * Elementwise / Norm | 60.665 | 0.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3227 ms** × 94 层 = **30.333 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3227 ms** × 94 层 = **30.333 ms** |
| * GEMM | 26.639 | 0.3% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.2834 ms** × 94 层 = **26.639 ms** |
| * MoE Communication | 1549.896 | 17.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=450,000,000,000B/s  → 单次 **16.4883 ms** × 94 层 = **1549.896 ms** |
| * MoE Compute | 3836.088 | 42.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **40.8094 ms** × 94 层 = **3836.088 ms** |
| **总计** | **9061.049** | **100%** | |

> 通信合计:1549.90 ms(17.1%)  — 计算合计:7511.15 ms(82.9%)  — 通信/计算 = 0.21×

## ISL=32000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=10144.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 992.459 | 13.2% | `context_attention` (query_mem_op, memory, empirical ÷0.00011): mem-op 512B  → 单次 **6.9929 ms** × 94 层 = **657.334 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (nvfp4)  → 单次 **1.8874 ms** × 94 层 = **177.419 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (nvfp4)  → 单次 **1.6777 ms** × 94 层 = **157.706 ms** |
| Logits + Other | 0.208 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.2078 ms** × 1 层 = **0.208 ms** |
| * Elementwise / Norm | 154.574 | 2.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **0.8222 ms** × 94 层 = **77.287 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **0.8222 ms** × 94 层 = **77.287 ms** |
| * GEMM | 19.930 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.2120 ms** × 94 层 = **19.930 ms** |
| * MoE Communication | 5636.111 | 75.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=1.500e+11B/s  → 单次 **59.9586 ms** × 94 层 = **5636.111 ms** |
| * MoE Compute | 709.676 | 9.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=4096, I=1536, E=128/EP=4  → 单次 **7.5497 ms** × 94 层 = **709.676 ms** |
| **总计** | **7512.957** | **100%** | |

> 通信合计:5636.11 ms(75.0%)  — 计算合计:1876.85 ms(25.0%)  — 通信/计算 = 3.00×

## ISL=32000, `b200_sxm` (EMPIRICAL), BS=3, TTFT=4741.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 529.416 | 15.9% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **3.7307 ms** × 94 层 = **350.683 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×9216×4096 (nvfp4)  → 单次 **1.0066 ms** × 94 层 = **94.623 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×4096×8192 (nvfp4)  → 单次 **0.8948 ms** × 94 层 = **84.110 ms** |
| Logits + Other | 0.126 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 1 层 = **0.126 ms** |
| * Elementwise / Norm | 92.970 | 2.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 94 层 = **46.485 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 94 层 = **46.485 ms** |
| * GEMM | 11.927 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 96000×128×4096 (float16)  → 单次 **0.1269 ms** × 94 层 = **11.927 ms** |
| * MoE Communication | 2322.963 | 69.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=96000·topk=8, H=4096, D+C=3,145,728,000+6,291,456,000B, intra on bw=900,000,000,000B/s  → 单次 **24.7124 ms** × 94 层 = **2322.963 ms** |
| * MoE Compute | 378.494 | 11.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=768000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **4.0265 ms** × 94 层 = **378.494 ms** |
| **总计** | **3335.896** | **100%** | |

> 通信合计:2322.96 ms(69.6%)  — 计算合计:1012.93 ms(30.4%)  — 通信/计算 = 2.29×

## ISL=32000, `gb200` (EMPIRICAL), BS=3, TTFT=4510.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 476.497 | 14.7% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **3.3578 ms** × 94 层 = **315.637 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×9216×4096 (nvfp4)  → 单次 **0.9060 ms** × 94 层 = **85.161 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×4096×8192 (nvfp4)  → 单次 **0.8053 ms** × 94 层 = **75.699 ms** |
| Logits + Other | 0.126 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 1 层 = **0.126 ms** |
| * Elementwise / Norm | 92.970 | 2.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 94 层 = **46.485 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 94 层 = **46.485 ms** |
| * GEMM | 11.927 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 96000×128×4096 (float16)  → 单次 **0.1269 ms** × 94 层 = **11.927 ms** |
| * MoE Communication | 2322.963 | 71.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=96000·topk=8, H=4096, D+C=3,145,728,000+6,291,456,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **24.7124 ms** × 94 层 = **2322.963 ms** |
| * MoE Compute | 340.645 | 10.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=6144000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **3.6239 ms** × 94 层 = **340.645 ms** |
| **总计** | **3245.128** | **100%** | |

> 通信合计:2322.96 ms(71.6%)  — 计算合计:922.16 ms(28.4%)  — 通信/计算 = 2.52×

## ISL=32000, `b300_sxm` (EMPIRICAL), BS=3, TTFT=4566.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 473.243 | 15.0% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **3.7307 ms** × 94 层 = **350.683 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×9216×4096 (nvfp4)  → 单次 **0.6903 ms** × 94 层 = **64.885 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×4096×8192 (nvfp4)  → 单次 **0.6136 ms** × 94 层 = **57.675 ms** |
| Logits + Other | 0.126 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 1 层 = **0.126 ms** |
| * Elementwise / Norm | 92.970 | 2.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 94 层 = **46.485 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 94 层 = **46.485 ms** |
| * GEMM | 11.927 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 96000×128×4096 (float16)  → 单次 **0.1269 ms** × 94 层 = **11.927 ms** |
| * MoE Communication | 2322.963 | 73.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=96000·topk=8, H=4096, D+C=3,145,728,000+6,291,456,000B, intra on bw=900,000,000,000B/s  → 单次 **24.7124 ms** × 94 层 = **2322.963 ms** |
| * MoE Compute | 259.539 | 8.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=768000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **2.7611 ms** × 94 层 = **259.539 ms** |
| **总计** | **3160.768** | **100%** | |

> 通信合计:2322.96 ms(73.5%)  — 计算合计:837.80 ms(26.5%)  — 通信/计算 = 2.77×

## ISL=32000, `mi355x` (EMPIRICAL), BS=2, TTFT=4598.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 315.658 | 8.4% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **2.2247 ms** × 94 层 = **209.121 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (nvfp4)  → 单次 **0.6000 ms** × 94 层 = **56.402 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (nvfp4)  → 单次 **0.5334 ms** × 94 层 = **50.135 ms** |
| Logits + Other | 0.085 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 524,288,000B  → 单次 **0.0849 ms** × 1 层 = **0.085 ms** |
| * Elementwise / Norm | 62.168 | 1.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 2,097,152,000B  → 单次 **0.3307 ms** × 94 层 = **31.084 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 2,097,152,000B  → 单次 **0.3307 ms** × 94 层 = **31.084 ms** |
| * GEMM | 7.957 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.0846 ms** × 94 层 = **7.957 ms** |
| * MoE Communication | 3147.398 | 83.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=5.375e+11B/s  → 单次 **33.4830 ms** × 94 层 = **3147.398 ms** |
| * MoE Compute | 225.607 | 6.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **2.4001 ms** × 94 层 = **225.607 ms** |
| **总计** | **3758.873** | **100%** | |

> 通信合计:3147.40 ms(83.7%)  — 计算合计:611.47 ms(16.3%)  — 通信/计算 = 5.15×

## ISL=32000, `h20` (EMPIRICAL), BS=1, TTFT=16168.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3587.678 | 39.6% | `context_attention` (query_mem_op, memory, empirical ÷4.2e-05): mem-op 512B  → 单次 **18.8957 ms** × 94 层 = **1776.192 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (fp8)  → 单次 **10.2024 ms** × 94 层 = **959.022 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (fp8)  → 单次 **9.0688 ms** × 94 层 = **852.464 ms** |
| Logits + Other | 0.083 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 262,144,000B  → 单次 **0.0829 ms** × 1 层 = **0.083 ms** |
| * Elementwise / Norm | 60.665 | 0.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3227 ms** × 94 层 = **30.333 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3227 ms** × 94 层 = **30.333 ms** |
| * GEMM | 26.639 | 0.3% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.2834 ms** × 94 层 = **26.639 ms** |
| * MoE Communication | 1549.896 | 17.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=450,000,000,000B/s  → 单次 **16.4883 ms** × 94 层 = **1549.896 ms** |
| * MoE Compute | 3836.088 | 42.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **40.8094 ms** × 94 层 = **3836.088 ms** |
| **总计** | **9061.049** | **100%** | |

> 通信合计:1549.90 ms(17.1%)  — 计算合计:7511.15 ms(82.9%)  — 通信/计算 = 0.21×

## ISL=32000, `l20` (EMPIRICAL), BS=1, TTFT=37157.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2221.745 | 6.8% | `context_attention` (query_mem_op, memory, empirical ÷0.0002): mem-op 512B  → 单次 **11.7020 ms** × 94 层 = **1099.988 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (fp8)  → 单次 **6.3178 ms** × 94 层 = **593.871 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (fp8)  → 单次 **5.6158 ms** × 94 层 = **527.886 ms** |
| Logits + Other | 0.382 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.3823 ms** × 1 层 = **0.382 ms** |
| * Elementwise / Norm | 285.767 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **1.5200 ms** × 94 层 = **142.883 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **1.5200 ms** × 94 层 = **142.883 ms** |
| * GEMM | 36.907 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.3926 ms** × 94 层 = **36.907 ms** |
| * MoE Communication | 27834.201 | 85.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=25,000,000,000B/s  → 单次 **296.1085 ms** × 94 层 = **27834.201 ms** |
| * MoE Compute | 2375.485 | 7.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **25.2711 ms** × 94 层 = **2375.485 ms** |
| **总计** | **32754.487** | **100%** | |

> 通信合计:27834.20 ms(85.0%)  — 计算合计:4920.29 ms(15.0%)  — 通信/计算 = 5.66×

## ISL=32000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=5742.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 536.803 | 11.5% | `context_attention` (query_mem_op, memory, empirical ÷5.1e-05): mem-op 512B  → 单次 **2.8283 ms** × 94 层 = **265.858 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (fp8)  → 单次 **1.5260 ms** × 94 层 = **143.441 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (fp8)  → 单次 **1.3564 ms** × 94 层 = **127.503 ms** |
| Logits + Other | 0.101 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 262,144,000B  → 单次 **0.1008 ms** × 1 层 = **0.101 ms** |
| * Elementwise / Norm | 74.121 | 1.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3943 ms** × 94 层 = **37.060 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3943 ms** × 94 层 = **37.060 ms** |
| * GEMM | 9.519 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.1013 ms** × 94 层 = **9.519 ms** |
| * MoE Communication | 3482.565 | 74.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=200,000,000,000B/s  → 单次 **37.0486 ms** × 94 层 = **3482.565 ms** |
| * MoE Compute | 573.766 | 12.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **6.1039 ms** × 94 层 = **573.766 ms** |
| **总计** | **4676.874** | **100%** | |

> 通信合计:3482.57 ms(74.5%)  — 计算合计:1194.31 ms(25.5%)  — 通信/计算 = 2.92×

## ISL=32000, `rtx4090` (EMPIRICAL), BS=1, TTFT=31638.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1606.710 | 5.6% | `context_attention` (query_mem_op, memory, empirical ÷0.00017): mem-op 512B  → 单次 **8.4629 ms** × 94 层 = **795.516 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (fp8)  → 单次 **4.5687 ms** × 94 层 = **429.456 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (fp8)  → 单次 **4.0611 ms** × 94 层 = **381.739 ms** |
| Logits + Other | 0.328 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.3281 ms** × 1 层 = **0.328 ms** |
| * Elementwise / Norm | 245.024 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **1.3033 ms** × 94 层 = **122.512 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **1.3033 ms** × 94 层 = **122.512 ms** |
| * GEMM | 31.635 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.3365 ms** × 94 层 = **31.635 ms** |
| * MoE Communication | 24852.368 | 87.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=28,000,000,000B/s  → 单次 **264.3869 ms** × 94 层 = **24852.368 ms** |
| * MoE Compute | 1717.824 | 6.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **18.2747 ms** × 94 层 = **1717.824 ms** |
| **总计** | **28453.889** | **100%** | |

> 通信合计:24852.37 ms(87.3%)  — 计算合计:3601.52 ms(12.7%)  — 通信/计算 = 6.90×

## ISL=32000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=31638.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1606.710 | 5.6% | `context_attention` (query_mem_op, memory, empirical ÷0.00017): mem-op 512B  → 单次 **8.4629 ms** × 94 层 = **795.516 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (fp8)  → 单次 **4.5687 ms** × 94 层 = **429.456 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (fp8)  → 单次 **4.0611 ms** × 94 层 = **381.739 ms** |
| Logits + Other | 0.328 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.3281 ms** × 1 层 = **0.328 ms** |
| * Elementwise / Norm | 245.024 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **1.3033 ms** × 94 层 = **122.512 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **1.3033 ms** × 94 层 = **122.512 ms** |
| * GEMM | 31.635 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.3365 ms** × 94 层 = **31.635 ms** |
| * MoE Communication | 24852.368 | 87.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=28,000,000,000B/s  → 单次 **264.3869 ms** × 94 层 = **24852.368 ms** |
| * MoE Compute | 1717.824 | 6.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **18.2747 ms** × 94 层 = **1717.824 ms** |
| **总计** | **28453.889** | **100%** | |

> 通信合计:24852.37 ms(87.3%)  — 计算合计:3601.52 ms(12.7%)  — 通信/计算 = 6.90×

## ISL=32000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=21020.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1446.102 | 8.4% | `context_attention` (query_mem_op, memory, empirical ÷0.00013): mem-op 512B  → 单次 **10.1889 ms** × 94 层 = **957.760 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (nvfp4)  → 单次 **2.7504 ms** × 94 层 = **258.534 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (nvfp4)  → 单次 **2.4448 ms** × 94 层 = **229.808 ms** |
| Logits + Other | 0.247 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.2468 ms** × 1 层 = **0.247 ms** |
| * Elementwise / Norm | 183.909 | 1.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **0.9782 ms** × 94 层 = **91.954 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **0.9782 ms** × 94 层 = **91.954 ms** |
| * GEMM | 23.726 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.2524 ms** × 94 层 = **23.726 ms** |
| * MoE Communication | 14498.781 | 84.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=48,000,000,000B/s  → 单次 **154.2424 ms** × 94 层 = **14498.781 ms** |
| * MoE Compute | 1034.137 | 6.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **11.0015 ms** × 94 层 = **1034.137 ms** |
| **总计** | **17186.902** | **100%** | |

> 通信合计:14498.78 ms(84.4%)  — 计算合计:2688.12 ms(15.6%)  — 通信/计算 = 5.39×

## ISL=32000, `mi308x` (EMPIRICAL), BS=1, TTFT=12551.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2615.708 | 35.5% | `context_attention` (query_mem_op, memory, empirical ÷3.2e-05): mem-op 512B  → 单次 **13.7768 ms** × 94 层 = **1295.019 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (fp8)  → 单次 **7.4382 ms** × 94 层 = **699.188 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (fp8)  → 单次 **6.6117 ms** × 94 层 = **621.501 ms** |
| Logits + Other | 0.065 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 262,144,000B  → 单次 **0.0648 ms** × 1 层 = **0.065 ms** |
| * Elementwise / Norm | 47.057 | 0.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.2503 ms** × 94 层 = **23.529 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.2503 ms** × 94 层 = **23.529 ms** |
| * GEMM | 19.422 | 0.3% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.2066 ms** × 94 层 = **19.422 ms** |
| * MoE Communication | 1889.592 | 25.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=4.480e+11B/s  → 单次 **20.1020 ms** × 94 层 = **1889.592 ms** |
| * MoE Compute | 2796.754 | 38.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **29.7527 ms** × 94 层 = **2796.754 ms** |
| **总计** | **7368.598** | **100%** | |

> 通信合计:1889.59 ms(25.6%)  — 计算合计:5479.01 ms(74.4%)  — 通信/计算 = 0.34×

## ISL=32000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=18141.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 794.012 | 5.0% | `context_attention` (query_mem_op, memory, empirical ÷0.00011): mem-op 512B  → 单次 **5.5948 ms** × 94 层 = **525.912 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (nvfp4)  → 单次 **1.5099 ms** × 94 层 = **141.935 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (nvfp4)  → 单次 **1.3422 ms** × 94 层 = **126.165 ms** |
| Logits + Other | 0.208 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.2082 ms** × 1 层 = **0.208 ms** |
| * Elementwise / Norm | 154.863 | 1.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **0.8237 ms** × 94 层 = **77.431 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **0.8237 ms** × 94 层 = **77.431 ms** |
| * GEMM | 19.967 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.2124 ms** × 94 层 = **19.967 ms** |
| * MoE Communication | 14498.781 | 90.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=48,000,000,000B/s  → 单次 **154.2424 ms** × 94 层 = **14498.781 ms** |
| * MoE Compute | 567.741 | 3.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **6.0398 ms** × 94 层 = **567.741 ms** |
| **总计** | **16035.573** | **100%** | |

> 通信合计:14498.78 ms(90.4%)  — 计算合计:1536.79 ms(9.6%)  — 通信/计算 = 9.43×

## ISL=32000, `ppu_m530` (EMPIRICAL), BS=1, TTFT=8921.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1616.898 | 34.9% | `context_attention` (query_mem_op, memory, empirical ÷7.1e-05): mem-op 512B  → 单次 **11.3922 ms** × 94 层 = **1070.870 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (nvfp4)  → 单次 **3.0753 ms** × 94 层 = **289.074 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (nvfp4)  → 单次 **2.7336 ms** × 94 层 = **256.955 ms** |
| Logits + Other | 0.140 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 262,144,000B  → 单次 **0.1395 ms** × 1 层 = **0.140 ms** |
| * Elementwise / Norm | 103.237 | 2.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **0.5491 ms** × 94 层 = **51.619 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **0.5491 ms** × 94 层 = **51.619 ms** |
| * GEMM | 16.027 | 0.3% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.1705 ms** × 94 层 = **16.027 ms** |
| * MoE Communication | 1743.163 | 37.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=400,000,000,000B/s  → 单次 **18.5443 ms** × 94 层 = **1743.163 ms** |
| * MoE Compute | 1156.295 | 24.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **12.3010 ms** × 94 层 = **1156.295 ms** |
| **总计** | **4635.760** | **100%** | |

> 通信合计:1743.16 ms(37.6%)  — 计算合计:2892.60 ms(62.4%)  — 通信/计算 = 0.60×

## ISL=32000, `ppu_m890l` (EMPIRICAL), BS=1, TTFT=5483.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1036.500 | 37.9% | `context_attention` (query_mem_op, memory, empirical ÷5e-05): mem-op 512B  → 单次 **7.3032 ms** × 94 层 = **686.500 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (nvfp4)  → 单次 **1.9712 ms** × 94 层 = **185.294 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (nvfp4)  → 单次 **1.7522 ms** × 94 层 = **164.706 ms** |
| Logits + Other | 0.099 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 262,144,000B  → 单次 **0.0994 ms** × 1 层 = **0.099 ms** |
| * Elementwise / Norm | 73.039 | 2.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3885 ms** × 94 层 = **36.520 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3885 ms** × 94 层 = **36.520 ms** |
| * GEMM | 10.294 | 0.4% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.1095 ms** × 94 层 = **10.294 ms** |
| * MoE Communication | 873.461 | 31.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=800,000,000,000B/s  → 单次 **9.2921 ms** × 94 层 = **873.461 ms** |
| * MoE Compute | 741.176 | 27.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **7.8849 ms** × 94 层 = **741.176 ms** |
| **总计** | **2734.570** | **100%** | |

> 通信合计:873.46 ms(31.9%)  — 计算合计:1861.11 ms(68.1%)  — 通信/计算 = 0.47×

## ISL=32000, `ppu_m890p` (EMPIRICAL), BS=1, TTFT=5133.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 956.595 | 36.8% | `context_attention` (query_mem_op, memory, empirical ÷5e-05): mem-op 512B  → 单次 **6.7402 ms** × 94 层 = **633.583 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (nvfp4)  → 单次 **1.8192 ms** × 94 层 = **171.006 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (nvfp4)  → 单次 **1.6171 ms** × 94 层 = **152.006 ms** |
| Logits + Other | 0.099 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 262,144,000B  → 单次 **0.0994 ms** × 1 层 = **0.099 ms** |
| * Elementwise / Norm | 73.039 | 2.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3885 ms** × 94 层 = **36.520 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3885 ms** × 94 层 = **36.520 ms** |
| * GEMM | 9.500 | 0.4% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.1011 ms** × 94 层 = **9.500 ms** |
| * MoE Communication | 873.461 | 33.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=800,000,000,000B/s  → 单次 **9.2921 ms** × 94 层 = **873.461 ms** |
| * MoE Compute | 684.025 | 26.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **7.2769 ms** × 94 层 = **684.025 ms** |
| **总计** | **2596.720** | **100%** | |

> 通信合计:873.46 ms(33.6%)  — 计算合计:1723.26 ms(66.4%)  — 通信/计算 = 0.51×

## ISL=32000, `rtx5090` (EMPIRICAL), BS=1, TTFT=18790.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 947.083 | 5.8% | `context_attention` (query_mem_op, memory, empirical ÷9.5e-05): mem-op 512B  → 单次 **6.6759 ms** × 94 层 = **627.536 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×9216×4096 (nvfp4)  → 单次 **1.7997 ms** × 94 层 = **169.172 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×8192 (nvfp4)  → 单次 **1.5997 ms** × 94 层 = **150.375 ms** |
| Logits + Other | 0.185 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 262,144,000B  → 单次 **0.1850 ms** × 1 层 = **0.185 ms** |
| * Elementwise / Norm | 137.461 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **0.7312 ms** × 94 层 = **68.731 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,048,576,000B  → 单次 **0.7312 ms** × 94 层 = **68.731 ms** |
| * GEMM | 17.715 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×128×4096 (float16)  → 单次 **0.1885 ms** × 94 层 = **17.715 ms** |
| * MoE Communication | 14498.781 | 89.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=4096, D+C=1,048,576,000+2,097,152,000B, intra on bw=48,000,000,000B/s  → 单次 **154.2424 ms** × 94 层 = **14498.781 ms** |
| * MoE Compute | 676.688 | 4.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **7.1988 ms** × 94 层 = **676.688 ms** |
| **总计** | **16277.914** | **100%** | |

> 通信合计:14498.78 ms(89.1%)  — 计算合计:1779.13 ms(10.9%)  — 通信/计算 = 8.15×

## ISL=64000, `h20` (EMPIRICAL), BS=1, TTFT=50088.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 10727.064 | 49.5% | `context_attention` (query_mem_op, memory, empirical ÷4.2e-05): mem-op 512B  → 单次 **75.5754 ms** × 94 层 = **7104.092 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (fp8)  → 单次 **20.4047 ms** × 94 层 = **1918.044 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (fp8)  → 单次 **18.1375 ms** × 94 层 = **1704.928 ms** |
| Logits + Other | 0.163 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1628 ms** × 1 层 = **0.163 ms** |
| * Elementwise / Norm | 120.767 | 0.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **0.6424 ms** × 94 层 = **60.383 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **0.6424 ms** × 94 层 = **60.383 ms** |
| * GEMM | 53.279 | 0.2% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.5668 ms** × 94 层 = **53.279 ms** |
| * MoE Communication | 3096.031 | 14.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=450,000,000,000B/s  → 单次 **32.9365 ms** × 94 层 = **3096.031 ms** |
| * MoE Compute | 7672.176 | 35.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **81.6189 ms** × 94 层 = **7672.176 ms** |
| **总计** | **21669.479** | **100%** | |

> 通信合计:3096.03 ms(14.3%)  — 计算合计:18573.45 ms(85.7%)  — 通信/计算 = 0.17×

## ISL=64000, `b200_sxm` (EMPIRICAL), BS=1, TTFT=4331.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 586.658 | 23.9% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **4.9734 ms** × 94 层 = **467.502 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (nvfp4)  → 单次 **0.6711 ms** × 94 层 = **63.082 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (nvfp4)  → 单次 **0.5965 ms** × 94 层 = **56.073 ms** |
| Logits + Other | 0.085 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 524,288,000B  → 单次 **0.0849 ms** × 1 层 = **0.085 ms** |
| * Elementwise / Norm | 62.168 | 2.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 2,097,152,000B  → 单次 **0.3307 ms** × 94 层 = **31.084 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 2,097,152,000B  → 单次 **0.3307 ms** × 94 层 = **31.084 ms** |
| * GEMM | 7.957 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.0846 ms** × 94 层 = **7.957 ms** |
| * MoE Communication | 1549.896 | 63.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=900,000,000,000B/s  → 单次 **16.4883 ms** × 94 层 = **1549.896 ms** |
| * MoE Compute | 252.329 | 10.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **2.6844 ms** × 94 层 = **252.329 ms** |
| **总计** | **2459.092** | **100%** | |

> 通信合计:1549.90 ms(63.0%)  — 计算合计:909.20 ms(37.0%)  — 通信/计算 = 1.70×

## ISL=64000, `b300_sxm` (EMPIRICAL), BS=1, TTFT=4214.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 549.209 | 23.4% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **4.9734 ms** × 94 层 = **467.502 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (nvfp4)  → 单次 **0.4602 ms** × 94 层 = **43.256 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (nvfp4)  → 单次 **0.4090 ms** × 94 层 = **38.450 ms** |
| Logits + Other | 0.085 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 524,288,000B  → 单次 **0.0849 ms** × 1 层 = **0.085 ms** |
| * Elementwise / Norm | 62.168 | 2.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 2,097,152,000B  → 单次 **0.3307 ms** × 94 层 = **31.084 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 2,097,152,000B  → 单次 **0.3307 ms** × 94 层 = **31.084 ms** |
| * GEMM | 7.957 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.0846 ms** × 94 层 = **7.957 ms** |
| * MoE Communication | 1549.896 | 66.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=900,000,000,000B/s  → 单次 **16.4883 ms** × 94 层 = **1549.896 ms** |
| * MoE Compute | 173.026 | 7.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **1.8407 ms** × 94 层 = **173.026 ms** |
| **总计** | **2342.340** | **100%** | |

> 通信合计:1549.90 ms(66.2%)  — 计算合计:792.44 ms(33.8%)  — 通信/计算 = 1.96×

## ISL=64000, `gb200` (EMPIRICAL), BS=1, TTFT=4060.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 528.015 | 22.2% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **4.4763 ms** × 94 层 = **420.775 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (nvfp4)  → 单次 **0.6040 ms** × 94 层 = **56.774 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (nvfp4)  → 单次 **0.5369 ms** × 94 层 = **50.466 ms** |
| Logits + Other | 0.085 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 524,288,000B  → 单次 **0.0849 ms** × 1 层 = **0.085 ms** |
| * Elementwise / Norm | 62.168 | 2.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 2,097,152,000B  → 单次 **0.3307 ms** × 94 层 = **31.084 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 2,097,152,000B  → 单次 **0.3307 ms** × 94 层 = **31.084 ms** |
| * GEMM | 7.957 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.0846 ms** × 94 层 = **7.957 ms** |
| * MoE Communication | 1549.896 | 65.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **16.4883 ms** × 94 层 = **1549.896 ms** |
| * MoE Compute | 227.096 | 9.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **2.4159 ms** × 94 层 = **227.096 ms** |
| **总计** | **2375.216** | **100%** | |

> 通信合计:1549.90 ms(65.3%)  — 计算合计:825.32 ms(34.7%)  — 通信/计算 = 1.88×

## ISL=64000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=10272.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1605.455 | 26.7% | `context_attention` (query_mem_op, memory, empirical ÷5.1e-05): mem-op 512B  → 单次 **11.3116 ms** × 94 层 = **1063.292 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (fp8)  → 单次 **3.0535 ms** × 94 层 = **287.028 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (fp8)  → 单次 **2.7142 ms** × 94 层 = **255.136 ms** |
| Logits + Other | 0.199 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1986 ms** × 1 层 = **0.199 ms** |
| * Elementwise / Norm | 147.678 | 2.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **0.7855 ms** × 94 层 = **73.839 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **0.7855 ms** × 94 层 = **73.839 ms** |
| * GEMM | 19.001 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.2021 ms** × 94 层 = **19.001 ms** |
| * MoE Communication | 3096.031 | 51.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=450,000,000,000B/s  → 单次 **32.9365 ms** × 94 层 = **3096.031 ms** |
| * MoE Compute | 1148.111 | 19.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **12.2139 ms** × 94 层 = **1148.111 ms** |
| **总计** | **6016.475** | **100%** | |

> 通信合计:3096.03 ms(51.5%)  — 计算合计:2920.44 ms(48.5%)  — 通信/计算 = 1.06×

## ISL=64000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=50088.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 10727.064 | 49.5% | `context_attention` (query_mem_op, memory, empirical ÷4.2e-05): mem-op 512B  → 单次 **75.5754 ms** × 94 层 = **7104.092 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (fp8)  → 单次 **20.4047 ms** × 94 层 = **1918.044 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (fp8)  → 单次 **18.1375 ms** × 94 层 = **1704.928 ms** |
| Logits + Other | 0.163 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1628 ms** × 1 层 = **0.163 ms** |
| * Elementwise / Norm | 120.767 | 0.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **0.6424 ms** × 94 层 = **60.383 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **0.6424 ms** × 94 层 = **60.383 ms** |
| * GEMM | 53.279 | 0.2% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.5668 ms** × 94 层 = **53.279 ms** |
| * MoE Communication | 3096.031 | 14.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=450,000,000,000B/s  → 单次 **32.9365 ms** × 94 层 = **3096.031 ms** |
| * MoE Compute | 7672.176 | 35.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **81.6189 ms** × 94 层 = **7672.176 ms** |
| **总计** | **21669.479** | **100%** | |

> 通信合计:3096.03 ms(14.3%)  — 计算合计:18573.45 ms(85.7%)  — 通信/计算 = 0.17×

## ISL=64000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=14134.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1604.644 | 16.2% | `context_attention` (query_mem_op, memory, empirical ÷5.1e-05): mem-op 512B  → 单次 **11.3059 ms** × 94 层 = **1062.755 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (fp8)  → 单次 **3.0519 ms** × 94 层 = **286.883 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (fp8)  → 单次 **2.7128 ms** × 94 层 = **255.007 ms** |
| Logits + Other | 0.199 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1986 ms** × 1 层 = **0.199 ms** |
| * Elementwise / Norm | 147.678 | 1.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **0.7855 ms** × 94 层 = **73.839 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **0.7855 ms** × 94 层 = **73.839 ms** |
| * GEMM | 19.001 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.2021 ms** × 94 层 = **19.001 ms** |
| * MoE Communication | 6961.370 | 70.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=200,000,000,000B/s  → 单次 **74.0571 ms** × 94 层 = **6961.370 ms** |
| * MoE Compute | 1147.531 | 11.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **12.2078 ms** × 94 层 = **1147.531 ms** |
| **总计** | **9880.422** | **100%** | |

> 通信合计:6961.37 ms(70.5%)  — 计算合计:2919.05 ms(29.5%)  — 通信/计算 = 2.38×

## ISL=64000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=71221.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4803.773 | 8.2% | `context_attention` (query_mem_op, memory, empirical ÷0.00017): mem-op 512B  → 单次 **33.8445 ms** × 94 层 = **3181.383 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (fp8)  → 单次 **9.1374 ms** × 94 层 = **858.912 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (fp8)  → 单次 **8.1221 ms** × 94 层 = **763.478 ms** |
| Logits + Other | 0.653 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 524,288,000B  → 单次 **0.6532 ms** × 1 层 = **0.653 ms** |
| * Elementwise / Norm | 489.483 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **2.6036 ms** × 94 层 = **244.742 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **2.6036 ms** × 94 层 = **244.742 ms** |
| * GEMM | 63.147 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.6718 ms** × 94 层 = **63.147 ms** |
| * MoE Communication | 49700.975 | 85.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=28,000,000,000B/s  → 单次 **528.7338 ms** × 94 层 = **49700.975 ms** |
| * MoE Compute | 3435.649 | 5.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **36.5495 ms** × 94 层 = **3435.649 ms** |
| **总计** | **58493.681** | **100%** | |

> 通信合计:49700.98 ms(85.0%)  — 计算合计:8792.71 ms(15.0%)  — 通信/计算 = 5.65×

## ISL=64000, `h200_sxm` (EMPIRICAL), BS=1, TTFT=10222.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1605.455 | 26.9% | `context_attention` (query_mem_op, memory, empirical ÷3.6e-05): mem-op 512B  → 单次 **11.3116 ms** × 94 层 = **1063.292 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (fp8)  → 单次 **3.0535 ms** × 94 层 = **287.028 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (fp8)  → 单次 **2.7142 ms** × 94 层 = **255.136 ms** |
| Logits + Other | 0.140 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 524,288,000B  → 单次 **0.1395 ms** × 1 层 = **0.140 ms** |
| * Elementwise / Norm | 103.237 | 1.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **0.5491 ms** × 94 层 = **51.619 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **0.5491 ms** × 94 层 = **51.619 ms** |
| * GEMM | 13.261 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.1411 ms** × 94 层 = **13.261 ms** |
| * MoE Communication | 3096.031 | 51.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=450,000,000,000B/s  → 单次 **32.9365 ms** × 94 层 = **3096.031 ms** |
| * MoE Compute | 1148.111 | 19.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **12.2139 ms** × 94 层 = **1148.111 ms** |
| **总计** | **5966.235** | **100%** | |

> 通信合计:3096.03 ms(51.9%)  — 计算合计:2870.20 ms(48.1%)  — 通信/计算 = 1.08×

## ISL=64000, `l20` (EMPIRICAL), BS=1, TTFT=85303.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6642.787 | 9.8% | `context_attention` (query_mem_op, memory, empirical ÷0.0002): mem-op 512B  → 单次 **46.8008 ms** × 94 层 = **4399.273 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (fp8)  → 单次 **12.6356 ms** × 94 层 = **1187.743 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (fp8)  → 单次 **11.2316 ms** × 94 层 = **1055.771 ms** |
| Logits + Other | 0.762 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 524,288,000B  → 单次 **0.7615 ms** × 1 层 = **0.762 ms** |
| * Elementwise / Norm | 570.970 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **3.0371 ms** × 94 层 = **285.485 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **3.0371 ms** × 94 层 = **285.485 ms** |
| * GEMM | 73.671 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.7837 ms** × 94 层 = **73.671 ms** |
| * MoE Communication | 55664.641 | 82.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=25,000,000,000B/s  → 单次 **592.1770 ms** × 94 层 = **55664.641 ms** |
| * MoE Compute | 4750.971 | 7.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **50.5422 ms** × 94 层 = **4750.971 ms** |
| **总计** | **67703.802** | **100%** | |

> 通信合计:55664.64 ms(82.2%)  — 计算合计:12039.16 ms(17.8%)  — 通信/计算 = 4.62×

## ISL=64000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=26852.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3298.906 | 20.2% | `context_attention` (query_mem_op, memory, empirical ÷0.00011): mem-op 512B  → 单次 **27.9644 ms** × 94 层 = **2628.657 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (nvfp4)  → 单次 **3.7749 ms** × 94 层 = **354.838 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (nvfp4)  → 单次 **3.3554 ms** × 94 层 = **315.412 ms** |
| Logits + Other | 0.413 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.4126 ms** × 1 层 = **0.413 ms** |
| * Elementwise / Norm | 308.583 | 1.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **1.6414 ms** × 94 层 = **154.292 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **1.6414 ms** × 94 层 = **154.292 ms** |
| * GEMM | 39.783 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.4232 ms** × 94 层 = **39.783 ms** |
| * MoE Communication | 11268.462 | 69.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=1.500e+11B/s  → 单次 **119.8773 ms** × 94 层 = **11268.462 ms** |
| * MoE Compute | 1419.352 | 8.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=4096, I=1536, E=128/EP=4  → 单次 **15.0995 ms** × 94 层 = **1419.352 ms** |
| **总计** | **16335.499** | **100%** | |

> 通信合计:11268.46 ms(69.0%)  — 计算合计:5067.04 ms(31.0%)  — 通信/计算 = 2.22×

## ISL=64000, `rtx4090` (EMPIRICAL), BS=1, TTFT=71221.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4803.773 | 8.2% | `context_attention` (query_mem_op, memory, empirical ÷0.00017): mem-op 512B  → 单次 **33.8445 ms** × 94 层 = **3181.383 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (fp8)  → 单次 **9.1374 ms** × 94 层 = **858.912 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (fp8)  → 单次 **8.1221 ms** × 94 层 = **763.478 ms** |
| Logits + Other | 0.653 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 524,288,000B  → 单次 **0.6532 ms** × 1 层 = **0.653 ms** |
| * Elementwise / Norm | 489.483 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **2.6036 ms** × 94 层 = **244.742 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **2.6036 ms** × 94 层 = **244.742 ms** |
| * GEMM | 63.147 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.6718 ms** × 94 层 = **63.147 ms** |
| * MoE Communication | 49700.975 | 85.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=28,000,000,000B/s  → 单次 **528.7338 ms** × 94 层 = **49700.975 ms** |
| * MoE Compute | 3435.649 | 5.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **36.5495 ms** × 94 层 = **3435.649 ms** |
| **总计** | **58493.681** | **100%** | |

> 通信合计:49700.98 ms(85.0%)  — 计算合计:8792.71 ms(15.0%)  — 通信/计算 = 5.65×

## ISL=64000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=51608.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4807.046 | 13.2% | `context_attention` (query_mem_op, memory, empirical ÷0.00013): mem-op 512B  → 单次 **40.7485 ms** × 94 层 = **3830.362 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (nvfp4)  → 单次 **5.5007 ms** × 94 层 = **517.068 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (nvfp4)  → 单次 **4.8895 ms** × 94 层 = **459.616 ms** |
| Logits + Other | 0.491 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 524,288,000B  → 单次 **0.4906 ms** × 1 层 = **0.491 ms** |
| * Elementwise / Norm | 367.254 | 1.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **1.9535 ms** × 94 层 = **183.627 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **1.9535 ms** × 94 层 = **183.627 ms** |
| * GEMM | 47.360 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.5038 ms** × 94 层 = **47.360 ms** |
| * MoE Communication | 28993.802 | 79.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=48,000,000,000B/s  → 单次 **308.4447 ms** × 94 层 = **28993.802 ms** |
| * MoE Compute | 2068.273 | 5.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **22.0029 ms** × 94 层 = **2068.273 ms** |
| **总计** | **36284.226** | **100%** | |

> 通信合计:28993.80 ms(79.9%)  — 计算合计:7290.42 ms(20.1%)  — 通信/计算 = 3.98×

## ISL=64000, `ppu_m890p` (EMPIRICAL), BS=1, TTFT=16592.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3179.677 | 49.3% | `context_attention` (query_mem_op, memory, empirical ÷5e-05): mem-op 512B  → 单次 **26.9538 ms** × 94 层 = **2533.653 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (nvfp4)  → 单次 **3.6384 ms** × 94 层 = **342.013 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (nvfp4)  → 单次 **3.2342 ms** × 94 层 = **304.011 ms** |
| Logits + Other | 0.196 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1958 ms** × 1 层 = **0.196 ms** |
| * Elementwise / Norm | 145.514 | 2.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **0.7740 ms** × 94 层 = **72.757 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **0.7740 ms** × 94 层 = **72.757 ms** |
| * GEMM | 19.001 | 0.3% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.2021 ms** × 94 层 = **19.001 ms** |
| * MoE Communication | 1743.163 | 27.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=800,000,000,000B/s  → 单次 **18.5443 ms** × 94 层 = **1743.163 ms** |
| * MoE Compute | 1368.051 | 21.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **14.5537 ms** × 94 层 = **1368.051 ms** |
| **总计** | **6455.601** | **100%** | |

> 通信合计:1743.16 ms(27.0%)  — 计算合计:4712.44 ms(73.0%)  — 通信/计算 = 0.37×

## ISL=64000, `gb300` (EMPIRICAL), BS=1, TTFT=3949.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 492.268 | 21.7% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **4.4763 ms** × 94 层 = **420.775 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (nvfp4)  → 单次 **0.4027 ms** × 94 层 = **37.849 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (nvfp4)  → 单次 **0.3579 ms** × 94 层 = **33.644 ms** |
| Logits + Other | 0.085 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 524,288,000B  → 单次 **0.0849 ms** × 1 层 = **0.085 ms** |
| * Elementwise / Norm | 62.168 | 2.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 2,097,152,000B  → 单次 **0.3307 ms** × 94 层 = **31.084 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 2,097,152,000B  → 单次 **0.3307 ms** × 94 层 = **31.084 ms** |
| * GEMM | 7.957 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.0846 ms** × 94 层 = **7.957 ms** |
| * MoE Communication | 1549.896 | 68.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **16.4883 ms** × 94 层 = **1549.896 ms** |
| * MoE Compute | 151.398 | 6.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **1.6106 ms** × 94 层 = **151.398 ms** |
| **总计** | **2263.770** | **100%** | |

> 通信合计:1549.90 ms(68.5%)  — 计算合计:713.87 ms(31.5%)  — 通信/计算 = 2.17×

## ISL=64000, `mi355x` (EMPIRICAL), BS=1, TTFT=5642.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 524.554 | 13.2% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **4.4470 ms** × 94 层 = **418.017 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (nvfp4)  → 单次 **0.6000 ms** × 94 层 = **56.402 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (nvfp4)  → 单次 **0.5334 ms** × 94 层 = **50.135 ms** |
| Logits + Other | 0.085 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 524,288,000B  → 单次 **0.0849 ms** × 1 层 = **0.085 ms** |
| * Elementwise / Norm | 62.168 | 1.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 2,097,152,000B  → 单次 **0.3307 ms** × 94 层 = **31.084 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 2,097,152,000B  → 单次 **0.3307 ms** × 94 层 = **31.084 ms** |
| * GEMM | 7.957 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.0846 ms** × 94 层 = **7.957 ms** |
| * MoE Communication | 3147.398 | 79.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=5.375e+11B/s  → 单次 **33.4830 ms** × 94 层 = **3147.398 ms** |
| * MoE Compute | 225.607 | 5.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **2.4001 ms** × 94 层 = **225.607 ms** |
| **总计** | **3967.768** | **100%** | |

> 通信合计:3147.40 ms(79.3%)  — 计算合计:820.37 ms(20.7%)  — 通信/计算 = 3.84×

## ISL=64000, `ppu_m530` (EMPIRICAL), BS=1, TTFT=28542.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5374.858 | 47.1% | `context_attention` (query_mem_op, memory, empirical ÷7.1e-05): mem-op 512B  → 单次 **45.5617 ms** × 94 层 = **4282.801 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (nvfp4)  → 单次 **6.1505 ms** × 94 层 = **578.148 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (nvfp4)  → 单次 **5.4671 ms** × 94 层 = **513.909 ms** |
| Logits + Other | 0.276 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.2761 ms** × 1 层 = **0.276 ms** |
| * Elementwise / Norm | 205.910 | 1.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **1.0953 ms** × 94 层 = **102.955 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **1.0953 ms** × 94 层 = **102.955 ms** |
| * GEMM | 32.054 | 0.3% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.3410 ms** × 94 层 = **32.054 ms** |
| * MoE Communication | 3482.565 | 30.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=400,000,000,000B/s  → 单次 **37.0486 ms** × 94 层 = **3482.565 ms** |
| * MoE Compute | 2312.591 | 20.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **24.6020 ms** × 94 层 = **2312.591 ms** |
| **总计** | **11408.254** | **100%** | |

> 通信合计:3482.57 ms(30.5%)  — 计算合计:7925.69 ms(69.5%)  — 通信/计算 = 0.44×

## ISL=64000, `mi308x` (EMPIRICAL), BS=1, TTFT=38042.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7820.778 | 45.1% | `context_attention` (query_mem_op, memory, empirical ÷3.2e-05): mem-op 512B  → 单次 **55.1000 ms** × 94 层 = **5179.399 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (fp8)  → 单次 **14.8763 ms** × 94 层 = **1398.377 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (fp8)  → 单次 **13.2234 ms** × 94 层 = **1243.002 ms** |
| Logits + Other | 0.127 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 524,288,000B  → 单次 **0.1267 ms** × 1 层 = **0.127 ms** |
| * Elementwise / Norm | 93.551 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **0.4976 ms** × 94 层 = **46.775 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **0.4976 ms** × 94 层 = **46.775 ms** |
| * GEMM | 38.844 | 0.2% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.4132 ms** × 94 层 = **38.844 ms** |
| * MoE Communication | 3775.424 | 21.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=4.480e+11B/s  → 单次 **40.1641 ms** × 94 层 = **3775.424 ms** |
| * MoE Compute | 5593.507 | 32.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **59.5054 ms** × 94 层 = **5593.507 ms** |
| **总计** | **17322.230** | **100%** | |

> 通信合计:3775.42 ms(21.8%)  — 计算合计:13546.81 ms(78.2%)  — 通信/计算 = 0.28×

## ISL=64000, `rtx5090` (EMPIRICAL), BS=1, TTFT=43846.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3148.562 | 9.3% | `context_attention` (query_mem_op, memory, empirical ÷9.5e-05): mem-op 512B  → 单次 **26.6965 ms** × 94 层 = **2509.468 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (nvfp4)  → 单次 **3.5994 ms** × 94 层 = **338.344 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (nvfp4)  → 单次 **3.1995 ms** × 94 层 = **300.750 ms** |
| Logits + Other | 0.367 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.3671 ms** × 1 层 = **0.367 ms** |
| * Elementwise / Norm | 274.359 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **1.4594 ms** × 94 层 = **137.179 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **1.4594 ms** × 94 层 = **137.179 ms** |
| * GEMM | 35.362 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.3762 ms** × 94 层 = **35.362 ms** |
| * MoE Communication | 28993.802 | 85.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=48,000,000,000B/s  → 单次 **308.4447 ms** × 94 层 = **28993.802 ms** |
| * MoE Compute | 1353.375 | 4.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **14.3976 ms** × 94 层 = **1353.375 ms** |
| **总计** | **33805.828** | **100%** | |

> 通信合计:28993.80 ms(85.8%)  — 计算合计:4812.03 ms(14.2%)  — 通信/计算 = 6.03×

## ISL=64000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=41532.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2639.170 | 8.0% | `context_attention` (query_mem_op, memory, empirical ÷0.00011): mem-op 512B  → 单次 **22.3720 ms** × 94 层 = **2102.971 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (nvfp4)  → 单次 **3.0199 ms** × 94 层 = **283.870 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (nvfp4)  → 单次 **2.6844 ms** × 94 层 = **252.329 ms** |
| Logits + Other | 0.413 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.4134 ms** × 1 层 = **0.413 ms** |
| * Elementwise / Norm | 309.162 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **1.6445 ms** × 94 层 = **154.581 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **1.6445 ms** × 94 层 = **154.581 ms** |
| * GEMM | 39.857 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.4240 ms** × 94 层 = **39.857 ms** |
| * MoE Communication | 28993.802 | 87.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=48,000,000,000B/s  → 单次 **308.4447 ms** × 94 层 = **28993.802 ms** |
| * MoE Compute | 1135.482 | 3.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **12.0796 ms** × 94 层 = **1135.482 ms** |
| **总计** | **33117.887** | **100%** | |

> 通信合计:28993.80 ms(87.5%)  — 计算合计:4124.08 ms(12.5%)  — 通信/计算 = 7.03×

## ISL=64000, `ppu_m890l` (EMPIRICAL), BS=1, TTFT=17821.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3445.323 | 50.4% | `context_attention` (query_mem_op, memory, empirical ÷5e-05): mem-op 512B  → 单次 **29.2056 ms** × 94 层 = **2745.323 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×9216×4096 (nvfp4)  → 单次 **3.9424 ms** × 94 层 = **370.588 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×8192 (nvfp4)  → 单次 **3.5044 ms** × 94 层 = **329.412 ms** |
| Logits + Other | 0.196 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1958 ms** × 1 层 = **0.196 ms** |
| * Elementwise / Norm | 145.514 | 2.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **0.7740 ms** × 94 层 = **72.757 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **0.7740 ms** × 94 层 = **72.757 ms** |
| * GEMM | 20.588 | 0.3% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×128×4096 (float16)  → 单次 **0.2190 ms** × 94 层 = **20.588 ms** |
| * MoE Communication | 1743.163 | 25.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=4096, D+C=2,097,152,000+4,194,304,000B, intra on bw=800,000,000,000B/s  → 单次 **18.5443 ms** × 94 层 = **1743.163 ms** |
| * MoE Compute | 1482.352 | 21.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **15.7697 ms** × 94 层 = **1482.352 ms** |
| **总计** | **6837.136** | **100%** | |

> 通信合计:1743.16 ms(25.5%)  — 计算合计:5093.97 ms(74.5%)  — 通信/计算 = 0.34×

## 通信 vs 计算汇总


**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3094.15 | 73.6% | 1108.05 | 26.4% | 2.79× |
| 32000 | 1934.55 | 65.9% | 999.19 | 34.1% | 1.94× |
| 64000 | 1548.02 | 58.9% | 1079.72 | 41.1% | 1.43× |

**`ppu_m530` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1523.86 | 36.2% | 2690.15 | 63.8% | 0.57× |
| 32000 | 871.58 | 29.3% | 2099.31 | 70.7% | 0.42× |
| 64000 | 1741.28 | 24.1% | 5483.40 | 75.9% | 0.32× |

**`rtx4090_48gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3107.96 | 84.4% | 576.07 | 15.6% | 5.40× |
| 32000 | 12426.18 | 82.0% | 2721.53 | 18.0% | 4.57× |
| 64000 | 24850.49 | 79.5% | 6397.30 | 20.5% | 3.88× |

**`l20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3480.69 | 81.6% | 784.65 | 18.4% | 4.44× |
| 32000 | 13917.10 | 78.9% | 3715.64 | 21.1% | 3.75× |
| 64000 | 27832.32 | 76.1% | 8750.89 | 23.9% | 3.18× |

**`ppu_m890p` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1360.79 | 32.2% | 2871.22 | 67.8% | 0.47× |
| 32000 | 436.73 | 25.9% | 1251.30 | 74.1% | 0.35× |
| 64000 | 871.58 | 21.1% | 3262.63 | 78.9% | 0.27× |

**`h20_96gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 581.68 | 14.1% | 3540.53 | 85.9% | 0.16× |
| 32000 | 774.95 | 12.1% | 5653.10 | 87.9% | 0.14× |
| 64000 | 1548.02 | 10.3% | 13437.35 | 89.7% | 0.12× |

**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 581.68 | 14.1% | 3540.53 | 85.9% | 0.16× |
| 32000 | 774.95 | 12.1% | 5653.10 | 87.9% | 0.14× |
| 64000 | 1548.02 | 10.3% | 13437.35 | 89.7% | 0.12× |

**`ascend_950pr` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3170.08 | 73.3% | 1152.49 | 26.7% | 2.75× |
| 32000 | 2818.06 | 67.3% | 1369.42 | 32.7% | 2.06× |
| 64000 | 5634.23 | 61.5% | 3527.31 | 38.5% | 1.60× |

**`h800_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3263.26 | 69.5% | 1429.15 | 30.5% | 2.28× |
| 32000 | 1741.28 | 65.9% | 901.69 | 34.1% | 1.93× |
| 64000 | 3480.69 | 62.1% | 2122.10 | 37.9% | 1.64× |

**`ppu_m890l` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1306.43 | 30.5% | 2972.11 | 69.5% | 0.44× |
| 32000 | 436.73 | 24.4% | 1351.00 | 75.6% | 0.32× |
| 64000 | 871.58 | 19.8% | 3525.53 | 80.2% | 0.25× |

**`mi355x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3931.43 | 82.3% | 842.72 | 17.7% | 4.67× |
| 32000 | 2359.61 | 77.9% | 670.14 | 22.1% | 3.52× |
| 64000 | 1573.70 | 73.3% | 572.10 | 26.7% | 2.75× |

**`rtx_pro_5000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3625.64 | 83.3% | 727.86 | 16.7% | 4.98× |
| 32000 | 7249.39 | 78.7% | 1958.36 | 21.3% | 3.70× |
| 64000 | 14496.90 | 74.1% | 5065.68 | 25.9% | 2.86× |

**`mi308x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 944.80 | 21.5% | 3443.85 | 78.5% | 0.27× |
| 32000 | 944.80 | 18.6% | 4123.61 | 81.4% | 0.23× |
| 64000 | 1887.71 | 16.1% | 9800.98 | 83.9% | 0.19× |

**`h200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2417.72 | 51.0% | 2320.21 | 49.0% | 1.04× |
| 32000 | 1548.02 | 46.7% | 1764.00 | 53.3% | 0.88× |
| 64000 | 1548.02 | 42.6% | 2082.92 | 57.4% | 0.74× |

**`h100_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1741.28 | 50.4% | 1715.77 | 49.6% | 1.01× |
| 32000 | 1548.02 | 46.2% | 1804.19 | 53.8% | 0.86× |
| 64000 | 1548.02 | 42.2% | 2123.11 | 57.8% | 0.73× |

**`rtx_pro_6000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3625.64 | 89.5% | 423.87 | 10.5% | 8.55× |
| 32000 | 7249.39 | 86.6% | 1123.66 | 13.4% | 6.45× |
| 64000 | 14496.90 | 83.4% | 2878.08 | 16.6% | 5.04× |

**`rtx5090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2719.70 | 88.2% | 362.99 | 11.8% | 7.49× |
| 32000 | 7249.39 | 84.8% | 1297.21 | 15.2% | 5.59× |
| 64000 | 14496.90 | 81.2% | 3347.14 | 18.8% | 4.33× |

**`rtx4090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1554.92 | 84.4% | 288.09 | 15.6% | 5.40× |
| 32000 | 12426.18 | 82.0% | 2721.53 | 18.0% | 4.57× |
| 64000 | 24850.49 | 79.5% | 6397.30 | 20.5% | 3.88× |

**`b200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3094.15 | 67.6% | 1481.66 | 32.4% | 2.09× |
| 32000 | 1934.55 | 61.1% | 1232.69 | 38.9% | 1.57× |
| 64000 | 774.95 | 55.0% | 633.27 | 45.0% | 1.22× |

**`gb200` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3094.15 | 69.5% | 1355.78 | 30.5% | 2.28× |
| 32000 | 1934.55 | 63.3% | 1123.35 | 36.7% | 1.72× |
| 64000 | 1548.02 | 57.4% | 1151.01 | 42.6% | 1.34× |

**`gb300` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3094.15 | 75.6% | 999.15 | 24.4% | 3.10× |
| 32000 | 2321.08 | 68.2% | 1080.55 | 31.8% | 2.15× |
| 64000 | 1548.02 | 61.4% | 972.70 | 38.6% | 1.59× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 776.83 | 20.7% | 2978.99 | 79.3% | 0.26× |
| 32000 | 1549.90 | 17.1% | 7511.15 | 82.9% | 0.21× |
| 64000 | 3096.03 | 14.3% | 18573.45 | 85.7% | 0.17× |

**`h20_96gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 776.83 | 20.7% | 2978.99 | 79.3% | 0.26× |
| 32000 | 1549.90 | 17.1% | 7511.15 | 82.9% | 0.21× |
| 64000 | 3096.03 | 14.3% | 18573.45 | 85.7% | 0.17× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3579.20 | 76.7% | 1088.42 | 23.3% | 3.29× |
| 32000 | 2322.96 | 69.6% | 1012.93 | 30.4% | 2.29× |
| 64000 | 1549.90 | 63.0% | 909.20 | 37.0% | 1.70× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3772.47 | 81.4% | 862.62 | 18.6% | 4.37× |
| 32000 | 2322.96 | 73.5% | 837.80 | 26.5% | 2.77× |
| 64000 | 1549.90 | 66.2% | 792.44 | 33.8% | 1.96× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3675.83 | 78.2% | 1022.65 | 21.8% | 3.59× |
| 32000 | 2322.96 | 71.6% | 922.16 | 28.4% | 2.52× |
| 64000 | 1549.90 | 65.3% | 825.32 | 34.7% | 1.88× |

**`h800_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3482.57 | 78.4% | 961.88 | 21.6% | 3.62× |
| 32000 | 3482.57 | 74.5% | 1194.31 | 25.5% | 2.92× |
| 64000 | 6961.37 | 70.5% | 2919.05 | 29.5% | 2.38× |

**`gb300` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3869.10 | 82.9% | 797.81 | 17.1% | 4.85× |
| 32000 | 2322.96 | 75.5% | 755.00 | 24.5% | 3.08× |
| 64000 | 1549.90 | 68.5% | 713.87 | 31.5% | 2.17× |

**`ascend_950pr` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3523.98 | 81.2% | 814.00 | 18.8% | 4.33× |
| 32000 | 5636.11 | 75.0% | 1876.85 | 25.0% | 3.00× |
| 64000 | 11268.46 | 69.0% | 5067.04 | 31.0% | 2.22× |

**`h100_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2902.76 | 61.7% | 1803.63 | 38.3% | 1.61× |
| 32000 | 1549.90 | 56.5% | 1194.87 | 43.5% | 1.30× |
| 64000 | 3096.03 | 51.5% | 2920.44 | 48.5% | 1.06× |

**`rtx4090_48gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3109.84 | 89.5% | 364.48 | 10.5% | 8.53× |
| 32000 | 24852.37 | 87.3% | 3601.52 | 12.7% | 6.90× |
| 64000 | 49700.98 | 85.0% | 8792.71 | 15.0% | 5.65× |

**`rtx_pro_5000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3627.52 | 88.7% | 463.23 | 11.3% | 7.83× |
| 32000 | 14498.78 | 84.4% | 2688.12 | 15.6% | 5.39× |
| 64000 | 28993.80 | 79.9% | 7290.42 | 20.1% | 3.98× |

**`mi355x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4129.78 | 88.0% | 562.40 | 12.0% | 7.34× |
| 32000 | 3147.40 | 83.7% | 611.47 | 16.3% | 5.15× |
| 64000 | 3147.40 | 79.3% | 820.37 | 20.7% | 3.84× |

**`h200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2902.76 | 62.3% | 1756.53 | 37.7% | 1.65× |
| 32000 | 1549.90 | 57.0% | 1169.74 | 43.0% | 1.32× |
| 64000 | 3096.03 | 51.9% | 2870.20 | 48.1% | 1.08× |

**`mi308x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1182.40 | 30.3% | 2716.59 | 69.7% | 0.44× |
| 32000 | 1889.59 | 25.6% | 5479.01 | 74.4% | 0.34× |
| 64000 | 3775.42 | 21.8% | 13546.81 | 78.2% | 0.28× |

**`ppu_m890l` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1743.16 | 40.9% | 2520.44 | 59.1% | 0.69× |
| 32000 | 873.46 | 31.9% | 1861.11 | 68.1% | 0.47× |
| 64000 | 1743.16 | 25.5% | 5093.97 | 74.5% | 0.34× |

**`rtx4090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3109.84 | 89.5% | 364.48 | 10.5% | 8.53× |
| 32000 | 24852.37 | 87.3% | 3601.52 | 12.7% | 6.90× |
| 64000 | 49700.98 | 85.0% | 8792.71 | 15.0% | 5.65× |

**`ppu_m890p` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1743.16 | 42.7% | 2337.35 | 57.3% | 0.75× |
| 32000 | 873.46 | 33.6% | 1723.26 | 66.4% | 0.51× |
| 64000 | 1743.16 | 27.0% | 4712.44 | 73.0% | 0.37× |

**`ppu_m530` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1960.59 | 47.1% | 2200.16 | 52.9% | 0.89× |
| 32000 | 1743.16 | 37.6% | 2892.60 | 62.4% | 0.60× |
| 64000 | 3482.57 | 30.5% | 7925.69 | 69.5% | 0.44× |

**`rtx5090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3627.52 | 92.2% | 308.68 | 7.8% | 11.75× |
| 32000 | 14498.78 | 89.1% | 1779.13 | 10.9% | 8.15× |
| 64000 | 28993.80 | 85.8% | 4812.03 | 14.2% | 6.03× |

**`rtx_pro_6000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3627.52 | 93.1% | 269.86 | 6.9% | 13.44× |
| 32000 | 14498.78 | 90.4% | 1536.79 | 9.6% | 9.43× |
| 64000 | 28993.80 | 87.5% | 4124.08 | 12.5% | 7.03× |

**`l20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3482.57 | 87.5% | 495.57 | 12.5% | 7.03× |
| 32000 | 27834.20 | 85.0% | 4920.29 | 15.0% | 5.66× |
| 64000 | 55664.64 | 82.2% | 12039.16 | 17.8% | 4.62× |

# 系统对比总览

## 硬件规格对比

| 指标 | b300_sxm | ppu_m530 | rtx4090_48gb | l20 | ppu_m890p | h20_96gb | h20 | ascend_950pr | h800_sxm | ppu_m890l | mi355x | rtx_pro_5000 | mi308x | h200_sxm | h100_sxm | rtx_pro_6000 | rtx5090 | rtx4090 | b200_sxm | gb200 | gb300 | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 288 GiB | 64 GiB | 48 GiB | 48 GiB | 144 GiB | 96 GiB | 141 GiB | 128 GiB | 80 GiB | 96 GiB | 288 GiB | 72 GiB | 192 GiB | 141 GiB | 80 GiB | 96 GiB | 32 GiB | 24 GiB | 180 GiB | 185 GiB | 278 GiB | ppu_m530=0.22×, rtx4090_48gb=0.17×, l20=0.17×, ppu_m890p=0.50×, h20_96gb=0.33×, h20=0.49×, ascend_950pr=0.44×, h800_sxm=0.28×, ppu_m890l=0.33×, mi355x=1.00×, rtx_pro_5000=0.25×, mi308x=0.67×, h200_sxm=0.49×, h100_sxm=0.28×, rtx_pro_6000=0.33×, rtx5090=0.11×, rtx4090=0.08×, b200_sxm=0.62×, gb200=0.64×, gb300=0.96× |
| HBM 带宽 | 8.0 TB/s | 2.4 TB/s | 1.0 TB/s | 0.9 TB/s | 3.4 TB/s | 4.1 TB/s | 4.1 TB/s | 1.6 TB/s | 3.4 TB/s | 3.4 TB/s | 8.0 TB/s | 1.3 TB/s | 5.3 TB/s | 4.8 TB/s | 3.4 TB/s | 1.6 TB/s | 1.8 TB/s | 1.0 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | ppu_m530=0.30×, rtx4090_48gb=0.13×, l20=0.11×, ppu_m890p=0.42×, h20_96gb=0.51×, h20=0.51×, ascend_950pr=0.20×, h800_sxm=0.42×, ppu_m890l=0.42×, mi355x=1.00×, rtx_pro_5000=0.17×, mi308x=0.66×, h200_sxm=0.60×, h100_sxm=0.42×, rtx_pro_6000=0.20×, rtx5090=0.23×, rtx4090=0.13×, b200_sxm=1.00×, gb200=1.00×, gb300=1.00× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 246 TFLOPS | 330 TFLOPS | 239 TFLOPS | 415 TFLOPS | 148 TFLOPS | 148 TFLOPS | 425 TFLOPS | 989 TFLOPS | 383 TFLOPS | 2517 TFLOPS | 274 TFLOPS | 203 TFLOPS | 989 TFLOPS | 989 TFLOPS | 468 TFLOPS | 419 TFLOPS | 330 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | ppu_m530=0.11×, rtx4090_48gb=0.15×, l20=0.11×, ppu_m890p=0.18×, h20_96gb=0.07×, h20=0.07×, ascend_950pr=0.19×, h800_sxm=0.44×, ppu_m890l=0.17×, mi355x=1.12×, rtx_pro_5000=0.12×, mi308x=0.09×, h200_sxm=0.44×, h100_sxm=0.44×, rtx_pro_6000=0.21×, rtx5090=0.19×, rtx4090=0.15×, b200_sxm=1.00×, gb200=1.11×, gb300=1.11× |
| FP8 TFLOPS | 4500 TFLOPS | 491 TFLOPS | 661 TFLOPS | 478 TFLOPS | 830 TFLOPS | 296 TFLOPS | 296 TFLOPS | 800 TFLOPS | 1979 TFLOPS | 766 TFLOPS | 5033 TFLOPS | 549 TFLOPS | 406 TFLOPS | 1978 TFLOPS | 1978 TFLOPS | 1000 TFLOPS | 838 TFLOPS | 661 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | ppu_m530=0.11×, rtx4090_48gb=0.15×, l20=0.11×, ppu_m890p=0.18×, h20_96gb=0.07×, h20=0.07×, ascend_950pr=0.18×, h800_sxm=0.44×, ppu_m890l=0.17×, mi355x=1.12×, rtx_pro_5000=0.12×, mi308x=0.09×, h200_sxm=0.44×, h100_sxm=0.44×, rtx_pro_6000=0.22×, rtx5090=0.19×, rtx4090=0.15×, b200_sxm=1.00×, gb200=1.11×, gb300=1.11× |
| FP4 TFLOPS | 13125 TFLOPS | 982 TFLOPS | — | — | 1660 TFLOPS | — | — | 1600 TFLOPS | — | 1532 TFLOPS | 10066 TFLOPS | 1098 TFLOPS | — | — | — | 2000 TFLOPS | 1678 TFLOPS | — | 9000 TFLOPS | 10000 TFLOPS | 15000 TFLOPS | ppu_m530=0.07×, rtx4090_48gb=—, l20=—, ppu_m890p=0.13×, h20_96gb=—, h20=—, ascend_950pr=0.12×, h800_sxm=—, ppu_m890l=0.12×, mi355x=0.77×, rtx_pro_5000=0.08×, mi308x=—, h200_sxm=—, h100_sxm=—, rtx_pro_6000=0.15×, rtx5090=0.13×, rtx4090=—, b200_sxm=0.69×, gb200=0.76×, gb300=1.14× |
| TDP | 1400 W | 450 W | 450 W | 275 W | 1000 W | 500 W | 400 W | 600 W | 700 W | 850 W | 750 W | 250 W | 650 W | 700 W | 700 W | 600 W | 575 W | 450 W | 1000 W | 1200 W | 1400 W | ppu_m530=0.32×, rtx4090_48gb=0.32×, l20=0.20×, ppu_m890p=0.71×, h20_96gb=0.36×, h20=0.29×, ascend_950pr=0.43×, h800_sxm=0.50×, ppu_m890l=0.61×, mi355x=0.54×, rtx_pro_5000=0.18×, mi308x=0.46×, h200_sxm=0.50×, h100_sxm=0.50×, rtx_pro_6000=0.43×, rtx5090=0.41×, rtx4090=0.32×, b200_sxm=0.71×, gb200=0.86×, gb300=1.00× |
| SM 架构版本 | 103 | 0 | 89 | 89 | 0 | 90 | 90 | 0 | 90 | 0 | 0 | 100 | 0 | 90 | 90 | 100 | 100 | 89 | 100 | 100 | 103 | — |
| 每节点 GPU 数 | 8 | 64 | 8 | 8 | 64 | 8 | 8 | 4 | 8 | 64 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 4 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 400 GB/s | 28 GB/s | 25 GB/s | 800 GB/s | 450 GB/s | 450 GB/s | 150 GB/s | 200 GB/s | 800 GB/s | 538 GB/s | 48 GB/s | 448 GB/s | 450 GB/s | 450 GB/s | 48 GB/s | 48 GB/s | 28 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | ppu_m530=0.44×, rtx4090_48gb=0.03×, l20=0.03×, ppu_m890p=0.89×, h20_96gb=0.50×, h20=0.50×, ascend_950pr=0.17×, h800_sxm=0.22×, ppu_m890l=0.89×, mi355x=0.60×, rtx_pro_5000=0.05×, mi308x=0.50×, h200_sxm=0.50×, h100_sxm=0.50×, rtx_pro_6000=0.05×, rtx5090=0.05×, rtx4090=0.03×, b200_sxm=1.00×, gb200=1.00×, gb300=1.00× |
| 节点间单 GPU 带宽 | 100 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 900 GB/s | ppu_m530=4.00×, rtx4090_48gb=0.50×, l20=0.50×, ppu_m890p=8.00×, h20_96gb=0.50×, h20=0.50×, ascend_950pr=0.50×, h800_sxm=0.50×, ppu_m890l=8.00×, mi355x=0.50×, rtx_pro_5000=0.50×, mi308x=0.50×, h200_sxm=0.50×, h100_sxm=0.50×, rtx_pro_6000=0.50×, rtx5090=0.50×, rtx4090=0.50×, b200_sxm=1.00×, gb200=9.00×, gb300=9.00× |
| 互联拓扑 | nvswitch | icn_switch | pcie | pcie | icn_switch | nvswitch | nvswitch | fullmesh | nvswitch | icn_switch | fullmesh | pcie | fullmesh | nvswitch | nvswitch | pcie | pcie | pcie | nvswitch | nvswitch | nvswitch | — |
| PCIe 带宽 | 128 GB/s | 128 GB/s | 32 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | ppu_m530=1.00×, rtx4090_48gb=0.25×, l20=0.25×, ppu_m890p=1.00×, h20_96gb=0.50×, h20=0.50×, ascend_950pr=0.50×, h800_sxm=0.50×, ppu_m890l=1.00×, mi355x=0.50×, rtx_pro_5000=0.50×, mi308x=0.50×, h200_sxm=0.50×, h100_sxm=0.50×, rtx_pro_6000=0.50×, rtx5090=0.50×, rtx4090=0.25×, b200_sxm=1.00×, gb200=0.50×, gb300=0.50× |

## 端到端对比

| 指标 | b300_sxm | ppu_m530 | rtx4090_48gb | l20 | ppu_m890p | h20_96gb | h20 | ascend_950pr | h800_sxm | ppu_m890l | mi355x | rtx_pro_5000 | mi308x | h200_sxm | h100_sxm | rtx_pro_6000 | rtx5090 | rtx4090 | b200_sxm | gb200 | gb300 | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **64** | **14** | **2** | **2** | **25** | **6** | **6** | **9** | **15** | **24** | **40** | **4** | **8** | **25** | **18** | **4** | **3** | **1** | **64** | **64** | **64** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 512 | 896 | 16 | 16 | 1600 | 48 | 48 | 36 | 120 | 1536 | 320 | 32 | 64 | 200 | 144 | 32 | 24 | 8 | 512 | 4096 | 4096 | — |
| TTFT | 4482.572 ms | 4776.096 ms | 3743.686 ms | 4347.832 ms | 4825.779 ms | 4521.811 ms | 4521.811 ms | 4544.345 ms | 4841.835 ms | 4896.194 ms | 4930.823 ms | 4497.135 ms | 4777.082 ms | 4987.084 ms | 3636.449 ms | 4128.364 ms | 3153.261 ms | 1872.837 ms | 4856.180 ms | 4702.259 ms | 4345.633 ms | ppu_m530=1.07×, rtx4090_48gb=0.84×, l20=0.97×, ppu_m890p=1.08×, h20_96gb=1.01×, h20=1.01×, ascend_950pr=1.01×, h800_sxm=1.08×, ppu_m890l=1.09×, mi355x=1.10×, rtx_pro_5000=1.00×, mi308x=1.07×, h200_sxm=1.11×, h100_sxm=0.81×, rtx_pro_6000=0.92×, rtx5090=0.70×, rtx4090=0.42×, b200_sxm=1.08×, gb200=1.05×, gb300=0.97×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | ppu_m530=—, rtx4090_48gb=—, l20=—, ppu_m890p=—, h20_96gb=—, h20=—, ascend_950pr=—, h800_sxm=—, ppu_m890l=—, mi355x=—, rtx_pro_5000=—, mi308x=—, h200_sxm=—, h100_sxm=—, rtx_pro_6000=—, rtx5090=—, rtx4090=—, b200_sxm=—, gb200=—, gb300=—  (越低越好) |
| tokens/s/gpu | 14.278 | 2.931 | 0.534 | 0.460 | 5.181 | 1.327 | 1.327 | 1.980 | 3.098 | 4.902 | 8.112 | 0.889 | 1.675 | 5.013 | 4.950 | 0.969 | 0.951 | 0.534 | 13.179 | 13.610 | 14.727 | ppu_m530=0.21×, rtx4090_48gb=0.04×, l20=0.03×, ppu_m890p=0.36×, h20_96gb=0.09×, h20=0.09×, ascend_950pr=0.14×, h800_sxm=0.22×, ppu_m890l=0.34×, mi355x=0.57×, rtx_pro_5000=0.06×, mi308x=0.12×, h200_sxm=0.35×, h100_sxm=0.35×, rtx_pro_6000=0.07×, rtx5090=0.07×, rtx4090=0.04×, b200_sxm=0.92×, gb200=0.95×, gb300=1.03×  (越高越好) |
| Σ sol_math(SDK 口径) | 3990.601 ms | 4070.070 ms | 3631.061 ms | 4204.053 ms | 4050.575 ms | 4086.107 ms | 4086.107 ms | 4174.191 ms | 4573.660 ms | 4104.372 ms | 4641.150 ms | 4276.290 ms | 4351.397 ms | 4602.816 ms | 3314.554 ms | 3983.055 ms | 3039.033 ms | 1816.470 ms | 4364.209 ms | 4237.203 ms | 3880.578 ms | ppu_m530=1.02×, rtx4090_48gb=0.91×, l20=1.05×, ppu_m890p=1.02×, h20_96gb=1.02×, h20=1.02×, ascend_950pr=1.05×, h800_sxm=1.15×, ppu_m890l=1.03×, mi355x=1.16×, rtx_pro_5000=1.07×, mi308x=1.09×, h200_sxm=1.15×, h100_sxm=0.83×, rtx_pro_6000=1.00×, rtx5090=0.76×, rtx4090=0.46×, b200_sxm=1.09×, gb200=1.06×, gb300=0.97×  (越低越好) |
| Σ sol_mem(SDK 口径) | 462.191 ms | 337.650 ms | 190.703 ms | 222.487 ms | 424.254 ms | 123.490 ms | 123.490 ms | 345.613 ms | 362.086 ms | 407.353 ms | 289.799 ms | 185.783 ms | 125.160 ms | 416.289 ms | 432.402 ms | 156.351 ms | 106.794 ms | 112.806 ms | 462.191 ms | 460.444 ms | 460.444 ms | ppu_m530=0.73×, rtx4090_48gb=0.41×, l20=0.48×, ppu_m890p=0.92×, h20_96gb=0.27×, h20=0.27×, ascend_950pr=0.75×, h800_sxm=0.78×, ppu_m890l=0.88×, mi355x=0.63×, rtx_pro_5000=0.40×, mi308x=0.27×, h200_sxm=0.90×, h100_sxm=0.94×, rtx_pro_6000=0.34×, rtx5090=0.23×, rtx4090=0.24×, b200_sxm=1.00×, gb200=1.00×, gb300=1.00×  (越低越好) |
| MFU | 94.96 % | 96.58 % | 98.56 % | 98.56 % | 95.71 % | 99.12 % | 99.12 % | 96.57 % | 97.47 % | 95.93 % | 97.21 % | 98.23 % | 99.15 % | 97.15 % | 95.88 % | 98.36 % | 98.58 % | 98.56 % | 95.38 % | 95.22 % | 94.80 % | ppu_m530=1.02×, rtx4090_48gb=1.04×, l20=1.04×, ppu_m890p=1.01×, h20_96gb=1.04×, h20=1.04×, ascend_950pr=1.02×, h800_sxm=1.03×, ppu_m890l=1.01×, mi355x=1.02×, rtx_pro_5000=1.03×, mi308x=1.04×, h200_sxm=1.02×, h100_sxm=1.01×, rtx_pro_6000=1.04×, rtx5090=1.04×, rtx4090=1.04×, b200_sxm=1.00×, gb200=1.00×, gb300=1.00×  (越高越好) |
| MBU | 11.00 % | 8.01 % | 5.18 % | 5.22 % | 10.02 % | 3.00 % | 3.00 % | 8.00 % | 7.72 % | 9.52 % | 6.07 % | 4.27 % | 2.85 % | 8.79 % | 12.51 % | 3.86 % | 3.46 % | 6.12 % | 10.10 % | 10.35 % | 11.25 % | ppu_m530=0.73×, rtx4090_48gb=0.47×, l20=0.47×, ppu_m890p=0.91×, h20_96gb=0.27×, h20=0.27×, ascend_950pr=0.73×, h800_sxm=0.70×, ppu_m890l=0.87×, mi355x=0.55×, rtx_pro_5000=0.39×, mi308x=0.26×, h200_sxm=0.80×, h100_sxm=1.14×, rtx_pro_6000=0.35×, rtx5090=0.31×, rtx4090=0.56×, b200_sxm=0.92×, gb200=0.94×, gb300=1.02×  (越高越好) |
| 显存合计 / 容量 | 172.6 / 288 GiB (✅) | 43.4 / 64 GiB (✅) | 42.8 / 48 GiB (✅) | 42.8 / 48 GiB (✅) | 68.9 / 144 GiB (✅) | 52.1 / 96 GiB (✅) | 52.1 / 141 GiB (✅) | 59.6 / 128 GiB (✅) | 73.0 / 80 GiB (✅) | 66.6 / 96 GiB (✅) | 116.8 / 288 GiB (✅) | 33.1 / 72 GiB (✅) | 56.7 / 192 GiB (✅) | 96.2 / 141 GiB (✅) | 80.0 / 80 GiB (✅) | 33.1 / 96 GiB (✅) | 30.8 / 32 GiB (✅) | 40.5 / 24 GiB (❌ OOM) | 172.6 / 180 GiB (✅) | 159.6 / 185 GiB (✅) | 159.6 / 278 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | b300_sxm | ppu_m530 | rtx4090_48gb | l20 | ppu_m890p | h20_96gb | h20 | ascend_950pr | h800_sxm | ppu_m890l | mi355x | rtx_pro_5000 | mi308x | h200_sxm | h100_sxm | rtx_pro_6000 | rtx5090 | rtx4090 | b200_sxm | gb200 | gb300 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=64  TPOT=4482.57ms  tok/s/gpu=456880.0 | — | — | max_bs=14  TPOT=4776.10ms  tok/s/gpu=750404.0 | max_bs=2  TPOT=3743.69ms  tok/s/gpu=17096.0 | — | max_bs=2  TPOT=4347.83ms  tok/s/gpu=14720.0 | max_bs=25  TPOT=4825.78ms  tok/s/gpu=1326212.0 | max_bs=6  TPOT=4521.81ms  tok/s/gpu=42460.0 | max_bs=6  TPOT=4521.81ms  tok/s/gpu=42460.0 | max_bs=9  TPOT=4544.35ms  tok/s/gpu=31688.0 | max_bs=15  TPOT=4841.84ms  tok/s/gpu=99136.0 | max_bs=24  TPOT=4896.19ms  tok/s/gpu=1254852.0 | max_bs=40  TPOT=4930.82ms  tok/s/gpu=259592.0 | — | max_bs=4  TPOT=4497.14ms  tok/s/gpu=28464.0 | max_bs=8  TPOT=4777.08ms  tok/s/gpu=53588.0 | max_bs=25  TPOT=4987.08ms  tok/s/gpu=160416.0 | max_bs=18  TPOT=3636.45ms  tok/s/gpu=158396.0 | max_bs=4  TPOT=4128.36ms  tok/s/gpu=31004.0 | max_bs=3  TPOT=3153.26ms  tok/s/gpu=30444.0 | — | max_bs=64  TPOT=4856.18ms  tok/s/gpu=421732.0 | max_bs=64  TPOT=4702.26ms  tok/s/gpu=3484284.0 | max_bs=64  TPOT=4345.63ms  tok/s/gpu=3770220.0 |

## 大类耗时对比

| 算子大类 | b300_sxm | ppu_m530 | rtx4090_48gb | l20 | ppu_m890p | h20_96gb | h20 | ascend_950pr | h800_sxm | ppu_m890l | mi355x | rtx_pro_5000 | mi308x | h200_sxm | h100_sxm | rtx_pro_6000 | rtx5090 | rtx4090 | b200_sxm | gb200 | gb300 | 差值(vs b300_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3094.151 ms | 1523.857 ms | 3107.956 ms | 3480.685 ms | 1360.788 ms | 581.681 ms | 581.681 ms | 3170.077 ms | 3263.260 ms | 1306.432 ms | 3931.427 ms | 3625.635 ms | 944.796 ms | 2417.717 ms | 1741.283 ms | 3625.635 ms | 2719.696 ms | 1554.918 ms | 3094.151 ms | 3094.151 ms | 3094.151 ms | -1570.294 ms | 0.49× |
| MoE 计算 | 553.683 ms | 1618.813 ms | 343.565 ms | 475.097 ms | 1710.063 ms | 2301.653 ms | 2301.653 ms | 638.709 ms | 860.648 ms | 1778.823 ms | 451.215 ms | 413.655 ms | 2237.403 ms | 1435.139 ms | 1033.300 ms | 227.096 ms | 203.006 ms | 171.782 ms | 807.454 ms | 726.708 ms | 484.472 ms | +1065.131 ms | 2.92× |
| GEMM | 286.885 ms | 786.877 ms | 168.639 ms | 231.818 ms | 831.281 ms | 1102.875 ms | 1102.875 ms | 319.542 ms | 420.670 ms | 864.706 ms | 228.968 ms | 204.864 ms | 1072.089 ms | 694.269 ms | 505.044 ms | 115.258 ms | 101.213 ms | 84.369 ms | 406.722 ms | 368.592 ms | 254.202 ms | +499.992 ms | 2.74× |
| Elementwise / Norm | 197.394 ms | 143.933 ms | 48.957 ms | 57.116 ms | 181.429 ms | 36.109 ms | 36.109 ms | 138.793 ms | 110.482 ms | 174.172 ms | 123.372 ms | 73.435 ms | 37.244 ms | 128.512 ms | 132.578 ms | 61.802 ms | 41.124 ms | 24.478 ms | 197.394 ms | 197.394 ms | 197.394 ms | -53.461 ms | 0.73× |
| Attention | 70.092 ms | 140.522 ms | 14.912 ms | 20.621 ms | 148.443 ms | 99.898 ms | 99.898 ms | 55.444 ms | 37.355 ms | 154.412 ms | 39.168 ms | 35.908 ms | 97.110 ms | 62.289 ms | 44.848 ms | 19.714 ms | 17.643 ms | 7.456 ms | 70.092 ms | 63.082 ms | 63.082 ms | +70.431 ms | 2.00× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`ppu_m530` 单卡吞吐(tokens/s/gpu)= **2.9**,`b300_sxm` = **14.3**,后者高 **4.87×**。问:为什么 `ppu_m530` 吞吐更低?

### 第一步:`ppu_m530` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `ppu_m530` 的 TTFT?

| 算子大类 | `ppu_m530` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| MoE 计算 | 1618.813  (38.4%) | 553.683  (13.2%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1523.857  (36.2%) | 3094.151  (73.6%) |
| GEMM | 786.877  (18.7%) | 286.885  (6.8%) |
| Elementwise / Norm | 143.933  (3.4%) | 197.394  (4.7%) |
| Attention | 140.522  (3.3%) | 70.092  (1.7%) |

### 第三步:根因 —— 哪个硬件轴让 `ppu_m530` 受限?

- **MoE 计算**(`ppu_m530` 耗 **1618.81 ms**,占 38%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `ppu_m530` 此轴 = 4.500e+15,`b300_sxm` = 4.910e+14(差 **0.11×**)。  若 `ppu_m530` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 14836.38 ms(省 -13217.56 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`ppu_m530` 耗 **1523.86 ms**,占 36%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `ppu_m530` 此轴 = 4.500e+15,`b300_sxm` = 4.910e+14(差 **0.11×**)。  若 `ppu_m530` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 13966.10 ms(省 -12442.25 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`ppu_m530` 耗 **786.88 ms**,占 19%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `ppu_m530` 此轴 = 4.500e+15,`b300_sxm` = 4.910e+14(差 **0.11×**)。  若 `ppu_m530` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 7211.71 ms(省 -6424.83 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4482.572 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **456880.0** |
| prefill tokens/s(单 prefill worker) | 456880.0 |
| seq/s(请求速率) | 114.220 |
| seq/s/gpu | 14.2780 |
| tokens/s/gpu(SDK 口径,仅首 token) | 14.278 |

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
| TTFT(单请求 prefill) | 4482.572 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 14.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3990.601 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 462.191 ms |
| MFU(Σ sol_math / 每步实测) | 94.96% |
| MBU(Σ sol_mem / 每步实测)  | 11.00% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3094.151 | 73.6% | 1 |
| MoE 计算 | 553.683 | 13.2% | 1 |
| GEMM | 286.885 | 6.8% | 3 |
| Elementwise / Norm | 197.394 | 4.7% | 3 |
| Attention | 70.092 | 1.7% | 5 |
| **合计** | **4202.205** | 100.0% | 13 |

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

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**14**

### 在 max_bs=14 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4776.096 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **750404.0** |
| prefill tokens/s(单 prefill worker) | 750404.0 |
| seq/s(请求速率) | 187.601 |
| seq/s/gpu | 2.9310 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.931 |

### 在 max_bs=14 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 5.02 |
| 激活 activations | 27.51 |
| NCCL / 其他       | 4.20 |
| **合计**          | **43.36** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=14 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=14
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
| TTFT(单请求 prefill) | 4776.096 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4070.070 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 337.650 ms |
| MFU(Σ sol_math / 每步实测) | 96.58% |
| MBU(Σ sol_mem / 每步实测)  | 8.01% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 5.02 |
| 激活 activations  | 27.51 |
| NCCL / 其他        | 4.20 |
| **合计**           | **43.36** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1618.813 | 38.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1523.857 | 36.2% | 1 |
| GEMM | 786.877 | 18.7% | 3 |
| Elementwise / Norm | 143.933 | 3.4% | 3 |
| Attention | 140.522 | 3.3% | 5 |
| **合计** | **4214.004** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `tc_flops_fp8` | `491,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |
| `interconnect_topology` | `icn_switch` |
| `alltoall_bw_intra_Bps` | `400,000,000,000` |
| `inter_bw_Bps` | `400000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3743.686 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **17096.0** |
| prefill tokens/s(单 prefill worker) | 17096.0 |
| seq/s(请求速率) | 4.274 |
| seq/s/gpu | 0.5340 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.534 |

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
| TTFT(单请求 prefill) | 3743.686 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3631.061 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 190.703 ms |
| MFU(Σ sol_math / 每步实测) | 98.56% |
| MBU(Σ sol_mem / 每步实测)  | 5.18% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3107.956 | 84.4% | 1 |
| MoE 计算 | 343.565 | 9.3% | 1 |
| GEMM | 168.639 | 4.6% | 3 |
| Elementwise / Norm | 48.957 | 1.3% | 3 |
| Attention | 14.912 | 0.4% | 5 |
| **合计** | **3684.029** | 100.0% | 13 |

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


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4347.832 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **14720.0** |
| prefill tokens/s(单 prefill worker) | 14720.0 |
| seq/s(请求速率) | 3.680 |
| seq/s/gpu | 0.4600 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.460 |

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
| TTFT(单请求 prefill) | 4347.832 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4204.053 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 222.487 ms |
| MFU(Σ sol_math / 每步实测) | 98.56% |
| MBU(Σ sol_mem / 每步实测)  | 5.22% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3480.685 | 81.6% | 1 |
| MoE 计算 | 475.097 | 11.1% | 1 |
| GEMM | 231.818 | 5.4% | 3 |
| Elementwise / Norm | 57.116 | 1.3% | 3 |
| Attention | 20.621 | 0.5% | 5 |
| **合计** | **4265.338** | 100.0% | 13 |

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


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**25**

### 在 max_bs=25 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4825.779 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1326212.0** |
| prefill tokens/s(单 prefill worker) | 1326212.0 |
| seq/s(请求速率) | 331.553 |
| seq/s/gpu | 5.1810 |
| tokens/s/gpu(SDK 口径,仅首 token) | 5.181 |

### 在 max_bs=25 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 8.97 |
| 激活 activations | 49.13 |
| NCCL / 其他       | 4.20 |
| **合计**          | **68.92** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=25 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=25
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
| TTFT(单请求 prefill) | 4825.779 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 5.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4050.575 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 424.254 ms |
| MFU(Σ sol_math / 每步实测) | 95.71% |
| MBU(Σ sol_mem / 每步实测)  | 10.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 8.97 |
| 激活 activations  | 49.13 |
| NCCL / 其他        | 4.20 |
| **合计**           | **68.92** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1710.063 | 40.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1360.788 | 32.2% | 1 |
| GEMM | 831.281 | 19.6% | 3 |
| Elementwise / Norm | 181.429 | 4.3% | 3 |
| Attention | 148.443 | 3.5% | 5 |
| **合计** | **4232.004** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `tc_flops_fp8` | `830,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |
| `interconnect_topology` | `icn_switch` |
| `alltoall_bw_intra_Bps` | `800,000,000,000` |
| `inter_bw_Bps` | `800000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4521.811 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **42460.0** |
| prefill tokens/s(单 prefill worker) | 42460.0 |
| seq/s(请求速率) | 10.615 |
| seq/s/gpu | 1.3270 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.327 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 2.15 |
| 激活 activations | 11.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **52.07** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=6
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
| TTFT(单请求 prefill) | 4521.811 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4086.107 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 123.490 ms |
| MFU(Σ sol_math / 每步实测) | 99.12% |
| MBU(Σ sol_mem / 每步实测)  | 3.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 2.15 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **52.07** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2301.653 | 55.8% | 1 |
| GEMM | 1102.875 | 26.8% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 581.681 | 14.1% | 1 |
| Attention | 99.898 | 2.4% | 5 |
| Elementwise / Norm | 36.109 | 0.9% | 3 |
| **合计** | **4122.216** | 100.0% | 13 |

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

## TTFT SLO 扫描:`h20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4521.811 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **42460.0** |
| prefill tokens/s(单 prefill worker) | 42460.0 |
| seq/s(请求速率) | 10.615 |
| seq/s/gpu | 1.3270 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.327 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 2.15 |
| 激活 activations | 11.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **52.07** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=6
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
| TTFT(单请求 prefill) | 4521.811 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4086.107 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 123.490 ms |
| MFU(Σ sol_math / 每步实测) | 99.12% |
| MBU(Σ sol_mem / 每步实测)  | 3.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 2.15 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **52.07** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2301.653 | 55.8% | 1 |
| GEMM | 1102.875 | 26.8% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 581.681 | 14.1% | 1 |
| Attention | 99.898 | 2.4% | 5 |
| Elementwise / Norm | 36.109 | 0.9% | 3 |
| **合计** | **4122.216** | 100.0% | 13 |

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


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4544.345 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **31688.0** |
| prefill tokens/s(单 prefill worker) | 31688.0 |
| seq/s(请求速率) | 7.922 |
| seq/s/gpu | 1.9800 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.980 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.50 |
| KV cache         | 3.23 |
| 激活 activations | 17.69 |
| NCCL / 其他       | 4.20 |
| **合计**          | **59.62** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=1, BS=9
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
| TTFT(单请求 prefill) | 4544.345 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4174.191 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 345.613 ms |
| MFU(Σ sol_math / 每步实测) | 96.57% |
| MBU(Σ sol_mem / 每步实测)  | 8.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.50 |
| KV cache          | 3.23 |
| 激活 activations  | 17.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.62** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3170.077 | 73.3% | 1 |
| MoE 计算 | 638.709 | 14.8% | 1 |
| GEMM | 319.542 | 7.4% | 3 |
| Elementwise / Norm | 138.793 | 3.2% | 3 |
| Attention | 55.444 | 1.3% | 5 |
| **合计** | **4322.564** | 100.0% | 13 |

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


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**15**

### 在 max_bs=15 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4841.835 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **99136.0** |
| prefill tokens/s(单 prefill worker) | 99136.0 |
| seq/s(请求速率) | 24.784 |
| seq/s/gpu | 3.0980 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.098 |

### 在 max_bs=15 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 5.38 |
| 激活 activations | 29.48 |
| NCCL / 其他       | 4.20 |
| **合计**          | **72.99** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=15 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=15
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
| TTFT(单请求 prefill) | 4841.835 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4573.660 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 362.086 ms |
| MFU(Σ sol_math / 每步实测) | 97.47% |
| MBU(Σ sol_mem / 每步实测)  | 7.72% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.38 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **72.99** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3263.260 | 69.5% | 1 |
| MoE 计算 | 860.648 | 18.3% | 1 |
| GEMM | 420.670 | 9.0% | 3 |
| Elementwise / Norm | 110.482 | 2.4% | 3 |
| Attention | 37.355 | 0.8% | 5 |
| **合计** | **4692.414** | 100.0% | 13 |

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


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**24**

### 在 max_bs=24 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4896.194 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1254852.0** |
| prefill tokens/s(单 prefill worker) | 1254852.0 |
| seq/s(请求速率) | 313.713 |
| seq/s/gpu | 4.9020 |
| tokens/s/gpu(SDK 口径,仅首 token) | 4.902 |

### 在 max_bs=24 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 8.61 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **66.60** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=24 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=24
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
| TTFT(单请求 prefill) | 4896.194 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 4.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4104.372 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 407.353 ms |
| MFU(Σ sol_math / 每步实测) | 95.93% |
| MBU(Σ sol_mem / 每步实测)  | 9.52% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 8.61 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **66.60** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1778.823 | 41.6% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1306.432 | 30.5% | 1 |
| GEMM | 864.706 | 20.2% | 3 |
| Elementwise / Norm | 174.172 | 4.1% | 3 |
| Attention | 154.412 | 3.6% | 5 |
| **合计** | **4278.544** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `tc_flops_fp8` | `766,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |
| `interconnect_topology` | `icn_switch` |
| `alltoall_bw_intra_Bps` | `800,000,000,000` |
| `inter_bw_Bps` | `800000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**40**

### 在 max_bs=40 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4930.823 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **259592.0** |
| prefill tokens/s(单 prefill worker) | 259592.0 |
| seq/s(请求速率) | 64.898 |
| seq/s/gpu | 8.1120 |
| tokens/s/gpu(SDK 口径,仅首 token) | 8.112 |

### 在 max_bs=40 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 14.35 |
| 激活 activations | 78.61 |
| NCCL / 其他       | 4.20 |
| **合计**          | **116.79** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=40 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=40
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
| TTFT(单请求 prefill) | 4930.823 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 8.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4641.150 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 289.799 ms |
| MFU(Σ sol_math / 每步实测) | 97.21% |
| MBU(Σ sol_mem / 每步实测)  | 6.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 14.35 |
| 激活 activations  | 78.61 |
| NCCL / 其他        | 4.20 |
| **合计**           | **116.79** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3931.427 | 82.3% | 1 |
| MoE 计算 | 451.215 | 9.5% | 1 |
| GEMM | 228.968 | 4.8% | 3 |
| Elementwise / Norm | 123.372 | 2.6% | 3 |
| Attention | 39.168 | 0.8% | 5 |
| **合计** | **4774.150** | 100.0% | 13 |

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


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4497.135 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **28464.0** |
| prefill tokens/s(单 prefill worker) | 28464.0 |
| seq/s(请求速率) | 7.116 |
| seq/s/gpu | 0.8890 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.889 |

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
| TTFT(单请求 prefill) | 4497.135 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4276.290 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 185.783 ms |
| MFU(Σ sol_math / 每步实测) | 98.23% |
| MBU(Σ sol_mem / 每步实测)  | 4.27% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3625.635 | 83.3% | 1 |
| MoE 计算 | 413.655 | 9.5% | 1 |
| GEMM | 204.864 | 4.7% | 3 |
| Elementwise / Norm | 73.435 | 1.7% | 3 |
| Attention | 35.908 | 0.8% | 5 |
| **合计** | **4353.497** | 100.0% | 13 |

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

- **最大 prefill batch size**:**8**

### 在 max_bs=8 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4777.082 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **53588.0** |
| prefill tokens/s(单 prefill worker) | 53588.0 |
| seq/s(请求速率) | 13.397 |
| seq/s/gpu | 1.6750 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.675 |

### 在 max_bs=8 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 2.87 |
| 激活 activations | 15.72 |
| NCCL / 其他       | 4.20 |
| **合计**          | **56.72** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=8 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=8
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
| TTFT(单请求 prefill) | 4777.082 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4351.397 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 125.160 ms |
| MFU(Σ sol_math / 每步实测) | 99.15% |
| MBU(Σ sol_mem / 每步实测)  | 2.85% |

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
| MoE 计算 | 2237.403 | 51.0% | 1 |
| GEMM | 1072.089 | 24.4% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 944.796 | 21.5% | 1 |
| Attention | 97.110 | 2.2% | 5 |
| Elementwise / Norm | 37.244 | 0.8% | 3 |
| **合计** | **4388.642** | 100.0% | 13 |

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


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**25**

### 在 max_bs=25 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4987.084 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **160416.0** |
| prefill tokens/s(单 prefill worker) | 160416.0 |
| seq/s(请求速率) | 40.104 |
| seq/s/gpu | 5.0130 |
| tokens/s/gpu(SDK 口径,仅首 token) | 5.013 |

### 在 max_bs=25 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 8.97 |
| 激活 activations | 49.13 |
| NCCL / 其他       | 4.20 |
| **合计**          | **96.23** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=25 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=25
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
| TTFT(单请求 prefill) | 4987.084 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 5.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4602.816 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 416.289 ms |
| MFU(Σ sol_math / 每步实测) | 97.15% |
| MBU(Σ sol_mem / 每步实测)  | 8.79% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 8.97 |
| 激活 activations  | 49.13 |
| NCCL / 其他        | 4.20 |
| **合计**           | **96.23** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2417.717 | 51.0% | 1 |
| MoE 计算 | 1435.139 | 30.3% | 1 |
| GEMM | 694.269 | 14.7% | 3 |
| Elementwise / Norm | 128.512 | 2.7% | 3 |
| Attention | 62.289 | 1.3% | 5 |
| **合计** | **4737.926** | 100.0% | 13 |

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


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**18**

### 在 max_bs=18 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3636.449 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **158396.0** |
| prefill tokens/s(单 prefill worker) | 158396.0 |
| seq/s(请求速率) | 39.599 |
| seq/s/gpu | 4.9500 |
| tokens/s/gpu(SDK 口径,仅首 token) | 4.950 |

### 在 max_bs=18 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 6.46 |
| 激活 activations | 35.38 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.96** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=18 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=18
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
| TTFT(单请求 prefill) | 3636.449 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 5.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3314.554 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 432.402 ms |
| MFU(Σ sol_math / 每步实测) | 95.88% |
| MBU(Σ sol_mem / 每步实测)  | 12.51% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 6.46 |
| 激活 activations  | 35.38 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.96** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1741.283 | 50.4% | 1 |
| MoE 计算 | 1033.300 | 29.9% | 1 |
| GEMM | 505.044 | 14.6% | 3 |
| Elementwise / Norm | 132.578 | 3.8% | 3 |
| Attention | 44.848 | 1.3% | 5 |
| **合计** | **3457.053** | 100.0% | 13 |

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


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4128.364 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **31004.0** |
| prefill tokens/s(单 prefill worker) | 31004.0 |
| seq/s(请求速率) | 7.751 |
| seq/s/gpu | 0.9690 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.969 |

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
| TTFT(单请求 prefill) | 4128.364 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3983.055 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 156.351 ms |
| MFU(Σ sol_math / 每步实测) | 98.36% |
| MBU(Σ sol_mem / 每步实测)  | 3.86% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3625.635 | 89.5% | 1 |
| MoE 计算 | 227.096 | 5.6% | 1 |
| GEMM | 115.258 | 2.8% | 3 |
| Elementwise / Norm | 61.802 | 1.5% | 3 |
| Attention | 19.714 | 0.5% | 5 |
| **合计** | **4049.505** | 100.0% | 13 |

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

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3153.261 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **30444.0** |
| prefill tokens/s(单 prefill worker) | 30444.0 |
| seq/s(请求速率) | 7.611 |
| seq/s/gpu | 0.9510 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.951 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 1.08 |
| 激活 activations | 5.90 |
| NCCL / 其他       | 4.20 |
| **合计**          | **30.81** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 3153.261 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3039.033 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 106.794 ms |
| MFU(Σ sol_math / 每步实测) | 98.58% |
| MBU(Σ sol_mem / 每步实测)  | 3.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 1.08 |
| 激活 activations  | 5.90 |
| NCCL / 其他        | 4.20 |
| **合计**           | **30.81** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2719.696 | 88.2% | 1 |
| MoE 计算 | 203.006 | 6.6% | 1 |
| GEMM | 101.213 | 3.3% | 3 |
| Elementwise / Norm | 41.124 | 1.3% | 3 |
| Attention | 17.643 | 0.6% | 5 |
| **合计** | **3082.683** | 100.0% | 13 |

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

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 1872.837 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1816.470 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 112.806 ms |
| MFU(Σ sol_math / 每步实测) | 98.56% |
| MBU(Σ sol_mem / 每步实测)  | 6.12% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1554.918 | 84.4% | 1 |
| MoE 计算 | 171.782 | 9.3% | 1 |
| GEMM | 84.369 | 4.6% | 3 |
| Elementwise / Norm | 24.478 | 1.3% | 3 |
| Attention | 7.456 | 0.4% | 5 |
| **合计** | **1843.004** | 100.0% | 13 |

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


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4856.180 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **421732.0** |
| prefill tokens/s(单 prefill worker) | 421732.0 |
| seq/s(请求速率) | 105.433 |
| seq/s/gpu | 13.1790 |
| tokens/s/gpu(SDK 口径,仅首 token) | 13.179 |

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
| TTFT(单请求 prefill) | 4856.180 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 13.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4364.209 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 462.191 ms |
| MFU(Σ sol_math / 每步实测) | 95.38% |
| MBU(Σ sol_mem / 每步实测)  | 10.10% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3094.151 | 67.6% | 1 |
| MoE 计算 | 807.454 | 17.6% | 1 |
| GEMM | 406.722 | 8.9% | 3 |
| Elementwise / Norm | 197.394 | 4.3% | 3 |
| Attention | 70.092 | 1.5% | 5 |
| **合计** | **4575.813** | 100.0% | 13 |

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


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4702.259 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **3484284.0** |
| prefill tokens/s(单 prefill worker) | 3484284.0 |
| seq/s(请求速率) | 871.071 |
| seq/s/gpu | 13.6100 |
| tokens/s/gpu(SDK 口径,仅首 token) | 13.610 |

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
| TTFT(单请求 prefill) | 4702.259 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 13.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4237.203 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 460.444 ms |
| MFU(Σ sol_math / 每步实测) | 95.22% |
| MBU(Σ sol_mem / 每步实测)  | 10.35% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3094.151 | 69.5% | 1 |
| MoE 计算 | 726.708 | 16.3% | 1 |
| GEMM | 368.592 | 8.3% | 3 |
| Elementwise / Norm | 197.394 | 4.4% | 3 |
| Attention | 63.082 | 1.4% | 5 |
| **合计** | **4449.928** | 100.0% | 13 |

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


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4345.633 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **3770220.0** |
| prefill tokens/s(单 prefill worker) | 3770220.0 |
| seq/s(请求速率) | 942.555 |
| seq/s/gpu | 14.7270 |
| tokens/s/gpu(SDK 口径,仅首 token) | 14.727 |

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
| TTFT(单请求 prefill) | 4345.633 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 14.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3880.578 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 460.444 ms |
| MFU(Σ sol_math / 每步实测) | 94.80% |
| MBU(Σ sol_mem / 每步实测)  | 11.25% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3094.151 | 75.6% | 1 |
| MoE 计算 | 484.472 | 11.8% | 1 |
| GEMM | 254.202 | 6.2% | 3 |
| Elementwise / Norm | 197.394 | 4.8% | 3 |
| Attention | 63.082 | 1.5% | 5 |
| **合计** | **4093.303** | 100.0% | 13 |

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

| 指标 | h20_96gb | b300_sxm | gb200 | b200_sxm | h800_sxm | gb300 | ascend_950pr | h20 | h100_sxm | mi308x | ppu_m890p | rtx5090 | l20 | mi355x | h200_sxm | rtx4090 | ppu_m890l | rtx_pro_5000 | rtx_pro_6000 | ppu_m530 | rtx4090_48gb | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 96 GiB | 288 GiB | 185 GiB | 180 GiB | 80 GiB | 278 GiB | 128 GiB | 141 GiB | 80 GiB | 192 GiB | 144 GiB | 32 GiB | 48 GiB | 288 GiB | 141 GiB | 24 GiB | 96 GiB | 72 GiB | 96 GiB | 64 GiB | 48 GiB | b300_sxm=3.00×, gb200=1.93×, b200_sxm=1.88×, h800_sxm=0.83×, gb300=2.89×, ascend_950pr=1.33×, h20=1.47×, h100_sxm=0.83×, mi308x=2.00×, ppu_m890p=1.50×, rtx5090=0.33×, l20=0.50×, mi355x=3.00×, h200_sxm=1.47×, rtx4090=0.25×, ppu_m890l=1.00×, rtx_pro_5000=0.75×, rtx_pro_6000=1.00×, ppu_m530=0.67×, rtx4090_48gb=0.50× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 1.6 TB/s | 4.1 TB/s | 3.4 TB/s | 5.3 TB/s | 3.4 TB/s | 1.8 TB/s | 0.9 TB/s | 8.0 TB/s | 4.8 TB/s | 1.0 TB/s | 3.4 TB/s | 1.3 TB/s | 1.6 TB/s | 2.4 TB/s | 1.0 TB/s | b300_sxm=1.95×, gb200=1.95×, b200_sxm=1.95×, h800_sxm=0.82×, gb300=1.95×, ascend_950pr=0.39×, h20=1.00×, h100_sxm=0.82×, mi308x=1.29×, ppu_m890p=0.83×, rtx5090=0.44×, l20=0.21×, mi355x=1.95×, h200_sxm=1.17×, rtx4090=0.25×, ppu_m890l=0.83×, rtx_pro_5000=0.33×, rtx_pro_6000=0.39×, ppu_m530=0.59×, rtx4090_48gb=0.25× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 425 TFLOPS | 148 TFLOPS | 989 TFLOPS | 203 TFLOPS | 415 TFLOPS | 419 TFLOPS | 239 TFLOPS | 2517 TFLOPS | 989 TFLOPS | 330 TFLOPS | 383 TFLOPS | 274 TFLOPS | 468 TFLOPS | 246 TFLOPS | 330 TFLOPS | b300_sxm=15.20×, gb200=16.89×, b200_sxm=15.20×, h800_sxm=6.68×, gb300=16.89×, ascend_950pr=2.87×, h20=1.00×, h100_sxm=6.68×, mi308x=1.37×, ppu_m890p=2.80×, rtx5090=2.83×, l20=1.61×, mi355x=17.00×, h200_sxm=6.68×, rtx4090=2.23×, ppu_m890l=2.59×, rtx_pro_5000=1.85×, rtx_pro_6000=3.16×, ppu_m530=1.66×, rtx4090_48gb=2.23× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 1979 TFLOPS | 5000 TFLOPS | 800 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 406 TFLOPS | 830 TFLOPS | 838 TFLOPS | 478 TFLOPS | 5033 TFLOPS | 1978 TFLOPS | 661 TFLOPS | 766 TFLOPS | 549 TFLOPS | 1000 TFLOPS | 491 TFLOPS | 661 TFLOPS | b300_sxm=15.20×, gb200=16.89×, b200_sxm=15.20×, h800_sxm=6.69×, gb300=16.89×, ascend_950pr=2.70×, h20=1.00×, h100_sxm=6.68×, mi308x=1.37×, ppu_m890p=2.80×, rtx5090=2.83×, l20=1.61×, mi355x=17.00×, h200_sxm=6.68×, rtx4090=2.23×, ppu_m890l=2.59×, rtx_pro_5000=1.85×, rtx_pro_6000=3.38×, ppu_m530=1.66×, rtx4090_48gb=2.23× |
| FP4 TFLOPS | — | 13125 TFLOPS | 10000 TFLOPS | 9000 TFLOPS | — | 15000 TFLOPS | 1600 TFLOPS | — | — | — | 1660 TFLOPS | 1678 TFLOPS | — | 10066 TFLOPS | — | — | 1532 TFLOPS | 1098 TFLOPS | 2000 TFLOPS | 982 TFLOPS | — | b300_sxm=—, gb200=—, b200_sxm=—, h800_sxm=—, gb300=—, ascend_950pr=—, h20=—, h100_sxm=—, mi308x=—, ppu_m890p=—, rtx5090=—, l20=—, mi355x=—, h200_sxm=—, rtx4090=—, ppu_m890l=—, rtx_pro_5000=—, rtx_pro_6000=—, ppu_m530=—, rtx4090_48gb=— |
| TDP | 500 W | 1400 W | 1200 W | 1000 W | 700 W | 1400 W | 600 W | 400 W | 700 W | 650 W | 1000 W | 575 W | 275 W | 750 W | 700 W | 450 W | 850 W | 250 W | 600 W | 450 W | 450 W | b300_sxm=2.80×, gb200=2.40×, b200_sxm=2.00×, h800_sxm=1.40×, gb300=2.80×, ascend_950pr=1.20×, h20=0.80×, h100_sxm=1.40×, mi308x=1.30×, ppu_m890p=2.00×, rtx5090=1.15×, l20=0.55×, mi355x=1.50×, h200_sxm=1.40×, rtx4090=0.90×, ppu_m890l=1.70×, rtx_pro_5000=0.50×, rtx_pro_6000=1.20×, ppu_m530=0.90×, rtx4090_48gb=0.90× |
| SM 架构版本 | 90 | 103 | 100 | 100 | 90 | 103 | 0 | 90 | 90 | 0 | 0 | 100 | 89 | 0 | 90 | 89 | 0 | 100 | 100 | 0 | 89 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 8 | 64 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 200 GB/s | 900 GB/s | 150 GB/s | 450 GB/s | 450 GB/s | 448 GB/s | 800 GB/s | 48 GB/s | 25 GB/s | 538 GB/s | 450 GB/s | 28 GB/s | 800 GB/s | 48 GB/s | 48 GB/s | 400 GB/s | 28 GB/s | b300_sxm=2.00×, gb200=2.00×, b200_sxm=2.00×, h800_sxm=0.44×, gb300=2.00×, ascend_950pr=0.33×, h20=1.00×, h100_sxm=1.00×, mi308x=1.00×, ppu_m890p=1.78×, rtx5090=0.11×, l20=0.06×, mi355x=1.19×, h200_sxm=1.00×, rtx4090=0.06×, ppu_m890l=1.78×, rtx_pro_5000=0.11×, rtx_pro_6000=0.11×, ppu_m530=0.89×, rtx4090_48gb=0.06× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 900 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | b300_sxm=2.00×, gb200=18.00×, b200_sxm=2.00×, h800_sxm=1.00×, gb300=18.00×, ascend_950pr=1.00×, h20=1.00×, h100_sxm=1.00×, mi308x=1.00×, ppu_m890p=16.00×, rtx5090=1.00×, l20=1.00×, mi355x=1.00×, h200_sxm=1.00×, rtx4090=1.00×, ppu_m890l=16.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, ppu_m530=8.00×, rtx4090_48gb=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | fullmesh | icn_switch | pcie | pcie | fullmesh | nvswitch | pcie | icn_switch | pcie | pcie | icn_switch | pcie | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | b300_sxm=2.00×, gb200=1.00×, b200_sxm=2.00×, h800_sxm=1.00×, gb300=1.00×, ascend_950pr=1.00×, h20=1.00×, h100_sxm=1.00×, mi308x=1.00×, ppu_m890p=2.00×, rtx5090=1.00×, l20=0.50×, mi355x=1.00×, h200_sxm=1.00×, rtx4090=0.50×, ppu_m890l=2.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, ppu_m530=2.00×, rtx4090_48gb=0.50× |

## 端到端对比

| 指标 | h20_96gb | b300_sxm | gb200 | b200_sxm | h800_sxm | gb300 | ascend_950pr | h20 | h100_sxm | mi308x | ppu_m890p | rtx5090 | l20 | mi355x | h200_sxm | rtx4090 | ppu_m890l | rtx_pro_5000 | rtx_pro_6000 | ppu_m530 | rtx4090_48gb | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **5** | **5** | **5** | **1** | **6** | **1** | **1** | **2** | **1** | **1** | **1** | **1** | **3** | **2** | **1** | **1** | **1** | **1** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 40 | 320 | 40 | 8 | 384 | 4 | 8 | 16 | 8 | 64 | 8 | 8 | 24 | 16 | 8 | 64 | 8 | 8 | 64 | 8 | — |
| TTFT | 10690.366 ms | 4335.569 ms | 4319.548 ms | 4569.074 ms | 3280.489 ms | 4915.610 ms | 5764.542 ms | 10690.366 ms | 4627.886 ms | 8175.914 ms | 3208.091 ms | 10052.151 ms | 20272.183 ms | 3781.778 ms | 4587.693 ms | 17056.413 ms | 3434.790 ms | 11505.835 ms | 9634.706 ms | 5540.445 ms | 17056.413 ms | b300_sxm=0.41×, gb200=0.40×, b200_sxm=0.43×, h800_sxm=0.31×, gb300=0.46×, ascend_950pr=0.54×, h20=1.00×, h100_sxm=0.43×, mi308x=0.76×, ppu_m890p=0.30×, rtx5090=0.94×, l20=1.90×, mi355x=0.35×, h200_sxm=0.43×, rtx4090=1.60×, ppu_m890l=0.32×, rtx_pro_5000=1.08×, rtx_pro_6000=0.90×, ppu_m530=0.52×, rtx4090_48gb=1.60×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | b300_sxm=—, gb200=—, b200_sxm=—, h800_sxm=—, gb300=—, ascend_950pr=—, h20=—, h100_sxm=—, mi308x=—, ppu_m890p=—, rtx5090=—, l20=—, mi355x=—, h200_sxm=—, rtx4090=—, ppu_m890l=—, rtx_pro_5000=—, rtx_pro_6000=—, ppu_m530=—, rtx4090_48gb=—  (越低越好) |
| tokens/s/gpu | 0.094 | 1.153 | 1.158 | 1.094 | 0.305 | 1.221 | 0.173 | 0.094 | 0.432 | 0.122 | 0.312 | 0.099 | 0.049 | 0.793 | 0.436 | 0.059 | 0.291 | 0.087 | 0.104 | 0.180 | 0.059 | b300_sxm=12.27×, gb200=12.32×, b200_sxm=11.64×, h800_sxm=3.24×, gb300=12.99×, ascend_950pr=1.84×, h20=1.00×, h100_sxm=4.60×, mi308x=1.30×, ppu_m890p=3.32×, rtx5090=1.05×, l20=0.52×, mi355x=8.44×, h200_sxm=4.64×, rtx4090=0.63×, ppu_m890l=3.10×, rtx_pro_5000=0.93×, rtx_pro_6000=1.11×, ppu_m530=1.91×, rtx4090_48gb=0.63×  (越高越好) |
| Σ sol_math(SDK 口径) | 6379.898 ms | 2801.481 ms | 2924.942 ms | 3034.986 ms | 2579.619 ms | 3242.085 ms | 4055.582 ms | 6379.898 ms | 3225.534 ms | 5031.164 ms | 1629.975 ms | 8430.292 ms | 17387.948 ms | 2949.948 ms | 3225.534 ms | 14936.131 ms | 1729.671 ms | 9053.405 ms | 8240.215 ms | 2888.648 ms | 14936.131 ms | b300_sxm=0.44×, gb200=0.46×, b200_sxm=0.48×, h800_sxm=0.40×, gb300=0.51×, ascend_950pr=0.64×, h20=1.00×, h100_sxm=0.51×, mi308x=0.79×, ppu_m890p=0.26×, rtx5090=1.32×, l20=2.73×, mi355x=0.46×, h200_sxm=0.51×, rtx4090=2.34×, ppu_m890l=0.27×, rtx_pro_5000=1.42×, rtx_pro_6000=1.29×, ppu_m530=0.45×, rtx4090_48gb=2.34×  (越低越好) |
| Σ sol_mem(SDK 口径) | 161.792 ms | 289.799 ms | 288.053 ms | 289.799 ms | 198.014 ms | 345.517 ms | 309.698 ms | 161.792 ms | 385.525 ms | 125.160 ms | 136.934 ms | 266.416 ms | 767.764 ms | 174.871 ms | 269.064 ms | 658.083 ms | 136.934 ms | 356.807 ms | 300.281 ms | 193.990 ms | 658.083 ms | b300_sxm=1.79×, gb200=1.78×, b200_sxm=1.79×, h800_sxm=1.22×, gb300=2.14×, ascend_950pr=1.91×, h20=1.00×, h100_sxm=2.38×, mi308x=0.77×, ppu_m890p=0.85×, rtx5090=1.65×, l20=4.75×, mi355x=1.08×, h200_sxm=1.66×, rtx4090=4.07×, ppu_m890l=0.85×, rtx_pro_5000=2.21×, rtx_pro_6000=1.86×, ppu_m530=1.20×, rtx4090_48gb=4.07×  (越低越好) |
| MFU | 99.25 % | 95.49 % | 95.65 % | 95.82 % | 97.60 % | 95.31 % | 96.85 % | 99.25 % | 96.22 % | 99.27 % | 96.56 % | 98.64 % | 98.61 % | 97.37 % | 97.39 % | 98.60 % | 96.75 % | 98.32 % | 98.41 % | 97.23 % | 98.60 % | b300_sxm=0.96×, gb200=0.96×, b200_sxm=0.97×, h800_sxm=0.98×, gb300=0.96×, ascend_950pr=0.98×, h20=1.00×, h100_sxm=0.97×, mi308x=1.00×, ppu_m890p=0.97×, rtx5090=0.99×, l20=0.99×, mi355x=0.98×, h200_sxm=0.98×, rtx4090=0.99×, ppu_m890l=0.97×, rtx_pro_5000=0.99×, rtx_pro_6000=0.99×, ppu_m530=0.98×, rtx4090_48gb=0.99×  (越高越好) |
| MBU | 2.52 % | 9.88 % | 9.42 % | 9.15 % | 7.49 % | 10.16 % | 7.40 % | 2.52 % | 11.50 % | 2.47 % | 8.11 % | 3.12 % | 4.35 % | 5.77 % | 8.12 % | 4.34 % | 7.66 % | 3.88 % | 3.59 % | 6.53 % | 4.34 % | b300_sxm=3.92×, gb200=3.74×, b200_sxm=3.64×, h800_sxm=2.98×, gb300=4.04×, ascend_950pr=2.94×, h20=1.00×, h100_sxm=4.57×, mi308x=0.98×, ppu_m890p=3.22×, rtx5090=1.24×, l20=1.73×, mi355x=2.29×, h200_sxm=3.23×, rtx4090=1.73×, ppu_m890l=3.04×, rtx_pro_5000=1.54×, rtx_pro_6000=1.42×, ppu_m530=2.59×, rtx4090_48gb=1.73×  (越高越好) |
| 显存合计 / 容量 | 56.7 / 96 GiB (✅) | 116.8 / 288 GiB (✅) | 103.8 / 185 GiB (✅) | 116.8 / 180 GiB (✅) | 56.7 / 80 GiB (✅) | 122.4 / 278 GiB (✅) | 57.3 / 128 GiB (✅) | 56.7 / 141 GiB (✅) | 75.3 / 80 GiB (✅) | 56.7 / 192 GiB (✅) | 29.4 / 144 GiB (✅) | 42.4 / 32 GiB (❌ OOM) | 56.7 / 48 GiB (❌ OOM) | 79.6 / 288 GiB (✅) | 75.3 / 141 GiB (✅) | 56.7 / 24 GiB (❌ OOM) | 29.4 / 96 GiB (✅) | 42.4 / 72 GiB (✅) | 42.4 / 96 GiB (✅) | 29.4 / 64 GiB (✅) | 56.7 / 48 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | h20_96gb | b300_sxm | gb200 | b200_sxm | h800_sxm | gb300 | ascend_950pr | h20 | h100_sxm | mi308x | ppu_m890p | rtx5090 | l20 | mi355x | h200_sxm | rtx4090 | ppu_m890l | rtx_pro_5000 | rtx_pro_6000 | ppu_m530 | rtx4090_48gb |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=5  TPOT=4335.57ms  tok/s/gpu=295232.0 | max_bs=5  TPOT=4319.55ms  tok/s/gpu=2370624.0 | — | max_bs=5  TPOT=4569.07ms  tok/s/gpu=280160.0 | max_bs=1  TPOT=3280.49ms  tok/s/gpu=78048.0 | max_bs=6  TPOT=4915.61ms  tok/s/gpu=2499776.0 | — | — | max_bs=2  TPOT=4627.89ms  tok/s/gpu=110624.0 | — | max_bs=1  TPOT=3208.09ms  tok/s/gpu=638400.0 | — | — | max_bs=3  TPOT=3781.78ms  tok/s/gpu=203072.0 | max_bs=2  TPOT=4587.69ms  tok/s/gpu=111616.0 | — | max_bs=1  TPOT=3434.79ms  tok/s/gpu=596256.0 | — | — | — | — |

## 大类耗时对比

| 算子大类 | h20_96gb | b300_sxm | gb200 | b200_sxm | h800_sxm | gb300 | ascend_950pr | h20 | h100_sxm | mi308x | ppu_m890p | rtx5090 | l20 | mi355x | h200_sxm | rtx4090 | ppu_m890l | rtx_pro_5000 | rtx_pro_6000 | ppu_m530 | rtx4090_48gb | 差值(vs h20_96gb) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 774.948 ms | 1934.549 ms | 1934.549 ms | 1934.549 ms | 1741.283 ms | 2321.083 ms | 2818.056 ms | 774.948 ms | 1548.016 ms | 944.796 ms | 436.731 ms | 7249.391 ms | 13917.100 ms | 2359.608 ms | 1548.016 ms | 12426.184 ms | 436.731 ms | 7249.391 ms | 7249.391 ms | 871.581 ms | 12426.184 ms | +1159.602 ms | 2.50× |
| MoE 计算 | 3068.870 ms | 346.052 ms | 454.193 ms | 504.659 ms | 459.012 ms | 363.354 ms | 567.741 ms | 3068.870 ms | 918.489 ms | 2237.403 ms | 547.220 ms | 541.350 ms | 1900.388 ms | 270.729 ms | 918.489 ms | 1374.260 ms | 592.941 ms | 827.309 ms | 454.193 ms | 925.036 ms | 1374.260 ms | -2722.819 ms | 0.11× |
| GEMM | 1470.500 ms | 179.308 ms | 230.374 ms | 254.206 ms | 224.371 ms | 190.655 ms | 284.044 ms | 1470.500 ms | 448.931 ms | 1072.089 ms | 266.010 ms | 269.810 ms | 926.931 ms | 137.386 ms | 444.340 ms | 674.264 ms | 288.235 ms | 409.655 ms | 230.454 ms | 449.644 ms | 674.264 ms | -1291.192 ms | 0.12× |
| Attention | 1065.580 ms | 350.457 ms | 315.412 ms | 350.457 ms | 159.380 ms | 378.494 ms | 394.265 ms | 1065.580 ms | 318.920 ms | 776.876 ms | 380.014 ms | 376.387 ms | 659.858 ms | 188.006 ms | 318.920 ms | 477.174 ms | 411.765 ms | 574.521 ms | 315.412 ms | 642.387 ms | 477.174 ms | -715.123 ms | 0.33× |
| Elementwise / Norm | 48.145 ms | 123.372 ms | 123.372 ms | 123.372 ms | 58.924 ms | 148.046 ms | 123.372 ms | 48.145 ms | 117.847 ms | 37.244 ms | 58.057 ms | 109.664 ms | 228.466 ms | 74.023 ms | 82.248 ms | 195.828 ms | 58.057 ms | 146.871 ms | 123.603 ms | 82.248 ms | 195.828 ms | +75.227 ms | 2.56× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **0.1**,`b300_sxm` = **1.2**,后者高 **12.27×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TTFT?

| 算子大类 | `h20_96gb` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| MoE 计算 | 3068.870  (47.7%) | 346.052  (11.8%) |
| GEMM | 1470.500  (22.9%) | 179.308  (6.1%) |
| Attention | 1065.580  (16.6%) | 350.457  (11.9%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 774.948  (12.1%) | 1934.549  (65.9%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **MoE 计算**(`h20_96gb` 耗 **3068.87 ms**,占 48%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20_96gb` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 201.86 ms(省 2867.01 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20_96gb` 耗 **1470.50 ms**,占 23%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20_96gb` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 96.73 ms(省 1373.77 ms),TTFT 放松后 max batch 才能拉大。
- **Attention**(`h20_96gb` 耗 **1065.58 ms**,占 17%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20_96gb` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 70.09 ms(省 995.49 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 10690.366 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6379.898 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 161.792 ms |
| MFU(Σ sol_math / 每步实测) | 99.25% |
| MBU(Σ sol_mem / 每步实测)  | 2.52% |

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
| MoE 计算 | 3068.870 | 47.7% | 1 |
| GEMM | 1470.500 | 22.9% | 3 |
| Attention | 1065.580 | 16.6% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 774.948 | 12.1% | 1 |
| Elementwise / Norm | 48.145 | 0.7% | 3 |
| **合计** | **6428.043** | 100.0% | 13 |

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

# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4335.569 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **295232.0** |
| prefill tokens/s(单 prefill worker) | 295232.0 |
| seq/s(请求速率) | 9.226 |
| seq/s/gpu | 1.1530 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.153 |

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
| TTFT(单请求 prefill) | 4335.569 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2801.481 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 289.799 ms |
| MFU(Σ sol_math / 每步实测) | 95.49% |
| MBU(Σ sol_mem / 每步实测)  | 9.88% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1934.549 | 65.9% | 1 |
| Attention | 350.457 | 11.9% | 5 |
| MoE 计算 | 346.052 | 11.8% | 1 |
| GEMM | 179.308 | 6.1% | 3 |
| Elementwise / Norm | 123.372 | 4.2% | 3 |
| **合计** | **2933.738** | 100.0% | 13 |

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


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4319.548 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **2370624.0** |
| prefill tokens/s(单 prefill worker) | 2370624.0 |
| seq/s(请求速率) | 74.082 |
| seq/s/gpu | 1.1580 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.158 |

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
| TTFT(单请求 prefill) | 4319.548 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2924.942 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 288.053 ms |
| MFU(Σ sol_math / 每步实测) | 95.65% |
| MBU(Σ sol_mem / 每步实测)  | 9.42% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1934.549 | 63.3% | 1 |
| MoE 计算 | 454.193 | 14.9% | 1 |
| Attention | 315.412 | 10.3% | 5 |
| GEMM | 230.374 | 7.5% | 3 |
| Elementwise / Norm | 123.372 | 4.0% | 3 |
| **合计** | **3057.900** | 100.0% | 13 |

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


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4569.074 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **280160.0** |
| prefill tokens/s(单 prefill worker) | 280160.0 |
| seq/s(请求速率) | 8.755 |
| seq/s/gpu | 1.0940 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.094 |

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
| TTFT(单请求 prefill) | 4569.074 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3034.986 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 289.799 ms |
| MFU(Σ sol_math / 每步实测) | 95.82% |
| MBU(Σ sol_mem / 每步实测)  | 9.15% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1934.549 | 61.1% | 1 |
| MoE 计算 | 504.659 | 15.9% | 1 |
| Attention | 350.457 | 11.1% | 5 |
| GEMM | 254.206 | 8.0% | 3 |
| Elementwise / Norm | 123.372 | 3.9% | 3 |
| **合计** | **3167.243** | 100.0% | 13 |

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


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3280.489 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **78048.0** |
| prefill tokens/s(单 prefill worker) | 78048.0 |
| seq/s(请求速率) | 2.439 |
| seq/s/gpu | 0.3050 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.305 |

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
| TTFT(单请求 prefill) | 3280.489 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2579.619 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 198.014 ms |
| MFU(Σ sol_math / 每步实测) | 97.60% |
| MBU(Σ sol_mem / 每步实测)  | 7.49% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1741.283 | 65.9% | 1 |
| MoE 计算 | 459.012 | 17.4% | 1 |
| GEMM | 224.371 | 8.5% | 3 |
| Attention | 159.380 | 6.0% | 5 |
| Elementwise / Norm | 58.924 | 2.2% | 3 |
| **合计** | **2642.969** | 100.0% | 13 |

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


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4915.610 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **2499776.0** |
| prefill tokens/s(单 prefill worker) | 2499776.0 |
| seq/s(请求速率) | 78.118 |
| seq/s/gpu | 1.2210 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.221 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 17.21 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **122.37** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=6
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
| TTFT(单请求 prefill) | 4915.610 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3242.085 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 345.517 ms |
| MFU(Σ sol_math / 每步实测) | 95.31% |
| MBU(Σ sol_mem / 每步实测)  | 10.16% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2321.083 | 68.2% | 1 |
| Attention | 378.494 | 11.1% | 5 |
| MoE 计算 | 363.354 | 10.7% | 1 |
| GEMM | 190.655 | 5.6% | 3 |
| Elementwise / Norm | 148.046 | 4.4% | 3 |
| **合计** | **3401.632** | 100.0% | 13 |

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


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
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
| TTFT(单请求 prefill) | 5764.542 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4055.582 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 309.698 ms |
| MFU(Σ sol_math / 每步实测) | 96.85% |
| MBU(Σ sol_mem / 每步实测)  | 7.40% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2818.056 | 67.3% | 1 |
| MoE 计算 | 567.741 | 13.6% | 1 |
| Attention | 394.265 | 9.4% | 5 |
| GEMM | 284.044 | 6.8% | 3 |
| Elementwise / Norm | 123.372 | 2.9% | 3 |
| **合计** | **4187.477** | 100.0% | 13 |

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


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 10690.366 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6379.898 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 161.792 ms |
| MFU(Σ sol_math / 每步实测) | 99.25% |
| MBU(Σ sol_mem / 每步实测)  | 2.52% |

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
| MoE 计算 | 3068.870 | 47.7% | 1 |
| GEMM | 1470.500 | 22.9% | 3 |
| Attention | 1065.580 | 16.6% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 774.948 | 12.1% | 1 |
| Elementwise / Norm | 48.145 | 0.7% | 3 |
| **合计** | **6428.043** | 100.0% | 13 |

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

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4627.886 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **110624.0** |
| prefill tokens/s(单 prefill worker) | 110624.0 |
| seq/s(请求速率) | 3.457 |
| seq/s/gpu | 0.4320 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.432 |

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
| TTFT(单请求 prefill) | 4627.886 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3225.534 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 385.525 ms |
| MFU(Σ sol_math / 每步实测) | 96.22% |
| MBU(Σ sol_mem / 每步实测)  | 11.50% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1548.016 | 46.2% | 1 |
| MoE 计算 | 918.489 | 27.4% | 1 |
| GEMM | 448.931 | 13.4% | 3 |
| Attention | 318.920 | 9.5% | 5 |
| Elementwise / Norm | 117.847 | 3.5% | 3 |
| **合计** | **3352.203** | 100.0% | 13 |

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


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 8175.914 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5031.164 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 125.160 ms |
| MFU(Σ sol_math / 每步实测) | 99.27% |
| MBU(Σ sol_mem / 每步实测)  | 2.47% |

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
| MoE 计算 | 2237.403 | 44.1% | 1 |
| GEMM | 1072.089 | 21.2% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 944.796 | 18.6% | 1 |
| Attention | 776.876 | 15.3% | 5 |
| Elementwise / Norm | 37.244 | 0.7% | 3 |
| **合计** | **5068.408** | 100.0% | 13 |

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


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3208.091 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **638400.0** |
| prefill tokens/s(单 prefill worker) | 638400.0 |
| seq/s(请求速率) | 19.950 |
| seq/s/gpu | 0.3120 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.312 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 2.87 |
| 激活 activations | 15.72 |
| NCCL / 其他       | 4.20 |
| **合计**          | **29.41** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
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
| TTFT(单请求 prefill) | 3208.091 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1629.975 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 136.934 ms |
| MFU(Σ sol_math / 每步实测) | 96.56% |
| MBU(Σ sol_mem / 每步实测)  | 8.11% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **29.41** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 547.220 | 32.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 436.731 | 25.9% | 1 |
| Attention | 380.014 | 22.5% | 5 |
| GEMM | 266.010 | 15.8% | 3 |
| Elementwise / Norm | 58.057 | 3.4% | 3 |
| **合计** | **1688.032** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `tc_flops_fp8` | `830,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |
| `interconnect_topology` | `icn_switch` |
| `alltoall_bw_intra_Bps` | `800,000,000,000` |
| `inter_bw_Bps` | `800000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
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
| TTFT(单请求 prefill) | 10052.151 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8430.292 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 266.416 ms |
| MFU(Σ sol_math / 每步实测) | 98.64% |
| MBU(Σ sol_mem / 每步实测)  | 3.12% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7249.391 | 84.8% | 1 |
| MoE 计算 | 541.350 | 6.3% | 1 |
| Attention | 376.387 | 4.4% | 5 |
| GEMM | 269.810 | 3.2% | 3 |
| Elementwise / Norm | 109.664 | 1.3% | 3 |
| **合计** | **8546.601** | 100.0% | 13 |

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
| TTFT(单请求 prefill) | 20272.183 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 17387.948 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 767.764 ms |
| MFU(Σ sol_math / 每步实测) | 98.61% |
| MBU(Σ sol_mem / 每步实测)  | 4.35% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 13917.100 | 78.9% | 1 |
| MoE 计算 | 1900.388 | 10.8% | 1 |
| GEMM | 926.931 | 5.3% | 3 |
| Attention | 659.858 | 3.7% | 5 |
| Elementwise / Norm | 228.466 | 1.3% | 3 |
| **合计** | **17632.743** | 100.0% | 13 |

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


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3781.778 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **203072.0** |
| prefill tokens/s(单 prefill worker) | 203072.0 |
| seq/s(请求速率) | 6.346 |
| seq/s/gpu | 0.7930 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.793 |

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
| TTFT(单请求 prefill) | 3781.778 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2949.948 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 174.871 ms |
| MFU(Σ sol_math / 每步实测) | 97.37% |
| MBU(Σ sol_mem / 每步实测)  | 5.77% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2359.608 | 77.9% | 1 |
| MoE 计算 | 270.729 | 8.9% | 1 |
| Attention | 188.006 | 6.2% | 5 |
| GEMM | 137.386 | 4.5% | 3 |
| Elementwise / Norm | 74.023 | 2.4% | 3 |
| **合计** | **3029.752** | 100.0% | 13 |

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


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4587.693 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **111616.0** |
| prefill tokens/s(单 prefill worker) | 111616.0 |
| seq/s(请求速率) | 3.488 |
| seq/s/gpu | 0.4360 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.436 |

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
| TTFT(单请求 prefill) | 4587.693 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3225.534 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 269.064 ms |
| MFU(Σ sol_math / 每步实测) | 97.39% |
| MBU(Σ sol_mem / 每步实测)  | 8.12% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1548.016 | 46.7% | 1 |
| MoE 计算 | 918.489 | 27.7% | 1 |
| GEMM | 444.340 | 13.4% | 3 |
| Attention | 318.920 | 9.6% | 5 |
| Elementwise / Norm | 82.248 | 2.5% | 3 |
| **合计** | **3312.012** | 100.0% | 13 |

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


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 17056.413 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 14936.131 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 658.083 ms |
| MFU(Σ sol_math / 每步实测) | 98.60% |
| MBU(Σ sol_mem / 每步实测)  | 4.34% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12426.184 | 82.0% | 1 |
| MoE 计算 | 1374.260 | 9.1% | 1 |
| GEMM | 674.264 | 4.5% | 3 |
| Attention | 477.174 | 3.2% | 5 |
| Elementwise / Norm | 195.828 | 1.3% | 3 |
| **合计** | **15147.709** | 100.0% | 13 |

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


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3434.790 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **596256.0** |
| prefill tokens/s(单 prefill worker) | 596256.0 |
| seq/s(请求速率) | 18.633 |
| seq/s/gpu | 0.2910 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.291 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 2.87 |
| 激活 activations | 15.72 |
| NCCL / 其他       | 4.20 |
| **合计**          | **29.41** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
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
| TTFT(单请求 prefill) | 3434.790 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1729.671 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 136.934 ms |
| MFU(Σ sol_math / 每步实测) | 96.75% |
| MBU(Σ sol_mem / 每步实测)  | 7.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **29.41** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 592.941 | 33.2% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 436.731 | 24.4% | 1 |
| Attention | 411.765 | 23.0% | 5 |
| GEMM | 288.235 | 16.1% | 3 |
| Elementwise / Norm | 58.057 | 3.2% | 3 |
| **合计** | **1787.729** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `tc_flops_fp8` | `766,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |
| `interconnect_topology` | `icn_switch` |
| `alltoall_bw_intra_Bps` | `800,000,000,000` |
| `inter_bw_Bps` | `800000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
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
| TTFT(单请求 prefill) | 11505.835 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9053.405 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 356.807 ms |
| MFU(Σ sol_math / 每步实测) | 98.32% |
| MBU(Σ sol_mem / 每步实测)  | 3.88% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7249.391 | 78.7% | 1 |
| MoE 计算 | 827.309 | 9.0% | 1 |
| Attention | 574.521 | 6.2% | 5 |
| GEMM | 409.655 | 4.4% | 3 |
| Elementwise / Norm | 146.871 | 1.6% | 3 |
| **合计** | **9207.746** | 100.0% | 13 |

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

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 9634.706 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8240.215 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 300.281 ms |
| MFU(Σ sol_math / 每步实测) | 98.41% |
| MBU(Σ sol_mem / 每步实测)  | 3.59% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7249.391 | 86.6% | 1 |
| MoE 计算 | 454.193 | 5.4% | 1 |
| Attention | 315.412 | 3.8% | 5 |
| GEMM | 230.454 | 2.8% | 3 |
| Elementwise / Norm | 123.603 | 1.5% | 3 |
| **合计** | **8373.052** | 100.0% | 13 |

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


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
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
| TTFT(单请求 prefill) | 5540.445 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2888.648 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 193.990 ms |
| MFU(Σ sol_math / 每步实测) | 97.23% |
| MBU(Σ sol_mem / 每步实测)  | 6.53% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **29.41** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 925.036 | 31.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 871.581 | 29.3% | 1 |
| Attention | 642.387 | 21.6% | 5 |
| GEMM | 449.644 | 15.1% | 3 |
| Elementwise / Norm | 82.248 | 2.8% | 3 |
| **合计** | **2970.896** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `tc_flops_fp8` | `491,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |
| `interconnect_topology` | `icn_switch` |
| `alltoall_bw_intra_Bps` | `400,000,000,000` |
| `inter_bw_Bps` | `400000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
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
| TTFT(单请求 prefill) | 17056.413 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 14936.131 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 658.083 ms |
| MFU(Σ sol_math / 每步实测) | 98.60% |
| MBU(Σ sol_mem / 每步实测)  | 4.34% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12426.184 | 82.0% | 1 |
| MoE 计算 | 1374.260 | 9.1% | 1 |
| GEMM | 674.264 | 4.5% | 3 |
| Attention | 477.174 | 3.2% | 5 |
| Elementwise / Norm | 195.828 | 1.3% | 3 |
| **合计** | **15147.709** | 100.0% | 13 |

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

| 指标 | gb300 | h20 | h20_96gb | b300_sxm | h100_sxm | gb200 | b200_sxm | h800_sxm | mi308x | mi355x | h200_sxm | l20 | ascend_950pr | rtx_pro_6000 | rtx4090_48gb | rtx_pro_5000 | rtx4090 | rtx5090 | ppu_m530 | ppu_m890p | ppu_m890l | 对比(vs gb300) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 278 GiB | 141 GiB | 96 GiB | 288 GiB | 80 GiB | 185 GiB | 180 GiB | 80 GiB | 192 GiB | 288 GiB | 141 GiB | 48 GiB | 128 GiB | 96 GiB | 48 GiB | 72 GiB | 24 GiB | 32 GiB | 64 GiB | 144 GiB | 96 GiB | h20=0.51×, h20_96gb=0.35×, b300_sxm=1.04×, h100_sxm=0.29×, gb200=0.67×, b200_sxm=0.65×, h800_sxm=0.29×, mi308x=0.69×, mi355x=1.04×, h200_sxm=0.51×, l20=0.17×, ascend_950pr=0.46×, rtx_pro_6000=0.35×, rtx4090_48gb=0.17×, rtx_pro_5000=0.26×, rtx4090=0.09×, rtx5090=0.12×, ppu_m530=0.23×, ppu_m890p=0.52×, ppu_m890l=0.35× |
| HBM 带宽 | 8.0 TB/s | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 5.3 TB/s | 8.0 TB/s | 4.8 TB/s | 0.9 TB/s | 1.6 TB/s | 1.6 TB/s | 1.0 TB/s | 1.3 TB/s | 1.0 TB/s | 1.8 TB/s | 2.4 TB/s | 3.4 TB/s | 3.4 TB/s | h20=0.51×, h20_96gb=0.51×, b300_sxm=1.00×, h100_sxm=0.42×, gb200=1.00×, b200_sxm=1.00×, h800_sxm=0.42×, mi308x=0.66×, mi355x=1.00×, h200_sxm=0.60×, l20=0.11×, ascend_950pr=0.20×, rtx_pro_6000=0.20×, rtx4090_48gb=0.13×, rtx_pro_5000=0.17×, rtx4090=0.13×, rtx5090=0.23×, ppu_m530=0.30×, ppu_m890p=0.42×, ppu_m890l=0.42× |
| BF16/FP16 TFLOPS | 2500 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 203 TFLOPS | 2517 TFLOPS | 989 TFLOPS | 239 TFLOPS | 425 TFLOPS | 468 TFLOPS | 330 TFLOPS | 274 TFLOPS | 330 TFLOPS | 419 TFLOPS | 246 TFLOPS | 415 TFLOPS | 383 TFLOPS | h20=0.06×, h20_96gb=0.06×, b300_sxm=0.90×, h100_sxm=0.40×, gb200=1.00×, b200_sxm=0.90×, h800_sxm=0.40×, mi308x=0.08×, mi355x=1.01×, h200_sxm=0.40×, l20=0.10×, ascend_950pr=0.17×, rtx_pro_6000=0.19×, rtx4090_48gb=0.13×, rtx_pro_5000=0.11×, rtx4090=0.13×, rtx5090=0.17×, ppu_m530=0.10×, ppu_m890p=0.17×, ppu_m890l=0.15× |
| FP8 TFLOPS | 5000 TFLOPS | 296 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 1979 TFLOPS | 406 TFLOPS | 5033 TFLOPS | 1978 TFLOPS | 478 TFLOPS | 800 TFLOPS | 1000 TFLOPS | 661 TFLOPS | 549 TFLOPS | 661 TFLOPS | 838 TFLOPS | 491 TFLOPS | 830 TFLOPS | 766 TFLOPS | h20=0.06×, h20_96gb=0.06×, b300_sxm=0.90×, h100_sxm=0.40×, gb200=1.00×, b200_sxm=0.90×, h800_sxm=0.40×, mi308x=0.08×, mi355x=1.01×, h200_sxm=0.40×, l20=0.10×, ascend_950pr=0.16×, rtx_pro_6000=0.20×, rtx4090_48gb=0.13×, rtx_pro_5000=0.11×, rtx4090=0.13×, rtx5090=0.17×, ppu_m530=0.10×, ppu_m890p=0.17×, ppu_m890l=0.15× |
| FP4 TFLOPS | 15000 TFLOPS | — | — | 13125 TFLOPS | — | 10000 TFLOPS | 9000 TFLOPS | — | — | 10066 TFLOPS | — | — | 1600 TFLOPS | 2000 TFLOPS | — | 1098 TFLOPS | — | 1678 TFLOPS | 982 TFLOPS | 1660 TFLOPS | 1532 TFLOPS | h20=—, h20_96gb=—, b300_sxm=0.88×, h100_sxm=—, gb200=0.67×, b200_sxm=0.60×, h800_sxm=—, mi308x=—, mi355x=0.67×, h200_sxm=—, l20=—, ascend_950pr=0.11×, rtx_pro_6000=0.13×, rtx4090_48gb=—, rtx_pro_5000=0.07×, rtx4090=—, rtx5090=0.11×, ppu_m530=0.07×, ppu_m890p=0.11×, ppu_m890l=0.10× |
| TDP | 1400 W | 400 W | 500 W | 1400 W | 700 W | 1200 W | 1000 W | 700 W | 650 W | 750 W | 700 W | 275 W | 600 W | 600 W | 450 W | 250 W | 450 W | 575 W | 450 W | 1000 W | 850 W | h20=0.29×, h20_96gb=0.36×, b300_sxm=1.00×, h100_sxm=0.50×, gb200=0.86×, b200_sxm=0.71×, h800_sxm=0.50×, mi308x=0.46×, mi355x=0.54×, h200_sxm=0.50×, l20=0.20×, ascend_950pr=0.43×, rtx_pro_6000=0.43×, rtx4090_48gb=0.32×, rtx_pro_5000=0.18×, rtx4090=0.32×, rtx5090=0.41×, ppu_m530=0.32×, ppu_m890p=0.71×, ppu_m890l=0.61× |
| SM 架构版本 | 103 | 90 | 90 | 103 | 90 | 100 | 100 | 90 | 0 | 0 | 90 | 89 | 0 | 100 | 89 | 100 | 89 | 100 | 0 | 0 | 0 | — |
| 每节点 GPU 数 | 4 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 64 | 64 | 64 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 450 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 200 GB/s | 448 GB/s | 538 GB/s | 450 GB/s | 25 GB/s | 150 GB/s | 48 GB/s | 28 GB/s | 48 GB/s | 28 GB/s | 48 GB/s | 400 GB/s | 800 GB/s | 800 GB/s | h20=0.50×, h20_96gb=0.50×, b300_sxm=1.00×, h100_sxm=0.50×, gb200=1.00×, b200_sxm=1.00×, h800_sxm=0.22×, mi308x=0.50×, mi355x=0.60×, h200_sxm=0.50×, l20=0.03×, ascend_950pr=0.17×, rtx_pro_6000=0.05×, rtx4090_48gb=0.03×, rtx_pro_5000=0.05×, rtx4090=0.03×, rtx5090=0.05×, ppu_m530=0.44×, ppu_m890p=0.89×, ppu_m890l=0.89× |
| 节点间单 GPU 带宽 | 900 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 800 GB/s | 800 GB/s | h20=0.06×, h20_96gb=0.06×, b300_sxm=0.11×, h100_sxm=0.06×, gb200=1.00×, b200_sxm=0.11×, h800_sxm=0.06×, mi308x=0.06×, mi355x=0.06×, h200_sxm=0.06×, l20=0.06×, ascend_950pr=0.06×, rtx_pro_6000=0.06×, rtx4090_48gb=0.06×, rtx_pro_5000=0.06×, rtx4090=0.06×, rtx5090=0.06×, ppu_m530=0.44×, ppu_m890p=0.89×, ppu_m890l=0.89× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | fullmesh | nvswitch | pcie | fullmesh | pcie | pcie | pcie | pcie | pcie | icn_switch | icn_switch | icn_switch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 128 GB/s | h20=1.00×, h20_96gb=1.00×, b300_sxm=2.00×, h100_sxm=1.00×, gb200=1.00×, b200_sxm=2.00×, h800_sxm=1.00×, mi308x=1.00×, mi355x=1.00×, h200_sxm=1.00×, l20=0.50×, ascend_950pr=1.00×, rtx_pro_6000=1.00×, rtx4090_48gb=0.50×, rtx_pro_5000=1.00×, rtx4090=0.50×, rtx5090=1.00×, ppu_m530=2.00×, ppu_m890p=2.00×, ppu_m890l=2.00× |

## 端到端对比

| 指标 | gb300 | h20 | h20_96gb | b300_sxm | h100_sxm | gb200 | b200_sxm | h800_sxm | mi308x | mi355x | h200_sxm | l20 | ascend_950pr | rtx_pro_6000 | rtx4090_48gb | rtx_pro_5000 | rtx4090 | rtx5090 | ppu_m530 | ppu_m890p | ppu_m890l | 对比(vs gb300) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **2** | **1** | **1** | **2** | **1** | **2** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 128 | 8 | 8 | 16 | 8 | 128 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 64 | 64 | 64 | — |
| TTFT | 4539.351 ms | 32034.648 ms | 32034.648 ms | 4870.663 ms | 6222.484 ms | 4717.664 ms | 2529.680 ms | 8152.859 ms | 24118.706 ms | 3148.504 ms | 6182.292 ms | 47140.930 ms | 15469.780 ms | 22421.579 ms | 38882.572 ms | 28754.912 ms | 38882.572 ms | 23866.224 ms | 17502.869 ms | 10214.440 ms | 10985.343 ms | h20=7.06×, h20_96gb=7.06×, b300_sxm=1.07×, h100_sxm=1.37×, gb200=1.04×, b200_sxm=0.56×, h800_sxm=1.80×, mi308x=5.31×, mi355x=0.69×, h200_sxm=1.36×, l20=10.38×, ascend_950pr=3.41×, rtx_pro_6000=4.94×, rtx4090_48gb=8.57×, rtx_pro_5000=6.33×, rtx4090=8.57×, rtx5090=5.26×, ppu_m530=3.86×, ppu_m890p=2.25×, ppu_m890l=2.42×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20=—, h20_96gb=—, b300_sxm=—, h100_sxm=—, gb200=—, b200_sxm=—, h800_sxm=—, mi308x=—, mi355x=—, h200_sxm=—, l20=—, ascend_950pr=—, rtx_pro_6000=—, rtx4090_48gb=—, rtx_pro_5000=—, rtx4090=—, rtx5090=—, ppu_m530=—, ppu_m890p=—, ppu_m890l=—  (越低越好) |
| tokens/s/gpu | 0.441 | 0.031 | 0.031 | 0.411 | 0.161 | 0.424 | 0.395 | 0.123 | 0.041 | 0.318 | 0.162 | 0.021 | 0.065 | 0.045 | 0.026 | 0.035 | 0.026 | 0.042 | 0.057 | 0.098 | 0.091 | h20=0.07×, h20_96gb=0.07×, b300_sxm=0.93×, h100_sxm=0.37×, gb200=0.96×, b200_sxm=0.90×, h800_sxm=0.28×, mi308x=0.09×, mi355x=0.72×, h200_sxm=0.37×, l20=0.05×, ascend_950pr=0.15×, rtx_pro_6000=0.10×, rtx4090_48gb=0.06×, rtx_pro_5000=0.08×, rtx4090=0.06×, rtx5090=0.10×, ppu_m530=0.13×, ppu_m890p=0.22×, ppu_m890l=0.21×  (越高越好) |
| Σ sol_math(SDK 口径) | 2414.346 ms | 14889.076 ms | 14889.076 ms | 2521.927 ms | 3544.453 ms | 2592.659 ms | 1355.305 ms | 5476.117 ms | 11614.200 ms | 2092.596 ms | 3544.453 ms | 36093.731 ms | 8897.814 ms | 17109.372 ms | 30824.728 ms | 19253.971 ms | 30824.728 ms | 17611.477 ms | 7060.189 ms | 4018.098 ms | 4280.992 ms | h20=6.17×, h20_96gb=6.17×, b300_sxm=1.04×, h100_sxm=1.47×, gb200=1.07×, b200_sxm=0.56×, h800_sxm=2.27×, mi308x=4.81×, mi355x=0.87×, h200_sxm=1.47×, l20=14.95×, ascend_950pr=3.69×, rtx_pro_6000=7.09×, rtx4090_48gb=12.77×, rtx_pro_5000=7.97×, rtx4090=12.77×, rtx5090=7.29×, ppu_m530=2.92×, ppu_m890p=1.66×, ppu_m890l=1.77×  (越低越好) |
| Σ sol_mem(SDK 口径) | 230.589 ms | 315.002 ms | 315.002 ms | 232.335 ms | 385.525 ms | 230.589 ms | 117.407 ms | 385.525 ms | 243.681 ms | 117.407 ms | 269.064 ms | 1494.800 ms | 597.017 ms | 588.140 ms | 1281.257 ms | 698.854 ms | 1281.257 ms | 521.811 ms | 385.537 ms | 272.144 ms | 272.144 ms | h20=1.37×, h20_96gb=1.37×, b300_sxm=1.01×, h100_sxm=1.67×, gb200=1.00×, b200_sxm=0.51×, h800_sxm=1.67×, mi308x=1.06×, mi355x=0.51×, h200_sxm=1.17×, l20=6.48×, ascend_950pr=2.59×, rtx_pro_6000=2.55×, rtx4090_48gb=5.56×, rtx_pro_5000=3.03×, rtx4090=5.56×, rtx5090=2.26×, ppu_m530=1.67×, ppu_m890p=1.18×, ppu_m890l=1.18×  (越低越好) |
| MFU | 95.78 % | 99.36 % | 99.36 % | 95.97 % | 96.55 % | 96.06 % | 96.24 % | 97.74 % | 99.36 % | 97.52 % | 97.62 % | 98.66 % | 97.12 % | 98.47 % | 98.65 % | 98.42 % | 98.65 % | 98.70 % | 97.72 % | 97.19 % | 97.36 % | h20=1.04×, h20_96gb=1.04×, b300_sxm=1.00×, h100_sxm=1.01×, gb200=1.00×, b200_sxm=1.00×, h800_sxm=1.02×, mi308x=1.04×, mi355x=1.02×, h200_sxm=1.02×, l20=1.03×, ascend_950pr=1.01×, rtx_pro_6000=1.03×, rtx4090_48gb=1.03×, rtx_pro_5000=1.03×, rtx4090=1.03×, rtx5090=1.03×, ppu_m530=1.02×, ppu_m890p=1.01×, ppu_m890l=1.02×  (越高越好) |
| MBU | 9.15 % | 2.10 % | 2.10 % | 8.84 % | 10.50 % | 8.54 % | 8.34 % | 6.88 % | 2.08 % | 5.47 % | 7.41 % | 4.09 % | 6.52 % | 3.38 % | 4.10 % | 3.57 % | 4.10 % | 2.92 % | 5.34 % | 6.58 % | 6.19 % | h20=0.23×, h20_96gb=0.23×, b300_sxm=0.97×, h100_sxm=1.15×, gb200=0.93×, b200_sxm=0.91×, h800_sxm=0.75×, mi308x=0.23×, mi355x=0.60×, h200_sxm=0.81×, l20=0.45×, ascend_950pr=0.71×, rtx_pro_6000=0.37×, rtx4090_48gb=0.45×, rtx_pro_5000=0.39×, rtx4090=0.45×, rtx5090=0.32×, ppu_m530=0.58×, ppu_m890p=0.72×, ppu_m890l=0.68×  (越高越好) |
| 显存合计 / 容量 | 85.2 / 278 GiB (✅) | 75.3 / 141 GiB (✅) | 75.3 / 96 GiB (✅) | 98.2 / 288 GiB (✅) | 75.3 / 80 GiB (✅) | 85.2 / 185 GiB (✅) | 61.0 / 180 GiB (✅) | 75.3 / 80 GiB (✅) | 75.3 / 192 GiB (✅) | 61.0 / 288 GiB (✅) | 75.3 / 141 GiB (✅) | 75.3 / 48 GiB (❌ OOM) | 75.9 / 128 GiB (✅) | 61.0 / 96 GiB (✅) | 75.3 / 48 GiB (❌ OOM) | 61.0 / 72 GiB (✅) | 75.3 / 24 GiB (❌ OOM) | 61.0 / 32 GiB (❌ OOM) | 48.0 / 64 GiB (✅) | 48.0 / 144 GiB (✅) | 48.0 / 96 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | gb300 | h20 | h20_96gb | b300_sxm | h100_sxm | gb200 | b200_sxm | h800_sxm | mi308x | mi355x | h200_sxm | l20 | ascend_950pr | rtx_pro_6000 | rtx4090_48gb | rtx_pro_5000 | rtx4090 | rtx5090 | ppu_m530 | ppu_m890p | ppu_m890l |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | max_bs=2  TPOT=4539.35ms  tok/s/gpu=1804672.0 | — | — | — | max_bs=2  TPOT=4870.66ms  tok/s/gpu=210240.0 | — | — | — | max_bs=2  TPOT=4717.66ms  tok/s/gpu=1736448.0 | max_bs=1  TPOT=2529.68ms  tok/s/gpu=202368.0 | — | — | max_bs=1  TPOT=3148.50ms  tok/s/gpu=162624.0 | — | — | — | — | — | — | — | — | — | — | — |

## 大类耗时对比

| 算子大类 | gb300 | h20 | h20_96gb | b300_sxm | h100_sxm | gb200 | b200_sxm | h800_sxm | mi308x | mi355x | h200_sxm | l20 | ascend_950pr | rtx_pro_6000 | rtx4090_48gb | rtx_pro_5000 | rtx4090 | rtx5090 | ppu_m530 | ppu_m890p | ppu_m890l | 差值(vs gb300) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1548.016 ms | 1548.016 ms | 1548.016 ms | 1548.016 ms | 1548.016 ms | 1548.016 ms | 774.948 ms | 3480.685 ms | 1887.712 ms | 1573.699 ms | 1548.016 ms | 27832.321 ms | 5634.231 ms | 14496.901 ms | 24850.488 ms | 14496.901 ms | 24850.488 ms | 14496.901 ms | 1741.283 ms | 871.581 ms | 871.581 ms | 0.000 ms | 1.00× |
| MoE 计算 | 242.236 ms | 6137.740 ms | 6137.740 ms | 276.841 ms | 918.489 ms | 363.354 ms | 201.863 ms | 918.025 ms | 4474.806 ms | 180.486 ms | 918.489 ms | 3800.776 ms | 1135.482 ms | 908.386 ms | 2748.519 ms | 1654.619 ms | 2748.519 ms | 1082.700 ms | 1850.072 ms | 1094.440 ms | 1185.882 ms | +5895.504 ms | 25.34× |
| Attention | 504.659 ms | 4262.320 ms | 4262.320 ms | 560.732 ms | 637.840 ms | 504.659 ms | 280.366 ms | 637.517 ms | 3107.504 ms | 250.675 ms | 637.840 ms | 2639.429 ms | 1577.059 ms | 1261.647 ms | 1908.695 ms | 2298.082 ms | 1908.695 ms | 1505.545 ms | 2569.545 ms | 1520.056 ms | 1647.058 ms | +3757.661 ms | 8.45× |
| GEMM | 127.107 ms | 2941.001 ms | 2941.001 ms | 143.449 ms | 448.931 ms | 184.302 ms | 101.690 ms | 448.712 ms | 2144.178 ms | 91.595 ms | 444.340 ms | 1853.748 ms | 568.026 ms | 460.846 ms | 1348.429 ms | 819.236 ms | 1348.429 ms | 539.565 ms | 899.289 ms | 532.020 ms | 576.470 ms | +2813.893 ms | 23.14× |
| Elementwise / Norm | 98.697 ms | 96.290 ms | 96.290 ms | 98.697 ms | 117.847 ms | 98.697 ms | 49.349 ms | 117.847 ms | 74.488 ms | 49.349 ms | 82.248 ms | 456.932 ms | 246.743 ms | 247.207 ms | 391.656 ms | 293.742 ms | 391.656 ms | 219.327 ms | 164.495 ms | 116.114 ms | 116.114 ms | -2.407 ms | 0.98× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.0**,`gb300` = **0.4**,后者高 **14.23×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- **TTFT SLO 限制**:在 bs=1 时 TTFT 已 = **32034.65 ms**,逼近 SLO,再加 batch 会超标。  此时显存只占 75.3 / 141 GiB,HBM 还有富余 → **瓶颈不在显存,而在延时**。

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `gb300` ms(占比) |
|---|---|---|
| MoE 计算 | 6137.740  (41.0%) | 242.236  (9.6%) |
| Attention | 4262.320  (28.4%) | 504.659  (20.0%) |
| GEMM | 2941.001  (19.6%) | 127.107  (5.0%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1548.016  (10.3%) | 1548.016  (61.4%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **6137.74 ms**,占 41%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 5.000e+15,`gb300` = 2.960e+14(差 **0.06×**)。  若 `h20` 拥有 `gb300` 的 tc_flops,这段延时会降到 ≈ 103678.05 ms(省 -97540.31 ms),TTFT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **4262.32 ms**,占 28%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 5.000e+15,`gb300` = 2.960e+14(差 **0.06×**)。  若 `h20` 拥有 `gb300` 的 tc_flops,这段延时会降到 ≈ 71998.65 ms(省 -67736.33 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **2941.00 ms**,占 20%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 5.000e+15,`gb300` = 2.960e+14(差 **0.06×**)。  若 `h20` 拥有 `gb300` 的 tc_flops,这段延时会降到 ≈ 49679.06 ms(省 -46738.06 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4539.351 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1804672.0** |
| prefill tokens/s(单 prefill worker) | 1804672.0 |
| seq/s(请求速率) | 28.198 |
| seq/s/gpu | 0.4410 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.441 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 11.47 |
| 激活 activations | 62.89 |
| NCCL / 其他       | 4.20 |
| **合计**          | **85.19** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 4539.351 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2414.346 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 230.589 ms |
| MFU(Σ sol_math / 每步实测) | 95.78% |
| MBU(Σ sol_mem / 每步实测)  | 9.15% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 11.47 |
| 激活 activations  | 62.89 |
| NCCL / 其他        | 4.20 |
| **合计**           | **85.19** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1548.016 | 61.4% | 1 |
| Attention | 504.659 | 20.0% | 5 |
| MoE 计算 | 242.236 | 9.6% | 1 |
| GEMM | 127.107 | 5.0% | 3 |
| Elementwise / Norm | 98.697 | 3.9% | 3 |
| **合计** | **2520.715** | 100.0% | 13 |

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

## TTFT SLO 扫描:`h20` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 32034.648 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 14889.076 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 315.002 ms |
| MFU(Σ sol_math / 每步实测) | 99.36% |
| MBU(Σ sol_mem / 每步实测)  | 2.10% |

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
| MoE 计算 | 6137.740 | 41.0% | 1 |
| Attention | 4262.320 | 28.4% | 5 |
| GEMM | 2941.001 | 19.6% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1548.016 | 10.3% | 1 |
| Elementwise / Norm | 96.290 | 0.6% | 3 |
| **合计** | **14985.367** | 100.0% | 13 |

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


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 32034.648 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 14889.076 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 315.002 ms |
| MFU(Σ sol_math / 每步实测) | 99.36% |
| MBU(Σ sol_mem / 每步实测)  | 2.10% |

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
| MoE 计算 | 6137.740 | 41.0% | 1 |
| Attention | 4262.320 | 28.4% | 5 |
| GEMM | 2941.001 | 19.6% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1548.016 | 10.3% | 1 |
| Elementwise / Norm | 96.290 | 0.6% | 3 |
| **合计** | **14985.367** | 100.0% | 13 |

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

# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4870.663 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **210240.0** |
| prefill tokens/s(单 prefill worker) | 210240.0 |
| seq/s(请求速率) | 3.285 |
| seq/s/gpu | 0.4110 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.411 |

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

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 4870.663 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2521.927 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 232.335 ms |
| MFU(Σ sol_math / 每步实测) | 95.97% |
| MBU(Σ sol_mem / 每步实测)  | 8.84% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1548.016 | 58.9% | 1 |
| Attention | 560.732 | 21.3% | 5 |
| MoE 计算 | 276.841 | 10.5% | 1 |
| GEMM | 143.449 | 5.5% | 3 |
| Elementwise / Norm | 98.697 | 3.8% | 3 |
| **合计** | **2627.735** | 100.0% | 13 |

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


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 6222.484 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3544.453 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 385.525 ms |
| MFU(Σ sol_math / 每步实测) | 96.55% |
| MBU(Σ sol_mem / 每步实测)  | 10.50% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1548.016 | 42.2% | 1 |
| MoE 计算 | 918.489 | 25.0% | 1 |
| Attention | 637.840 | 17.4% | 5 |
| GEMM | 448.931 | 12.2% | 3 |
| Elementwise / Norm | 117.847 | 3.2% | 3 |
| **合计** | **3671.123** | 100.0% | 13 |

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


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4717.664 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1736448.0** |
| prefill tokens/s(单 prefill worker) | 1736448.0 |
| seq/s(请求速率) | 27.132 |
| seq/s/gpu | 0.4240 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.424 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 11.47 |
| 激活 activations | 62.89 |
| NCCL / 其他       | 4.20 |
| **合计**          | **85.19** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 4717.664 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2592.659 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 230.589 ms |
| MFU(Σ sol_math / 每步实测) | 96.06% |
| MBU(Σ sol_mem / 每步实测)  | 8.54% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 11.47 |
| 激活 activations  | 62.89 |
| NCCL / 其他        | 4.20 |
| **合计**           | **85.19** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1548.016 | 57.4% | 1 |
| Attention | 504.659 | 18.7% | 5 |
| MoE 计算 | 363.354 | 13.5% | 1 |
| GEMM | 184.302 | 6.8% | 3 |
| Elementwise / Norm | 98.697 | 3.7% | 3 |
| **合计** | **2699.028** | 100.0% | 13 |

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

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2529.680 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **202368.0** |
| prefill tokens/s(单 prefill worker) | 202368.0 |
| seq/s(请求速率) | 3.162 |
| seq/s/gpu | 0.3950 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.395 |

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
| TTFT(单请求 prefill) | 2529.680 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1355.305 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 117.407 ms |
| MFU(Σ sol_math / 每步实测) | 96.24% |
| MBU(Σ sol_mem / 每步实测)  | 8.34% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 774.948 | 55.0% | 1 |
| Attention | 280.366 | 19.9% | 5 |
| MoE 计算 | 201.863 | 14.3% | 1 |
| GEMM | 101.690 | 7.2% | 3 |
| Elementwise / Norm | 49.349 | 3.5% | 3 |
| **合计** | **1408.216** | 100.0% | 13 |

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


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 8152.859 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5476.117 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 385.525 ms |
| MFU(Σ sol_math / 每步实测) | 97.74% |
| MBU(Σ sol_mem / 每步实测)  | 6.88% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3480.685 | 62.1% | 1 |
| MoE 计算 | 918.025 | 16.4% | 1 |
| Attention | 637.517 | 11.4% | 5 |
| GEMM | 448.712 | 8.0% | 3 |
| Elementwise / Norm | 117.847 | 2.1% | 3 |
| **合计** | **5602.787** | 100.0% | 13 |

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


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 24118.706 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11614.200 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 243.681 ms |
| MFU(Σ sol_math / 每步实测) | 99.36% |
| MBU(Σ sol_mem / 每步实测)  | 2.08% |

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
| MoE 计算 | 4474.806 | 38.3% | 1 |
| Attention | 3107.504 | 26.6% | 5 |
| GEMM | 2144.178 | 18.3% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1887.712 | 16.1% | 1 |
| Elementwise / Norm | 74.488 | 0.6% | 3 |
| **合计** | **11688.688** | 100.0% | 13 |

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


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3148.504 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **162624.0** |
| prefill tokens/s(单 prefill worker) | 162624.0 |
| seq/s(请求速率) | 2.541 |
| seq/s/gpu | 0.3180 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.318 |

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
| TTFT(单请求 prefill) | 3148.504 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2092.596 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 117.407 ms |
| MFU(Σ sol_math / 每步实测) | 97.52% |
| MBU(Σ sol_mem / 每步实测)  | 5.47% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1573.699 | 73.3% | 1 |
| Attention | 250.675 | 11.7% | 5 |
| MoE 计算 | 180.486 | 8.4% | 1 |
| GEMM | 91.595 | 4.3% | 3 |
| Elementwise / Norm | 49.349 | 2.3% | 3 |
| **合计** | **2145.803** | 100.0% | 13 |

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


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 6182.292 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3544.453 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 269.064 ms |
| MFU(Σ sol_math / 每步实测) | 97.62% |
| MBU(Σ sol_mem / 每步实测)  | 7.41% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1548.016 | 42.6% | 1 |
| MoE 计算 | 918.489 | 25.3% | 1 |
| Attention | 637.840 | 17.6% | 5 |
| GEMM | 444.340 | 12.2% | 3 |
| Elementwise / Norm | 82.248 | 2.3% | 3 |
| **合计** | **3630.932** | 100.0% | 13 |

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
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 47140.930 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 36093.731 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1494.800 ms |
| MFU(Σ sol_math / 每步实测) | 98.66% |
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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 27832.321 | 76.1% | 1 |
| MoE 计算 | 3800.776 | 10.4% | 1 |
| Attention | 2639.429 | 7.2% | 5 |
| GEMM | 1853.748 | 5.1% | 3 |
| Elementwise / Norm | 456.932 | 1.2% | 3 |
| **合计** | **36583.206** | 100.0% | 13 |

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


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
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
| TTFT(单请求 prefill) | 15469.780 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8897.814 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 597.017 ms |
| MFU(Σ sol_math / 每步实测) | 97.12% |
| MBU(Σ sol_mem / 每步实测)  | 6.52% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5634.231 | 61.5% | 1 |
| Attention | 1577.059 | 17.2% | 5 |
| MoE 计算 | 1135.482 | 12.4% | 1 |
| GEMM | 568.026 | 6.2% | 3 |
| Elementwise / Norm | 246.743 | 2.7% | 3 |
| **合计** | **9161.541** | 100.0% | 13 |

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

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 22421.579 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 17109.372 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 588.140 ms |
| MFU(Σ sol_math / 每步实测) | 98.47% |
| MBU(Σ sol_mem / 每步实测)  | 3.38% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14496.901 | 83.4% | 1 |
| Attention | 1261.647 | 7.3% | 5 |
| MoE 计算 | 908.386 | 5.2% | 1 |
| GEMM | 460.846 | 2.7% | 3 |
| Elementwise / Norm | 247.207 | 1.4% | 3 |
| **合计** | **17374.986** | 100.0% | 13 |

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


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 38882.572 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 30824.728 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1281.257 ms |
| MFU(Σ sol_math / 每步实测) | 98.65% |
| MBU(Σ sol_mem / 每步实测)  | 4.10% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 24850.488 | 79.5% | 1 |
| MoE 计算 | 2748.519 | 8.8% | 1 |
| Attention | 1908.695 | 6.1% | 5 |
| GEMM | 1348.429 | 4.3% | 3 |
| Elementwise / Norm | 391.656 | 1.3% | 3 |
| **合计** | **31247.786** | 100.0% | 13 |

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

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 28754.912 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 19253.971 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 698.854 ms |
| MFU(Σ sol_math / 每步实测) | 98.42% |
| MBU(Σ sol_mem / 每步实测)  | 3.57% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14496.901 | 74.1% | 1 |
| Attention | 2298.082 | 11.7% | 5 |
| MoE 计算 | 1654.619 | 8.5% | 1 |
| GEMM | 819.236 | 4.2% | 3 |
| Elementwise / Norm | 293.742 | 1.5% | 3 |
| **合计** | **19562.579** | 100.0% | 13 |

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


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 38882.572 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 30824.728 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1281.257 ms |
| MFU(Σ sol_math / 每步实测) | 98.65% |
| MBU(Σ sol_mem / 每步实测)  | 4.10% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 24850.488 | 79.5% | 1 |
| MoE 计算 | 2748.519 | 8.8% | 1 |
| Attention | 1908.695 | 6.1% | 5 |
| GEMM | 1348.429 | 4.3% | 3 |
| Elementwise / Norm | 391.656 | 1.3% | 3 |
| **合计** | **31247.786** | 100.0% | 13 |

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


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 23866.224 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 17611.477 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 521.811 ms |
| MFU(Σ sol_math / 每步实测) | 98.70% |
| MBU(Σ sol_mem / 每步实测)  | 2.92% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14496.901 | 81.2% | 1 |
| Attention | 1505.545 | 8.4% | 5 |
| MoE 计算 | 1082.700 | 6.1% | 1 |
| GEMM | 539.565 | 3.0% | 3 |
| Elementwise / Norm | 219.327 | 1.2% | 3 |
| **合计** | **17844.039** | 100.0% | 13 |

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


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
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
| TTFT(单请求 prefill) | 17502.869 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7060.189 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 385.537 ms |
| MFU(Σ sol_math / 每步实测) | 97.72% |
| MBU(Σ sol_mem / 每步实测)  | 5.34% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **48.00** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2569.545 | 35.6% | 5 |
| MoE 计算 | 1850.072 | 25.6% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1741.283 | 24.1% | 1 |
| GEMM | 899.289 | 12.4% | 3 |
| Elementwise / Norm | 164.495 | 2.3% | 3 |
| **合计** | **7224.684** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `tc_flops_fp8` | `491,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |
| `interconnect_topology` | `icn_switch` |
| `alltoall_bw_intra_Bps` | `400,000,000,000` |
| `inter_bw_Bps` | `400000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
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
| TTFT(单请求 prefill) | 10214.440 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4018.098 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 272.144 ms |
| MFU(Σ sol_math / 每步实测) | 97.19% |
| MBU(Σ sol_mem / 每步实测)  | 6.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **48.00** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1520.056 | 36.8% | 5 |
| MoE 计算 | 1094.440 | 26.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 871.581 | 21.1% | 1 |
| GEMM | 532.020 | 12.9% | 3 |
| Elementwise / Norm | 116.114 | 2.8% | 3 |
| **合计** | **4134.212** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `tc_flops_fp8` | `830,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |
| `interconnect_topology` | `icn_switch` |
| `alltoall_bw_intra_Bps` | `800,000,000,000` |
| `inter_bw_Bps` | `800000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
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
| TTFT(单请求 prefill) | 10985.343 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4280.992 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 272.144 ms |
| MFU(Σ sol_math / 每步实测) | 97.36% |
| MBU(Σ sol_mem / 每步实测)  | 6.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **48.00** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1647.058 | 37.5% | 5 |
| MoE 计算 | 1185.882 | 27.0% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 871.581 | 19.8% | 1 |
| GEMM | 576.470 | 13.1% | 3 |
| Elementwise / Norm | 116.114 | 2.6% | 3 |
| **合计** | **4397.106** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `tc_flops_fp8` | `766,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |
| `interconnect_topology` | `icn_switch` |
| `alltoall_bw_intra_Bps` | `800,000,000,000` |
| `inter_bw_Bps` | `800000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | h800_sxm | gb300 | ascend_950pr | h100_sxm | rtx4090_48gb | rtx_pro_5000 | mi355x | h200_sxm | mi308x | ppu_m890l | rtx4090 | ppu_m890p | ppu_m530 | rtx5090 | rtx_pro_6000 | l20 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 180 GiB | 288 GiB | 185 GiB | 80 GiB | 278 GiB | 128 GiB | 80 GiB | 48 GiB | 72 GiB | 288 GiB | 141 GiB | 192 GiB | 96 GiB | 24 GiB | 144 GiB | 64 GiB | 32 GiB | 96 GiB | 48 GiB | h20_96gb=0.68×, b200_sxm=1.28×, b300_sxm=2.04×, gb200=1.31×, h800_sxm=0.57×, gb300=1.97×, ascend_950pr=0.91×, h100_sxm=0.57×, rtx4090_48gb=0.34×, rtx_pro_5000=0.51×, mi355x=2.04×, h200_sxm=1.00×, mi308x=1.36×, ppu_m890l=0.68×, rtx4090=0.17×, ppu_m890p=1.02×, ppu_m530=0.45×, rtx5090=0.23×, rtx_pro_6000=0.68×, l20=0.34× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 1.6 TB/s | 3.4 TB/s | 1.0 TB/s | 1.3 TB/s | 8.0 TB/s | 4.8 TB/s | 5.3 TB/s | 3.4 TB/s | 1.0 TB/s | 3.4 TB/s | 2.4 TB/s | 1.8 TB/s | 1.6 TB/s | 0.9 TB/s | h20_96gb=1.00×, b200_sxm=1.95×, b300_sxm=1.95×, gb200=1.95×, h800_sxm=0.82×, gb300=1.95×, ascend_950pr=0.39×, h100_sxm=0.82×, rtx4090_48gb=0.25×, rtx_pro_5000=0.33×, mi355x=1.95×, h200_sxm=1.17×, mi308x=1.29×, ppu_m890l=0.83×, rtx4090=0.25×, ppu_m890p=0.83×, ppu_m530=0.59×, rtx5090=0.44×, rtx_pro_6000=0.39×, l20=0.21× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 425 TFLOPS | 989 TFLOPS | 330 TFLOPS | 274 TFLOPS | 2517 TFLOPS | 989 TFLOPS | 203 TFLOPS | 383 TFLOPS | 330 TFLOPS | 415 TFLOPS | 246 TFLOPS | 419 TFLOPS | 468 TFLOPS | 239 TFLOPS | h20_96gb=1.00×, b200_sxm=15.20×, b300_sxm=15.20×, gb200=16.89×, h800_sxm=6.68×, gb300=16.89×, ascend_950pr=2.87×, h100_sxm=6.68×, rtx4090_48gb=2.23×, rtx_pro_5000=1.85×, mi355x=17.00×, h200_sxm=6.68×, mi308x=1.37×, ppu_m890l=2.59×, rtx4090=2.23×, ppu_m890p=2.80×, ppu_m530=1.66×, rtx5090=2.83×, rtx_pro_6000=3.16×, l20=1.61× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 1979 TFLOPS | 5000 TFLOPS | 800 TFLOPS | 1978 TFLOPS | 661 TFLOPS | 549 TFLOPS | 5033 TFLOPS | 1978 TFLOPS | 406 TFLOPS | 766 TFLOPS | 661 TFLOPS | 830 TFLOPS | 491 TFLOPS | 838 TFLOPS | 1000 TFLOPS | 478 TFLOPS | h20_96gb=1.00×, b200_sxm=15.20×, b300_sxm=15.20×, gb200=16.89×, h800_sxm=6.69×, gb300=16.89×, ascend_950pr=2.70×, h100_sxm=6.68×, rtx4090_48gb=2.23×, rtx_pro_5000=1.85×, mi355x=17.00×, h200_sxm=6.68×, mi308x=1.37×, ppu_m890l=2.59×, rtx4090=2.23×, ppu_m890p=2.80×, ppu_m530=1.66×, rtx5090=2.83×, rtx_pro_6000=3.38×, l20=1.61× |
| FP4 TFLOPS | — | — | 9000 TFLOPS | 13125 TFLOPS | 10000 TFLOPS | — | 15000 TFLOPS | 1600 TFLOPS | — | — | 1098 TFLOPS | 10066 TFLOPS | — | — | 1532 TFLOPS | — | 1660 TFLOPS | 982 TFLOPS | 1678 TFLOPS | 2000 TFLOPS | — | h20_96gb=—, b200_sxm=—, b300_sxm=—, gb200=—, h800_sxm=—, gb300=—, ascend_950pr=—, h100_sxm=—, rtx4090_48gb=—, rtx_pro_5000=—, mi355x=—, h200_sxm=—, mi308x=—, ppu_m890l=—, rtx4090=—, ppu_m890p=—, ppu_m530=—, rtx5090=—, rtx_pro_6000=—, l20=— |
| TDP | 400 W | 500 W | 1000 W | 1400 W | 1200 W | 700 W | 1400 W | 600 W | 700 W | 450 W | 250 W | 750 W | 700 W | 650 W | 850 W | 450 W | 1000 W | 450 W | 575 W | 600 W | 275 W | h20_96gb=1.25×, b200_sxm=2.50×, b300_sxm=3.50×, gb200=3.00×, h800_sxm=1.75×, gb300=3.50×, ascend_950pr=1.50×, h100_sxm=1.75×, rtx4090_48gb=1.12×, rtx_pro_5000=0.62×, mi355x=1.88×, h200_sxm=1.75×, mi308x=1.62×, ppu_m890l=2.12×, rtx4090=1.12×, ppu_m890p=2.50×, ppu_m530=1.12×, rtx5090=1.44×, rtx_pro_6000=1.50×, l20=0.69× |
| SM 架构版本 | 90 | 90 | 100 | 103 | 100 | 90 | 103 | 0 | 90 | 89 | 100 | 0 | 90 | 0 | 0 | 89 | 0 | 0 | 100 | 100 | 89 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 64 | 64 | 8 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 200 GB/s | 900 GB/s | 150 GB/s | 450 GB/s | 28 GB/s | 48 GB/s | 538 GB/s | 450 GB/s | 448 GB/s | 800 GB/s | 28 GB/s | 800 GB/s | 400 GB/s | 48 GB/s | 48 GB/s | 25 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb200=2.00×, h800_sxm=0.44×, gb300=2.00×, ascend_950pr=0.33×, h100_sxm=1.00×, rtx4090_48gb=0.06×, rtx_pro_5000=0.11×, mi355x=1.19×, h200_sxm=1.00×, mi308x=1.00×, ppu_m890l=1.78×, rtx4090=0.06×, ppu_m890p=1.78×, ppu_m530=0.89×, rtx5090=0.11×, rtx_pro_6000=0.11×, l20=0.06× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 100 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 800 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb200=18.00×, h800_sxm=1.00×, gb300=18.00×, ascend_950pr=1.00×, h100_sxm=1.00×, rtx4090_48gb=1.00×, rtx_pro_5000=1.00×, mi355x=1.00×, h200_sxm=1.00×, mi308x=1.00×, ppu_m890l=16.00×, rtx4090=1.00×, ppu_m890p=16.00×, ppu_m530=8.00×, rtx5090=1.00×, rtx_pro_6000=1.00×, l20=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | pcie | pcie | fullmesh | nvswitch | fullmesh | icn_switch | pcie | icn_switch | icn_switch | pcie | pcie | pcie | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb200=1.00×, h800_sxm=1.00×, gb300=1.00×, ascend_950pr=1.00×, h100_sxm=1.00×, rtx4090_48gb=0.50×, rtx_pro_5000=1.00×, mi355x=1.00×, h200_sxm=1.00×, mi308x=1.00×, ppu_m890l=2.00×, rtx4090=0.50×, ppu_m890p=2.00×, ppu_m530=2.00×, rtx5090=1.00×, rtx_pro_6000=1.00×, l20=0.50× |

## 端到端对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | h800_sxm | gb300 | ascend_950pr | h100_sxm | rtx4090_48gb | rtx_pro_5000 | mi355x | h200_sxm | mi308x | ppu_m890l | rtx4090 | ppu_m890p | ppu_m530 | rtx5090 | rtx_pro_6000 | l20 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **4** | **4** | **37** | **39** | **38** | **8** | **40** | **5** | **15** | **1** | **2** | **21** | **15** | **5** | **16** | **1** | **16** | **9** | **2** | **2** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 32 | 32 | 296 | 312 | 2432 | 64 | 2560 | 20 | 120 | 8 | 16 | 168 | 120 | 40 | 1024 | 8 | 1024 | 576 | 16 | 16 | 8 | — |
| TTFT | 4203.307 ms | 4203.307 ms | 4941.256 ms | 4923.331 ms | 4951.677 ms | 4580.762 ms | 4933.254 ms | 4546.830 ms | 4959.053 ms | 3527.528 ms | 4213.947 ms | 4832.775 ms | 4911.952 ms | 4307.113 ms | 4953.382 ms | 3527.528 ms | 4717.370 ms | 4766.485 ms | 4018.108 ms | 3966.588 ms | 4050.380 ms | h20_96gb=1.00×, b200_sxm=1.18×, b300_sxm=1.17×, gb200=1.18×, h800_sxm=1.09×, gb300=1.17×, ascend_950pr=1.08×, h100_sxm=1.18×, rtx4090_48gb=0.84×, rtx_pro_5000=1.00×, mi355x=1.15×, h200_sxm=1.17×, mi308x=1.02×, ppu_m890l=1.18×, rtx4090=0.84×, ppu_m890p=1.12×, ppu_m530=1.13×, rtx5090=0.96×, rtx_pro_6000=0.94×, l20=0.96×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20_96gb=—, b200_sxm=—, b300_sxm=—, gb200=—, h800_sxm=—, gb300=—, ascend_950pr=—, h100_sxm=—, rtx4090_48gb=—, rtx_pro_5000=—, mi355x=—, h200_sxm=—, mi308x=—, ppu_m890l=—, rtx4090=—, ppu_m890p=—, ppu_m530=—, rtx5090=—, rtx_pro_6000=—, l20=—  (越低越好) |
| tokens/s/gpu | 0.952 | 0.952 | 7.488 | 7.921 | 7.674 | 1.746 | 8.108 | 1.100 | 3.025 | 0.283 | 0.475 | 4.345 | 3.054 | 1.161 | 3.230 | 0.283 | 3.392 | 1.888 | 0.498 | 0.504 | 0.247 | h20_96gb=1.00×, b200_sxm=7.87×, b300_sxm=8.32×, gb200=8.06×, h800_sxm=1.83×, gb300=8.52×, ascend_950pr=1.16×, h100_sxm=3.18×, rtx4090_48gb=0.30×, rtx_pro_5000=0.50×, mi355x=4.56×, h200_sxm=3.21×, mi308x=1.22×, ppu_m890l=3.39×, rtx4090=0.30×, ppu_m890p=3.56×, ppu_m530=1.98×, rtx5090=0.52×, rtx_pro_6000=0.53×, l20=0.26×  (越高越好) |
| Σ sol_math(SDK 口径) | 2724.698 ms | 2724.698 ms | 2523.851 ms | 2432.507 ms | 2516.603 ms | 2440.162 ms | 2426.066 ms | 2319.831 ms | 2762.441 ms | 1816.470 ms | 2139.085 ms | 2437.497 ms | 2762.441 ms | 2720.328 ms | 2736.875 ms | 1816.470 ms | 2593.045 ms | 2617.145 ms | 2026.649 ms | 1992.467 ms | 2102.967 ms | h20_96gb=1.00×, b200_sxm=0.93×, b300_sxm=0.89×, gb200=0.92×, h800_sxm=0.90×, gb300=0.89×, ascend_950pr=0.85×, h100_sxm=1.01×, rtx4090_48gb=0.67×, rtx_pro_5000=0.79×, mi355x=0.89×, h200_sxm=1.01×, mi308x=1.00×, ppu_m890l=1.00×, rtx4090=0.67×, ppu_m890p=0.95×, ppu_m530=0.96×, rtx5090=0.74×, rtx_pro_6000=0.73×, l20=0.77×  (越低越好) |
| Σ sol_mem(SDK 口径) | 85.187 ms | 85.187 ms | 268.250 ms | 282.616 ms | 273.687 ms | 198.014 ms | 288.053 ms | 201.953 ms | 362.086 ms | 112.806 ms | 100.272 ms | 153.322 ms | 252.706 ms | 80.715 ms | 272.144 ms | 112.806 ms | 272.144 ms | 217.934 ms | 74.869 ms | 84.386 ms | 131.607 ms | h20_96gb=1.00×, b200_sxm=3.15×, b300_sxm=3.32×, gb200=3.21×, h800_sxm=2.32×, gb300=3.38×, ascend_950pr=2.37×, h100_sxm=4.25×, rtx4090_48gb=1.32×, rtx_pro_5000=1.18×, mi355x=1.80×, h200_sxm=2.97×, mi308x=0.95×, ppu_m890l=3.19×, rtx4090=1.32×, ppu_m890p=3.19×, ppu_m530=2.56×, rtx5090=0.88×, rtx_pro_6000=0.99×, l20=1.54×  (越低越好) |
| MFU | 72.55 % | 72.55 % | 54.07 % | 52.48 % | 53.56 % | 54.90 % | 51.98 % | 53.48 % | 58.70 % | 52.28 % | 52.29 % | 51.95 % | 59.29 % | 69.77 % | 64.19 % | 52.28 % | 63.55 % | 62.90 % | 51.49 % | 51.12 % | 52.86 % | h20_96gb=1.00×, b200_sxm=0.75×, b300_sxm=0.72×, gb200=0.74×, h800_sxm=0.76×, gb300=0.72×, ascend_950pr=0.74×, h100_sxm=0.81×, rtx4090_48gb=0.72×, rtx_pro_5000=0.72×, mi355x=0.72×, h200_sxm=0.82×, mi308x=0.96×, ppu_m890l=0.88×, rtx4090=0.72×, ppu_m890p=0.88×, ppu_m530=0.87×, rtx5090=0.71×, rtx_pro_6000=0.70×, l20=0.73×  (越高越好) |
| MBU | 2.27 % | 2.27 % | 5.75 % | 6.10 % | 5.83 % | 4.46 % | 6.17 % | 4.66 % | 7.69 % | 3.25 % | 2.45 % | 3.27 % | 5.42 % | 2.07 % | 6.38 % | 3.25 % | 6.67 % | 5.24 % | 1.90 % | 2.17 % | 3.31 % | h20_96gb=1.00×, b200_sxm=2.53×, b300_sxm=2.69×, gb200=2.57×, h800_sxm=1.96×, gb300=2.72×, ascend_950pr=2.05×, h100_sxm=3.39×, rtx4090_48gb=1.43×, rtx_pro_5000=1.08×, mi355x=1.44×, h200_sxm=2.39×, mi308x=0.91×, ppu_m890l=2.81×, rtx4090=1.43×, ppu_m890p=2.94×, ppu_m530=2.31×, rtx5090=0.84×, rtx_pro_6000=0.95×, l20=1.46×  (越高越好) |
| 显存合计 / 容量 | 47.4 / 141 GiB (✅) | 47.4 / 96 GiB (✅) | 109.8 / 180 GiB (✅) | 114.5 / 288 GiB (✅) | 99.1 / 185 GiB (✅) | 56.7 / 80 GiB (✅) | 103.8 / 278 GiB (✅) | 50.3 / 128 GiB (✅) | 73.0 / 80 GiB (✅) | 40.5 / 48 GiB (✅) | 28.5 / 72 GiB (✅) | 72.6 / 288 GiB (✅) | 73.0 / 141 GiB (✅) | 49.8 / 192 GiB (✅) | 48.0 / 96 GiB (✅) | 40.5 / 24 GiB (❌ OOM) | 48.0 / 144 GiB (✅) | 31.7 / 64 GiB (✅) | 28.5 / 32 GiB (✅) | 28.5 / 96 GiB (✅) | 40.5 / 48 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | h800_sxm | gb300 | ascend_950pr | h100_sxm | rtx4090_48gb | rtx_pro_5000 | mi355x | h200_sxm | mi308x | ppu_m890l | rtx4090 | ppu_m890p | ppu_m530 | rtx5090 | rtx_pro_6000 | l20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | max_bs=4  TPOT=4203.31ms  tok/s/gpu=30452.0 | — | max_bs=4  TPOT=4203.31ms  tok/s/gpu=30452.0 | — | — | max_bs=37  TPOT=4941.26ms  tok/s/gpu=239616.0 | max_bs=39  TPOT=4923.33ms  tok/s/gpu=253488.0 | max_bs=38  TPOT=4951.68ms  tok/s/gpu=1964588.0 | max_bs=8  TPOT=4580.76ms  tok/s/gpu=55884.0 | max_bs=40  TPOT=4933.25ms  tok/s/gpu=2075708.0 | max_bs=5  TPOT=4546.83ms  tok/s/gpu=17596.0 | max_bs=15  TPOT=4959.05ms  tok/s/gpu=96792.0 | max_bs=1  TPOT=3527.53ms  tok/s/gpu=9072.0 | max_bs=2  TPOT=4213.95ms  tok/s/gpu=15188.0 | max_bs=21  TPOT=4832.77ms  tok/s/gpu=139052.0 | max_bs=15  TPOT=4911.95ms  tok/s/gpu=97720.0 | max_bs=5  TPOT=4307.11ms  tok/s/gpu=37148.0 | max_bs=16  TPOT=4953.38ms  tok/s/gpu=826908.0 | — | max_bs=16  TPOT=4717.37ms  tok/s/gpu=868280.0 | max_bs=9  TPOT=4766.48ms  tok/s/gpu=483376.0 | max_bs=2  TPOT=4018.11ms  tok/s/gpu=15928.0 | max_bs=2  TPOT=3966.59ms  tok/s/gpu=16136.0 | max_bs=1  TPOT=4050.38ms  tok/s/gpu=7900.0 |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | h800_sxm | gb300 | ascend_950pr | h100_sxm | rtx4090_48gb | rtx_pro_5000 | mi355x | h200_sxm | mi308x | ppu_m890l | rtx4090 | ppu_m890p | ppu_m530 | rtx5090 | rtx_pro_6000 | l20 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 776.828 ms | 776.828 ms | 3579.199 ms | 3772.466 ms | 3675.832 ms | 3482.565 ms | 3869.099 ms | 3523.979 ms | 2902.764 ms | 3109.836 ms | 3627.515 ms | 4129.785 ms | 2902.764 ms | 1182.405 ms | 1743.163 ms | 3109.836 ms | 1743.163 ms | 1960.588 ms | 3627.515 ms | 3627.515 ms | 3482.565 ms | 0.000 ms | 1.00× |
| MoE 计算 | 1918.044 ms | 1918.044 ms | 583.512 ms | 421.750 ms | 539.354 ms | 573.766 ms | 378.494 ms | 443.548 ms | 1076.354 ms | 214.728 ms | 258.534 ms | 296.110 ms | 1076.354 ms | 1747.971 ms | 1482.352 ms | 214.728 ms | 1368.051 ms | 1300.832 ms | 169.172 ms | 141.935 ms | 296.936 ms | 0.000 ms | 1.00× |
| GEMM | 919.063 ms | 919.063 ms | 293.926 ms | 218.532 ms | 273.570 ms | 280.464 ms | 198.601 ms | 221.938 ms | 526.094 ms | 105.931 ms | 128.086 ms | 150.268 ms | 520.712 ms | 837.569 ms | 720.588 ms | 105.931 ms | 665.025 ms | 632.312 ms | 84.837 ms | 72.075 ms | 144.958 ms | 0.000 ms | 1.00× |
| Attention | 111.224 ms | 111.224 ms | 67.762 ms | 71.412 ms | 62.651 ms | 33.430 ms | 65.936 ms | 51.563 ms | 62.515 ms | 12.653 ms | 30.149 ms | 34.498 ms | 62.515 ms | 101.381 ms | 171.794 ms | 12.653 ms | 158.565 ms | 150.785 ms | 19.830 ms | 16.654 ms | 17.410 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 30.658 ms | 30.658 ms | 143.215 ms | 150.926 ms | 147.071 ms | 74.222 ms | 154.781 ms | 96.951 ms | 138.669 ms | 31.165 ms | 46.464 ms | 81.530 ms | 96.951 ms | 29.664 ms | 145.710 ms | 31.165 ms | 145.710 ms | 116.228 ms | 34.837 ms | 39.193 ms | 36.265 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **1.0**,`h20_96gb` = **1.0**,后者高 **1.00×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `h20_96gb` ms(占比) |
|---|---|---|
| MoE 计算 | 1918.044  (51.1%) | 1918.044  (51.1%) |
| GEMM | 919.063  (24.5%) | 919.063  (24.5%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 776.828  (20.7%) | 776.828  (20.7%) |
| Attention | 111.224  (3.0%) | 111.224  (3.0%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **1918.04 ms**,占 51%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 1918.04 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **919.06 ms**,占 24%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 919.06 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **776.83 ms**,占 21%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 776.83 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4203.307 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **30452.0** |
| prefill tokens/s(单 prefill worker) | 30452.0 |
| seq/s(请求速率) | 7.613 |
| seq/s/gpu | 0.9520 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.952 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 1.43 |
| 激活 activations | 7.86 |
| NCCL / 其他       | 4.20 |
| **合计**          | **47.43** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=4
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
| TTFT(单请求 prefill) | 4203.307 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2724.698 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 85.187 ms |
| MFU(Σ sol_math / 每步实测) | 72.55% |
| MBU(Σ sol_mem / 每步实测)  | 2.27% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 1.43 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.43** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1918.044 | 51.1% | 1 |
| GEMM | 919.063 | 24.5% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 776.828 | 20.7% | 1 |
| Attention | 111.224 | 3.0% | 5 |
| Elementwise / Norm | 30.658 | 0.8% | 3 |
| **合计** | **3755.816** | 100.0% | 13 |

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


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4203.307 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **30452.0** |
| prefill tokens/s(单 prefill worker) | 30452.0 |
| seq/s(请求速率) | 7.613 |
| seq/s/gpu | 0.9520 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.952 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 1.43 |
| 激活 activations | 7.86 |
| NCCL / 其他       | 4.20 |
| **合计**          | **47.43** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=4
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
| TTFT(单请求 prefill) | 4203.307 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2724.698 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 85.187 ms |
| MFU(Σ sol_math / 每步实测) | 72.55% |
| MBU(Σ sol_mem / 每步实测)  | 2.27% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 1.43 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.43** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1918.044 | 51.1% | 1 |
| GEMM | 919.063 | 24.5% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 776.828 | 20.7% | 1 |
| Attention | 111.224 | 3.0% | 5 |
| Elementwise / Norm | 30.658 | 0.8% | 3 |
| **合计** | **3755.816** | 100.0% | 13 |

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


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**37**

### 在 max_bs=37 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4941.256 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **239616.0** |
| prefill tokens/s(单 prefill worker) | 239616.0 |
| seq/s(请求速率) | 59.904 |
| seq/s/gpu | 7.4880 |
| tokens/s/gpu(SDK 口径,仅首 token) | 7.488 |

### 在 max_bs=37 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 13.27 |
| 激活 activations | 72.72 |
| NCCL / 其他       | 4.20 |
| **合计**          | **109.82** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=37 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=37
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
| TTFT(单请求 prefill) | 4941.256 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 7.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2523.851 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 268.250 ms |
| MFU(Σ sol_math / 每步实测) | 54.07% |
| MBU(Σ sol_mem / 每步实测)  | 5.75% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 13.27 |
| 激活 activations  | 72.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **109.82** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3579.199 | 76.7% | 1 |
| MoE 计算 | 583.512 | 12.5% | 1 |
| GEMM | 293.926 | 6.3% | 3 |
| Elementwise / Norm | 143.215 | 3.1% | 3 |
| Attention | 67.762 | 1.5% | 5 |
| **合计** | **4667.614** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.787529` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796845` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796845` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**39**

### 在 max_bs=39 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4923.331 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **253488.0** |
| prefill tokens/s(单 prefill worker) | 253488.0 |
| seq/s(请求速率) | 63.372 |
| seq/s/gpu | 7.9210 |
| tokens/s/gpu(SDK 口径,仅首 token) | 7.921 |

### 在 max_bs=39 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 13.99 |
| 激活 activations | 76.65 |
| NCCL / 其他       | 4.20 |
| **合计**          | **114.47** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=39 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=39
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
| TTFT(单请求 prefill) | 4923.331 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 7.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2432.507 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 282.616 ms |
| MFU(Σ sol_math / 每步实测) | 52.48% |
| MBU(Σ sol_mem / 每步实测)  | 6.10% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 13.99 |
| 激活 activations  | 76.65 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.47** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3772.466 | 81.4% | 1 |
| MoE 计算 | 421.750 | 9.1% | 1 |
| GEMM | 218.532 | 4.7% | 3 |
| Elementwise / Norm | 150.926 | 3.3% | 3 |
| Attention | 71.412 | 1.5% | 5 |
| **合计** | **4635.086** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.788159` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797006` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797006` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**38**

### 在 max_bs=38 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4951.677 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1964588.0** |
| prefill tokens/s(单 prefill worker) | 1964588.0 |
| seq/s(请求速率) | 491.147 |
| seq/s/gpu | 7.6740 |
| tokens/s/gpu(SDK 口径,仅首 token) | 7.674 |

### 在 max_bs=38 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 13.63 |
| 激活 activations | 74.68 |
| NCCL / 其他       | 4.20 |
| **合计**          | **99.13** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=38 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=38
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
| TTFT(单请求 prefill) | 4951.677 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 7.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2516.603 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 273.687 ms |
| MFU(Σ sol_math / 每步实测) | 53.56% |
| MBU(Σ sol_mem / 每步实测)  | 5.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 13.63 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **99.13** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3675.832 | 78.2% | 1 |
| MoE 计算 | 539.354 | 11.5% | 1 |
| GEMM | 273.570 | 5.8% | 3 |
| Elementwise / Norm | 147.071 | 3.1% | 3 |
| Attention | 62.651 | 1.3% | 5 |
| **合计** | **4698.478** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.787852` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796928` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796928` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**8**

### 在 max_bs=8 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4580.762 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **55884.0** |
| prefill tokens/s(单 prefill worker) | 55884.0 |
| seq/s(请求速率) | 13.971 |
| seq/s/gpu | 1.7460 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.746 |

### 在 max_bs=8 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 2.87 |
| 激活 activations | 15.72 |
| NCCL / 其他       | 4.20 |
| **合计**          | **56.72** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=8 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=8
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
| TTFT(单请求 prefill) | 4580.762 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2440.162 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 198.014 ms |
| MFU(Σ sol_math / 每步实测) | 54.90% |
| MBU(Σ sol_mem / 每步实测)  | 4.46% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3482.565 | 78.4% | 1 |
| MoE 计算 | 573.766 | 12.9% | 1 |
| GEMM | 280.464 | 6.3% | 3 |
| Elementwise / Norm | 74.222 | 1.7% | 3 |
| Attention | 33.430 | 0.8% | 5 |
| **合计** | **4444.446** | 100.0% | 13 |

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

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**40**

### 在 max_bs=40 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4933.254 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **2075708.0** |
| prefill tokens/s(单 prefill worker) | 2075708.0 |
| seq/s(请求速率) | 518.927 |
| seq/s/gpu | 8.1080 |
| tokens/s/gpu(SDK 口径,仅首 token) | 8.108 |

### 在 max_bs=40 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 14.35 |
| 激活 activations | 78.61 |
| NCCL / 其他       | 4.20 |
| **合计**          | **103.78** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=40 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=40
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
| TTFT(单请求 prefill) | 4933.254 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 8.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2426.066 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 288.053 ms |
| MFU(Σ sol_math / 每步实测) | 51.98% |
| MBU(Σ sol_mem / 每步实测)  | 6.17% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 14.35 |
| 激活 activations  | 78.61 |
| NCCL / 其他        | 4.20 |
| **合计**           | **103.78** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3869.099 | 82.9% | 1 |
| MoE 计算 | 378.494 | 8.1% | 1 |
| GEMM | 198.601 | 4.3% | 3 |
| Elementwise / Norm | 154.781 | 3.3% | 3 |
| Attention | 65.936 | 1.4% | 5 |
| **合计** | **4666.912** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.78845` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797081` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797081` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4546.830 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **17596.0** |
| prefill tokens/s(单 prefill worker) | 17596.0 |
| seq/s(请求速率) | 4.399 |
| seq/s/gpu | 1.1000 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.100 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.50 |
| KV cache         | 1.79 |
| 激活 activations | 9.83 |
| NCCL / 其他       | 4.20 |
| **合计**          | **50.32** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=1, BS=5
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
| TTFT(单请求 prefill) | 4546.830 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2319.831 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 201.953 ms |
| MFU(Σ sol_math / 每步实测) | 53.48% |
| MBU(Σ sol_mem / 每步实测)  | 4.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.50 |
| KV cache          | 1.79 |
| 激活 activations  | 9.83 |
| NCCL / 其他        | 4.20 |
| **合计**           | **50.32** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3523.979 | 81.2% | 1 |
| MoE 计算 | 443.548 | 10.2% | 1 |
| GEMM | 221.938 | 5.1% | 3 |
| Elementwise / Norm | 96.951 | 2.2% | 3 |
| Attention | 51.563 | 1.2% | 5 |
| **合计** | **4337.979** | 100.0% | 13 |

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


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**15**

### 在 max_bs=15 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4959.053 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **96792.0** |
| prefill tokens/s(单 prefill worker) | 96792.0 |
| seq/s(请求速率) | 24.198 |
| seq/s/gpu | 3.0250 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.025 |

### 在 max_bs=15 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 5.38 |
| 激活 activations | 29.48 |
| NCCL / 其他       | 4.20 |
| **合计**          | **72.99** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=15 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=15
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
| TTFT(单请求 prefill) | 4959.053 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2762.441 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 362.086 ms |
| MFU(Σ sol_math / 每步实测) | 58.70% |
| MBU(Σ sol_mem / 每步实测)  | 7.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.38 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **72.99** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2902.764 | 61.7% | 1 |
| MoE 计算 | 1076.354 | 22.9% | 1 |
| GEMM | 526.094 | 11.2% | 3 |
| Elementwise / Norm | 138.669 | 2.9% | 3 |
| Attention | 62.515 | 1.3% | 5 |
| **合计** | **4706.397** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.787125` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796742` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00162693` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796742` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3527.528 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **9072.0** |
| prefill tokens/s(单 prefill worker) | 9072.0 |
| seq/s(请求速率) | 2.268 |
| seq/s/gpu | 0.2830 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.283 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 0.36 |
| 激活 activations | 1.97 |
| NCCL / 其他       | 4.20 |
| **合计**          | **40.45** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 3527.528 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1816.470 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 112.806 ms |
| MFU(Σ sol_math / 每步实测) | 52.28% |
| MBU(Σ sol_mem / 每步实测)  | 3.25% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 0.36 |
| 激活 activations  | 1.97 |
| NCCL / 其他        | 4.20 |
| **合计**           | **40.45** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3109.836 | 89.5% | 1 |
| MoE 计算 | 214.728 | 6.2% | 1 |
| GEMM | 105.931 | 3.0% | 3 |
| Elementwise / Norm | 31.165 | 0.9% | 3 |
| Attention | 12.653 | 0.4% | 5 |
| **合计** | **3474.313** | 100.0% | 13 |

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


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4213.947 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **15188.0** |
| prefill tokens/s(单 prefill worker) | 15188.0 |
| seq/s(请求速率) | 3.797 |
| seq/s/gpu | 0.4750 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.475 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 0.72 |
| 激活 activations | 3.93 |
| NCCL / 其他       | 4.20 |
| **合计**          | **28.48** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 4213.947 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2139.085 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 100.272 ms |
| MFU(Σ sol_math / 每步实测) | 52.29% |
| MBU(Σ sol_mem / 每步实测)  | 2.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 0.72 |
| 激活 activations  | 3.93 |
| NCCL / 其他        | 4.20 |
| **合计**           | **28.48** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3627.515 | 88.7% | 1 |
| MoE 计算 | 258.534 | 6.3% | 1 |
| GEMM | 128.086 | 3.1% | 3 |
| Elementwise / Norm | 46.464 | 1.1% | 3 |
| Attention | 30.149 | 0.7% | 5 |
| **合计** | **4090.749** | 100.0% | 13 |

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


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**21**

### 在 max_bs=21 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4832.775 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **139052.0** |
| prefill tokens/s(单 prefill worker) | 139052.0 |
| seq/s(请求速率) | 34.763 |
| seq/s/gpu | 4.3450 |
| tokens/s/gpu(SDK 口径,仅首 token) | 4.345 |

### 在 max_bs=21 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 7.53 |
| 激活 activations | 41.27 |
| NCCL / 其他       | 4.20 |
| **合计**          | **72.64** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=21 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=21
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
| TTFT(单请求 prefill) | 4832.775 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 4.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2437.497 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 153.322 ms |
| MFU(Σ sol_math / 每步实测) | 51.95% |
| MBU(Σ sol_mem / 每步实测)  | 3.27% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 7.53 |
| 激活 activations  | 41.27 |
| NCCL / 其他        | 4.20 |
| **合计**           | **72.64** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4129.785 | 88.0% | 1 |
| MoE 计算 | 296.110 | 6.3% | 1 |
| GEMM | 150.268 | 3.2% | 3 |
| Elementwise / Norm | 81.530 | 1.7% | 3 |
| Attention | 34.498 | 0.7% | 5 |
| **合计** | **4692.189** | 100.0% | 13 |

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


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**15**

### 在 max_bs=15 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4911.952 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **97720.0** |
| prefill tokens/s(单 prefill worker) | 97720.0 |
| seq/s(请求速率) | 24.430 |
| seq/s/gpu | 3.0540 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.054 |

### 在 max_bs=15 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 5.38 |
| 激活 activations | 29.48 |
| NCCL / 其他       | 4.20 |
| **合计**          | **72.99** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=15 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=15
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
| TTFT(单请求 prefill) | 4911.952 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2762.441 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 252.706 ms |
| MFU(Σ sol_math / 每步实测) | 59.29% |
| MBU(Σ sol_mem / 每步实测)  | 5.42% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.38 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **72.99** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2902.764 | 62.3% | 1 |
| MoE 计算 | 1076.354 | 23.1% | 1 |
| GEMM | 520.712 | 11.2% | 3 |
| Elementwise / Norm | 96.951 | 2.1% | 3 |
| Attention | 62.515 | 1.3% | 5 |
| **合计** | **4659.296** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.781679` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79534` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00113616` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.79534` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4307.113 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **37148.0** |
| prefill tokens/s(单 prefill worker) | 37148.0 |
| seq/s(请求速率) | 9.287 |
| seq/s/gpu | 1.1610 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.161 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 1.79 |
| 激活 activations | 9.83 |
| NCCL / 其他       | 4.20 |
| **合计**          | **49.75** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=5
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
| TTFT(单请求 prefill) | 4307.113 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2720.328 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 80.715 ms |
| MFU(Σ sol_math / 每步实测) | 69.77% |
| MBU(Σ sol_mem / 每步实测)  | 2.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 1.79 |
| 激活 activations  | 9.83 |
| NCCL / 其他        | 4.20 |
| **合计**           | **49.75** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1747.971 | 44.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1182.405 | 30.3% | 1 |
| GEMM | 837.569 | 21.5% | 3 |
| Attention | 101.381 | 2.6% | 5 |
| Elementwise / Norm | 29.664 | 0.8% | 3 |
| **合计** | **3898.991** | 100.0% | 13 |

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


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**16**

### 在 max_bs=16 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4953.382 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **826908.0** |
| prefill tokens/s(单 prefill worker) | 826908.0 |
| seq/s(请求速率) | 206.727 |
| seq/s/gpu | 3.2300 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.230 |

### 在 max_bs=16 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 5.74 |
| 激活 activations | 31.45 |
| NCCL / 其他       | 4.20 |
| **合计**          | **48.01** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=16 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=16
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
| TTFT(单请求 prefill) | 4953.382 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2736.875 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 272.144 ms |
| MFU(Σ sol_math / 每步实测) | 64.19% |
| MBU(Σ sol_mem / 每步实测)  | 6.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **48.01** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1743.163 | 40.9% | 1 |
| MoE 计算 | 1482.352 | 34.8% | 1 |
| GEMM | 720.588 | 16.9% | 3 |
| Attention | 171.794 | 4.0% | 5 |
| Elementwise / Norm | 145.710 | 3.4% | 3 |
| **合计** | **4263.607** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `tc_flops_fp8` | `766,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |
| `interconnect_topology` | `icn_switch` |
| `alltoall_bw_intra_Bps` | `800,000,000,000` |
| `inter_bw_Bps` | `800000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.78774` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796899` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00160306` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796899` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 3527.528 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1816.470 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 112.806 ms |
| MFU(Σ sol_math / 每步实测) | 52.28% |
| MBU(Σ sol_mem / 每步实测)  | 3.25% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3109.836 | 89.5% | 1 |
| MoE 计算 | 214.728 | 6.2% | 1 |
| GEMM | 105.931 | 3.0% | 3 |
| Elementwise / Norm | 31.165 | 0.9% | 3 |
| Attention | 12.653 | 0.4% | 5 |
| **合计** | **3474.313** | 100.0% | 13 |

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


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**16**

### 在 max_bs=16 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4717.370 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **868280.0** |
| prefill tokens/s(单 prefill worker) | 868280.0 |
| seq/s(请求速率) | 217.070 |
| seq/s/gpu | 3.3920 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.392 |

### 在 max_bs=16 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 5.74 |
| 激活 activations | 31.45 |
| NCCL / 其他       | 4.20 |
| **合计**          | **48.01** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=16 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=16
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
| TTFT(单请求 prefill) | 4717.370 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2593.045 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 272.144 ms |
| MFU(Σ sol_math / 每步实测) | 63.55% |
| MBU(Σ sol_mem / 每步实测)  | 6.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **48.01** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1743.163 | 42.7% | 1 |
| MoE 计算 | 1368.051 | 33.5% | 1 |
| GEMM | 665.025 | 16.3% | 3 |
| Attention | 158.565 | 3.9% | 5 |
| Elementwise / Norm | 145.710 | 3.6% | 3 |
| **合计** | **4080.513** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `tc_flops_fp8` | `830,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |
| `interconnect_topology` | `icn_switch` |
| `alltoall_bw_intra_Bps` | `800,000,000,000` |
| `inter_bw_Bps` | `800000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.78774` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796899` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00160306` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796899` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4766.485 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **483376.0** |
| prefill tokens/s(单 prefill worker) | 483376.0 |
| seq/s(请求速率) | 120.844 |
| seq/s/gpu | 1.8880 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.888 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 3.23 |
| 激活 activations | 17.69 |
| NCCL / 其他       | 4.20 |
| **合计**          | **31.74** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=9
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
| TTFT(单请求 prefill) | 4766.485 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2617.145 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 217.934 ms |
| MFU(Σ sol_math / 每步实测) | 62.90% |
| MBU(Σ sol_mem / 每步实测)  | 5.24% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 3.23 |
| 激活 activations  | 17.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **31.74** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1960.588 | 47.1% | 1 |
| MoE 计算 | 1300.832 | 31.3% | 1 |
| GEMM | 632.312 | 15.2% | 3 |
| Attention | 150.785 | 3.6% | 5 |
| Elementwise / Norm | 116.228 | 2.8% | 3 |
| **合计** | **4160.745** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `tc_flops_fp8` | `491,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |
| `interconnect_topology` | `icn_switch` |
| `alltoall_bw_intra_Bps` | `400,000,000,000` |
| `inter_bw_Bps` | `400000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.784674` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796113` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.0022691` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796113` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4018.108 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **15928.0** |
| prefill tokens/s(单 prefill worker) | 15928.0 |
| seq/s(请求速率) | 3.982 |
| seq/s/gpu | 0.4980 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.498 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 0.72 |
| 激活 activations | 3.93 |
| NCCL / 其他       | 4.20 |
| **合计**          | **28.48** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 4018.108 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2026.649 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 74.869 ms |
| MFU(Σ sol_math / 每步实测) | 51.49% |
| MBU(Σ sol_mem / 每步实测)  | 1.90% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 0.72 |
| 激活 activations  | 3.93 |
| NCCL / 其他        | 4.20 |
| **合计**           | **28.48** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3627.515 | 92.2% | 1 |
| MoE 计算 | 169.172 | 4.3% | 1 |
| GEMM | 84.837 | 2.2% | 3 |
| Elementwise / Norm | 34.837 | 0.9% | 3 |
| Attention | 19.830 | 0.5% | 5 |
| **合计** | **3936.191** | 100.0% | 13 |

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


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3966.588 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **16136.0** |
| prefill tokens/s(单 prefill worker) | 16136.0 |
| seq/s(请求速率) | 4.034 |
| seq/s/gpu | 0.5040 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.504 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 0.72 |
| 激活 activations | 3.93 |
| NCCL / 其他       | 4.20 |
| **合计**          | **28.48** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 3966.588 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1992.467 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 84.386 ms |
| MFU(Σ sol_math / 每步实测) | 51.12% |
| MBU(Σ sol_mem / 每步实测)  | 2.17% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 0.72 |
| 激活 activations  | 3.93 |
| NCCL / 其他        | 4.20 |
| **合计**           | **28.48** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3627.515 | 93.1% | 1 |
| MoE 计算 | 141.935 | 3.6% | 1 |
| GEMM | 72.075 | 1.8% | 3 |
| Elementwise / Norm | 39.193 | 1.0% | 3 |
| Attention | 16.654 | 0.4% | 5 |
| **合计** | **3897.372** | 100.0% | 13 |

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


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4050.380 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **7900.0** |
| prefill tokens/s(单 prefill worker) | 7900.0 |
| seq/s(请求速率) | 1.975 |
| seq/s/gpu | 0.2470 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.247 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 0.36 |
| 激活 activations | 1.97 |
| NCCL / 其他       | 4.20 |
| **合计**          | **40.45** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 4050.380 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2102.967 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 131.607 ms |
| MFU(Σ sol_math / 每步实测) | 52.86% |
| MBU(Σ sol_mem / 每步实测)  | 3.31% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 0.36 |
| 激活 activations  | 1.97 |
| NCCL / 其他        | 4.20 |
| **合计**           | **40.45** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3482.565 | 87.5% | 1 |
| MoE 计算 | 296.936 | 7.5% | 1 |
| GEMM | 144.958 | 3.6% | 3 |
| Elementwise / Norm | 36.265 | 0.9% | 3 |
| Attention | 17.410 | 0.4% | 5 |
| **合计** | **3978.134** | 100.0% | 13 |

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

# 系统对比总览

## 硬件规格对比

| 指标 | h100_sxm | h200_sxm | gb300 | h20_96gb | ascend_950pr | b200_sxm | gb200 | b300_sxm | mi355x | h20 | l20 | h800_sxm | rtx4090 | rtx4090_48gb | rtx_pro_5000 | mi308x | rtx_pro_6000 | ppu_m530 | ppu_m890l | ppu_m890p | rtx5090 | 对比(vs h100_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 80 GiB | 141 GiB | 278 GiB | 96 GiB | 128 GiB | 180 GiB | 185 GiB | 288 GiB | 288 GiB | 141 GiB | 48 GiB | 80 GiB | 24 GiB | 48 GiB | 72 GiB | 192 GiB | 96 GiB | 64 GiB | 96 GiB | 144 GiB | 32 GiB | h200_sxm=1.76×, gb300=3.47×, h20_96gb=1.20×, ascend_950pr=1.60×, b200_sxm=2.25×, gb200=2.31×, b300_sxm=3.60×, mi355x=3.60×, h20=1.76×, l20=0.60×, h800_sxm=1.00×, rtx4090=0.30×, rtx4090_48gb=0.60×, rtx_pro_5000=0.90×, mi308x=2.40×, rtx_pro_6000=1.20×, ppu_m530=0.80×, ppu_m890l=1.20×, ppu_m890p=1.80×, rtx5090=0.40× |
| HBM 带宽 | 3.4 TB/s | 4.8 TB/s | 8.0 TB/s | 4.1 TB/s | 1.6 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 4.1 TB/s | 0.9 TB/s | 3.4 TB/s | 1.0 TB/s | 1.0 TB/s | 1.3 TB/s | 5.3 TB/s | 1.6 TB/s | 2.4 TB/s | 3.4 TB/s | 3.4 TB/s | 1.8 TB/s | h200_sxm=1.43×, gb300=2.39×, h20_96gb=1.22×, ascend_950pr=0.48×, b200_sxm=2.39×, gb200=2.39×, b300_sxm=2.39×, mi355x=2.39×, h20=1.22×, l20=0.26×, h800_sxm=1.00×, rtx4090=0.30×, rtx4090_48gb=0.30×, rtx_pro_5000=0.40×, mi308x=1.58×, rtx_pro_6000=0.48×, ppu_m530=0.72×, ppu_m890l=1.01×, ppu_m890p=1.01×, rtx5090=0.54× |
| BF16/FP16 TFLOPS | 989 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 148 TFLOPS | 425 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 2517 TFLOPS | 148 TFLOPS | 239 TFLOPS | 989 TFLOPS | 330 TFLOPS | 330 TFLOPS | 274 TFLOPS | 203 TFLOPS | 468 TFLOPS | 246 TFLOPS | 383 TFLOPS | 415 TFLOPS | 419 TFLOPS | h200_sxm=1.00×, gb300=2.53×, h20_96gb=0.15×, ascend_950pr=0.43×, b200_sxm=2.28×, gb200=2.53×, b300_sxm=2.28×, mi355x=2.54×, h20=0.15×, l20=0.24×, h800_sxm=1.00×, rtx4090=0.33×, rtx4090_48gb=0.33×, rtx_pro_5000=0.28×, mi308x=0.21×, rtx_pro_6000=0.47×, ppu_m530=0.25×, ppu_m890l=0.39×, ppu_m890p=0.42×, rtx5090=0.42× |
| FP8 TFLOPS | 1978 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 296 TFLOPS | 800 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 5033 TFLOPS | 296 TFLOPS | 478 TFLOPS | 1979 TFLOPS | 661 TFLOPS | 661 TFLOPS | 549 TFLOPS | 406 TFLOPS | 1000 TFLOPS | 491 TFLOPS | 766 TFLOPS | 830 TFLOPS | 838 TFLOPS | h200_sxm=1.00×, gb300=2.53×, h20_96gb=0.15×, ascend_950pr=0.40×, b200_sxm=2.28×, gb200=2.53×, b300_sxm=2.28×, mi355x=2.54×, h20=0.15×, l20=0.24×, h800_sxm=1.00×, rtx4090=0.33×, rtx4090_48gb=0.33×, rtx_pro_5000=0.28×, mi308x=0.21×, rtx_pro_6000=0.51×, ppu_m530=0.25×, ppu_m890l=0.39×, ppu_m890p=0.42×, rtx5090=0.42× |
| FP4 TFLOPS | — | — | 15000 TFLOPS | — | 1600 TFLOPS | 9000 TFLOPS | 10000 TFLOPS | 13125 TFLOPS | 10066 TFLOPS | — | — | — | — | — | 1098 TFLOPS | — | 2000 TFLOPS | 982 TFLOPS | 1532 TFLOPS | 1660 TFLOPS | 1678 TFLOPS | h200_sxm=—, gb300=—, h20_96gb=—, ascend_950pr=—, b200_sxm=—, gb200=—, b300_sxm=—, mi355x=—, h20=—, l20=—, h800_sxm=—, rtx4090=—, rtx4090_48gb=—, rtx_pro_5000=—, mi308x=—, rtx_pro_6000=—, ppu_m530=—, ppu_m890l=—, ppu_m890p=—, rtx5090=— |
| TDP | 700 W | 700 W | 1400 W | 500 W | 600 W | 1000 W | 1200 W | 1400 W | 750 W | 400 W | 275 W | 700 W | 450 W | 450 W | 250 W | 650 W | 600 W | 450 W | 850 W | 1000 W | 575 W | h200_sxm=1.00×, gb300=2.00×, h20_96gb=0.71×, ascend_950pr=0.86×, b200_sxm=1.43×, gb200=1.71×, b300_sxm=2.00×, mi355x=1.07×, h20=0.57×, l20=0.39×, h800_sxm=1.00×, rtx4090=0.64×, rtx4090_48gb=0.64×, rtx_pro_5000=0.36×, mi308x=0.93×, rtx_pro_6000=0.86×, ppu_m530=0.64×, ppu_m890l=1.21×, ppu_m890p=1.43×, rtx5090=0.82× |
| SM 架构版本 | 90 | 90 | 103 | 90 | 0 | 100 | 100 | 103 | 0 | 90 | 89 | 90 | 89 | 89 | 100 | 0 | 100 | 0 | 0 | 0 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 8 | 4 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 64 | 64 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 150 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 538 GB/s | 450 GB/s | 25 GB/s | 200 GB/s | 28 GB/s | 28 GB/s | 48 GB/s | 448 GB/s | 48 GB/s | 400 GB/s | 800 GB/s | 800 GB/s | 48 GB/s | h200_sxm=1.00×, gb300=2.00×, h20_96gb=1.00×, ascend_950pr=0.33×, b200_sxm=2.00×, gb200=2.00×, b300_sxm=2.00×, mi355x=1.19×, h20=1.00×, l20=0.06×, h800_sxm=0.44×, rtx4090=0.06×, rtx4090_48gb=0.06×, rtx_pro_5000=0.11×, mi308x=1.00×, rtx_pro_6000=0.11×, ppu_m530=0.89×, ppu_m890l=1.78×, ppu_m890p=1.78×, rtx5090=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 800 GB/s | 800 GB/s | 50 GB/s | h200_sxm=1.00×, gb300=18.00×, h20_96gb=1.00×, ascend_950pr=1.00×, b200_sxm=2.00×, gb200=18.00×, b300_sxm=2.00×, mi355x=1.00×, h20=1.00×, l20=1.00×, h800_sxm=1.00×, rtx4090=1.00×, rtx4090_48gb=1.00×, rtx_pro_5000=1.00×, mi308x=1.00×, rtx_pro_6000=1.00×, ppu_m530=8.00×, ppu_m890l=16.00×, ppu_m890p=16.00×, rtx5090=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | pcie | nvswitch | pcie | pcie | pcie | fullmesh | pcie | icn_switch | icn_switch | icn_switch | pcie | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | h200_sxm=1.00×, gb300=1.00×, h20_96gb=1.00×, ascend_950pr=1.00×, b200_sxm=2.00×, gb200=1.00×, b300_sxm=2.00×, mi355x=1.00×, h20=1.00×, l20=0.50×, h800_sxm=1.00×, rtx4090=0.50×, rtx4090_48gb=0.50×, rtx_pro_5000=1.00×, mi308x=1.00×, rtx_pro_6000=1.00×, ppu_m530=2.00×, ppu_m890l=2.00×, ppu_m890p=2.00×, rtx5090=1.00× |

## 端到端对比

| 指标 | h100_sxm | h200_sxm | gb300 | h20_96gb | ascend_950pr | b200_sxm | gb200 | b300_sxm | mi355x | h20 | l20 | h800_sxm | rtx4090 | rtx4090_48gb | rtx_pro_5000 | mi308x | rtx_pro_6000 | ppu_m530 | ppu_m890l | ppu_m890p | rtx5090 | 对比(vs h100_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **3** | **1** | **1** | **3** | **3** | **3** | **2** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 8 | 192 | 8 | 4 | 24 | 192 | 24 | 16 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 64 | 64 | 8 | — |
| TTFT | 3811.332 ms | 3786.206 ms | 4343.105 ms | 16168.415 ms | 10144.892 ms | 4741.224 ms | 4510.273 ms | 4566.096 ms | 4597.954 ms | 16168.415 ms | 37157.046 ms | 5742.903 ms | 31638.555 ms | 31638.555 ms | 21020.544 ms | 12551.271 ms | 18141.822 ms | 8921.837 ms | 5483.168 ms | 5133.647 ms | 18790.660 ms | h200_sxm=0.99×, gb300=1.14×, h20_96gb=4.24×, ascend_950pr=2.66×, b200_sxm=1.24×, gb200=1.18×, b300_sxm=1.20×, mi355x=1.21×, h20=4.24×, l20=9.75×, h800_sxm=1.51×, rtx4090=8.30×, rtx4090_48gb=8.30×, rtx_pro_5000=5.52×, mi308x=3.29×, rtx_pro_6000=4.76×, ppu_m530=2.34×, ppu_m890l=1.44×, ppu_m890p=1.35×, rtx5090=4.93×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h200_sxm=—, gb300=—, h20_96gb=—, ascend_950pr=—, b200_sxm=—, gb200=—, b300_sxm=—, mi355x=—, h20=—, l20=—, h800_sxm=—, rtx4090=—, rtx4090_48gb=—, rtx_pro_5000=—, mi308x=—, rtx_pro_6000=—, ppu_m530=—, ppu_m890l=—, ppu_m890p=—, rtx5090=—  (越低越好) |
| tokens/s/gpu | 0.262 | 0.264 | 0.691 | 0.062 | 0.099 | 0.633 | 0.665 | 0.657 | 0.435 | 0.062 | 0.027 | 0.174 | 0.032 | 0.032 | 0.048 | 0.080 | 0.055 | 0.112 | 0.182 | 0.195 | 0.053 | h200_sxm=1.01×, gb300=2.64×, h20_96gb=0.24×, ascend_950pr=0.38×, b200_sxm=2.42×, gb200=2.54×, b300_sxm=2.51×, mi355x=1.66×, h20=0.24×, l20=0.10×, h800_sxm=0.66×, rtx4090=0.12×, rtx4090_48gb=0.12×, rtx_pro_5000=0.18×, mi308x=0.31×, rtx_pro_6000=0.21×, ppu_m530=0.43×, ppu_m890l=0.69×, ppu_m890p=0.74×, rtx5090=0.20×  (越高越好) |
| Σ sol_math(SDK 口径) | 1613.707 ms | 1613.707 ms | 1621.983 ms | 6379.898 ms | 4055.582 ms | 1821.743 ms | 1755.717 ms | 1681.641 ms | 1967.258 ms | 6379.898 ms | 17387.948 ms | 2579.619 ms | 14936.131 ms | 14936.131 ms | 9053.405 ms | 5031.164 ms | 8240.215 ms | 2888.648 ms | 1729.671 ms | 1629.975 ms | 8430.292 ms | h200_sxm=1.00×, gb300=1.01×, h20_96gb=3.95×, ascend_950pr=2.51×, b200_sxm=1.13×, gb200=1.09×, b300_sxm=1.04×, mi355x=1.22×, h20=3.95×, l20=10.78×, h800_sxm=1.60×, rtx4090=9.26×, rtx4090_48gb=9.26×, rtx_pro_5000=5.61×, mi308x=3.12×, rtx_pro_6000=5.11×, ppu_m530=1.79×, ppu_m890l=1.07×, ppu_m890p=1.01×, rtx5090=5.22×  (越低越好) |
| Σ sol_mem(SDK 口径) | 198.014 ms | 138.198 ms | 173.125 ms | 161.792 ms | 309.698 ms | 174.871 ms | 173.125 ms | 174.871 ms | 117.407 ms | 161.792 ms | 767.764 ms | 198.014 ms | 658.083 ms | 658.083 ms | 356.807 ms | 125.160 ms | 300.281 ms | 193.990 ms | 136.934 ms | 136.934 ms | 266.416 ms | h200_sxm=0.70×, gb300=0.87×, h20_96gb=0.82×, ascend_950pr=1.56×, b200_sxm=0.88×, gb200=0.87×, b300_sxm=0.88×, mi355x=0.59×, h20=0.82×, l20=3.88×, h800_sxm=1.00×, rtx4090=3.32×, rtx4090_48gb=3.32×, rtx_pro_5000=1.80×, mi308x=0.63×, rtx_pro_6000=1.52×, ppu_m530=0.98×, ppu_m890l=0.69×, ppu_m890p=0.69×, rtx5090=1.35×  (越低越好) |
| MFU | 58.79 % | 59.34 % | 52.70 % | 70.41 % | 53.98 % | 54.61 % | 54.10 % | 53.20 % | 52.34 % | 70.41 % | 53.09 % | 55.16 % | 52.49 % | 52.49 % | 52.68 % | 68.28 % | 51.39 % | 62.31 % | 63.25 % | 62.77 % | 51.79 % | h200_sxm=1.01×, gb300=0.90×, h20_96gb=1.20×, ascend_950pr=0.92×, b200_sxm=0.93×, gb200=0.92×, b300_sxm=0.90×, mi355x=0.89×, h20=1.20×, l20=0.90×, h800_sxm=0.94×, rtx4090=0.89×, rtx4090_48gb=0.89×, rtx_pro_5000=0.90×, mi308x=1.16×, rtx_pro_6000=0.87×, ppu_m530=1.06×, ppu_m890l=1.08×, ppu_m890p=1.07×, rtx5090=0.88×  (越高越好) |
| MBU | 7.21 % | 5.08 % | 5.62 % | 1.79 % | 4.12 % | 5.24 % | 5.33 % | 5.53 % | 3.12 % | 1.79 % | 2.34 % | 4.23 % | 2.31 % | 2.31 % | 2.08 % | 1.70 % | 1.87 % | 4.18 % | 5.01 % | 5.27 % | 1.64 % | h200_sxm=0.70×, gb300=0.78×, h20_96gb=0.25×, ascend_950pr=0.57×, b200_sxm=0.73×, gb200=0.74×, b300_sxm=0.77×, mi355x=0.43×, h20=0.25×, l20=0.32×, h800_sxm=0.59×, rtx4090=0.32×, rtx4090_48gb=0.32×, rtx_pro_5000=0.29×, mi308x=0.24×, rtx_pro_6000=0.26×, ppu_m530=0.58×, ppu_m890l=0.69×, ppu_m890p=0.73×, rtx5090=0.23×  (越高越好) |
| 显存合计 / 容量 | 56.7 / 80 GiB (✅) | 56.7 / 141 GiB (✅) | 66.6 / 278 GiB (✅) | 56.7 / 96 GiB (✅) | 57.3 / 128 GiB (✅) | 79.6 / 180 GiB (✅) | 66.6 / 185 GiB (✅) | 79.6 / 288 GiB (✅) | 61.0 / 288 GiB (✅) | 56.7 / 141 GiB (✅) | 56.7 / 48 GiB (❌ OOM) | 56.7 / 80 GiB (✅) | 56.7 / 24 GiB (❌ OOM) | 56.7 / 48 GiB (❌ OOM) | 42.4 / 72 GiB (✅) | 56.7 / 192 GiB (✅) | 42.4 / 96 GiB (✅) | 29.4 / 64 GiB (✅) | 29.4 / 96 GiB (✅) | 29.4 / 144 GiB (✅) | 42.4 / 32 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | h100_sxm | h200_sxm | gb300 | h20_96gb | ascend_950pr | b200_sxm | gb200 | b300_sxm | mi355x | h20 | l20 | h800_sxm | rtx4090 | rtx4090_48gb | rtx_pro_5000 | mi308x | rtx_pro_6000 | ppu_m530 | ppu_m890l | ppu_m890p | rtx5090 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=1  TPOT=3811.33ms  tok/s/gpu=67168.0 | — | — | — | — | max_bs=1  TPOT=3786.21ms  tok/s/gpu=67616.0 | max_bs=3  TPOT=4343.10ms  tok/s/gpu=1414656.0 | — | — | max_bs=3  TPOT=4741.22ms  tok/s/gpu=161984.0 | max_bs=3  TPOT=4510.27ms  tok/s/gpu=1362208.0 | max_bs=3  TPOT=4566.10ms  tok/s/gpu=168192.0 | max_bs=2  TPOT=4597.95ms  tok/s/gpu=111360.0 | — | — | — | — | — | — | — | — | — | — | — | — |

## 大类耗时对比

| 算子大类 | h100_sxm | h200_sxm | gb300 | h20_96gb | ascend_950pr | b200_sxm | gb200 | b300_sxm | mi355x | h20 | l20 | h800_sxm | rtx4090 | rtx4090_48gb | rtx_pro_5000 | mi308x | rtx_pro_6000 | ppu_m530 | ppu_m890l | ppu_m890p | rtx5090 | 差值(vs h100_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1549.896 ms | 1549.896 ms | 2322.963 ms | 1549.896 ms | 5636.111 ms | 2322.963 ms | 2322.963 ms | 2322.963 ms | 3147.398 ms | 1549.896 ms | 27834.201 ms | 3482.565 ms | 24852.368 ms | 24852.368 ms | 14498.781 ms | 1889.592 ms | 14498.781 ms | 1743.163 ms | 873.461 ms | 873.461 ms | 14498.781 ms | 0.000 ms | 1.00× |
| MoE 计算 | 574.056 ms | 574.056 ms | 227.096 ms | 3836.088 ms | 709.676 ms | 378.494 ms | 340.645 ms | 259.539 ms | 225.607 ms | 3836.088 ms | 2375.485 ms | 573.766 ms | 1717.824 ms | 1717.824 ms | 1034.137 ms | 2796.754 ms | 567.741 ms | 1156.295 ms | 741.176 ms | 684.025 ms | 676.688 ms | 0.000 ms | 1.00× |
| GEMM | 280.601 ms | 277.725 ms | 119.167 ms | 1838.125 ms | 355.055 ms | 190.660 ms | 172.787 ms | 134.487 ms | 114.493 ms | 1838.125 ms | 1158.664 ms | 280.464 ms | 842.830 ms | 842.830 ms | 512.068 ms | 1340.111 ms | 288.067 ms | 562.055 ms | 360.294 ms | 332.512 ms | 337.262 ms | -2.875 ms | 0.99× |
| Attention | 265.992 ms | 265.992 ms | 315.637 ms | 1776.192 ms | 657.334 ms | 350.683 ms | 315.637 ms | 350.683 ms | 209.121 ms | 1776.192 ms | 1099.988 ms | 265.858 ms | 795.516 ms | 795.516 ms | 957.760 ms | 1295.019 ms | 525.912 ms | 1070.870 ms | 686.500 ms | 633.583 ms | 627.536 ms | -0.000 ms | 1.00× |
| Elementwise / Norm | 74.222 ms | 51.972 ms | 93.096 ms | 60.748 ms | 154.781 ms | 93.096 ms | 93.096 ms | 93.096 ms | 62.253 ms | 60.748 ms | 286.149 ms | 74.222 ms | 245.352 ms | 245.352 ms | 184.156 ms | 47.122 ms | 155.071 ms | 103.377 ms | 73.138 ms | 73.138 ms | 137.646 ms | -22.250 ms | 0.70× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h100_sxm` 单卡吞吐(tokens/s/gpu)= **0.3**,`h200_sxm` = **0.3**,后者高 **1.01×**。问:为什么 `h100_sxm` 吞吐更低?

### 第一步:`h100_sxm` 的 max batch 受什么限制?

- 没有触发 OOM 也没有触发 SLO,max batch 撞到搜索上界。

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h100_sxm` 的 TTFT?

| 算子大类 | `h100_sxm` ms(占比) | `h200_sxm` ms(占比) |
|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1549.896  (56.5%) | 1549.896  (57.0%) |
| MoE 计算 | 574.056  (20.9%) | 574.056  (21.1%) |
| GEMM | 280.601  (10.2%) | 277.725  (10.2%) |
| Attention | 265.992  (9.7%) | 265.992  (9.8%) |
| Elementwise / Norm | 74.222  (2.7%) | 51.972  (1.9%) |

### 第三步:根因 —— 哪个硬件轴让 `h100_sxm` 受限?

- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h100_sxm` 耗 **1549.90 ms**,占 56%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h100_sxm` 此轴 = 1.978e+15,`h200_sxm` = 1.978e+15(差 **1.00×**)。  若 `h100_sxm` 拥有 `h200_sxm` 的 tc_flops,这段延时会降到 ≈ 1549.90 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h100_sxm` 耗 **574.06 ms**,占 21%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h100_sxm` 此轴 = 1.978e+15,`h200_sxm` = 1.978e+15(差 **1.00×**)。  若 `h100_sxm` 拥有 `h200_sxm` 的 tc_flops,这段延时会降到 ≈ 574.06 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h100_sxm` 耗 **280.60 ms**,占 10%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h100_sxm` 此轴 = 1.978e+15,`h200_sxm` = 1.978e+15(差 **1.00×**)。  若 `h100_sxm` 拥有 `h200_sxm` 的 tc_flops,这段延时会降到 ≈ 280.60 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3811.332 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **67168.0** |
| prefill tokens/s(单 prefill worker) | 67168.0 |
| seq/s(请求速率) | 2.099 |
| seq/s/gpu | 0.2620 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.262 |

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

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 3811.332 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1613.707 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 198.014 ms |
| MFU(Σ sol_math / 每步实测) | 58.79% |
| MBU(Σ sol_mem / 每步实测)  | 7.21% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1549.896 | 56.5% | 1 |
| MoE 计算 | 574.056 | 20.9% | 1 |
| GEMM | 280.601 | 10.2% | 3 |
| Attention | 265.992 | 9.7% | 5 |
| Elementwise / Norm | 74.222 | 2.7% | 3 |
| **合计** | **2744.766** | 100.0% | 13 |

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


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3786.206 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **67616.0** |
| prefill tokens/s(单 prefill worker) | 67616.0 |
| seq/s(请求速率) | 2.113 |
| seq/s/gpu | 0.2640 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.264 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 2.87 |
| 激活 activations | 15.72 |
| NCCL / 其他       | 4.20 |
| **合计**          | **56.72** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 3786.206 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1613.707 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 138.198 ms |
| MFU(Σ sol_math / 每步实测) | 59.34% |
| MBU(Σ sol_mem / 每步实测)  | 5.08% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1549.896 | 57.0% | 1 |
| MoE 计算 | 574.056 | 21.1% | 1 |
| GEMM | 277.725 | 10.2% | 3 |
| Attention | 265.992 | 9.8% | 5 |
| Elementwise / Norm | 51.972 | 1.9% | 3 |
| **合计** | **2719.640** | 100.0% | 13 |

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


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4343.105 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1414656.0** |
| prefill tokens/s(单 prefill worker) | 1414656.0 |
| seq/s(请求速率) | 44.208 |
| seq/s/gpu | 0.6910 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.691 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 8.61 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **66.60** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4343.105 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1621.983 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 173.125 ms |
| MFU(Σ sol_math / 每步实测) | 52.70% |
| MBU(Σ sol_mem / 每步实测)  | 5.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 8.61 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **66.60** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2322.963 | 75.5% | 1 |
| Attention | 315.637 | 10.3% | 5 |
| MoE 计算 | 227.096 | 7.4% | 1 |
| GEMM | 119.167 | 3.9% | 3 |
| Elementwise / Norm | 93.096 | 3.0% | 3 |
| **合计** | **3077.960** | 100.0% | 13 |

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
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 16168.415 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6379.898 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 161.792 ms |
| MFU(Σ sol_math / 每步实测) | 70.41% |
| MBU(Σ sol_mem / 每步实测)  | 1.79% |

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
| MoE 计算 | 3836.088 | 42.3% | 1 |
| GEMM | 1838.125 | 20.3% | 3 |
| Attention | 1776.192 | 19.6% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1549.896 | 17.1% | 1 |
| Elementwise / Norm | 60.748 | 0.7% | 3 |
| **合计** | **9061.049** | 100.0% | 13 |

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


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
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
| TTFT(单请求 prefill) | 10144.892 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4055.582 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 309.698 ms |
| MFU(Σ sol_math / 每步实测) | 53.98% |
| MBU(Σ sol_mem / 每步实测)  | 4.12% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5636.111 | 75.0% | 1 |
| MoE 计算 | 709.676 | 9.4% | 1 |
| Attention | 657.334 | 8.7% | 5 |
| GEMM | 355.055 | 4.7% | 3 |
| Elementwise / Norm | 154.781 | 2.1% | 3 |
| **合计** | **7512.957** | 100.0% | 13 |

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


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4741.224 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **161984.0** |
| prefill tokens/s(单 prefill worker) | 161984.0 |
| seq/s(请求速率) | 5.062 |
| seq/s/gpu | 0.6330 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.633 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 8.61 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.61** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4741.224 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1821.743 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 174.871 ms |
| MFU(Σ sol_math / 每步实测) | 54.61% |
| MBU(Σ sol_mem / 每步实测)  | 5.24% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 8.61 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.61** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2322.963 | 69.6% | 1 |
| MoE 计算 | 378.494 | 11.3% | 1 |
| Attention | 350.683 | 10.5% | 5 |
| GEMM | 190.660 | 5.7% | 3 |
| Elementwise / Norm | 93.096 | 2.8% | 3 |
| **合计** | **3335.896** | 100.0% | 13 |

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
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4510.273 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1362208.0** |
| prefill tokens/s(单 prefill worker) | 1362208.0 |
| seq/s(请求速率) | 42.569 |
| seq/s/gpu | 0.6650 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.665 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 8.61 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **66.60** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4510.273 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1755.717 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 173.125 ms |
| MFU(Σ sol_math / 每步实测) | 54.10% |
| MBU(Σ sol_mem / 每步实测)  | 5.33% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 8.61 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **66.60** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2322.963 | 71.6% | 1 |
| MoE 计算 | 340.645 | 10.5% | 1 |
| Attention | 315.637 | 9.7% | 5 |
| GEMM | 172.787 | 5.3% | 3 |
| Elementwise / Norm | 93.096 | 2.9% | 3 |
| **合计** | **3245.128** | 100.0% | 13 |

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
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4566.096 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **168192.0** |
| prefill tokens/s(单 prefill worker) | 168192.0 |
| seq/s(请求速率) | 5.256 |
| seq/s/gpu | 0.6570 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.657 |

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

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4566.096 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1681.641 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 174.871 ms |
| MFU(Σ sol_math / 每步实测) | 53.20% |
| MBU(Σ sol_mem / 每步实测)  | 5.53% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2322.963 | 73.5% | 1 |
| Attention | 350.683 | 11.1% | 5 |
| MoE 计算 | 259.539 | 8.2% | 1 |
| GEMM | 134.487 | 4.3% | 3 |
| Elementwise / Norm | 93.096 | 2.9% | 3 |
| **合计** | **3160.768** | 100.0% | 13 |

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
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795147` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4597.954 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **111360.0** |
| prefill tokens/s(单 prefill worker) | 111360.0 |
| seq/s(请求速率) | 3.480 |
| seq/s/gpu | 0.4350 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.435 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 5.74 |
| 激活 activations | 31.45 |
| NCCL / 其他       | 4.20 |
| **合计**          | **61.02** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 4597.954 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1967.258 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 117.407 ms |
| MFU(Σ sol_math / 每步实测) | 52.34% |
| MBU(Σ sol_mem / 每步实测)  | 3.12% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3147.398 | 83.7% | 1 |
| MoE 计算 | 225.607 | 6.0% | 1 |
| Attention | 209.121 | 5.6% | 5 |
| GEMM | 114.493 | 3.0% | 3 |
| Elementwise / Norm | 62.253 | 1.7% | 3 |
| **合计** | **3758.873** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.771738` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.792742` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.792742` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 16168.415 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6379.898 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 161.792 ms |
| MFU(Σ sol_math / 每步实测) | 70.41% |
| MBU(Σ sol_mem / 每步实测)  | 1.79% |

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
| MoE 计算 | 3836.088 | 42.3% | 1 |
| GEMM | 1838.125 | 20.3% | 3 |
| Attention | 1776.192 | 19.6% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1549.896 | 17.1% | 1 |
| Elementwise / Norm | 60.748 | 0.7% | 3 |
| **合计** | **9061.049** | 100.0% | 13 |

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


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 37157.046 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 17387.948 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 767.764 ms |
| MFU(Σ sol_math / 每步实测) | 53.09% |
| MBU(Σ sol_mem / 每步实测)  | 2.34% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 27834.201 | 85.0% | 1 |
| MoE 计算 | 2375.485 | 7.3% | 1 |
| GEMM | 1158.664 | 3.5% | 3 |
| Attention | 1099.988 | 3.4% | 5 |
| Elementwise / Norm | 286.149 | 0.9% | 3 |
| **合计** | **32754.487** | 100.0% | 13 |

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


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 5742.903 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2579.619 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 198.014 ms |
| MFU(Σ sol_math / 每步实测) | 55.16% |
| MBU(Σ sol_mem / 每步实测)  | 4.23% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3482.565 | 74.5% | 1 |
| MoE 计算 | 573.766 | 12.3% | 1 |
| GEMM | 280.464 | 6.0% | 3 |
| Attention | 265.858 | 5.7% | 5 |
| Elementwise / Norm | 74.222 | 1.6% | 3 |
| **合计** | **4676.874** | 100.0% | 13 |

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


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 31638.555 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 14936.131 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 658.083 ms |
| MFU(Σ sol_math / 每步实测) | 52.49% |
| MBU(Σ sol_mem / 每步实测)  | 2.31% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 24852.368 | 87.3% | 1 |
| MoE 计算 | 1717.824 | 6.0% | 1 |
| GEMM | 842.830 | 3.0% | 3 |
| Attention | 795.516 | 2.8% | 5 |
| Elementwise / Norm | 245.352 | 0.9% | 3 |
| **合计** | **28453.889** | 100.0% | 13 |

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


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 31638.555 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 14936.131 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 658.083 ms |
| MFU(Σ sol_math / 每步实测) | 52.49% |
| MBU(Σ sol_mem / 每步实测)  | 2.31% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 24852.368 | 87.3% | 1 |
| MoE 计算 | 1717.824 | 6.0% | 1 |
| GEMM | 842.830 | 3.0% | 3 |
| Attention | 795.516 | 2.8% | 5 |
| Elementwise / Norm | 245.352 | 0.9% | 3 |
| **合计** | **28453.889** | 100.0% | 13 |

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


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 21020.544 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9053.405 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 356.807 ms |
| MFU(Σ sol_math / 每步实测) | 52.68% |
| MBU(Σ sol_mem / 每步实测)  | 2.08% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14498.781 | 84.4% | 1 |
| MoE 计算 | 1034.137 | 6.0% | 1 |
| Attention | 957.760 | 5.6% | 5 |
| GEMM | 512.068 | 3.0% | 3 |
| Elementwise / Norm | 184.156 | 1.1% | 3 |
| **合计** | **17186.902** | 100.0% | 13 |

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


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 12551.271 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5031.164 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 125.160 ms |
| MFU(Σ sol_math / 每步实测) | 68.28% |
| MBU(Σ sol_mem / 每步实测)  | 1.70% |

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
| MoE 计算 | 2796.754 | 38.0% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1889.592 | 25.6% | 1 |
| GEMM | 1340.111 | 18.2% | 3 |
| Attention | 1295.019 | 17.6% | 5 |
| Elementwise / Norm | 47.122 | 0.6% | 3 |
| **合计** | **7368.598** | 100.0% | 13 |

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


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 18141.822 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8240.215 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 300.281 ms |
| MFU(Σ sol_math / 每步实测) | 51.39% |
| MBU(Σ sol_mem / 每步实测)  | 1.87% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14498.781 | 90.4% | 1 |
| MoE 计算 | 567.741 | 3.5% | 1 |
| Attention | 525.912 | 3.3% | 5 |
| GEMM | 288.067 | 1.8% | 3 |
| Elementwise / Norm | 155.071 | 1.0% | 3 |
| **合计** | **16035.573** | 100.0% | 13 |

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


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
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
| TTFT(单请求 prefill) | 8921.837 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2888.648 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 193.990 ms |
| MFU(Σ sol_math / 每步实测) | 62.31% |
| MBU(Σ sol_mem / 每步实测)  | 4.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **29.41** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1743.163 | 37.6% | 1 |
| MoE 计算 | 1156.295 | 24.9% | 1 |
| Attention | 1070.870 | 23.1% | 5 |
| GEMM | 562.055 | 12.1% | 3 |
| Elementwise / Norm | 103.377 | 2.2% | 3 |
| **合计** | **4635.760** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `tc_flops_fp8` | `491,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |
| `interconnect_topology` | `icn_switch` |
| `alltoall_bw_intra_Bps` | `400,000,000,000` |
| `inter_bw_Bps` | `400000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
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


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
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
| TTFT(单请求 prefill) | 5483.168 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1729.671 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 136.934 ms |
| MFU(Σ sol_math / 每步实测) | 63.25% |
| MBU(Σ sol_mem / 每步实测)  | 5.01% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **29.41** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 873.461 | 31.9% | 1 |
| MoE 计算 | 741.176 | 27.1% | 1 |
| Attention | 686.500 | 25.1% | 5 |
| GEMM | 360.294 | 13.2% | 3 |
| Elementwise / Norm | 73.138 | 2.7% | 3 |
| **合计** | **2734.570** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `tc_flops_fp8` | `766,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |
| `interconnect_topology` | `icn_switch` |
| `alltoall_bw_intra_Bps` | `800,000,000,000` |
| `inter_bw_Bps` | `800000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.775849` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.793822` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00160306` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.793822` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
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
| TTFT(单请求 prefill) | 5133.647 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1629.975 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 136.934 ms |
| MFU(Σ sol_math / 每步实测) | 62.77% |
| MBU(Σ sol_mem / 每步实测)  | 5.27% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 2.87 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **29.41** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 873.461 | 33.6% | 1 |
| MoE 计算 | 684.025 | 26.3% | 1 |
| Attention | 633.583 | 24.4% | 5 |
| GEMM | 332.512 | 12.8% | 3 |
| Elementwise / Norm | 73.138 | 2.8% | 3 |
| **合计** | **2596.720** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `tc_flops_fp8` | `830,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |
| `interconnect_topology` | `icn_switch` |
| `alltoall_bw_intra_Bps` | `800,000,000,000` |
| `inter_bw_Bps` | `800000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.775849` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.793822` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00160306` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.793822` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 18790.660 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8430.292 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 266.416 ms |
| MFU(Σ sol_math / 每步实测) | 51.79% |
| MBU(Σ sol_mem / 每步实测)  | 1.64% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14498.781 | 89.1% | 1 |
| MoE 计算 | 676.688 | 4.2% | 1 |
| Attention | 627.536 | 3.9% | 5 |
| GEMM | 337.262 | 2.1% | 3 |
| Elementwise / Norm | 137.646 | 0.8% | 3 |
| **合计** | **16277.914** | 100.0% | 13 |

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

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b200_sxm | b300_sxm | gb200 | h100_sxm | h20_96gb | h800_sxm | rtx4090_48gb | h200_sxm | l20 | ascend_950pr | rtx4090 | rtx_pro_5000 | ppu_m890p | gb300 | mi355x | ppu_m530 | mi308x | rtx5090 | rtx_pro_6000 | ppu_m890l | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 180 GiB | 288 GiB | 185 GiB | 80 GiB | 96 GiB | 80 GiB | 48 GiB | 141 GiB | 48 GiB | 128 GiB | 24 GiB | 72 GiB | 144 GiB | 278 GiB | 288 GiB | 64 GiB | 192 GiB | 32 GiB | 96 GiB | 96 GiB | b200_sxm=1.28×, b300_sxm=2.04×, gb200=1.31×, h100_sxm=0.57×, h20_96gb=0.68×, h800_sxm=0.57×, rtx4090_48gb=0.34×, h200_sxm=1.00×, l20=0.34×, ascend_950pr=0.91×, rtx4090=0.17×, rtx_pro_5000=0.51×, ppu_m890p=1.02×, gb300=1.97×, mi355x=2.04×, ppu_m530=0.45×, mi308x=1.36×, rtx5090=0.23×, rtx_pro_6000=0.68×, ppu_m890l=0.68× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 4.1 TB/s | 3.4 TB/s | 1.0 TB/s | 4.8 TB/s | 0.9 TB/s | 1.6 TB/s | 1.0 TB/s | 1.3 TB/s | 3.4 TB/s | 8.0 TB/s | 8.0 TB/s | 2.4 TB/s | 5.3 TB/s | 1.8 TB/s | 1.6 TB/s | 3.4 TB/s | b200_sxm=1.95×, b300_sxm=1.95×, gb200=1.95×, h100_sxm=0.82×, h20_96gb=1.00×, h800_sxm=0.82×, rtx4090_48gb=0.25×, h200_sxm=1.17×, l20=0.21×, ascend_950pr=0.39×, rtx4090=0.25×, rtx_pro_5000=0.33×, ppu_m890p=0.83×, gb300=1.95×, mi355x=1.95×, ppu_m530=0.59×, mi308x=1.29×, rtx5090=0.44×, rtx_pro_6000=0.39×, ppu_m890l=0.83× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 148 TFLOPS | 989 TFLOPS | 330 TFLOPS | 989 TFLOPS | 239 TFLOPS | 425 TFLOPS | 330 TFLOPS | 274 TFLOPS | 415 TFLOPS | 2500 TFLOPS | 2517 TFLOPS | 246 TFLOPS | 203 TFLOPS | 419 TFLOPS | 468 TFLOPS | 383 TFLOPS | b200_sxm=15.20×, b300_sxm=15.20×, gb200=16.89×, h100_sxm=6.68×, h20_96gb=1.00×, h800_sxm=6.68×, rtx4090_48gb=2.23×, h200_sxm=6.68×, l20=1.61×, ascend_950pr=2.87×, rtx4090=2.23×, rtx_pro_5000=1.85×, ppu_m890p=2.80×, gb300=16.89×, mi355x=17.00×, ppu_m530=1.66×, mi308x=1.37×, rtx5090=2.83×, rtx_pro_6000=3.16×, ppu_m890l=2.59× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 296 TFLOPS | 1979 TFLOPS | 661 TFLOPS | 1978 TFLOPS | 478 TFLOPS | 800 TFLOPS | 661 TFLOPS | 549 TFLOPS | 830 TFLOPS | 5000 TFLOPS | 5033 TFLOPS | 491 TFLOPS | 406 TFLOPS | 838 TFLOPS | 1000 TFLOPS | 766 TFLOPS | b200_sxm=15.20×, b300_sxm=15.20×, gb200=16.89×, h100_sxm=6.68×, h20_96gb=1.00×, h800_sxm=6.69×, rtx4090_48gb=2.23×, h200_sxm=6.68×, l20=1.61×, ascend_950pr=2.70×, rtx4090=2.23×, rtx_pro_5000=1.85×, ppu_m890p=2.80×, gb300=16.89×, mi355x=17.00×, ppu_m530=1.66×, mi308x=1.37×, rtx5090=2.83×, rtx_pro_6000=3.38×, ppu_m890l=2.59× |
| FP4 TFLOPS | — | 9000 TFLOPS | 13125 TFLOPS | 10000 TFLOPS | — | — | — | — | — | — | 1600 TFLOPS | — | 1098 TFLOPS | 1660 TFLOPS | 15000 TFLOPS | 10066 TFLOPS | 982 TFLOPS | — | 1678 TFLOPS | 2000 TFLOPS | 1532 TFLOPS | b200_sxm=—, b300_sxm=—, gb200=—, h100_sxm=—, h20_96gb=—, h800_sxm=—, rtx4090_48gb=—, h200_sxm=—, l20=—, ascend_950pr=—, rtx4090=—, rtx_pro_5000=—, ppu_m890p=—, gb300=—, mi355x=—, ppu_m530=—, mi308x=—, rtx5090=—, rtx_pro_6000=—, ppu_m890l=— |
| TDP | 400 W | 1000 W | 1400 W | 1200 W | 700 W | 500 W | 700 W | 450 W | 700 W | 275 W | 600 W | 450 W | 250 W | 1000 W | 1400 W | 750 W | 450 W | 650 W | 575 W | 600 W | 850 W | b200_sxm=2.50×, b300_sxm=3.50×, gb200=3.00×, h100_sxm=1.75×, h20_96gb=1.25×, h800_sxm=1.75×, rtx4090_48gb=1.12×, h200_sxm=1.75×, l20=0.69×, ascend_950pr=1.50×, rtx4090=1.12×, rtx_pro_5000=0.62×, ppu_m890p=2.50×, gb300=3.50×, mi355x=1.88×, ppu_m530=1.12×, mi308x=1.62×, rtx5090=1.44×, rtx_pro_6000=1.50×, ppu_m890l=2.12× |
| SM 架构版本 | 90 | 100 | 103 | 100 | 90 | 90 | 90 | 89 | 90 | 89 | 0 | 89 | 100 | 0 | 103 | 0 | 0 | 0 | 100 | 100 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 64 | 4 | 8 | 64 | 8 | 8 | 8 | 64 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 450 GB/s | 200 GB/s | 28 GB/s | 450 GB/s | 25 GB/s | 150 GB/s | 28 GB/s | 48 GB/s | 800 GB/s | 900 GB/s | 538 GB/s | 400 GB/s | 448 GB/s | 48 GB/s | 48 GB/s | 800 GB/s | b200_sxm=2.00×, b300_sxm=2.00×, gb200=2.00×, h100_sxm=1.00×, h20_96gb=1.00×, h800_sxm=0.44×, rtx4090_48gb=0.06×, h200_sxm=1.00×, l20=0.06×, ascend_950pr=0.33×, rtx4090=0.06×, rtx_pro_5000=0.11×, ppu_m890p=1.78×, gb300=2.00×, mi355x=1.19×, ppu_m530=0.89×, mi308x=1.00×, rtx5090=0.11×, rtx_pro_6000=0.11×, ppu_m890l=1.78× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 900 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | b200_sxm=2.00×, b300_sxm=2.00×, gb200=18.00×, h100_sxm=1.00×, h20_96gb=1.00×, h800_sxm=1.00×, rtx4090_48gb=1.00×, h200_sxm=1.00×, l20=1.00×, ascend_950pr=1.00×, rtx4090=1.00×, rtx_pro_5000=1.00×, ppu_m890p=16.00×, gb300=18.00×, mi355x=1.00×, ppu_m530=8.00×, mi308x=1.00×, rtx5090=1.00×, rtx_pro_6000=1.00×, ppu_m890l=16.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | nvswitch | pcie | fullmesh | pcie | pcie | icn_switch | nvswitch | fullmesh | icn_switch | fullmesh | pcie | pcie | icn_switch | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | b200_sxm=2.00×, b300_sxm=2.00×, gb200=1.00×, h100_sxm=1.00×, h20_96gb=1.00×, h800_sxm=1.00×, rtx4090_48gb=0.50×, h200_sxm=1.00×, l20=0.50×, ascend_950pr=1.00×, rtx4090=0.50×, rtx_pro_5000=1.00×, ppu_m890p=2.00×, gb300=1.00×, mi355x=1.00×, ppu_m530=2.00×, mi308x=1.00×, rtx5090=1.00×, rtx_pro_6000=1.00×, ppu_m890l=2.00× |

## 端到端对比

| 指标 | h20 | b200_sxm | b300_sxm | gb200 | h100_sxm | h20_96gb | h800_sxm | rtx4090_48gb | h200_sxm | l20 | ascend_950pr | rtx4090 | rtx_pro_5000 | ppu_m890p | gb300 | mi355x | ppu_m530 | mi308x | rtx5090 | rtx_pro_6000 | ppu_m890l | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 64 | 64 | 8 | 64 | 8 | 8 | 8 | 64 | — |
| TTFT | 50088.444 ms | 4331.696 ms | 4214.944 ms | 4060.910 ms | 10272.239 ms | 50088.444 ms | 14134.038 ms | 71221.816 ms | 10221.998 ms | 85303.501 ms | 26852.726 ms | 71221.816 ms | 51608.275 ms | 16592.809 ms | 3949.464 ms | 5642.433 ms | 28542.056 ms | 38042.423 ms | 43846.298 ms | 41532.370 ms | 17821.025 ms | b200_sxm=0.09×, b300_sxm=0.08×, gb200=0.08×, h100_sxm=0.21×, h20_96gb=1.00×, h800_sxm=0.28×, rtx4090_48gb=1.42×, h200_sxm=0.20×, l20=1.70×, ascend_950pr=0.54×, rtx4090=1.42×, rtx_pro_5000=1.03×, ppu_m890p=0.33×, gb300=0.08×, mi355x=0.11×, ppu_m530=0.57×, mi308x=0.76×, rtx5090=0.88×, rtx_pro_6000=0.83×, ppu_m890l=0.36×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | b200_sxm=—, b300_sxm=—, gb200=—, h100_sxm=—, h20_96gb=—, h800_sxm=—, rtx4090_48gb=—, h200_sxm=—, l20=—, ascend_950pr=—, rtx4090=—, rtx_pro_5000=—, ppu_m890p=—, gb300=—, mi355x=—, ppu_m530=—, mi308x=—, rtx5090=—, rtx_pro_6000=—, ppu_m890l=—  (越低越好) |
| tokens/s/gpu | 0.020 | 0.231 | 0.237 | 0.246 | 0.097 | 0.020 | 0.071 | 0.014 | 0.098 | 0.012 | 0.037 | 0.014 | 0.019 | 0.060 | 0.253 | 0.177 | 0.035 | 0.026 | 0.023 | 0.024 | 0.056 | b200_sxm=11.55×, b300_sxm=11.85×, gb200=12.30×, h100_sxm=4.85×, h20_96gb=1.00×, h800_sxm=3.55×, rtx4090_48gb=0.70×, h200_sxm=4.90×, l20=0.60×, ascend_950pr=1.85×, rtx4090=0.70×, rtx_pro_5000=0.95×, ppu_m890p=3.00×, gb300=12.65×, mi355x=8.85×, ppu_m530=1.75×, mi308x=1.30×, rtx5090=1.15×, rtx_pro_6000=1.20×, ppu_m890l=2.80×  (越高越好) |
| Σ sol_math(SDK 口径) | 14889.076 ms | 1355.305 ms | 1261.903 ms | 1297.270 ms | 3544.453 ms | 14889.076 ms | 5476.117 ms | 30824.728 ms | 3544.453 ms | 36093.731 ms | 8897.814 ms | 30824.728 ms | 19253.971 ms | 4018.098 ms | 1208.113 ms | 2092.596 ms | 7060.189 ms | 11614.200 ms | 17611.477 ms | 17109.372 ms | 4280.992 ms | b200_sxm=0.09×, b300_sxm=0.08×, gb200=0.09×, h100_sxm=0.24×, h20_96gb=1.00×, h800_sxm=0.37×, rtx4090_48gb=2.07×, h200_sxm=0.24×, l20=2.42×, ascend_950pr=0.60×, rtx4090=2.07×, rtx_pro_5000=1.29×, ppu_m890p=0.27×, gb300=0.08×, mi355x=0.14×, ppu_m530=0.47×, mi308x=0.78×, rtx5090=1.18×, rtx_pro_6000=1.15×, ppu_m890l=0.29×  (越低越好) |
| Σ sol_mem(SDK 口径) | 315.002 ms | 117.407 ms | 117.407 ms | 115.661 ms | 385.525 ms | 315.002 ms | 385.525 ms | 1281.257 ms | 269.064 ms | 1494.800 ms | 597.017 ms | 1281.257 ms | 698.854 ms | 272.144 ms | 115.661 ms | 117.407 ms | 385.537 ms | 243.681 ms | 521.811 ms | 588.140 ms | 272.144 ms | b200_sxm=0.37×, b300_sxm=0.37×, gb200=0.37×, h100_sxm=1.22×, h20_96gb=1.00×, h800_sxm=1.22×, rtx4090_48gb=4.07×, h200_sxm=0.85×, l20=4.75×, ascend_950pr=1.90×, rtx4090=4.07×, rtx_pro_5000=2.22×, ppu_m890p=0.86×, gb300=0.37×, mi355x=0.37×, ppu_m530=1.22×, mi308x=0.77×, rtx5090=1.66×, rtx_pro_6000=1.87×, ppu_m890l=0.86×  (越低越好) |
| MFU | 68.71 % | 55.11 % | 53.87 % | 54.62 % | 58.91 % | 68.71 % | 55.42 % | 52.70 % | 59.41 % | 53.31 % | 54.47 % | 52.70 % | 53.06 % | 62.24 % | 53.37 % | 52.74 % | 61.89 % | 67.05 % | 52.10 % | 51.66 % | 62.61 % | b200_sxm=0.80×, b300_sxm=0.78×, gb200=0.79×, h100_sxm=0.86×, h20_96gb=1.00×, h800_sxm=0.81×, rtx4090_48gb=0.77×, h200_sxm=0.86×, l20=0.78×, ascend_950pr=0.79×, rtx4090=0.77×, rtx_pro_5000=0.77×, ppu_m890p=0.91×, gb300=0.78×, mi355x=0.77×, ppu_m530=0.90×, mi308x=0.98×, rtx5090=0.76×, rtx_pro_6000=0.75×, ppu_m890l=0.91×  (越高越好) |
| MBU | 1.45 % | 4.77 % | 5.01 % | 4.87 % | 6.41 % | 1.45 % | 3.90 % | 2.19 % | 4.51 % | 2.21 % | 3.65 % | 2.19 % | 1.93 % | 4.22 % | 5.11 % | 2.96 % | 3.38 % | 1.41 % | 1.54 % | 1.78 % | 3.98 % | b200_sxm=3.28×, b300_sxm=3.45×, gb200=3.35×, h100_sxm=4.41×, h20_96gb=1.00×, h800_sxm=2.68×, rtx4090_48gb=1.51×, h200_sxm=3.10×, l20=1.52×, ascend_950pr=2.51×, rtx4090=1.51×, rtx_pro_5000=1.32×, ppu_m890p=2.90×, gb300=3.51×, mi355x=2.04×, ppu_m530=2.32×, mi308x=0.97×, rtx5090=1.06×, rtx_pro_6000=1.22×, ppu_m890l=2.74×  (越高越好) |
| 显存合计 / 容量 | 75.3 / 141 GiB (✅) | 61.0 / 180 GiB (✅) | 61.0 / 288 GiB (✅) | 48.0 / 185 GiB (✅) | 75.3 / 80 GiB (✅) | 75.3 / 96 GiB (✅) | 75.3 / 80 GiB (✅) | 75.3 / 48 GiB (❌ OOM) | 75.3 / 141 GiB (✅) | 75.3 / 48 GiB (❌ OOM) | 75.9 / 128 GiB (✅) | 75.3 / 24 GiB (❌ OOM) | 61.0 / 72 GiB (✅) | 48.0 / 144 GiB (✅) | 48.0 / 278 GiB (✅) | 61.0 / 288 GiB (✅) | 48.0 / 64 GiB (✅) | 75.3 / 192 GiB (✅) | 61.0 / 32 GiB (❌ OOM) | 61.0 / 96 GiB (✅) | 48.0 / 96 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | b200_sxm | b300_sxm | gb200 | h100_sxm | h20_96gb | h800_sxm | rtx4090_48gb | h200_sxm | l20 | ascend_950pr | rtx4090 | rtx_pro_5000 | ppu_m890p | gb300 | mi355x | ppu_m530 | mi308x | rtx5090 | rtx_pro_6000 | ppu_m890l |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | max_bs=1  TPOT=4331.70ms  tok/s/gpu=118208.0 | — | — | max_bs=1  TPOT=4214.94ms  tok/s/gpu=121472.0 | max_bs=1  TPOT=4060.91ms  tok/s/gpu=1008640.0 | — | — | — | — | — | — | — | — | — | — | max_bs=1  TPOT=3949.46ms  tok/s/gpu=1037120.0 | — | — | — | — | — | — |

## 大类耗时对比

| 算子大类 | h20 | b200_sxm | b300_sxm | gb200 | h100_sxm | h20_96gb | h800_sxm | rtx4090_48gb | h200_sxm | l20 | ascend_950pr | rtx4090 | rtx_pro_5000 | ppu_m890p | gb300 | mi355x | ppu_m530 | mi308x | rtx5090 | rtx_pro_6000 | ppu_m890l | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3096.031 ms | 1549.896 ms | 1549.896 ms | 1549.896 ms | 3096.031 ms | 3096.031 ms | 6961.370 ms | 49700.975 ms | 3096.031 ms | 55664.641 ms | 11268.462 ms | 49700.975 ms | 28993.802 ms | 1743.163 ms | 1549.896 ms | 3147.398 ms | 3482.565 ms | 3775.424 ms | 28993.802 ms | 28993.802 ms | 1743.163 ms | -1546.136 ms | 0.50× |
| MoE 计算 | 7672.176 ms | 252.329 ms | 173.026 ms | 227.096 ms | 1148.111 ms | 7672.176 ms | 1147.531 ms | 3435.649 ms | 1148.111 ms | 4750.971 ms | 1419.352 ms | 3435.649 ms | 2068.273 ms | 1368.051 ms | 151.398 ms | 225.607 ms | 2312.591 ms | 5593.507 ms | 1353.375 ms | 1135.482 ms | 1482.352 ms | -7419.846 ms | 0.03× |
| Attention | 7104.092 ms | 467.502 ms | 467.502 ms | 420.775 ms | 1063.292 ms | 7104.092 ms | 1062.755 ms | 3181.383 ms | 1063.292 ms | 4399.273 ms | 2628.657 ms | 3181.383 ms | 3830.362 ms | 2533.653 ms | 420.775 ms | 418.017 ms | 4282.801 ms | 5179.399 ms | 2509.468 ms | 2102.971 ms | 2745.323 ms | -6636.590 ms | 0.07× |
| GEMM | 3676.251 ms | 127.112 ms | 89.663 ms | 115.196 ms | 561.164 ms | 3676.251 ms | 560.890 ms | 1685.537 ms | 555.424 ms | 2317.185 ms | 710.032 ms | 1685.537 ms | 1024.045 ms | 665.025 ms | 79.450 ms | 114.493 ms | 1124.111 ms | 2680.222 ms | 674.456 ms | 576.057 ms | 720.588 ms | -3549.139 ms | 0.03× |
| Elementwise / Norm | 120.929 ms | 62.253 ms | 62.253 ms | 62.253 ms | 147.876 ms | 120.929 ms | 147.876 ms | 490.137 ms | 103.377 ms | 571.731 ms | 308.996 ms | 490.137 ms | 367.744 ms | 145.710 ms | 62.253 ms | 62.253 ms | 206.186 ms | 93.678 ms | 274.726 ms | 309.575 ms | 145.710 ms | -58.677 ms | 0.51× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.0**,`b200_sxm` = **0.2**,后者高 **11.55×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| MoE 计算 | 7672.176  (35.4%) | 252.329  (10.3%) |
| Attention | 7104.092  (32.8%) | 467.502  (19.0%) |
| GEMM | 3676.251  (17.0%) | 127.112  (5.2%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3096.031  (14.3%) | 1549.896  (63.0%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **7672.18 ms**,占 35%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 504.66 ms(省 7167.52 ms),TTFT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **7104.09 ms**,占 33%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 467.29 ms(省 6636.80 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **3676.25 ms**,占 17%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 241.82 ms(省 3434.44 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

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
| TTFT(单请求 prefill) | 50088.444 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 14889.076 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 315.002 ms |
| MFU(Σ sol_math / 每步实测) | 68.71% |
| MBU(Σ sol_mem / 每步实测)  | 1.45% |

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
| MoE 计算 | 7672.176 | 35.4% | 1 |
| Attention | 7104.092 | 32.8% | 5 |
| GEMM | 3676.251 | 17.0% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3096.031 | 14.3% | 1 |
| Elementwise / Norm | 120.929 | 0.6% | 3 |
| **合计** | **21669.479** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.785262` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796264` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00132982` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796264` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4331.696 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **118208.0** |
| prefill tokens/s(单 prefill worker) | 118208.0 |
| seq/s(请求速率) | 1.847 |
| seq/s/gpu | 0.2310 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.231 |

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
| TTFT(单请求 prefill) | 4331.696 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1355.305 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 117.407 ms |
| MFU(Σ sol_math / 每步实测) | 55.11% |
| MBU(Σ sol_mem / 每步实测)  | 4.77% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1549.896 | 63.0% | 1 |
| Attention | 467.502 | 19.0% | 5 |
| MoE 计算 | 252.329 | 10.3% | 1 |
| GEMM | 127.112 | 5.2% | 3 |
| Elementwise / Norm | 62.253 | 2.5% | 3 |
| **合计** | **2459.092** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.771738` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.792742` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.792742` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4214.944 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **121472.0** |
| prefill tokens/s(单 prefill worker) | 121472.0 |
| seq/s(请求速率) | 1.898 |
| seq/s/gpu | 0.2370 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.237 |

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
| TTFT(单请求 prefill) | 4214.944 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1261.903 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 117.407 ms |
| MFU(Σ sol_math / 每步实测) | 53.87% |
| MBU(Σ sol_mem / 每步实测)  | 5.01% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1549.896 | 66.2% | 1 |
| Attention | 467.502 | 20.0% | 5 |
| MoE 计算 | 173.026 | 7.4% | 1 |
| GEMM | 89.663 | 3.8% | 3 |
| Elementwise / Norm | 62.253 | 2.7% | 3 |
| **合计** | **2342.340** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.771738` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.792742` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.792742` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4060.910 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1008640.0** |
| prefill tokens/s(单 prefill worker) | 1008640.0 |
| seq/s(请求速率) | 15.760 |
| seq/s/gpu | 0.2460 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.246 |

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
| TTFT(单请求 prefill) | 4060.910 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1297.270 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 115.661 ms |
| MFU(Σ sol_math / 每步实测) | 54.62% |
| MBU(Σ sol_mem / 每步实测)  | 4.87% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1549.896 | 65.3% | 1 |
| Attention | 420.775 | 17.7% | 5 |
| MoE 计算 | 227.096 | 9.6% | 1 |
| GEMM | 115.196 | 4.8% | 3 |
| Elementwise / Norm | 62.253 | 2.6% | 3 |
| **合计** | **2375.216** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.771738` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.792742` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.792742` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 10272.239 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3544.453 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 385.525 ms |
| MFU(Σ sol_math / 每步实测) | 58.91% |
| MBU(Σ sol_mem / 每步实测)  | 6.41% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3096.031 | 51.5% | 1 |
| MoE 计算 | 1148.111 | 19.1% | 1 |
| Attention | 1063.292 | 17.7% | 5 |
| GEMM | 561.164 | 9.3% | 3 |
| Elementwise / Norm | 147.876 | 2.5% | 3 |
| **合计** | **6016.475** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.787917` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796945` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00162693` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796945` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 50088.444 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 14889.076 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 315.002 ms |
| MFU(Σ sol_math / 每步实测) | 68.71% |
| MBU(Σ sol_mem / 每步实测)  | 1.45% |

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
| MoE 计算 | 7672.176 | 35.4% | 1 |
| Attention | 7104.092 | 32.8% | 5 |
| GEMM | 3676.251 | 17.0% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3096.031 | 14.3% | 1 |
| Elementwise / Norm | 120.929 | 0.6% | 3 |
| **合计** | **21669.479** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.785262` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796264` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00132982` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796264` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 14134.038 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5476.117 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 385.525 ms |
| MFU(Σ sol_math / 每步实测) | 55.42% |
| MBU(Σ sol_mem / 每步实测)  | 3.90% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6961.370 | 70.5% | 1 |
| MoE 计算 | 1147.531 | 11.6% | 1 |
| Attention | 1062.755 | 10.8% | 5 |
| GEMM | 560.890 | 5.7% | 3 |
| Elementwise / Norm | 147.876 | 1.5% | 3 |
| **合计** | **9880.422** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.787917` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796945` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00162693` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796945` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 71221.816 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 30824.728 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1281.257 ms |
| MFU(Σ sol_math / 每步实测) | 52.70% |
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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 49700.975 | 85.0% | 1 |
| MoE 计算 | 3435.649 | 5.9% | 1 |
| Attention | 3181.383 | 5.4% | 5 |
| GEMM | 1685.537 | 2.9% | 3 |
| Elementwise / Norm | 490.137 | 0.8% | 3 |
| **合计** | **58493.681** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.796326` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799078` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00538154` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.799078` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 10221.998 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3544.453 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 269.064 ms |
| MFU(Σ sol_math / 每步实测) | 59.41% |
| MBU(Σ sol_mem / 每步实测)  | 4.51% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3096.031 | 51.9% | 1 |
| MoE 计算 | 1148.111 | 19.2% | 1 |
| Attention | 1063.292 | 17.8% | 5 |
| GEMM | 555.424 | 9.3% | 3 |
| Elementwise / Norm | 103.377 | 1.7% | 3 |
| **合计** | **5966.235** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.7828` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795629` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00113616` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795629` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 85303.501 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 36093.731 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1494.800 ms |
| MFU(Σ sol_math / 每步实测) | 53.31% |
| MBU(Σ sol_mem / 每步实测)  | 2.21% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 55664.641 | 82.2% | 1 |
| MoE 计算 | 4750.971 | 7.0% | 1 |
| Attention | 4399.273 | 6.5% | 5 |
| GEMM | 2317.185 | 3.4% | 3 |
| Elementwise / Norm | 571.731 | 0.8% | 3 |
| **合计** | **67703.802** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.796848` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79921` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00627144` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.79921` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 26852.726 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8897.814 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 597.017 ms |
| MFU(Σ sol_math / 每步实测) | 54.47% |
| MBU(Σ sol_mem / 每步实测)  | 3.65% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 11268.462 | 69.0% | 1 |
| Attention | 2628.657 | 16.1% | 5 |
| MoE 计算 | 1419.352 | 8.7% | 1 |
| GEMM | 710.032 | 4.3% | 3 |
| Elementwise / Norm | 308.996 | 1.9% | 3 |
| **合计** | **16335.499** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.794183` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798538` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00339883` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798538` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 71221.816 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 30824.728 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1281.257 ms |
| MFU(Σ sol_math / 每步实测) | 52.70% |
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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 49700.975 | 85.0% | 1 |
| MoE 计算 | 3435.649 | 5.9% | 1 |
| Attention | 3181.383 | 5.4% | 5 |
| GEMM | 1685.537 | 2.9% | 3 |
| Elementwise / Norm | 490.137 | 0.8% | 3 |
| **合计** | **58493.681** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.796326` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799078` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00538154` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.799078` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 51608.275 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 19253.971 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 698.854 ms |
| MFU(Σ sol_math / 每步实测) | 53.06% |
| MBU(Σ sol_mem / 每步实测)  | 1.93% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 28993.802 | 79.9% | 1 |
| Attention | 3830.362 | 10.6% | 5 |
| MoE 计算 | 2068.273 | 5.7% | 1 |
| GEMM | 1024.045 | 2.8% | 3 |
| Elementwise / Norm | 367.744 | 1.0% | 3 |
| **合计** | **36284.226** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.795108` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798771` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798771` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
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
| TTFT(单请求 prefill) | 16592.809 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4018.098 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 272.144 ms |
| MFU(Σ sol_math / 每步实测) | 62.24% |
| MBU(Σ sol_mem / 每步实测)  | 4.22% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **48.00** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2533.653 | 39.2% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1743.163 | 27.0% | 1 |
| MoE 计算 | 1368.051 | 21.2% | 1 |
| GEMM | 665.025 | 10.3% | 3 |
| Elementwise / Norm | 145.710 | 2.3% | 3 |
| **合计** | **6455.601** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `tc_flops_fp8` | `830,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |
| `interconnect_topology` | `icn_switch` |
| `alltoall_bw_intra_Bps` | `800,000,000,000` |
| `inter_bw_Bps` | `800000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.78774` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796899` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00160306` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796899` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3949.464 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1037120.0** |
| prefill tokens/s(单 prefill worker) | 1037120.0 |
| seq/s(请求速率) | 16.205 |
| seq/s/gpu | 0.2530 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.253 |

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
| TTFT(单请求 prefill) | 3949.464 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1208.113 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 115.661 ms |
| MFU(Σ sol_math / 每步实测) | 53.37% |
| MBU(Σ sol_mem / 每步实测)  | 5.11% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1549.896 | 68.5% | 1 |
| Attention | 420.775 | 18.6% | 5 |
| MoE 计算 | 151.398 | 6.7% | 1 |
| GEMM | 79.450 | 3.5% | 3 |
| Elementwise / Norm | 62.253 | 2.7% | 3 |
| **合计** | **2263.770** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.771738` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.792742` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.792742` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 5642.433 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2092.596 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 117.407 ms |
| MFU(Σ sol_math / 每步实测) | 52.74% |
| MBU(Σ sol_mem / 每步实测)  | 2.96% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3147.398 | 79.3% | 1 |
| Attention | 418.017 | 10.5% | 5 |
| MoE 计算 | 225.607 | 5.7% | 1 |
| GEMM | 114.493 | 2.9% | 3 |
| Elementwise / Norm | 62.253 | 1.6% | 3 |
| **合计** | **3967.768** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.771738` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.792742` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.792742` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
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
| TTFT(单请求 prefill) | 28542.056 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7060.189 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 385.537 ms |
| MFU(Σ sol_math / 每步实测) | 61.89% |
| MBU(Σ sol_mem / 每步实测)  | 3.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **48.00** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 4282.801 | 37.5% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3482.565 | 30.5% | 1 |
| MoE 计算 | 2312.591 | 20.3% | 1 |
| GEMM | 1124.111 | 9.9% | 3 |
| Elementwise / Norm | 206.186 | 1.8% | 3 |
| **合计** | **11408.254** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `tc_flops_fp8` | `491,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |
| `interconnect_topology` | `icn_switch` |
| `alltoall_bw_intra_Bps` | `400,000,000,000` |
| `inter_bw_Bps` | `400000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.791306` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797809` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.0022691` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797809` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 38042.423 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11614.200 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 243.681 ms |
| MFU(Σ sol_math / 每步实测) | 67.05% |
| MBU(Σ sol_mem / 每步实测)  | 1.41% |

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
| MoE 计算 | 5593.507 | 32.3% | 1 |
| Attention | 5179.399 | 29.9% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3775.424 | 21.8% | 1 |
| GEMM | 2680.222 | 15.5% | 3 |
| Elementwise / Norm | 93.678 | 0.5% | 3 |
| **合计** | **17322.230** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.781051` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795177` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00102911` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795177` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 43846.298 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 17611.477 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 521.811 ms |
| MFU(Σ sol_math / 每步实测) | 52.10% |
| MBU(Σ sol_mem / 每步实测)  | 1.54% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 28993.802 | 85.8% | 1 |
| Attention | 2509.468 | 7.4% | 5 |
| MoE 计算 | 1353.375 | 4.0% | 1 |
| GEMM | 674.456 | 2.0% | 3 |
| Elementwise / Norm | 274.726 | 0.8% | 3 |
| **合计** | **33805.828** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.793462` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798355` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00302261` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798355` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 41532.370 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 17109.372 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 588.140 ms |
| MFU(Σ sol_math / 每步实测) | 51.66% |
| MBU(Σ sol_mem / 每步实测)  | 1.78% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 28993.802 | 87.5% | 1 |
| Attention | 2102.971 | 6.3% | 5 |
| MoE 计算 | 1135.482 | 3.4% | 1 |
| GEMM | 576.057 | 1.7% | 3 |
| Elementwise / Norm | 309.575 | 0.9% | 3 |
| **合计** | **33117.887** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.794194` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798541` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00340519` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798541` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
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
| TTFT(单请求 prefill) | 17821.025 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4280.992 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 272.144 ms |
| MFU(Σ sol_math / 每步实测) | 62.61% |
| MBU(Σ sol_mem / 每步实测)  | 3.98% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 5.74 |
| 激活 activations  | 31.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **48.00** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2745.323 | 40.2% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1743.163 | 25.5% | 1 |
| MoE 计算 | 1482.352 | 21.7% | 1 |
| GEMM | 720.588 | 10.5% | 3 |
| Elementwise / Norm | 145.710 | 2.1% | 3 |
| **合计** | **6837.136** | 100.0% | 13 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `tc_flops_fp8` | `766,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |
| `interconnect_topology` | `icn_switch` |
| `alltoall_bw_intra_Bps` | `800,000,000,000` |
| `inter_bw_Bps` | `800000.00M` |
| `inter_rack_bw_Bps` | `100000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.78774` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796899` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00160306` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796899` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

