# Prefill 拆解分析

```bash
python -m tools.prefill_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e ppu_m890p ppu_m890l ppu_m530 --model deepseek-ai/DeepSeek-V3 --best-parallel --wordy --quant best --db-mode sol empirical --ttft-slo 5 --isl 4000 32000 64000 --report results/llm-prefill-DeepSeek-V3.md
```
# 紧凑汇总

> **模型**:deepseek-ai/DeepSeek-V3  **量化**:`fp8`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k TTFT | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k TTFT | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k TTFT | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20_96gb` | `SOL` | 1/8/8 | 1 | 1.66s | **2416** | 99.7% | 1.00x | 1 | 28.36s | **1128** | 99.9% | 1.00x | 1 | 91.30s | **704** | 99.9% | 1.00x |
| `b300_sxm` | `SOL` | 1/8/8 | 39 | 4.99s | **31260** | 98.3% | 12.93x | 2 | 4.04s | **15848** | 99.2% | 14.05x | 1 | 6.31s | **10136** | 99.5% | 14.40x |
| `ascend_950pr` | `SOL` | 1/4/4 | 6 | 4.99s | **4806** | 98.7% | 1.99x | 1 | 11.93s | **2680** | 99.3% | 2.38x | 1 | 35.89s | **1776** | 99.5% | 2.52x |
| `ppu_m890p` | `SOL` | 1/64/64 | 10 | 4.91s | **8149** | 99.0% | 3.37x | 1 | 9.32s | **3433** | 99.6% | 3.04x | 1 | 30.97s | **2066** | 99.7% | 2.93x |
| `h800_sxm` | `SOL` | 1/8/8 | 1 | 484ms | **8270** | 98.9% | 3.42x | 1 | 6.12s | **5224** | 99.3% | 4.63x | 1 | 17.42s | **3672** | 99.5% | 5.22x |
| `rtx4090_48gb` | `SOL` | 1/8/8 | 1 | 2.47s | **1618** | 99.3% | 0.67x | 1 | 26.55s | **1204** | 99.5% | 1.07x | 1 | 68.61s | **936** | 99.6% | 1.33x |
| `l20` | `SOL` | 1/8/8 | 1 | 2.95s | **1356** | 99.3% | 0.56x | 1 | 32.96s | **972** | 99.5% | 0.86x | 1 | 87.33s | **736** | 99.6% | 1.05x |
| `rtx_pro_6000` | `SOL` | 1/8/8 | 3 | 4.23s | **2840** | 99.2% | 1.17x | 1 | 16.05s | **1992** | 99.5% | 1.77x | 1 | 43.04s | **1488** | 99.6% | 2.11x |
| `h20` | `SOL` | 1/8/8 | 3 | 4.96s | **2417** | 99.7% | 1.00x | 1 | 28.36s | **1128** | 99.9% | 1.00x | 1 | 91.30s | **704** | 99.9% | 1.00x |
| `mi308x` | `SOL` | 1/8/8 | 3 | 3.78s | **3173** | 99.7% | 1.31x | 1 | 21.11s | **1516** | 99.9% | 1.34x | 1 | 67.43s | **952** | 99.9% | 1.35x |
| `mi355x` | `SOL` | 1/8/8 | 27 | 4.96s | **21780** | 98.8% | 9.01x | 2 | 4.72s | **13564** | 99.3% | 12.02x | 1 | 6.75s | **9480** | 99.5% | 13.47x |
| `ppu_m530` | `SOL` | 1/64/64 | 5 | 4.23s | **4726** | 99.2% | 1.96x | 1 | 15.87s | **2016** | 99.6% | 1.79x | 1 | 52.54s | **1218** | 99.8% | 1.73x |
| `rtx4090` | `SOL` | 1/8/8 | 1 | 2.47s | **1618** | 99.3% | 0.67x | 1 | 26.55s | **1204** | 99.5% | 1.07x | 1 | 68.61s | **936** | 99.6% | 1.33x |
| `rtx_pro_5000` | `SOL` | 1/8/8 | 2 | 3.37s | **2376** | 99.2% | 0.98x | 1 | 21.64s | **1480** | 99.5% | 1.31x | 1 | 61.95s | **1032** | 99.7% | 1.47x |
| `rtx5090` | `SOL` | 1/8/8 | 1 | 1.46s | **2741** | 99.4% | 1.13x | 1 | 17.01s | **1880** | 99.6% | 1.67x | 1 | 46.23s | **1384** | 99.7% | 1.97x |
| `h100_sxm` | `SOL` | 1/8/8 | 1 | 347ms | **11542** | 98.5% | 4.78x | 1 | 5.03s | **6364** | 99.2% | 5.64x | 1 | 15.23s | **4200** | 99.5% | 5.97x |
| `ppu_m890l` | `SOL` | 1/64/64 | 9 | 4.74s | **7601** | 99.0% | 3.14x | 1 | 10.06s | **3182** | 99.6% | 2.82x | 1 | 33.47s | **1912** | 99.8% | 2.72x |
| `b200_sxm` | `SOL` | 1/8/8 | 33 | 4.46s | **29578** | 98.4% | 12.24x | 2 | 4.15s | **15404** | 99.2% | 13.66x | 1 | 6.43s | **9952** | 99.5% | 14.14x |
| `gb200` | `SOL` | 1/64/64 | 39 | 4.97s | **31394** | 98.3% | 12.99x | 2 | 3.83s | **16709** | 99.1% | 14.81x | 1 | 5.88s | **10890** | 99.4% | 15.47x |
| `h200_sxm` | `SOL` | 1/8/8 | 13 | 4.47s | **11630** | 99.0% | 4.81x | 1 | 5.02s | **6380** | 99.4% | 5.66x | 1 | 15.20s | **4208** | 99.6% | 5.98x |
| `gb300` | `SOL` | 1/64/64 | 41 | 4.94s | **33203** | 98.2% | 13.74x | 2 | 3.72s | **17208** | 99.1% | 15.26x | 1 | 5.77s | **11099** | 99.4% | 15.77x |
| `h20` | `EMPIRICAL` | 1/8/8 | 1 | 2.50s | **1599** | 66.0% | 1.00x | 1 | 45.21s | **708** | 62.7% | 1.00x | 1 | 148.03s | **432** | 61.6% | 1.00x |
| `h20_96gb` | `EMPIRICAL` | 1/8/8 | 1 | 2.50s | **1599** | 66.0% | 1.00x | 1 | 45.21s | **708** | 62.7% | 1.00x | 1 | 148.03s | **432** | 61.6% | 1.00x |
| `b200_sxm` | `EMPIRICAL` | 1/8/8 | 21 | 4.90s | **17150** | 57.1% | 10.73x | 1 | 3.53s | **9076** | 58.4% | 12.82x | 1 | 10.84s | **5904** | 59.0% | 13.67x |
| `h200_sxm` | `EMPIRICAL` | 1/8/8 | 8 | 4.52s | **7084** | 60.3% | 4.43x | 1 | 8.29s | **3860** | 60.2% | 5.45x | 1 | 25.20s | **2536** | 60.1% | 5.87x |
| `gb300` | `EMPIRICAL` | 1/64/64 | 23 | 4.89s | **18826** | 55.7% | 11.77x | 1 | 3.19s | **10018** | 57.7% | 14.15x | 1 | 9.80s | **6533** | 58.5% | 15.12x |
| `gb200` | `EMPIRICAL` | 1/64/64 | 22 | 4.87s | **18087** | 56.7% | 11.31x | 1 | 3.26s | **9806** | 58.2% | 13.85x | 1 | 9.94s | **6442** | 58.8% | 14.91x |
| `ascend_950pr` | `EMPIRICAL` | 1/4/4 | 3 | 4.39s | **2735** | 56.2% | 1.71x | 1 | 20.47s | **1560** | 57.8% | 2.20x | 1 | 61.01s | **1056** | 58.5% | 2.44x |
| `h800_sxm` | `EMPIRICAL` | 1/8/8 | 1 | 843ms | **4744** | 56.8% | 2.97x | 1 | 10.50s | **3048** | 57.9% | 4.31x | 1 | 29.62s | **2160** | 58.5% | 5.00x |
| `mi355x` | `EMPIRICAL` | 1/8/8 | 14 | 4.67s | **11980** | 54.4% | 7.49x | 1 | 4.16s | **7700** | 56.4% | 10.88x | 1 | 11.70s | **5472** | 57.4% | 12.67x |
| `rtx5090` | `EMPIRICAL` | 1/8/8 | 1 | 2.72s | **1470** | 53.3% | 0.92x | 1 | 30.65s | **1044** | 55.3% | 1.47x | 1 | 81.65s | **784** | 56.4% | 1.81x |
| `ppu_m890p` | `EMPIRICAL` | 1/64/64 | 6 | 4.71s | **5098** | 61.9% | 3.19x | 1 | 15.27s | **2096** | 60.8% | 2.96x | 1 | 51.08s | **1253** | 60.5% | 2.90x |
| `h100_sxm` | `EMPIRICAL` | 1/8/8 | 1 | 569ms | **7030** | 60.0% | 4.40x | 1 | 8.31s | **3852** | 60.0% | 5.44x | 1 | 25.23s | **2536** | 60.0% | 5.87x |
| `b300_sxm` | `EMPIRICAL` | 1/8/8 | 22 | 4.93s | **17846** | 56.2% | 11.16x | 1 | 3.45s | **9268** | 58.0% | 13.09x | 1 | 10.69s | **5984** | 58.7% | 13.85x |
| `rtx4090_48gb` | `EMPIRICAL` | 1/8/8 | 1 | 4.57s | **875** | 53.7% | 0.55x | 1 | 47.85s | **668** | 55.2% | 0.94x | 1 | 121.55s | **528** | 56.2% | 1.22x |
| `rtx_pro_5000` | `EMPIRICAL` | 1/8/8 | 1 | 3.07s | **1304** | 54.5% | 0.82x | 1 | 38.13s | **840** | 56.5% | 1.19x | 1 | 107.39s | **592** | 57.5% | 1.37x |
| `ppu_m890l` | `EMPIRICAL` | 1/64/64 | 5 | 4.20s | **4766** | 62.1% | 2.98x | 1 | 16.45s | **1944** | 60.9% | 2.75x | 1 | 55.17s | **1160** | 60.5% | 2.69x |
| `l20` | `EMPIRICAL` | 1/8/8 | 1 | 5.39s | **742** | 54.4% | 0.46x | 1 | 58.68s | **544** | 55.9% | 0.77x | 1 | 153.05s | **416** | 56.9% | 0.96x |
| `mi308x` | `EMPIRICAL` | 1/8/8 | 2 | 3.86s | **2071** | 65.1% | 1.30x | 1 | 33.82s | **948** | 62.3% | 1.34x | 1 | 109.65s | **584** | 61.4% | 1.35x |
| `rtx4090` | `EMPIRICAL` | 1/8/8 | 1 | 4.57s | **875** | 53.7% | 0.55x | 1 | 47.85s | **668** | 55.2% | 0.94x | 1 | 121.55s | **528** | 56.2% | 1.22x |
| `ppu_m530` | `EMPIRICAL` | 1/64/64 | 3 | 4.08s | **2939** | 61.7% | 1.84x | 1 | 26.05s | **1228** | 60.7% | 1.74x | 1 | 86.77s | **738** | 60.4% | 1.71x |
| `rtx_pro_6000` | `EMPIRICAL` | 1/8/8 | 1 | 2.65s | **1512** | 52.9% | 0.95x | 1 | 29.11s | **1100** | 54.8% | 1.55x | 1 | 76.45s | **840** | 56.1% | 1.94x |
| `ppu_zw610` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | — | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |

# 执行总结 (prefill)

> **模型**:deepseek-ai/DeepSeek-V3  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`fp8` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TTFT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TTFT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TTFT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20_96gb` | `SOL` | 1 | 1655.6 ms | **2416** | 1 | 28363.0 ms | **1128** | 1 | 91299.4 ms | **704** |
| `b300_sxm` | `SOL` | 39 | 4990.5 ms | **31260** | 2 | 4038.1 ms | **15848** | 1 | 6312.3 ms | **10136** |
| `ascend_950pr` | `SOL` | 6 | 4993.6 ms | **4806** | 1 | 11925.3 ms | **2680** | 1 | 35889.6 ms | **1776** |
| `ppu_m890p` | `SOL` | 10 | 4908.3 ms | **8149** | 1 | 9321.4 ms | **3433** | 1 | 30971.8 ms | **2066** |
| `h800_sxm` | `SOL` | 1 | 483.7 ms | **8270** | 1 | 6124.7 ms | **5224** | 1 | 17422.2 ms | **3672** |
| `rtx4090_48gb` | `SOL` | 1 | 2472.2 ms | **1618** | 1 | 26553.4 ms | **1204** | 1 | 68611.7 ms | **936** |
| `l20` | `SOL` | 1 | 2950.2 ms | **1356** | 1 | 32960.4 ms | **972** | 1 | 87329.8 ms | **736** |
| `rtx_pro_6000` | `SOL` | 3 | 4226.2 ms | **2840** | 1 | 16051.4 ms | **1992** | 1 | 43035.5 ms | **1488** |
| `h20` | `SOL` | 3 | 4964.5 ms | **2417** | 1 | 28363.0 ms | **1128** | 1 | 91299.4 ms | **704** |
| `mi308x` | `SOL` | 3 | 3781.8 ms | **3173** | 1 | 21111.0 ms | **1516** | 1 | 67427.9 ms | **952** |
| `mi355x` | `SOL` | 27 | 4958.7 ms | **21780** | 2 | 4718.1 ms | **13564** | 1 | 6751.4 ms | **9480** |
| `ppu_m530` | `SOL` | 5 | 4232.3 ms | **4726** | 1 | 15871.4 ms | **2016** | 1 | 52542.7 ms | **1218** |
| `rtx4090` | `SOL` | 1 | 2472.2 ms | **1618** | 1 | 26553.4 ms | **1204** | 1 | 68611.7 ms | **936** |
| `rtx_pro_5000` | `SOL` | 2 | 3367.8 ms | **2376** | 1 | 21638.1 ms | **1480** | 1 | 61950.3 ms | **1032** |
| `rtx5090` | `SOL` | 1 | 1459.3 ms | **2741** | 1 | 17008.7 ms | **1880** | 1 | 46228.7 ms | **1384** |
| `h100_sxm` | `SOL` | 1 | 346.6 ms | **11542** | 1 | 5027.7 ms | **6364** | 1 | 15228.2 ms | **4200** |
| `ppu_m890l` | `SOL` | 9 | 4736.4 ms | **7601** | 1 | 10055.5 ms | **3182** | 1 | 33470.2 ms | **1912** |
| `b200_sxm` | `SOL` | 33 | 4462.8 ms | **29578** | 2 | 4154.4 ms | **15404** | 1 | 6428.6 ms | **9952** |
| `gb200` | `SOL` | 39 | 4969.0 ms | **31394** | 2 | 3830.3 ms | **16709** | 1 | 5877.1 ms | **10890** |
| `h200_sxm` | `SOL` | 13 | 4470.9 ms | **11630** | 1 | 5015.4 ms | **6380** | 1 | 15203.6 ms | **4208** |
| `gb300` | `SOL` | 41 | 4939.3 ms | **33203** | 2 | 3719.2 ms | **17208** | 1 | 5766.0 ms | **11099** |
| `h20` | `EMPIRICAL` | 1 | 2501.9 ms | **1599** | 1 | 45206.6 ms | **708** | 1 | 148034.8 ms | **432** |
| `h20_96gb` | `EMPIRICAL` | 1 | 2501.9 ms | **1599** | 1 | 45206.6 ms | **708** | 1 | 148034.8 ms | **432** |
| `b200_sxm` | `EMPIRICAL` | 21 | 4897.8 ms | **17150** | 1 | 3525.9 ms | **9076** | 1 | 10839.4 ms | **5904** |
| `h200_sxm` | `EMPIRICAL` | 8 | 4517.1 ms | **7084** | 1 | 8289.8 ms | **3860** | 1 | 25200.0 ms | **2536** |
| `gb300` | `EMPIRICAL` | 23 | 4886.9 ms | **18826** | 1 | 3194.1 ms | **10018** | 1 | 9796.8 ms | **6533** |
| `gb200` | `EMPIRICAL` | 22 | 4865.4 ms | **18087** | 1 | 3263.5 ms | **9806** | 1 | 9935.6 ms | **6442** |
| `ascend_950pr` | `EMPIRICAL` | 3 | 4387.0 ms | **2735** | 1 | 20473.1 ms | **1560** | 1 | 61010.3 ms | **1056** |
| `h800_sxm` | `EMPIRICAL` | 1 | 843.3 ms | **4744** | 1 | 10499.4 ms | **3048** | 1 | 29619.3 ms | **2160** |
| `mi355x` | `EMPIRICAL` | 14 | 4674.6 ms | **11980** | 1 | 4155.0 ms | **7700** | 1 | 11696.1 ms | **5472** |
| `rtx5090` | `EMPIRICAL` | 1 | 2720.2 ms | **1470** | 1 | 30647.0 ms | **1044** | 1 | 81645.3 ms | **784** |
| `ppu_m890p` | `EMPIRICAL` | 6 | 4707.3 ms | **5098** | 1 | 15266.2 ms | **2096** | 1 | 51080.1 ms | **1253** |
| `h100_sxm` | `EMPIRICAL` | 1 | 569.0 ms | **7030** | 1 | 8305.1 ms | **3852** | 1 | 25230.7 ms | **2536** |
| `b300_sxm` | `EMPIRICAL` | 22 | 4931.0 ms | **17846** | 1 | 3453.2 ms | **9268** | 1 | 10694.0 ms | **5984** |
| `rtx4090_48gb` | `EMPIRICAL` | 1 | 4570.8 ms | **875** | 1 | 47853.3 ms | **668** | 1 | 121547.4 ms | **528** |
| `rtx_pro_5000` | `EMPIRICAL` | 1 | 3067.0 ms | **1304** | 1 | 38133.4 ms | **840** | 1 | 107389.6 ms | **592** |
| `ppu_m890l` | `EMPIRICAL` | 5 | 4196.6 ms | **4766** | 1 | 16454.8 ms | **1944** | 1 | 55174.2 ms | **1160** |
| `l20` | `EMPIRICAL` | 1 | 5386.6 ms | **742** | 1 | 58684.7 ms | **544** | 1 | 153050.3 ms | **416** |
| `mi308x` | `EMPIRICAL` | 2 | 3862.7 ms | **2071** | 1 | 33822.6 ms | **948** | 1 | 109654.3 ms | **584** |
| `rtx4090` | `EMPIRICAL` | 1 | 4570.8 ms | **875** | 1 | 47853.3 ms | **668** | 1 | 121547.4 ms | **528** |
| `ppu_m530` | `EMPIRICAL` | 3 | 4083.5 ms | **2939** | 1 | 26052.0 ms | **1228** | 1 | 86769.6 ms | **738** |
| `rtx_pro_6000` | `EMPIRICAL` | 1 | 2645.1 ms | **1512** | 1 | 29114.1 ms | **1100** | 1 | 76448.5 ms | **840** |
| `ppu_zw610` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20_96gb` | `SOL` | 99.7% | 4.9% | 0% | 99.9% | 1.6% | 0% | 99.9% | 1.0% | 0% |
| `b300_sxm` | `SOL` | 98.3% | 19.4% | 0% | 99.2% | 10.0% | 0% | 99.5% | 6.4% | 0% |
| `ascend_950pr` | `SOL` | 98.7% | 16.3% | 0% | 99.3% | 8.9% | 0% | 99.5% | 5.7% | 0% |
| `ppu_m890p` | `SOL` | 99.0% | 12.0% | 0% | 99.6% | 5.1% | 0% | 99.7% | 3.0% | 0% |
| `h800_sxm` | `SOL` | 98.9% | 20.4% | 0% | 99.3% | 9.1% | 0% | 99.5% | 6.2% | 0% |
| `rtx4090_48gb` | `SOL` | 99.3% | 13.2% | 0% | 99.5% | 6.9% | 0% | 99.6% | 5.2% | 0% |
| `l20` | `SOL` | 99.3% | 12.9% | 0% | 99.5% | 6.5% | 0% | 99.6% | 4.8% | 0% |
| `rtx_pro_6000` | `SOL` | 99.2% | 9.8% | 0% | 99.5% | 6.4% | 0% | 99.6% | 4.7% | 0% |
| `h20` | `SOL` | 99.7% | 3.8% | 0% | 99.9% | 1.6% | 0% | 99.9% | 1.0% | 0% |
| `mi308x` | `SOL` | 99.7% | 3.8% | 0% | 99.9% | 1.7% | 0% | 99.9% | 1.0% | 0% |
| `mi355x` | `SOL` | 98.8% | 13.6% | 0% | 99.3% | 8.5% | 0% | 99.5% | 6.0% | 0% |
| `ppu_m530` | `SOL` | 99.2% | 10.0% | 0% | 99.6% | 4.2% | 0% | 99.8% | 2.5% | 0% |
| `rtx4090` | `SOL` | 99.3% | 13.2% | 0% | 99.5% | 6.9% | 0% | 99.6% | 5.2% | 0% |
| `rtx_pro_5000` | `SOL` | 99.2% | 10.3% | 0% | 99.5% | 5.7% | 0% | 99.7% | 3.9% | 0% |
| `rtx5090` | `SOL` | 99.4% | 10.2% | 0% | 99.6% | 5.4% | 0% | 99.7% | 3.9% | 0% |
| `h100_sxm` | `SOL` | 98.5% | 28.4% | 0% | 99.2% | 11.0% | 0% | 99.5% | 7.1% | 0% |
| `ppu_m890l` | `SOL` | 99.0% | 11.2% | 0% | 99.6% | 4.7% | 0% | 99.8% | 2.8% | 0% |
| `b200_sxm` | `SOL` | 98.4% | 18.4% | 0% | 99.2% | 9.7% | 0% | 99.5% | 6.3% | 0% |
| `gb200` | `SOL` | 98.3% | 19.4% | 0% | 99.1% | 10.4% | 0% | 99.4% | 6.8% | 0% |
| `h200_sxm` | `SOL` | 99.0% | 13.8% | 0% | 99.4% | 7.7% | 0% | 99.6% | 4.9% | 0% |
| `gb300` | `SOL` | 98.2% | 20.5% | 0% | 99.1% | 10.7% | 0% | 99.4% | 6.9% | 0% |
| `h20` | `EMPIRICAL` | 66.0% | 3.2% | 0% | 62.7% | 1.0% | 0% | 61.6% | 0.6% | 0% |
| `h20_96gb` | `EMPIRICAL` | 66.0% | 3.2% | 0% | 62.7% | 1.0% | 0% | 61.6% | 0.6% | 0% |
| `b200_sxm` | `EMPIRICAL` | 57.1% | 10.7% | 0% | 58.4% | 5.8% | 0% | 59.0% | 3.7% | 0% |
| `h200_sxm` | `EMPIRICAL` | 60.3% | 8.6% | 0% | 60.2% | 4.7% | 0% | 60.1% | 3.0% | 0% |
| `gb300` | `EMPIRICAL` | 55.7% | 11.7% | 0% | 57.7% | 6.3% | 0% | 58.5% | 4.1% | 0% |
| `gb200` | `EMPIRICAL` | 56.7% | 11.2% | 0% | 58.2% | 6.1% | 0% | 58.8% | 4.0% | 0% |
| `ascend_950pr` | `EMPIRICAL` | 56.2% | 10.1% | 0% | 57.8% | 5.2% | 0% | 58.5% | 3.3% | 0% |
| `h800_sxm` | `EMPIRICAL` | 56.8% | 11.7% | 0% | 57.9% | 5.3% | 0% | 58.5% | 3.6% | 0% |
| `mi355x` | `EMPIRICAL` | 54.4% | 7.6% | 0% | 56.4% | 5.0% | 0% | 57.4% | 3.4% | 0% |
| `rtx5090` | `EMPIRICAL` | 53.3% | 5.5% | 0% | 55.3% | 3.0% | 0% | 56.4% | 2.2% | 0% |
| `ppu_m890p` | `EMPIRICAL` | 61.9% | 7.6% | 0% | 60.8% | 3.1% | 0% | 60.5% | 1.8% | 0% |
| `h100_sxm` | `EMPIRICAL` | 60.0% | 17.3% | 0% | 60.0% | 6.7% | 0% | 60.0% | 4.3% | 0% |
| `b300_sxm` | `EMPIRICAL` | 56.2% | 11.2% | 0% | 58.0% | 6.0% | 0% | 58.7% | 3.8% | 0% |
| `rtx4090_48gb` | `EMPIRICAL` | 53.7% | 7.2% | 0% | 55.2% | 3.9% | 0% | 56.2% | 2.9% | 0% |
| `rtx_pro_5000` | `EMPIRICAL` | 54.5% | 6.5% | 0% | 56.5% | 3.2% | 0% | 57.5% | 2.2% | 0% |
| `ppu_m890l` | `EMPIRICAL` | 62.1% | 7.1% | 0% | 60.9% | 2.9% | 0% | 60.5% | 1.7% | 0% |
| `l20` | `EMPIRICAL` | 54.4% | 7.1% | 0% | 55.9% | 3.7% | 0% | 56.9% | 2.7% | 0% |
| `mi308x` | `EMPIRICAL` | 65.1% | 2.7% | 0% | 62.3% | 1.0% | 0% | 61.4% | 0.6% | 0% |
| `rtx4090` | `EMPIRICAL` | 53.7% | 7.2% | 0% | 55.2% | 3.9% | 0% | 56.2% | 2.9% | 0% |
| `ppu_m530` | `EMPIRICAL` | 61.7% | 6.3% | 0% | 60.7% | 2.6% | 0% | 60.4% | 1.5% | 0% |
| `rtx_pro_6000` | `EMPIRICAL` | 52.9% | 6.4% | 0% | 54.8% | 3.5% | 0% | 56.1% | 2.6% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `h20_96gb` (SOL) BS | `h20_96gb` (SOL) TTFT ms | `h20_96gb` (SOL) tok/s/gpu | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TTFT ms | `b300_sxm` (SOL) tok/s/gpu | `ascend_950pr` (SOL) BS | `ascend_950pr` (SOL) TTFT ms | `ascend_950pr` (SOL) tok/s/gpu | `ppu_m890p` (SOL) BS | `ppu_m890p` (SOL) TTFT ms | `ppu_m890p` (SOL) tok/s/gpu | `h800_sxm` (SOL) BS | `h800_sxm` (SOL) TTFT ms | `h800_sxm` (SOL) tok/s/gpu | `rtx4090_48gb` (SOL) BS | `rtx4090_48gb` (SOL) TTFT ms | `rtx4090_48gb` (SOL) tok/s/gpu | `l20` (SOL) BS | `l20` (SOL) TTFT ms | `l20` (SOL) tok/s/gpu | `rtx_pro_6000` (SOL) BS | `rtx_pro_6000` (SOL) TTFT ms | `rtx_pro_6000` (SOL) tok/s/gpu | `h20` (SOL) BS | `h20` (SOL) TTFT ms | `h20` (SOL) tok/s/gpu | `mi308x` (SOL) BS | `mi308x` (SOL) TTFT ms | `mi308x` (SOL) tok/s/gpu | `mi355x` (SOL) BS | `mi355x` (SOL) TTFT ms | `mi355x` (SOL) tok/s/gpu | `ppu_m530` (SOL) BS | `ppu_m530` (SOL) TTFT ms | `ppu_m530` (SOL) tok/s/gpu | `rtx4090` (SOL) BS | `rtx4090` (SOL) TTFT ms | `rtx4090` (SOL) tok/s/gpu | `rtx_pro_5000` (SOL) BS | `rtx_pro_5000` (SOL) TTFT ms | `rtx_pro_5000` (SOL) tok/s/gpu | `rtx5090` (SOL) BS | `rtx5090` (SOL) TTFT ms | `rtx5090` (SOL) tok/s/gpu | `h100_sxm` (SOL) BS | `h100_sxm` (SOL) TTFT ms | `h100_sxm` (SOL) tok/s/gpu | `ppu_m890l` (SOL) BS | `ppu_m890l` (SOL) TTFT ms | `ppu_m890l` (SOL) tok/s/gpu | `b200_sxm` (SOL) BS | `b200_sxm` (SOL) TTFT ms | `b200_sxm` (SOL) tok/s/gpu | `gb200` (SOL) BS | `gb200` (SOL) TTFT ms | `gb200` (SOL) tok/s/gpu | `h200_sxm` (SOL) BS | `h200_sxm` (SOL) TTFT ms | `h200_sxm` (SOL) tok/s/gpu | `gb300` (SOL) BS | `gb300` (SOL) TTFT ms | `gb300` (SOL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TTFT ms | `h20` (EMPIRICAL) tok/s/gpu | `h20_96gb` (EMPIRICAL) BS | `h20_96gb` (EMPIRICAL) TTFT ms | `h20_96gb` (EMPIRICAL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TTFT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu | `h200_sxm` (EMPIRICAL) BS | `h200_sxm` (EMPIRICAL) TTFT ms | `h200_sxm` (EMPIRICAL) tok/s/gpu | `gb300` (EMPIRICAL) BS | `gb300` (EMPIRICAL) TTFT ms | `gb300` (EMPIRICAL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TTFT ms | `gb200` (EMPIRICAL) tok/s/gpu | `ascend_950pr` (EMPIRICAL) BS | `ascend_950pr` (EMPIRICAL) TTFT ms | `ascend_950pr` (EMPIRICAL) tok/s/gpu | `h800_sxm` (EMPIRICAL) BS | `h800_sxm` (EMPIRICAL) TTFT ms | `h800_sxm` (EMPIRICAL) tok/s/gpu | `mi355x` (EMPIRICAL) BS | `mi355x` (EMPIRICAL) TTFT ms | `mi355x` (EMPIRICAL) tok/s/gpu | `rtx5090` (EMPIRICAL) BS | `rtx5090` (EMPIRICAL) TTFT ms | `rtx5090` (EMPIRICAL) tok/s/gpu | `ppu_m890p` (EMPIRICAL) BS | `ppu_m890p` (EMPIRICAL) TTFT ms | `ppu_m890p` (EMPIRICAL) tok/s/gpu | `h100_sxm` (EMPIRICAL) BS | `h100_sxm` (EMPIRICAL) TTFT ms | `h100_sxm` (EMPIRICAL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TTFT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `rtx4090_48gb` (EMPIRICAL) BS | `rtx4090_48gb` (EMPIRICAL) TTFT ms | `rtx4090_48gb` (EMPIRICAL) tok/s/gpu | `rtx_pro_5000` (EMPIRICAL) BS | `rtx_pro_5000` (EMPIRICAL) TTFT ms | `rtx_pro_5000` (EMPIRICAL) tok/s/gpu | `ppu_m890l` (EMPIRICAL) BS | `ppu_m890l` (EMPIRICAL) TTFT ms | `ppu_m890l` (EMPIRICAL) tok/s/gpu | `l20` (EMPIRICAL) BS | `l20` (EMPIRICAL) TTFT ms | `l20` (EMPIRICAL) tok/s/gpu | `mi308x` (EMPIRICAL) BS | `mi308x` (EMPIRICAL) TTFT ms | `mi308x` (EMPIRICAL) tok/s/gpu | `rtx4090` (EMPIRICAL) BS | `rtx4090` (EMPIRICAL) TTFT ms | `rtx4090` (EMPIRICAL) tok/s/gpu | `ppu_m530` (EMPIRICAL) BS | `ppu_m530` (EMPIRICAL) TTFT ms | `ppu_m530` (EMPIRICAL) tok/s/gpu | `rtx_pro_6000` (EMPIRICAL) BS | `rtx_pro_6000` (EMPIRICAL) TTFT ms | `rtx_pro_6000` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 1 | 1655.6 | **2416** | 39 | 4990.5 | **31260** | 6 | 4993.6 | **4806** | 10 | 4908.3 | **8149** | 1 | 483.7 | **8270** | 1 | 2472.2 | **1618** | 1 | 2950.2 | **1356** | 3 | 4226.2 | **2840** | 3 | 4964.5 | **2417** | 3 | 3781.8 | **3173** | 27 | 4958.7 | **21780** | 5 | 4232.3 | **4726** | 1 | 2472.2 | **1618** | 2 | 3367.8 | **2376** | 1 | 1459.3 | **2741** | 1 | 346.6 | **11542** | 9 | 4736.4 | **7601** | 33 | 4462.8 | **29578** | 39 | 4969.0 | **31394** | 13 | 4470.9 | **11630** | 41 | 4939.3 | **33203** | 1 | 2501.9 | **1599** | 1 | 2501.9 | **1599** | 21 | 4897.8 | **17150** | 8 | 4517.1 | **7084** | 23 | 4886.9 | **18826** | 22 | 4865.4 | **18087** | 3 | 4387.0 | **2735** | 1 | 843.3 | **4744** | 14 | 4674.6 | **11980** | 1 | 2720.2 | **1470** | 6 | 4707.3 | **5098** | 1 | 569.0 | **7030** | 22 | 4931.0 | **17846** | 1 | 4570.8 | **875** | 1 | 3067.0 | **1304** | 5 | 4196.6 | **4766** | 1 | 5386.6 | **742** | 2 | 3862.7 | **2071** | 1 | 4570.8 | **875** | 3 | 4083.5 | **2939** | 1 | 2645.1 | **1512** |
| 32000 | 1 | 28363.0 | **1128** | 2 | 4038.1 | **15848** | 1 | 11925.3 | **2680** | 1 | 9321.4 | **3433** | 1 | 6124.7 | **5224** | 1 | 26553.4 | **1204** | 1 | 32960.4 | **972** | 1 | 16051.4 | **1992** | 1 | 28363.0 | **1128** | 1 | 21111.0 | **1516** | 2 | 4718.1 | **13564** | 1 | 15871.4 | **2016** | 1 | 26553.4 | **1204** | 1 | 21638.1 | **1480** | 1 | 17008.7 | **1880** | 1 | 5027.7 | **6364** | 1 | 10055.5 | **3182** | 2 | 4154.4 | **15404** | 2 | 3830.3 | **16709** | 1 | 5015.4 | **6380** | 2 | 3719.2 | **17208** | 1 | 45206.6 | **708** | 1 | 45206.6 | **708** | 1 | 3525.9 | **9076** | 1 | 8289.8 | **3860** | 1 | 3194.1 | **10018** | 1 | 3263.5 | **9806** | 1 | 20473.1 | **1560** | 1 | 10499.4 | **3048** | 1 | 4155.0 | **7700** | 1 | 30647.0 | **1044** | 1 | 15266.2 | **2096** | 1 | 8305.1 | **3852** | 1 | 3453.2 | **9268** | 1 | 47853.3 | **668** | 1 | 38133.4 | **840** | 1 | 16454.8 | **1944** | 1 | 58684.7 | **544** | 1 | 33822.6 | **948** | 1 | 47853.3 | **668** | 1 | 26052.0 | **1228** | 1 | 29114.1 | **1100** |
| 64000 | 1 | 91299.4 | **704** | 1 | 6312.3 | **10136** | 1 | 35889.6 | **1776** | 1 | 30971.8 | **2066** | 1 | 17422.2 | **3672** | 1 | 68611.7 | **936** | 1 | 87329.8 | **736** | 1 | 43035.5 | **1488** | 1 | 91299.4 | **704** | 1 | 67427.9 | **952** | 1 | 6751.4 | **9480** | 1 | 52542.7 | **1218** | 1 | 68611.7 | **936** | 1 | 61950.3 | **1032** | 1 | 46228.7 | **1384** | 1 | 15228.2 | **4200** | 1 | 33470.2 | **1912** | 1 | 6428.6 | **9952** | 1 | 5877.1 | **10890** | 1 | 15203.6 | **4208** | 1 | 5766.0 | **11099** | 1 | 148034.8 | **432** | 1 | 148034.8 | **432** | 1 | 10839.4 | **5904** | 1 | 25200.0 | **2536** | 1 | 9796.8 | **6533** | 1 | 9935.6 | **6442** | 1 | 61010.3 | **1056** | 1 | 29619.3 | **2160** | 1 | 11696.1 | **5472** | 1 | 81645.3 | **784** | 1 | 51080.1 | **1253** | 1 | 25230.7 | **2536** | 1 | 10694.0 | **5984** | 1 | 121547.4 | **528** | 1 | 107389.6 | **592** | 1 | 55174.2 | **1160** | 1 | 153050.3 | **416** | 1 | 109654.3 | **584** | 1 | 121547.4 | **528** | 1 | 86769.6 | **738** | 1 | 76448.5 | **840** |
# 各 ISL 详细拆解

## ISL=4000, `h20_96gb` (SOL), BS=1, TTFT=1655.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 862.098 | 52.1% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **13.7236 ms** × 61 层 = **837.139 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (fp8)  → 单次 **0.4092 ms** × 61 层 = **24.959 ms** |
| Logits + Other | 0.014 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0140 ms** × 1 层 = **0.014 ms** |
| * Elementwise / Norm | 4.144 | 0.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0559 ms** × 61 层 = **3.413 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0120 ms** × 61 层 = **0.731 ms** |
| * GEMM | 97.565 | 5.9% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 4000×4096×7168 (fp8)  → 单次 **0.7935 ms** × 61 层 = **48.405 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (fp8)  → 单次 **0.4092 ms** × 61 层 = **24.959 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×2048 (fp8)  → 单次 **0.3968 ms** × 61 层 = **24.202 ms** |
| * MoE Communication | 110.961 | 6.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=4000·topk=8, H=7168, D+C=229,376,000+458,752,000B, intra on bw=450,000,000,000B/s  → 单次 **1.8190 ms** × 61 层 = **110.961 ms** |
| * MoE Compute | 580.854 | 35.1% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **9.5222 ms** × 61 层 = **580.854 ms** |
| **总计** | **1655.636** | **100%** | |

> 通信合计:110.96 ms(6.7%)  — 计算合计:1544.68 ms(93.3%)  — 通信/计算 = 0.07×

## ISL=4000, `b300_sxm` (SOL), BS=39, TTFT=4990.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2169.493 | 43.5% | `context_attention` (query_wideep_context_mla, compute): attn b=39 s=4000 n=?/n_kv=? h=?  → 单次 **35.2056 ms** × 61 层 = **2147.541 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 156000×2112×7168 (nvfp4)  → 单次 **0.3599 ms** × 61 层 = **21.952 ms** |
| Logits + Other | 0.280 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 2,236,416,000B  → 单次 **0.2796 ms** × 1 层 = **0.280 ms** |
| * Elementwise / Norm | 82.827 | 1.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 8,945,664,000B  → 单次 **1.1182 ms** × 61 层 = **68.211 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 1,916,928,000B  → 单次 **0.2396 ms** × 61 层 = **14.617 ms** |
| * GEMM | 85.813 | 1.7% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 156000×4096×7168 (nvfp4)  → 单次 **0.6979 ms** × 61 层 = **42.574 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 156000×2112×7168 (nvfp4)  → 单次 **0.3599 ms** × 61 层 = **21.952 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 156000×7168×2048 (nvfp4)  → 单次 **0.3490 ms** × 61 层 = **21.287 ms** |
| * MoE Communication | 2141.163 | 42.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=156000·topk=8, H=7168, D+C=8,945,664,000+17,891,328,000B, intra on bw=900,000,000,000B/s  → 单次 **35.1010 ms** × 61 层 = **2141.163 ms** |
| * MoE Compute | 510.886 | 10.2% | `context_moe` (query_moe, compute): MoE tok=1248000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **8.3752 ms** × 61 层 = **510.886 ms** |
| **总计** | **4990.462** | **100%** | |

> 通信合计:2141.16 ms(42.9%)  — 计算合计:2849.30 ms(57.1%)  — 通信/计算 = 0.75×

## ISL=4000, `ascend_950pr` (SOL), BS=6, TTFT=4993.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1776.832 | 35.6% | `context_attention` (query_wideep_context_mla, compute): attn b=6 s=4000 n=?/n_kv=? h=?  → 单次 **28.6742 ms** × 61 层 = **1749.128 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 24000×2112×7168 (nvfp4)  → 单次 **0.4542 ms** × 61 层 = **27.704 ms** |
| Logits + Other | 0.215 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 344,064,000B  → 单次 **0.2150 ms** × 1 层 = **0.215 ms** |
| * Elementwise / Norm | 63.713 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,376,256,000B  → 单次 **0.8602 ms** × 61 层 = **52.470 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 294,912,000B  → 单次 **0.1843 ms** × 61 层 = **11.244 ms** |
| * GEMM | 108.298 | 2.2% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 24000×4096×7168 (nvfp4)  → 单次 **0.8808 ms** × 61 层 = **53.729 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 24000×2112×7168 (nvfp4)  → 单次 **0.4542 ms** × 61 层 = **27.704 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 24000×7168×2048 (nvfp4)  → 单次 **0.4404 ms** × 61 层 = **26.865 ms** |
| * MoE Communication | 2399.838 | 48.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=24000·topk=8, H=7168, D+C=1,376,256,000+2,752,512,000B, intra on bw=1.500e+11B/s  → 单次 **39.3416 ms** × 61 层 = **2399.838 ms** |
| * MoE Compute | 644.748 | 12.9% | `context_moe` (query_moe, compute): MoE tok=96000·topk=8, H=7168, I=2048, E=256/EP=4  → 单次 **10.5696 ms** × 61 层 = **644.748 ms** |
| **总计** | **4993.644** | **100%** | |

> 通信合计:2399.84 ms(48.1%)  — 计算合计:2593.81 ms(51.9%)  — 通信/计算 = 0.93×

## ISL=4000, `ppu_m890p` (SOL), BS=10, TTFT=4908.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3029.965 | 61.7% | `context_attention` (query_wideep_context_mla, compute): attn b=10 s=4000 n=?/n_kv=? h=?  → 单次 **48.9420 ms** × 61 层 = **2985.460 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 40000×2112×7168 (nvfp4)  → 单次 **0.7296 ms** × 61 层 = **44.504 ms** |
| Logits + Other | 0.169 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 573,440,000B  → 单次 **0.1687 ms** × 1 层 = **0.169 ms** |
| * Elementwise / Norm | 49.971 | 1.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,293,760,000B  → 单次 **0.6746 ms** × 61 层 = **41.153 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 491,520,000B  → 单次 **0.1446 ms** × 61 层 = **8.818 ms** |
| * GEMM | 173.972 | 3.5% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 40000×4096×7168 (nvfp4)  → 单次 **1.4149 ms** × 61 层 = **86.312 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 40000×2112×7168 (nvfp4)  → 单次 **0.7296 ms** × 61 层 = **44.504 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 40000×7168×2048 (nvfp4)  → 单次 **0.7075 ms** × 61 层 = **43.156 ms** |
| * MoE Communication | 618.511 | 12.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=40000·topk=8, H=7168, D+C=2,293,760,000+4,587,520,000B, intra on bw=800,000,000,000B/s  → 单次 **10.1395 ms** × 61 层 = **618.511 ms** |
| * MoE Compute | 1035.740 | 21.1% | `context_moe` (query_moe, compute): MoE tok=2560000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **16.9794 ms** × 61 层 = **1035.740 ms** |
| **总计** | **4908.328** | **100%** | |

> 通信合计:618.51 ms(12.6%)  — 计算合计:4289.82 ms(87.4%)  — 通信/计算 = 0.14×

## ISL=4000, `h800_sxm` (SOL), BS=1, TTFT=483.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 129.008 | 26.7% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **2.0537 ms** × 61 层 = **125.275 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (fp8)  → 单次 **0.0612 ms** × 61 层 = **3.733 ms** |
| Logits + Other | 0.017 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0171 ms** × 1 层 = **0.017 ms** |
| * Elementwise / Norm | 5.072 | 1.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0685 ms** × 61 层 = **4.177 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0147 ms** × 61 层 = **0.895 ms** |
| * GEMM | 14.593 | 3.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 4000×4096×7168 (fp8)  → 单次 **0.1187 ms** × 61 层 = **7.240 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (fp8)  → 单次 **0.0612 ms** × 61 层 = **3.733 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×2048 (fp8)  → 单次 **0.0593 ms** × 61 层 = **3.620 ms** |
| * MoE Communication | 248.137 | 51.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=4000·topk=8, H=7168, D+C=229,376,000+458,752,000B, intra on bw=200,000,000,000B/s  → 单次 **4.0678 ms** × 61 层 = **248.137 ms** |
| * MoE Compute | 86.879 | 18.0% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **1.4242 ms** × 61 层 = **86.879 ms** |
| **总计** | **483.705** | **100%** | |

> 通信合计:248.14 ms(51.3%)  — 计算合计:235.57 ms(48.7%)  — 通信/计算 = 1.05×

## ISL=4000, `rtx4090_48gb` (SOL), BS=1, TTFT=2472.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 386.621 | 15.6% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **6.1548 ms** × 61 层 = **375.444 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (fp8)  → 单次 **0.1832 ms** × 61 层 = **11.177 ms** |
| Logits + Other | 0.057 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0569 ms** × 1 层 = **0.057 ms** |
| * Elementwise / Norm | 16.855 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.2276 ms** × 61 层 = **13.881 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0488 ms** × 61 层 = **2.974 ms** |
| * GEMM | 43.690 | 1.8% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 4000×4096×7168 (fp8)  → 单次 **0.3553 ms** × 61 层 = **21.676 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (fp8)  → 单次 **0.1832 ms** × 61 层 = **11.177 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×2048 (fp8)  → 单次 **0.1777 ms** × 61 层 = **10.838 ms** |
| * MoE Communication | 1764.909 | 71.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=4000·topk=8, H=7168, D+C=229,376,000+458,752,000B, intra on bw=28,000,000,000B/s  → 单次 **28.9329 ms** × 61 层 = **1764.909 ms** |
| * MoE Compute | 260.110 | 10.5% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **4.2641 ms** × 61 层 = **260.110 ms** |
| **总计** | **2472.243** | **100%** | |

> 通信合计:1764.91 ms(71.4%)  — 计算合计:707.33 ms(28.6%)  — 通信/计算 = 2.50×

## ISL=4000, `l20` (SOL), BS=1, TTFT=2950.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 533.851 | 18.1% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **8.4983 ms** × 61 层 = **518.396 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (fp8)  → 单次 **0.2534 ms** × 61 层 = **15.456 ms** |
| Logits + Other | 0.066 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0664 ms** × 1 层 = **0.066 ms** |
| * Elementwise / Norm | 19.665 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.2655 ms** × 61 层 = **16.194 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0569 ms** × 61 层 = **3.470 ms** |
| * GEMM | 60.417 | 2.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 4000×4096×7168 (fp8)  → 单次 **0.4914 ms** × 61 层 = **29.974 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (fp8)  → 单次 **0.2534 ms** × 61 层 = **15.456 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×2048 (fp8)  → 单次 **0.2457 ms** × 61 层 = **14.987 ms** |
| * MoE Communication | 1976.552 | 67.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=4000·topk=8, H=7168, D+C=229,376,000+458,752,000B, intra on bw=25,000,000,000B/s  → 单次 **32.4025 ms** × 61 层 = **1976.552 ms** |
| * MoE Compute | 359.692 | 12.2% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **5.8966 ms** × 61 层 = **359.692 ms** |
| **总计** | **2950.244** | **100%** | |

> 通信合计:1976.55 ms(67.0%)  — 计算合计:973.69 ms(33.0%)  — 通信/计算 = 2.03×

## ISL=4000, `rtx_pro_6000` (SOL), BS=3, TTFT=4226.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 805.291 | 19.1% | `context_attention` (query_wideep_context_mla, compute): attn b=3 s=4000 n=?/n_kv=? h=?  → 单次 **13.0198 ms** × 61 层 = **794.209 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 12000×2112×7168 (nvfp4)  → 单次 **0.1817 ms** × 61 层 = **11.082 ms** |
| Logits + Other | 0.108 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 172,032,000B  → 单次 **0.1077 ms** × 1 层 = **0.108 ms** |
| * Elementwise / Norm | 31.916 | 0.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 688,128,000B  → 单次 **0.4309 ms** × 61 层 = **26.284 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 147,456,000B  → 单次 **0.0923 ms** × 61 层 = **5.632 ms** |
| * GEMM | 43.319 | 1.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 12000×4096×7168 (nvfp4)  → 单次 **0.3523 ms** × 61 层 = **21.492 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 12000×2112×7168 (nvfp4)  → 单次 **0.1817 ms** × 61 层 = **11.082 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 12000×7168×2048 (nvfp4)  → 单次 **0.1762 ms** × 61 层 = **10.746 ms** |
| * MoE Communication | 3087.676 | 73.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=12000·topk=8, H=7168, D+C=688,128,000+1,376,256,000B, intra on bw=48,000,000,000B/s  → 单次 **50.6176 ms** × 61 层 = **3087.676 ms** |
| * MoE Compute | 257.899 | 6.1% | `context_moe` (query_moe, compute): MoE tok=96000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **4.2279 ms** × 61 层 = **257.899 ms** |
| **总计** | **4226.210** | **100%** | |

> 通信合计:3087.68 ms(73.1%)  — 计算合计:1138.53 ms(26.9%)  — 通信/计算 = 2.71×

## ISL=4000, `h20` (SOL), BS=3, TTFT=4964.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2586.293 | 52.1% | `context_attention` (query_wideep_context_mla, compute): attn b=3 s=4000 n=?/n_kv=? h=?  → 单次 **41.1708 ms** × 61 层 = **2511.417 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 12000×2112×7168 (fp8)  → 单次 **1.2275 ms** × 61 层 = **74.876 ms** |
| Logits + Other | 0.042 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 172,032,000B  → 单次 **0.0420 ms** × 1 层 = **0.042 ms** |
| * Elementwise / Norm | 12.432 | 0.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 688,128,000B  → 单次 **0.1678 ms** × 61 层 = **10.238 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 147,456,000B  → 单次 **0.0360 ms** × 61 层 = **2.194 ms** |
| * GEMM | 292.696 | 5.9% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 12000×4096×7168 (fp8)  → 单次 **2.3806 ms** × 61 层 = **145.214 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 12000×2112×7168 (fp8)  → 单次 **1.2275 ms** × 61 层 = **74.876 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 12000×7168×2048 (fp8)  → 单次 **1.1903 ms** × 61 层 = **72.607 ms** |
| * MoE Communication | 330.442 | 6.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=12000·topk=8, H=7168, D+C=688,128,000+1,376,256,000B, intra on bw=450,000,000,000B/s  → 单次 **5.4171 ms** × 61 层 = **330.442 ms** |
| * MoE Compute | 1742.563 | 35.1% | `context_moe` (query_moe, compute): MoE tok=96000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **28.5666 ms** × 61 层 = **1742.563 ms** |
| **总计** | **4964.469** | **100%** | |

> 通信合计:330.44 ms(6.7%)  — 计算合计:4634.03 ms(93.3%)  — 通信/计算 = 0.07×

## ISL=4000, `mi308x` (SOL), BS=3, TTFT=3781.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1885.573 | 49.9% | `context_attention` (query_wideep_context_mla, compute): attn b=3 s=4000 n=?/n_kv=? h=?  → 单次 **30.0161 ms** × 61 层 = **1830.984 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 12000×2112×7168 (fp8)  → 单次 **0.8949 ms** × 61 层 = **54.589 ms** |
| Logits + Other | 0.032 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 172,032,000B  → 单次 **0.0325 ms** × 1 层 = **0.032 ms** |
| * Elementwise / Norm | 9.617 | 0.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 688,128,000B  → 单次 **0.1298 ms** × 61 层 = **7.920 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 147,456,000B  → 单次 **0.0278 ms** × 61 层 = **1.697 ms** |
| * GEMM | 213.394 | 5.6% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 12000×4096×7168 (fp8)  → 单次 **1.7356 ms** × 61 层 = **105.870 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 12000×2112×7168 (fp8)  → 单次 **0.8949 ms** × 61 层 = **54.589 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 12000×7168×2048 (fp8)  → 单次 **0.8678 ms** × 61 层 = **52.935 ms** |
| * MoE Communication | 402.774 | 10.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=12000·topk=8, H=7168, D+C=688,128,000+1,376,256,000B, intra on bw=4.480e+11B/s  → 单次 **6.6029 ms** × 61 层 = **402.774 ms** |
| * MoE Compute | 1270.440 | 33.6% | `context_moe` (query_moe, compute): MoE tok=96000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **20.8269 ms** × 61 层 = **1270.440 ms** |
| **总计** | **3781.832** | **100%** | |

> 通信合计:402.77 ms(10.7%)  — 计算合计:3379.06 ms(89.3%)  — 通信/计算 = 0.12×

## ISL=4000, `mi355x` (SOL), BS=27, TTFT=4958.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1349.073 | 27.2% | `context_attention` (query_wideep_context_mla, compute): attn b=27 s=4000 n=?/n_kv=? h=?  → 单次 **21.7911 ms** × 61 层 = **1329.257 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 108000×2112×7168 (nvfp4)  → 单次 **0.3249 ms** × 61 层 = **19.816 ms** |
| Logits + Other | 0.194 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,548,288,000B  → 单次 **0.1935 ms** × 1 层 = **0.194 ms** |
| * Elementwise / Norm | 57.342 | 1.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 6,193,152,000B  → 单次 **0.7741 ms** × 61 层 = **47.223 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 1,327,104,000B  → 单次 **0.1659 ms** × 61 层 = **10.119 ms** |
| * GEMM | 77.463 | 1.6% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 108000×4096×7168 (nvfp4)  → 单次 **0.6300 ms** × 61 层 = **38.431 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 108000×2112×7168 (nvfp4)  → 单次 **0.3249 ms** × 61 层 = **19.816 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 108000×7168×2048 (nvfp4)  → 单次 **0.3150 ms** × 61 层 = **19.216 ms** |
| * MoE Communication | 3013.437 | 60.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=108000·topk=8, H=7168, D+C=6,193,152,000+12,386,304,000B, intra on bw=5.375e+11B/s  → 单次 **49.4006 ms** × 61 层 = **3013.437 ms** |
| * MoE Compute | 461.175 | 9.3% | `context_moe` (query_moe, compute): MoE tok=864000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **7.5602 ms** × 61 层 = **461.175 ms** |
| **总计** | **4958.684** | **100%** | |

> 通信合计:3013.44 ms(60.8%)  — 计算合计:1945.25 ms(39.2%)  — 通信/计算 = 1.55×

## ISL=4000, `ppu_m530` (SOL), BS=5, TTFT=4232.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2555.839 | 60.4% | `context_attention` (query_wideep_context_mla, compute): attn b=5 s=4000 n=?/n_kv=? h=?  → 单次 **41.2824 ms** × 61 层 = **2518.223 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 20000×2112×7168 (nvfp4)  → 单次 **0.6167 ms** × 61 层 = **37.616 ms** |
| Logits + Other | 0.119 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 286,720,000B  → 单次 **0.1195 ms** × 1 层 = **0.119 ms** |
| * Elementwise / Norm | 35.396 | 0.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,146,880,000B  → 单次 **0.4779 ms** × 61 层 = **29.150 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 245,760,000B  → 单次 **0.1024 ms** × 61 层 = **6.246 ms** |
| * GEMM | 147.044 | 3.5% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 20000×4096×7168 (nvfp4)  → 单次 **1.1959 ms** × 61 层 = **72.952 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 20000×2112×7168 (nvfp4)  → 单次 **0.6167 ms** × 61 层 = **37.616 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 20000×7168×2048 (nvfp4)  → 单次 **0.5980 ms** × 61 层 = **36.476 ms** |
| * MoE Communication | 618.511 | 14.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=20000·topk=8, H=7168, D+C=1,146,880,000+2,293,760,000B, intra on bw=400,000,000,000B/s  → 单次 **10.1395 ms** × 61 层 = **618.511 ms** |
| * MoE Compute | 875.422 | 20.7% | `context_moe` (query_moe, compute): MoE tok=1280000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **14.3512 ms** × 61 层 = **875.422 ms** |
| **总计** | **4232.332** | **100%** | |

> 通信合计:618.51 ms(14.6%)  — 计算合计:3613.82 ms(85.4%)  — 通信/计算 = 0.17×

## ISL=4000, `rtx4090` (SOL), BS=1, TTFT=2472.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 386.621 | 15.6% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **6.1548 ms** × 61 层 = **375.444 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (fp8)  → 单次 **0.1832 ms** × 61 层 = **11.177 ms** |
| Logits + Other | 0.057 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0569 ms** × 1 层 = **0.057 ms** |
| * Elementwise / Norm | 16.855 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.2276 ms** × 61 层 = **13.881 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0488 ms** × 61 层 = **2.974 ms** |
| * GEMM | 43.690 | 1.8% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 4000×4096×7168 (fp8)  → 单次 **0.3553 ms** × 61 层 = **21.676 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (fp8)  → 单次 **0.1832 ms** × 61 层 = **11.177 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×2048 (fp8)  → 单次 **0.1777 ms** × 61 层 = **10.838 ms** |
| * MoE Communication | 1764.909 | 71.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=4000·topk=8, H=7168, D+C=229,376,000+458,752,000B, intra on bw=28,000,000,000B/s  → 单次 **28.9329 ms** × 61 层 = **1764.909 ms** |
| * MoE Compute | 260.110 | 10.5% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **4.2641 ms** × 61 层 = **260.110 ms** |
| **总计** | **2472.243** | **100%** | |

> 通信合计:1764.91 ms(71.4%)  — 计算合计:707.33 ms(28.6%)  — 通信/计算 = 2.50×

## ISL=4000, `rtx_pro_5000` (SOL), BS=2, TTFT=3367.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 917.811 | 27.3% | `context_attention` (query_wideep_context_mla, compute): attn b=2 s=4000 n=?/n_kv=? h=?  → 单次 **14.8255 ms** × 61 层 = **904.355 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 8000×2112×7168 (nvfp4)  → 单次 **0.2206 ms** × 61 层 = **13.457 ms** |
| Logits + Other | 0.085 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0853 ms** × 1 层 = **0.085 ms** |
| * Elementwise / Norm | 25.283 | 0.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.3413 ms** × 61 层 = **20.821 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0731 ms** × 61 层 = **4.462 ms** |
| * GEMM | 52.604 | 1.6% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 8000×4096×7168 (nvfp4)  → 单次 **0.4278 ms** × 61 层 = **26.098 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 8000×2112×7168 (nvfp4)  → 单次 **0.2206 ms** × 61 层 = **13.457 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 8000×7168×2048 (nvfp4)  → 单次 **0.2139 ms** × 61 层 = **13.049 ms** |
| * MoE Communication | 2058.858 | 61.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=8000·topk=8, H=7168, D+C=458,752,000+917,504,000B, intra on bw=48,000,000,000B/s  → 单次 **33.7518 ms** × 61 层 = **2058.858 ms** |
| * MoE Compute | 313.175 | 9.3% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **5.1340 ms** × 61 层 = **313.175 ms** |
| **总计** | **3367.816** | **100%** | |

> 通信合计:2058.86 ms(61.1%)  — 计算合计:1308.96 ms(38.9%)  — 通信/计算 = 1.57×

## ISL=4000, `rtx5090` (SOL), BS=1, TTFT=1459.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 300.099 | 20.6% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **4.8475 ms** × 61 层 = **295.696 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (nvfp4)  → 单次 **0.0722 ms** × 61 层 = **4.403 ms** |
| Logits + Other | 0.032 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0319 ms** × 1 层 = **0.032 ms** |
| * Elementwise / Norm | 9.439 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.1274 ms** × 61 层 = **7.773 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0273 ms** × 61 层 = **1.666 ms** |
| * GEMM | 17.211 | 1.2% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 4000×4096×7168 (nvfp4)  → 单次 **0.1400 ms** × 61 层 = **8.539 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (nvfp4)  → 单次 **0.0722 ms** × 61 层 = **4.403 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×2048 (nvfp4)  → 单次 **0.0700 ms** × 61 层 = **4.269 ms** |
| * MoE Communication | 1030.039 | 70.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=4000·topk=8, H=7168, D+C=229,376,000+458,752,000B, intra on bw=48,000,000,000B/s  → 单次 **16.8859 ms** × 61 层 = **1030.039 ms** |
| * MoE Compute | 102.463 | 7.0% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **1.6797 ms** × 61 层 = **102.463 ms** |
| **总计** | **1459.282** | **100%** | |

> 通信合计:1030.04 ms(70.6%)  — 计算合计:429.24 ms(29.4%)  — 通信/计算 = 2.40×

## ISL=4000, `h100_sxm` (SOL), BS=1, TTFT=346.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 129.010 | 37.2% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **2.0537 ms** × 61 层 = **125.275 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (fp8)  → 单次 **0.0612 ms** × 61 层 = **3.735 ms** |
| Logits + Other | 0.017 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0171 ms** × 1 层 = **0.017 ms** |
| * Elementwise / Norm | 5.072 | 1.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0685 ms** × 61 层 = **4.177 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0147 ms** × 61 层 = **0.895 ms** |
| * GEMM | 14.600 | 4.2% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 4000×4096×7168 (fp8)  → 单次 **0.1187 ms** × 61 层 = **7.244 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (fp8)  → 单次 **0.0612 ms** × 61 层 = **3.735 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×2048 (fp8)  → 单次 **0.0594 ms** × 61 层 = **3.622 ms** |
| * MoE Communication | 110.961 | 32.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=4000·topk=8, H=7168, D+C=229,376,000+458,752,000B, intra on bw=450,000,000,000B/s  → 单次 **1.8190 ms** × 61 层 = **110.961 ms** |
| * MoE Compute | 86.923 | 25.1% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **1.4250 ms** × 61 层 = **86.923 ms** |
| **总计** | **346.582** | **100%** | |

> 通信合计:110.96 ms(32.0%)  — 计算合计:235.62 ms(68.0%)  — 通信/计算 = 0.47×

## ISL=4000, `ppu_m890l` (SOL), BS=9, TTFT=4736.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2954.809 | 62.4% | `context_attention` (query_wideep_context_mla, compute): attn b=9 s=4000 n=?/n_kv=? h=?  → 单次 **47.7280 ms** × 61 层 = **2911.408 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 36000×2112×7168 (nvfp4)  → 单次 **0.7115 ms** × 61 层 = **43.401 ms** |
| Logits + Other | 0.152 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 516,096,000B  → 单次 **0.1518 ms** × 1 层 = **0.152 ms** |
| * Elementwise / Norm | 44.974 | 0.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,064,384,000B  → 单次 **0.6072 ms** × 61 层 = **37.037 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 442,368,000B  → 单次 **0.1301 ms** × 61 层 = **7.937 ms** |
| * GEMM | 169.657 | 3.6% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 36000×4096×7168 (nvfp4)  → 单次 **1.3798 ms** × 61 层 = **84.171 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 36000×2112×7168 (nvfp4)  → 单次 **0.7115 ms** × 61 层 = **43.401 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 36000×7168×2048 (nvfp4)  → 单次 **0.6899 ms** × 61 层 = **42.085 ms** |
| * MoE Communication | 556.782 | 11.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=36000·topk=8, H=7168, D+C=2,064,384,000+4,128,768,000B, intra on bw=800,000,000,000B/s  → 单次 **9.1276 ms** × 61 层 = **556.782 ms** |
| * MoE Compute | 1010.050 | 21.3% | `context_moe` (query_moe, compute): MoE tok=2304000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **16.5582 ms** × 61 层 = **1010.050 ms** |
| **总计** | **4736.423** | **100%** | |

> 通信合计:556.78 ms(11.8%)  — 计算合计:4179.64 ms(88.2%)  — 通信/计算 = 0.13×

## ISL=4000, `b200_sxm` (SOL), BS=33, TTFT=4462.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1844.238 | 41.3% | `context_attention` (query_wideep_context_mla, compute): attn b=33 s=4000 n=?/n_kv=? h=?  → 单次 **29.7893 ms** × 61 层 = **1817.150 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 132000×2112×7168 (nvfp4)  → 单次 **0.4441 ms** × 61 层 = **27.088 ms** |
| Logits + Other | 0.237 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,892,352,000B  → 单次 **0.2365 ms** × 1 层 = **0.237 ms** |
| * Elementwise / Norm | 70.085 | 1.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 7,569,408,000B  → 单次 **0.9462 ms** × 61 层 = **57.717 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 1,622,016,000B  → 单次 **0.2028 ms** × 61 层 = **12.368 ms** |
| * GEMM | 105.891 | 2.4% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 132000×4096×7168 (nvfp4)  → 单次 **0.8612 ms** × 61 层 = **52.535 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 132000×2112×7168 (nvfp4)  → 单次 **0.4441 ms** × 61 层 = **27.088 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 132000×7168×2048 (nvfp4)  → 单次 **0.4306 ms** × 61 层 = **26.268 ms** |
| * MoE Communication | 1811.941 | 40.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=132000·topk=8, H=7168, D+C=7,569,408,000+15,138,816,000B, intra on bw=900,000,000,000B/s  → 单次 **29.7040 ms** × 61 层 = **1811.941 ms** |
| * MoE Compute | 630.421 | 14.1% | `context_moe` (query_moe, compute): MoE tok=1056000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **10.3348 ms** × 61 层 = **630.421 ms** |
| **总计** | **4462.812** | **100%** | |

> 通信合计:1811.94 ms(40.6%)  — 计算合计:2650.87 ms(59.4%)  — 通信/计算 = 0.68×

## ISL=4000, `gb200` (SOL), BS=39, TTFT=4969.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1961.599 | 39.5% | `context_attention` (query_wideep_context_mla, compute): attn b=39 s=4000 n=?/n_kv=? h=?  → 单次 **31.6850 ms** × 61 层 = **1932.787 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 156000×2112×7168 (nvfp4)  → 单次 **0.4723 ms** × 61 层 = **28.812 ms** |
| Logits + Other | 0.280 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 2,236,416,000B  → 单次 **0.2796 ms** × 1 层 = **0.280 ms** |
| * Elementwise / Norm | 82.827 | 1.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 8,945,664,000B  → 单次 **1.1182 ms** × 61 层 = **68.211 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 1,916,928,000B  → 单次 **0.2396 ms** × 61 层 = **14.617 ms** |
| * GEMM | 112.629 | 2.3% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 156000×4096×7168 (nvfp4)  → 单次 **0.9160 ms** × 61 层 = **55.878 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 156000×2112×7168 (nvfp4)  → 单次 **0.4723 ms** × 61 层 = **28.812 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 156000×7168×2048 (nvfp4)  → 单次 **0.4580 ms** × 61 层 = **27.939 ms** |
| * MoE Communication | 2141.163 | 43.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=156000·topk=8, H=7168, D+C=8,945,664,000+17,891,328,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **35.1010 ms** × 61 层 = **2141.163 ms** |
| * MoE Compute | 670.538 | 13.5% | `context_moe` (query_moe, compute): MoE tok=9984000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **10.9924 ms** × 61 层 = **670.538 ms** |
| **总计** | **4969.037** | **100%** | |

> 通信合计:2141.16 ms(43.1%)  — 计算合计:2827.87 ms(56.9%)  — 通信/计算 = 0.76×

## ISL=4000, `h200_sxm` (SOL), BS=13, TTFT=4470.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1677.124 | 37.5% | `context_attention` (query_wideep_context_mla, compute): attn b=13 s=4000 n=?/n_kv=? h=?  → 单次 **26.6979 ms** × 61 层 = **1628.570 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 52000×2112×7168 (fp8)  → 单次 **0.7960 ms** × 61 层 = **48.554 ms** |
| Logits + Other | 0.155 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 745,472,000B  → 单次 **0.1553 ms** × 1 层 = **0.155 ms** |
| * Elementwise / Norm | 46.015 | 1.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,981,888,000B  → 单次 **0.6212 ms** × 61 层 = **37.895 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 638,976,000B  → 单次 **0.1331 ms** × 61 层 = **8.120 ms** |
| * GEMM | 189.804 | 4.2% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 52000×4096×7168 (fp8)  → 单次 **1.5437 ms** × 61 层 = **94.166 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 52000×2112×7168 (fp8)  → 单次 **0.7960 ms** × 61 层 = **48.554 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 52000×7168×2048 (fp8)  → 单次 **0.7719 ms** × 61 层 = **47.083 ms** |
| * MoE Communication | 1427.849 | 31.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=52000·topk=8, H=7168, D+C=2,981,888,000+5,963,776,000B, intra on bw=450,000,000,000B/s  → 单次 **23.4074 ms** × 61 层 = **1427.849 ms** |
| * MoE Compute | 1129.994 | 25.3% | `context_moe` (query_moe, compute): MoE tok=416000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **18.5245 ms** × 61 层 = **1129.994 ms** |
| **总计** | **4470.941** | **100%** | |

> 通信合计:1427.85 ms(31.9%)  — 计算合计:3043.09 ms(68.1%)  — 通信/计算 = 0.47×

## ISL=4000, `gb300` (SOL), BS=41, TTFT=4939.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2052.097 | 41.5% | `context_attention` (query_wideep_context_mla, compute): attn b=41 s=4000 n=?/n_kv=? h=?  → 单次 **33.3099 ms** × 61 层 = **2031.904 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 164000×2112×7168 (nvfp4)  → 单次 **0.3310 ms** × 61 层 = **20.193 ms** |
| Logits + Other | 0.294 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 2,351,104,000B  → 单次 **0.2939 ms** × 1 层 = **0.294 ms** |
| * Elementwise / Norm | 87.075 | 1.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 9,404,416,000B  → 单次 **1.1756 ms** × 61 层 = **71.709 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 2,015,232,000B  → 单次 **0.2519 ms** × 61 层 = **15.366 ms** |
| * GEMM | 78.937 | 1.6% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 164000×4096×7168 (nvfp4)  → 单次 **0.6420 ms** × 61 层 = **39.162 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 164000×2112×7168 (nvfp4)  → 单次 **0.3310 ms** × 61 层 = **20.193 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 164000×7168×2048 (nvfp4)  → 单次 **0.3210 ms** × 61 层 = **19.581 ms** |
| * MoE Communication | 2250.904 | 45.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=164000·topk=8, H=7168, D+C=9,404,416,000+18,808,832,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **36.9001 ms** × 61 层 = **2250.904 ms** |
| * MoE Compute | 469.950 | 9.5% | `context_moe` (query_moe, compute): MoE tok=10496000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **7.7041 ms** × 61 层 = **469.950 ms** |
| **总计** | **4939.257** | **100%** | |

> 通信合计:2250.90 ms(45.6%)  — 计算合计:2688.35 ms(54.4%)  — 通信/计算 = 0.84×

## ISL=32000, `b300_sxm` (SOL), BS=2, TTFT=4038.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2880.013 | 71.3% | `context_attention` (query_wideep_context_mla, compute): attn b=2 s=32000 n=?/n_kv=? h=?  → 单次 **47.0657 ms** × 61 层 = **2871.007 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1476 ms** × 61 层 = **9.006 ms** |
| Logits + Other | 0.115 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 33.980 | 0.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 61 层 = **5.997 ms** |
| * GEMM | 35.205 | 0.9% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.2863 ms** × 61 层 = **17.466 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1476 ms** × 61 层 = **9.006 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.1432 ms** × 61 层 = **8.733 ms** |
| * MoE Communication | 879.145 | 21.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=900,000,000,000B/s  → 单次 **14.4122 ms** × 61 层 = **879.145 ms** |
| * MoE Compute | 209.594 | 5.2% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **3.4360 ms** × 61 层 = **209.594 ms** |
| **总计** | **4038.053** | **100%** | |

> 通信合计:879.15 ms(21.8%)  — 计算合计:3158.91 ms(78.2%)  — 通信/计算 = 0.28×

## ISL=32000, `h200_sxm` (SOL), BS=1, TTFT=5015.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3295.686 | 65.7% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **53.5378 ms** × 61 层 = **3265.806 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **0.4898 ms** × 61 层 = **29.880 ms** |
| Logits + Other | 0.096 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0956 ms** × 1 层 = **0.096 ms** |
| * Elementwise / Norm | 28.317 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.3823 ms** × 61 层 = **23.320 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0819 ms** × 61 层 = **4.997 ms** |
| * GEMM | 116.802 | 2.3% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **0.9500 ms** × 61 层 = **57.948 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **0.4898 ms** × 61 层 = **29.880 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **0.4750 ms** × 61 层 = **28.974 ms** |
| * MoE Communication | 879.145 | 17.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=450,000,000,000B/s  → 单次 **14.4122 ms** × 61 层 = **879.145 ms** |
| * MoE Compute | 695.381 | 13.9% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **11.3997 ms** × 61 层 = **695.381 ms** |
| **总计** | **5015.427** | **100%** | |

> 通信合计:879.15 ms(17.5%)  — 计算合计:4136.28 ms(82.5%)  — 通信/计算 = 0.21×

## ISL=32000, `b200_sxm` (SOL), BS=2, TTFT=4154.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2884.140 | 69.4% | `context_attention` (query_wideep_context_mla, compute): attn b=2 s=32000 n=?/n_kv=? h=?  → 单次 **47.0657 ms** × 61 层 = **2871.007 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.2153 ms** × 61 层 = **13.134 ms** |
| Logits + Other | 0.115 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 33.980 | 0.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 61 层 = **5.997 ms** |
| * GEMM | 51.341 | 1.2% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.4176 ms** × 61 层 = **25.472 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.2153 ms** × 61 层 = **13.134 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.2088 ms** × 61 层 = **12.736 ms** |
| * MoE Communication | 879.145 | 21.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=900,000,000,000B/s  → 单次 **14.4122 ms** × 61 层 = **879.145 ms** |
| * MoE Compute | 305.659 | 7.4% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **5.0108 ms** × 61 层 = **305.659 ms** |
| **总计** | **4154.381** | **100%** | |

> 通信合计:879.15 ms(21.2%)  — 计算合计:3275.24 ms(78.8%)  — 通信/计算 = 0.27×

## ISL=32000, `mi355x` (SOL), BS=2, TTFT=4718.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2578.605 | 54.7% | `context_attention` (query_wideep_context_mla, compute): attn b=2 s=32000 n=?/n_kv=? h=?  → 单次 **42.0797 ms** × 61 层 = **2566.862 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1925 ms** × 61 层 = **11.743 ms** |
| Logits + Other | 0.115 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 33.980 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 61 层 = **5.997 ms** |
| * GEMM | 45.904 | 1.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.3733 ms** × 61 层 = **22.774 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1925 ms** × 61 层 = **11.743 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.1867 ms** × 61 层 = **11.387 ms** |
| * MoE Communication | 1786.238 | 37.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=5.375e+11B/s  → 单次 **29.2826 ms** × 61 层 = **1786.238 ms** |
| * MoE Compute | 273.289 | 5.8% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **4.4801 ms** × 61 层 = **273.289 ms** |
| **总计** | **4718.131** | **100%** | |

> 通信合计:1786.24 ms(37.9%)  — 计算合计:2931.89 ms(62.1%)  — 通信/计算 = 0.61×

## ISL=32000, `ascend_950pr` (SOL), BS=1, TTFT=11925.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7636.662 | 64.0% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **124.5856 ms** × 61 层 = **7599.724 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.6056 ms** × 61 层 = **36.939 ms** |
| Logits + Other | 0.287 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.2867 ms** × 1 层 = **0.287 ms** |
| * Elementwise / Norm | 84.951 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.1469 ms** × 61 层 = **69.960 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2458 ms** × 61 层 = **14.991 ms** |
| * GEMM | 144.397 | 1.2% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.1744 ms** × 61 层 = **71.639 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.6056 ms** × 61 层 = **36.939 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.5872 ms** × 61 层 = **35.819 ms** |
| * MoE Communication | 3199.377 | 26.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=1.500e+11B/s  → 单次 **52.4488 ms** × 61 层 = **3199.377 ms** |
| * MoE Compute | 859.665 | 7.2% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=4  → 单次 **14.0929 ms** × 61 层 = **859.665 ms** |
| **总计** | **11925.338** | **100%** | |

> 通信合计:3199.38 ms(26.8%)  — 计算合计:8725.96 ms(73.2%)  — 通信/计算 = 0.37×

## ISL=32000, `h20` (SOL), BS=1, TTFT=28363.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 22023.199 | 77.6% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **357.7628 ms** × 61 层 = **21823.531 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **3.2733 ms** × 61 层 = **199.669 ms** |
| Logits + Other | 0.112 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1119 ms** × 1 层 = **0.112 ms** |
| * Elementwise / Norm | 33.152 | 0.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.4476 ms** × 61 层 = **27.301 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0959 ms** × 61 层 = **5.850 ms** |
| * GEMM | 780.523 | 2.8% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **6.3481 ms** × 61 层 = **387.236 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **3.2733 ms** × 61 层 = **199.669 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **3.1741 ms** × 61 层 = **193.618 ms** |
| * MoE Communication | 879.145 | 3.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=450,000,000,000B/s  → 单次 **14.4122 ms** × 61 层 = **879.145 ms** |
| * MoE Compute | 4646.835 | 16.4% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **76.1776 ms** × 61 层 = **4646.835 ms** |
| **总计** | **28362.967** | **100%** | |

> 通信合计:879.15 ms(3.1%)  — 计算合计:27483.82 ms(96.9%)  — 通信/计算 = 0.03×

## ISL=32000, `rtx4090` (SOL), BS=1, TTFT=26553.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9876.936 | 37.2% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **160.4512 ms** × 61 层 = **9787.523 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **1.4658 ms** × 61 层 = **89.413 ms** |
| Logits + Other | 0.455 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.4551 ms** × 1 层 = **0.455 ms** |
| * Elementwise / Norm | 134.843 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.8204 ms** × 61 层 = **111.047 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.3901 ms** × 61 层 = **23.796 ms** |
| * GEMM | 349.523 | 1.3% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **2.8427 ms** × 61 层 = **173.407 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **1.4658 ms** × 61 层 = **89.413 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **1.4214 ms** × 61 层 = **86.703 ms** |
| * MoE Communication | 14110.735 | 53.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=28,000,000,000B/s  → 单次 **231.3235 ms** × 61 层 = **14110.735 ms** |
| * MoE Compute | 2080.882 | 7.8% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **34.1128 ms** × 61 层 = **2080.882 ms** |
| **总计** | **26553.375** | **100%** | |

> 通信合计:14110.74 ms(53.1%)  — 计算合计:12442.64 ms(46.9%)  — 通信/计算 = 1.13×

## ISL=32000, `h100_sxm` (SOL), BS=1, TTFT=5027.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3295.686 | 65.6% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **53.5378 ms** × 61 层 = **3265.806 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **0.4898 ms** × 61 层 = **29.880 ms** |
| Logits + Other | 0.137 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1369 ms** × 1 层 = **0.137 ms** |
| * Elementwise / Norm | 40.574 | 0.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5478 ms** × 61 层 = **33.414 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1174 ms** × 61 层 = **7.160 ms** |
| * GEMM | 116.802 | 2.3% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **0.9500 ms** × 61 层 = **57.948 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **0.4898 ms** × 61 层 = **29.880 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **0.4750 ms** × 61 层 = **28.974 ms** |
| * MoE Communication | 879.145 | 17.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=450,000,000,000B/s  → 单次 **14.4122 ms** × 61 层 = **879.145 ms** |
| * MoE Compute | 695.381 | 13.8% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **11.3997 ms** × 61 层 = **695.381 ms** |
| **总计** | **5027.725** | **100%** | |

> 通信合计:879.15 ms(17.5%)  — 计算合计:4148.58 ms(82.5%)  — 通信/计算 = 0.21×

## ISL=32000, `rtx_pro_6000` (SOL), BS=1, TTFT=16051.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6931.009 | 43.2% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **113.1387 ms** × 61 层 = **6901.458 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.4844 ms** × 61 层 = **29.551 ms** |
| Logits + Other | 0.287 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.2873 ms** × 1 层 = **0.287 ms** |
| * Elementwise / Norm | 85.111 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.1490 ms** × 61 层 = **70.091 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2462 ms** × 61 层 = **15.020 ms** |
| * GEMM | 115.517 | 0.7% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.9395 ms** × 61 层 = **57.311 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.4844 ms** × 61 层 = **29.551 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.4698 ms** × 61 层 = **28.655 ms** |
| * MoE Communication | 8231.771 | 51.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=48,000,000,000B/s  → 单次 **134.9471 ms** × 61 层 = **8231.771 ms** |
| * MoE Compute | 687.732 | 4.3% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **11.2743 ms** × 61 层 = **687.732 ms** |
| **总计** | **16051.427** | **100%** | |

> 通信合计:8231.77 ms(51.3%)  — 计算合计:7819.66 ms(48.7%)  — 通信/计算 = 1.05×

## ISL=32000, `gb200` (SOL), BS=2, TTFT=3830.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2595.726 | 67.8% | `context_attention` (query_wideep_context_mla, compute): attn b=2 s=32000 n=?/n_kv=? h=?  → 单次 **42.3591 ms** × 61 层 = **2583.906 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1938 ms** × 61 层 = **11.820 ms** |
| Logits + Other | 0.115 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 33.980 | 0.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 61 层 = **5.997 ms** |
| * GEMM | 46.207 | 1.2% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.3758 ms** × 61 层 = **22.924 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1938 ms** × 61 层 = **11.820 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.1879 ms** × 61 层 = **11.462 ms** |
| * MoE Communication | 879.145 | 23.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **14.4122 ms** × 61 层 = **879.145 ms** |
| * MoE Compute | 275.093 | 7.2% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **4.5097 ms** × 61 层 = **275.093 ms** |
| **总计** | **3830.267** | **100%** | |

> 通信合计:879.15 ms(23.0%)  — 计算合计:2951.12 ms(77.0%)  — 通信/计算 = 0.30×

## ISL=32000, `h20_96gb` (SOL), BS=1, TTFT=28363.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 22023.199 | 77.6% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **357.7628 ms** × 61 层 = **21823.531 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **3.2733 ms** × 61 层 = **199.669 ms** |
| Logits + Other | 0.112 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1119 ms** × 1 层 = **0.112 ms** |
| * Elementwise / Norm | 33.152 | 0.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.4476 ms** × 61 层 = **27.301 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0959 ms** × 61 层 = **5.850 ms** |
| * GEMM | 780.523 | 2.8% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **6.3481 ms** × 61 层 = **387.236 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **3.2733 ms** × 61 层 = **199.669 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **3.1741 ms** × 61 层 = **193.618 ms** |
| * MoE Communication | 879.145 | 3.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=450,000,000,000B/s  → 单次 **14.4122 ms** × 61 层 = **879.145 ms** |
| * MoE Compute | 4646.835 | 16.4% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **76.1776 ms** × 61 层 = **4646.835 ms** |
| **总计** | **28362.967** | **100%** | |

> 通信合计:879.15 ms(3.1%)  — 计算合计:27483.82 ms(96.9%)  — 通信/计算 = 0.03×

## ISL=32000, `gb300` (SOL), BS=2, TTFT=3719.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2591.786 | 69.7% | `context_attention` (query_wideep_context_mla, compute): attn b=2 s=32000 n=?/n_kv=? h=?  → 单次 **42.3591 ms** × 61 层 = **2583.906 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1292 ms** × 61 层 = **7.880 ms** |
| Logits + Other | 0.115 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 33.980 | 0.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 61 层 = **5.997 ms** |
| * GEMM | 30.805 | 0.8% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.2505 ms** × 61 层 = **15.283 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1292 ms** × 61 层 = **7.880 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.1253 ms** × 61 层 = **7.641 ms** |
| * MoE Communication | 879.145 | 23.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **14.4122 ms** × 61 层 = **879.145 ms** |
| * MoE Compute | 183.395 | 4.9% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **3.0065 ms** × 61 层 = **183.395 ms** |
| **总计** | **3719.227** | **100%** | |

> 通信合计:879.15 ms(23.6%)  — 计算合计:2840.08 ms(76.4%)  — 通信/计算 = 0.31×

## ISL=32000, `mi308x` (SOL), BS=1, TTFT=21111.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16056.323 | 76.1% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **260.8320 ms** × 61 层 = **15910.751 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **2.3864 ms** × 61 层 = **145.571 ms** |
| Logits + Other | 0.087 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0866 ms** × 1 层 = **0.087 ms** |
| * Elementwise / Norm | 25.646 | 0.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.3462 ms** × 61 层 = **21.120 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0742 ms** × 61 层 = **4.526 ms** |
| * GEMM | 569.051 | 2.7% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **4.6282 ms** × 61 层 = **282.320 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **2.3864 ms** × 61 层 = **145.571 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **2.3141 ms** × 61 层 = **141.160 ms** |
| * MoE Communication | 1072.031 | 5.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=4.480e+11B/s  → 单次 **17.5743 ms** × 61 层 = **1072.031 ms** |
| * MoE Compute | 3387.841 | 16.0% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **55.5384 ms** × 61 层 = **3387.841 ms** |
| **总计** | **21110.978** | **100%** | |

> 通信合计:1072.03 ms(5.1%)  — 计算合计:20038.95 ms(94.9%)  — 通信/计算 = 0.05×

## ISL=32000, `rtx4090_48gb` (SOL), BS=1, TTFT=26553.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9876.936 | 37.2% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **160.4512 ms** × 61 层 = **9787.523 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **1.4658 ms** × 61 层 = **89.413 ms** |
| Logits + Other | 0.455 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.4551 ms** × 1 层 = **0.455 ms** |
| * Elementwise / Norm | 134.843 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.8204 ms** × 61 层 = **111.047 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.3901 ms** × 61 层 = **23.796 ms** |
| * GEMM | 349.523 | 1.3% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **2.8427 ms** × 61 层 = **173.407 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **1.4658 ms** × 61 层 = **89.413 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **1.4214 ms** × 61 层 = **86.703 ms** |
| * MoE Communication | 14110.735 | 53.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=28,000,000,000B/s  → 单次 **231.3235 ms** × 61 层 = **14110.735 ms** |
| * MoE Compute | 2080.882 | 7.8% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **34.1128 ms** × 61 层 = **2080.882 ms** |
| **总计** | **26553.375** | **100%** | |

> 通信合计:14110.74 ms(53.1%)  — 计算合计:12442.64 ms(46.9%)  — 通信/计算 = 1.13×

## ISL=32000, `rtx5090` (SOL), BS=1, TTFT=17008.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7743.772 | 45.5% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **126.3697 ms** × 61 层 = **7708.550 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.5774 ms** × 61 层 = **35.222 ms** |
| Logits + Other | 0.255 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.2549 ms** × 1 层 = **0.255 ms** |
| * Elementwise / Norm | 75.512 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.0194 ms** × 61 层 = **62.186 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2185 ms** × 61 层 = **13.326 ms** |
| * GEMM | 137.685 | 0.8% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.1198 ms** × 61 层 = **68.309 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.5774 ms** × 61 层 = **35.222 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.5599 ms** × 61 层 = **34.154 ms** |
| * MoE Communication | 8231.771 | 48.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=48,000,000,000B/s  → 单次 **134.9471 ms** × 61 层 = **8231.771 ms** |
| * MoE Compute | 819.704 | 4.8% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **13.4378 ms** × 61 层 = **819.704 ms** |
| **总计** | **17008.698** | **100%** | |

> 通信合计:8231.77 ms(48.4%)  — 计算合计:8776.93 ms(51.6%)  — 通信/计算 = 0.94×

## ISL=32000, `ppu_m530` (SOL), BS=1, TTFT=15871.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13189.789 | 83.1% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **215.2394 ms** × 61 层 = **13129.604 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.9866 ms** × 61 层 = **60.185 ms** |
| Logits + Other | 0.191 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1911 ms** × 1 层 = **0.191 ms** |
| * Elementwise / Norm | 56.634 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.7646 ms** × 61 层 = **46.640 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1638 ms** × 61 层 = **9.994 ms** |
| * GEMM | 235.270 | 1.5% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.9135 ms** × 61 层 = **116.723 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.9866 ms** × 61 层 = **60.185 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.9567 ms** × 61 层 = **58.361 ms** |
| * MoE Communication | 988.886 | 6.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=400,000,000,000B/s  → 单次 **16.2112 ms** × 61 层 = **988.886 ms** |
| * MoE Compute | 1400.675 | 8.8% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **22.9619 ms** × 61 层 = **1400.675 ms** |
| **总计** | **15871.445** | **100%** | |

> 通信合计:988.89 ms(6.2%)  — 计算合计:14882.56 ms(93.8%)  — 通信/计算 = 0.07×

## ISL=32000, `rtx_pro_5000` (SOL), BS=1, TTFT=21638.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11841.719 | 54.7% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **193.2441 ms** × 61 层 = **11787.892 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.8824 ms** × 61 层 = **53.827 ms** |
| Logits + Other | 0.341 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.3413 ms** × 1 层 = **0.341 ms** |
| * Elementwise / Norm | 101.132 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.3653 ms** × 61 层 = **83.285 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2926 ms** × 61 层 = **17.847 ms** |
| * GEMM | 210.414 | 1.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.7113 ms** × 61 层 = **104.392 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.8824 ms** × 61 层 = **53.827 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.8557 ms** × 61 层 = **52.196 ms** |
| * MoE Communication | 8231.771 | 38.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=48,000,000,000B/s  → 单次 **134.9471 ms** × 61 层 = **8231.771 ms** |
| * MoE Compute | 1252.699 | 5.8% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **20.5360 ms** × 61 层 = **1252.699 ms** |
| **总计** | **21638.076** | **100%** | |

> 通信合计:8231.77 ms(38.0%)  — 计算合计:13406.31 ms(62.0%)  — 通信/计算 = 0.61×

## ISL=32000, `ppu_m890p` (SOL), BS=1, TTFT=9321.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7818.453 | 83.9% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **127.5877 ms** × 61 层 = **7782.849 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.5837 ms** × 61 层 = **35.604 ms** |
| Logits + Other | 0.135 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1349 ms** × 1 层 = **0.135 ms** |
| * Elementwise / Norm | 39.977 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5397 ms** × 61 层 = **32.922 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1157 ms** × 61 层 = **7.055 ms** |
| * GEMM | 139.178 | 1.5% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.1320 ms** × 61 层 = **69.049 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.5837 ms** × 61 层 = **35.604 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.5660 ms** × 61 层 = **34.525 ms** |
| * MoE Communication | 495.053 | 5.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=800,000,000,000B/s  → 单次 **8.1156 ms** × 61 层 = **495.053 ms** |
| * MoE Compute | 828.592 | 8.9% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **13.5835 ms** × 61 层 = **828.592 ms** |
| **总计** | **9321.388** | **100%** | |

> 通信合计:495.05 ms(5.3%)  — 计算合计:8826.33 ms(94.7%)  — 通信/计算 = 0.06×

## ISL=32000, `l20` (SOL), BS=1, TTFT=32960.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13637.797 | 41.4% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **221.5435 ms** × 61 层 = **13514.153 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **2.0270 ms** × 61 层 = **123.644 ms** |
| Logits + Other | 0.531 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.5310 ms** × 1 层 = **0.531 ms** |
| * Elementwise / Norm | 157.317 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **2.1239 ms** × 61 层 = **129.555 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.4551 ms** × 61 层 = **27.762 ms** |
| * GEMM | 483.337 | 1.5% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **3.9311 ms** × 61 层 = **239.795 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **2.0270 ms** × 61 层 = **123.644 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **1.9655 ms** × 61 层 = **119.897 ms** |
| * MoE Communication | 15803.877 | 47.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=25,000,000,000B/s  → 单次 **259.0800 ms** × 61 层 = **15803.877 ms** |
| * MoE Compute | 2877.538 | 8.7% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **47.1728 ms** × 61 层 = **2877.538 ms** |
| **总计** | **32960.397** | **100%** | |

> 通信合计:15803.88 ms(47.9%)  — 计算合计:17156.52 ms(52.1%)  — 通信/计算 = 0.92×

## ISL=32000, `ppu_m890l` (SOL), BS=1, TTFT=10055.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8471.692 | 84.2% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **138.2478 ms** × 61 层 = **8433.114 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.6324 ms** × 61 层 = **38.578 ms** |
| Logits + Other | 0.135 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1349 ms** × 1 层 = **0.135 ms** |
| * Elementwise / Norm | 39.977 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5397 ms** × 61 层 = **32.922 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1157 ms** × 61 层 = **7.055 ms** |
| * GEMM | 150.806 | 1.5% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.2265 ms** × 61 层 = **74.818 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.6324 ms** × 61 层 = **38.578 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.6133 ms** × 61 层 = **37.409 ms** |
| * MoE Communication | 495.053 | 4.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=800,000,000,000B/s  → 单次 **8.1156 ms** × 61 层 = **495.053 ms** |
| * MoE Compute | 897.822 | 8.9% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **14.7184 ms** × 61 层 = **897.822 ms** |
| **总计** | **10055.485** | **100%** | |

> 通信合计:495.05 ms(4.9%)  — 计算合计:9560.43 ms(95.1%)  — 通信/计算 = 0.05×

## ISL=32000, `h800_sxm` (SOL), BS=1, TTFT=6124.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3295.671 | 53.8% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **53.5378 ms** × 61 层 = **3265.806 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **0.4896 ms** × 61 层 = **29.865 ms** |
| Logits + Other | 0.137 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1369 ms** × 1 层 = **0.137 ms** |
| * Elementwise / Norm | 40.574 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5478 ms** × 61 层 = **33.414 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1174 ms** × 61 层 = **7.160 ms** |
| * GEMM | 116.743 | 1.9% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **0.9495 ms** × 61 层 = **57.919 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **0.4896 ms** × 61 层 = **29.865 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **0.4747 ms** × 61 层 = **28.960 ms** |
| * MoE Communication | 1976.552 | 32.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=200,000,000,000B/s  → 单次 **32.4025 ms** × 61 层 = **1976.552 ms** |
| * MoE Compute | 695.029 | 11.3% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **11.3939 ms** × 61 层 = **695.029 ms** |
| **总计** | **6124.706** | **100%** | |

> 通信合计:1976.55 ms(32.3%)  — 计算合计:4148.15 ms(67.7%)  — 通信/计算 = 0.48×

## ISL=64000, `h20_96gb` (SOL), BS=1, TTFT=91299.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 78621.067 | 86.1% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **1282.3234 ms** × 61 层 = **78221.729 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **6.5465 ms** × 61 层 = **399.337 ms** |
| Logits + Other | 0.224 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2238 ms** × 1 层 = **0.224 ms** |
| * Elementwise / Norm | 66.303 | 0.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.8951 ms** × 61 层 = **54.603 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 61 层 = **11.701 ms** |
| * GEMM | 1561.046 | 1.7% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (fp8)  → 单次 **12.6963 ms** × 61 层 = **774.473 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **6.5465 ms** × 61 层 = **399.337 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (fp8)  → 单次 **6.3481 ms** × 61 层 = **387.236 ms** |
| * MoE Communication | 1757.071 | 1.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=450,000,000,000B/s  → 单次 **28.8044 ms** × 61 层 = **1757.071 ms** |
| * MoE Compute | 9293.671 | 10.2% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **152.3553 ms** × 61 层 = **9293.671 ms** |
| **总计** | **91299.381** | **100%** | |

> 通信合计:1757.07 ms(1.9%)  — 计算合计:89542.31 ms(98.1%)  — 通信/计算 = 0.02×

## ISL=64000, `h20` (SOL), BS=1, TTFT=91299.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 78621.067 | 86.1% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **1282.3234 ms** × 61 层 = **78221.729 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **6.5465 ms** × 61 层 = **399.337 ms** |
| Logits + Other | 0.224 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2238 ms** × 1 层 = **0.224 ms** |
| * Elementwise / Norm | 66.303 | 0.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.8951 ms** × 61 层 = **54.603 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 61 层 = **11.701 ms** |
| * GEMM | 1561.046 | 1.7% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (fp8)  → 单次 **12.6963 ms** × 61 层 = **774.473 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **6.5465 ms** × 61 层 = **399.337 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (fp8)  → 单次 **6.3481 ms** × 61 层 = **387.236 ms** |
| * MoE Communication | 1757.071 | 1.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=450,000,000,000B/s  → 单次 **28.8044 ms** × 61 层 = **1757.071 ms** |
| * MoE Compute | 9293.671 | 10.2% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **152.3553 ms** × 61 层 = **9293.671 ms** |
| **总计** | **91299.381** | **100%** | |

> 通信合计:1757.07 ms(1.9%)  — 计算合计:89542.31 ms(98.1%)  — 通信/计算 = 0.02×

## ISL=64000, `b200_sxm` (SOL), BS=1, TTFT=6428.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5158.385 | 80.2% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **84.3484 ms** × 61 层 = **5145.252 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.2153 ms** × 61 层 = **13.134 ms** |
| Logits + Other | 0.115 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 33.980 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 61 层 = **5.997 ms** |
| * GEMM | 51.341 | 0.8% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.4176 ms** × 61 层 = **25.472 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.2153 ms** × 61 层 = **13.134 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.2088 ms** × 61 层 = **12.736 ms** |
| * MoE Communication | 879.145 | 13.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=900,000,000,000B/s  → 单次 **14.4122 ms** × 61 层 = **879.145 ms** |
| * MoE Compute | 305.659 | 4.8% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **5.0108 ms** × 61 层 = **305.659 ms** |
| **总计** | **6428.625** | **100%** | |

> 通信合计:879.15 ms(13.7%)  — 计算合计:5549.48 ms(86.3%)  — 通信/计算 = 0.16×

## ISL=64000, `b300_sxm` (SOL), BS=1, TTFT=6312.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5154.258 | 81.7% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **84.3484 ms** × 61 层 = **5145.252 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1476 ms** × 61 层 = **9.006 ms** |
| Logits + Other | 0.115 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 33.980 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 61 层 = **5.997 ms** |
| * GEMM | 35.205 | 0.6% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.2863 ms** × 61 层 = **17.466 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1476 ms** × 61 层 = **9.006 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.1432 ms** × 61 层 = **8.733 ms** |
| * MoE Communication | 879.145 | 13.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=900,000,000,000B/s  → 单次 **14.4122 ms** × 61 层 = **879.145 ms** |
| * MoE Compute | 209.594 | 3.3% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **3.4360 ms** × 61 层 = **209.594 ms** |
| **总计** | **6312.298** | **100%** | |

> 通信合计:879.15 ms(13.9%)  — 计算合计:5433.15 ms(86.1%)  — 通信/计算 = 0.16×

## ISL=64000, `l20` (SOL), BS=1, TTFT=87329.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 48685.849 | 55.7% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **794.0748 ms** × 61 层 = **48438.560 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **4.0539 ms** × 61 层 = **247.288 ms** |
| Logits + Other | 1.062 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **1.0619 ms** × 1 层 = **1.062 ms** |
| * Elementwise / Norm | 314.633 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **4.2477 ms** × 61 层 = **259.110 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.9102 ms** × 61 层 = **55.524 ms** |
| * GEMM | 966.673 | 1.1% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (fp8)  → 单次 **7.8621 ms** × 61 层 = **479.590 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **4.0539 ms** × 61 层 = **247.288 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (fp8)  → 单次 **3.9311 ms** × 61 层 = **239.795 ms** |
| * MoE Communication | 31606.534 | 36.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=25,000,000,000B/s  → 单次 **518.1399 ms** × 61 层 = **31606.534 ms** |
| * MoE Compute | 5755.076 | 6.6% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **94.3455 ms** × 61 层 = **5755.076 ms** |
| **总计** | **87329.828** | **100%** | |

> 通信合计:31606.53 ms(36.2%)  — 计算合计:55723.29 ms(63.8%)  — 通信/计算 = 0.57×

## ISL=64000, `h100_sxm` (SOL), BS=1, TTFT=15228.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11765.337 | 77.3% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **191.8947 ms** × 61 层 = **11705.577 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **0.9797 ms** × 61 层 = **59.759 ms** |
| Logits + Other | 0.274 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2739 ms** × 1 层 = **0.274 ms** |
| * Elementwise / Norm | 81.147 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **1.0955 ms** × 61 层 = **66.827 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.2348 ms** × 61 层 = **14.320 ms** |
| * GEMM | 233.604 | 1.5% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (fp8)  → 单次 **1.8999 ms** × 61 层 = **115.897 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **0.9797 ms** × 61 层 = **59.759 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (fp8)  → 单次 **0.9500 ms** × 61 层 = **57.948 ms** |
| * MoE Communication | 1757.071 | 11.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=450,000,000,000B/s  → 单次 **28.8044 ms** × 61 层 = **1757.071 ms** |
| * MoE Compute | 1390.762 | 9.1% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **22.7994 ms** × 61 层 = **1390.762 ms** |
| **总计** | **15228.195** | **100%** | |

> 通信合计:1757.07 ms(11.5%)  — 计算合计:13471.12 ms(88.5%)  — 通信/计算 = 0.13×

## ISL=64000, `gb200` (SOL), BS=1, TTFT=5877.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4642.547 | 79.0% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **75.9135 ms** × 61 层 = **4630.726 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1938 ms** × 61 层 = **11.820 ms** |
| Logits + Other | 0.115 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 33.980 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 61 层 = **5.997 ms** |
| * GEMM | 46.207 | 0.8% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.3758 ms** × 61 层 = **22.924 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1938 ms** × 61 层 = **11.820 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.1879 ms** × 61 层 = **11.462 ms** |
| * MoE Communication | 879.145 | 15.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **14.4122 ms** × 61 层 = **879.145 ms** |
| * MoE Compute | 275.093 | 4.7% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **4.5097 ms** × 61 层 = **275.093 ms** |
| **总计** | **5877.087** | **100%** | |

> 通信合计:879.15 ms(15.0%)  — 计算合计:4997.94 ms(85.0%)  — 通信/计算 = 0.18×

## ISL=64000, `gb300` (SOL), BS=1, TTFT=5766.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4638.607 | 80.4% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **75.9135 ms** × 61 层 = **4630.726 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1292 ms** × 61 层 = **7.880 ms** |
| Logits + Other | 0.115 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 33.980 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 61 层 = **5.997 ms** |
| * GEMM | 30.805 | 0.5% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.2505 ms** × 61 层 = **15.283 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1292 ms** × 61 层 = **7.880 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.1253 ms** × 61 层 = **7.641 ms** |
| * MoE Communication | 879.145 | 15.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **14.4122 ms** × 61 层 = **879.145 ms** |
| * MoE Compute | 183.395 | 3.2% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **3.0065 ms** × 61 层 = **183.395 ms** |
| **总计** | **5766.047** | **100%** | |

> 通信合计:879.15 ms(15.2%)  — 计算合计:4886.90 ms(84.8%)  — 通信/计算 = 0.18×

## ISL=64000, `rtx4090_48gb` (SOL), BS=1, TTFT=68611.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35260.086 | 51.4% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **575.1026 ms** × 61 层 = **35081.260 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **2.9316 ms** × 61 层 = **178.826 ms** |
| Logits + Other | 0.910 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.9102 ms** × 1 层 = **0.910 ms** |
| * Elementwise / Norm | 269.686 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **3.6409 ms** × 61 层 = **222.094 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.7802 ms** × 61 层 = **47.592 ms** |
| * GEMM | 699.046 | 1.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (fp8)  → 单次 **5.6855 ms** × 61 层 = **346.814 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **2.9316 ms** × 61 层 = **178.826 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (fp8)  → 单次 **2.8427 ms** × 61 层 = **173.407 ms** |
| * MoE Communication | 28220.251 | 41.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=28,000,000,000B/s  → 单次 **462.6271 ms** × 61 层 = **28220.251 ms** |
| * MoE Compute | 4161.765 | 6.1% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **68.2257 ms** × 61 层 = **4161.765 ms** |
| **总计** | **68611.744** | **100%** | |

> 通信合计:28220.25 ms(41.1%)  — 计算合计:40391.49 ms(58.9%)  — 通信/计算 = 0.70×

## ISL=64000, `h200_sxm` (SOL), BS=1, TTFT=15203.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11765.337 | 77.4% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **191.8947 ms** × 61 层 = **11705.577 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **0.9797 ms** × 61 层 = **59.759 ms** |
| Logits + Other | 0.191 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1911 ms** × 1 层 = **0.191 ms** |
| * Elementwise / Norm | 56.634 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.7646 ms** × 61 层 = **46.640 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1638 ms** × 61 层 = **9.994 ms** |
| * GEMM | 233.604 | 1.5% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (fp8)  → 单次 **1.8999 ms** × 61 层 = **115.897 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **0.9797 ms** × 61 层 = **59.759 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (fp8)  → 单次 **0.9500 ms** × 61 层 = **57.948 ms** |
| * MoE Communication | 1757.071 | 11.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=450,000,000,000B/s  → 单次 **28.8044 ms** × 61 层 = **1757.071 ms** |
| * MoE Compute | 1390.762 | 9.1% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **22.7994 ms** × 61 层 = **1390.762 ms** |
| **总计** | **15203.599** | **100%** | |

> 通信合计:1757.07 ms(11.6%)  — 计算合计:13446.53 ms(88.4%)  — 通信/计算 = 0.13×

## ISL=64000, `ascend_950pr` (SOL), BS=1, TTFT=35889.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27313.444 | 76.1% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **446.5503 ms** × 61 层 = **27239.567 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.2111 ms** × 61 层 = **73.877 ms** |
| Logits + Other | 0.573 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.5734 ms** × 1 层 = **0.573 ms** |
| * Elementwise / Norm | 169.902 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **2.2938 ms** × 61 层 = **139.919 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4915 ms** × 61 层 = **29.983 ms** |
| * GEMM | 288.794 | 0.8% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **2.3488 ms** × 61 层 = **143.277 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.2111 ms** × 61 层 = **73.877 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **1.1744 ms** × 61 层 = **71.639 ms** |
| * MoE Communication | 6397.534 | 17.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=1.500e+11B/s  → 单次 **104.8776 ms** × 61 层 = **6397.534 ms** |
| * MoE Compute | 1719.329 | 4.8% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=4  → 单次 **28.1857 ms** × 61 层 = **1719.329 ms** |
| **总计** | **35889.576** | **100%** | |

> 通信合计:6397.53 ms(17.8%)  — 计算合计:29492.04 ms(82.2%)  — 通信/计算 = 0.22×

## ISL=64000, `h800_sxm` (SOL), BS=1, TTFT=17422.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11765.306 | 67.5% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **191.8947 ms** × 61 层 = **11705.577 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **0.9792 ms** × 61 层 = **59.729 ms** |
| Logits + Other | 0.274 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2739 ms** × 1 层 = **0.274 ms** |
| * Elementwise / Norm | 81.147 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **1.0955 ms** × 61 层 = **66.827 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.2348 ms** × 61 层 = **14.320 ms** |
| * GEMM | 233.486 | 1.3% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (fp8)  → 单次 **1.8990 ms** × 61 层 = **115.838 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **0.9792 ms** × 61 层 = **59.729 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (fp8)  → 单次 **0.9495 ms** × 61 层 = **57.919 ms** |
| * MoE Communication | 3951.884 | 22.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=200,000,000,000B/s  → 单次 **64.7850 ms** × 61 层 = **3951.884 ms** |
| * MoE Compute | 1390.059 | 8.0% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **22.7879 ms** × 61 层 = **1390.059 ms** |
| **总计** | **17422.157** | **100%** | |

> 通信合计:3951.88 ms(22.7%)  — 计算合计:13470.27 ms(77.3%)  — 通信/计算 = 0.29×

## ISL=64000, `ppu_m530` (SOL), BS=1, TTFT=52542.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 47180.598 | 89.8% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **771.4791 ms** × 61 层 = **47060.227 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.9733 ms** × 61 层 = **120.371 ms** |
| Logits + Other | 0.382 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.3823 ms** × 1 层 = **0.382 ms** |
| * Elementwise / Norm | 113.268 | 0.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **1.5292 ms** × 61 层 = **93.280 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.3277 ms** × 61 层 = **19.988 ms** |
| * GEMM | 470.539 | 0.9% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **3.8270 ms** × 61 层 = **233.446 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.9733 ms** × 61 层 = **120.371 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **1.9135 ms** × 61 层 = **116.723 ms** |
| * MoE Communication | 1976.552 | 3.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=400,000,000,000B/s  → 单次 **32.4025 ms** × 61 层 = **1976.552 ms** |
| * MoE Compute | 2801.351 | 5.3% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **45.9238 ms** × 61 层 = **2801.351 ms** |
| **总计** | **52542.691** | **100%** | |

> 通信合计:1976.55 ms(3.8%)  — 计算合计:50566.14 ms(96.2%)  — 通信/计算 = 0.04×

## ISL=64000, `rtx4090` (SOL), BS=1, TTFT=68611.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35260.086 | 51.4% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **575.1026 ms** × 61 层 = **35081.260 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **2.9316 ms** × 61 层 = **178.826 ms** |
| Logits + Other | 0.910 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.9102 ms** × 1 层 = **0.910 ms** |
| * Elementwise / Norm | 269.686 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **3.6409 ms** × 61 层 = **222.094 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.7802 ms** × 61 层 = **47.592 ms** |
| * GEMM | 699.046 | 1.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (fp8)  → 单次 **5.6855 ms** × 61 层 = **346.814 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **2.9316 ms** × 61 层 = **178.826 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (fp8)  → 单次 **2.8427 ms** × 61 层 = **173.407 ms** |
| * MoE Communication | 28220.251 | 41.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=28,000,000,000B/s  → 单次 **462.6271 ms** × 61 层 = **28220.251 ms** |
| * MoE Compute | 4161.765 | 6.1% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **68.2257 ms** × 61 层 = **4161.765 ms** |
| **总计** | **68611.744** | **100%** | |

> 通信合计:28220.25 ms(41.1%)  — 计算合计:40391.49 ms(58.9%)  — 通信/计算 = 0.70×

## ISL=64000, `rtx_pro_6000` (SOL), BS=1, TTFT=43035.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24795.888 | 57.6% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **405.5211 ms** × 61 层 = **24736.786 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.9689 ms** × 61 层 = **59.102 ms** |
| Logits + Other | 0.575 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.5745 ms** × 1 层 = **0.575 ms** |
| * Elementwise / Norm | 170.221 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **2.2981 ms** × 61 层 = **140.182 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4924 ms** × 61 层 = **30.039 ms** |
| * GEMM | 231.035 | 0.5% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **1.8790 ms** × 61 层 = **114.622 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.9689 ms** × 61 层 = **59.102 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.9395 ms** × 61 层 = **57.311 ms** |
| * MoE Communication | 16462.321 | 38.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=48,000,000,000B/s  → 单次 **269.8741 ms** × 61 层 = **16462.321 ms** |
| * MoE Compute | 1375.463 | 3.2% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **22.5486 ms** × 61 层 = **1375.463 ms** |
| **总计** | **43035.503** | **100%** | |

> 通信合计:16462.32 ms(38.3%)  — 计算合计:26573.18 ms(61.7%)  — 通信/计算 = 0.62×

## ISL=64000, `mi308x` (SOL), BS=1, TTFT=67427.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 57319.792 | 85.0% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **934.8959 ms** × 61 层 = **57028.650 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **4.7728 ms** × 61 层 = **291.143 ms** |
| Logits + Other | 0.173 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1731 ms** × 1 层 = **0.173 ms** |
| * Elementwise / Norm | 51.291 | 0.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.6925 ms** × 61 层 = **42.240 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1484 ms** × 61 层 = **9.051 ms** |
| * GEMM | 1138.103 | 1.7% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (fp8)  → 单次 **9.2564 ms** × 61 层 = **564.640 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **4.7728 ms** × 61 层 = **291.143 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (fp8)  → 单次 **4.6282 ms** × 61 层 = **282.320 ms** |
| * MoE Communication | 2142.843 | 3.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=4.480e+11B/s  → 单次 **35.1286 ms** × 61 层 = **2142.843 ms** |
| * MoE Compute | 6775.681 | 10.0% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **111.0767 ms** × 61 层 = **6775.681 ms** |
| **总计** | **67427.883** | **100%** | |

> 通信合计:2142.84 ms(3.2%)  — 计算合计:65285.04 ms(96.8%)  — 通信/计算 = 0.03×

## ISL=64000, `ppu_m890p` (SOL), BS=1, TTFT=30971.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27967.149 | 90.3% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **457.3105 ms** × 61 层 = **27895.942 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.1673 ms** × 61 层 = **71.207 ms** |
| Logits + Other | 0.270 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2699 ms** × 1 层 = **0.270 ms** |
| * Elementwise / Norm | 79.954 | 0.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **1.0794 ms** × 61 层 = **65.844 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.2313 ms** × 61 层 = **14.110 ms** |
| * GEMM | 278.355 | 0.9% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **2.2639 ms** × 61 层 = **138.099 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.1673 ms** × 61 层 = **71.207 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **1.1320 ms** × 61 层 = **69.049 ms** |
| * MoE Communication | 988.886 | 3.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=800,000,000,000B/s  → 单次 **16.2112 ms** × 61 层 = **988.886 ms** |
| * MoE Compute | 1657.185 | 5.4% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **27.1670 ms** × 61 层 = **1657.185 ms** |
| **总计** | **30971.799** | **100%** | |

> 通信合计:988.89 ms(3.2%)  — 计算合计:29982.91 ms(96.8%)  — 通信/计算 = 0.03×

## ISL=64000, `rtx5090` (SOL), BS=1, TTFT=46228.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27700.076 | 59.9% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **452.9448 ms** × 61 层 = **27629.632 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.1548 ms** × 61 层 = **70.443 ms** |
| Logits + Other | 0.510 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.5097 ms** × 1 层 = **0.510 ms** |
| * Elementwise / Norm | 151.024 | 0.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **2.0389 ms** × 61 层 = **124.373 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4369 ms** × 61 层 = **26.651 ms** |
| * GEMM | 275.369 | 0.6% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **2.2396 ms** × 61 层 = **136.617 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.1548 ms** × 61 层 = **70.443 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **1.1198 ms** × 61 层 = **68.309 ms** |
| * MoE Communication | 16462.321 | 35.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=48,000,000,000B/s  → 单次 **269.8741 ms** × 61 层 = **16462.321 ms** |
| * MoE Compute | 1639.408 | 3.5% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **26.8755 ms** × 61 层 = **1639.408 ms** |
| **总计** | **46228.708** | **100%** | |

> 通信合计:16462.32 ms(35.6%)  — 计算合计:29766.39 ms(64.4%)  — 通信/计算 = 0.55×

## ISL=64000, `ppu_m890l` (SOL), BS=1, TTFT=33470.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30303.830 | 90.5% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **495.5192 ms** × 61 层 = **30226.673 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.2649 ms** × 61 层 = **77.157 ms** |
| Logits + Other | 0.270 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2699 ms** × 1 层 = **0.270 ms** |
| * Elementwise / Norm | 79.954 | 0.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **1.0794 ms** × 61 层 = **65.844 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.2313 ms** × 61 层 = **14.110 ms** |
| * GEMM | 301.612 | 0.9% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **2.4531 ms** × 61 层 = **149.637 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.2649 ms** × 61 层 = **77.157 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **1.2265 ms** × 61 层 = **74.818 ms** |
| * MoE Communication | 988.886 | 3.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=800,000,000,000B/s  → 单次 **16.2112 ms** × 61 层 = **988.886 ms** |
| * MoE Compute | 1795.644 | 5.4% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **29.4368 ms** × 61 层 = **1795.644 ms** |
| **总计** | **33470.196** | **100%** | |

> 通信合计:988.89 ms(3.0%)  — 计算合计:32481.31 ms(97.0%)  — 通信/计算 = 0.03×

## ISL=64000, `rtx_pro_5000` (SOL), BS=1, TTFT=61950.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 42358.807 | 68.4% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **692.6419 ms** × 61 层 = **42251.153 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.7648 ms** × 61 层 = **107.654 ms** |
| Logits + Other | 0.683 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.6827 ms** × 1 层 = **0.683 ms** |
| * Elementwise / Norm | 202.264 | 0.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **2.7307 ms** × 61 层 = **166.571 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.5851 ms** × 61 层 = **35.694 ms** |
| * GEMM | 420.829 | 0.7% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **3.4227 ms** × 61 层 = **208.783 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.7648 ms** × 61 层 = **107.654 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **1.7113 ms** × 61 层 = **104.392 ms** |
| * MoE Communication | 16462.321 | 26.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=48,000,000,000B/s  → 单次 **269.8741 ms** × 61 层 = **16462.321 ms** |
| * MoE Compute | 2505.398 | 4.0% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **41.0721 ms** × 61 层 = **2505.398 ms** |
| **总计** | **61950.301** | **100%** | |

> 通信合计:16462.32 ms(26.6%)  — 计算合计:45487.98 ms(73.4%)  — 通信/计算 = 0.36×

## ISL=64000, `mi355x` (SOL), BS=1, TTFT=6751.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4611.924 | 68.3% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **75.4128 ms** × 61 层 = **4600.181 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1925 ms** × 61 层 = **11.743 ms** |
| Logits + Other | 0.115 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 33.980 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 61 层 = **5.997 ms** |
| * GEMM | 45.904 | 0.7% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.3733 ms** × 61 层 = **22.774 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1925 ms** × 61 层 = **11.743 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.1867 ms** × 61 层 = **11.387 ms** |
| * MoE Communication | 1786.238 | 26.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=5.375e+11B/s  → 单次 **29.2826 ms** × 61 层 = **1786.238 ms** |
| * MoE Compute | 273.289 | 4.0% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **4.4801 ms** × 61 层 = **273.289 ms** |
| **总计** | **6751.450** | **100%** | |

> 通信合计:1786.24 ms(26.5%)  — 计算合计:4965.21 ms(73.5%)  — 通信/计算 = 0.36×

## ISL=4000, `h20` (EMPIRICAL), BS=1, TTFT=2501.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1426.430 | 57.0% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **22.8727 ms** × 61 层 = **1395.232 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.5114 ms** × 61 层 = **31.198 ms** |
| Logits + Other | 0.020 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.68): mem-op 57,344,000B  → 单次 **0.0205 ms** × 1 层 = **0.020 ms** |
| * Elementwise / Norm | 5.546 | 0.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 229,376,000B  → 单次 **0.0729 ms** × 61 层 = **4.449 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.67): mem-op 49,152,000B  → 单次 **0.0180 ms** × 61 层 = **1.097 ms** |
| * GEMM | 121.957 | 4.9% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×7168 (fp8)  → 单次 **0.9919 ms** × 61 层 = **60.506 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.5114 ms** × 61 层 = **31.198 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×2048 (fp8)  → 单次 **0.4959 ms** × 61 层 = **30.253 ms** |
| * MoE Communication | 221.921 | 8.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=4000·topk=8, H=7168, D+C=229,376,000+458,752,000B, intra on bw=450,000,000,000B/s  → 单次 **3.6381 ms** × 61 层 = **221.921 ms** |
| * MoE Compute | 726.068 | 29.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **11.9028 ms** × 61 层 = **726.068 ms** |
| **总计** | **2501.943** | **100%** | |

> 通信合计:221.92 ms(8.9%)  — 计算合计:2280.02 ms(91.1%)  — 通信/计算 = 0.10×

## ISL=4000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=2501.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1426.430 | 57.0% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **22.8727 ms** × 61 层 = **1395.232 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.5114 ms** × 61 层 = **31.198 ms** |
| Logits + Other | 0.020 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.68): mem-op 57,344,000B  → 单次 **0.0205 ms** × 1 层 = **0.020 ms** |
| * Elementwise / Norm | 5.546 | 0.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 229,376,000B  → 单次 **0.0729 ms** × 61 层 = **4.449 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.67): mem-op 49,152,000B  → 单次 **0.0180 ms** × 61 层 = **1.097 ms** |
| * GEMM | 121.957 | 4.9% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×7168 (fp8)  → 单次 **0.9919 ms** × 61 层 = **60.506 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.5114 ms** × 61 层 = **31.198 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×2048 (fp8)  → 单次 **0.4959 ms** × 61 层 = **30.253 ms** |
| * MoE Communication | 221.921 | 8.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=4000·topk=8, H=7168, D+C=229,376,000+458,752,000B, intra on bw=450,000,000,000B/s  → 单次 **3.6381 ms** × 61 层 = **221.921 ms** |
| * MoE Compute | 726.068 | 29.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **11.9028 ms** × 61 层 = **726.068 ms** |
| **总计** | **2501.943** | **100%** | |

> 通信合计:221.92 ms(8.9%)  — 计算合计:2280.02 ms(91.1%)  — 通信/计算 = 0.10×

## ISL=4000, `b200_sxm` (EMPIRICAL), BS=21, TTFT=4897.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1948.828 | 39.8% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=21 s=4000 n=?/n_kv=? h=?  → 单次 **31.5948 ms** × 61 层 = **1927.280 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 84000×2112×7168 (nvfp4)  → 单次 **0.3532 ms** × 61 层 = **21.548 ms** |
| Logits + Other | 0.191 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,204,224,000B  → 单次 **0.1912 ms** × 1 层 = **0.191 ms** |
| * Elementwise / Norm | 56.115 | 1.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 4,816,896,000B  → 单次 **0.7556 ms** × 61 层 = **46.094 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 1,032,192,000B  → 单次 **0.1643 ms** × 61 层 = **10.021 ms** |
| * GEMM | 84.231 | 1.7% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 84000×4096×7168 (nvfp4)  → 单次 **0.6851 ms** × 61 层 = **41.789 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 84000×2112×7168 (nvfp4)  → 单次 **0.3532 ms** × 61 层 = **21.548 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 84000×7168×2048 (nvfp4)  → 单次 **0.3425 ms** × 61 层 = **20.895 ms** |
| * MoE Communication | 2306.994 | 47.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=84000·topk=8, H=7168, D+C=4,816,896,000+9,633,792,000B, intra on bw=900,000,000,000B/s  → 单次 **37.8196 ms** × 61 层 = **2306.994 ms** |
| * MoE Compute | 501.471 | 10.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=672000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **8.2208 ms** × 61 层 = **501.471 ms** |
| **总计** | **4897.831** | **100%** | |

> 通信合计:2306.99 ms(47.1%)  — 计算合计:2590.84 ms(52.9%)  — 通信/计算 = 0.89×

## ISL=4000, `h200_sxm` (EMPIRICAL), BS=8, TTFT=4517.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1707.678 | 37.8% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=8 s=4000 n=?/n_kv=? h=?  → 单次 **27.3824 ms** × 61 层 = **1670.328 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **0.6123 ms** × 61 层 = **37.350 ms** |
| Logits + Other | 0.122 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 458,752,000B  → 单次 **0.1225 ms** × 1 层 = **0.122 ms** |
| * Elementwise / Norm | 35.762 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.4809 ms** × 61 层 = **29.333 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1054 ms** × 61 层 = **6.429 ms** |
| * GEMM | 146.003 | 3.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **1.1875 ms** × 61 层 = **72.436 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **0.6123 ms** × 61 层 = **37.350 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **0.5937 ms** × 61 层 = **36.218 ms** |
| * MoE Communication | 1758.291 | 38.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=450,000,000,000B/s  → 单次 **28.8244 ms** × 61 层 = **1758.291 ms** |
| * MoE Compute | 869.226 | 19.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **14.2496 ms** × 61 层 = **869.226 ms** |
| **总计** | **4517.082** | **100%** | |

> 通信合计:1758.29 ms(38.9%)  — 计算合计:2758.79 ms(61.1%)  — 通信/计算 = 0.64×

## ISL=4000, `gb300` (EMPIRICAL), BS=23, TTFT=4886.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1913.908 | 39.2% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=23 s=4000 n=?/n_kv=? h=?  → 单次 **31.1434 ms** × 61 层 = **1899.748 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 92000×2112×7168 (nvfp4)  → 单次 **0.2321 ms** × 61 层 = **14.160 ms** |
| Logits + Other | 0.209 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,318,912,000B  → 单次 **0.2091 ms** × 1 层 = **0.209 ms** |
| * Elementwise / Norm | 61.425 | 1.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 5,275,648,000B  → 单次 **0.8273 ms** × 61 层 = **50.467 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 1,130,496,000B  → 单次 **0.1796 ms** × 61 层 = **10.958 ms** |
| * GEMM | 55.352 | 1.1% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 92000×4096×7168 (nvfp4)  → 单次 **0.4502 ms** × 61 层 = **27.462 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 92000×2112×7168 (nvfp4)  → 单次 **0.2321 ms** × 61 层 = **14.160 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 92000×7168×2048 (nvfp4)  → 单次 **0.2251 ms** × 61 层 = **13.731 ms** |
| * MoE Communication | 2526.476 | 51.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=92000·topk=8, H=7168, D+C=5,275,648,000+10,551,296,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **41.4176 ms** × 61 层 = **2526.476 ms** |
| * MoE Compute | 329.538 | 6.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=5888000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **5.4023 ms** × 61 层 = **329.538 ms** |
| **总计** | **4886.907** | **100%** | |

> 通信合计:2526.48 ms(51.7%)  — 计算合计:2360.43 ms(48.3%)  — 通信/计算 = 1.07×

## ISL=4000, `gb200` (EMPIRICAL), BS=22, TTFT=4865.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1837.466 | 37.8% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=22 s=4000 n=?/n_kv=? h=?  → 单次 **29.7893 ms** × 61 层 = **1817.150 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 88000×2112×7168 (nvfp4)  → 单次 **0.3331 ms** × 61 层 = **20.316 ms** |
| Logits + Other | 0.200 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,261,568,000B  → 单次 **0.2001 ms** × 1 层 = **0.200 ms** |
| * Elementwise / Norm | 58.770 | 1.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 5,046,272,000B  → 单次 **0.7915 ms** × 61 层 = **48.280 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 1,081,344,000B  → 单次 **0.1720 ms** × 61 层 = **10.490 ms** |
| * GEMM | 79.418 | 1.6% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 88000×4096×7168 (nvfp4)  → 单次 **0.6459 ms** × 61 层 = **39.401 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 88000×2112×7168 (nvfp4)  → 单次 **0.3331 ms** × 61 层 = **20.316 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 88000×7168×2048 (nvfp4)  → 单次 **0.3230 ms** × 61 层 = **19.701 ms** |
| * MoE Communication | 2416.735 | 49.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=88000·topk=8, H=7168, D+C=5,046,272,000+10,092,544,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **39.6186 ms** × 61 层 = **2416.735 ms** |
| * MoE Compute | 472.816 | 9.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=5632000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **7.7511 ms** × 61 层 = **472.816 ms** |
| **总计** | **4865.405** | **100%** | |

> 通信合计:2416.73 ms(49.7%)  — 计算合计:2448.67 ms(50.3%)  — 通信/计算 = 0.99×

## ISL=4000, `ascend_950pr` (EMPIRICAL), BS=3, TTFT=4387.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1474.922 | 33.6% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=3 s=4000 n=?/n_kv=? h=?  → 单次 **23.8952 ms** × 61 层 = **1457.607 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×2112×7168 (nvfp4)  → 单次 **0.2839 ms** × 61 层 = **17.315 ms** |
| Logits + Other | 0.137 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 172,032,000B  → 单次 **0.1374 ms** × 1 层 = **0.137 ms** |
| * Elementwise / Norm | 40.187 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 688,128,000B  → 单次 **0.5406 ms** × 61 层 = **32.977 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 147,456,000B  → 单次 **0.1182 ms** × 61 层 = **7.210 ms** |
| * GEMM | 67.686 | 1.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×4096×7168 (nvfp4)  → 单次 **0.5505 ms** × 61 层 = **33.581 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×2112×7168 (nvfp4)  → 单次 **0.2839 ms** × 61 层 = **17.315 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×7168×2048 (nvfp4)  → 单次 **0.2753 ms** × 61 层 = **16.790 ms** |
| * MoE Communication | 2401.058 | 54.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=12000·topk=8, H=7168, D+C=688,128,000+1,376,256,000B, intra on bw=1.500e+11B/s  → 单次 **39.3616 ms** × 61 层 = **2401.058 ms** |
| * MoE Compute | 402.968 | 9.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=48000·topk=8, H=7168, I=2048, E=256/EP=4  → 单次 **6.6060 ms** × 61 层 = **402.968 ms** |
| **总计** | **4386.958** | **100%** | |

> 通信合计:2401.06 ms(54.7%)  — 计算合计:1985.90 ms(45.3%)  — 通信/计算 = 1.21×

## ISL=4000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=843.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 213.457 | 25.3% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **3.4228 ms** × 61 层 = **208.791 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.0765 ms** × 61 层 = **4.666 ms** |
| Logits + Other | 0.024 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.7): mem-op 57,344,000B  → 单次 **0.0244 ms** × 1 层 = **0.024 ms** |
| * Elementwise / Norm | 6.706 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 229,376,000B  → 单次 **0.0886 ms** × 61 层 = **5.404 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.69): mem-op 49,152,000B  → 单次 **0.0213 ms** × 61 层 = **1.302 ms** |
| * GEMM | 18.241 | 2.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×7168 (fp8)  → 单次 **0.1484 ms** × 61 层 = **9.050 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.0765 ms** × 61 层 = **4.666 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×2048 (fp8)  → 单次 **0.0742 ms** × 61 层 = **4.525 ms** |
| * MoE Communication | 496.273 | 58.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=4000·topk=8, H=7168, D+C=229,376,000+458,752,000B, intra on bw=200,000,000,000B/s  → 单次 **8.1356 ms** × 61 层 = **496.273 ms** |
| * MoE Compute | 108.598 | 12.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **1.7803 ms** × 61 层 = **108.598 ms** |
| **总计** | **843.300** | **100%** | |

> 通信合计:496.27 ms(58.8%)  — 计算合计:347.03 ms(41.2%)  — 通信/计算 = 1.43×

## ISL=4000, `mi355x` (EMPIRICAL), BS=14, TTFT=4674.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1161.584 | 24.8% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=14 s=4000 n=?/n_kv=? h=?  → 单次 **18.8318 ms** × 61 层 = **1148.741 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 56000×2112×7168 (nvfp4)  → 单次 **0.2106 ms** × 61 层 = **12.844 ms** |
| Logits + Other | 0.128 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 802,816,000B  → 单次 **0.1284 ms** × 1 层 = **0.128 ms** |
| * Elementwise / Norm | 37.532 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,211,264,000B  → 单次 **0.5048 ms** × 61 层 = **30.790 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 688,128,000B  → 单次 **0.1105 ms** × 61 层 = **6.742 ms** |
| * GEMM | 50.208 | 1.1% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 56000×4096×7168 (nvfp4)  → 单次 **0.4083 ms** × 61 层 = **24.909 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 56000×2112×7168 (nvfp4)  → 单次 **0.2106 ms** × 61 层 = **12.844 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 56000×7168×2048 (nvfp4)  → 单次 **0.2042 ms** × 61 层 = **12.455 ms** |
| * MoE Communication | 3126.221 | 66.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=56000·topk=8, H=7168, D+C=3,211,264,000+6,422,528,000B, intra on bw=5.375e+11B/s  → 单次 **51.2495 ms** × 61 层 = **3126.221 ms** |
| * MoE Compute | 298.910 | 6.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=448000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **4.9002 ms** × 61 层 = **298.910 ms** |
| **总计** | **4674.583** | **100%** | |

> 通信合计:3126.22 ms(66.9%)  — 计算合计:1548.36 ms(33.1%)  — 通信/计算 = 2.02×

## ISL=4000, `rtx5090` (EMPIRICAL), BS=1, TTFT=2720.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 498.330 | 18.3% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **8.0791 ms** × 61 层 = **492.827 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (nvfp4)  → 单次 **0.0902 ms** × 61 层 = **5.503 ms** |
| Logits + Other | 0.043 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 57,344,000B  → 单次 **0.0428 ms** × 1 层 = **0.043 ms** |
| * Elementwise / Norm | 12.165 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.1623 ms** × 61 层 = **9.900 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.74): mem-op 49,152,000B  → 单次 **0.0371 ms** × 61 层 = **2.265 ms** |
| * GEMM | 21.513 | 0.8% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×7168 (nvfp4)  → 单次 **0.1750 ms** × 61 层 = **10.673 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (nvfp4)  → 单次 **0.0902 ms** × 61 层 = **5.503 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×2048 (nvfp4)  → 单次 **0.0875 ms** × 61 层 = **5.337 ms** |
| * MoE Communication | 2060.078 | 75.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=4000·topk=8, H=7168, D+C=229,376,000+458,752,000B, intra on bw=48,000,000,000B/s  → 单次 **33.7718 ms** × 61 层 = **2060.078 ms** |
| * MoE Compute | 128.079 | 4.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **2.0997 ms** × 61 层 = **128.079 ms** |
| **总计** | **2720.207** | **100%** | |

> 通信合计:2060.08 ms(75.7%)  — 计算合计:660.13 ms(24.3%)  — 通信/计算 = 3.12×

## ISL=4000, `ppu_m890p` (EMPIRICAL), BS=6, TTFT=4707.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3018.838 | 64.1% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=6 s=4000 n=?/n_kv=? h=?  → 单次 **48.9420 ms** × 61 层 = **2985.460 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×2112×7168 (nvfp4)  → 单次 **0.5472 ms** × 61 层 = **33.378 ms** |
| Logits + Other | 0.129 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 344,064,000B  → 单次 **0.1295 ms** × 1 层 = **0.129 ms** |
| * Elementwise / Norm | 37.844 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,376,256,000B  → 单次 **0.5090 ms** × 61 层 = **31.048 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 294,912,000B  → 单次 **0.1114 ms** × 61 层 = **6.797 ms** |
| * GEMM | 130.479 | 2.8% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×4096×7168 (nvfp4)  → 单次 **1.0612 ms** × 61 层 = **64.734 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×2112×7168 (nvfp4)  → 单次 **0.5472 ms** × 61 层 = **33.378 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×7168×2048 (nvfp4)  → 单次 **0.5306 ms** × 61 层 = **32.367 ms** |
| * MoE Communication | 743.190 | 15.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=24000·topk=8, H=7168, D+C=1,376,256,000+2,752,512,000B, intra on bw=800,000,000,000B/s  → 单次 **12.1834 ms** × 61 层 = **743.190 ms** |
| * MoE Compute | 776.805 | 16.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1536000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **12.7345 ms** × 61 层 = **776.805 ms** |
| **总计** | **4707.286** | **100%** | |

> 通信合计:743.19 ms(15.8%)  — 计算合计:3964.10 ms(84.2%)  — 通信/计算 = 0.19×

## ISL=4000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=569.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 213.460 | 37.5% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **3.4228 ms** × 61 层 = **208.791 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.0765 ms** × 61 层 = **4.669 ms** |
| Logits + Other | 0.024 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.7): mem-op 57,344,000B  → 单次 **0.0244 ms** × 1 层 = **0.024 ms** |
| * Elementwise / Norm | 6.706 | 1.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 229,376,000B  → 单次 **0.0886 ms** × 61 层 = **5.404 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.69): mem-op 49,152,000B  → 单次 **0.0213 ms** × 61 层 = **1.302 ms** |
| * GEMM | 18.250 | 3.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×7168 (fp8)  → 单次 **0.1484 ms** × 61 层 = **9.054 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.0765 ms** × 61 层 = **4.669 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×2048 (fp8)  → 单次 **0.0742 ms** × 61 层 = **4.527 ms** |
| * MoE Communication | 221.921 | 39.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=4000·topk=8, H=7168, D+C=229,376,000+458,752,000B, intra on bw=450,000,000,000B/s  → 单次 **3.6381 ms** × 61 层 = **221.921 ms** |
| * MoE Compute | 108.653 | 19.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **1.7812 ms** × 61 层 = **108.653 ms** |
| **总计** | **569.015** | **100%** | |

> 通信合计:221.92 ms(39.0%)  — 计算合计:347.09 ms(61.0%)  — 通信/计算 = 0.64×

## ISL=4000, `b300_sxm` (EMPIRICAL), BS=22, TTFT=4931.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2034.535 | 41.3% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=22 s=4000 n=?/n_kv=? h=?  → 单次 **33.0993 ms** × 61 层 = **2019.056 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 88000×2112×7168 (nvfp4)  → 单次 **0.2538 ms** × 61 层 = **15.479 ms** |
| Logits + Other | 0.200 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,261,568,000B  → 单次 **0.2001 ms** × 1 层 = **0.200 ms** |
| * Elementwise / Norm | 58.770 | 1.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 5,046,272,000B  → 单次 **0.7915 ms** × 61 层 = **48.280 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 1,081,344,000B  → 单次 **0.1720 ms** × 61 层 = **10.490 ms** |
| * GEMM | 60.509 | 1.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 88000×4096×7168 (nvfp4)  → 单次 **0.4921 ms** × 61 层 = **30.020 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 88000×2112×7168 (nvfp4)  → 单次 **0.2538 ms** × 61 层 = **15.479 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 88000×7168×2048 (nvfp4)  → 单次 **0.2461 ms** × 61 层 = **15.010 ms** |
| * MoE Communication | 2416.735 | 49.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=88000·topk=8, H=7168, D+C=5,046,272,000+10,092,544,000B, intra on bw=900,000,000,000B/s  → 单次 **39.6186 ms** × 61 层 = **2416.735 ms** |
| * MoE Compute | 360.240 | 7.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=704000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **5.9056 ms** × 61 层 = **360.240 ms** |
| **总计** | **4930.989** | **100%** | |

> 通信合计:2416.73 ms(49.0%)  — 计算合计:2514.25 ms(51.0%)  — 通信/计算 = 0.96×

## ISL=4000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=4570.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 639.711 | 14.0% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **10.2580 ms** × 61 层 = **625.740 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.2290 ms** × 61 层 = **13.971 ms** |
| Logits + Other | 0.074 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 57,344,000B  → 单次 **0.0741 ms** × 1 层 = **0.074 ms** |
| * Elementwise / Norm | 21.435 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.2874 ms** × 61 层 = **17.534 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 49,152,000B  → 单次 **0.0640 ms** × 61 层 = **3.901 ms** |
| * GEMM | 54.613 | 1.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×7168 (fp8)  → 单次 **0.4442 ms** × 61 层 = **27.095 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.2290 ms** × 61 层 = **13.971 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×2048 (fp8)  → 单次 **0.2221 ms** × 61 层 = **13.547 ms** |
| * MoE Communication | 3529.819 | 77.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=4000·topk=8, H=7168, D+C=229,376,000+458,752,000B, intra on bw=28,000,000,000B/s  → 单次 **57.8659 ms** × 61 层 = **3529.819 ms** |
| * MoE Compute | 325.138 | 7.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **5.3301 ms** × 61 层 = **325.138 ms** |
| **总计** | **4570.790** | **100%** | |

> 通信合计:3529.82 ms(77.2%)  — 计算合计:1040.97 ms(22.8%)  — 通信/计算 = 3.39×

## ISL=4000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=3067.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 762.039 | 24.8% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **12.3546 ms** × 61 层 = **753.629 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (nvfp4)  → 单次 **0.1379 ms** × 61 层 = **8.410 ms** |
| Logits + Other | 0.056 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 57,344,000B  → 单次 **0.0563 ms** × 1 层 = **0.056 ms** |
| * Elementwise / Norm | 16.168 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.2163 ms** × 61 层 = **13.196 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.75): mem-op 49,152,000B  → 单次 **0.0487 ms** × 61 层 = **2.972 ms** |
| * GEMM | 32.877 | 1.1% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×7168 (nvfp4)  → 单次 **0.2674 ms** × 61 层 = **16.311 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (nvfp4)  → 单次 **0.1379 ms** × 61 层 = **8.410 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×2048 (nvfp4)  → 单次 **0.1337 ms** × 61 层 = **8.156 ms** |
| * MoE Communication | 2060.078 | 67.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=4000·topk=8, H=7168, D+C=229,376,000+458,752,000B, intra on bw=48,000,000,000B/s  → 单次 **33.7718 ms** × 61 层 = **2060.078 ms** |
| * MoE Compute | 195.734 | 6.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **3.2088 ms** × 61 层 = **195.734 ms** |
| **总计** | **3066.953** | **100%** | |

> 通信合计:2060.08 ms(67.2%)  — 计算合计:1006.88 ms(32.8%)  — 通信/计算 = 2.05×

## ISL=4000, `ppu_m890l` (EMPIRICAL), BS=5, TTFT=4196.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2725.888 | 65.0% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=5 s=4000 n=?/n_kv=? h=?  → 单次 **44.1926 ms** × 61 层 = **2695.748 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 20000×2112×7168 (nvfp4)  → 单次 **0.4941 ms** × 61 层 = **30.139 ms** |
| Logits + Other | 0.108 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 286,720,000B  → 单次 **0.1084 ms** × 1 层 = **0.108 ms** |
| * Elementwise / Norm | 31.598 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,146,880,000B  → 单次 **0.4246 ms** × 61 层 = **25.903 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 245,760,000B  → 单次 **0.0934 ms** × 61 层 = **5.695 ms** |
| * GEMM | 117.817 | 2.8% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 20000×4096×7168 (nvfp4)  → 单次 **0.9582 ms** × 61 层 = **58.452 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 20000×2112×7168 (nvfp4)  → 单次 **0.4941 ms** × 61 层 = **30.139 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 20000×7168×2048 (nvfp4)  → 单次 **0.4791 ms** × 61 层 = **29.226 ms** |
| * MoE Communication | 619.731 | 14.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=20000·topk=8, H=7168, D+C=1,146,880,000+2,293,760,000B, intra on bw=800,000,000,000B/s  → 单次 **10.1595 ms** × 61 层 = **619.731 ms** |
| * MoE Compute | 701.423 | 16.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1280000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **11.4987 ms** × 61 层 = **701.423 ms** |
| **总计** | **4196.566** | **100%** | |

> 通信合计:619.73 ms(14.8%)  — 计算合计:3576.83 ms(85.2%)  — 通信/计算 = 0.17×

## ISL=4000, `l20` (EMPIRICAL), BS=1, TTFT=5386.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 883.312 | 16.4% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **14.1638 ms** × 61 层 = **863.993 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.3167 ms** × 61 层 = **19.319 ms** |
| Logits + Other | 0.086 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 57,344,000B  → 单次 **0.0860 ms** × 1 层 = **0.086 ms** |
| * Elementwise / Norm | 24.947 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.3349 ms** × 61 层 = **20.426 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 49,152,000B  → 单次 **0.0741 ms** × 61 层 = **4.521 ms** |
| * GEMM | 75.521 | 1.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×7168 (fp8)  → 单次 **0.6142 ms** × 61 层 = **37.468 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.3167 ms** × 61 层 = **19.319 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×2048 (fp8)  → 单次 **0.3071 ms** × 61 层 = **18.734 ms** |
| * MoE Communication | 3953.104 | 73.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=4000·topk=8, H=7168, D+C=229,376,000+458,752,000B, intra on bw=25,000,000,000B/s  → 单次 **64.8050 ms** × 61 层 = **3953.104 ms** |
| * MoE Compute | 449.615 | 8.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **7.3707 ms** × 61 层 = **449.615 ms** |
| **总计** | **5386.586** | **100%** | |

> 通信合计:3953.10 ms(73.4%)  — 计算合计:1433.48 ms(26.6%)  — 通信/计算 = 2.76×

## ISL=4000, `mi308x` (EMPIRICAL), BS=2, TTFT=3862.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2079.918 | 53.8% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=2 s=4000 n=?/n_kv=? h=?  → 单次 **33.3513 ms** × 61 层 = **2034.427 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×2112×7168 (fp8)  → 单次 **0.7458 ms** × 61 层 = **45.491 ms** |
| Logits + Other | 0.030 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.72): mem-op 114,688,000B  → 单次 **0.0300 ms** × 1 层 = **0.030 ms** |
| * Elementwise / Norm | 8.380 | 0.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 458,752,000B  → 单次 **0.1112 ms** × 61 层 = **6.783 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.71): mem-op 98,304,000B  → 单次 **0.0262 ms** × 61 层 = **1.597 ms** |
| * GEMM | 177.829 | 4.6% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×4096×7168 (fp8)  → 单次 **1.4463 ms** × 61 层 = **88.225 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×2112×7168 (fp8)  → 单次 **0.7458 ms** × 61 层 = **45.491 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×7168×2048 (fp8)  → 单次 **0.7232 ms** × 61 层 = **44.113 ms** |
| * MoE Communication | 537.846 | 13.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=8000·topk=8, H=7168, D+C=458,752,000+917,504,000B, intra on bw=4.480e+11B/s  → 单次 **8.8171 ms** × 61 层 = **537.846 ms** |
| * MoE Compute | 1058.700 | 27.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **17.3557 ms** × 61 层 = **1058.700 ms** |
| **总计** | **3862.703** | **100%** | |

> 通信合计:537.85 ms(13.9%)  — 计算合计:3324.86 ms(86.1%)  — 通信/计算 = 0.16×

## ISL=4000, `rtx4090` (EMPIRICAL), BS=1, TTFT=4570.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 639.711 | 14.0% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **10.2580 ms** × 61 层 = **625.740 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.2290 ms** × 61 层 = **13.971 ms** |
| Logits + Other | 0.074 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 57,344,000B  → 单次 **0.0741 ms** × 1 层 = **0.074 ms** |
| * Elementwise / Norm | 21.435 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.2874 ms** × 61 层 = **17.534 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 49,152,000B  → 单次 **0.0640 ms** × 61 层 = **3.901 ms** |
| * GEMM | 54.613 | 1.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×7168 (fp8)  → 单次 **0.4442 ms** × 61 层 = **27.095 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.2290 ms** × 61 层 = **13.971 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×2048 (fp8)  → 单次 **0.2221 ms** × 61 层 = **13.547 ms** |
| * MoE Communication | 3529.819 | 77.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=4000·topk=8, H=7168, D+C=229,376,000+458,752,000B, intra on bw=28,000,000,000B/s  → 单次 **57.8659 ms** × 61 层 = **3529.819 ms** |
| * MoE Compute | 325.138 | 7.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **5.3301 ms** × 61 层 = **325.138 ms** |
| **总计** | **4570.790** | **100%** | |

> 通信合计:3529.82 ms(77.2%)  — 计算合计:1040.97 ms(22.8%)  — 通信/计算 = 3.39×

## ISL=4000, `ppu_m530` (EMPIRICAL), BS=3, TTFT=4083.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2546.435 | 62.4% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=3 s=4000 n=?/n_kv=? h=?  → 单次 **41.2824 ms** × 61 层 = **2518.223 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×2112×7168 (nvfp4)  → 单次 **0.4625 ms** × 61 层 = **28.212 ms** |
| Logits + Other | 0.093 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 172,032,000B  → 单次 **0.0926 ms** × 1 层 = **0.093 ms** |
| * Elementwise / Norm | 26.913 | 0.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 688,128,000B  → 单次 **0.3614 ms** × 61 层 = **22.045 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 147,456,000B  → 单次 **0.0798 ms** × 61 层 = **4.868 ms** |
| * GEMM | 110.283 | 2.7% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×4096×7168 (nvfp4)  → 单次 **0.8969 ms** × 61 层 = **54.714 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×2112×7168 (nvfp4)  → 单次 **0.4625 ms** × 61 层 = **28.212 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×7168×2048 (nvfp4)  → 单次 **0.4485 ms** × 61 层 = **27.357 ms** |
| * MoE Communication | 743.190 | 18.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=12000·topk=8, H=7168, D+C=688,128,000+1,376,256,000B, intra on bw=400,000,000,000B/s  → 单次 **12.1834 ms** × 61 层 = **743.190 ms** |
| * MoE Compute | 656.567 | 16.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=768000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **10.7634 ms** × 61 层 = **656.567 ms** |
| **总计** | **4083.480** | **100%** | |

> 通信合计:743.19 ms(18.2%)  — 计算合计:3340.29 ms(81.8%)  — 通信/计算 = 0.22×

## ISL=4000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=2645.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 445.845 | 16.9% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **7.2332 ms** × 61 层 = **441.227 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (nvfp4)  → 单次 **0.0757 ms** × 61 层 = **4.617 ms** |
| Logits + Other | 0.048 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 57,344,000B  → 单次 **0.0479 ms** × 1 层 = **0.048 ms** |
| * Elementwise / Norm | 13.665 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.1825 ms** × 61 层 = **11.135 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.74): mem-op 49,152,000B  → 单次 **0.0415 ms** × 61 层 = **2.530 ms** |
| * GEMM | 18.050 | 0.7% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×7168 (nvfp4)  → 单次 **0.1468 ms** × 61 层 = **8.955 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (nvfp4)  → 单次 **0.0757 ms** × 61 层 = **4.617 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×2048 (nvfp4)  → 单次 **0.0734 ms** × 61 层 = **4.477 ms** |
| * MoE Communication | 2060.078 | 77.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=4000·topk=8, H=7168, D+C=229,376,000+458,752,000B, intra on bw=48,000,000,000B/s  → 单次 **33.7718 ms** × 61 层 = **2060.078 ms** |
| * MoE Compute | 107.458 | 4.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **1.7616 ms** × 61 层 = **107.458 ms** |
| **总计** | **2645.142** | **100%** | |

> 通信合计:2060.08 ms(77.9%)  — 计算合计:585.06 ms(22.1%)  — 通信/计算 = 3.52×

## ISL=32000, `h20` (EMPIRICAL), BS=1, TTFT=45206.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 36622.137 | 81.0% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **596.2713 ms** × 61 层 = **36372.551 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **4.0916 ms** × 61 层 = **249.586 ms** |
| Logits + Other | 0.143 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 458,752,000B  → 单次 **0.1429 ms** × 1 层 = **0.143 ms** |
| * Elementwise / Norm | 41.806 | 0.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.5625 ms** × 61 层 = **34.310 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1229 ms** × 61 层 = **7.496 ms** |
| * GEMM | 975.654 | 2.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **7.9352 ms** × 61 层 = **484.045 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **4.0916 ms** × 61 层 = **249.586 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **3.9676 ms** × 61 层 = **242.023 ms** |
| * MoE Communication | 1758.291 | 3.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=450,000,000,000B/s  → 单次 **28.8244 ms** × 61 层 = **1758.291 ms** |
| * MoE Compute | 5808.544 | 12.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **95.2220 ms** × 61 层 = **5808.544 ms** |
| **总计** | **45206.574** | **100%** | |

> 通信合计:1758.29 ms(3.9%)  — 计算合计:43448.28 ms(96.1%)  — 通信/计算 = 0.04×

## ISL=32000, `b200_sxm` (EMPIRICAL), BS=1, TTFT=3525.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2400.714 | 68.1% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **39.2214 ms** × 61 层 = **2392.506 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.1346 ms** × 61 层 = **8.209 ms** |
| Logits + Other | 0.075 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 21.604 | 0.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 61 层 = **3.931 ms** |
| * GEMM | 32.088 | 0.9% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.2610 ms** × 61 层 = **15.920 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.1346 ms** × 61 层 = **8.209 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.1305 ms** × 61 层 = **7.960 ms** |
| * MoE Communication | 880.365 | 25.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=900,000,000,000B/s  → 单次 **14.4322 ms** × 61 层 = **880.365 ms** |
| * MoE Compute | 191.037 | 5.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **3.1317 ms** × 61 层 = **191.037 ms** |
| **总计** | **3525.883** | **100%** | |

> 通信合计:880.37 ms(25.0%)  — 计算合计:2645.52 ms(75.0%)  — 通信/计算 = 0.33×

## ISL=32000, `gb300` (EMPIRICAL), BS=1, TTFT=3194.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2158.180 | 67.6% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **35.2993 ms** × 61 层 = **2153.255 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0807 ms** × 61 层 = **4.925 ms** |
| Logits + Other | 0.075 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 21.604 | 0.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 61 层 = **3.931 ms** |
| * GEMM | 19.253 | 0.6% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.1566 ms** × 61 层 = **9.552 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0807 ms** × 61 层 = **4.925 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.0783 ms** × 61 层 = **4.776 ms** |
| * MoE Communication | 880.365 | 27.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **14.4322 ms** × 61 层 = **880.365 ms** |
| * MoE Compute | 114.622 | 3.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **1.8790 ms** × 61 层 = **114.622 ms** |
| **总计** | **3194.099** | **100%** | |

> 通信合计:880.37 ms(27.6%)  — 计算合计:2313.73 ms(72.4%)  — 通信/计算 = 0.38×

## ISL=32000, `b300_sxm` (EMPIRICAL), BS=1, TTFT=3453.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2398.134 | 69.4% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **39.2214 ms** × 61 层 = **2392.506 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0923 ms** × 61 层 = **5.629 ms** |
| Logits + Other | 0.075 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 21.604 | 0.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 61 层 = **3.931 ms** |
| * GEMM | 22.003 | 0.6% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.1790 ms** × 61 层 = **10.916 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0923 ms** × 61 层 = **5.629 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.0895 ms** × 61 层 = **5.458 ms** |
| * MoE Communication | 880.365 | 25.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=900,000,000,000B/s  → 单次 **14.4322 ms** × 61 层 = **880.365 ms** |
| * MoE Compute | 130.997 | 3.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **2.1475 ms** × 61 层 = **130.997 ms** |
| **总计** | **3453.178** | **100%** | |

> 通信合计:880.37 ms(25.5%)  — 计算合计:2572.81 ms(74.5%)  — 通信/计算 = 0.34×

## ISL=32000, `h200_sxm` (EMPIRICAL), BS=1, TTFT=8289.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5480.360 | 66.1% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **89.2297 ms** × 61 层 = **5443.011 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **0.6123 ms** × 61 层 = **37.350 ms** |
| Logits + Other | 0.122 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 458,752,000B  → 单次 **0.1225 ms** × 1 层 = **0.122 ms** |
| * Elementwise / Norm | 35.762 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.4809 ms** × 61 层 = **29.333 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1054 ms** × 61 层 = **6.429 ms** |
| * GEMM | 146.003 | 1.8% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **1.1875 ms** × 61 层 = **72.436 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **0.6123 ms** × 61 层 = **37.350 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **0.5937 ms** × 61 层 = **36.218 ms** |
| * MoE Communication | 1758.291 | 21.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=450,000,000,000B/s  → 单次 **28.8244 ms** × 61 层 = **1758.291 ms** |
| * MoE Compute | 869.226 | 10.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **14.2496 ms** × 61 层 = **869.226 ms** |
| **总计** | **8289.765** | **100%** | |

> 通信合计:1758.29 ms(21.2%)  — 计算合计:6531.47 ms(78.8%)  — 通信/计算 = 0.27×

## ISL=32000, `gb200` (EMPIRICAL), BS=1, TTFT=3263.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2160.643 | 66.2% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **35.2993 ms** × 61 层 = **2153.255 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.1211 ms** × 61 层 = **7.388 ms** |
| Logits + Other | 0.075 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 21.604 | 0.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 61 层 = **3.931 ms** |
| * GEMM | 28.879 | 0.9% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.2349 ms** × 61 层 = **14.328 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.1211 ms** × 61 层 = **7.388 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.1174 ms** × 61 层 = **7.164 ms** |
| * MoE Communication | 880.365 | 27.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **14.4322 ms** × 61 层 = **880.365 ms** |
| * MoE Compute | 171.933 | 5.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **2.8186 ms** × 61 层 = **171.933 ms** |
| **总计** | **3263.499** | **100%** | |

> 通信合计:880.37 ms(27.0%)  — 计算合计:2383.13 ms(73.0%)  — 通信/计算 = 0.37×

## ISL=32000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=10499.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5480.341 | 52.2% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **89.2297 ms** × 61 层 = **5443.011 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **0.6120 ms** × 61 层 = **37.331 ms** |
| Logits + Other | 0.174 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.1742 ms** × 1 层 = **0.174 ms** |
| * Elementwise / Norm | 51.083 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.6877 ms** × 61 层 = **41.950 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1497 ms** × 61 层 = **9.133 ms** |
| * GEMM | 145.929 | 1.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **1.1869 ms** × 61 层 = **72.399 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **0.6120 ms** × 61 层 = **37.331 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **0.5934 ms** × 61 层 = **36.199 ms** |
| * MoE Communication | 3953.104 | 37.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=200,000,000,000B/s  → 单次 **64.8050 ms** × 61 层 = **3953.104 ms** |
| * MoE Compute | 868.787 | 8.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **14.2424 ms** × 61 层 = **868.787 ms** |
| **总计** | **10499.419** | **100%** | |

> 通信合计:3953.10 ms(37.7%)  — 计算合计:6546.31 ms(62.3%)  — 通信/计算 = 0.60×

## ISL=32000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=20473.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 12712.379 | 62.1% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **207.6427 ms** × 61 层 = **12666.206 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.7569 ms** × 61 层 = **46.173 ms** |
| Logits + Other | 0.361 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.3614 ms** × 1 层 = **0.361 ms** |
| * Elementwise / Norm | 106.555 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.4366 ms** × 61 层 = **87.633 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3102 ms** × 61 层 = **18.922 ms** |
| * GEMM | 180.496 | 0.9% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.4680 ms** × 61 层 = **89.548 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.7569 ms** × 61 层 = **46.173 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.7340 ms** × 61 层 = **44.774 ms** |
| * MoE Communication | 6398.754 | 31.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=1.500e+11B/s  → 单次 **104.8976 ms** × 61 层 = **6398.754 ms** |
| * MoE Compute | 1074.581 | 5.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=4  → 单次 **17.6161 ms** × 61 层 = **1074.581 ms** |
| **总计** | **20473.126** | **100%** | |

> 通信合计:6398.75 ms(31.3%)  — 计算合计:14074.37 ms(68.7%)  — 通信/计算 = 0.45×

## ISL=32000, `mi355x` (EMPIRICAL), BS=1, TTFT=4155.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2146.391 | 51.7% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **35.0664 ms** × 61 层 = **2139.052 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.1203 ms** × 61 层 = **7.339 ms** |
| Logits + Other | 0.075 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 21.604 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 61 层 = **3.931 ms** |
| * GEMM | 28.690 | 0.7% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.2333 ms** × 61 层 = **14.234 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.1203 ms** × 61 层 = **7.339 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.1167 ms** × 61 层 = **7.117 ms** |
| * MoE Communication | 1787.458 | 43.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=5.375e+11B/s  → 单次 **29.3026 ms** × 61 层 = **1787.458 ms** |
| * MoE Compute | 170.806 | 4.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **2.8001 ms** × 61 层 = **170.806 ms** |
| **总计** | **4155.023** | **100%** | |

> 通信合计:1787.46 ms(43.0%)  — 计算合计:2367.57 ms(57.0%)  — 通信/计算 = 0.75×

## ISL=32000, `rtx4090` (EMPIRICAL), BS=1, TTFT=47853.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16424.304 | 34.3% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **267.4187 ms** × 61 层 = **16312.538 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **1.8322 ms** × 61 层 = **111.766 ms** |
| Logits + Other | 0.572 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 458,752,000B  → 单次 **0.5719 ms** × 1 层 = **0.572 ms** |
| * Elementwise / Norm | 168.920 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **2.2786 ms** × 61 层 = **138.992 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.4906 ms** × 61 层 = **29.928 ms** |
| * GEMM | 436.904 | 0.9% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **3.5534 ms** × 61 层 = **216.759 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **1.8322 ms** × 61 层 = **111.766 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **1.7767 ms** × 61 层 = **108.379 ms** |
| * MoE Communication | 28221.471 | 59.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=28,000,000,000B/s  → 单次 **462.6471 ms** × 61 层 = **28221.471 ms** |
| * MoE Compute | 2601.103 | 5.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **42.6410 ms** × 61 层 = **2601.103 ms** |
| **总计** | **47853.273** | **100%** | |

> 通信合计:28221.47 ms(59.0%)  — 计算合计:19631.80 ms(41.0%)  — 通信/计算 = 1.44×

## ISL=32000, `ppu_m890p` (EMPIRICAL), BS=1, TTFT=15266.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13015.920 | 85.3% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **212.6462 ms** × 61 层 = **12971.416 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.7296 ms** × 61 层 = **44.504 ms** |
| Logits + Other | 0.172 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.1717 ms** × 1 层 = **0.172 ms** |
| * Elementwise / Norm | 50.337 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.6776 ms** × 61 层 = **41.336 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1476 ms** × 61 层 = **9.001 ms** |
| * GEMM | 173.972 | 1.1% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.4149 ms** × 61 层 = **86.312 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.7296 ms** × 61 层 = **44.504 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.7075 ms** × 61 层 = **43.156 ms** |
| * MoE Communication | 990.106 | 6.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=800,000,000,000B/s  → 单次 **16.2312 ms** × 61 层 = **990.106 ms** |
| * MoE Compute | 1035.740 | 6.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **16.9794 ms** × 61 层 = **1035.740 ms** |
| **总计** | **15266.248** | **100%** | |

> 通信合计:990.11 ms(6.5%)  — 计算合计:14276.14 ms(93.5%)  — 通信/计算 = 0.07×

## ISL=32000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=8305.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5480.360 | 66.0% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **89.2297 ms** × 61 层 = **5443.011 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **0.6123 ms** × 61 层 = **37.350 ms** |
| Logits + Other | 0.174 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.1742 ms** × 1 层 = **0.174 ms** |
| * Elementwise / Norm | 51.083 | 0.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.6877 ms** × 61 层 = **41.950 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1497 ms** × 61 层 = **9.133 ms** |
| * GEMM | 146.003 | 1.8% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **1.1875 ms** × 61 层 = **72.436 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **0.6123 ms** × 61 层 = **37.350 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **0.5937 ms** × 61 层 = **36.218 ms** |
| * MoE Communication | 1758.291 | 21.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=450,000,000,000B/s  → 单次 **28.8244 ms** × 61 层 = **1758.291 ms** |
| * MoE Compute | 869.226 | 10.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **14.2496 ms** × 61 层 = **869.226 ms** |
| **总计** | **8305.137** | **100%** | |

> 通信合计:1758.29 ms(21.2%)  — 计算合计:6546.85 ms(78.8%)  — 通信/计算 = 0.27×

## ISL=32000, `rtx5090` (EMPIRICAL), BS=1, TTFT=30647.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 12891.611 | 42.1% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **210.6161 ms** × 61 层 = **12847.584 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.7218 ms** × 61 层 = **44.027 ms** |
| Logits + Other | 0.322 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.3216 ms** × 1 层 = **0.322 ms** |
| * Elementwise / Norm | 94.756 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.2773 ms** × 61 层 = **77.916 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.2761 ms** × 61 层 = **16.840 ms** |
| * GEMM | 172.106 | 0.6% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.3998 ms** × 61 层 = **85.386 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.7218 ms** × 61 层 = **44.027 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.6999 ms** × 61 层 = **42.693 ms** |
| * MoE Communication | 16463.541 | 53.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=48,000,000,000B/s  → 单次 **269.8941 ms** × 61 层 = **16463.541 ms** |
| * MoE Compute | 1024.630 | 3.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **16.7972 ms** × 61 层 = **1024.630 ms** |
| **总计** | **30646.965** | **100%** | |

> 通信合计:16463.54 ms(53.7%)  — 计算合计:14183.42 ms(46.3%)  — 通信/计算 = 1.16×

## ISL=32000, `l20` (EMPIRICAL), BS=1, TTFT=58684.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 22678.143 | 38.6% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **369.2391 ms** × 61 层 = **22523.588 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **2.5337 ms** × 61 层 = **154.555 ms** |
| Logits + Other | 0.667 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 458,752,000B  → 单次 **0.6667 ms** × 1 层 = **0.667 ms** |
| * Elementwise / Norm | 197.012 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **2.6578 ms** × 61 层 = **162.127 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.5719 ms** × 61 层 = **34.885 ms** |
| * GEMM | 604.171 | 1.0% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **4.9138 ms** × 61 层 = **299.744 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **2.5337 ms** × 61 层 = **154.555 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **2.4569 ms** × 61 层 = **149.872 ms** |
| * MoE Communication | 31607.754 | 53.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=25,000,000,000B/s  → 单次 **518.1599 ms** × 61 层 = **31607.754 ms** |
| * MoE Compute | 3596.923 | 6.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **58.9659 ms** × 61 层 = **3596.923 ms** |
| **总计** | **58684.670** | **100%** | |

> 通信合计:31607.75 ms(53.9%)  — 计算合计:27076.92 ms(46.1%)  — 通信/计算 = 1.17×

## ISL=32000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=47853.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16424.304 | 34.3% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **267.4187 ms** × 61 层 = **16312.538 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **1.8322 ms** × 61 层 = **111.766 ms** |
| Logits + Other | 0.572 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 458,752,000B  → 单次 **0.5719 ms** × 1 层 = **0.572 ms** |
| * Elementwise / Norm | 168.920 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **2.2786 ms** × 61 层 = **138.992 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.4906 ms** × 61 层 = **29.928 ms** |
| * GEMM | 436.904 | 0.9% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **3.5534 ms** × 61 层 = **216.759 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **1.8322 ms** × 61 层 = **111.766 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **1.7767 ms** × 61 层 = **108.379 ms** |
| * MoE Communication | 28221.471 | 59.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=28,000,000,000B/s  → 单次 **462.6471 ms** × 61 层 = **28221.471 ms** |
| * MoE Compute | 2601.103 | 5.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **42.6410 ms** × 61 层 = **2601.103 ms** |
| **总计** | **47853.273** | **100%** | |

> 通信合计:28221.47 ms(59.0%)  — 计算合计:19631.80 ms(41.0%)  — 通信/计算 = 1.44×

## ISL=32000, `ppu_m530` (EMPIRICAL), BS=1, TTFT=26052.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21957.904 | 84.3% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **358.7323 ms** × 61 层 = **21882.673 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **1.2333 ms** × 61 层 = **75.232 ms** |
| Logits + Other | 0.242 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.2419 ms** × 1 层 = **0.242 ms** |
| * Elementwise / Norm | 71.159 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.9587 ms** × 61 层 = **58.483 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.2078 ms** × 61 层 = **12.676 ms** |
| * GEMM | 294.087 | 1.1% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **2.3919 ms** × 61 层 = **145.904 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **1.2333 ms** × 61 层 = **75.232 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **1.1959 ms** × 61 层 = **72.952 ms** |
| * MoE Communication | 1977.772 | 7.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=400,000,000,000B/s  → 单次 **32.4225 ms** × 61 层 = **1977.772 ms** |
| * MoE Compute | 1750.844 | 6.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **28.7024 ms** × 61 层 = **1750.844 ms** |
| **总计** | **26052.008** | **100%** | |

> 通信合计:1977.77 ms(7.6%)  — 计算合计:24074.24 ms(92.4%)  — 通信/计算 = 0.08×

## ISL=32000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=45206.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 36622.137 | 81.0% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **596.2713 ms** × 61 层 = **36372.551 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **4.0916 ms** × 61 层 = **249.586 ms** |
| Logits + Other | 0.143 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 458,752,000B  → 单次 **0.1429 ms** × 1 层 = **0.143 ms** |
| * Elementwise / Norm | 41.806 | 0.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.5625 ms** × 61 层 = **34.310 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1229 ms** × 61 层 = **7.496 ms** |
| * GEMM | 975.654 | 2.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **7.9352 ms** × 61 层 = **484.045 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **4.0916 ms** × 61 层 = **249.586 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **3.9676 ms** × 61 层 = **242.023 ms** |
| * MoE Communication | 1758.291 | 3.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=450,000,000,000B/s  → 单次 **28.8244 ms** × 61 层 = **1758.291 ms** |
| * MoE Compute | 5808.544 | 12.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **95.2220 ms** × 61 层 = **5808.544 ms** |
| **总计** | **45206.574** | **100%** | |

> 通信合计:1758.29 ms(3.9%)  — 计算合计:43448.28 ms(96.1%)  — 通信/计算 = 0.04×

## ISL=32000, `mi308x` (EMPIRICAL), BS=1, TTFT=33822.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 26699.883 | 78.9% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **434.7200 ms** × 61 层 = **26517.919 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **2.9830 ms** × 61 层 = **181.964 ms** |
| Logits + Other | 0.111 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 458,752,000B  → 单次 **0.1112 ms** × 1 层 = **0.111 ms** |
| * Elementwise / Norm | 32.423 | 0.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.4358 ms** × 61 层 = **26.583 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 393,216,000B  → 单次 **0.0957 ms** × 61 层 = **5.840 ms** |
| * GEMM | 711.314 | 2.1% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **5.7852 ms** × 61 层 = **352.900 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **2.9830 ms** × 61 层 = **181.964 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **2.8926 ms** × 61 层 = **176.450 ms** |
| * MoE Communication | 2144.063 | 6.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=4.480e+11B/s  → 单次 **35.1486 ms** × 61 层 = **2144.063 ms** |
| * MoE Compute | 4234.801 | 12.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **69.4230 ms** × 61 层 = **4234.801 ms** |
| **总计** | **33822.595** | **100%** | |

> 通信合计:2144.06 ms(6.3%)  — 计算合计:31678.53 ms(93.7%)  — 通信/计算 = 0.07×

## ISL=32000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=29114.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11539.369 | 39.6% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **188.5644 ms** × 61 层 = **11502.431 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.6056 ms** × 61 层 = **36.939 ms** |
| Logits + Other | 0.362 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.3621 ms** × 1 层 = **0.362 ms** |
| * Elementwise / Norm | 106.754 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.4393 ms** × 61 层 = **87.797 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3108 ms** × 61 层 = **18.957 ms** |
| * GEMM | 144.397 | 0.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.1744 ms** × 61 层 = **71.639 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.6056 ms** × 61 层 = **36.939 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.5872 ms** × 61 层 = **35.819 ms** |
| * MoE Communication | 16463.541 | 56.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=48,000,000,000B/s  → 单次 **269.8941 ms** × 61 层 = **16463.541 ms** |
| * MoE Compute | 859.665 | 3.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **14.0929 ms** × 61 层 = **859.665 ms** |
| **总计** | **29114.088** | **100%** | |

> 通信合计:16463.54 ms(56.5%)  — 计算合计:12650.55 ms(43.5%)  — 通信/计算 = 1.30×

## ISL=32000, `ppu_m890l` (EMPIRICAL), BS=1, TTFT=16454.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14103.412 | 85.7% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **230.4129 ms** × 61 层 = **14055.189 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.7905 ms** × 61 层 = **48.223 ms** |
| Logits + Other | 0.172 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.1717 ms** × 1 层 = **0.172 ms** |
| * Elementwise / Norm | 50.337 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.6776 ms** × 61 层 = **41.336 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1476 ms** × 61 层 = **9.001 ms** |
| * GEMM | 188.508 | 1.1% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.5332 ms** × 61 层 = **93.523 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.7905 ms** × 61 层 = **48.223 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.7666 ms** × 61 层 = **46.762 ms** |
| * MoE Communication | 990.106 | 6.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=800,000,000,000B/s  → 单次 **16.2312 ms** × 61 层 = **990.106 ms** |
| * MoE Compute | 1122.277 | 6.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **18.3980 ms** × 61 层 = **1122.277 ms** |
| **总计** | **16454.812** | **100%** | |

> 通信合计:990.11 ms(6.0%)  — 计算合计:15464.71 ms(94.0%)  — 通信/计算 = 0.06×

## ISL=32000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=38133.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19713.771 | 51.7% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **322.0736 ms** × 61 层 = **19646.487 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **1.1030 ms** × 61 层 = **67.284 ms** |
| Logits + Other | 0.430 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.4297 ms** × 1 层 = **0.430 ms** |
| * Elementwise / Norm | 126.781 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.7097 ms** × 61 层 = **104.290 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3687 ms** × 61 层 = **22.492 ms** |
| * GEMM | 263.018 | 0.7% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **2.1392 ms** × 61 层 = **130.489 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **1.1030 ms** × 61 层 = **67.284 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **1.0696 ms** × 61 层 = **65.245 ms** |
| * MoE Communication | 16463.541 | 43.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=48,000,000,000B/s  → 单次 **269.8941 ms** × 61 层 = **16463.541 ms** |
| * MoE Compute | 1565.873 | 4.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **25.6701 ms** × 61 层 = **1565.873 ms** |
| **总计** | **38133.414** | **100%** | |

> 通信合计:16463.54 ms(43.2%)  — 计算合计:21669.87 ms(56.8%)  — 通信/计算 = 0.76×

## ISL=64000, `gb200` (EMPIRICAL), BS=1, TTFT=9935.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7732.653 | 77.8% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **126.5226 ms** × 61 层 = **7717.877 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.2422 ms** × 61 层 = **14.775 ms** |
| Logits + Other | 0.146 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 1 层 = **0.146 ms** |
| * Elementwise / Norm | 42.842 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.5764 ms** × 61 层 = **35.163 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 61 层 = **7.679 ms** |
| * GEMM | 57.759 | 0.6% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.4698 ms** × 61 层 = **28.655 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.2422 ms** × 61 层 = **14.775 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.2349 ms** × 61 层 = **14.328 ms** |
| * MoE Communication | 1758.291 | 17.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **28.8244 ms** × 61 层 = **1758.291 ms** |
| * MoE Compute | 343.866 | 3.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **5.6371 ms** × 61 层 = **343.866 ms** |
| **总计** | **9935.556** | **100%** | |

> 通信合计:1758.29 ms(17.7%)  — 计算合计:8177.27 ms(82.3%)  — 通信/计算 = 0.22×

## ISL=64000, `h20` (EMPIRICAL), BS=1, TTFT=148034.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 130868.720 | 88.4% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **2137.2057 ms** × 61 层 = **130369.549 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **8.1831 ms** × 61 层 = **499.172 ms** |
| Logits + Other | 0.283 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2827 ms** × 1 层 = **0.283 ms** |
| * Elementwise / Norm | 83.245 | 0.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **1.1219 ms** × 61 层 = **68.436 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2428 ms** × 61 层 = **14.809 ms** |
| * GEMM | 1951.308 | 1.3% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (fp8)  → 单次 **15.8703 ms** × 61 层 = **968.091 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **8.1831 ms** × 61 层 = **499.172 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (fp8)  → 单次 **7.9352 ms** × 61 层 = **484.045 ms** |
| * MoE Communication | 3514.142 | 2.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=450,000,000,000B/s  → 单次 **57.6089 ms** × 61 层 = **3514.142 ms** |
| * MoE Compute | 11617.088 | 7.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **190.4441 ms** × 61 层 = **11617.088 ms** |
| **总计** | **148034.786** | **100%** | |

> 通信合计:3514.14 ms(2.4%)  — 计算合计:144520.64 ms(97.6%)  — 通信/计算 = 0.02×

## ISL=64000, `b300_sxm` (EMPIRICAL), BS=1, TTFT=10694.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8586.677 | 80.3% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **140.5806 ms** × 61 层 = **8575.419 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1845 ms** × 61 层 = **11.258 ms** |
| Logits + Other | 0.146 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 1 层 = **0.146 ms** |
| * Elementwise / Norm | 42.842 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.5764 ms** × 61 层 = **35.163 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 61 层 = **7.679 ms** |
| * GEMM | 44.007 | 0.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.3579 ms** × 61 层 = **21.833 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1845 ms** × 61 层 = **11.258 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.1790 ms** × 61 层 = **10.916 ms** |
| * MoE Communication | 1758.291 | 16.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=900,000,000,000B/s  → 单次 **28.8244 ms** × 61 层 = **1758.291 ms** |
| * MoE Compute | 261.993 | 2.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **4.2950 ms** × 61 层 = **261.993 ms** |
| **总计** | **10693.955** | **100%** | |

> 通信合计:1758.29 ms(16.4%)  — 计算合计:8935.66 ms(83.6%)  — 通信/计算 = 0.20×

## ISL=64000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=25230.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19583.995 | 77.6% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **319.8245 ms** × 61 层 = **19509.295 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **1.2246 ms** × 61 层 = **74.699 ms** |
| Logits + Other | 0.345 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3454 ms** × 1 层 = **0.345 ms** |
| * Elementwise / Norm | 101.800 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **1.3724 ms** × 61 层 = **83.717 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2964 ms** × 61 层 = **18.083 ms** |
| * GEMM | 292.006 | 1.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (fp8)  → 单次 **2.3749 ms** × 61 层 = **144.871 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **1.2246 ms** × 61 层 = **74.699 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (fp8)  → 单次 **1.1875 ms** × 61 层 = **72.436 ms** |
| * MoE Communication | 3514.142 | 13.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=450,000,000,000B/s  → 单次 **57.6089 ms** × 61 层 = **3514.142 ms** |
| * MoE Compute | 1738.452 | 6.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **28.4992 ms** × 61 层 = **1738.452 ms** |
| **总计** | **25230.739** | **100%** | |

> 通信合计:3514.14 ms(13.9%)  — 计算合计:21716.60 ms(86.1%)  — 通信/计算 = 0.16×

## ISL=64000, `b200_sxm` (EMPIRICAL), BS=1, TTFT=10839.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8591.836 | 79.3% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **140.5806 ms** × 61 层 = **8575.419 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.2691 ms** × 61 层 = **16.417 ms** |
| Logits + Other | 0.146 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 1 层 = **0.146 ms** |
| * Elementwise / Norm | 42.842 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.5764 ms** × 61 层 = **35.163 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 61 层 = **7.679 ms** |
| * GEMM | 64.176 | 0.6% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.5220 ms** × 61 层 = **31.839 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.2691 ms** × 61 层 = **16.417 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.2610 ms** × 61 层 = **15.920 ms** |
| * MoE Communication | 1758.291 | 16.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=900,000,000,000B/s  → 单次 **28.8244 ms** × 61 层 = **1758.291 ms** |
| * MoE Compute | 382.073 | 3.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **6.2635 ms** × 61 层 = **382.073 ms** |
| **总计** | **10839.365** | **100%** | |

> 通信合计:1758.29 ms(16.2%)  — 计算合计:9081.07 ms(83.8%)  — 通信/计算 = 0.19×

## ISL=64000, `gb300` (EMPIRICAL), BS=1, TTFT=9796.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7727.728 | 78.9% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **126.5226 ms** × 61 层 = **7717.877 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1615 ms** × 61 层 = **9.850 ms** |
| Logits + Other | 0.146 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 1 层 = **0.146 ms** |
| * Elementwise / Norm | 42.842 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.5764 ms** × 61 层 = **35.163 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 61 层 = **7.679 ms** |
| * GEMM | 38.506 | 0.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.3132 ms** × 61 层 = **19.104 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1615 ms** × 61 层 = **9.850 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.1566 ms** × 61 层 = **9.552 ms** |
| * MoE Communication | 1758.291 | 17.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **28.8244 ms** × 61 层 = **1758.291 ms** |
| * MoE Compute | 229.244 | 2.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **3.7581 ms** × 61 层 = **229.244 ms** |
| **总计** | **9796.756** | **100%** | |

> 通信合计:1758.29 ms(17.9%)  — 计算合计:8038.47 ms(82.1%)  — 通信/计算 = 0.22×

## ISL=64000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=29619.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19583.957 | 66.1% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **319.8245 ms** × 61 层 = **19509.295 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **1.2240 ms** × 61 层 = **74.661 ms** |
| Logits + Other | 0.345 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3454 ms** × 1 层 = **0.345 ms** |
| * Elementwise / Norm | 101.800 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **1.3724 ms** × 61 层 = **83.717 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2964 ms** × 61 层 = **18.083 ms** |
| * GEMM | 291.858 | 1.0% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (fp8)  → 单次 **2.3737 ms** × 61 层 = **144.798 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **1.2240 ms** × 61 层 = **74.661 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (fp8)  → 单次 **1.1869 ms** × 61 层 = **72.399 ms** |
| * MoE Communication | 7903.769 | 26.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=200,000,000,000B/s  → 单次 **129.5700 ms** × 61 层 = **7903.769 ms** |
| * MoE Compute | 1737.574 | 5.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **28.4848 ms** × 61 层 = **1737.574 ms** |
| **总计** | **29619.302** | **100%** | |

> 通信合计:7903.77 ms(26.7%)  — 计算合计:21715.53 ms(73.3%)  — 通信/计算 = 0.36×

## ISL=64000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=148034.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 130868.720 | 88.4% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **2137.2057 ms** × 61 层 = **130369.549 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **8.1831 ms** × 61 层 = **499.172 ms** |
| Logits + Other | 0.283 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2827 ms** × 1 层 = **0.283 ms** |
| * Elementwise / Norm | 83.245 | 0.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **1.1219 ms** × 61 层 = **68.436 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2428 ms** × 61 层 = **14.809 ms** |
| * GEMM | 1951.308 | 1.3% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (fp8)  → 单次 **15.8703 ms** × 61 层 = **968.091 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **8.1831 ms** × 61 层 = **499.172 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (fp8)  → 单次 **7.9352 ms** × 61 层 = **484.045 ms** |
| * MoE Communication | 3514.142 | 2.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=450,000,000,000B/s  → 单次 **57.6089 ms** × 61 层 = **3514.142 ms** |
| * MoE Compute | 11617.088 | 7.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **190.4441 ms** × 61 层 = **11617.088 ms** |
| **总计** | **148034.786** | **100%** | |

> 通信合计:3514.14 ms(2.4%)  — 计算合计:144520.64 ms(97.6%)  — 通信/计算 = 0.02×

## ISL=64000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=121547.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 58692.300 | 48.3% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **958.5044 ms** × 61 层 = **58468.767 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **3.6645 ms** × 61 层 = **223.532 ms** |
| Logits + Other | 1.141 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **1.1408 ms** × 1 层 = **1.141 ms** |
| * Elementwise / Norm | 337.473 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **4.5541 ms** × 61 层 = **277.801 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.9782 ms** × 61 层 = **59.673 ms** |
| * GEMM | 873.808 | 0.7% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (fp8)  → 单次 **7.1068 ms** × 61 层 = **433.517 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **3.6645 ms** × 61 层 = **223.532 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (fp8)  → 单次 **3.5534 ms** × 61 层 = **216.759 ms** |
| * MoE Communication | 56440.501 | 46.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=28,000,000,000B/s  → 单次 **925.2541 ms** × 61 层 = **56440.501 ms** |
| * MoE Compute | 5202.206 | 4.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **85.2821 ms** × 61 层 = **5202.206 ms** |
| **总计** | **121547.429** | **100%** | |

> 通信合计:56440.50 ms(46.4%)  — 计算合计:65106.93 ms(53.6%)  — 通信/计算 = 0.87×

## ISL=64000, `mi308x` (EMPIRICAL), BS=1, TTFT=109654.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 95411.678 | 87.0% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **1558.1598 ms** × 61 层 = **95047.750 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **5.9660 ms** × 61 层 = **363.928 ms** |
| Logits + Other | 0.219 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2194 ms** × 1 层 = **0.219 ms** |
| * Elementwise / Norm | 64.480 | 0.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.8686 ms** × 61 层 = **52.983 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.1885 ms** × 61 层 = **11.497 ms** |
| * GEMM | 1422.628 | 1.3% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (fp8)  → 单次 **11.5705 ms** × 61 层 = **705.800 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **5.9660 ms** × 61 层 = **363.928 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (fp8)  → 单次 **5.7852 ms** × 61 层 = **352.900 ms** |
| * MoE Communication | 4285.686 | 3.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=4.480e+11B/s  → 单次 **70.2571 ms** × 61 层 = **4285.686 ms** |
| * MoE Compute | 8469.601 | 7.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **138.8459 ms** × 61 层 = **8469.601 ms** |
| **总计** | **109654.293** | **100%** | |

> 通信合计:4285.69 ms(3.9%)  — 计算合计:105368.61 ms(96.1%)  — 通信/计算 = 0.04×

## ISL=64000, `rtx4090` (EMPIRICAL), BS=1, TTFT=121547.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 58692.300 | 48.3% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **958.5044 ms** × 61 层 = **58468.767 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **3.6645 ms** × 61 层 = **223.532 ms** |
| Logits + Other | 1.141 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **1.1408 ms** × 1 层 = **1.141 ms** |
| * Elementwise / Norm | 337.473 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **4.5541 ms** × 61 层 = **277.801 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.9782 ms** × 61 层 = **59.673 ms** |
| * GEMM | 873.808 | 0.7% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (fp8)  → 单次 **7.1068 ms** × 61 层 = **433.517 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **3.6645 ms** × 61 层 = **223.532 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (fp8)  → 单次 **3.5534 ms** × 61 层 = **216.759 ms** |
| * MoE Communication | 56440.501 | 46.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=28,000,000,000B/s  → 单次 **925.2541 ms** × 61 层 = **56440.501 ms** |
| * MoE Compute | 5202.206 | 4.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **85.2821 ms** × 61 层 = **5202.206 ms** |
| **总计** | **121547.429** | **100%** | |

> 通信合计:56440.50 ms(46.4%)  — 计算合计:65106.93 ms(53.6%)  — 通信/计算 = 0.87×

## ISL=64000, `h200_sxm` (EMPIRICAL), BS=1, TTFT=25200.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19583.995 | 77.7% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **319.8245 ms** × 61 层 = **19509.295 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **1.2246 ms** × 61 层 = **74.699 ms** |
| Logits + Other | 0.242 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2419 ms** × 1 层 = **0.242 ms** |
| * Elementwise / Norm | 71.159 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.9587 ms** × 61 层 = **58.483 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2078 ms** × 61 层 = **12.676 ms** |
| * GEMM | 292.006 | 1.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (fp8)  → 单次 **2.3749 ms** × 61 层 = **144.871 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **1.2246 ms** × 61 层 = **74.699 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (fp8)  → 单次 **1.1875 ms** × 61 层 = **72.436 ms** |
| * MoE Communication | 3514.142 | 13.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=450,000,000,000B/s  → 单次 **57.6089 ms** × 61 层 = **3514.142 ms** |
| * MoE Compute | 1738.452 | 6.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **28.4992 ms** × 61 层 = **1738.452 ms** |
| **总计** | **25199.994** | **100%** | |

> 通信合计:3514.14 ms(13.9%)  — 计算合计:21685.85 ms(86.1%)  — 通信/计算 = 0.16×

## ISL=64000, `mi355x` (EMPIRICAL), BS=1, TTFT=11696.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7681.647 | 65.7% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **125.6880 ms** × 61 层 = **7666.969 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.2406 ms** × 61 层 = **14.679 ms** |
| Logits + Other | 0.146 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 1 层 = **0.146 ms** |
| * Elementwise / Norm | 42.842 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.5764 ms** × 61 层 = **35.163 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 61 层 = **7.679 ms** |
| * GEMM | 57.380 | 0.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.4667 ms** × 61 层 = **28.468 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.2406 ms** × 61 层 = **14.679 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.2333 ms** × 61 层 = **14.234 ms** |
| * MoE Communication | 3572.475 | 30.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=5.375e+11B/s  → 单次 **58.5652 ms** × 61 层 = **3572.475 ms** |
| * MoE Compute | 341.611 | 2.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **5.6002 ms** × 61 层 = **341.611 ms** |
| **总计** | **11696.102** | **100%** | |

> 通信合计:3572.48 ms(30.5%)  — 计算合计:8123.63 ms(69.5%)  — 通信/计算 = 0.44×

## ISL=64000, `ppu_m530` (EMPIRICAL), BS=1, TTFT=86769.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 78584.175 | 90.6% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **1285.7986 ms** × 61 层 = **78433.712 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **2.4666 ms** × 61 层 = **150.463 ms** |
| Logits + Other | 0.481 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.4809 ms** × 1 层 = **0.481 ms** |
| * Elementwise / Norm | 141.951 | 0.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **1.9145 ms** × 61 层 = **116.782 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.4126 ms** × 61 层 = **25.169 ms** |
| * GEMM | 588.174 | 0.7% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **4.7837 ms** × 61 层 = **291.807 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **2.4666 ms** × 61 层 = **150.463 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **2.3919 ms** × 61 层 = **145.904 ms** |
| * MoE Communication | 3953.104 | 4.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=400,000,000,000B/s  → 单次 **64.8050 ms** × 61 层 = **3953.104 ms** |
| * MoE Compute | 3501.689 | 4.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **57.4047 ms** × 61 层 = **3501.689 ms** |
| **总计** | **86769.574** | **100%** | |

> 通信合计:3953.10 ms(4.6%)  — 计算合计:82816.47 ms(95.4%)  — 通信/计算 = 0.05×

## ISL=64000, `l20` (EMPIRICAL), BS=1, TTFT=153050.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 81040.044 | 52.9% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **1323.4579 ms** × 61 层 = **80730.934 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **5.0674 ms** × 61 层 = **309.111 ms** |
| Logits + Other | 1.330 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **1.3304 ms** × 1 层 = **1.330 ms** |
| * Elementwise / Norm | 393.658 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **5.3126 ms** × 61 层 = **324.070 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **1.1408 ms** × 61 层 = **69.587 ms** |
| * GEMM | 1208.341 | 0.8% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (fp8)  → 单次 **9.8277 ms** × 61 层 = **599.487 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **5.0674 ms** × 61 层 = **309.111 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (fp8)  → 单次 **4.9138 ms** × 61 层 = **299.744 ms** |
| * MoE Communication | 63213.069 | 41.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=25,000,000,000B/s  → 单次 **1036.2798 ms** × 61 层 = **63213.069 ms** |
| * MoE Compute | 7193.846 | 4.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **117.9319 ms** × 61 层 = **7193.846 ms** |
| **总计** | **153050.288** | **100%** | |

> 通信合计:63213.07 ms(41.3%)  — 计算合计:89837.22 ms(58.7%)  — 通信/计算 = 0.70×

## ISL=64000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=61010.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 45491.625 | 74.6% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **744.2505 ms** × 61 层 = **45399.278 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.5139 ms** × 61 层 = **92.347 ms** |
| Logits + Other | 0.720 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.7198 ms** × 1 层 = **0.720 ms** |
| * Elementwise / Norm | 212.744 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **2.8702 ms** × 61 层 = **175.082 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.6174 ms** × 61 层 = **37.661 ms** |
| * GEMM | 360.992 | 0.6% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **2.9360 ms** × 61 层 = **179.097 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.5139 ms** × 61 层 = **92.347 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **1.4680 ms** × 61 层 = **89.548 ms** |
| * MoE Communication | 12795.067 | 21.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=1.500e+11B/s  → 单次 **209.7552 ms** × 61 层 = **12795.067 ms** |
| * MoE Compute | 2149.161 | 3.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=4  → 单次 **35.2322 ms** × 61 层 = **2149.161 ms** |
| **总计** | **61010.309** | **100%** | |

> 通信合计:12795.07 ms(21.0%)  — 计算合计:48215.24 ms(79.0%)  — 通信/计算 = 0.27×

## ISL=64000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=76448.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 41301.854 | 54.0% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **675.8685 ms** × 61 层 = **41227.977 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.2111 ms** × 61 层 = **73.877 ms** |
| Logits + Other | 0.721 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.7211 ms** × 1 层 = **0.721 ms** |
| * Elementwise / Norm | 213.143 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **2.8756 ms** × 61 层 = **175.411 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.6186 ms** × 61 层 = **37.732 ms** |
| * GEMM | 288.794 | 0.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **2.3488 ms** × 61 层 = **143.277 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.2111 ms** × 61 层 = **73.877 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **1.1744 ms** × 61 层 = **71.639 ms** |
| * MoE Communication | 32924.642 | 43.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=48,000,000,000B/s  → 单次 **539.7482 ms** × 61 层 = **32924.642 ms** |
| * MoE Compute | 1719.329 | 2.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **28.1857 ms** × 61 层 = **1719.329 ms** |
| **总计** | **76448.483** | **100%** | |

> 通信合计:32924.64 ms(43.1%)  — 计算合计:43523.84 ms(56.9%)  — 通信/计算 = 0.76×

## ISL=64000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=107389.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 70553.156 | 65.7% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **1154.4031 ms** × 61 层 = **70418.588 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **2.2060 ms** × 61 层 = **134.567 ms** |
| Logits + Other | 0.856 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.8563 ms** × 1 层 = **0.856 ms** |
| * Elementwise / Norm | 253.196 | 0.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **3.4163 ms** × 61 层 = **208.396 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.7344 ms** × 61 层 = **44.800 ms** |
| * GEMM | 526.036 | 0.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **4.2783 ms** × 61 层 = **260.979 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **2.2060 ms** × 61 层 = **134.567 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **2.1392 ms** × 61 层 = **130.489 ms** |
| * MoE Communication | 32924.642 | 30.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=48,000,000,000B/s  → 单次 **539.7482 ms** × 61 层 = **32924.642 ms** |
| * MoE Compute | 3131.747 | 2.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **51.3401 ms** × 61 层 = **3131.747 ms** |
| **总计** | **107389.633** | **100%** | |

> 通信合计:32924.64 ms(30.7%)  — 计算合计:74464.99 ms(69.3%)  — 通信/计算 = 0.44×

## ISL=64000, `rtx5090` (EMPIRICAL), BS=1, TTFT=81645.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 46137.441 | 56.5% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **754.9080 ms** × 61 层 = **46049.387 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.4435 ms** × 61 层 = **88.054 ms** |
| Logits + Other | 0.640 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.6402 ms** × 1 层 = **0.640 ms** |
| * Elementwise / Norm | 189.146 | 0.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **2.5516 ms** × 61 层 = **155.649 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.5491 ms** × 61 层 = **33.497 ms** |
| * GEMM | 344.212 | 0.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **2.7995 ms** × 61 层 = **170.772 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.4435 ms** × 61 层 = **88.054 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **1.3998 ms** × 61 层 = **85.386 ms** |
| * MoE Communication | 32924.642 | 40.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=48,000,000,000B/s  → 单次 **539.7482 ms** × 61 层 = **32924.642 ms** |
| * MoE Compute | 2049.260 | 2.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **33.5944 ms** × 61 层 = **2049.260 ms** |
| **总计** | **81645.341** | **100%** | |

> 通信合计:32924.64 ms(40.3%)  — 计算合计:48720.70 ms(59.7%)  — 通信/计算 = 0.68×

## ISL=64000, `ppu_m890l` (EMPIRICAL), BS=1, TTFT=55174.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 50474.235 | 91.5% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **825.8654 ms** × 61 层 = **50377.789 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.5811 ms** × 61 层 = **96.446 ms** |
| Logits + Other | 0.340 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3403 ms** × 1 层 = **0.340 ms** |
| * Elementwise / Norm | 100.308 | 0.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **1.3523 ms** × 61 层 = **82.489 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2921 ms** × 61 层 = **17.820 ms** |
| * GEMM | 377.015 | 0.7% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **3.0663 ms** × 61 层 = **187.046 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.5811 ms** × 61 层 = **96.446 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **1.5332 ms** × 61 层 = **93.523 ms** |
| * MoE Communication | 1977.772 | 3.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=800,000,000,000B/s  → 单次 **32.4225 ms** × 61 层 = **1977.772 ms** |
| * MoE Compute | 2244.555 | 4.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **36.7960 ms** × 61 层 = **2244.555 ms** |
| **总计** | **55174.226** | **100%** | |

> 通信合计:1977.77 ms(3.6%)  — 计算合计:53196.45 ms(96.4%)  — 通信/计算 = 0.04×

## ISL=64000, `ppu_m890p` (EMPIRICAL), BS=1, TTFT=51080.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 46582.246 | 91.2% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **762.1842 ms** × 61 层 = **46493.237 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.4592 ms** × 61 层 = **89.009 ms** |
| Logits + Other | 0.340 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3403 ms** × 1 层 = **0.340 ms** |
| * Elementwise / Norm | 100.308 | 0.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **1.3523 ms** × 61 层 = **82.489 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2921 ms** × 61 层 = **17.820 ms** |
| * GEMM | 347.944 | 0.7% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **2.8299 ms** × 61 层 = **172.623 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.4592 ms** × 61 层 = **89.009 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **1.4149 ms** × 61 层 = **86.312 ms** |
| * MoE Communication | 1977.772 | 3.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra on bw=800,000,000,000B/s  → 单次 **32.4225 ms** × 61 层 = **1977.772 ms** |
| * MoE Compute | 2071.481 | 4.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **33.9587 ms** × 61 层 = **2071.481 ms** |
| **总计** | **51080.091** | **100%** | |

> 通信合计:1977.77 ms(3.9%)  — 计算合计:49102.32 ms(96.1%)  — 通信/计算 = 0.04×

## 通信 vs 计算汇总


**`h20_96gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 110.96 | 6.7% | 1544.68 | 93.3% | 0.07× |
| 32000 | 879.15 | 3.1% | 27483.82 | 96.9% | 0.03× |
| 64000 | 1757.07 | 1.9% | 89542.31 | 98.1% | 0.02× |

**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2141.16 | 42.9% | 2849.30 | 57.1% | 0.75× |
| 32000 | 879.15 | 21.8% | 3158.91 | 78.2% | 0.28× |
| 64000 | 879.15 | 13.9% | 5433.15 | 86.1% | 0.16× |

**`ascend_950pr` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2399.84 | 48.1% | 2593.81 | 51.9% | 0.93× |
| 32000 | 3199.38 | 26.8% | 8725.96 | 73.2% | 0.37× |
| 64000 | 6397.53 | 17.8% | 29492.04 | 82.2% | 0.22× |

**`ppu_m890p` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 618.51 | 12.6% | 4289.82 | 87.4% | 0.14× |
| 32000 | 495.05 | 5.3% | 8826.33 | 94.7% | 0.06× |
| 64000 | 988.89 | 3.2% | 29982.91 | 96.8% | 0.03× |

**`h800_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 248.14 | 51.3% | 235.57 | 48.7% | 1.05× |
| 32000 | 1976.55 | 32.3% | 4148.15 | 67.7% | 0.48× |
| 64000 | 3951.88 | 22.7% | 13470.27 | 77.3% | 0.29× |

**`rtx4090_48gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1764.91 | 71.4% | 707.33 | 28.6% | 2.50× |
| 32000 | 14110.74 | 53.1% | 12442.64 | 46.9% | 1.13× |
| 64000 | 28220.25 | 41.1% | 40391.49 | 58.9% | 0.70× |

**`l20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1976.55 | 67.0% | 973.69 | 33.0% | 2.03× |
| 32000 | 15803.88 | 47.9% | 17156.52 | 52.1% | 0.92× |
| 64000 | 31606.53 | 36.2% | 55723.29 | 63.8% | 0.57× |

**`rtx_pro_6000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3087.68 | 73.1% | 1138.53 | 26.9% | 2.71× |
| 32000 | 8231.77 | 51.3% | 7819.66 | 48.7% | 1.05× |
| 64000 | 16462.32 | 38.3% | 26573.18 | 61.7% | 0.62× |

**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 330.44 | 6.7% | 4634.03 | 93.3% | 0.07× |
| 32000 | 879.15 | 3.1% | 27483.82 | 96.9% | 0.03× |
| 64000 | 1757.07 | 1.9% | 89542.31 | 98.1% | 0.02× |

**`mi308x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 402.77 | 10.7% | 3379.06 | 89.3% | 0.12× |
| 32000 | 1072.03 | 5.1% | 20038.95 | 94.9% | 0.05× |
| 64000 | 2142.84 | 3.2% | 65285.04 | 96.8% | 0.03× |

**`mi355x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3013.44 | 60.8% | 1945.25 | 39.2% | 1.55× |
| 32000 | 1786.24 | 37.9% | 2931.89 | 62.1% | 0.61× |
| 64000 | 1786.24 | 26.5% | 4965.21 | 73.5% | 0.36× |

**`ppu_m530` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 618.51 | 14.6% | 3613.82 | 85.4% | 0.17× |
| 32000 | 988.89 | 6.2% | 14882.56 | 93.8% | 0.07× |
| 64000 | 1976.55 | 3.8% | 50566.14 | 96.2% | 0.04× |

**`rtx4090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1764.91 | 71.4% | 707.33 | 28.6% | 2.50× |
| 32000 | 14110.74 | 53.1% | 12442.64 | 46.9% | 1.13× |
| 64000 | 28220.25 | 41.1% | 40391.49 | 58.9% | 0.70× |

**`rtx_pro_5000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2058.86 | 61.1% | 1308.96 | 38.9% | 1.57× |
| 32000 | 8231.77 | 38.0% | 13406.31 | 62.0% | 0.61× |
| 64000 | 16462.32 | 26.6% | 45487.98 | 73.4% | 0.36× |

**`rtx5090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1030.04 | 70.6% | 429.24 | 29.4% | 2.40× |
| 32000 | 8231.77 | 48.4% | 8776.93 | 51.6% | 0.94× |
| 64000 | 16462.32 | 35.6% | 29766.39 | 64.4% | 0.55× |

**`h100_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 110.96 | 32.0% | 235.62 | 68.0% | 0.47× |
| 32000 | 879.15 | 17.5% | 4148.58 | 82.5% | 0.21× |
| 64000 | 1757.07 | 11.5% | 13471.12 | 88.5% | 0.13× |

**`ppu_m890l` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 556.78 | 11.8% | 4179.64 | 88.2% | 0.13× |
| 32000 | 495.05 | 4.9% | 9560.43 | 95.1% | 0.05× |
| 64000 | 988.89 | 3.0% | 32481.31 | 97.0% | 0.03× |

**`b200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1811.94 | 40.6% | 2650.87 | 59.4% | 0.68× |
| 32000 | 879.15 | 21.2% | 3275.24 | 78.8% | 0.27× |
| 64000 | 879.15 | 13.7% | 5549.48 | 86.3% | 0.16× |

**`gb200` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2141.16 | 43.1% | 2827.87 | 56.9% | 0.76× |
| 32000 | 879.15 | 23.0% | 2951.12 | 77.0% | 0.30× |
| 64000 | 879.15 | 15.0% | 4997.94 | 85.0% | 0.18× |

**`h200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1427.85 | 31.9% | 3043.09 | 68.1% | 0.47× |
| 32000 | 879.15 | 17.5% | 4136.28 | 82.5% | 0.21× |
| 64000 | 1757.07 | 11.6% | 13446.53 | 88.4% | 0.13× |

**`gb300` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2250.90 | 45.6% | 2688.35 | 54.4% | 0.84× |
| 32000 | 879.15 | 23.6% | 2840.08 | 76.4% | 0.31× |
| 64000 | 879.15 | 15.2% | 4886.90 | 84.8% | 0.18× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 221.92 | 8.9% | 2280.02 | 91.1% | 0.10× |
| 32000 | 1758.29 | 3.9% | 43448.28 | 96.1% | 0.04× |
| 64000 | 3514.14 | 2.4% | 144520.64 | 97.6% | 0.02× |

**`h20_96gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 221.92 | 8.9% | 2280.02 | 91.1% | 0.10× |
| 32000 | 1758.29 | 3.9% | 43448.28 | 96.1% | 0.04× |
| 64000 | 3514.14 | 2.4% | 144520.64 | 97.6% | 0.02× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2306.99 | 47.1% | 2590.84 | 52.9% | 0.89× |
| 32000 | 880.37 | 25.0% | 2645.52 | 75.0% | 0.33× |
| 64000 | 1758.29 | 16.2% | 9081.07 | 83.8% | 0.19× |

**`h200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1758.29 | 38.9% | 2758.79 | 61.1% | 0.64× |
| 32000 | 1758.29 | 21.2% | 6531.47 | 78.8% | 0.27× |
| 64000 | 3514.14 | 13.9% | 21685.85 | 86.1% | 0.16× |

**`gb300` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2526.48 | 51.7% | 2360.43 | 48.3% | 1.07× |
| 32000 | 880.37 | 27.6% | 2313.73 | 72.4% | 0.38× |
| 64000 | 1758.29 | 17.9% | 8038.47 | 82.1% | 0.22× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2416.73 | 49.7% | 2448.67 | 50.3% | 0.99× |
| 32000 | 880.37 | 27.0% | 2383.13 | 73.0% | 0.37× |
| 64000 | 1758.29 | 17.7% | 8177.27 | 82.3% | 0.22× |

**`ascend_950pr` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2401.06 | 54.7% | 1985.90 | 45.3% | 1.21× |
| 32000 | 6398.75 | 31.3% | 14074.37 | 68.7% | 0.45× |
| 64000 | 12795.07 | 21.0% | 48215.24 | 79.0% | 0.27× |

**`h800_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 496.27 | 58.8% | 347.03 | 41.2% | 1.43× |
| 32000 | 3953.10 | 37.7% | 6546.31 | 62.3% | 0.60× |
| 64000 | 7903.77 | 26.7% | 21715.53 | 73.3% | 0.36× |

**`mi355x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3126.22 | 66.9% | 1548.36 | 33.1% | 2.02× |
| 32000 | 1787.46 | 43.0% | 2367.57 | 57.0% | 0.75× |
| 64000 | 3572.48 | 30.5% | 8123.63 | 69.5% | 0.44× |

**`rtx5090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2060.08 | 75.7% | 660.13 | 24.3% | 3.12× |
| 32000 | 16463.54 | 53.7% | 14183.42 | 46.3% | 1.16× |
| 64000 | 32924.64 | 40.3% | 48720.70 | 59.7% | 0.68× |

**`ppu_m890p` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 743.19 | 15.8% | 3964.10 | 84.2% | 0.19× |
| 32000 | 990.11 | 6.5% | 14276.14 | 93.5% | 0.07× |
| 64000 | 1977.77 | 3.9% | 49102.32 | 96.1% | 0.04× |

**`h100_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 221.92 | 39.0% | 347.09 | 61.0% | 0.64× |
| 32000 | 1758.29 | 21.2% | 6546.85 | 78.8% | 0.27× |
| 64000 | 3514.14 | 13.9% | 21716.60 | 86.1% | 0.16× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2416.73 | 49.0% | 2514.25 | 51.0% | 0.96× |
| 32000 | 880.37 | 25.5% | 2572.81 | 74.5% | 0.34× |
| 64000 | 1758.29 | 16.4% | 8935.66 | 83.6% | 0.20× |

**`rtx4090_48gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3529.82 | 77.2% | 1040.97 | 22.8% | 3.39× |
| 32000 | 28221.47 | 59.0% | 19631.80 | 41.0% | 1.44× |
| 64000 | 56440.50 | 46.4% | 65106.93 | 53.6% | 0.87× |

**`rtx_pro_5000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2060.08 | 67.2% | 1006.88 | 32.8% | 2.05× |
| 32000 | 16463.54 | 43.2% | 21669.87 | 56.8% | 0.76× |
| 64000 | 32924.64 | 30.7% | 74464.99 | 69.3% | 0.44× |

**`ppu_m890l` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 619.73 | 14.8% | 3576.83 | 85.2% | 0.17× |
| 32000 | 990.11 | 6.0% | 15464.71 | 94.0% | 0.06× |
| 64000 | 1977.77 | 3.6% | 53196.45 | 96.4% | 0.04× |

**`l20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3953.10 | 73.4% | 1433.48 | 26.6% | 2.76× |
| 32000 | 31607.75 | 53.9% | 27076.92 | 46.1% | 1.17× |
| 64000 | 63213.07 | 41.3% | 89837.22 | 58.7% | 0.70× |

**`mi308x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 537.85 | 13.9% | 3324.86 | 86.1% | 0.16× |
| 32000 | 2144.06 | 6.3% | 31678.53 | 93.7% | 0.07× |
| 64000 | 4285.69 | 3.9% | 105368.61 | 96.1% | 0.04× |

**`rtx4090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3529.82 | 77.2% | 1040.97 | 22.8% | 3.39× |
| 32000 | 28221.47 | 59.0% | 19631.80 | 41.0% | 1.44× |
| 64000 | 56440.50 | 46.4% | 65106.93 | 53.6% | 0.87× |

**`ppu_m530` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 743.19 | 18.2% | 3340.29 | 81.8% | 0.22× |
| 32000 | 1977.77 | 7.6% | 24074.24 | 92.4% | 0.08× |
| 64000 | 3953.10 | 4.6% | 82816.47 | 95.4% | 0.05× |

**`rtx_pro_6000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2060.08 | 77.9% | 585.06 | 22.1% | 3.52× |
| 32000 | 16463.54 | 56.5% | 12650.55 | 43.5% | 1.30× |
| 64000 | 32924.64 | 43.1% | 43523.84 | 56.9% | 0.76× |

# 系统对比总览

## 硬件规格对比

| 指标 | h20_96gb | b300_sxm | ascend_950pr | ppu_m890p | h800_sxm | rtx4090_48gb | l20 | rtx_pro_6000 | h20 | mi308x | mi355x | ppu_m530 | rtx4090 | rtx_pro_5000 | rtx5090 | h100_sxm | ppu_m890l | b200_sxm | gb200 | h200_sxm | gb300 | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 96 GiB | 288 GiB | 128 GiB | 144 GiB | 80 GiB | 48 GiB | 48 GiB | 96 GiB | 141 GiB | 192 GiB | 288 GiB | 64 GiB | 24 GiB | 72 GiB | 32 GiB | 80 GiB | 96 GiB | 180 GiB | 185 GiB | 141 GiB | 278 GiB | b300_sxm=3.00×, ascend_950pr=1.33×, ppu_m890p=1.50×, h800_sxm=0.83×, rtx4090_48gb=0.50×, l20=0.50×, rtx_pro_6000=1.00×, h20=1.47×, mi308x=2.00×, mi355x=3.00×, ppu_m530=0.67×, rtx4090=0.25×, rtx_pro_5000=0.75×, rtx5090=0.33×, h100_sxm=0.83×, ppu_m890l=1.00×, b200_sxm=1.88×, gb200=1.93×, h200_sxm=1.47×, gb300=2.89× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 1.6 TB/s | 3.4 TB/s | 3.4 TB/s | 1.0 TB/s | 0.9 TB/s | 1.6 TB/s | 4.1 TB/s | 5.3 TB/s | 8.0 TB/s | 2.4 TB/s | 1.0 TB/s | 1.3 TB/s | 1.8 TB/s | 3.4 TB/s | 3.4 TB/s | 8.0 TB/s | 8.0 TB/s | 4.8 TB/s | 8.0 TB/s | b300_sxm=1.95×, ascend_950pr=0.39×, ppu_m890p=0.83×, h800_sxm=0.82×, rtx4090_48gb=0.25×, l20=0.21×, rtx_pro_6000=0.39×, h20=1.00×, mi308x=1.29×, mi355x=1.95×, ppu_m530=0.59×, rtx4090=0.25×, rtx_pro_5000=0.33×, rtx5090=0.44×, h100_sxm=0.82×, ppu_m890l=0.83×, b200_sxm=1.95×, gb200=1.95×, h200_sxm=1.17×, gb300=1.95× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 425 TFLOPS | 415 TFLOPS | 989 TFLOPS | 330 TFLOPS | 239 TFLOPS | 468 TFLOPS | 148 TFLOPS | 203 TFLOPS | 2517 TFLOPS | 246 TFLOPS | 330 TFLOPS | 274 TFLOPS | 419 TFLOPS | 989 TFLOPS | 383 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 2500 TFLOPS | b300_sxm=15.20×, ascend_950pr=2.87×, ppu_m890p=2.80×, h800_sxm=6.68×, rtx4090_48gb=2.23×, l20=1.61×, rtx_pro_6000=3.16×, h20=1.00×, mi308x=1.37×, mi355x=17.00×, ppu_m530=1.66×, rtx4090=2.23×, rtx_pro_5000=1.85×, rtx5090=2.83×, h100_sxm=6.68×, ppu_m890l=2.59×, b200_sxm=15.20×, gb200=16.89×, h200_sxm=6.68×, gb300=16.89× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 800 TFLOPS | 830 TFLOPS | 1979 TFLOPS | 661 TFLOPS | 478 TFLOPS | 1000 TFLOPS | 296 TFLOPS | 406 TFLOPS | 5033 TFLOPS | 491 TFLOPS | 661 TFLOPS | 549 TFLOPS | 838 TFLOPS | 1978 TFLOPS | 766 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | b300_sxm=15.20×, ascend_950pr=2.70×, ppu_m890p=2.80×, h800_sxm=6.69×, rtx4090_48gb=2.23×, l20=1.61×, rtx_pro_6000=3.38×, h20=1.00×, mi308x=1.37×, mi355x=17.00×, ppu_m530=1.66×, rtx4090=2.23×, rtx_pro_5000=1.85×, rtx5090=2.83×, h100_sxm=6.68×, ppu_m890l=2.59×, b200_sxm=15.20×, gb200=16.89×, h200_sxm=6.68×, gb300=16.89× |
| FP4 TFLOPS | — | 13125 TFLOPS | 1600 TFLOPS | 1660 TFLOPS | — | — | — | 2000 TFLOPS | — | — | 10066 TFLOPS | 982 TFLOPS | — | 1098 TFLOPS | 1678 TFLOPS | — | 1532 TFLOPS | 9000 TFLOPS | 10000 TFLOPS | — | 15000 TFLOPS | b300_sxm=—, ascend_950pr=—, ppu_m890p=—, h800_sxm=—, rtx4090_48gb=—, l20=—, rtx_pro_6000=—, h20=—, mi308x=—, mi355x=—, ppu_m530=—, rtx4090=—, rtx_pro_5000=—, rtx5090=—, h100_sxm=—, ppu_m890l=—, b200_sxm=—, gb200=—, h200_sxm=—, gb300=— |
| TDP | 500 W | 1400 W | 600 W | 1000 W | 700 W | 450 W | 275 W | 600 W | 400 W | 650 W | 750 W | 450 W | 450 W | 250 W | 575 W | 700 W | 850 W | 1000 W | 1200 W | 700 W | 1400 W | b300_sxm=2.80×, ascend_950pr=1.20×, ppu_m890p=2.00×, h800_sxm=1.40×, rtx4090_48gb=0.90×, l20=0.55×, rtx_pro_6000=1.20×, h20=0.80×, mi308x=1.30×, mi355x=1.50×, ppu_m530=0.90×, rtx4090=0.90×, rtx_pro_5000=0.50×, rtx5090=1.15×, h100_sxm=1.40×, ppu_m890l=1.70×, b200_sxm=2.00×, gb200=2.40×, h200_sxm=1.40×, gb300=2.80× |
| SM 架构版本 | 90 | 103 | 0 | 0 | 90 | 89 | 89 | 100 | 90 | 0 | 0 | 0 | 89 | 100 | 100 | 90 | 0 | 100 | 100 | 90 | 103 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 64 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 8 | 64 | 8 | 4 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 150 GB/s | 800 GB/s | 200 GB/s | 28 GB/s | 25 GB/s | 48 GB/s | 450 GB/s | 448 GB/s | 538 GB/s | 400 GB/s | 28 GB/s | 48 GB/s | 48 GB/s | 450 GB/s | 800 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | b300_sxm=2.00×, ascend_950pr=0.33×, ppu_m890p=1.78×, h800_sxm=0.44×, rtx4090_48gb=0.06×, l20=0.06×, rtx_pro_6000=0.11×, h20=1.00×, mi308x=1.00×, mi355x=1.19×, ppu_m530=0.89×, rtx4090=0.06×, rtx_pro_5000=0.11×, rtx5090=0.11×, h100_sxm=1.00×, ppu_m890l=1.78×, b200_sxm=2.00×, gb200=2.00×, h200_sxm=1.00×, gb300=2.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 900 GB/s | b300_sxm=2.00×, ascend_950pr=1.00×, ppu_m890p=16.00×, h800_sxm=1.00×, rtx4090_48gb=1.00×, l20=1.00×, rtx_pro_6000=1.00×, h20=1.00×, mi308x=1.00×, mi355x=1.00×, ppu_m530=8.00×, rtx4090=1.00×, rtx_pro_5000=1.00×, rtx5090=1.00×, h100_sxm=1.00×, ppu_m890l=16.00×, b200_sxm=2.00×, gb200=18.00×, h200_sxm=1.00×, gb300=18.00× |
| 互联拓扑 | nvswitch | nvswitch | fullmesh | icn_switch | nvswitch | pcie | pcie | pcie | nvswitch | fullmesh | fullmesh | icn_switch | pcie | pcie | pcie | nvswitch | icn_switch | nvswitch | nvswitch | nvswitch | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | b300_sxm=2.00×, ascend_950pr=1.00×, ppu_m890p=2.00×, h800_sxm=1.00×, rtx4090_48gb=0.50×, l20=0.50×, rtx_pro_6000=1.00×, h20=1.00×, mi308x=1.00×, mi355x=1.00×, ppu_m530=2.00×, rtx4090=0.50×, rtx_pro_5000=1.00×, rtx5090=1.00×, h100_sxm=1.00×, ppu_m890l=2.00×, b200_sxm=2.00×, gb200=1.00×, h200_sxm=1.00×, gb300=1.00× |

## 端到端对比

| 指标 | h20_96gb | b300_sxm | ascend_950pr | ppu_m890p | h800_sxm | rtx4090_48gb | l20 | rtx_pro_6000 | h20 | mi308x | mi355x | ppu_m530 | rtx4090 | rtx_pro_5000 | rtx5090 | h100_sxm | ppu_m890l | b200_sxm | gb200 | h200_sxm | gb300 | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **39** | **6** | **10** | **1** | **1** | **1** | **3** | **3** | **3** | **27** | **5** | **1** | **2** | **1** | **1** | **9** | **33** | **39** | **13** | **41** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 312 | 24 | 640 | 8 | 8 | 8 | 24 | 24 | 24 | 216 | 320 | 8 | 16 | 8 | 8 | 576 | 264 | 2496 | 104 | 2624 | — |
| TTFT | 1655.636 ms | 4990.462 ms | 4993.644 ms | 4908.328 ms | 483.705 ms | 2472.243 ms | 2950.244 ms | 4226.210 ms | 4964.469 ms | 3781.832 ms | 4958.684 ms | 4232.332 ms | 2472.243 ms | 3367.816 ms | 1459.282 ms | 346.582 ms | 4736.423 ms | 4462.812 ms | 4969.037 ms | 4470.941 ms | 4939.257 ms | b300_sxm=3.01×, ascend_950pr=3.02×, ppu_m890p=2.96×, h800_sxm=0.29×, rtx4090_48gb=1.49×, l20=1.78×, rtx_pro_6000=2.55×, h20=3.00×, mi308x=2.28×, mi355x=3.00×, ppu_m530=2.56×, rtx4090=1.49×, rtx_pro_5000=2.03×, rtx5090=0.88×, h100_sxm=0.21×, ppu_m890l=2.86×, b200_sxm=2.70×, gb200=3.00×, h200_sxm=2.70×, gb300=2.98×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | b300_sxm=—, ascend_950pr=—, ppu_m890p=—, h800_sxm=—, rtx4090_48gb=—, l20=—, rtx_pro_6000=—, h20=—, mi308x=—, mi355x=—, ppu_m530=—, rtx4090=—, rtx_pro_5000=—, rtx5090=—, h100_sxm=—, ppu_m890l=—, b200_sxm=—, gb200=—, h200_sxm=—, gb300=—  (越低越好) |
| tokens/s/gpu | 0.604 | 7.815 | 1.202 | 2.037 | 2.067 | 0.404 | 0.339 | 0.710 | 0.604 | 0.793 | 5.445 | 1.181 | 0.404 | 0.594 | 0.685 | 2.885 | 1.900 | 7.394 | 7.849 | 2.908 | 8.301 | b300_sxm=12.94×, ascend_950pr=1.99×, ppu_m890p=3.37×, h800_sxm=3.42×, rtx4090_48gb=0.67×, l20=0.56×, rtx_pro_6000=1.18×, h20=1.00×, mi308x=1.31×, mi355x=9.01×, ppu_m530=1.96×, rtx4090=0.67×, rtx_pro_5000=0.98×, rtx5090=1.13×, h100_sxm=4.78×, ppu_m890l=3.15×, b200_sxm=12.24×, gb200=13.00×, h200_sxm=4.81×, gb300=13.74×  (越高越好) |
| Σ sol_math(SDK 口径) | 1651.478 ms | 4907.356 ms | 4929.716 ms | 4858.188 ms | 478.616 ms | 2455.331 ms | 2930.513 ms | 4194.185 ms | 4951.995 ms | 3772.182 ms | 4901.149 ms | 4196.816 ms | 2455.331 ms | 3342.447 ms | 1449.811 ms | 341.493 ms | 4691.297 ms | 4392.491 ms | 4885.930 ms | 4424.771 ms | 4851.888 ms | b300_sxm=2.97×, ascend_950pr=2.99×, ppu_m890p=2.94×, h800_sxm=0.29×, rtx4090_48gb=1.49×, l20=1.77×, rtx_pro_6000=2.54×, h20=3.00×, mi308x=2.28×, mi355x=2.97×, ppu_m530=2.54×, rtx4090=1.49×, rtx_pro_5000=2.02×, rtx5090=0.88×, h100_sxm=0.21×, ppu_m890l=2.84×, b200_sxm=2.66×, gb200=2.96×, h200_sxm=2.68×, gb300=2.94×  (越低越好) |
| Σ sol_mem(SDK 口径) | 80.474 ms | 968.411 ms | 813.171 ms | 587.537 ms | 98.490 ms | 327.324 ms | 381.878 ms | 414.716 ms | 187.041 ms | 144.692 ms | 673.204 ms | 422.334 ms | 327.324 ms | 346.352 ms | 149.273 ms | 98.490 ms | 529.654 ms | 820.808 ms | 963.123 ms | 614.895 ms | 1012.324 ms | b300_sxm=12.03×, ascend_950pr=10.10×, ppu_m890p=7.30×, h800_sxm=1.22×, rtx4090_48gb=4.07×, l20=4.75×, rtx_pro_6000=5.15×, h20=2.32×, mi308x=1.80×, mi355x=8.37×, ppu_m530=5.25×, rtx4090=4.07×, rtx_pro_5000=4.30×, rtx5090=1.85×, h100_sxm=1.22×, ppu_m890l=6.58×, b200_sxm=10.20×, gb200=11.97×, h200_sxm=7.64×, gb300=12.58×  (越低越好) |
| MFU | 99.75 % | 98.33 % | 98.72 % | 98.98 % | 98.95 % | 99.32 % | 99.33 % | 99.24 % | 99.75 % | 99.74 % | 98.84 % | 99.16 % | 99.32 % | 99.25 % | 99.35 % | 98.53 % | 99.05 % | 98.42 % | 98.33 % | 98.97 % | 98.23 % | b300_sxm=0.99×, ascend_950pr=0.99×, ppu_m890p=0.99×, h800_sxm=0.99×, rtx4090_48gb=1.00×, l20=1.00×, rtx_pro_6000=0.99×, h20=1.00×, mi308x=1.00×, mi355x=0.99×, ppu_m530=0.99×, rtx4090=1.00×, rtx_pro_5000=0.99×, rtx5090=1.00×, h100_sxm=0.99×, ppu_m890l=0.99×, b200_sxm=0.99×, gb200=0.99×, h200_sxm=0.99×, gb300=0.98×  (越高越好) |
| MBU | 4.86 % | 19.41 % | 16.28 % | 11.97 % | 20.36 % | 13.24 % | 12.94 % | 9.81 % | 3.77 % | 3.83 % | 13.58 % | 9.98 % | 13.24 % | 10.28 % | 10.23 % | 28.42 % | 11.18 % | 18.39 % | 19.38 % | 13.75 % | 20.50 % | b300_sxm=3.99×, ascend_950pr=3.35×, ppu_m890p=2.46×, h800_sxm=4.19×, rtx4090_48gb=2.72×, l20=2.66×, rtx_pro_6000=2.02×, h20=0.78×, mi308x=0.79×, mi355x=2.79×, ppu_m530=2.05×, rtx4090=2.72×, rtx_pro_5000=2.12×, rtx5090=2.10×, h100_sxm=5.85×, ppu_m890l=2.30×, b200_sxm=3.78×, gb200=3.99×, h200_sxm=2.83×, gb300=4.22×  (越高越好) |
| 显存合计 / 容量 | 94.0 / 96 GiB (✅) | 202.2 / 288 GiB (✅) | 121.3 / 128 GiB (✅) | 52.1 / 144 GiB (✅) | 94.0 / 80 GiB (❌ OOM) | 94.0 / 48 GiB (❌ OOM) | 94.0 / 48 GiB (❌ OOM) | 64.8 / 96 GiB (✅) | 101.7 / 141 GiB (✅) | 101.7 / 192 GiB (✅) | 156.4 / 288 GiB (✅) | 33.0 / 64 GiB (✅) | 94.0 / 24 GiB (❌ OOM) | 61.0 / 72 GiB (✅) | 57.2 / 32 GiB (❌ OOM) | 94.0 / 80 GiB (❌ OOM) | 48.3 / 96 GiB (✅) | 179.3 / 180 GiB (✅) | 162.8 / 185 GiB (✅) | 139.8 / 141 GiB (✅) | 170.4 / 278 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20_96gb | b300_sxm | ascend_950pr | ppu_m890p | h800_sxm | rtx4090_48gb | l20 | rtx_pro_6000 | h20 | mi308x | mi355x | ppu_m530 | rtx4090 | rtx_pro_5000 | rtx5090 | h100_sxm | ppu_m890l | b200_sxm | gb200 | h200_sxm | gb300 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | max_bs=1  TPOT=1655.64ms  tok/s/gpu=19328.0 | max_bs=39  TPOT=4990.46ms  tok/s/gpu=250076.0 | max_bs=6  TPOT=4993.64ms  tok/s/gpu=19224.0 | max_bs=10  TPOT=4908.33ms  tok/s/gpu=521564.0 | — | — | — | max_bs=3  TPOT=4226.21ms  tok/s/gpu=22716.0 | max_bs=3  TPOT=4964.47ms  tok/s/gpu=19336.0 | max_bs=3  TPOT=3781.83ms  tok/s/gpu=25384.0 | max_bs=27  TPOT=4958.68ms  tok/s/gpu=174240.0 | max_bs=5  TPOT=4232.33ms  tok/s/gpu=302432.0 | — | max_bs=2  TPOT=3367.82ms  tok/s/gpu=19004.0 | — | — | max_bs=9  TPOT=4736.42ms  tok/s/gpu=486444.0 | — | max_bs=33  TPOT=4462.81ms  tok/s/gpu=236624.0 | max_bs=39  TPOT=4969.04ms  tok/s/gpu=2009244.0 | max_bs=13  TPOT=4470.94ms  tok/s/gpu=93044.0 | max_bs=41  TPOT=4939.26ms  tok/s/gpu=2125016.0 |

## 大类耗时对比

| 算子大类 | h20_96gb | b300_sxm | ascend_950pr | ppu_m890p | h800_sxm | rtx4090_48gb | l20 | rtx_pro_6000 | h20 | mi308x | mi355x | ppu_m530 | rtx4090 | rtx_pro_5000 | rtx5090 | h100_sxm | ppu_m890l | b200_sxm | gb200 | h200_sxm | gb300 | 差值(vs h20_96gb) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 110.961 ms | 2141.163 ms | 2399.838 ms | 618.511 ms | 248.137 ms | 1764.909 ms | 1976.552 ms | 3087.676 ms | 330.442 ms | 402.774 ms | 3013.437 ms | 618.511 ms | 1764.909 ms | 2058.858 ms | 1030.039 ms | 110.961 ms | 556.782 ms | 1811.941 ms | 2141.163 ms | 1427.849 ms | 2250.904 ms | +2030.202 ms | 19.30× |
| Attention | 837.139 ms | 2147.541 ms | 1749.128 ms | 2985.460 ms | 125.275 ms | 375.444 ms | 518.396 ms | 794.209 ms | 2511.417 ms | 1830.984 ms | 1329.257 ms | 2518.223 ms | 375.444 ms | 904.355 ms | 295.696 ms | 125.275 ms | 2911.408 ms | 1817.150 ms | 1932.787 ms | 1628.570 ms | 2031.904 ms | +1310.402 ms | 2.57× |
| MoE 计算 | 580.854 ms | 510.886 ms | 644.748 ms | 1035.740 ms | 86.879 ms | 260.110 ms | 359.692 ms | 257.899 ms | 1742.563 ms | 1270.440 ms | 461.175 ms | 875.422 ms | 260.110 ms | 313.175 ms | 102.463 ms | 86.923 ms | 1010.050 ms | 630.421 ms | 670.538 ms | 1129.994 ms | 469.950 ms | -69.968 ms | 0.88× |
| GEMM | 122.524 ms | 107.765 ms | 136.002 ms | 218.476 ms | 18.326 ms | 54.867 ms | 75.873 ms | 54.401 ms | 367.572 ms | 267.983 ms | 97.279 ms | 184.659 ms | 54.867 ms | 66.060 ms | 21.613 ms | 18.335 ms | 213.057 ms | 132.979 ms | 141.442 ms | 238.358 ms | 99.130 ms | -14.759 ms | 0.88× |
| Elementwise / Norm | 4.158 ms | 83.107 ms | 63.928 ms | 50.140 ms | 5.089 ms | 16.912 ms | 19.731 ms | 32.024 ms | 12.474 ms | 9.650 ms | 57.535 ms | 35.516 ms | 16.912 ms | 25.368 ms | 9.471 ms | 5.089 ms | 45.126 ms | 70.321 ms | 83.107 ms | 46.170 ms | 87.369 ms | +78.949 ms | 19.99× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **0.6**,`b300_sxm` = **7.8**,后者高 **12.94×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TTFT?

| 算子大类 | `h20_96gb` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| Attention | 837.139  (50.6%) | 2147.541  (43.0%) |
| MoE 计算 | 580.854  (35.1%) | 510.886  (10.2%) |
| GEMM | 122.524  (7.4%) | 107.765  (2.2%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 110.961  (6.7%) | 2141.163  (42.9%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **837.14 ms**,占 51%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20_96gb` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 55.07 ms(省 782.07 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20_96gb` 耗 **580.85 ms**,占 35%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20_96gb` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 38.21 ms(省 542.65 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20_96gb` 耗 **122.52 ms**,占 7%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20_96gb` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 8.06 ms(省 114.46 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 1655.636 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **19328.0** |
| prefill tokens/s(单 prefill worker) | 19328.0 |
| seq/s(请求速率) | 4.832 |
| seq/s/gpu | 0.6040 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.604 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 0.13 |
| 激活 activations | 3.68 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.03** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 1655.636 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1651.478 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 80.474 ms |
| MFU(Σ sol_math / 每步实测) | 99.75% |
| MBU(Σ sol_mem / 每步实测)  | 4.86% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.03** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 837.139 | 50.6% | 1 |
| MoE 计算 | 580.854 | 35.1% | 1 |
| GEMM | 122.524 | 7.4% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 110.961 | 6.7% | 1 |
| Elementwise / Norm | 4.158 | 0.3% | 3 |
| **合计** | **1655.636** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**39**

### 在 max_bs=39 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4990.462 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **250076.0** |
| prefill tokens/s(单 prefill worker) | 250076.0 |
| seq/s(请求速率) | 62.519 |
| seq/s/gpu | 7.8150 |
| tokens/s/gpu(SDK 口径,仅首 token) | 7.815 |

### 在 max_bs=39 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 5.11 |
| 激活 activations | 143.71 |
| NCCL / 其他       | 4.20 |
| **合计**          | **202.16** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=39 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=39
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
| TTFT(单请求 prefill) | 4990.462 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 7.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4907.356 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 968.411 ms |
| MFU(Σ sol_math / 每步实测) | 98.33% |
| MBU(Σ sol_mem / 每步实测)  | 19.41% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 5.11 |
| 激活 activations  | 143.71 |
| NCCL / 其他        | 4.20 |
| **合计**           | **202.16** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2147.541 | 43.0% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2141.163 | 42.9% | 1 |
| MoE 计算 | 510.886 | 10.2% | 1 |
| GEMM | 107.765 | 2.2% | 4 |
| Elementwise / Norm | 83.107 | 1.7% | 3 |
| **合计** | **4990.462** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4993.644 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **19224.0** |
| prefill tokens/s(单 prefill worker) | 19224.0 |
| seq/s(请求速率) | 4.806 |
| seq/s/gpu | 1.2020 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.202 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 94.17 |
| KV cache         | 0.79 |
| 激活 activations | 22.11 |
| NCCL / 其他       | 4.20 |
| **合计**          | **121.27** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=1, BS=6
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
| TTFT(单请求 prefill) | 4993.644 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4929.716 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 813.171 ms |
| MFU(Σ sol_math / 每步实测) | 98.72% |
| MBU(Σ sol_mem / 每步实测)  | 16.28% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 94.17 |
| KV cache          | 0.79 |
| 激活 activations  | 22.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **121.27** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2399.838 | 48.1% | 1 |
| Attention | 1749.128 | 35.0% | 1 |
| MoE 计算 | 644.748 | 12.9% | 1 |
| GEMM | 136.002 | 2.7% | 4 |
| Elementwise / Norm | 63.928 | 1.3% | 3 |
| **合计** | **4993.644** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**10**

### 在 max_bs=10 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4908.328 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **521564.0** |
| prefill tokens/s(单 prefill worker) | 521564.0 |
| seq/s(请求速率) | 130.391 |
| seq/s/gpu | 2.0370 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.037 |

### 在 max_bs=10 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 1.31 |
| 激活 activations | 36.85 |
| NCCL / 其他       | 4.20 |
| **合计**          | **52.09** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=10 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=10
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
| TTFT(单请求 prefill) | 4908.328 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4858.188 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 587.537 ms |
| MFU(Σ sol_math / 每步实测) | 98.98% |
| MBU(Σ sol_mem / 每步实测)  | 11.97% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 1.31 |
| 激活 activations  | 36.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **52.09** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2985.460 | 60.8% | 1 |
| MoE 计算 | 1035.740 | 21.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 618.511 | 12.6% | 1 |
| GEMM | 218.476 | 4.5% | 4 |
| Elementwise / Norm | 50.140 | 1.0% | 3 |
| **合计** | **4908.328** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 483.705 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 478.616 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 98.490 ms |
| MFU(Σ sol_math / 每步实测) | 98.95% |
| MBU(Σ sol_mem / 每步实测)  | 20.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.03** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 248.137 | 51.3% | 1 |
| Attention | 125.275 | 25.9% | 1 |
| MoE 计算 | 86.879 | 18.0% | 1 |
| GEMM | 18.326 | 3.8% | 4 |
| Elementwise / Norm | 5.089 | 1.1% | 3 |
| **合计** | **483.705** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 2472.243 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2455.331 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 327.324 ms |
| MFU(Σ sol_math / 每步实测) | 99.32% |
| MBU(Σ sol_mem / 每步实测)  | 13.24% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.03** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1764.909 | 71.4% | 1 |
| Attention | 375.444 | 15.2% | 1 |
| MoE 计算 | 260.110 | 10.5% | 1 |
| GEMM | 54.867 | 2.2% | 4 |
| Elementwise / Norm | 16.912 | 0.7% | 3 |
| **合计** | **2472.243** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 2950.244 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2930.513 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 381.878 ms |
| MFU(Σ sol_math / 每步实测) | 99.33% |
| MBU(Σ sol_mem / 每步实测)  | 12.94% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.03** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1976.552 | 67.0% | 1 |
| Attention | 518.396 | 17.6% | 1 |
| MoE 计算 | 359.692 | 12.2% | 1 |
| GEMM | 75.873 | 2.6% | 4 |
| Elementwise / Norm | 19.731 | 0.7% | 3 |
| **合计** | **2950.244** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4226.210 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **22716.0** |
| prefill tokens/s(单 prefill worker) | 22716.0 |
| seq/s(请求速率) | 5.679 |
| seq/s/gpu | 0.7100 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.710 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 0.39 |
| 激活 activations | 11.05 |
| NCCL / 其他       | 4.20 |
| **合计**          | **64.78** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4226.210 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4194.185 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 414.716 ms |
| MFU(Σ sol_math / 每步实测) | 99.24% |
| MBU(Σ sol_mem / 每步实测)  | 9.81% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 0.39 |
| 激活 activations  | 11.05 |
| NCCL / 其他        | 4.20 |
| **合计**           | **64.78** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3087.676 | 73.1% | 1 |
| Attention | 794.209 | 18.8% | 1 |
| MoE 计算 | 257.899 | 6.1% | 1 |
| GEMM | 54.401 | 1.3% | 4 |
| Elementwise / Norm | 32.024 | 0.8% | 3 |
| **合计** | **4226.210** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4964.469 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **19336.0** |
| prefill tokens/s(单 prefill worker) | 19336.0 |
| seq/s(请求速率) | 4.834 |
| seq/s/gpu | 0.6040 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.604 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 0.39 |
| 激活 activations | 11.05 |
| NCCL / 其他       | 4.20 |
| **合计**          | **101.66** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4964.469 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4951.995 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 187.041 ms |
| MFU(Σ sol_math / 每步实测) | 99.75% |
| MBU(Σ sol_mem / 每步实测)  | 3.77% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.39 |
| 激活 activations  | 11.05 |
| NCCL / 其他        | 4.20 |
| **合计**           | **101.66** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2511.417 | 50.6% | 1 |
| MoE 计算 | 1742.563 | 35.1% | 1 |
| GEMM | 367.572 | 7.4% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 330.442 | 6.7% | 1 |
| Elementwise / Norm | 12.474 | 0.3% | 3 |
| **合计** | **4964.469** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3781.832 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **25384.0** |
| prefill tokens/s(单 prefill worker) | 25384.0 |
| seq/s(请求速率) | 6.346 |
| seq/s/gpu | 0.7930 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.793 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 0.39 |
| 激活 activations | 11.05 |
| NCCL / 其他       | 4.20 |
| **合计**          | **101.66** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 3781.832 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3772.182 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 144.692 ms |
| MFU(Σ sol_math / 每步实测) | 99.74% |
| MBU(Σ sol_mem / 每步实测)  | 3.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.39 |
| 激活 activations  | 11.05 |
| NCCL / 其他        | 4.20 |
| **合计**           | **101.66** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1830.984 | 48.4% | 1 |
| MoE 计算 | 1270.440 | 33.6% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 402.774 | 10.7% | 1 |
| GEMM | 267.983 | 7.1% | 4 |
| Elementwise / Norm | 9.650 | 0.3% | 3 |
| **合计** | **3781.832** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**27**

### 在 max_bs=27 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4958.684 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **174240.0** |
| prefill tokens/s(单 prefill worker) | 174240.0 |
| seq/s(请求速率) | 43.560 |
| seq/s/gpu | 5.4450 |
| tokens/s/gpu(SDK 口径,仅首 token) | 5.445 |

### 在 max_bs=27 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 3.53 |
| 激活 activations | 99.49 |
| NCCL / 其他       | 4.20 |
| **合计**          | **156.37** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=27 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=27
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
| TTFT(单请求 prefill) | 4958.684 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 5.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4901.149 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 673.204 ms |
| MFU(Σ sol_math / 每步实测) | 98.84% |
| MBU(Σ sol_mem / 每步实测)  | 13.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 3.53 |
| 激活 activations  | 99.49 |
| NCCL / 其他        | 4.20 |
| **合计**           | **156.37** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3013.437 | 60.8% | 1 |
| Attention | 1329.257 | 26.8% | 1 |
| MoE 计算 | 461.175 | 9.3% | 1 |
| GEMM | 97.279 | 2.0% | 4 |
| Elementwise / Norm | 57.535 | 1.2% | 3 |
| **合计** | **4958.684** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4232.332 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **302432.0** |
| prefill tokens/s(单 prefill worker) | 302432.0 |
| seq/s(请求速率) | 75.608 |
| seq/s/gpu | 1.1810 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.181 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 0.65 |
| 激活 activations | 18.42 |
| NCCL / 其他       | 4.20 |
| **合计**          | **33.01** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=5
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
| TTFT(单请求 prefill) | 4232.332 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4196.816 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 422.334 ms |
| MFU(Σ sol_math / 每步实测) | 99.16% |
| MBU(Σ sol_mem / 每步实测)  | 9.98% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 0.65 |
| 激活 activations  | 18.42 |
| NCCL / 其他        | 4.20 |
| **合计**           | **33.01** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2518.223 | 59.5% | 1 |
| MoE 计算 | 875.422 | 20.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 618.511 | 14.6% | 1 |
| GEMM | 184.659 | 4.4% | 4 |
| Elementwise / Norm | 35.516 | 0.8% | 3 |
| **合计** | **4232.332** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 2472.243 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2455.331 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 327.324 ms |
| MFU(Σ sol_math / 每步实测) | 99.32% |
| MBU(Σ sol_mem / 每步实测)  | 13.24% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.03** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1764.909 | 71.4% | 1 |
| Attention | 375.444 | 15.2% | 1 |
| MoE 计算 | 260.110 | 10.5% | 1 |
| GEMM | 54.867 | 2.2% | 4 |
| Elementwise / Norm | 16.912 | 0.7% | 3 |
| **合计** | **2472.243** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3367.816 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **19004.0** |
| prefill tokens/s(单 prefill worker) | 19004.0 |
| seq/s(请求速率) | 4.751 |
| seq/s/gpu | 0.5940 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.594 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 0.26 |
| 激活 activations | 7.37 |
| NCCL / 其他       | 4.20 |
| **合计**          | **60.97** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 3367.816 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3342.447 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 346.352 ms |
| MFU(Σ sol_math / 每步实测) | 99.25% |
| MBU(Σ sol_mem / 每步实测)  | 10.28% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 0.26 |
| 激活 activations  | 7.37 |
| NCCL / 其他        | 4.20 |
| **合计**           | **60.97** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2058.858 | 61.1% | 1 |
| Attention | 904.355 | 26.9% | 1 |
| MoE 计算 | 313.175 | 9.3% | 1 |
| GEMM | 66.060 | 2.0% | 4 |
| Elementwise / Norm | 25.368 | 0.8% | 3 |
| **合计** | **3367.816** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 1459.282 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1449.811 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 149.273 ms |
| MFU(Σ sol_math / 每步实测) | 99.35% |
| MBU(Σ sol_mem / 每步实测)  | 10.23% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **57.15** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1030.039 | 70.6% | 1 |
| Attention | 295.696 | 20.3% | 1 |
| MoE 计算 | 102.463 | 7.0% | 1 |
| GEMM | 21.613 | 1.5% | 4 |
| Elementwise / Norm | 9.471 | 0.6% | 3 |
| **合计** | **1459.282** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 346.582 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 341.493 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 98.490 ms |
| MFU(Σ sol_math / 每步实测) | 98.53% |
| MBU(Σ sol_mem / 每步实测)  | 28.42% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.03** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 125.275 | 36.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 110.961 | 32.0% | 1 |
| MoE 计算 | 86.923 | 25.1% | 1 |
| GEMM | 18.335 | 5.3% | 4 |
| Elementwise / Norm | 5.089 | 1.5% | 3 |
| **合计** | **346.582** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4736.423 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **486444.0** |
| prefill tokens/s(单 prefill worker) | 486444.0 |
| seq/s(请求速率) | 121.611 |
| seq/s/gpu | 1.9000 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.900 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 1.18 |
| 激活 activations | 33.16 |
| NCCL / 其他       | 4.20 |
| **合计**          | **48.27** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=9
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
| TTFT(单请求 prefill) | 4736.423 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4691.297 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 529.654 ms |
| MFU(Σ sol_math / 每步实测) | 99.05% |
| MBU(Σ sol_mem / 每步实测)  | 11.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 1.18 |
| 激活 activations  | 33.16 |
| NCCL / 其他        | 4.20 |
| **合计**           | **48.27** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2911.408 | 61.5% | 1 |
| MoE 计算 | 1010.050 | 21.3% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 556.782 | 11.8% | 1 |
| GEMM | 213.057 | 4.5% | 4 |
| Elementwise / Norm | 45.126 | 1.0% | 3 |
| **合计** | **4736.423** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**33**

### 在 max_bs=33 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4462.812 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **236624.0** |
| prefill tokens/s(单 prefill worker) | 236624.0 |
| seq/s(请求速率) | 59.156 |
| seq/s/gpu | 7.3940 |
| tokens/s/gpu(SDK 口径,仅首 token) | 7.394 |

### 在 max_bs=33 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 4.32 |
| 激活 activations | 121.60 |
| NCCL / 其他       | 4.20 |
| **合计**          | **179.26** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=33 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=33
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
| TTFT(单请求 prefill) | 4462.812 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 7.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4392.491 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 820.808 ms |
| MFU(Σ sol_math / 每步实测) | 98.42% |
| MBU(Σ sol_mem / 每步实测)  | 18.39% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 4.32 |
| 激活 activations  | 121.60 |
| NCCL / 其他        | 4.20 |
| **合计**           | **179.26** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1817.150 | 40.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1811.941 | 40.6% | 1 |
| MoE 计算 | 630.421 | 14.1% | 1 |
| GEMM | 132.979 | 3.0% | 4 |
| Elementwise / Norm | 70.321 | 1.6% | 3 |
| **合计** | **4462.812** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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

- **最大 prefill batch size**:**39**

### 在 max_bs=39 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4969.037 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **2009244.0** |
| prefill tokens/s(单 prefill worker) | 2009244.0 |
| seq/s(请求速率) | 502.311 |
| seq/s/gpu | 7.8490 |
| tokens/s/gpu(SDK 口径,仅首 token) | 7.849 |

### 在 max_bs=39 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 5.11 |
| 激活 activations | 143.71 |
| NCCL / 其他       | 4.20 |
| **合计**          | **162.75** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=39 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=39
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
| TTFT(单请求 prefill) | 4969.037 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 7.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4885.930 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 963.123 ms |
| MFU(Σ sol_math / 每步实测) | 98.33% |
| MBU(Σ sol_mem / 每步实测)  | 19.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 5.11 |
| 激活 activations  | 143.71 |
| NCCL / 其他        | 4.20 |
| **合计**           | **162.75** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2141.163 | 43.1% | 1 |
| Attention | 1932.787 | 38.9% | 1 |
| MoE 计算 | 670.538 | 13.5% | 1 |
| GEMM | 141.442 | 2.8% | 4 |
| Elementwise / Norm | 83.107 | 1.7% | 3 |
| **合计** | **4969.037** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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

- **最大 prefill batch size**:**13**

### 在 max_bs=13 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4470.941 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **93044.0** |
| prefill tokens/s(单 prefill worker) | 93044.0 |
| seq/s(请求速率) | 23.261 |
| seq/s/gpu | 2.9080 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.908 |

### 在 max_bs=13 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 1.70 |
| 激活 activations | 47.90 |
| NCCL / 其他       | 4.20 |
| **合计**          | **139.82** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=13 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=13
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
| TTFT(单请求 prefill) | 4470.941 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4424.771 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 614.895 ms |
| MFU(Σ sol_math / 每步实测) | 98.97% |
| MBU(Σ sol_mem / 每步实测)  | 13.75% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.70 |
| 激活 activations  | 47.90 |
| NCCL / 其他        | 4.20 |
| **合计**           | **139.82** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1628.570 | 36.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1427.849 | 31.9% | 1 |
| MoE 计算 | 1129.994 | 25.3% | 1 |
| GEMM | 238.358 | 5.3% | 4 |
| Elementwise / Norm | 46.170 | 1.0% | 3 |
| **合计** | **4470.941** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**41**

### 在 max_bs=41 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4939.257 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **2125016.0** |
| prefill tokens/s(单 prefill worker) | 2125016.0 |
| seq/s(请求速率) | 531.254 |
| seq/s/gpu | 8.3010 |
| tokens/s/gpu(SDK 口径,仅首 token) | 8.301 |

### 在 max_bs=41 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 5.37 |
| 激活 activations | 151.08 |
| NCCL / 其他       | 4.20 |
| **合计**          | **170.38** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=41 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=41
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
| TTFT(单请求 prefill) | 4939.257 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 8.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4851.888 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1012.324 ms |
| MFU(Σ sol_math / 每步实测) | 98.23% |
| MBU(Σ sol_mem / 每步实测)  | 20.50% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 5.37 |
| 激活 activations  | 151.08 |
| NCCL / 其他        | 4.20 |
| **合计**           | **170.38** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2250.904 | 45.6% | 1 |
| Attention | 2031.904 | 41.1% | 1 |
| MoE 计算 | 469.950 | 9.5% | 1 |
| GEMM | 99.130 | 2.0% | 4 |
| Elementwise / Norm | 87.369 | 1.8% | 3 |
| **合计** | **4939.257** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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

| 指标 | b300_sxm | h200_sxm | b200_sxm | mi355x | ascend_950pr | h20 | rtx4090 | h100_sxm | rtx_pro_6000 | gb200 | h20_96gb | gb300 | mi308x | rtx4090_48gb | rtx5090 | ppu_m530 | rtx_pro_5000 | ppu_m890p | l20 | ppu_m890l | h800_sxm | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 288 GiB | 141 GiB | 180 GiB | 288 GiB | 128 GiB | 141 GiB | 24 GiB | 80 GiB | 96 GiB | 185 GiB | 96 GiB | 278 GiB | 192 GiB | 48 GiB | 32 GiB | 64 GiB | 72 GiB | 144 GiB | 48 GiB | 96 GiB | 80 GiB | h200_sxm=0.49×, b200_sxm=0.62×, mi355x=1.00×, ascend_950pr=0.44×, h20=0.49×, rtx4090=0.08×, h100_sxm=0.28×, rtx_pro_6000=0.33×, gb200=0.64×, h20_96gb=0.33×, gb300=0.96×, mi308x=0.67×, rtx4090_48gb=0.17×, rtx5090=0.11×, ppu_m530=0.22×, rtx_pro_5000=0.25×, ppu_m890p=0.50×, l20=0.17×, ppu_m890l=0.33×, h800_sxm=0.28× |
| HBM 带宽 | 8.0 TB/s | 4.8 TB/s | 8.0 TB/s | 8.0 TB/s | 1.6 TB/s | 4.1 TB/s | 1.0 TB/s | 3.4 TB/s | 1.6 TB/s | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 5.3 TB/s | 1.0 TB/s | 1.8 TB/s | 2.4 TB/s | 1.3 TB/s | 3.4 TB/s | 0.9 TB/s | 3.4 TB/s | 3.4 TB/s | h200_sxm=0.60×, b200_sxm=1.00×, mi355x=1.00×, ascend_950pr=0.20×, h20=0.51×, rtx4090=0.13×, h100_sxm=0.42×, rtx_pro_6000=0.20×, gb200=1.00×, h20_96gb=0.51×, gb300=1.00×, mi308x=0.66×, rtx4090_48gb=0.13×, rtx5090=0.23×, ppu_m530=0.30×, rtx_pro_5000=0.17×, ppu_m890p=0.42×, l20=0.11×, ppu_m890l=0.42×, h800_sxm=0.42× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 2517 TFLOPS | 425 TFLOPS | 148 TFLOPS | 330 TFLOPS | 989 TFLOPS | 468 TFLOPS | 2500 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 203 TFLOPS | 330 TFLOPS | 419 TFLOPS | 246 TFLOPS | 274 TFLOPS | 415 TFLOPS | 239 TFLOPS | 383 TFLOPS | 989 TFLOPS | h200_sxm=0.44×, b200_sxm=1.00×, mi355x=1.12×, ascend_950pr=0.19×, h20=0.07×, rtx4090=0.15×, h100_sxm=0.44×, rtx_pro_6000=0.21×, gb200=1.11×, h20_96gb=0.07×, gb300=1.11×, mi308x=0.09×, rtx4090_48gb=0.15×, rtx5090=0.19×, ppu_m530=0.11×, rtx_pro_5000=0.12×, ppu_m890p=0.18×, l20=0.11×, ppu_m890l=0.17×, h800_sxm=0.44× |
| FP8 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 5033 TFLOPS | 800 TFLOPS | 296 TFLOPS | 661 TFLOPS | 1978 TFLOPS | 1000 TFLOPS | 5000 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 406 TFLOPS | 661 TFLOPS | 838 TFLOPS | 491 TFLOPS | 549 TFLOPS | 830 TFLOPS | 478 TFLOPS | 766 TFLOPS | 1979 TFLOPS | h200_sxm=0.44×, b200_sxm=1.00×, mi355x=1.12×, ascend_950pr=0.18×, h20=0.07×, rtx4090=0.15×, h100_sxm=0.44×, rtx_pro_6000=0.22×, gb200=1.11×, h20_96gb=0.07×, gb300=1.11×, mi308x=0.09×, rtx4090_48gb=0.15×, rtx5090=0.19×, ppu_m530=0.11×, rtx_pro_5000=0.12×, ppu_m890p=0.18×, l20=0.11×, ppu_m890l=0.17×, h800_sxm=0.44× |
| FP4 TFLOPS | 13125 TFLOPS | — | 9000 TFLOPS | 10066 TFLOPS | 1600 TFLOPS | — | — | — | 2000 TFLOPS | 10000 TFLOPS | — | 15000 TFLOPS | — | — | 1678 TFLOPS | 982 TFLOPS | 1098 TFLOPS | 1660 TFLOPS | — | 1532 TFLOPS | — | h200_sxm=—, b200_sxm=0.69×, mi355x=0.77×, ascend_950pr=0.12×, h20=—, rtx4090=—, h100_sxm=—, rtx_pro_6000=0.15×, gb200=0.76×, h20_96gb=—, gb300=1.14×, mi308x=—, rtx4090_48gb=—, rtx5090=0.13×, ppu_m530=0.07×, rtx_pro_5000=0.08×, ppu_m890p=0.13×, l20=—, ppu_m890l=0.12×, h800_sxm=— |
| TDP | 1400 W | 700 W | 1000 W | 750 W | 600 W | 400 W | 450 W | 700 W | 600 W | 1200 W | 500 W | 1400 W | 650 W | 450 W | 575 W | 450 W | 250 W | 1000 W | 275 W | 850 W | 700 W | h200_sxm=0.50×, b200_sxm=0.71×, mi355x=0.54×, ascend_950pr=0.43×, h20=0.29×, rtx4090=0.32×, h100_sxm=0.50×, rtx_pro_6000=0.43×, gb200=0.86×, h20_96gb=0.36×, gb300=1.00×, mi308x=0.46×, rtx4090_48gb=0.32×, rtx5090=0.41×, ppu_m530=0.32×, rtx_pro_5000=0.18×, ppu_m890p=0.71×, l20=0.20×, ppu_m890l=0.61×, h800_sxm=0.50× |
| SM 架构版本 | 103 | 90 | 100 | 0 | 0 | 90 | 89 | 90 | 100 | 100 | 90 | 103 | 0 | 89 | 100 | 0 | 100 | 0 | 89 | 0 | 90 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | 8 | 8 | 8 | 64 | 8 | 64 | 8 | 64 | 8 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 450 GB/s | 900 GB/s | 538 GB/s | 150 GB/s | 450 GB/s | 28 GB/s | 450 GB/s | 48 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 448 GB/s | 28 GB/s | 48 GB/s | 400 GB/s | 48 GB/s | 800 GB/s | 25 GB/s | 800 GB/s | 200 GB/s | h200_sxm=0.50×, b200_sxm=1.00×, mi355x=0.60×, ascend_950pr=0.17×, h20=0.50×, rtx4090=0.03×, h100_sxm=0.50×, rtx_pro_6000=0.05×, gb200=1.00×, h20_96gb=0.50×, gb300=1.00×, mi308x=0.50×, rtx4090_48gb=0.03×, rtx5090=0.05×, ppu_m530=0.44×, rtx_pro_5000=0.05×, ppu_m890p=0.89×, l20=0.03×, ppu_m890l=0.89×, h800_sxm=0.22× |
| 节点间单 GPU 带宽 | 100 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | h200_sxm=0.50×, b200_sxm=1.00×, mi355x=0.50×, ascend_950pr=0.50×, h20=0.50×, rtx4090=0.50×, h100_sxm=0.50×, rtx_pro_6000=0.50×, gb200=9.00×, h20_96gb=0.50×, gb300=9.00×, mi308x=0.50×, rtx4090_48gb=0.50×, rtx5090=0.50×, ppu_m530=4.00×, rtx_pro_5000=0.50×, ppu_m890p=8.00×, l20=0.50×, ppu_m890l=8.00×, h800_sxm=0.50× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | fullmesh | fullmesh | nvswitch | pcie | nvswitch | pcie | nvswitch | nvswitch | nvswitch | fullmesh | pcie | pcie | icn_switch | pcie | icn_switch | pcie | icn_switch | nvswitch | — |
| PCIe 带宽 | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | h200_sxm=0.50×, b200_sxm=1.00×, mi355x=0.50×, ascend_950pr=0.50×, h20=0.50×, rtx4090=0.25×, h100_sxm=0.50×, rtx_pro_6000=0.50×, gb200=0.50×, h20_96gb=0.50×, gb300=0.50×, mi308x=0.50×, rtx4090_48gb=0.25×, rtx5090=0.50×, ppu_m530=1.00×, rtx_pro_5000=0.50×, ppu_m890p=1.00×, l20=0.25×, ppu_m890l=1.00×, h800_sxm=0.50× |

## 端到端对比

| 指标 | b300_sxm | h200_sxm | b200_sxm | mi355x | ascend_950pr | h20 | rtx4090 | h100_sxm | rtx_pro_6000 | gb200 | h20_96gb | gb300 | mi308x | rtx4090_48gb | rtx5090 | ppu_m530 | rtx_pro_5000 | ppu_m890p | l20 | ppu_m890l | h800_sxm | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **2** | **1** | **2** | **2** | **1** | **1** | **1** | **1** | **1** | **2** | **1** | **2** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 16 | 8 | 16 | 16 | 4 | 8 | 8 | 8 | 8 | 128 | 8 | 128 | 8 | 8 | 8 | 64 | 8 | 64 | 8 | 64 | 8 | — |
| TTFT | 4038.053 ms | 5015.427 ms | 4154.381 ms | 4718.131 ms | 11925.338 ms | 28362.967 ms | 26553.375 ms | 5027.725 ms | 16051.427 ms | 3830.267 ms | 28362.967 ms | 3719.227 ms | 21110.978 ms | 26553.375 ms | 17008.698 ms | 15871.445 ms | 21638.076 ms | 9321.388 ms | 32960.397 ms | 10055.485 ms | 6124.706 ms | h200_sxm=1.24×, b200_sxm=1.03×, mi355x=1.17×, ascend_950pr=2.95×, h20=7.02×, rtx4090=6.58×, h100_sxm=1.25×, rtx_pro_6000=3.98×, gb200=0.95×, h20_96gb=7.02×, gb300=0.92×, mi308x=5.23×, rtx4090_48gb=6.58×, rtx5090=4.21×, ppu_m530=3.93×, rtx_pro_5000=5.36×, ppu_m890p=2.31×, l20=8.16×, ppu_m890l=2.49×, h800_sxm=1.52×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h200_sxm=—, b200_sxm=—, mi355x=—, ascend_950pr=—, h20=—, rtx4090=—, h100_sxm=—, rtx_pro_6000=—, gb200=—, h20_96gb=—, gb300=—, mi308x=—, rtx4090_48gb=—, rtx5090=—, ppu_m530=—, rtx_pro_5000=—, ppu_m890p=—, l20=—, ppu_m890l=—, h800_sxm=—  (越低越好) |
| tokens/s/gpu | 0.495 | 0.199 | 0.481 | 0.424 | 0.084 | 0.035 | 0.038 | 0.199 | 0.062 | 0.522 | 0.035 | 0.538 | 0.047 | 0.038 | 0.059 | 0.063 | 0.046 | 0.107 | 0.030 | 0.099 | 0.163 | h200_sxm=0.40×, b200_sxm=0.97×, mi355x=0.86×, ascend_950pr=0.17×, h20=0.07×, rtx4090=0.08×, h100_sxm=0.40×, rtx_pro_6000=0.13×, gb200=1.05×, h20_96gb=0.07×, gb300=1.09×, mi308x=0.09×, rtx4090_48gb=0.08×, rtx5090=0.12×, ppu_m530=0.13×, rtx_pro_5000=0.09×, ppu_m890p=0.22×, l20=0.06×, ppu_m890l=0.20×, h800_sxm=0.33×  (越高越好) |
| Σ sol_math(SDK 口径) | 4003.958 ms | 4987.015 ms | 4120.285 ms | 4684.036 ms | 11840.100 ms | 28329.703 ms | 26418.077 ms | 4987.015 ms | 15966.029 ms | 3796.171 ms | 28329.703 ms | 3685.131 ms | 21085.246 ms | 26418.077 ms | 16932.931 ms | 15814.620 ms | 21536.603 ms | 9281.276 ms | 32802.549 ms | 10015.373 ms | 6083.996 ms | h200_sxm=1.25×, b200_sxm=1.03×, mi355x=1.17×, ascend_950pr=2.96×, h20=7.08×, rtx4090=6.60×, h100_sxm=1.25×, rtx_pro_6000=3.99×, gb200=0.95×, h20_96gb=7.08×, gb300=0.92×, mi308x=5.27×, rtx4090_48gb=6.60×, rtx5090=4.23×, ppu_m530=3.95×, rtx_pro_5000=5.38×, ppu_m890p=2.32×, l20=8.19×, ppu_m890l=2.50×, h800_sxm=1.52×  (越低越好) |
| Σ sol_mem(SDK 口径) | 402.596 ms | 387.329 ms | 402.596 ms | 402.596 ms | 1059.178 ms | 453.459 ms | 1844.426 ms | 554.980 ms | 1030.888 ms | 397.307 ms | 453.459 ms | 397.307 ms | 350.789 ms | 1844.426 ms | 914.627 ms | 668.340 ms | 1224.947 ms | 471.770 ms | 2151.830 ms | 471.770 ms | 554.980 ms | h200_sxm=0.96×, b200_sxm=1.00×, mi355x=1.00×, ascend_950pr=2.63×, h20=1.13×, rtx4090=4.58×, h100_sxm=1.38×, rtx_pro_6000=2.56×, gb200=0.99×, h20_96gb=1.13×, gb300=0.99×, mi308x=0.87×, rtx4090_48gb=4.58×, rtx5090=2.27×, ppu_m530=1.66×, rtx_pro_5000=3.04×, ppu_m890p=1.17×, l20=5.34×, ppu_m890l=1.17×, h800_sxm=1.38×  (越低越好) |
| MFU | 99.16 % | 99.43 % | 99.18 % | 99.28 % | 99.29 % | 99.88 % | 99.49 % | 99.19 % | 99.47 % | 99.11 % | 99.88 % | 99.08 % | 99.88 % | 99.49 % | 99.55 % | 99.64 % | 99.53 % | 99.57 % | 99.52 % | 99.60 % | 99.34 % | h200_sxm=1.00×, b200_sxm=1.00×, mi355x=1.00×, ascend_950pr=1.00×, h20=1.01×, rtx4090=1.00×, h100_sxm=1.00×, rtx_pro_6000=1.00×, gb200=1.00×, h20_96gb=1.01×, gb300=1.00×, mi308x=1.01×, rtx4090_48gb=1.00×, rtx5090=1.00×, ppu_m530=1.00×, rtx_pro_5000=1.00×, ppu_m890p=1.00×, l20=1.00×, ppu_m890l=1.00×, h800_sxm=1.00×  (越高越好) |
| MBU | 9.97 % | 7.72 % | 9.69 % | 8.53 % | 8.88 % | 1.60 % | 6.95 % | 11.04 % | 6.42 % | 10.37 % | 1.60 % | 10.68 % | 1.66 % | 6.95 % | 5.38 % | 4.21 % | 5.66 % | 5.06 % | 6.53 % | 4.69 % | 9.06 % | h200_sxm=0.77×, b200_sxm=0.97×, mi355x=0.86×, ascend_950pr=0.89×, h20=0.16×, rtx4090=0.70×, h100_sxm=1.11×, rtx_pro_6000=0.64×, gb200=1.04×, h20_96gb=0.16×, gb300=1.07×, mi308x=0.17×, rtx4090_48gb=0.70×, rtx5090=0.54×, ppu_m530=0.42×, rtx_pro_5000=0.57×, ppu_m890p=0.51×, l20=0.65×, ppu_m890l=0.47×, h800_sxm=0.91×  (越高越好) |
| 显存合计 / 容量 | 114.4 / 288 GiB (✅) | 120.7 / 141 GiB (✅) | 114.4 / 180 GiB (✅) | 114.4 / 288 GiB (✅) | 128.9 / 128 GiB (❌ OOM) | 120.7 / 141 GiB (✅) | 120.7 / 24 GiB (❌ OOM) | 120.7 / 80 GiB (❌ OOM) | 83.9 / 96 GiB (✅) | 75.0 / 185 GiB (✅) | 120.7 / 96 GiB (❌ OOM) | 75.0 / 278 GiB (✅) | 120.7 / 192 GiB (✅) | 120.7 / 48 GiB (❌ OOM) | 83.9 / 32 GiB (❌ OOM) | 44.5 / 64 GiB (✅) | 83.9 / 72 GiB (❌ OOM) | 44.5 / 144 GiB (✅) | 120.7 / 48 GiB (❌ OOM) | 44.5 / 96 GiB (✅) | 120.7 / 80 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | b300_sxm | h200_sxm | b200_sxm | mi355x | ascend_950pr | h20 | rtx4090 | h100_sxm | rtx_pro_6000 | gb200 | h20_96gb | gb300 | mi308x | rtx4090_48gb | rtx5090 | ppu_m530 | rtx_pro_5000 | ppu_m890p | l20 | ppu_m890l | h800_sxm |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=2  TPOT=4038.05ms  tok/s/gpu=126784.0 | — | max_bs=2  TPOT=4154.38ms  tok/s/gpu=123232.0 | max_bs=2  TPOT=4718.13ms  tok/s/gpu=108512.0 | — | — | — | — | — | max_bs=2  TPOT=3830.27ms  tok/s/gpu=1069376.0 | — | max_bs=2  TPOT=3719.23ms  tok/s/gpu=1101312.0 | — | — | — | — | — | — | — | — | — |

## 大类耗时对比

| 算子大类 | b300_sxm | h200_sxm | b200_sxm | mi355x | ascend_950pr | h20 | rtx4090 | h100_sxm | rtx_pro_6000 | gb200 | h20_96gb | gb300 | mi308x | rtx4090_48gb | rtx5090 | ppu_m530 | rtx_pro_5000 | ppu_m890p | l20 | ppu_m890l | h800_sxm | 差值(vs b300_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 2871.007 ms | 3265.806 ms | 2871.007 ms | 2566.862 ms | 7599.724 ms | 21823.531 ms | 9787.523 ms | 3265.806 ms | 6901.458 ms | 2583.906 ms | 21823.531 ms | 2583.906 ms | 15910.751 ms | 9787.523 ms | 7708.550 ms | 13129.604 ms | 11787.892 ms | 7782.849 ms | 13514.153 ms | 8433.114 ms | 3265.806 ms | +394.800 ms | 1.14× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145 ms | 879.145 ms | 879.145 ms | 1786.238 ms | 3199.377 ms | 879.145 ms | 14110.735 ms | 879.145 ms | 8231.771 ms | 879.145 ms | 879.145 ms | 879.145 ms | 1072.031 ms | 14110.735 ms | 8231.771 ms | 988.886 ms | 8231.771 ms | 495.053 ms | 15803.877 ms | 495.053 ms | 1976.552 ms | 0.000 ms | 1.00× |
| MoE 计算 | 209.594 ms | 695.381 ms | 305.659 ms | 273.289 ms | 859.665 ms | 4646.835 ms | 2080.882 ms | 695.381 ms | 687.732 ms | 275.093 ms | 4646.835 ms | 183.395 ms | 3387.841 ms | 2080.882 ms | 819.704 ms | 1400.675 ms | 1252.699 ms | 828.592 ms | 2877.538 ms | 897.822 ms | 695.029 ms | +485.786 ms | 3.32× |
| GEMM | 44.211 ms | 146.682 ms | 64.475 ms | 57.647 ms | 181.335 ms | 980.192 ms | 438.936 ms | 146.682 ms | 145.068 ms | 58.027 ms | 980.192 ms | 38.685 ms | 714.623 ms | 438.936 ms | 172.906 ms | 295.455 ms | 264.241 ms | 174.781 ms | 606.981 ms | 189.384 ms | 146.608 ms | +102.471 ms | 3.32× |
| Elementwise / Norm | 34.095 ms | 28.413 ms | 34.095 ms | 34.095 ms | 85.238 ms | 33.264 ms | 135.298 ms | 40.711 ms | 85.398 ms | 34.095 ms | 33.264 ms | 34.095 ms | 25.732 ms | 135.298 ms | 75.767 ms | 56.825 ms | 101.474 ms | 40.112 ms | 157.848 ms | 40.112 ms | 40.711 ms | -5.683 ms | 0.83× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h200_sxm` 单卡吞吐(tokens/s/gpu)= **0.2**,`b300_sxm` = **0.5**,后者高 **2.49×**。问:为什么 `h200_sxm` 吞吐更低?

### 第一步:`h200_sxm` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h200_sxm` 的 TTFT?

| 算子大类 | `h200_sxm` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| Attention | 3265.806  (65.1%) | 2871.007  (71.1%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145  (17.5%) | 879.145  (21.8%) |
| MoE 计算 | 695.381  (13.9%) | 209.594  (5.2%) |
| GEMM | 146.682  (2.9%) | 44.211  (1.1%) |

### 第三步:根因 —— 哪个硬件轴让 `h200_sxm` 受限?

- **Attention**(`h200_sxm` 耗 **3265.81 ms**,占 65%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h200_sxm` 此轴 = 4.500e+15,`b300_sxm` = 1.978e+15(差 **0.44×**)。  若 `h200_sxm` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 7429.79 ms(省 -4163.99 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h200_sxm` 耗 **879.15 ms**,占 18%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h200_sxm` 此轴 = 4.500e+15,`b300_sxm` = 1.978e+15(差 **0.44×**)。  若 `h200_sxm` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 2000.08 ms(省 -1120.93 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h200_sxm` 耗 **695.38 ms**,占 14%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h200_sxm` 此轴 = 4.500e+15,`b300_sxm` = 1.978e+15(差 **0.44×**)。  若 `h200_sxm` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 1582.01 ms(省 -886.63 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4038.053 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **126784.0** |
| prefill tokens/s(单 prefill worker) | 126784.0 |
| seq/s(请求速率) | 3.962 |
| seq/s/gpu | 0.4950 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.495 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 2.09 |
| 激活 activations | 58.96 |
| NCCL / 其他       | 4.20 |
| **合计**          | **114.39** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 4038.053 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4003.958 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 402.596 ms |
| MFU(Σ sol_math / 每步实测) | 99.16% |
| MBU(Σ sol_mem / 每步实测)  | 9.97% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2871.007 | 71.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145 | 21.8% | 1 |
| MoE 计算 | 209.594 | 5.2% | 1 |
| GEMM | 44.211 | 1.1% | 4 |
| Elementwise / Norm | 34.095 | 0.8% | 3 |
| **合计** | **4038.053** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 5015.427 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4987.015 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 387.329 ms |
| MFU(Σ sol_math / 每步实测) | 99.43% |
| MBU(Σ sol_mem / 每步实测)  | 7.72% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3265.806 | 65.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145 | 17.5% | 1 |
| MoE 计算 | 695.381 | 13.9% | 1 |
| GEMM | 146.682 | 2.9% | 4 |
| Elementwise / Norm | 28.413 | 0.6% | 3 |
| **合计** | **5015.427** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4154.381 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **123232.0** |
| prefill tokens/s(单 prefill worker) | 123232.0 |
| seq/s(请求速率) | 3.851 |
| seq/s/gpu | 0.4810 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.481 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 2.09 |
| 激活 activations | 58.96 |
| NCCL / 其他       | 4.20 |
| **合计**          | **114.39** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 4154.381 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4120.285 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 402.596 ms |
| MFU(Σ sol_math / 每步实测) | 99.18% |
| MBU(Σ sol_mem / 每步实测)  | 9.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2871.007 | 69.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145 | 21.2% | 1 |
| MoE 计算 | 305.659 | 7.4% | 1 |
| GEMM | 64.475 | 1.6% | 4 |
| Elementwise / Norm | 34.095 | 0.8% | 3 |
| **合计** | **4154.381** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4718.131 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **108512.0** |
| prefill tokens/s(单 prefill worker) | 108512.0 |
| seq/s(请求速率) | 3.391 |
| seq/s/gpu | 0.4240 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.424 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 2.09 |
| 激活 activations | 58.96 |
| NCCL / 其他       | 4.20 |
| **合计**          | **114.39** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 4718.131 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4684.036 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 402.596 ms |
| MFU(Σ sol_math / 每步实测) | 99.28% |
| MBU(Σ sol_mem / 每步实测)  | 8.53% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2566.862 | 54.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1786.238 | 37.9% | 1 |
| MoE 计算 | 273.289 | 5.8% | 1 |
| GEMM | 57.647 | 1.2% | 4 |
| Elementwise / Norm | 34.095 | 0.7% | 3 |
| **合计** | **4718.131** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 11925.338 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11840.100 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1059.178 ms |
| MFU(Σ sol_math / 每步实测) | 99.29% |
| MBU(Σ sol_mem / 每步实测)  | 8.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 94.17 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **128.90** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 7599.724 | 63.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3199.377 | 26.8% | 1 |
| MoE 计算 | 859.665 | 7.2% | 1 |
| GEMM | 181.335 | 1.5% | 4 |
| Elementwise / Norm | 85.238 | 0.7% | 3 |
| **合计** | **11925.338** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 28362.967 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 28329.703 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 453.459 ms |
| MFU(Σ sol_math / 每步实测) | 99.88% |
| MBU(Σ sol_mem / 每步实测)  | 1.60% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 21823.531 | 76.9% | 1 |
| MoE 计算 | 4646.835 | 16.4% | 1 |
| GEMM | 980.192 | 3.5% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145 | 3.1% | 1 |
| Elementwise / Norm | 33.264 | 0.1% | 3 |
| **合计** | **28362.967** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 26553.375 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 26418.077 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1844.426 ms |
| MFU(Σ sol_math / 每步实测) | 99.49% |
| MBU(Σ sol_mem / 每步实测)  | 6.95% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14110.735 | 53.1% | 1 |
| Attention | 9787.523 | 36.9% | 1 |
| MoE 计算 | 2080.882 | 7.8% | 1 |
| GEMM | 438.936 | 1.7% | 4 |
| Elementwise / Norm | 135.298 | 0.5% | 3 |
| **合计** | **26553.375** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 5027.725 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4987.015 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 554.980 ms |
| MFU(Σ sol_math / 每步实测) | 99.19% |
| MBU(Σ sol_mem / 每步实测)  | 11.04% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3265.806 | 65.0% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145 | 17.5% | 1 |
| MoE 计算 | 695.381 | 13.8% | 1 |
| GEMM | 146.682 | 2.9% | 4 |
| Elementwise / Norm | 40.711 | 0.8% | 3 |
| **合计** | **5027.725** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 16051.427 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15966.029 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1030.888 ms |
| MFU(Σ sol_math / 每步实测) | 99.47% |
| MBU(Σ sol_mem / 每步实测)  | 6.42% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.86** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8231.771 | 51.3% | 1 |
| Attention | 6901.458 | 43.0% | 1 |
| MoE 计算 | 687.732 | 4.3% | 1 |
| GEMM | 145.068 | 0.9% | 4 |
| Elementwise / Norm | 85.398 | 0.5% | 3 |
| **合计** | **16051.427** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3830.267 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1069376.0** |
| prefill tokens/s(单 prefill worker) | 1069376.0 |
| seq/s(请求速率) | 33.418 |
| seq/s/gpu | 0.5220 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.522 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 2.09 |
| 激活 activations | 58.96 |
| NCCL / 其他       | 4.20 |
| **合计**          | **74.98** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 3830.267 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3796.171 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 397.307 ms |
| MFU(Σ sol_math / 每步实测) | 99.11% |
| MBU(Σ sol_mem / 每步实测)  | 10.37% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.98** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2583.906 | 67.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145 | 23.0% | 1 |
| MoE 计算 | 275.093 | 7.2% | 1 |
| GEMM | 58.027 | 1.5% | 4 |
| Elementwise / Norm | 34.095 | 0.9% | 3 |
| **合计** | **3830.267** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 28362.967 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 28329.703 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 453.459 ms |
| MFU(Σ sol_math / 每步实测) | 99.88% |
| MBU(Σ sol_mem / 每步实测)  | 1.60% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 21823.531 | 76.9% | 1 |
| MoE 计算 | 4646.835 | 16.4% | 1 |
| GEMM | 980.192 | 3.5% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145 | 3.1% | 1 |
| Elementwise / Norm | 33.264 | 0.1% | 3 |
| **合计** | **28362.967** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3719.227 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1101312.0** |
| prefill tokens/s(单 prefill worker) | 1101312.0 |
| seq/s(请求速率) | 34.416 |
| seq/s/gpu | 0.5380 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.538 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 2.09 |
| 激活 activations | 58.96 |
| NCCL / 其他       | 4.20 |
| **合计**          | **74.98** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 3719.227 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3685.131 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 397.307 ms |
| MFU(Σ sol_math / 每步实测) | 99.08% |
| MBU(Σ sol_mem / 每步实测)  | 10.68% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.98** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2583.906 | 69.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145 | 23.6% | 1 |
| MoE 计算 | 183.395 | 4.9% | 1 |
| GEMM | 38.685 | 1.0% | 4 |
| Elementwise / Norm | 34.095 | 0.9% | 3 |
| **合计** | **3719.227** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 21110.978 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 21085.246 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 350.789 ms |
| MFU(Σ sol_math / 每步实测) | 99.88% |
| MBU(Σ sol_mem / 每步实测)  | 1.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 15910.751 | 75.4% | 1 |
| MoE 计算 | 3387.841 | 16.0% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1072.031 | 5.1% | 1 |
| GEMM | 714.623 | 3.4% | 4 |
| Elementwise / Norm | 25.732 | 0.1% | 3 |
| **合计** | **21110.978** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 26553.375 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 26418.077 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1844.426 ms |
| MFU(Σ sol_math / 每步实测) | 99.49% |
| MBU(Σ sol_mem / 每步实测)  | 6.95% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14110.735 | 53.1% | 1 |
| Attention | 9787.523 | 36.9% | 1 |
| MoE 计算 | 2080.882 | 7.8% | 1 |
| GEMM | 438.936 | 1.7% | 4 |
| Elementwise / Norm | 135.298 | 0.5% | 3 |
| **合计** | **26553.375** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 17008.698 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 16932.931 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 914.627 ms |
| MFU(Σ sol_math / 每步实测) | 99.55% |
| MBU(Σ sol_mem / 每步实测)  | 5.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.86** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8231.771 | 48.4% | 1 |
| Attention | 7708.550 | 45.3% | 1 |
| MoE 计算 | 819.704 | 4.8% | 1 |
| GEMM | 172.906 | 1.0% | 4 |
| Elementwise / Norm | 75.767 | 0.4% | 3 |
| **合计** | **17008.698** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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

## TTFT SLO 扫描:`ppu_m530` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 15871.445 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15814.620 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 668.340 ms |
| MFU(Σ sol_math / 每步实测) | 99.64% |
| MBU(Σ sol_mem / 每步实测)  | 4.21% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **44.46** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 13129.604 | 82.7% | 1 |
| MoE 计算 | 1400.675 | 8.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 988.886 | 6.2% | 1 |
| GEMM | 295.455 | 1.9% | 4 |
| Elementwise / Norm | 56.825 | 0.4% | 3 |
| **合计** | **15871.445** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 21638.076 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 21536.603 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1224.947 ms |
| MFU(Σ sol_math / 每步实测) | 99.53% |
| MBU(Σ sol_mem / 每步实测)  | 5.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.86** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 11787.892 | 54.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8231.771 | 38.0% | 1 |
| MoE 计算 | 1252.699 | 5.8% | 1 |
| GEMM | 264.241 | 1.2% | 4 |
| Elementwise / Norm | 101.474 | 0.5% | 3 |
| **合计** | **21638.076** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 9321.388 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9281.276 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 471.770 ms |
| MFU(Σ sol_math / 每步实测) | 99.57% |
| MBU(Σ sol_mem / 每步实测)  | 5.06% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **44.46** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 7782.849 | 83.5% | 1 |
| MoE 计算 | 828.592 | 8.9% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 495.053 | 5.3% | 1 |
| GEMM | 174.781 | 1.9% | 4 |
| Elementwise / Norm | 40.112 | 0.4% | 3 |
| **合计** | **9321.388** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 32960.397 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 32802.549 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2151.830 ms |
| MFU(Σ sol_math / 每步实测) | 99.52% |
| MBU(Σ sol_mem / 每步实测)  | 6.53% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 15803.877 | 47.9% | 1 |
| Attention | 13514.153 | 41.0% | 1 |
| MoE 计算 | 2877.538 | 8.7% | 1 |
| GEMM | 606.981 | 1.8% | 4 |
| Elementwise / Norm | 157.848 | 0.5% | 3 |
| **合计** | **32960.397** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 10055.485 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 10015.373 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 471.770 ms |
| MFU(Σ sol_math / 每步实测) | 99.60% |
| MBU(Σ sol_mem / 每步实测)  | 4.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **44.46** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 8433.114 | 83.9% | 1 |
| MoE 计算 | 897.822 | 8.9% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 495.053 | 4.9% | 1 |
| GEMM | 189.384 | 1.9% | 4 |
| Elementwise / Norm | 40.112 | 0.4% | 3 |
| **合计** | **10055.485** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 6124.706 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6083.996 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 554.980 ms |
| MFU(Σ sol_math / 每步实测) | 99.34% |
| MBU(Σ sol_mem / 每步实测)  | 9.06% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3265.806 | 53.3% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1976.552 | 32.3% | 1 |
| MoE 计算 | 695.029 | 11.3% | 1 |
| GEMM | 146.608 | 2.4% | 4 |
| Elementwise / Norm | 40.711 | 0.7% | 3 |
| **合计** | **6124.706** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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

# 系统对比总览

## 硬件规格对比

| 指标 | h20_96gb | h20 | b200_sxm | b300_sxm | l20 | h100_sxm | gb200 | gb300 | rtx4090_48gb | h200_sxm | ascend_950pr | h800_sxm | ppu_m530 | rtx4090 | rtx_pro_6000 | mi308x | ppu_m890p | rtx5090 | ppu_m890l | rtx_pro_5000 | mi355x | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 96 GiB | 141 GiB | 180 GiB | 288 GiB | 48 GiB | 80 GiB | 185 GiB | 278 GiB | 48 GiB | 141 GiB | 128 GiB | 80 GiB | 64 GiB | 24 GiB | 96 GiB | 192 GiB | 144 GiB | 32 GiB | 96 GiB | 72 GiB | 288 GiB | h20=1.47×, b200_sxm=1.88×, b300_sxm=3.00×, l20=0.50×, h100_sxm=0.83×, gb200=1.93×, gb300=2.89×, rtx4090_48gb=0.50×, h200_sxm=1.47×, ascend_950pr=1.33×, h800_sxm=0.83×, ppu_m530=0.67×, rtx4090=0.25×, rtx_pro_6000=1.00×, mi308x=2.00×, ppu_m890p=1.50×, rtx5090=0.33×, ppu_m890l=1.00×, rtx_pro_5000=0.75×, mi355x=3.00× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 0.9 TB/s | 3.4 TB/s | 8.0 TB/s | 8.0 TB/s | 1.0 TB/s | 4.8 TB/s | 1.6 TB/s | 3.4 TB/s | 2.4 TB/s | 1.0 TB/s | 1.6 TB/s | 5.3 TB/s | 3.4 TB/s | 1.8 TB/s | 3.4 TB/s | 1.3 TB/s | 8.0 TB/s | h20=1.00×, b200_sxm=1.95×, b300_sxm=1.95×, l20=0.21×, h100_sxm=0.82×, gb200=1.95×, gb300=1.95×, rtx4090_48gb=0.25×, h200_sxm=1.17×, ascend_950pr=0.39×, h800_sxm=0.82×, ppu_m530=0.59×, rtx4090=0.25×, rtx_pro_6000=0.39×, mi308x=1.29×, ppu_m890p=0.83×, rtx5090=0.44×, ppu_m890l=0.83×, rtx_pro_5000=0.33×, mi355x=1.95× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 239 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 330 TFLOPS | 989 TFLOPS | 425 TFLOPS | 989 TFLOPS | 246 TFLOPS | 330 TFLOPS | 468 TFLOPS | 203 TFLOPS | 415 TFLOPS | 419 TFLOPS | 383 TFLOPS | 274 TFLOPS | 2517 TFLOPS | h20=1.00×, b200_sxm=15.20×, b300_sxm=15.20×, l20=1.61×, h100_sxm=6.68×, gb200=16.89×, gb300=16.89×, rtx4090_48gb=2.23×, h200_sxm=6.68×, ascend_950pr=2.87×, h800_sxm=6.68×, ppu_m530=1.66×, rtx4090=2.23×, rtx_pro_6000=3.16×, mi308x=1.37×, ppu_m890p=2.80×, rtx5090=2.83×, ppu_m890l=2.59×, rtx_pro_5000=1.85×, mi355x=17.00× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 478 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 661 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 1979 TFLOPS | 491 TFLOPS | 661 TFLOPS | 1000 TFLOPS | 406 TFLOPS | 830 TFLOPS | 838 TFLOPS | 766 TFLOPS | 549 TFLOPS | 5033 TFLOPS | h20=1.00×, b200_sxm=15.20×, b300_sxm=15.20×, l20=1.61×, h100_sxm=6.68×, gb200=16.89×, gb300=16.89×, rtx4090_48gb=2.23×, h200_sxm=6.68×, ascend_950pr=2.70×, h800_sxm=6.69×, ppu_m530=1.66×, rtx4090=2.23×, rtx_pro_6000=3.38×, mi308x=1.37×, ppu_m890p=2.80×, rtx5090=2.83×, ppu_m890l=2.59×, rtx_pro_5000=1.85×, mi355x=17.00× |
| FP4 TFLOPS | — | — | 9000 TFLOPS | 13125 TFLOPS | — | — | 10000 TFLOPS | 15000 TFLOPS | — | — | 1600 TFLOPS | — | 982 TFLOPS | — | 2000 TFLOPS | — | 1660 TFLOPS | 1678 TFLOPS | 1532 TFLOPS | 1098 TFLOPS | 10066 TFLOPS | h20=—, b200_sxm=—, b300_sxm=—, l20=—, h100_sxm=—, gb200=—, gb300=—, rtx4090_48gb=—, h200_sxm=—, ascend_950pr=—, h800_sxm=—, ppu_m530=—, rtx4090=—, rtx_pro_6000=—, mi308x=—, ppu_m890p=—, rtx5090=—, ppu_m890l=—, rtx_pro_5000=—, mi355x=— |
| TDP | 500 W | 400 W | 1000 W | 1400 W | 275 W | 700 W | 1200 W | 1400 W | 450 W | 700 W | 600 W | 700 W | 450 W | 450 W | 600 W | 650 W | 1000 W | 575 W | 850 W | 250 W | 750 W | h20=0.80×, b200_sxm=2.00×, b300_sxm=2.80×, l20=0.55×, h100_sxm=1.40×, gb200=2.40×, gb300=2.80×, rtx4090_48gb=0.90×, h200_sxm=1.40×, ascend_950pr=1.20×, h800_sxm=1.40×, ppu_m530=0.90×, rtx4090=0.90×, rtx_pro_6000=1.20×, mi308x=1.30×, ppu_m890p=2.00×, rtx5090=1.15×, ppu_m890l=1.70×, rtx_pro_5000=0.50×, mi355x=1.50× |
| SM 架构版本 | 90 | 90 | 100 | 103 | 89 | 90 | 100 | 103 | 89 | 90 | 0 | 90 | 0 | 89 | 100 | 0 | 0 | 100 | 0 | 100 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 8 | 64 | 8 | 8 | 8 | 64 | 8 | 64 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 25 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 28 GB/s | 450 GB/s | 150 GB/s | 200 GB/s | 400 GB/s | 28 GB/s | 48 GB/s | 448 GB/s | 800 GB/s | 48 GB/s | 800 GB/s | 48 GB/s | 538 GB/s | h20=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, l20=0.06×, h100_sxm=1.00×, gb200=2.00×, gb300=2.00×, rtx4090_48gb=0.06×, h200_sxm=1.00×, ascend_950pr=0.33×, h800_sxm=0.44×, ppu_m530=0.89×, rtx4090=0.06×, rtx_pro_6000=0.11×, mi308x=1.00×, ppu_m890p=1.78×, rtx5090=0.11×, ppu_m890l=1.78×, rtx_pro_5000=0.11×, mi355x=1.19× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 100 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | h20=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, l20=1.00×, h100_sxm=1.00×, gb200=18.00×, gb300=18.00×, rtx4090_48gb=1.00×, h200_sxm=1.00×, ascend_950pr=1.00×, h800_sxm=1.00×, ppu_m530=8.00×, rtx4090=1.00×, rtx_pro_6000=1.00×, mi308x=1.00×, ppu_m890p=16.00×, rtx5090=1.00×, ppu_m890l=16.00×, rtx_pro_5000=1.00×, mi355x=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | pcie | nvswitch | nvswitch | nvswitch | pcie | nvswitch | fullmesh | nvswitch | icn_switch | pcie | pcie | fullmesh | icn_switch | pcie | icn_switch | pcie | fullmesh | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | h20=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, l20=0.50×, h100_sxm=1.00×, gb200=1.00×, gb300=1.00×, rtx4090_48gb=0.50×, h200_sxm=1.00×, ascend_950pr=1.00×, h800_sxm=1.00×, ppu_m530=2.00×, rtx4090=0.50×, rtx_pro_6000=1.00×, mi308x=1.00×, ppu_m890p=2.00×, rtx5090=1.00×, ppu_m890l=2.00×, rtx_pro_5000=1.00×, mi355x=1.00× |

## 端到端对比

| 指标 | h20_96gb | h20 | b200_sxm | b300_sxm | l20 | h100_sxm | gb200 | gb300 | rtx4090_48gb | h200_sxm | ascend_950pr | h800_sxm | ppu_m530 | rtx4090 | rtx_pro_6000 | mi308x | ppu_m890p | rtx5090 | ppu_m890l | rtx_pro_5000 | mi355x | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 64 | 8 | 8 | 4 | 8 | 64 | 8 | 8 | 8 | 64 | 8 | 64 | 8 | 8 | — |
| TTFT | 91299.381 ms | 91299.381 ms | 6428.625 ms | 6312.298 ms | 87329.828 ms | 15228.195 ms | 5877.087 ms | 5766.047 ms | 68611.744 ms | 15203.599 ms | 35889.576 ms | 17422.157 ms | 52542.691 ms | 68611.744 ms | 43035.503 ms | 67427.883 ms | 30971.799 ms | 46228.708 ms | 33470.196 ms | 61950.301 ms | 6751.450 ms | h20=1.00×, b200_sxm=0.07×, b300_sxm=0.07×, l20=0.96×, h100_sxm=0.17×, gb200=0.06×, gb300=0.06×, rtx4090_48gb=0.75×, h200_sxm=0.17×, ascend_950pr=0.39×, h800_sxm=0.19×, ppu_m530=0.58×, rtx4090=0.75×, rtx_pro_6000=0.47×, mi308x=0.74×, ppu_m890p=0.34×, rtx5090=0.51×, ppu_m890l=0.37×, rtx_pro_5000=0.68×, mi355x=0.07×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20=—, b200_sxm=—, b300_sxm=—, l20=—, h100_sxm=—, gb200=—, gb300=—, rtx4090_48gb=—, h200_sxm=—, ascend_950pr=—, h800_sxm=—, ppu_m530=—, rtx4090=—, rtx_pro_6000=—, mi308x=—, ppu_m890p=—, rtx5090=—, ppu_m890l=—, rtx_pro_5000=—, mi355x=—  (越低越好) |
| tokens/s/gpu | 0.011 | 0.011 | 0.156 | 0.158 | 0.011 | 0.066 | 0.170 | 0.173 | 0.015 | 0.066 | 0.028 | 0.057 | 0.019 | 0.015 | 0.023 | 0.015 | 0.032 | 0.022 | 0.030 | 0.016 | 0.148 | h20=1.00×, b200_sxm=14.18×, b300_sxm=14.36×, l20=1.00×, h100_sxm=6.00×, gb200=15.45×, gb300=15.73×, rtx4090_48gb=1.36×, h200_sxm=6.00×, ascend_950pr=2.55×, h800_sxm=5.18×, ppu_m530=1.73×, rtx4090=1.36×, rtx_pro_6000=2.09×, mi308x=1.36×, ppu_m890p=2.91×, rtx5090=2.00×, ppu_m890l=2.73×, rtx_pro_5000=1.45×, mi355x=13.45×  (越高越好) |
| Σ sol_math(SDK 口径) | 91232.854 ms | 91232.854 ms | 6394.530 ms | 6278.203 ms | 87014.132 ms | 15146.773 ms | 5842.992 ms | 5731.952 ms | 68341.148 ms | 15146.773 ms | 35719.101 ms | 17340.736 ms | 52429.040 ms | 68341.148 ms | 42864.707 ms | 67376.419 ms | 30891.575 ms | 46077.174 ms | 33389.972 ms | 61747.354 ms | 6717.355 ms | h20=1.00×, b200_sxm=0.07×, b300_sxm=0.07×, l20=0.95×, h100_sxm=0.17×, gb200=0.06×, gb300=0.06×, rtx4090_48gb=0.75×, h200_sxm=0.17×, ascend_950pr=0.39×, h800_sxm=0.19×, ppu_m530=0.57×, rtx4090=0.75×, rtx_pro_6000=0.47×, mi308x=0.74×, ppu_m890p=0.34×, rtx5090=0.51×, ppu_m890l=0.37×, rtx_pro_5000=0.68×, mi355x=0.07×  (越低越好) |
| Σ sol_mem(SDK 口径) | 879.728 ms | 879.728 ms | 402.596 ms | 402.596 ms | 4174.633 ms | 1076.682 ms | 397.307 ms | 397.307 ms | 3578.257 ms | 751.434 ms | 2043.204 ms | 1076.682 ms | 1324.358 ms | 3578.257 ms | 2016.763 ms | 680.544 ms | 934.841 ms | 1789.317 ms | 934.841 ms | 2396.407 ms | 402.596 ms | h20=1.00×, b200_sxm=0.46×, b300_sxm=0.46×, l20=4.75×, h100_sxm=1.22×, gb200=0.45×, gb300=0.45×, rtx4090_48gb=4.07×, h200_sxm=0.85×, ascend_950pr=2.32×, h800_sxm=1.22×, ppu_m530=1.51×, rtx4090=4.07×, rtx_pro_6000=2.29×, mi308x=0.77×, ppu_m890p=1.06×, rtx5090=2.03×, ppu_m890l=1.06×, rtx_pro_5000=2.72×, mi355x=0.46×  (越低越好) |
| MFU | 99.93 % | 99.93 % | 99.47 % | 99.46 % | 99.64 % | 99.47 % | 99.42 % | 99.41 % | 99.61 % | 99.63 % | 99.52 % | 99.53 % | 99.78 % | 99.61 % | 99.60 % | 99.92 % | 99.74 % | 99.67 % | 99.76 % | 99.67 % | 99.49 % | h20=1.00×, b200_sxm=1.00×, b300_sxm=1.00×, l20=1.00×, h100_sxm=1.00×, gb200=0.99×, gb300=0.99×, rtx4090_48gb=1.00×, h200_sxm=1.00×, ascend_950pr=1.00×, h800_sxm=1.00×, ppu_m530=1.00×, rtx4090=1.00×, rtx_pro_6000=1.00×, mi308x=1.00×, ppu_m890p=1.00×, rtx5090=1.00×, ppu_m890l=1.00×, rtx_pro_5000=1.00×, mi355x=1.00×  (越高越好) |
| MBU | 0.96 % | 0.96 % | 6.26 % | 6.38 % | 4.78 % | 7.07 % | 6.76 % | 6.89 % | 5.22 % | 4.94 % | 5.69 % | 6.18 % | 2.52 % | 5.22 % | 4.69 % | 1.01 % | 3.02 % | 3.87 % | 2.79 % | 3.87 % | 5.96 % | h20=1.00×, b200_sxm=6.50×, b300_sxm=6.62×, l20=4.96×, h100_sxm=7.34×, gb200=7.02×, gb300=7.15×, rtx4090_48gb=5.41×, h200_sxm=5.13×, ascend_950pr=5.91×, h800_sxm=6.41×, ppu_m530=2.62×, rtx4090=5.41×, rtx_pro_6000=4.86×, mi308x=1.05×, ppu_m890p=3.13×, rtx5090=4.02×, ppu_m890l=2.90×, rtx_pro_5000=4.01×, mi355x=6.19×  (越高越好) |
| 显存合计 / 容量 | 151.3 / 96 GiB (❌ OOM) | 151.3 / 141 GiB (❌ OOM) | 114.4 / 180 GiB (✅) | 114.4 / 288 GiB (✅) | 151.3 / 48 GiB (❌ OOM) | 151.3 / 80 GiB (❌ OOM) | 75.0 / 185 GiB (✅) | 75.0 / 278 GiB (✅) | 151.3 / 48 GiB (❌ OOM) | 151.3 / 141 GiB (❌ OOM) | 159.4 / 128 GiB (❌ OOM) | 151.3 / 80 GiB (❌ OOM) | 75.0 / 64 GiB (❌ OOM) | 151.3 / 24 GiB (❌ OOM) | 114.4 / 96 GiB (❌ OOM) | 151.3 / 192 GiB (✅) | 75.0 / 144 GiB (✅) | 114.4 / 32 GiB (❌ OOM) | 75.0 / 96 GiB (✅) | 114.4 / 72 GiB (❌ OOM) | 114.4 / 288 GiB (✅) | — |

## 大类耗时对比

| 算子大类 | h20_96gb | h20 | b200_sxm | b300_sxm | l20 | h100_sxm | gb200 | gb300 | rtx4090_48gb | h200_sxm | ascend_950pr | h800_sxm | ppu_m530 | rtx4090 | rtx_pro_6000 | mi308x | ppu_m890p | rtx5090 | ppu_m890l | rtx_pro_5000 | mi355x | 差值(vs h20_96gb) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 78221.729 ms | 78221.729 ms | 5145.252 ms | 5145.252 ms | 48438.560 ms | 11705.577 ms | 4630.726 ms | 4630.726 ms | 35081.260 ms | 11705.577 ms | 27239.567 ms | 11705.577 ms | 47060.227 ms | 35081.260 ms | 24736.786 ms | 57028.650 ms | 27895.942 ms | 27629.632 ms | 30226.673 ms | 42251.153 ms | 4600.181 ms | 0.000 ms | 1.00× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1757.071 ms | 1757.071 ms | 879.145 ms | 879.145 ms | 31606.534 ms | 1757.071 ms | 879.145 ms | 879.145 ms | 28220.251 ms | 1757.071 ms | 6397.534 ms | 3951.884 ms | 1976.552 ms | 28220.251 ms | 16462.321 ms | 2142.843 ms | 988.886 ms | 16462.321 ms | 988.886 ms | 16462.321 ms | 1786.238 ms | 0.000 ms | 1.00× |
| MoE 计算 | 9293.671 ms | 9293.671 ms | 305.659 ms | 209.594 ms | 5755.076 ms | 1390.762 ms | 275.093 ms | 183.395 ms | 4161.765 ms | 1390.762 ms | 1719.329 ms | 1390.059 ms | 2801.351 ms | 4161.765 ms | 1375.463 ms | 6775.681 ms | 1657.185 ms | 1639.408 ms | 1795.644 ms | 2505.398 ms | 273.289 ms | 0.000 ms | 1.00× |
| GEMM | 1960.384 ms | 1960.384 ms | 64.475 ms | 44.211 ms | 1213.961 ms | 293.364 ms | 58.027 ms | 38.685 ms | 877.872 ms | 293.364 ms | 362.671 ms | 293.216 ms | 590.910 ms | 877.872 ms | 290.137 ms | 1429.245 ms | 349.562 ms | 345.813 ms | 378.769 ms | 528.482 ms | 57.647 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 66.527 ms | 66.527 ms | 34.095 ms | 34.095 ms | 315.695 ms | 81.421 ms | 34.095 ms | 34.095 ms | 270.596 ms | 56.825 ms | 170.476 ms | 81.421 ms | 113.650 ms | 270.596 ms | 170.796 ms | 51.464 ms | 80.224 ms | 151.534 ms | 80.224 ms | 202.947 ms | 34.095 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **0.0**,`h20` = **0.0**,后者高 **1.00×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TTFT?

| 算子大类 | `h20_96gb` ms(占比) | `h20` ms(占比) |
|---|---|---|
| Attention | 78221.729  (85.7%) | 78221.729  (85.7%) |
| MoE 计算 | 9293.671  (10.2%) | 9293.671  (10.2%) |
| GEMM | 1960.384  (2.1%) | 1960.384  (2.1%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1757.071  (1.9%) | 1757.071  (1.9%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **78221.73 ms**,占 86%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 78221.73 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20_96gb` 耗 **9293.67 ms**,占 10%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 9293.67 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 91299.381 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 91232.854 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 879.728 ms |
| MFU(Σ sol_math / 每步实测) | 99.93% |
| MBU(Σ sol_mem / 每步实测)  | 0.96% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 78221.729 | 85.7% | 1 |
| MoE 计算 | 9293.671 | 10.2% | 1 |
| GEMM | 1960.384 | 2.1% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1757.071 | 1.9% | 1 |
| Elementwise / Norm | 66.527 | 0.1% | 3 |
| **合计** | **91299.381** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 91299.381 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 91232.854 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 879.728 ms |
| MFU(Σ sol_math / 每步实测) | 99.93% |
| MBU(Σ sol_mem / 每步实测)  | 0.96% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 78221.729 | 85.7% | 1 |
| MoE 计算 | 9293.671 | 10.2% | 1 |
| GEMM | 1960.384 | 2.1% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1757.071 | 1.9% | 1 |
| Elementwise / Norm | 66.527 | 0.1% | 3 |
| **合计** | **91299.381** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 6428.625 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6394.530 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 402.596 ms |
| MFU(Σ sol_math / 每步实测) | 99.47% |
| MBU(Σ sol_mem / 每步实测)  | 6.26% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 5145.252 | 80.0% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145 | 13.7% | 1 |
| MoE 计算 | 305.659 | 4.8% | 1 |
| GEMM | 64.475 | 1.0% | 4 |
| Elementwise / Norm | 34.095 | 0.5% | 3 |
| **合计** | **6428.625** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 6312.298 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6278.203 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 402.596 ms |
| MFU(Σ sol_math / 每步实测) | 99.46% |
| MBU(Σ sol_mem / 每步实测)  | 6.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 5145.252 | 81.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145 | 13.9% | 1 |
| MoE 计算 | 209.594 | 3.3% | 1 |
| GEMM | 44.211 | 0.7% | 4 |
| Elementwise / Norm | 34.095 | 0.5% | 3 |
| **合计** | **6312.298** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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

## TTFT SLO 扫描:`l20` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 87329.828 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 87014.132 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 4174.633 ms |
| MFU(Σ sol_math / 每步实测) | 99.64% |
| MBU(Σ sol_mem / 每步实测)  | 4.78% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 48438.560 | 55.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 31606.534 | 36.2% | 1 |
| MoE 计算 | 5755.076 | 6.6% | 1 |
| GEMM | 1213.961 | 1.4% | 4 |
| Elementwise / Norm | 315.695 | 0.4% | 3 |
| **合计** | **87329.828** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 15228.195 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15146.773 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1076.682 ms |
| MFU(Σ sol_math / 每步实测) | 99.47% |
| MBU(Σ sol_mem / 每步实测)  | 7.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 11705.577 | 76.9% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1757.071 | 11.5% | 1 |
| MoE 计算 | 1390.762 | 9.1% | 1 |
| GEMM | 293.364 | 1.9% | 4 |
| Elementwise / Norm | 81.421 | 0.5% | 3 |
| **合计** | **15228.195** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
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
| TTFT(单请求 prefill) | 5877.087 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5842.992 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 397.307 ms |
| MFU(Σ sol_math / 每步实测) | 99.42% |
| MBU(Σ sol_mem / 每步实测)  | 6.76% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.98** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 4630.726 | 78.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145 | 15.0% | 1 |
| MoE 计算 | 275.093 | 4.7% | 1 |
| GEMM | 58.027 | 1.0% | 4 |
| Elementwise / Norm | 34.095 | 0.6% | 3 |
| **合计** | **5877.087** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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

## TTFT SLO 扫描:`gb300` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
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
| TTFT(单请求 prefill) | 5766.047 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5731.952 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 397.307 ms |
| MFU(Σ sol_math / 每步实测) | 99.41% |
| MBU(Σ sol_mem / 每步实测)  | 6.89% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.98** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 4630.726 | 80.3% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145 | 15.2% | 1 |
| MoE 计算 | 183.395 | 3.2% | 1 |
| GEMM | 38.685 | 0.7% | 4 |
| Elementwise / Norm | 34.095 | 0.6% | 3 |
| **合计** | **5766.047** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 68611.744 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 68341.148 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 3578.257 ms |
| MFU(Σ sol_math / 每步实测) | 99.61% |
| MBU(Σ sol_mem / 每步实测)  | 5.22% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 35081.260 | 51.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 28220.251 | 41.1% | 1 |
| MoE 计算 | 4161.765 | 6.1% | 1 |
| GEMM | 877.872 | 1.3% | 4 |
| Elementwise / Norm | 270.596 | 0.4% | 3 |
| **合计** | **68611.744** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 15203.599 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15146.773 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 751.434 ms |
| MFU(Σ sol_math / 每步实测) | 99.63% |
| MBU(Σ sol_mem / 每步实测)  | 4.94% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 11705.577 | 77.0% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1757.071 | 11.6% | 1 |
| MoE 计算 | 1390.762 | 9.1% | 1 |
| GEMM | 293.364 | 1.9% | 4 |
| Elementwise / Norm | 56.825 | 0.4% | 3 |
| **合计** | **15203.599** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 35889.576 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 35719.101 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2043.204 ms |
| MFU(Σ sol_math / 每步实测) | 99.52% |
| MBU(Σ sol_mem / 每步实测)  | 5.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 94.17 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **159.43** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27239.567 | 75.9% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6397.534 | 17.8% | 1 |
| MoE 计算 | 1719.329 | 4.8% | 1 |
| GEMM | 362.671 | 1.0% | 4 |
| Elementwise / Norm | 170.476 | 0.5% | 3 |
| **合计** | **35889.576** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 17422.157 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 17340.736 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1076.682 ms |
| MFU(Σ sol_math / 每步实测) | 99.53% |
| MBU(Σ sol_mem / 每步实测)  | 6.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 11705.577 | 67.2% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3951.884 | 22.7% | 1 |
| MoE 计算 | 1390.059 | 8.0% | 1 |
| GEMM | 293.216 | 1.7% | 4 |
| Elementwise / Norm | 81.421 | 0.5% | 3 |
| **合计** | **17422.157** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 52542.691 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 52429.040 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1324.358 ms |
| MFU(Σ sol_math / 每步实测) | 99.78% |
| MBU(Σ sol_mem / 每步实测)  | 2.52% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.98** / 64.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 47060.227 | 89.6% | 1 |
| MoE 计算 | 2801.351 | 5.3% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1976.552 | 3.8% | 1 |
| GEMM | 590.910 | 1.1% | 4 |
| Elementwise / Norm | 113.650 | 0.2% | 3 |
| **合计** | **52542.691** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 68611.744 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 68341.148 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 3578.257 ms |
| MFU(Σ sol_math / 每步实测) | 99.61% |
| MBU(Σ sol_mem / 每步实测)  | 5.22% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 35081.260 | 51.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 28220.251 | 41.1% | 1 |
| MoE 计算 | 4161.765 | 6.1% | 1 |
| GEMM | 877.872 | 1.3% | 4 |
| Elementwise / Norm | 270.596 | 0.4% | 3 |
| **合计** | **68611.744** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 43035.503 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 42864.707 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2016.763 ms |
| MFU(Σ sol_math / 每步实测) | 99.60% |
| MBU(Σ sol_mem / 每步实测)  | 4.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 24736.786 | 57.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 16462.321 | 38.3% | 1 |
| MoE 计算 | 1375.463 | 3.2% | 1 |
| GEMM | 290.137 | 0.7% | 4 |
| Elementwise / Norm | 170.796 | 0.4% | 3 |
| **合计** | **43035.503** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 67427.883 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 67376.419 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 680.544 ms |
| MFU(Σ sol_math / 每步实测) | 99.92% |
| MBU(Σ sol_mem / 每步实测)  | 1.01% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 57028.650 | 84.6% | 1 |
| MoE 计算 | 6775.681 | 10.0% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2142.843 | 3.2% | 1 |
| GEMM | 1429.245 | 2.1% | 4 |
| Elementwise / Norm | 51.464 | 0.1% | 3 |
| **合计** | **67427.883** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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

## TTFT SLO 扫描:`ppu_m890p` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 30971.799 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 30891.575 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 934.841 ms |
| MFU(Σ sol_math / 每步实测) | 99.74% |
| MBU(Σ sol_mem / 每步实测)  | 3.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.98** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27895.942 | 90.1% | 1 |
| MoE 计算 | 1657.185 | 5.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 988.886 | 3.2% | 1 |
| GEMM | 349.562 | 1.1% | 4 |
| Elementwise / Norm | 80.224 | 0.3% | 3 |
| **合计** | **30971.799** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 46228.708 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 46077.174 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1789.317 ms |
| MFU(Σ sol_math / 每步实测) | 99.67% |
| MBU(Σ sol_mem / 每步实测)  | 3.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27629.632 | 59.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 16462.321 | 35.6% | 1 |
| MoE 计算 | 1639.408 | 3.5% | 1 |
| GEMM | 345.813 | 0.7% | 4 |
| Elementwise / Norm | 151.534 | 0.3% | 3 |
| **合计** | **46228.708** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 33470.196 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 33389.972 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 934.841 ms |
| MFU(Σ sol_math / 每步实测) | 99.76% |
| MBU(Σ sol_mem / 每步实测)  | 2.79% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.98** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 30226.673 | 90.3% | 1 |
| MoE 计算 | 1795.644 | 5.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 988.886 | 3.0% | 1 |
| GEMM | 378.769 | 1.1% | 4 |
| Elementwise / Norm | 80.224 | 0.2% | 3 |
| **合计** | **33470.196** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 61950.301 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 61747.354 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2396.407 ms |
| MFU(Σ sol_math / 每步实测) | 99.67% |
| MBU(Σ sol_mem / 每步实测)  | 3.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 42251.153 | 68.2% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 16462.321 | 26.6% | 1 |
| MoE 计算 | 2505.398 | 4.0% | 1 |
| GEMM | 528.482 | 0.9% | 4 |
| Elementwise / Norm | 202.947 | 0.3% | 3 |
| **合计** | **61950.301** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 6751.450 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6717.355 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 402.596 ms |
| MFU(Σ sol_math / 每步实测) | 99.49% |
| MBU(Σ sol_mem / 每步实测)  | 5.96% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 4600.181 | 68.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1786.238 | 26.5% | 1 |
| MoE 计算 | 273.289 | 4.0% | 1 |
| GEMM | 57.647 | 0.9% | 4 |
| Elementwise / Norm | 34.095 | 0.5% | 3 |
| **合计** | **6751.450** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h20_96gb | b200_sxm | h200_sxm | gb300 | gb200 | ascend_950pr | h800_sxm | mi355x | rtx5090 | ppu_m890p | h100_sxm | b300_sxm | rtx4090_48gb | rtx_pro_5000 | ppu_m890l | l20 | mi308x | rtx4090 | ppu_m530 | rtx_pro_6000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 180 GiB | 141 GiB | 278 GiB | 185 GiB | 128 GiB | 80 GiB | 288 GiB | 32 GiB | 144 GiB | 80 GiB | 288 GiB | 48 GiB | 72 GiB | 96 GiB | 48 GiB | 192 GiB | 24 GiB | 64 GiB | 96 GiB | h20_96gb=0.68×, b200_sxm=1.28×, h200_sxm=1.00×, gb300=1.97×, gb200=1.31×, ascend_950pr=0.91×, h800_sxm=0.57×, mi355x=2.04×, rtx5090=0.23×, ppu_m890p=1.02×, h100_sxm=0.57×, b300_sxm=2.04×, rtx4090_48gb=0.34×, rtx_pro_5000=0.51×, ppu_m890l=0.68×, l20=0.34×, mi308x=1.36×, rtx4090=0.17×, ppu_m530=0.45×, rtx_pro_6000=0.68× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 4.8 TB/s | 8.0 TB/s | 8.0 TB/s | 1.6 TB/s | 3.4 TB/s | 8.0 TB/s | 1.8 TB/s | 3.4 TB/s | 3.4 TB/s | 8.0 TB/s | 1.0 TB/s | 1.3 TB/s | 3.4 TB/s | 0.9 TB/s | 5.3 TB/s | 1.0 TB/s | 2.4 TB/s | 1.6 TB/s | h20_96gb=1.00×, b200_sxm=1.95×, h200_sxm=1.17×, gb300=1.95×, gb200=1.95×, ascend_950pr=0.39×, h800_sxm=0.82×, mi355x=1.95×, rtx5090=0.44×, ppu_m890p=0.83×, h100_sxm=0.82×, b300_sxm=1.95×, rtx4090_48gb=0.25×, rtx_pro_5000=0.33×, ppu_m890l=0.83×, l20=0.21×, mi308x=1.29×, rtx4090=0.25×, ppu_m530=0.59×, rtx_pro_6000=0.39× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 425 TFLOPS | 989 TFLOPS | 2517 TFLOPS | 419 TFLOPS | 415 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 330 TFLOPS | 274 TFLOPS | 383 TFLOPS | 239 TFLOPS | 203 TFLOPS | 330 TFLOPS | 246 TFLOPS | 468 TFLOPS | h20_96gb=1.00×, b200_sxm=15.20×, h200_sxm=6.68×, gb300=16.89×, gb200=16.89×, ascend_950pr=2.87×, h800_sxm=6.68×, mi355x=17.00×, rtx5090=2.83×, ppu_m890p=2.80×, h100_sxm=6.68×, b300_sxm=15.20×, rtx4090_48gb=2.23×, rtx_pro_5000=1.85×, ppu_m890l=2.59×, l20=1.61×, mi308x=1.37×, rtx4090=2.23×, ppu_m530=1.66×, rtx_pro_6000=3.16× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 800 TFLOPS | 1979 TFLOPS | 5033 TFLOPS | 838 TFLOPS | 830 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 661 TFLOPS | 549 TFLOPS | 766 TFLOPS | 478 TFLOPS | 406 TFLOPS | 661 TFLOPS | 491 TFLOPS | 1000 TFLOPS | h20_96gb=1.00×, b200_sxm=15.20×, h200_sxm=6.68×, gb300=16.89×, gb200=16.89×, ascend_950pr=2.70×, h800_sxm=6.69×, mi355x=17.00×, rtx5090=2.83×, ppu_m890p=2.80×, h100_sxm=6.68×, b300_sxm=15.20×, rtx4090_48gb=2.23×, rtx_pro_5000=1.85×, ppu_m890l=2.59×, l20=1.61×, mi308x=1.37×, rtx4090=2.23×, ppu_m530=1.66×, rtx_pro_6000=3.38× |
| FP4 TFLOPS | — | — | 9000 TFLOPS | — | 15000 TFLOPS | 10000 TFLOPS | 1600 TFLOPS | — | 10066 TFLOPS | 1678 TFLOPS | 1660 TFLOPS | — | 13125 TFLOPS | — | 1098 TFLOPS | 1532 TFLOPS | — | — | — | 982 TFLOPS | 2000 TFLOPS | h20_96gb=—, b200_sxm=—, h200_sxm=—, gb300=—, gb200=—, ascend_950pr=—, h800_sxm=—, mi355x=—, rtx5090=—, ppu_m890p=—, h100_sxm=—, b300_sxm=—, rtx4090_48gb=—, rtx_pro_5000=—, ppu_m890l=—, l20=—, mi308x=—, rtx4090=—, ppu_m530=—, rtx_pro_6000=— |
| TDP | 400 W | 500 W | 1000 W | 700 W | 1400 W | 1200 W | 600 W | 700 W | 750 W | 575 W | 1000 W | 700 W | 1400 W | 450 W | 250 W | 850 W | 275 W | 650 W | 450 W | 450 W | 600 W | h20_96gb=1.25×, b200_sxm=2.50×, h200_sxm=1.75×, gb300=3.50×, gb200=3.00×, ascend_950pr=1.50×, h800_sxm=1.75×, mi355x=1.88×, rtx5090=1.44×, ppu_m890p=2.50×, h100_sxm=1.75×, b300_sxm=3.50×, rtx4090_48gb=1.12×, rtx_pro_5000=0.62×, ppu_m890l=2.12×, l20=0.69×, mi308x=1.62×, rtx4090=1.12×, ppu_m530=1.12×, rtx_pro_6000=1.50× |
| SM 架构版本 | 90 | 90 | 100 | 90 | 103 | 100 | 0 | 90 | 0 | 100 | 0 | 90 | 103 | 89 | 100 | 0 | 89 | 0 | 89 | 0 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 4 | 4 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 64 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 150 GB/s | 200 GB/s | 538 GB/s | 48 GB/s | 800 GB/s | 450 GB/s | 900 GB/s | 28 GB/s | 48 GB/s | 800 GB/s | 25 GB/s | 448 GB/s | 28 GB/s | 400 GB/s | 48 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, h200_sxm=1.00×, gb300=2.00×, gb200=2.00×, ascend_950pr=0.33×, h800_sxm=0.44×, mi355x=1.19×, rtx5090=0.11×, ppu_m890p=1.78×, h100_sxm=1.00×, b300_sxm=2.00×, rtx4090_48gb=0.06×, rtx_pro_5000=0.11×, ppu_m890l=1.78×, l20=0.06×, mi308x=1.00×, rtx4090=0.06×, ppu_m530=0.89×, rtx_pro_6000=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, h200_sxm=1.00×, gb300=18.00×, gb200=18.00×, ascend_950pr=1.00×, h800_sxm=1.00×, mi355x=1.00×, rtx5090=1.00×, ppu_m890p=16.00×, h100_sxm=1.00×, b300_sxm=2.00×, rtx4090_48gb=1.00×, rtx_pro_5000=1.00×, ppu_m890l=16.00×, l20=1.00×, mi308x=1.00×, rtx4090=1.00×, ppu_m530=8.00×, rtx_pro_6000=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | fullmesh | pcie | icn_switch | nvswitch | nvswitch | pcie | pcie | icn_switch | pcie | fullmesh | pcie | icn_switch | pcie | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, h200_sxm=1.00×, gb300=1.00×, gb200=1.00×, ascend_950pr=1.00×, h800_sxm=1.00×, mi355x=1.00×, rtx5090=1.00×, ppu_m890p=2.00×, h100_sxm=1.00×, b300_sxm=2.00×, rtx4090_48gb=0.50×, rtx_pro_5000=1.00×, ppu_m890l=2.00×, l20=0.50×, mi308x=1.00×, rtx4090=0.50×, ppu_m530=2.00×, rtx_pro_6000=1.00× |

## 端到端对比

| 指标 | h20 | h20_96gb | b200_sxm | h200_sxm | gb300 | gb200 | ascend_950pr | h800_sxm | mi355x | rtx5090 | ppu_m890p | h100_sxm | b300_sxm | rtx4090_48gb | rtx_pro_5000 | ppu_m890l | l20 | mi308x | rtx4090 | ppu_m530 | rtx_pro_6000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **21** | **8** | **23** | **22** | **3** | **1** | **14** | **1** | **6** | **1** | **22** | **1** | **1** | **5** | **1** | **2** | **1** | **3** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 8 | 168 | 64 | 1472 | 1408 | 12 | 8 | 112 | 8 | 384 | 8 | 176 | 8 | 8 | 320 | 8 | 16 | 8 | 192 | 8 | — |
| TTFT | 2501.943 ms | 2501.943 ms | 4897.831 ms | 4517.082 ms | 4886.907 ms | 4865.405 ms | 4386.958 ms | 843.300 ms | 4674.583 ms | 2720.207 ms | 4707.286 ms | 569.015 ms | 4930.989 ms | 4570.790 ms | 3066.953 ms | 4196.566 ms | 5386.586 ms | 3862.703 ms | 4570.790 ms | 4083.480 ms | 2645.142 ms | h20_96gb=1.00×, b200_sxm=1.96×, h200_sxm=1.81×, gb300=1.95×, gb200=1.94×, ascend_950pr=1.75×, h800_sxm=0.34×, mi355x=1.87×, rtx5090=1.09×, ppu_m890p=1.88×, h100_sxm=0.23×, b300_sxm=1.97×, rtx4090_48gb=1.83×, rtx_pro_5000=1.23×, ppu_m890l=1.68×, l20=2.15×, mi308x=1.54×, rtx4090=1.83×, ppu_m530=1.63×, rtx_pro_6000=1.06×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20_96gb=—, b200_sxm=—, h200_sxm=—, gb300=—, gb200=—, ascend_950pr=—, h800_sxm=—, mi355x=—, rtx5090=—, ppu_m890p=—, h100_sxm=—, b300_sxm=—, rtx4090_48gb=—, rtx_pro_5000=—, ppu_m890l=—, l20=—, mi308x=—, rtx4090=—, ppu_m530=—, rtx_pro_6000=—  (越低越好) |
| tokens/s/gpu | 0.400 | 0.400 | 4.288 | 1.771 | 4.706 | 4.522 | 0.684 | 1.186 | 2.995 | 0.368 | 1.275 | 1.757 | 4.462 | 0.219 | 0.326 | 1.191 | 0.186 | 0.518 | 0.219 | 0.735 | 0.378 | h20_96gb=1.00×, b200_sxm=10.72×, h200_sxm=4.43×, gb300=11.77×, gb200=11.30×, ascend_950pr=1.71×, h800_sxm=2.96×, mi355x=7.49×, rtx5090=0.92×, ppu_m890p=3.19×, h100_sxm=4.39×, b300_sxm=11.15×, rtx4090_48gb=0.55×, rtx_pro_5000=0.81×, ppu_m890l=2.98×, l20=0.46×, mi308x=1.29×, rtx4090=0.55×, ppu_m530=1.84×, rtx_pro_6000=0.94×  (越高越好) |
| Σ sol_math(SDK 口径) | 1651.478 ms | 1651.478 ms | 2795.665 ms | 2723.405 ms | 2722.326 ms | 2756.697 ms | 2465.468 ms | 478.616 ms | 2541.924 ms | 1449.811 ms | 2915.401 ms | 341.493 ms | 2768.784 ms | 2455.331 ms | 1671.834 ms | 2606.819 ms | 2930.513 ms | 2515.195 ms | 2455.331 ms | 2518.578 ms | 1398.875 ms | h20_96gb=1.00×, b200_sxm=1.69×, h200_sxm=1.65×, gb300=1.65×, gb200=1.67×, ascend_950pr=1.49×, h800_sxm=0.29×, mi355x=1.54×, rtx5090=0.88×, ppu_m890p=1.77×, h100_sxm=0.21×, b300_sxm=1.68×, rtx4090_48gb=1.49×, rtx_pro_5000=1.01×, ppu_m890l=1.58×, l20=1.77×, mi308x=1.52×, rtx4090=1.49×, ppu_m530=1.53×, rtx_pro_6000=0.85×  (越低越好) |
| Σ sol_mem(SDK 口径) | 80.474 ms | 80.474 ms | 525.600 ms | 387.329 ms | 569.512 ms | 544.911 ms | 444.161 ms | 98.490 ms | 353.395 ms | 149.273 ms | 356.002 ms | 98.490 ms | 550.200 ms | 327.324 ms | 199.919 ms | 298.118 ms | 381.878 ms | 103.473 ms | 327.324 ms | 258.329 ms | 168.248 ms | h20_96gb=1.00×, b200_sxm=6.53×, h200_sxm=4.81×, gb300=7.08×, gb200=6.77×, ascend_950pr=5.52×, h800_sxm=1.22×, mi355x=4.39×, rtx5090=1.85×, ppu_m890p=4.42×, h100_sxm=1.22×, b300_sxm=6.84×, rtx4090_48gb=4.07×, rtx_pro_5000=2.48×, ppu_m890l=3.70×, l20=4.75×, mi308x=1.29×, rtx4090=4.07×, ppu_m530=3.21×, rtx_pro_6000=2.09×  (越低越好) |
| MFU | 66.01 % | 66.01 % | 57.08 % | 60.29 % | 55.71 % | 56.66 % | 56.20 % | 56.76 % | 54.38 % | 53.30 % | 61.93 % | 60.01 % | 56.15 % | 53.72 % | 54.51 % | 62.12 % | 54.40 % | 65.11 % | 53.72 % | 61.68 % | 52.88 % | h20_96gb=1.00×, b200_sxm=0.86×, h200_sxm=0.91×, gb300=0.84×, gb200=0.86×, ascend_950pr=0.85×, h800_sxm=0.86×, mi355x=0.82×, rtx5090=0.81×, ppu_m890p=0.94×, h100_sxm=0.91×, b300_sxm=0.85×, rtx4090_48gb=0.81×, rtx_pro_5000=0.83×, ppu_m890l=0.94×, l20=0.82×, mi308x=0.99×, rtx4090=0.81×, ppu_m530=0.93×, rtx_pro_6000=0.80×  (越高越好) |
| MBU | 3.22 % | 3.22 % | 10.73 % | 8.57 % | 11.65 % | 11.20 % | 10.12 % | 11.68 % | 7.56 % | 5.49 % | 7.56 % | 17.31 % | 11.16 % | 7.16 % | 6.52 % | 7.10 % | 7.09 % | 2.68 % | 7.16 % | 6.33 % | 6.36 % | h20_96gb=1.00×, b200_sxm=3.34×, h200_sxm=2.67×, gb300=3.62×, gb200=3.48×, ascend_950pr=3.15×, h800_sxm=3.63×, mi355x=2.35×, rtx5090=1.71×, ppu_m890p=2.35×, h100_sxm=5.38×, b300_sxm=3.47×, rtx4090_48gb=2.23×, rtx_pro_5000=2.03×, ppu_m890l=2.21×, l20=2.20×, mi308x=0.83×, rtx4090=2.23×, ppu_m530=1.97×, rtx_pro_6000=1.98×  (越高越好) |
| 显存合计 / 容量 | 94.0 / 141 GiB (✅) | 94.0 / 96 GiB (✅) | 133.5 / 180 GiB (✅) | 120.7 / 141 GiB (✅) | 101.7 / 278 GiB (✅) | 97.9 / 185 GiB (✅) | 109.8 / 128 GiB (✅) | 94.0 / 80 GiB (❌ OOM) | 106.8 / 288 GiB (✅) | 57.2 / 32 GiB (❌ OOM) | 36.8 / 144 GiB (✅) | 94.0 / 80 GiB (❌ OOM) | 137.3 / 288 GiB (✅) | 94.0 / 48 GiB (❌ OOM) | 57.2 / 72 GiB (✅) | 33.0 / 96 GiB (✅) | 94.0 / 48 GiB (❌ OOM) | 97.8 / 192 GiB (✅) | 94.0 / 24 GiB (❌ OOM) | 25.4 / 64 GiB (✅) | 57.2 / 96 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | b200_sxm | h200_sxm | gb300 | gb200 | ascend_950pr | h800_sxm | mi355x | rtx5090 | ppu_m890p | h100_sxm | b300_sxm | rtx4090_48gb | rtx_pro_5000 | ppu_m890l | l20 | mi308x | rtx4090 | ppu_m530 | rtx_pro_6000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | max_bs=1  TPOT=2501.94ms  tok/s/gpu=12792.0 | max_bs=1  TPOT=2501.94ms  tok/s/gpu=12792.0 | — | max_bs=21  TPOT=4897.83ms  tok/s/gpu=137204.0 | max_bs=8  TPOT=4517.08ms  tok/s/gpu=56672.0 | max_bs=23  TPOT=4886.91ms  tok/s/gpu=1204852.0 | max_bs=22  TPOT=4865.40ms  tok/s/gpu=1157560.0 | max_bs=3  TPOT=4386.96ms  tok/s/gpu=10940.0 | — | max_bs=14  TPOT=4674.58ms  tok/s/gpu=95836.0 | — | max_bs=6  TPOT=4707.29ms  tok/s/gpu=326304.0 | — | max_bs=22  TPOT=4930.99ms  tok/s/gpu=142772.0 | — | max_bs=1  TPOT=3066.95ms  tok/s/gpu=10432.0 | max_bs=5  TPOT=4196.57ms  tok/s/gpu=305012.0 | — | max_bs=2  TPOT=3862.70ms  tok/s/gpu=16568.0 | — | max_bs=3  TPOT=4083.48ms  tok/s/gpu=188076.0 | max_bs=1  TPOT=2645.14ms  tok/s/gpu=12096.0 |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | b200_sxm | h200_sxm | gb300 | gb200 | ascend_950pr | h800_sxm | mi355x | rtx5090 | ppu_m890p | h100_sxm | b300_sxm | rtx4090_48gb | rtx_pro_5000 | ppu_m890l | l20 | mi308x | rtx4090 | ppu_m530 | rtx_pro_6000 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 221.921 ms | 221.921 ms | 2306.994 ms | 1758.291 ms | 2526.476 ms | 2416.735 ms | 2401.058 ms | 496.273 ms | 3126.221 ms | 2060.078 ms | 743.190 ms | 221.921 ms | 2416.735 ms | 3529.819 ms | 2060.078 ms | 619.731 ms | 3953.104 ms | 537.846 ms | 3529.819 ms | 743.190 ms | 2060.078 ms | 0.000 ms | 1.00× |
| Attention | 1395.232 ms | 1395.232 ms | 1927.280 ms | 1670.328 ms | 1899.748 ms | 1817.150 ms | 1457.607 ms | 208.791 ms | 1148.741 ms | 492.827 ms | 2985.460 ms | 208.791 ms | 2019.056 ms | 625.740 ms | 753.629 ms | 2695.748 ms | 863.993 ms | 2034.427 ms | 625.740 ms | 2518.223 ms | 441.227 ms | 0.000 ms | 1.00× |
| MoE 计算 | 726.068 ms | 726.068 ms | 501.471 ms | 869.226 ms | 329.538 ms | 472.816 ms | 402.968 ms | 108.598 ms | 298.910 ms | 128.079 ms | 776.805 ms | 108.653 ms | 360.240 ms | 325.138 ms | 195.734 ms | 701.423 ms | 449.615 ms | 1058.700 ms | 325.138 ms | 656.567 ms | 107.458 ms | 0.000 ms | 1.00× |
| GEMM | 153.155 ms | 153.155 ms | 105.779 ms | 183.352 ms | 69.512 ms | 99.735 ms | 85.001 ms | 22.907 ms | 63.051 ms | 27.017 ms | 163.857 ms | 22.919 ms | 75.988 ms | 68.584 ms | 41.288 ms | 147.957 ms | 94.841 ms | 223.320 ms | 68.584 ms | 138.495 ms | 22.667 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 5.566 ms | 5.566 ms | 56.306 ms | 35.885 ms | 61.634 ms | 58.970 ms | 40.324 ms | 6.730 ms | 37.661 ms | 12.208 ms | 37.974 ms | 6.730 ms | 58.970 ms | 21.509 ms | 16.224 ms | 31.706 ms | 25.033 ms | 8.410 ms | 21.509 ms | 27.006 ms | 13.712 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.4**,`h20_96gb` = **0.4**,后者高 **1.00×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `h20_96gb` ms(占比) |
|---|---|---|
| Attention | 1395.232  (55.8%) | 1395.232  (55.8%) |
| MoE 计算 | 726.068  (29.0%) | 726.068  (29.0%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 221.921  (8.9%) | 221.921  (8.9%) |
| GEMM | 153.155  (6.1%) | 153.155  (6.1%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **1395.23 ms**,占 56%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 1395.23 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **726.07 ms**,占 29%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 726.07 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **221.92 ms**,占 9%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 221.92 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2501.943 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **12792.0** |
| prefill tokens/s(单 prefill worker) | 12792.0 |
| seq/s(请求速率) | 3.198 |
| seq/s/gpu | 0.4000 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.400 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 0.13 |
| 激活 activations | 3.68 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.03** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 2501.943 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1651.478 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 80.474 ms |
| MFU(Σ sol_math / 每步实测) | 66.01% |
| MBU(Σ sol_mem / 每步实测)  | 3.22% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.03** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1395.232 | 55.8% | 1 |
| MoE 计算 | 726.068 | 29.0% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 221.921 | 8.9% | 1 |
| GEMM | 153.155 | 6.1% | 4 |
| Elementwise / Norm | 5.566 | 0.2% | 3 |
| **合计** | **2501.943** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.682829` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.767093` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.666558` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2501.943 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **12792.0** |
| prefill tokens/s(单 prefill worker) | 12792.0 |
| seq/s(请求速率) | 3.198 |
| seq/s/gpu | 0.4000 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.400 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 0.13 |
| 激活 activations | 3.68 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.03** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 2501.943 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1651.478 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 80.474 ms |
| MFU(Σ sol_math / 每步实测) | 66.01% |
| MBU(Σ sol_mem / 每步实测)  | 3.22% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.03** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1395.232 | 55.8% | 1 |
| MoE 计算 | 726.068 | 29.0% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 221.921 | 8.9% | 1 |
| GEMM | 153.155 | 6.1% | 4 |
| Elementwise / Norm | 5.566 | 0.2% | 3 |
| **合计** | **2501.943** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.682829` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.767093` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.666558` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**21**

### 在 max_bs=21 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4897.831 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **137204.0** |
| prefill tokens/s(单 prefill worker) | 137204.0 |
| seq/s(请求速率) | 34.301 |
| seq/s/gpu | 4.2880 |
| tokens/s/gpu(SDK 口径,仅首 token) | 4.288 |

### 在 max_bs=21 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 2.75 |
| 激活 activations | 77.38 |
| NCCL / 其他       | 4.20 |
| **合计**          | **133.47** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=21 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=21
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
| TTFT(单请求 prefill) | 4897.831 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 4.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2795.665 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 525.600 ms |
| MFU(Σ sol_math / 每步实测) | 57.08% |
| MBU(Σ sol_mem / 每步实测)  | 10.73% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.75 |
| 激活 activations  | 77.38 |
| NCCL / 其他        | 4.20 |
| **合计**           | **133.47** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2306.994 | 47.1% | 1 |
| Attention | 1927.280 | 39.3% | 1 |
| MoE 计算 | 501.471 | 10.2% | 1 |
| GEMM | 105.779 | 2.2% | 4 |
| Elementwise / Norm | 56.306 | 1.1% | 3 |
| **合计** | **4897.831** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.787445` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796824` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.785391` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**8**

### 在 max_bs=8 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4517.082 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **56672.0** |
| prefill tokens/s(单 prefill worker) | 56672.0 |
| seq/s(请求速率) | 14.168 |
| seq/s/gpu | 1.7710 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.771 |

### 在 max_bs=8 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 1.05 |
| 激活 activations | 29.48 |
| NCCL / 其他       | 4.20 |
| **合计**          | **120.74** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=8 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=8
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
| TTFT(单请求 prefill) | 4517.082 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2723.405 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 387.329 ms |
| MFU(Σ sol_math / 每步实测) | 60.29% |
| MBU(Σ sol_mem / 每步实测)  | 8.57% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1758.291 | 38.9% | 1 |
| Attention | 1670.328 | 37.0% | 1 |
| MoE 计算 | 869.226 | 19.2% | 1 |
| GEMM | 183.352 | 4.1% | 4 |
| Elementwise / Norm | 35.885 | 0.8% | 3 |
| **合计** | **4517.082** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780403` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795009` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.77723` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**23**

### 在 max_bs=23 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4886.907 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1204852.0** |
| prefill tokens/s(单 prefill worker) | 1204852.0 |
| seq/s(请求速率) | 301.213 |
| seq/s/gpu | 4.7060 |
| tokens/s/gpu(SDK 口径,仅首 token) | 4.706 |

### 在 max_bs=23 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 3.01 |
| 激活 activations | 84.75 |
| NCCL / 其他       | 4.20 |
| **合计**          | **101.70** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=23 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=23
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
| TTFT(单请求 prefill) | 4886.907 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 4.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2722.326 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 569.512 ms |
| MFU(Σ sol_math / 每步实测) | 55.71% |
| MBU(Σ sol_mem / 每步实测)  | 11.65% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 3.01 |
| 激活 activations  | 84.75 |
| NCCL / 其他        | 4.20 |
| **合计**           | **101.70** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2526.476 | 51.7% | 1 |
| Attention | 1899.748 | 38.9% | 1 |
| MoE 计算 | 329.538 | 6.7% | 1 |
| GEMM | 69.512 | 1.4% | 4 |
| Elementwise / Norm | 61.634 | 1.3% | 3 |
| **合计** | **4886.907** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.788521` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797099` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.78664` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**22**

### 在 max_bs=22 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4865.405 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1157560.0** |
| prefill tokens/s(单 prefill worker) | 1157560.0 |
| seq/s(请求速率) | 289.390 |
| seq/s/gpu | 4.5220 |
| tokens/s/gpu(SDK 口径,仅首 token) | 4.522 |

### 在 max_bs=22 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 2.88 |
| 激活 activations | 81.07 |
| NCCL / 其他       | 4.20 |
| **合计**          | **97.88** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=22 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=22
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
| TTFT(单请求 prefill) | 4865.405 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 4.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2756.697 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 544.911 ms |
| MFU(Σ sol_math / 每步实测) | 56.66% |
| MBU(Σ sol_mem / 每步实测)  | 11.20% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 2.88 |
| 激活 activations  | 81.07 |
| NCCL / 其他        | 4.20 |
| **合计**           | **97.88** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2416.735 | 49.7% | 1 |
| Attention | 1817.150 | 37.3% | 1 |
| MoE 计算 | 472.816 | 9.7% | 1 |
| GEMM | 99.735 | 2.0% | 4 |
| Elementwise / Norm | 58.970 | 1.2% | 3 |
| **合计** | **4865.405** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.788007` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796968` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.786043` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4386.958 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **10940.0** |
| prefill tokens/s(单 prefill worker) | 10940.0 |
| seq/s(请求速率) | 2.735 |
| seq/s/gpu | 0.6840 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.684 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 94.17 |
| KV cache         | 0.39 |
| 激活 activations | 11.05 |
| NCCL / 其他       | 4.20 |
| **合计**          | **109.82** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4386.958 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2465.468 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 444.161 ms |
| MFU(Σ sol_math / 每步实测) | 56.20% |
| MBU(Σ sol_mem / 每步实测)  | 10.12% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 94.17 |
| KV cache          | 0.39 |
| 激活 activations  | 11.05 |
| NCCL / 其他        | 4.20 |
| **合计**           | **109.82** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2401.058 | 54.7% | 1 |
| Attention | 1457.607 | 33.2% | 1 |
| MoE 计算 | 402.968 | 9.2% | 1 |
| GEMM | 85.001 | 1.9% | 4 |
| Elementwise / Norm | 40.324 | 0.9% | 3 |
| **合计** | **4386.958** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.782533` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79556` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.779695` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 843.300 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 478.616 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 98.490 ms |
| MFU(Σ sol_math / 每步实测) | 56.76% |
| MBU(Σ sol_mem / 每步实测)  | 11.68% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.03** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 496.273 | 58.8% | 1 |
| Attention | 208.791 | 24.8% | 1 |
| MoE 计算 | 108.598 | 12.9% | 1 |
| GEMM | 22.907 | 2.7% | 4 |
| Elementwise / Norm | 6.730 | 0.8% | 3 |
| **合计** | **843.300** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.701627` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.772908` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.687537` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**14**

### 在 max_bs=14 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4674.583 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **95836.0** |
| prefill tokens/s(单 prefill worker) | 95836.0 |
| seq/s(请求速率) | 23.959 |
| seq/s/gpu | 2.9950 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.995 |

### 在 max_bs=14 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 1.83 |
| 激活 activations | 51.59 |
| NCCL / 其他       | 4.20 |
| **合计**          | **106.76** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=14 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=14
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
| TTFT(单请求 prefill) | 4674.583 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2541.924 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 353.395 ms |
| MFU(Σ sol_math / 每步实测) | 54.38% |
| MBU(Σ sol_mem / 每步实测)  | 7.56% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 1.83 |
| 激活 activations  | 51.59 |
| NCCL / 其他        | 4.20 |
| **合计**           | **106.76** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3126.221 | 66.9% | 1 |
| Attention | 1148.741 | 24.6% | 1 |
| MoE 计算 | 298.910 | 6.4% | 1 |
| GEMM | 63.051 | 1.3% | 4 |
| Elementwise / Norm | 37.661 | 0.8% | 3 |
| **合计** | **4674.583** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.781314` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795245` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.778284` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 2720.207 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1449.811 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 149.273 ms |
| MFU(Σ sol_math / 每步实测) | 53.30% |
| MBU(Σ sol_mem / 每步实测)  | 5.49% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **57.15** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2060.078 | 75.7% | 1 |
| Attention | 492.827 | 18.1% | 1 |
| MoE 计算 | 128.079 | 4.7% | 1 |
| GEMM | 27.017 | 1.0% | 4 |
| Elementwise / Norm | 12.208 | 0.4% | 3 |
| **合计** | **2720.207** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.743954` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.785212` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.735368` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4707.286 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **326304.0** |
| prefill tokens/s(单 prefill worker) | 326304.0 |
| seq/s(请求速率) | 81.576 |
| seq/s/gpu | 1.2750 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.275 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 0.79 |
| 激活 activations | 22.11 |
| NCCL / 其他       | 4.20 |
| **合计**          | **36.83** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=6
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
| TTFT(单请求 prefill) | 4707.286 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2915.401 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 356.002 ms |
| MFU(Σ sol_math / 每步实测) | 61.93% |
| MBU(Σ sol_mem / 每步实测)  | 7.56% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 0.79 |
| 激活 activations  | 22.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **36.83** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2985.460 | 63.4% | 1 |
| MoE 计算 | 776.805 | 16.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 743.190 | 15.8% | 1 |
| GEMM | 163.857 | 3.5% | 4 |
| Elementwise / Norm | 37.974 | 0.8% | 3 |
| **合计** | **4707.286** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.781466` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795285` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.778461` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 569.015 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 341.493 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 98.490 ms |
| MFU(Σ sol_math / 每步实测) | 60.01% |
| MBU(Σ sol_mem / 每步实测)  | 17.31% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.03** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 221.921 | 39.0% | 1 |
| Attention | 208.791 | 36.7% | 1 |
| MoE 计算 | 108.653 | 19.1% | 1 |
| GEMM | 22.919 | 4.0% | 4 |
| Elementwise / Norm | 6.730 | 1.2% | 3 |
| **合计** | **569.015** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.701627` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.772908` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.687537` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**22**

### 在 max_bs=22 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4930.989 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **142772.0** |
| prefill tokens/s(单 prefill worker) | 142772.0 |
| seq/s(请求速率) | 35.693 |
| seq/s/gpu | 4.4620 |
| tokens/s/gpu(SDK 口径,仅首 token) | 4.462 |

### 在 max_bs=22 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 2.88 |
| 激活 activations | 81.07 |
| NCCL / 其他       | 4.20 |
| **合计**          | **137.29** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=22 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=22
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
| TTFT(单请求 prefill) | 4930.989 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 4.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2768.784 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 550.200 ms |
| MFU(Σ sol_math / 每步实测) | 56.15% |
| MBU(Σ sol_mem / 每步实测)  | 11.16% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.88 |
| 激活 activations  | 81.07 |
| NCCL / 其他        | 4.20 |
| **合计**           | **137.29** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2416.735 | 49.0% | 1 |
| Attention | 2019.056 | 40.9% | 1 |
| MoE 计算 | 360.240 | 7.3% | 1 |
| GEMM | 75.988 | 1.5% | 4 |
| Elementwise / Norm | 58.970 | 1.2% | 3 |
| **合计** | **4930.989** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.788007` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796968` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.786043` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 4570.790 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2455.331 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 327.324 ms |
| MFU(Σ sol_math / 每步实测) | 53.72% |
| MBU(Σ sol_mem / 每步实测)  | 7.16% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.03** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3529.819 | 77.2% | 1 |
| Attention | 625.740 | 13.7% | 1 |
| MoE 计算 | 325.138 | 7.1% | 1 |
| GEMM | 68.584 | 1.5% | 4 |
| Elementwise / Norm | 21.509 | 0.5% | 3 |
| **合计** | **4570.790** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767616` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791651` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.762472` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3066.953 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **10432.0** |
| prefill tokens/s(单 prefill worker) | 10432.0 |
| seq/s(请求速率) | 2.608 |
| seq/s/gpu | 0.3260 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.326 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 0.13 |
| 激活 activations | 3.68 |
| NCCL / 其他       | 4.20 |
| **合计**          | **57.15** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 3066.953 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1671.834 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 199.919 ms |
| MFU(Σ sol_math / 每步实测) | 54.51% |
| MBU(Σ sol_mem / 每步实测)  | 6.52% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **57.15** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2060.078 | 67.2% | 1 |
| Attention | 753.629 | 24.6% | 1 |
| MoE 计算 | 195.734 | 6.4% | 1 |
| GEMM | 41.288 | 1.3% | 4 |
| Elementwise / Norm | 16.224 | 0.5% | 3 |
| **合计** | **3066.953** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.757396` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.788906` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.750733` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4196.566 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **305012.0** |
| prefill tokens/s(单 prefill worker) | 305012.0 |
| seq/s(请求速率) | 76.253 |
| seq/s/gpu | 1.1910 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.191 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 0.65 |
| 激活 activations | 18.42 |
| NCCL / 其他       | 4.20 |
| **合计**          | **33.01** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=5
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
| TTFT(单请求 prefill) | 4196.566 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2606.819 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 298.118 ms |
| MFU(Σ sol_math / 每步实测) | 62.12% |
| MBU(Σ sol_mem / 每步实测)  | 7.10% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 0.65 |
| 激活 activations  | 18.42 |
| NCCL / 其他        | 4.20 |
| **合计**           | **33.01** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2695.748 | 64.2% | 1 |
| MoE 计算 | 701.423 | 16.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 619.731 | 14.8% | 1 |
| GEMM | 147.957 | 3.5% | 4 |
| Elementwise / Norm | 31.706 | 0.8% | 3 |
| **合计** | **4196.566** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.777862` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.794348` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.774291` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 5386.586 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2930.513 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 381.878 ms |
| MFU(Σ sol_math / 每步实测) | 54.40% |
| MBU(Σ sol_mem / 每步实测)  | 7.09% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.03** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3953.104 | 73.4% | 1 |
| Attention | 863.993 | 16.0% | 1 |
| MoE 计算 | 449.615 | 8.3% | 1 |
| GEMM | 94.841 | 1.8% | 4 |
| Elementwise / Norm | 25.033 | 0.5% | 3 |
| **合计** | **5386.586** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.772081` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.792833` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.767616` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3862.703 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **16568.0** |
| prefill tokens/s(单 prefill worker) | 16568.0 |
| seq/s(请求速率) | 4.142 |
| seq/s/gpu | 0.5180 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.518 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 0.26 |
| 激活 activations | 7.37 |
| NCCL / 其他       | 4.20 |
| **合计**          | **97.84** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 3862.703 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2515.195 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 103.473 ms |
| MFU(Σ sol_math / 每步实测) | 65.11% |
| MBU(Σ sol_mem / 每步实测)  | 2.68% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.26 |
| 激活 activations  | 7.37 |
| NCCL / 其他        | 4.20 |
| **合计**           | **97.84** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2034.427 | 52.7% | 1 |
| MoE 计算 | 1058.700 | 27.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 537.846 | 13.9% | 1 |
| GEMM | 223.320 | 5.8% | 4 |
| Elementwise / Norm | 8.410 | 0.2% | 3 |
| **合计** | **3862.703** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.720131` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.778417` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.708344` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 4570.790 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2455.331 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 327.324 ms |
| MFU(Σ sol_math / 每步实测) | 53.72% |
| MBU(Σ sol_mem / 每步实测)  | 7.16% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.03** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3529.819 | 77.2% | 1 |
| Attention | 625.740 | 13.7% | 1 |
| MoE 计算 | 325.138 | 7.1% | 1 |
| GEMM | 68.584 | 1.5% | 4 |
| Elementwise / Norm | 21.509 | 0.5% | 3 |
| **合计** | **4570.790** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767616` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791651` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.762472` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4083.480 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **188076.0** |
| prefill tokens/s(单 prefill worker) | 188076.0 |
| seq/s(请求速率) | 47.019 |
| seq/s/gpu | 0.7350 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.735 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 0.39 |
| 激活 activations | 11.05 |
| NCCL / 其他       | 4.20 |
| **合计**          | **25.38** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4083.480 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2518.578 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 258.329 ms |
| MFU(Σ sol_math / 每步实测) | 61.68% |
| MBU(Σ sol_mem / 每步实测)  | 6.33% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 0.39 |
| 激活 activations  | 11.05 |
| NCCL / 其他        | 4.20 |
| **合计**           | **25.38** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2518.223 | 61.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 743.190 | 18.2% | 1 |
| MoE 计算 | 656.567 | 16.1% | 1 |
| GEMM | 138.495 | 3.4% | 4 |
| Elementwise / Norm | 27.006 | 0.7% | 3 |
| **合计** | **4083.480** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.774082` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.793359` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.769925` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2645.142 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **12096.0** |
| prefill tokens/s(单 prefill worker) | 12096.0 |
| seq/s(请求速率) | 3.024 |
| seq/s/gpu | 0.3780 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.378 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 0.13 |
| 激活 activations | 3.68 |
| NCCL / 其他       | 4.20 |
| **合计**          | **57.15** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 2645.142 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1398.875 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 168.248 ms |
| MFU(Σ sol_math / 每步实测) | 52.88% |
| MBU(Σ sol_mem / 每步实测)  | 6.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **57.15** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2060.078 | 77.9% | 1 |
| Attention | 441.227 | 16.7% | 1 |
| MoE 计算 | 107.458 | 4.1% | 1 |
| GEMM | 22.667 | 0.9% | 4 |
| Elementwise / Norm | 13.712 | 0.5% | 3 |
| **合计** | **2645.142** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.749879` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.786852` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.74213` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b200_sxm | gb300 | b300_sxm | h200_sxm | gb200 | h800_sxm | ascend_950pr | mi355x | rtx4090 | ppu_m890p | h100_sxm | rtx5090 | l20 | rtx4090_48gb | ppu_m530 | h20_96gb | mi308x | rtx_pro_6000 | ppu_m890l | rtx_pro_5000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 180 GiB | 278 GiB | 288 GiB | 141 GiB | 185 GiB | 80 GiB | 128 GiB | 288 GiB | 24 GiB | 144 GiB | 80 GiB | 32 GiB | 48 GiB | 48 GiB | 64 GiB | 96 GiB | 192 GiB | 96 GiB | 96 GiB | 72 GiB | b200_sxm=1.28×, gb300=1.97×, b300_sxm=2.04×, h200_sxm=1.00×, gb200=1.31×, h800_sxm=0.57×, ascend_950pr=0.91×, mi355x=2.04×, rtx4090=0.17×, ppu_m890p=1.02×, h100_sxm=0.57×, rtx5090=0.23×, l20=0.34×, rtx4090_48gb=0.34×, ppu_m530=0.45×, h20_96gb=0.68×, mi308x=1.36×, rtx_pro_6000=0.68×, ppu_m890l=0.68×, rtx_pro_5000=0.51× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 4.8 TB/s | 8.0 TB/s | 3.4 TB/s | 1.6 TB/s | 8.0 TB/s | 1.0 TB/s | 3.4 TB/s | 3.4 TB/s | 1.8 TB/s | 0.9 TB/s | 1.0 TB/s | 2.4 TB/s | 4.1 TB/s | 5.3 TB/s | 1.6 TB/s | 3.4 TB/s | 1.3 TB/s | b200_sxm=1.95×, gb300=1.95×, b300_sxm=1.95×, h200_sxm=1.17×, gb200=1.95×, h800_sxm=0.82×, ascend_950pr=0.39×, mi355x=1.95×, rtx4090=0.25×, ppu_m890p=0.83×, h100_sxm=0.82×, rtx5090=0.44×, l20=0.21×, rtx4090_48gb=0.25×, ppu_m530=0.59×, h20_96gb=1.00×, mi308x=1.29×, rtx_pro_6000=0.39×, ppu_m890l=0.83×, rtx_pro_5000=0.33× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 425 TFLOPS | 2517 TFLOPS | 330 TFLOPS | 415 TFLOPS | 989 TFLOPS | 419 TFLOPS | 239 TFLOPS | 330 TFLOPS | 246 TFLOPS | 148 TFLOPS | 203 TFLOPS | 468 TFLOPS | 383 TFLOPS | 274 TFLOPS | b200_sxm=15.20×, gb300=16.89×, b300_sxm=15.20×, h200_sxm=6.68×, gb200=16.89×, h800_sxm=6.68×, ascend_950pr=2.87×, mi355x=17.00×, rtx4090=2.23×, ppu_m890p=2.80×, h100_sxm=6.68×, rtx5090=2.83×, l20=1.61×, rtx4090_48gb=2.23×, ppu_m530=1.66×, h20_96gb=1.00×, mi308x=1.37×, rtx_pro_6000=3.16×, ppu_m890l=2.59×, rtx_pro_5000=1.85× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 1979 TFLOPS | 800 TFLOPS | 5033 TFLOPS | 661 TFLOPS | 830 TFLOPS | 1978 TFLOPS | 838 TFLOPS | 478 TFLOPS | 661 TFLOPS | 491 TFLOPS | 296 TFLOPS | 406 TFLOPS | 1000 TFLOPS | 766 TFLOPS | 549 TFLOPS | b200_sxm=15.20×, gb300=16.89×, b300_sxm=15.20×, h200_sxm=6.68×, gb200=16.89×, h800_sxm=6.69×, ascend_950pr=2.70×, mi355x=17.00×, rtx4090=2.23×, ppu_m890p=2.80×, h100_sxm=6.68×, rtx5090=2.83×, l20=1.61×, rtx4090_48gb=2.23×, ppu_m530=1.66×, h20_96gb=1.00×, mi308x=1.37×, rtx_pro_6000=3.38×, ppu_m890l=2.59×, rtx_pro_5000=1.85× |
| FP4 TFLOPS | — | 9000 TFLOPS | 15000 TFLOPS | 13125 TFLOPS | — | 10000 TFLOPS | — | 1600 TFLOPS | 10066 TFLOPS | — | 1660 TFLOPS | — | 1678 TFLOPS | — | — | 982 TFLOPS | — | — | 2000 TFLOPS | 1532 TFLOPS | 1098 TFLOPS | b200_sxm=—, gb300=—, b300_sxm=—, h200_sxm=—, gb200=—, h800_sxm=—, ascend_950pr=—, mi355x=—, rtx4090=—, ppu_m890p=—, h100_sxm=—, rtx5090=—, l20=—, rtx4090_48gb=—, ppu_m530=—, h20_96gb=—, mi308x=—, rtx_pro_6000=—, ppu_m890l=—, rtx_pro_5000=— |
| TDP | 400 W | 1000 W | 1400 W | 1400 W | 700 W | 1200 W | 700 W | 600 W | 750 W | 450 W | 1000 W | 700 W | 575 W | 275 W | 450 W | 450 W | 500 W | 650 W | 600 W | 850 W | 250 W | b200_sxm=2.50×, gb300=3.50×, b300_sxm=3.50×, h200_sxm=1.75×, gb200=3.00×, h800_sxm=1.75×, ascend_950pr=1.50×, mi355x=1.88×, rtx4090=1.12×, ppu_m890p=2.50×, h100_sxm=1.75×, rtx5090=1.44×, l20=0.69×, rtx4090_48gb=1.12×, ppu_m530=1.12×, h20_96gb=1.25×, mi308x=1.62×, rtx_pro_6000=1.50×, ppu_m890l=2.12×, rtx_pro_5000=0.62× |
| SM 架构版本 | 90 | 100 | 103 | 103 | 90 | 100 | 90 | 0 | 0 | 89 | 0 | 90 | 100 | 89 | 89 | 0 | 90 | 0 | 100 | 0 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 8 | 8 | 4 | 8 | 4 | 8 | 8 | 64 | 8 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 64 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 200 GB/s | 150 GB/s | 538 GB/s | 28 GB/s | 800 GB/s | 450 GB/s | 48 GB/s | 25 GB/s | 28 GB/s | 400 GB/s | 450 GB/s | 448 GB/s | 48 GB/s | 800 GB/s | 48 GB/s | b200_sxm=2.00×, gb300=2.00×, b300_sxm=2.00×, h200_sxm=1.00×, gb200=2.00×, h800_sxm=0.44×, ascend_950pr=0.33×, mi355x=1.19×, rtx4090=0.06×, ppu_m890p=1.78×, h100_sxm=1.00×, rtx5090=0.11×, l20=0.06×, rtx4090_48gb=0.06×, ppu_m530=0.89×, h20_96gb=1.00×, mi308x=1.00×, rtx_pro_6000=0.11×, ppu_m890l=1.78×, rtx_pro_5000=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 900 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | b200_sxm=2.00×, gb300=18.00×, b300_sxm=2.00×, h200_sxm=1.00×, gb200=18.00×, h800_sxm=1.00×, ascend_950pr=1.00×, mi355x=1.00×, rtx4090=1.00×, ppu_m890p=16.00×, h100_sxm=1.00×, rtx5090=1.00×, l20=1.00×, rtx4090_48gb=1.00×, ppu_m530=8.00×, h20_96gb=1.00×, mi308x=1.00×, rtx_pro_6000=1.00×, ppu_m890l=16.00×, rtx_pro_5000=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | fullmesh | pcie | icn_switch | nvswitch | pcie | pcie | pcie | icn_switch | nvswitch | fullmesh | pcie | icn_switch | pcie | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | b200_sxm=2.00×, gb300=1.00×, b300_sxm=2.00×, h200_sxm=1.00×, gb200=1.00×, h800_sxm=1.00×, ascend_950pr=1.00×, mi355x=1.00×, rtx4090=0.50×, ppu_m890p=2.00×, h100_sxm=1.00×, rtx5090=1.00×, l20=0.50×, rtx4090_48gb=0.50×, ppu_m530=2.00×, h20_96gb=1.00×, mi308x=1.00×, rtx_pro_6000=1.00×, ppu_m890l=2.00×, rtx_pro_5000=1.00× |

## 端到端对比

| 指标 | h20 | b200_sxm | gb300 | b300_sxm | h200_sxm | gb200 | h800_sxm | ascend_950pr | mi355x | rtx4090 | ppu_m890p | h100_sxm | rtx5090 | l20 | rtx4090_48gb | ppu_m530 | h20_96gb | mi308x | rtx_pro_6000 | ppu_m890l | rtx_pro_5000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 8 | 8 | 64 | 8 | 8 | 64 | 8 | 4 | 8 | 8 | 64 | 8 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 64 | 8 | — |
| TTFT | 45206.574 ms | 3525.883 ms | 3194.099 ms | 3453.178 ms | 8289.765 ms | 3263.499 ms | 10499.419 ms | 20473.126 ms | 4155.023 ms | 47853.273 ms | 15266.248 ms | 8305.137 ms | 30646.965 ms | 58684.670 ms | 47853.273 ms | 26052.008 ms | 45206.574 ms | 33822.595 ms | 29114.088 ms | 16454.812 ms | 38133.414 ms | b200_sxm=0.08×, gb300=0.07×, b300_sxm=0.08×, h200_sxm=0.18×, gb200=0.07×, h800_sxm=0.23×, ascend_950pr=0.45×, mi355x=0.09×, rtx4090=1.06×, ppu_m890p=0.34×, h100_sxm=0.18×, rtx5090=0.68×, l20=1.30×, rtx4090_48gb=1.06×, ppu_m530=0.58×, h20_96gb=1.00×, mi308x=0.75×, rtx_pro_6000=0.64×, ppu_m890l=0.36×, rtx_pro_5000=0.84×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | b200_sxm=—, gb300=—, b300_sxm=—, h200_sxm=—, gb200=—, h800_sxm=—, ascend_950pr=—, mi355x=—, rtx4090=—, ppu_m890p=—, h100_sxm=—, rtx5090=—, l20=—, rtx4090_48gb=—, ppu_m530=—, h20_96gb=—, mi308x=—, rtx_pro_6000=—, ppu_m890l=—, rtx_pro_5000=—  (越低越好) |
| tokens/s/gpu | 0.022 | 0.284 | 0.313 | 0.290 | 0.121 | 0.306 | 0.095 | 0.049 | 0.241 | 0.021 | 0.066 | 0.120 | 0.033 | 0.017 | 0.021 | 0.038 | 0.022 | 0.030 | 0.034 | 0.061 | 0.026 | b200_sxm=12.91×, gb300=14.23×, b300_sxm=13.18×, h200_sxm=5.50×, gb200=13.91×, h800_sxm=4.32×, ascend_950pr=2.23×, mi355x=10.95×, rtx4090=0.95×, ppu_m890p=3.00×, h100_sxm=5.45×, rtx5090=1.50×, l20=0.77×, rtx4090_48gb=0.95×, ppu_m530=1.73×, h20_96gb=1.00×, mi308x=1.36×, rtx_pro_6000=1.55×, ppu_m890l=2.77×, rtx_pro_5000=1.18×  (越高越好) |
| Σ sol_math(SDK 口径) | 28329.703 ms | 2060.753 ms | 1843.176 ms | 2002.589 ms | 4987.015 ms | 1898.696 ms | 6083.996 ms | 11840.100 ms | 2342.628 ms | 26418.077 ms | 9281.276 ms | 4987.015 ms | 16932.931 ms | 32802.549 ms | 26418.077 ms | 15814.620 ms | 28329.703 ms | 21085.246 ms | 15966.029 ms | 10015.373 ms | 21536.603 ms | b200_sxm=0.07×, gb300=0.07×, b300_sxm=0.07×, h200_sxm=0.18×, gb200=0.07×, h800_sxm=0.21×, ascend_950pr=0.42×, mi355x=0.08×, rtx4090=0.93×, ppu_m890p=0.33×, h100_sxm=0.18×, rtx5090=0.60×, l20=1.16×, rtx4090_48gb=0.93×, ppu_m530=0.56×, h20_96gb=1.00×, mi308x=0.74×, rtx_pro_6000=0.56×, ppu_m890l=0.35×, rtx_pro_5000=0.76×  (越低越好) |
| Σ sol_mem(SDK 口径) | 453.459 ms | 205.791 ms | 200.502 ms | 205.791 ms | 387.329 ms | 200.502 ms | 554.980 ms | 1059.178 ms | 205.791 ms | 1844.426 ms | 471.770 ms | 554.980 ms | 914.627 ms | 2151.830 ms | 1844.426 ms | 668.340 ms | 453.459 ms | 350.789 ms | 1030.888 ms | 471.770 ms | 1224.947 ms | b200_sxm=0.45×, gb300=0.44×, b300_sxm=0.45×, h200_sxm=0.85×, gb200=0.44×, h800_sxm=1.22×, ascend_950pr=2.34×, mi355x=0.45×, rtx4090=4.07×, ppu_m890p=1.04×, h100_sxm=1.22×, rtx5090=2.02×, l20=4.75×, rtx4090_48gb=4.07×, ppu_m530=1.47×, h20_96gb=1.00×, mi308x=0.77×, rtx_pro_6000=2.27×, ppu_m890l=1.04×, rtx_pro_5000=2.70×  (越低越好) |
| MFU | 62.67 % | 58.45 % | 57.71 % | 57.99 % | 60.16 % | 58.18 % | 57.95 % | 57.83 % | 56.38 % | 55.21 % | 60.80 % | 60.05 % | 55.25 % | 55.90 % | 55.21 % | 60.70 % | 62.67 % | 62.34 % | 54.84 % | 60.87 % | 56.48 % | b200_sxm=0.93×, gb300=0.92×, b300_sxm=0.93×, h200_sxm=0.96×, gb200=0.93×, h800_sxm=0.92×, ascend_950pr=0.92×, mi355x=0.90×, rtx4090=0.88×, ppu_m890p=0.97×, h100_sxm=0.96×, rtx5090=0.88×, l20=0.89×, rtx4090_48gb=0.88×, ppu_m530=0.97×, h20_96gb=1.00×, mi308x=0.99×, rtx_pro_6000=0.88×, ppu_m890l=0.97×, rtx_pro_5000=0.90×  (越高越好) |
| MBU | 1.00 % | 5.84 % | 6.28 % | 5.96 % | 4.67 % | 6.14 % | 5.29 % | 5.17 % | 4.95 % | 3.85 % | 3.09 % | 6.68 % | 2.98 % | 3.67 % | 3.85 % | 2.57 % | 1.00 % | 1.04 % | 3.54 % | 2.87 % | 3.21 % | b200_sxm=5.82×, gb300=6.26×, b300_sxm=5.94×, h200_sxm=4.66×, gb200=6.12×, h800_sxm=5.27×, ascend_950pr=5.16×, mi355x=4.94×, rtx4090=3.84×, ppu_m890p=3.08×, h100_sxm=6.66×, rtx5090=2.98×, l20=3.66×, rtx4090_48gb=3.84×, ppu_m530=2.56×, h20_96gb=1.00×, mi308x=1.03×, rtx_pro_6000=3.53×, ppu_m890l=2.86×, rtx_pro_5000=3.20×  (越高越好) |
| 显存合计 / 容量 | 120.7 / 141 GiB (✅) | 83.9 / 180 GiB (✅) | 44.5 / 278 GiB (✅) | 83.9 / 288 GiB (✅) | 120.7 / 141 GiB (✅) | 44.5 / 185 GiB (✅) | 120.7 / 80 GiB (❌ OOM) | 128.9 / 128 GiB (❌ OOM) | 83.9 / 288 GiB (✅) | 120.7 / 24 GiB (❌ OOM) | 44.5 / 144 GiB (✅) | 120.7 / 80 GiB (❌ OOM) | 83.9 / 32 GiB (❌ OOM) | 120.7 / 48 GiB (❌ OOM) | 120.7 / 48 GiB (❌ OOM) | 44.5 / 64 GiB (✅) | 120.7 / 96 GiB (❌ OOM) | 120.7 / 192 GiB (✅) | 83.9 / 96 GiB (✅) | 44.5 / 96 GiB (✅) | 83.9 / 72 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | h20 | b200_sxm | gb300 | b300_sxm | h200_sxm | gb200 | h800_sxm | ascend_950pr | mi355x | rtx4090 | ppu_m890p | h100_sxm | rtx5090 | l20 | rtx4090_48gb | ppu_m530 | h20_96gb | mi308x | rtx_pro_6000 | ppu_m890l | rtx_pro_5000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=1  TPOT=3525.88ms  tok/s/gpu=72608.0 | — | max_bs=1  TPOT=3194.10ms  tok/s/gpu=641184.0 | max_bs=1  TPOT=3453.18ms  tok/s/gpu=74144.0 | — | max_bs=1  TPOT=3263.50ms  tok/s/gpu=627552.0 | — | — | max_bs=1  TPOT=4155.02ms  tok/s/gpu=61600.0 | — | — | — | — | — | — | — | — | — | — | — | — |

## 大类耗时对比

| 算子大类 | h20 | b200_sxm | gb300 | b300_sxm | h200_sxm | gb200 | h800_sxm | ascend_950pr | mi355x | rtx4090 | ppu_m890p | h100_sxm | rtx5090 | l20 | rtx4090_48gb | ppu_m530 | h20_96gb | mi308x | rtx_pro_6000 | ppu_m890l | rtx_pro_5000 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 36372.551 ms | 2392.506 ms | 2153.255 ms | 2392.506 ms | 5443.011 ms | 2153.255 ms | 5443.011 ms | 12666.206 ms | 2139.052 ms | 16312.538 ms | 12971.416 ms | 5443.011 ms | 12847.584 ms | 22523.588 ms | 16312.538 ms | 21882.673 ms | 36372.551 ms | 26517.919 ms | 11502.431 ms | 14055.189 ms | 19646.487 ms | -33980.045 ms | 0.07× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1758.291 ms | 880.365 ms | 880.365 ms | 880.365 ms | 1758.291 ms | 880.365 ms | 3953.104 ms | 6398.754 ms | 1787.458 ms | 28221.471 ms | 990.106 ms | 1758.291 ms | 16463.541 ms | 31607.754 ms | 28221.471 ms | 1977.772 ms | 1758.291 ms | 2144.063 ms | 16463.541 ms | 990.106 ms | 16463.541 ms | -877.925 ms | 0.50× |
| MoE 计算 | 5808.544 ms | 191.037 ms | 114.622 ms | 130.997 ms | 869.226 ms | 171.933 ms | 868.787 ms | 1074.581 ms | 170.806 ms | 2601.103 ms | 1035.740 ms | 869.226 ms | 1024.630 ms | 3596.923 ms | 2601.103 ms | 1750.844 ms | 5808.544 ms | 4234.801 ms | 859.665 ms | 1122.277 ms | 1565.873 ms | -5617.508 ms | 0.03× |
| GEMM | 1225.240 ms | 40.297 ms | 24.178 ms | 27.632 ms | 183.352 ms | 36.267 ms | 183.260 ms | 226.669 ms | 36.029 ms | 548.670 ms | 218.476 ms | 183.352 ms | 216.133 ms | 758.726 ms | 548.670 ms | 369.319 ms | 1225.240 ms | 893.278 ms | 181.335 ms | 236.730 ms | 330.301 ms | -1184.943 ms | 0.03× |
| Elementwise / Norm | 41.948 ms | 21.678 ms | 21.678 ms | 21.678 ms | 35.885 ms | 21.678 ms | 51.257 ms | 106.916 ms | 21.678 ms | 169.492 ms | 50.509 ms | 51.257 ms | 95.078 ms | 197.679 ms | 169.492 ms | 71.400 ms | 41.948 ms | 32.534 ms | 107.116 ms | 50.509 ms | 127.211 ms | -20.270 ms | 0.52× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.0**,`b200_sxm` = **0.3**,后者高 **12.91×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| Attention | 36372.551  (80.5%) | 2392.506  (67.9%) |
| MoE 计算 | 5808.544  (12.8%) | 191.037  (5.4%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1758.291  (3.9%) | 880.365  (25.0%) |
| GEMM | 1225.240  (2.7%) | 40.297  (1.1%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **36372.55 ms**,占 80%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 2392.51 ms(省 33980.05 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **5808.54 ms**,占 13%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 382.07 ms(省 5426.47 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 45206.574 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 28329.703 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 453.459 ms |
| MFU(Σ sol_math / 每步实测) | 62.67% |
| MBU(Σ sol_mem / 每步实测)  | 1.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36372.551 | 80.5% | 1 |
| MoE 计算 | 5808.544 | 12.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1758.291 | 3.9% | 1 |
| GEMM | 1225.240 | 2.7% | 4 |
| Elementwise / Norm | 41.948 | 0.1% | 3 |
| **合计** | **45206.574** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783201` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795733` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.780469` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3525.883 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **72608.0** |
| prefill tokens/s(单 prefill worker) | 72608.0 |
| seq/s(请求速率) | 2.269 |
| seq/s/gpu | 0.2840 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.284 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 1.05 |
| 激活 activations | 29.48 |
| NCCL / 其他       | 4.20 |
| **合计**          | **83.86** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 3525.883 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2060.753 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 205.791 ms |
| MFU(Σ sol_math / 每步实测) | 58.45% |
| MBU(Σ sol_mem / 每步实测)  | 5.84% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.86** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2392.506 | 67.9% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 880.365 | 25.0% | 1 |
| MoE 计算 | 191.037 | 5.4% | 1 |
| GEMM | 40.297 | 1.1% | 4 |
| Elementwise / Norm | 21.678 | 0.6% | 3 |
| **合计** | **3525.883** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3194.099 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **641184.0** |
| prefill tokens/s(单 prefill worker) | 641184.0 |
| seq/s(请求速率) | 20.037 |
| seq/s/gpu | 0.3130 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.313 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 1.05 |
| 激活 activations | 29.48 |
| NCCL / 其他       | 4.20 |
| **合计**          | **44.46** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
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
| TTFT(单请求 prefill) | 3194.099 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1843.176 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 200.502 ms |
| MFU(Σ sol_math / 每步实测) | 57.71% |
| MBU(Σ sol_mem / 每步实测)  | 6.28% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **44.46** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2153.255 | 67.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 880.365 | 27.6% | 1 |
| MoE 计算 | 114.622 | 3.6% | 1 |
| GEMM | 24.178 | 0.8% | 4 |
| Elementwise / Norm | 21.678 | 0.7% | 3 |
| **合计** | **3194.099** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3453.178 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **74144.0** |
| prefill tokens/s(单 prefill worker) | 74144.0 |
| seq/s(请求速率) | 2.317 |
| seq/s/gpu | 0.2900 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.290 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 1.05 |
| 激活 activations | 29.48 |
| NCCL / 其他       | 4.20 |
| **合计**          | **83.86** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 3453.178 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2002.589 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 205.791 ms |
| MFU(Σ sol_math / 每步实测) | 57.99% |
| MBU(Σ sol_mem / 每步实测)  | 5.96% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.86** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2392.506 | 69.3% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 880.365 | 25.5% | 1 |
| MoE 计算 | 130.997 | 3.8% | 1 |
| GEMM | 27.632 | 0.8% | 4 |
| Elementwise / Norm | 21.678 | 0.6% | 3 |
| **合计** | **3453.178** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 8289.765 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4987.015 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 387.329 ms |
| MFU(Σ sol_math / 每步实测) | 60.16% |
| MBU(Σ sol_mem / 每步实测)  | 4.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 5443.011 | 65.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1758.291 | 21.2% | 1 |
| MoE 计算 | 869.226 | 10.5% | 1 |
| GEMM | 183.352 | 2.2% | 4 |
| Elementwise / Norm | 35.885 | 0.4% | 3 |
| **合计** | **8289.765** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780403` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795009` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.77723` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3263.499 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **627552.0** |
| prefill tokens/s(单 prefill worker) | 627552.0 |
| seq/s(请求速率) | 19.611 |
| seq/s/gpu | 0.3060 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.306 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 1.05 |
| 激活 activations | 29.48 |
| NCCL / 其他       | 4.20 |
| **合计**          | **44.46** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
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
| TTFT(单请求 prefill) | 3263.499 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1898.696 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 200.502 ms |
| MFU(Σ sol_math / 每步实测) | 58.18% |
| MBU(Σ sol_mem / 每步实测)  | 6.14% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **44.46** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2153.255 | 66.0% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 880.365 | 27.0% | 1 |
| MoE 计算 | 171.933 | 5.3% | 1 |
| GEMM | 36.267 | 1.1% | 4 |
| Elementwise / Norm | 21.678 | 0.7% | 3 |
| **合计** | **3263.499** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 10499.419 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6083.996 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 554.980 ms |
| MFU(Σ sol_math / 每步实测) | 57.95% |
| MBU(Σ sol_mem / 每步实测)  | 5.29% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 5443.011 | 51.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3953.104 | 37.7% | 1 |
| MoE 计算 | 868.787 | 8.3% | 1 |
| GEMM | 183.260 | 1.7% | 4 |
| Elementwise / Norm | 51.257 | 0.5% | 3 |
| **合计** | **10499.419** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786221` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79651` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.78397` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 20473.126 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11840.100 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1059.178 ms |
| MFU(Σ sol_math / 每步实测) | 57.83% |
| MBU(Σ sol_mem / 每步实测)  | 5.17% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 94.17 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **128.90** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 12666.206 | 61.9% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6398.754 | 31.3% | 1 |
| MoE 计算 | 1074.581 | 5.2% | 1 |
| GEMM | 226.669 | 1.1% | 4 |
| Elementwise / Norm | 106.916 | 0.5% | 3 |
| **合计** | **20473.126** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.793359` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798329` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.792263` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4155.023 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **61600.0** |
| prefill tokens/s(单 prefill worker) | 61600.0 |
| seq/s(请求速率) | 1.925 |
| seq/s/gpu | 0.2410 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.241 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 1.05 |
| 激活 activations | 29.48 |
| NCCL / 其他       | 4.20 |
| **合计**          | **83.86** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 4155.023 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2342.628 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 205.791 ms |
| MFU(Σ sol_math / 每步实测) | 56.38% |
| MBU(Σ sol_mem / 每步实测)  | 4.95% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.86** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2139.052 | 51.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1787.458 | 43.0% | 1 |
| MoE 计算 | 170.806 | 4.1% | 1 |
| GEMM | 36.029 | 0.9% | 4 |
| Elementwise / Norm | 21.678 | 0.5% | 3 |
| **合计** | **4155.023** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 47853.273 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 26418.077 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1844.426 ms |
| MFU(Σ sol_math / 每步实测) | 55.21% |
| MBU(Σ sol_mem / 每步实测)  | 3.85% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 28221.471 | 59.0% | 1 |
| Attention | 16312.538 | 34.1% | 1 |
| MoE 计算 | 2601.103 | 5.4% | 1 |
| GEMM | 548.670 | 1.1% | 4 |
| Elementwise / Norm | 169.492 | 0.4% | 3 |
| **合计** | **47853.273** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.795803` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798947` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.795108` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 15266.248 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9281.276 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 471.770 ms |
| MFU(Σ sol_math / 每步实测) | 60.80% |
| MBU(Σ sol_mem / 每步实测)  | 3.09% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **44.46** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 12971.416 | 85.0% | 1 |
| MoE 计算 | 1035.740 | 6.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 990.106 | 6.5% | 1 |
| GEMM | 218.476 | 1.4% | 4 |
| Elementwise / Norm | 50.509 | 0.3% | 3 |
| **合计** | **15266.248** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786019` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796458` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.783736` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 8305.137 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4987.015 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 554.980 ms |
| MFU(Σ sol_math / 每步实测) | 60.05% |
| MBU(Σ sol_mem / 每步实测)  | 6.68% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 5443.011 | 65.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1758.291 | 21.2% | 1 |
| MoE 计算 | 869.226 | 10.5% | 1 |
| GEMM | 183.352 | 2.2% | 4 |
| Elementwise / Norm | 51.257 | 0.6% | 3 |
| **合计** | **8305.137** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786221` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79651` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.78397` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 30646.965 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 16932.931 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 914.627 ms |
| MFU(Σ sol_math / 每步实测) | 55.25% |
| MBU(Σ sol_mem / 每步实测)  | 2.98% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.86** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 16463.541 | 53.7% | 1 |
| Attention | 12847.584 | 41.9% | 1 |
| MoE 计算 | 1024.630 | 3.3% | 1 |
| GEMM | 216.133 | 0.7% | 4 |
| Elementwise / Norm | 95.078 | 0.3% | 3 |
| **合计** | **30646.965** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792537` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798121` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.791306` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 58684.670 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 32802.549 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2151.830 ms |
| MFU(Σ sol_math / 每步实测) | 55.90% |
| MBU(Σ sol_mem / 每步实测)  | 3.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 31607.754 | 53.9% | 1 |
| Attention | 22523.588 | 38.4% | 1 |
| MoE 计算 | 3596.923 | 6.1% | 1 |
| GEMM | 758.726 | 1.3% | 4 |
| Elementwise / Norm | 197.679 | 0.3% | 3 |
| **合计** | **58684.670** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.7964` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799097` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.795803` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 47853.273 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 26418.077 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1844.426 ms |
| MFU(Σ sol_math / 每步实测) | 55.21% |
| MBU(Σ sol_mem / 每步实测)  | 3.85% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 28221.471 | 59.0% | 1 |
| Attention | 16312.538 | 34.1% | 1 |
| MoE 计算 | 2601.103 | 5.4% | 1 |
| GEMM | 548.670 | 1.1% | 4 |
| Elementwise / Norm | 169.492 | 0.4% | 3 |
| **合计** | **47853.273** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.795803` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798947` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.795108` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 26052.008 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15814.620 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 668.340 ms |
| MFU(Σ sol_math / 每步实测) | 60.70% |
| MBU(Σ sol_mem / 每步实测)  | 2.57% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **44.46** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 21882.673 | 84.0% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1977.772 | 7.6% | 1 |
| MoE 计算 | 1750.844 | 6.7% | 1 |
| GEMM | 369.319 | 1.4% | 4 |
| Elementwise / Norm | 71.400 | 0.3% | 3 |
| **合计** | **26052.008** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.79008` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797497` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.78845` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 45206.574 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 28329.703 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 453.459 ms |
| MFU(Σ sol_math / 每步实测) | 62.67% |
| MBU(Σ sol_mem / 每步实测)  | 1.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36372.551 | 80.5% | 1 |
| MoE 计算 | 5808.544 | 12.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1758.291 | 3.9% | 1 |
| GEMM | 1225.240 | 2.7% | 4 |
| Elementwise / Norm | 41.948 | 0.1% | 3 |
| **合计** | **45206.574** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783201` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795733` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.780469` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 33822.595 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 21085.246 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 350.789 ms |
| MFU(Σ sol_math / 每步实测) | 62.34% |
| MBU(Σ sol_mem / 每步实测)  | 1.04% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 26517.919 | 78.4% | 1 |
| MoE 计算 | 4234.801 | 12.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2144.063 | 6.3% | 1 |
| GEMM | 893.278 | 2.6% | 4 |
| Elementwise / Norm | 32.534 | 0.1% | 3 |
| **合计** | **33822.595** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.778417` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.794493` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.774932` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 29114.088 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15966.029 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1030.888 ms |
| MFU(Σ sol_math / 每步实测) | 54.84% |
| MBU(Σ sol_mem / 每步实测)  | 3.54% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.86** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 16463.541 | 56.5% | 1 |
| Attention | 11502.431 | 39.5% | 1 |
| MoE 计算 | 859.665 | 3.0% | 1 |
| GEMM | 181.335 | 0.6% | 4 |
| Elementwise / Norm | 107.116 | 0.4% | 3 |
| **合计** | **29114.088** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.793372` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798333` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.792277` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 16454.812 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 10015.373 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 471.770 ms |
| MFU(Σ sol_math / 每步实测) | 60.87% |
| MBU(Σ sol_mem / 每步实测)  | 2.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **44.46** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 14055.189 | 85.4% | 1 |
| MoE 计算 | 1122.277 | 6.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 990.106 | 6.0% | 1 |
| GEMM | 236.730 | 1.4% | 4 |
| Elementwise / Norm | 50.509 | 0.3% | 3 |
| **合计** | **16454.812** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786019` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796458` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.783736` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 38133.414 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 21536.603 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1224.947 ms |
| MFU(Σ sol_math / 每步实测) | 56.48% |
| MBU(Σ sol_mem / 每步实测)  | 3.21% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.86** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19646.487 | 51.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 16463.541 | 43.2% | 1 |
| MoE 计算 | 1565.873 | 4.1% | 1 |
| GEMM | 330.301 | 0.9% | 4 |
| Elementwise / Norm | 127.211 | 0.3% | 3 |
| **合计** | **38133.414** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.794414` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798596` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.793491` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | gb200 | h20 | b300_sxm | h100_sxm | b200_sxm | gb300 | h800_sxm | h20_96gb | rtx4090_48gb | mi308x | rtx4090 | h200_sxm | mi355x | ppu_m530 | l20 | ascend_950pr | rtx_pro_6000 | rtx_pro_5000 | rtx5090 | ppu_m890l | ppu_m890p | 对比(vs gb200) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 185 GiB | 141 GiB | 288 GiB | 80 GiB | 180 GiB | 278 GiB | 80 GiB | 96 GiB | 48 GiB | 192 GiB | 24 GiB | 141 GiB | 288 GiB | 64 GiB | 48 GiB | 128 GiB | 96 GiB | 72 GiB | 32 GiB | 96 GiB | 144 GiB | h20=0.76×, b300_sxm=1.56×, h100_sxm=0.43×, b200_sxm=0.97×, gb300=1.50×, h800_sxm=0.43×, h20_96gb=0.52×, rtx4090_48gb=0.26×, mi308x=1.04×, rtx4090=0.13×, h200_sxm=0.76×, mi355x=1.56×, ppu_m530=0.35×, l20=0.26×, ascend_950pr=0.69×, rtx_pro_6000=0.52×, rtx_pro_5000=0.39×, rtx5090=0.17×, ppu_m890l=0.52×, ppu_m890p=0.78× |
| HBM 带宽 | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 4.1 TB/s | 1.0 TB/s | 5.3 TB/s | 1.0 TB/s | 4.8 TB/s | 8.0 TB/s | 2.4 TB/s | 0.9 TB/s | 1.6 TB/s | 1.6 TB/s | 1.3 TB/s | 1.8 TB/s | 3.4 TB/s | 3.4 TB/s | h20=0.51×, b300_sxm=1.00×, h100_sxm=0.42×, b200_sxm=1.00×, gb300=1.00×, h800_sxm=0.42×, h20_96gb=0.51×, rtx4090_48gb=0.13×, mi308x=0.66×, rtx4090=0.13×, h200_sxm=0.60×, mi355x=1.00×, ppu_m530=0.30×, l20=0.11×, ascend_950pr=0.20×, rtx_pro_6000=0.20×, rtx_pro_5000=0.17×, rtx5090=0.23×, ppu_m890l=0.42×, ppu_m890p=0.42× |
| BF16/FP16 TFLOPS | 2500 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 148 TFLOPS | 330 TFLOPS | 203 TFLOPS | 330 TFLOPS | 989 TFLOPS | 2517 TFLOPS | 246 TFLOPS | 239 TFLOPS | 425 TFLOPS | 468 TFLOPS | 274 TFLOPS | 419 TFLOPS | 383 TFLOPS | 415 TFLOPS | h20=0.06×, b300_sxm=0.90×, h100_sxm=0.40×, b200_sxm=0.90×, gb300=1.00×, h800_sxm=0.40×, h20_96gb=0.06×, rtx4090_48gb=0.13×, mi308x=0.08×, rtx4090=0.13×, h200_sxm=0.40×, mi355x=1.01×, ppu_m530=0.10×, l20=0.10×, ascend_950pr=0.17×, rtx_pro_6000=0.19×, rtx_pro_5000=0.11×, rtx5090=0.17×, ppu_m890l=0.15×, ppu_m890p=0.17× |
| FP8 TFLOPS | 5000 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 1979 TFLOPS | 296 TFLOPS | 661 TFLOPS | 406 TFLOPS | 661 TFLOPS | 1978 TFLOPS | 5033 TFLOPS | 491 TFLOPS | 478 TFLOPS | 800 TFLOPS | 1000 TFLOPS | 549 TFLOPS | 838 TFLOPS | 766 TFLOPS | 830 TFLOPS | h20=0.06×, b300_sxm=0.90×, h100_sxm=0.40×, b200_sxm=0.90×, gb300=1.00×, h800_sxm=0.40×, h20_96gb=0.06×, rtx4090_48gb=0.13×, mi308x=0.08×, rtx4090=0.13×, h200_sxm=0.40×, mi355x=1.01×, ppu_m530=0.10×, l20=0.10×, ascend_950pr=0.16×, rtx_pro_6000=0.20×, rtx_pro_5000=0.11×, rtx5090=0.17×, ppu_m890l=0.15×, ppu_m890p=0.17× |
| FP4 TFLOPS | 10000 TFLOPS | — | 13125 TFLOPS | — | 9000 TFLOPS | 15000 TFLOPS | — | — | — | — | — | — | 10066 TFLOPS | 982 TFLOPS | — | 1600 TFLOPS | 2000 TFLOPS | 1098 TFLOPS | 1678 TFLOPS | 1532 TFLOPS | 1660 TFLOPS | h20=—, b300_sxm=1.31×, h100_sxm=—, b200_sxm=0.90×, gb300=1.50×, h800_sxm=—, h20_96gb=—, rtx4090_48gb=—, mi308x=—, rtx4090=—, h200_sxm=—, mi355x=1.01×, ppu_m530=0.10×, l20=—, ascend_950pr=0.16×, rtx_pro_6000=0.20×, rtx_pro_5000=0.11×, rtx5090=0.17×, ppu_m890l=0.15×, ppu_m890p=0.17× |
| TDP | 1200 W | 400 W | 1400 W | 700 W | 1000 W | 1400 W | 700 W | 500 W | 450 W | 650 W | 450 W | 700 W | 750 W | 450 W | 275 W | 600 W | 600 W | 250 W | 575 W | 850 W | 1000 W | h20=0.33×, b300_sxm=1.17×, h100_sxm=0.58×, b200_sxm=0.83×, gb300=1.17×, h800_sxm=0.58×, h20_96gb=0.42×, rtx4090_48gb=0.38×, mi308x=0.54×, rtx4090=0.38×, h200_sxm=0.58×, mi355x=0.62×, ppu_m530=0.38×, l20=0.23×, ascend_950pr=0.50×, rtx_pro_6000=0.50×, rtx_pro_5000=0.21×, rtx5090=0.48×, ppu_m890l=0.71×, ppu_m890p=0.83× |
| SM 架构版本 | 100 | 90 | 103 | 90 | 100 | 103 | 90 | 90 | 89 | 0 | 89 | 90 | 0 | 0 | 89 | 0 | 100 | 100 | 100 | 0 | 0 | — |
| 每节点 GPU 数 | 4 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 4 | 8 | 8 | 8 | 64 | 64 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 200 GB/s | 450 GB/s | 28 GB/s | 448 GB/s | 28 GB/s | 450 GB/s | 538 GB/s | 400 GB/s | 25 GB/s | 150 GB/s | 48 GB/s | 48 GB/s | 48 GB/s | 800 GB/s | 800 GB/s | h20=0.50×, b300_sxm=1.00×, h100_sxm=0.50×, b200_sxm=1.00×, gb300=1.00×, h800_sxm=0.22×, h20_96gb=0.50×, rtx4090_48gb=0.03×, mi308x=0.50×, rtx4090=0.03×, h200_sxm=0.50×, mi355x=0.60×, ppu_m530=0.44×, l20=0.03×, ascend_950pr=0.17×, rtx_pro_6000=0.05×, rtx_pro_5000=0.05×, rtx5090=0.05×, ppu_m890l=0.89×, ppu_m890p=0.89× |
| 节点间单 GPU 带宽 | 900 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 800 GB/s | h20=0.06×, b300_sxm=0.11×, h100_sxm=0.06×, b200_sxm=0.11×, gb300=1.00×, h800_sxm=0.06×, h20_96gb=0.06×, rtx4090_48gb=0.06×, mi308x=0.06×, rtx4090=0.06×, h200_sxm=0.06×, mi355x=0.06×, ppu_m530=0.44×, l20=0.06×, ascend_950pr=0.06×, rtx_pro_6000=0.06×, rtx_pro_5000=0.06×, rtx5090=0.06×, ppu_m890l=0.89×, ppu_m890p=0.89× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | fullmesh | pcie | nvswitch | fullmesh | icn_switch | pcie | fullmesh | pcie | pcie | pcie | icn_switch | icn_switch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | h20=1.00×, b300_sxm=2.00×, h100_sxm=1.00×, b200_sxm=2.00×, gb300=1.00×, h800_sxm=1.00×, h20_96gb=1.00×, rtx4090_48gb=0.50×, mi308x=1.00×, rtx4090=0.50×, h200_sxm=1.00×, mi355x=1.00×, ppu_m530=2.00×, l20=0.50×, ascend_950pr=1.00×, rtx_pro_6000=1.00×, rtx_pro_5000=1.00×, rtx5090=1.00×, ppu_m890l=2.00×, ppu_m890p=2.00× |

## 端到端对比

| 指标 | gb200 | h20 | b300_sxm | h100_sxm | b200_sxm | gb300 | h800_sxm | h20_96gb | rtx4090_48gb | mi308x | rtx4090 | h200_sxm | mi355x | ppu_m530 | l20 | ascend_950pr | rtx_pro_6000 | rtx_pro_5000 | rtx5090 | ppu_m890l | ppu_m890p | 对比(vs gb200) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 64 | 8 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 4 | 8 | 8 | 8 | 64 | 64 | — |
| TTFT | 9935.556 ms | 148034.786 ms | 10693.955 ms | 25230.739 ms | 10839.365 ms | 9796.756 ms | 29619.302 ms | 148034.786 ms | 121547.429 ms | 109654.293 ms | 121547.429 ms | 25199.994 ms | 11696.102 ms | 86769.574 ms | 153050.288 ms | 61010.309 ms | 76448.483 ms | 107389.633 ms | 81645.341 ms | 55174.226 ms | 51080.091 ms | h20=14.90×, b300_sxm=1.08×, h100_sxm=2.54×, b200_sxm=1.09×, gb300=0.99×, h800_sxm=2.98×, h20_96gb=14.90×, rtx4090_48gb=12.23×, mi308x=11.04×, rtx4090=12.23×, h200_sxm=2.54×, mi355x=1.18×, ppu_m530=8.73×, l20=15.40×, ascend_950pr=6.14×, rtx_pro_6000=7.69×, rtx_pro_5000=10.81×, rtx5090=8.22×, ppu_m890l=5.55×, ppu_m890p=5.14×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20=—, b300_sxm=—, h100_sxm=—, b200_sxm=—, gb300=—, h800_sxm=—, h20_96gb=—, rtx4090_48gb=—, mi308x=—, rtx4090=—, h200_sxm=—, mi355x=—, ppu_m530=—, l20=—, ascend_950pr=—, rtx_pro_6000=—, rtx_pro_5000=—, rtx5090=—, ppu_m890l=—, ppu_m890p=—  (越低越好) |
| tokens/s/gpu | 0.101 | 0.007 | 0.094 | 0.040 | 0.092 | 0.102 | 0.034 | 0.007 | 0.008 | 0.009 | 0.008 | 0.040 | 0.085 | 0.012 | 0.007 | 0.016 | 0.013 | 0.009 | 0.012 | 0.018 | 0.020 | h20=0.07×, b300_sxm=0.93×, h100_sxm=0.40×, b200_sxm=0.91×, gb300=1.01×, h800_sxm=0.34×, h20_96gb=0.07×, rtx4090_48gb=0.08×, mi308x=0.09×, rtx4090=0.08×, h200_sxm=0.40×, mi355x=0.84×, ppu_m530=0.12×, l20=0.07×, ascend_950pr=0.16×, rtx_pro_6000=0.13×, rtx_pro_5000=0.09×, rtx5090=0.12×, ppu_m890l=0.18×, ppu_m890p=0.20×  (越高越好) |
| Σ sol_math(SDK 口径) | 5842.992 ms | 91232.854 ms | 6278.203 ms | 15146.773 ms | 6394.530 ms | 5731.952 ms | 17340.736 ms | 91232.854 ms | 68341.148 ms | 67376.419 ms | 68341.148 ms | 15146.773 ms | 6717.355 ms | 52429.040 ms | 87014.132 ms | 35719.101 ms | 42864.707 ms | 61747.354 ms | 46077.174 ms | 33389.972 ms | 30891.575 ms | h20=15.61×, b300_sxm=1.07×, h100_sxm=2.59×, b200_sxm=1.09×, gb300=0.98×, h800_sxm=2.97×, h20_96gb=15.61×, rtx4090_48gb=11.70×, mi308x=11.53×, rtx4090=11.70×, h200_sxm=2.59×, mi355x=1.15×, ppu_m530=8.97×, l20=14.89×, ascend_950pr=6.11×, rtx_pro_6000=7.34×, rtx_pro_5000=10.57×, rtx5090=7.89×, ppu_m890l=5.71×, ppu_m890p=5.29×  (越低越好) |
| Σ sol_mem(SDK 口径) | 397.307 ms | 879.728 ms | 402.596 ms | 1076.682 ms | 402.596 ms | 397.307 ms | 1076.682 ms | 879.728 ms | 3578.257 ms | 680.544 ms | 3578.257 ms | 751.434 ms | 402.596 ms | 1324.358 ms | 4174.633 ms | 2043.204 ms | 2016.763 ms | 2396.407 ms | 1789.317 ms | 934.841 ms | 934.841 ms | h20=2.21×, b300_sxm=1.01×, h100_sxm=2.71×, b200_sxm=1.01×, gb300=1.00×, h800_sxm=2.71×, h20_96gb=2.21×, rtx4090_48gb=9.01×, mi308x=1.71×, rtx4090=9.01×, h200_sxm=1.89×, mi355x=1.01×, ppu_m530=3.33×, l20=10.51×, ascend_950pr=5.14×, rtx_pro_6000=5.08×, rtx_pro_5000=6.03×, rtx5090=4.50×, ppu_m890l=2.35×, ppu_m890p=2.35×  (越低越好) |
| MFU | 58.81 % | 61.63 % | 58.71 % | 60.03 % | 58.99 % | 58.51 % | 58.55 % | 61.63 % | 56.23 % | 61.44 % | 56.23 % | 60.11 % | 57.43 % | 60.42 % | 56.85 % | 58.55 % | 56.07 % | 57.50 % | 56.44 % | 60.52 % | 60.48 % | h20=1.05×, b300_sxm=1.00×, h100_sxm=1.02×, b200_sxm=1.00×, gb300=0.99×, h800_sxm=1.00×, h20_96gb=1.05×, rtx4090_48gb=0.96×, mi308x=1.04×, rtx4090=0.96×, h200_sxm=1.02×, mi355x=0.98×, ppu_m530=1.03×, l20=0.97×, ascend_950pr=1.00×, rtx_pro_6000=0.95×, rtx_pro_5000=0.98×, rtx5090=0.96×, ppu_m890l=1.03×, ppu_m890p=1.03×  (越高越好) |
| MBU | 4.00 % | 0.59 % | 3.76 % | 4.27 % | 3.71 % | 4.06 % | 3.64 % | 0.59 % | 2.94 % | 0.62 % | 2.94 % | 2.98 % | 3.44 % | 1.53 % | 2.73 % | 3.35 % | 2.64 % | 2.23 % | 2.19 % | 1.69 % | 1.83 % | h20=0.15×, b300_sxm=0.94×, h100_sxm=1.07×, b200_sxm=0.93×, gb300=1.01×, h800_sxm=0.91×, h20_96gb=0.15×, rtx4090_48gb=0.74×, mi308x=0.16×, rtx4090=0.74×, h200_sxm=0.75×, mi355x=0.86×, ppu_m530=0.38×, l20=0.68×, ascend_950pr=0.84×, rtx_pro_6000=0.66×, rtx_pro_5000=0.56×, rtx5090=0.55×, ppu_m890l=0.42×, ppu_m890p=0.46×  (越高越好) |
| 显存合计 / 容量 | 75.0 / 185 GiB (✅) | 151.3 / 141 GiB (❌ OOM) | 114.4 / 288 GiB (✅) | 151.3 / 80 GiB (❌ OOM) | 114.4 / 180 GiB (✅) | 75.0 / 278 GiB (✅) | 151.3 / 80 GiB (❌ OOM) | 151.3 / 96 GiB (❌ OOM) | 151.3 / 48 GiB (❌ OOM) | 151.3 / 192 GiB (✅) | 151.3 / 24 GiB (❌ OOM) | 151.3 / 141 GiB (❌ OOM) | 114.4 / 288 GiB (✅) | 75.0 / 64 GiB (❌ OOM) | 151.3 / 48 GiB (❌ OOM) | 159.4 / 128 GiB (❌ OOM) | 114.4 / 96 GiB (❌ OOM) | 114.4 / 72 GiB (❌ OOM) | 114.4 / 32 GiB (❌ OOM) | 75.0 / 96 GiB (✅) | 75.0 / 144 GiB (✅) | — |

## 大类耗时对比

| 算子大类 | gb200 | h20 | b300_sxm | h100_sxm | b200_sxm | gb300 | h800_sxm | h20_96gb | rtx4090_48gb | mi308x | rtx4090 | h200_sxm | mi355x | ppu_m530 | l20 | ascend_950pr | rtx_pro_6000 | rtx_pro_5000 | rtx5090 | ppu_m890l | ppu_m890p | 差值(vs gb200) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 7717.877 ms | 130369.549 ms | 8575.419 ms | 19509.295 ms | 8575.419 ms | 7717.877 ms | 19509.295 ms | 130369.549 ms | 58468.767 ms | 95047.750 ms | 58468.767 ms | 19509.295 ms | 7666.969 ms | 78433.712 ms | 80730.934 ms | 45399.278 ms | 41227.977 ms | 70418.588 ms | 46049.387 ms | 50377.789 ms | 46493.237 ms | +122651.671 ms | 16.89× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1758.291 ms | 3514.142 ms | 1758.291 ms | 3514.142 ms | 1758.291 ms | 1758.291 ms | 7903.769 ms | 3514.142 ms | 56440.501 ms | 4285.686 ms | 56440.501 ms | 3514.142 ms | 3572.475 ms | 3953.104 ms | 63213.069 ms | 12795.067 ms | 32924.642 ms | 32924.642 ms | 32924.642 ms | 1977.772 ms | 1977.772 ms | +1755.851 ms | 2.00× |
| MoE 计算 | 343.866 ms | 11617.088 ms | 261.993 ms | 1738.452 ms | 382.073 ms | 229.244 ms | 1737.574 ms | 11617.088 ms | 5202.206 ms | 8469.601 ms | 5202.206 ms | 1738.452 ms | 341.611 ms | 3501.689 ms | 7193.846 ms | 2149.161 ms | 1719.329 ms | 3131.747 ms | 2049.260 ms | 2244.555 ms | 2071.481 ms | +11273.223 ms | 33.78× |
| GEMM | 72.534 ms | 2450.480 ms | 55.264 ms | 366.705 ms | 80.594 ms | 48.356 ms | 366.519 ms | 2450.480 ms | 1097.340 ms | 1786.557 ms | 1097.340 ms | 366.705 ms | 72.059 ms | 738.637 ms | 1517.452 ms | 453.339 ms | 362.671 ms | 660.603 ms | 432.266 ms | 473.461 ms | 436.953 ms | +2377.945 ms | 33.78× |
| Elementwise / Norm | 42.988 ms | 83.528 ms | 42.988 ms | 102.145 ms | 42.988 ms | 42.988 ms | 102.145 ms | 83.528 ms | 338.614 ms | 64.699 ms | 338.614 ms | 71.400 ms | 42.988 ms | 142.432 ms | 394.988 ms | 213.463 ms | 213.864 ms | 254.053 ms | 189.786 ms | 100.649 ms | 100.649 ms | +40.540 ms | 1.94× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.0**,`gb200` = **0.1**,后者高 **14.43×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `gb200` ms(占比) |
|---|---|---|
| Attention | 130369.549  (88.1%) | 7717.877  (77.7%) |
| MoE 计算 | 11617.088  (7.8%) | 343.866  (3.5%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3514.142  (2.4%) | 1758.291  (17.7%) |
| GEMM | 2450.480  (1.7%) | 72.534  (0.7%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **130369.55 ms**,占 88%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 5.000e+15,`gb200` = 2.960e+14(差 **0.06×**)。  若 `h20` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 2202188.32 ms(省 -2071818.77 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **11617.09 ms**,占 8%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 5.000e+15,`gb200` = 2.960e+14(差 **0.06×**)。  若 `h20` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 196234.60 ms(省 -184617.51 ms),TTFT 放松后 max batch 才能拉大。

> ⚠️ **`h20` 上 OOM**,另一个系统装得下 —— 通常源于 HBM 容量差异,对比表的 HBM 容量 行直接解释。


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 9935.556 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5842.992 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 397.307 ms |
| MFU(Σ sol_math / 每步实测) | 58.81% |
| MBU(Σ sol_mem / 每步实测)  | 4.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.98** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 7717.877 | 77.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1758.291 | 17.7% | 1 |
| MoE 计算 | 343.866 | 3.5% | 1 |
| GEMM | 72.534 | 0.7% | 4 |
| Elementwise / Norm | 42.988 | 0.4% | 3 |
| **合计** | **9935.556** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795837` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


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
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 148034.786 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 91232.854 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 879.728 ms |
| MFU(Σ sol_math / 每步实测) | 61.63% |
| MBU(Σ sol_mem / 每步实测)  | 0.59% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 130369.549 | 88.1% | 1 |
| MoE 计算 | 11617.088 | 7.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3514.142 | 2.4% | 1 |
| GEMM | 2450.480 | 1.7% | 4 |
| Elementwise / Norm | 83.528 | 0.1% | 3 |
| **合计** | **148034.786** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.791511` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797861` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.790114` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 10693.955 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6278.203 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 402.596 ms |
| MFU(Σ sol_math / 每步实测) | 58.71% |
| MBU(Σ sol_mem / 每步实测)  | 3.76% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 8575.419 | 80.2% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1758.291 | 16.4% | 1 |
| MoE 计算 | 261.993 | 2.4% | 1 |
| GEMM | 55.264 | 0.5% | 4 |
| Elementwise / Norm | 42.988 | 0.4% | 3 |
| **合计** | **10693.955** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795837` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 25230.739 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15146.773 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1076.682 ms |
| MFU(Σ sol_math / 每步实测) | 60.03% |
| MBU(Σ sol_mem / 每步实测)  | 4.27% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19509.295 | 77.3% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3514.142 | 13.9% | 1 |
| MoE 计算 | 1738.452 | 6.9% | 1 |
| GEMM | 366.705 | 1.5% | 4 |
| Elementwise / Norm | 102.145 | 0.4% | 3 |
| **合计** | **25230.739** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.793051` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798251` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.791904` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 10839.365 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6394.530 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 402.596 ms |
| MFU(Σ sol_math / 每步实测) | 58.99% |
| MBU(Σ sol_mem / 每步实测)  | 3.71% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 8575.419 | 79.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1758.291 | 16.2% | 1 |
| MoE 计算 | 382.073 | 3.5% | 1 |
| GEMM | 80.594 | 0.7% | 4 |
| Elementwise / Norm | 42.988 | 0.4% | 3 |
| **合计** | **10839.365** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795837` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 9796.756 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5731.952 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 397.307 ms |
| MFU(Σ sol_math / 每步实测) | 58.51% |
| MBU(Σ sol_mem / 每步实测)  | 4.06% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.98** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 7717.877 | 78.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1758.291 | 17.9% | 1 |
| MoE 计算 | 229.244 | 2.3% | 1 |
| GEMM | 48.356 | 0.5% | 4 |
| Elementwise / Norm | 42.988 | 0.4% | 3 |
| **合计** | **9796.756** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795837` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 29619.302 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 17340.736 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1076.682 ms |
| MFU(Σ sol_math / 每步实测) | 58.55% |
| MBU(Σ sol_mem / 每步实测)  | 3.64% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19509.295 | 65.9% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7903.769 | 26.7% | 1 |
| MoE 计算 | 1737.574 | 5.9% | 1 |
| GEMM | 366.519 | 1.2% | 4 |
| Elementwise / Norm | 102.145 | 0.3% | 3 |
| **合计** | **29619.302** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.793051` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798251` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.791904` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 148034.786 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 91232.854 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 879.728 ms |
| MFU(Σ sol_math / 每步实测) | 61.63% |
| MBU(Σ sol_mem / 每步实测)  | 0.59% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 130369.549 | 88.1% | 1 |
| MoE 计算 | 11617.088 | 7.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3514.142 | 2.4% | 1 |
| GEMM | 2450.480 | 1.7% | 4 |
| Elementwise / Norm | 83.528 | 0.1% | 3 |
| **合计** | **148034.786** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.791511` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797861` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.790114` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 121547.429 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 68341.148 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 3578.257 ms |
| MFU(Σ sol_math / 每步实测) | 56.23% |
| MBU(Σ sol_mem / 每步实测)  | 2.94% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 58468.767 | 48.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 56440.501 | 46.4% | 1 |
| MoE 计算 | 5202.206 | 4.3% | 1 |
| GEMM | 1097.340 | 0.9% | 4 |
| Elementwise / Norm | 338.614 | 0.3% | 3 |
| **合计** | **121547.429** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.797896` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799473` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.797547` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 109654.293 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 67376.419 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 680.544 ms |
| MFU(Σ sol_math / 每步实测) | 61.44% |
| MBU(Σ sol_mem / 每步实测)  | 0.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 95047.750 | 86.7% | 1 |
| MoE 计算 | 8469.601 | 7.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4285.686 | 3.9% | 1 |
| GEMM | 1786.557 | 1.6% | 4 |
| Elementwise / Norm | 64.699 | 0.1% | 3 |
| **合计** | **109654.293** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.789061` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797237` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.787267` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 121547.429 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 68341.148 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 3578.257 ms |
| MFU(Σ sol_math / 每步实测) | 56.23% |
| MBU(Σ sol_mem / 每步实测)  | 2.94% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 58468.767 | 48.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 56440.501 | 46.4% | 1 |
| MoE 计算 | 5202.206 | 4.3% | 1 |
| GEMM | 1097.340 | 0.9% | 4 |
| Elementwise / Norm | 338.614 | 0.3% | 3 |
| **合计** | **121547.429** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.797896` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799473` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.797547` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 25199.994 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15146.773 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 751.434 ms |
| MFU(Σ sol_math / 每步实测) | 60.11% |
| MBU(Σ sol_mem / 每步实测)  | 2.98% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19509.295 | 77.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3514.142 | 13.9% | 1 |
| MoE 计算 | 1738.452 | 6.9% | 1 |
| GEMM | 366.705 | 1.5% | 4 |
| Elementwise / Norm | 71.400 | 0.3% | 3 |
| **合计** | **25199.994** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.79008` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797497` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.78845` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 11696.102 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6717.355 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 402.596 ms |
| MFU(Σ sol_math / 每步实测) | 57.43% |
| MBU(Σ sol_mem / 每步实测)  | 3.44% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 7666.969 | 65.6% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3572.475 | 30.5% | 1 |
| MoE 计算 | 341.611 | 2.9% | 1 |
| GEMM | 72.059 | 0.6% | 4 |
| Elementwise / Norm | 42.988 | 0.4% | 3 |
| **合计** | **11696.102** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795837` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 86769.574 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 52429.040 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1324.358 ms |
| MFU(Σ sol_math / 每步实测) | 60.42% |
| MBU(Σ sol_mem / 每步实测)  | 1.53% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.98** / 64.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 78433.712 | 90.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3953.104 | 4.6% | 1 |
| MoE 计算 | 3501.689 | 4.0% | 1 |
| GEMM | 738.637 | 0.9% | 4 |
| Elementwise / Norm | 142.432 | 0.2% | 3 |
| **合计** | **86769.574** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.795009` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798746` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.794183` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 153050.288 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 87014.132 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 4174.633 ms |
| MFU(Σ sol_math / 每步实测) | 56.85% |
| MBU(Σ sol_mem / 每步实测)  | 2.73% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 80730.934 | 52.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 63213.069 | 41.3% | 1 |
| MoE 计算 | 7193.846 | 4.7% | 1 |
| GEMM | 1517.452 | 1.0% | 4 |
| Elementwise / Norm | 394.988 | 0.3% | 3 |
| **合计** | **153050.288** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.798196` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799548` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.797896` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 61010.309 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 35719.101 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2043.204 ms |
| MFU(Σ sol_math / 每步实测) | 58.55% |
| MBU(Σ sol_mem / 每步实测)  | 3.35% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 94.17 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **159.43** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 45399.278 | 74.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12795.067 | 21.0% | 1 |
| MoE 计算 | 2149.161 | 3.5% | 1 |
| GEMM | 453.339 | 0.7% | 4 |
| Elementwise / Norm | 213.463 | 0.3% | 3 |
| **合计** | **61010.309** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.796666` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799164` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.796113` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 76448.483 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 42864.707 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2016.763 ms |
| MFU(Σ sol_math / 每步实测) | 56.07% |
| MBU(Σ sol_mem / 每步实测)  | 2.64% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 41227.977 | 53.9% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 32924.642 | 43.1% | 1 |
| MoE 计算 | 1719.329 | 2.2% | 1 |
| GEMM | 362.671 | 0.5% | 4 |
| Elementwise / Norm | 213.864 | 0.3% | 3 |
| **合计** | **76448.483** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.796672` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799165` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.79612` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 107389.633 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 61747.354 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2396.407 ms |
| MFU(Σ sol_math / 每步实测) | 57.50% |
| MBU(Σ sol_mem / 每步实测)  | 2.23% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 70418.588 | 65.6% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 32924.642 | 30.7% | 1 |
| MoE 计算 | 3131.747 | 2.9% | 1 |
| GEMM | 660.603 | 0.6% | 4 |
| Elementwise / Norm | 254.053 | 0.2% | 3 |
| **合计** | **107389.633** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.797197` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799297` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.796732` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 81645.341 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 46077.174 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1789.317 ms |
| MFU(Σ sol_math / 每步实测) | 56.44% |
| MBU(Σ sol_mem / 每步实测)  | 2.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 46049.387 | 56.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 32924.642 | 40.3% | 1 |
| MoE 计算 | 2049.260 | 2.5% | 1 |
| GEMM | 432.266 | 0.5% | 4 |
| Elementwise / Norm | 189.786 | 0.2% | 3 |
| **合计** | **81645.341** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.796251` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799059` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.795629` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 55174.226 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 33389.972 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 934.841 ms |
| MFU(Σ sol_math / 每步实测) | 60.52% |
| MBU(Σ sol_mem / 每步实测)  | 1.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.98** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 50377.789 | 91.3% | 1 |
| MoE 计算 | 2244.555 | 4.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1977.772 | 3.6% | 1 |
| GEMM | 473.461 | 0.9% | 4 |
| Elementwise / Norm | 100.649 | 0.2% | 3 |
| **合计** | **55174.226** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792948` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798225` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.791784` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| TTFT(单请求 prefill) | 51080.091 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 30891.575 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 934.841 ms |
| MFU(Σ sol_math / 每步实测) | 60.48% |
| MBU(Σ sol_mem / 每步实测)  | 1.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.98** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 46493.237 | 91.0% | 1 |
| MoE 计算 | 2071.481 | 4.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1977.772 | 3.9% | 1 |
| GEMM | 436.953 | 0.9% | 4 |
| Elementwise / Norm | 100.649 | 0.2% | 3 |
| **合计** | **51080.091** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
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
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792948` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798225` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.791784` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

