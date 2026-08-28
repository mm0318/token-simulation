# Prefill 拆解分析

```bash
python -m tools.prefill_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e ppu_m890p ppu_m890l ppu_m530 --model MiniMaxAI/MiniMax-M2.5 --best-parallel --wordy --quant best --db-mode sol empirical --ttft-slo 5 --isl 4000 32000 64000 --report results/llm-prefill-MiniMax-M2.5.md
```
# 紧凑汇总

> **模型**:MiniMaxAI/MiniMax-M2.5  **量化**:`nvfp4`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k TTFT | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k TTFT | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k TTFT | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `b300_sxm` | `SOL` | 1/8/8 | 64 | 2.20s | **116595** | 95.1% | 10.44x | 11 | 4.69s | **75100** | 95.7% | 12.14x | 4 | 4.80s | **53376** | 96.1% | 13.03x |
| `mi308x` | `SOL` | 1/8/8 | 17 | 4.84s | **14046** | 99.1% | 1.26x | 1 | 3.96s | **8080** | 99.2% | 1.31x | 1 | 11.76s | **5440** | 99.3% | 1.33x |
| `rtx5090` | `SOL` | 1/8/8 | 5 | 2.59s | **7734** | 98.7% | 0.69x | 1 | 4.95s | **6464** | 98.7% | 1.04x | 1 | 11.76s | **5440** | 98.8% | 1.33x |
| `ppu_m890l` | `SOL` | 1/64/64 | 44 | 4.33s | **40665** | 95.8% | 3.64x | 2 | 3.36s | **19065** | 96.7% | 3.08x | 1 | 5.39s | **11865** | 97.3% | 2.90x |
| `l20` | `SOL` | 1/8/8 | 4 | 4.26s | **3754** | 98.6% | 0.34x | 1 | 9.95s | **3216** | 98.7% | 0.52x | 1 | 23.17s | **2760** | 98.7% | 0.67x |
| `h800_sxm` | `SOL` | 1/8/8 | 23 | 3.62s | **25424** | 97.5% | 2.28x | 2 | 3.21s | **19952** | 97.7% | 3.22x | 1 | 4.00s | **16016** | 97.8% | 3.91x |
| `rtx_pro_6000` | `SOL` | 1/8/8 | 9 | 4.57s | **7872** | 98.4% | 0.71x | 1 | 4.75s | **6740** | 98.5% | 1.09x | 1 | 11.06s | **5792** | 98.5% | 1.41x |
| `rtx4090_48gb` | `SOL` | 1/8/8 | 5 | 4.59s | **4354** | 98.6% | 0.39x | 1 | 8.38s | **3816** | 98.6% | 0.62x | 1 | 19.12s | **3344** | 98.7% | 0.82x |
| `h20` | `SOL` | 1/8/8 | 13 | 4.66s | **11165** | 99.1% | 1.00x | 1 | 5.17s | **6188** | 99.2% | 1.00x | 1 | 15.62s | **4096** | 99.3% | 1.00x |
| `mi355x` | `SOL` | 1/8/8 | 64 | 3.87s | **66092** | 97.3% | 5.92x | 8 | 4.96s | **51628** | 97.5% | 8.34x | 3 | 4.65s | **41296** | 97.6% | 10.08x |
| `h100_sxm` | `SOL` | 1/8/8 | 23 | 2.24s | **40984** | 96.0% | 3.67x | 2 | 2.25s | **28416** | 96.3% | 4.59x | 1 | 3.04s | **21048** | 96.6% | 5.14x |
| `rtx_pro_5000` | `SOL` | 1/8/8 | 9 | 4.97s | **7246** | 98.3% | 0.65x | 1 | 5.66s | **5652** | 98.4% | 0.91x | 1 | 14.16s | **4520** | 98.5% | 1.10x |
| `h20_96gb` | `SOL` | 1/8/8 | 13 | 4.66s | **11165** | 99.1% | 1.00x | 1 | 5.17s | **6188** | 99.2% | 1.00x | 1 | 15.62s | **4096** | 99.3% | 1.00x |
| `ascend_950pr` | `SOL` | 1/4/4 | 20 | 4.94s | **16203** | 96.7% | 1.45x | 1 | 2.83s | **11312** | 97.0% | 1.83x | 1 | 7.61s | **8416** | 97.2% | 2.05x |
| `ppu_m530` | `SOL` | 1/64/64 | 28 | 4.61s | **24277** | 96.5% | 2.17x | 1 | 2.71s | **11811** | 97.2% | 1.91x | 1 | 8.60s | **7446** | 97.7% | 1.82x |
| `rtx4090` | `SOL` | 1/8/8 | 1 | 920ms | **4348** | 98.6% | 0.39x | 1 | 8.38s | **3816** | 98.6% | 0.62x | 1 | 19.12s | **3344** | 98.7% | 0.82x |
| `ppu_m890p` | `SOL` | 1/64/64 | 53 | 4.94s | **42952** | 95.6% | 3.85x | 3 | 4.70s | **20412** | 96.5% | 3.30x | 1 | 5.02s | **12760** | 97.1% | 3.12x |
| `h200_sxm` | `SOL` | 1/8/8 | 51 | 4.91s | **41507** | 97.2% | 3.72x | 4 | 4.46s | **28668** | 97.5% | 4.63x | 1 | 3.02s | **21176** | 97.7% | 5.17x |
| `b200_sxm` | `SOL` | 1/8/8 | 64 | 2.37s | **108018** | 95.5% | 9.67x | 10 | 4.48s | **71444** | 96.0% | 11.55x | 4 | 4.97s | **51504** | 96.4% | 12.57x |
| `gb200` | `SOL` | 1/64/64 | 64 | 2.30s | **111441** | 95.4% | 9.98x | 11 | 4.66s | **75538** | 95.8% | 12.21x | 4 | 4.64s | **55201** | 96.2% | 13.48x |
| `gb300` | `SOL` | 1/64/64 | 64 | 2.13s | **120146** | 95.0% | 10.76x | 12 | 4.83s | **79441** | 95.5% | 12.84x | 4 | 4.47s | **57256** | 95.9% | 13.98x |
| `h20` | `EMPIRICAL` | 1/8/8 | 9 | 4.51s | **7979** | 72.3% | 1.00x | 1 | 7.85s | **4076** | 70.1% | 1.00x | 1 | 24.49s | **2616** | 68.4% | 1.00x |
| `b300_sxm` | `EMPIRICAL` | 1/8/8 | 64 | 3.97s | **64519** | 52.4% | 8.09x | 6 | 4.49s | **42724** | 53.1% | 10.48x | 2 | 4.15s | **30816** | 53.8% | 11.78x |
| `h20_96gb` | `EMPIRICAL` | 1/8/8 | 9 | 4.51s | **7979** | 72.3% | 1.00x | 1 | 7.85s | **4076** | 70.1% | 1.00x | 1 | 24.49s | **2616** | 68.4% | 1.00x |
| `b200_sxm` | `EMPIRICAL` | 1/8/8 | 64 | 4.19s | **61160** | 53.9% | 7.67x | 6 | 4.66s | **41224** | 54.5% | 10.11x | 2 | 4.26s | **30032** | 55.0% | 11.48x |
| `h100_sxm` | `EMPIRICAL` | 1/8/8 | 23 | 3.69s | **24909** | 58.4% | 3.12x | 2 | 3.72s | **17200** | 58.5% | 4.22x | 1 | 5.04s | **12712** | 58.7% | 4.86x |
| `gb200` | `EMPIRICAL` | 1/64/64 | 64 | 4.09s | **62630** | 53.4% | 7.85x | 6 | 4.43s | **43319** | 54.0% | 10.63x | 2 | 4.00s | **32026** | 54.5% | 12.24x |
| `ascend_950pr` | `EMPIRICAL` | 1/4/4 | 11 | 4.91s | **8970** | 53.4% | 1.12x | 1 | 4.99s | **6408** | 53.9% | 1.57x | 1 | 13.23s | **4832** | 54.4% | 1.85x |
| `l20` | `EMPIRICAL` | 1/8/8 | 2 | 3.98s | **2010** | 52.7% | 0.25x | 1 | 18.29s | **1752** | 53.0% | 0.43x | 1 | 42.01s | **1520** | 53.2% | 0.58x |
| `mi308x` | `EMPIRICAL` | 1/8/8 | 12 | 4.95s | **9696** | 69.4% | 1.22x | 1 | 6.10s | **5244** | 67.9% | 1.29x | 1 | 18.61s | **3440** | 66.7% | 1.31x |
| `gb300` | `EMPIRICAL` | 1/64/64 | 64 | 3.88s | **65988** | 51.9% | 8.27x | 7 | 4.99s | **44908** | 52.6% | 11.02x | 2 | 3.89s | **32882** | 53.3% | 12.57x |
| `h800_sxm` | `EMPIRICAL` | 1/8/8 | 17 | 4.76s | **14278** | 54.7% | 1.79x | 1 | 2.82s | **11352** | 55.0% | 2.79x | 1 | 6.95s | **9216** | 55.2% | 3.52x |
| `rtx4090` | `EMPIRICAL` | 1/8/8 | 1 | 1.74s | **2302** | 52.2% | 0.29x | 1 | 15.58s | **2052** | 52.4% | 0.50x | 1 | 35.09s | **1824** | 52.6% | 0.70x |
| `h200_sxm` | `EMPIRICAL` | 1/8/8 | 31 | 4.93s | **25154** | 59.0% | 3.15x | 2 | 3.70s | **17308** | 59.1% | 4.25x | 1 | 5.01s | **12768** | 59.1% | 4.88x |
| `rtx_pro_6000` | `EMPIRICAL` | 1/8/8 | 5 | 4.89s | **4093** | 51.1% | 0.51x | 1 | 8.95s | **3576** | 51.3% | 0.88x | 1 | 20.50s | **3120** | 51.6% | 1.19x |
| `rtx4090_48gb` | `EMPIRICAL` | 1/8/8 | 2 | 3.47s | **2306** | 52.2% | 0.29x | 1 | 15.58s | **2052** | 52.4% | 0.50x | 1 | 35.09s | **1824** | 52.6% | 0.70x |
| `ppu_m890l` | `EMPIRICAL` | 1/64/64 | 33 | 4.95s | **26688** | 63.8% | 3.34x | 1 | 2.69s | **11904** | 62.9% | 2.92x | 1 | 8.77s | **7301** | 62.3% | 2.79x |
| `ppu_m890p` | `EMPIRICAL` | 1/64/64 | 35 | 5.00s | **28008** | 63.2% | 3.51x | 1 | 2.52s | **12712** | 62.4% | 3.12x | 1 | 8.16s | **7841** | 62.0% | 3.00x |
| `mi355x` | `EMPIRICAL` | 1/8/8 | 44 | 4.98s | **35334** | 51.9% | 4.43x | 4 | 4.53s | **28268** | 52.3% | 6.94x | 1 | 2.78s | **22992** | 52.7% | 8.79x |
| `ppu_m530` | `EMPIRICAL` | 1/64/64 | 19 | 4.88s | **15573** | 62.5% | 1.95x | 1 | 4.38s | **7314** | 62.0% | 1.79x | 1 | 14.04s | **4558** | 61.6% | 1.74x |
| `rtx_pro_5000` | `EMPIRICAL` | 1/8/8 | 4 | 4.15s | **3859** | 52.2% | 0.48x | 1 | 10.36s | **3088** | 52.6% | 0.76x | 1 | 25.45s | **2512** | 53.0% | 0.96x |
| `rtx5090` | `EMPIRICAL` | 1/8/8 | 5 | 4.95s | **4043** | 51.4% | 0.51x | 1 | 9.27s | **3452** | 51.7% | 0.85x | 1 | 21.64s | **2960** | 52.0% | 1.13x |
| `ppu_zw810e` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | — | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |

# 执行总结 (prefill)

> **模型**:MiniMaxAI/MiniMax-M2.5  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`nvfp4` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TTFT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TTFT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TTFT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `b300_sxm` | `SOL` | 64 | 2195.6 ms | **116595** | 11 | 4687.2 ms | **75100** | 4 | 4796.1 ms | **53376** |
| `mi308x` | `SOL` | 17 | 4841.3 ms | **14046** | 1 | 3960.2 ms | **8080** | 1 | 11762.3 ms | **5440** |
| `rtx5090` | `SOL` | 5 | 2585.8 ms | **7734** | 1 | 4951.1 ms | **6464** | 1 | 11762.8 ms | **5440** |
| `ppu_m890l` | `SOL` | 44 | 4328.0 ms | **40665** | 2 | 3356.9 ms | **19065** | 1 | 5393.9 ms | **11865** |
| `l20` | `SOL` | 4 | 4262.2 ms | **3754** | 1 | 9951.1 ms | **3216** | 1 | 23165.0 ms | **2760** |
| `h800_sxm` | `SOL` | 23 | 3618.6 ms | **25424** | 2 | 3207.5 ms | **19952** | 1 | 3996.0 ms | **16016** |
| `rtx_pro_6000` | `SOL` | 9 | 4573.6 ms | **7872** | 1 | 4748.2 ms | **6740** | 1 | 11055.3 ms | **5792** |
| `rtx4090_48gb` | `SOL` | 5 | 4593.7 ms | **4354** | 1 | 8381.9 ms | **3816** | 1 | 19122.9 ms | **3344** |
| `h20` | `SOL` | 13 | 4657.3 ms | **11165** | 1 | 5172.7 ms | **6188** | 1 | 15615.3 ms | **4096** |
| `mi355x` | `SOL` | 64 | 3873.4 ms | **66092** | 8 | 4958.4 ms | **51628** | 3 | 4649.2 ms | **41296** |
| `h100_sxm` | `SOL` | 23 | 2244.8 ms | **40984** | 2 | 2252.2 ms | **28416** | 1 | 3041.0 ms | **21048** |
| `rtx_pro_5000` | `SOL` | 9 | 4968.5 ms | **7246** | 1 | 5660.0 ms | **5652** | 1 | 14160.7 ms | **4520** |
| `h20_96gb` | `SOL` | 13 | 4657.3 ms | **11165** | 1 | 5172.7 ms | **6188** | 1 | 15615.3 ms | **4096** |
| `ascend_950pr` | `SOL` | 20 | 4937.3 ms | **16203** | 1 | 2829.0 ms | **11312** | 1 | 7607.0 ms | **8416** |
| `ppu_m530` | `SOL` | 28 | 4613.5 ms | **24277** | 1 | 2709.3 ms | **11811** | 1 | 8595.1 ms | **7446** |
| `rtx4090` | `SOL` | 1 | 919.8 ms | **4348** | 1 | 8381.9 ms | **3816** | 1 | 19122.9 ms | **3344** |
| `ppu_m890p` | `SOL` | 53 | 4935.8 ms | **42952** | 3 | 4703.1 ms | **20412** | 1 | 5015.6 ms | **12760** |
| `h200_sxm` | `SOL` | 51 | 4914.9 ms | **41507** | 4 | 4464.7 ms | **28668** | 1 | 3021.8 ms | **21176** |
| `b200_sxm` | `SOL` | 64 | 2370.0 ms | **108018** | 10 | 4479.1 ms | **71444** | 4 | 4970.5 ms | **51504** |
| `gb200` | `SOL` | 64 | 2297.2 ms | **111441** | 11 | 4659.9 ms | **75538** | 4 | 4637.6 ms | **55201** |
| `gb300` | `SOL` | 64 | 2130.7 ms | **120146** | 12 | 4833.8 ms | **79441** | 4 | 4471.2 ms | **57256** |
| `h20` | `EMPIRICAL` | 9 | 4511.7 ms | **7979** | 1 | 7854.6 ms | **4076** | 1 | 24489.2 ms | **2616** |
| `b300_sxm` | `EMPIRICAL` | 64 | 3967.8 ms | **64519** | 6 | 4494.1 ms | **42724** | 2 | 4153.6 ms | **30816** |
| `h20_96gb` | `EMPIRICAL` | 9 | 4511.7 ms | **7979** | 1 | 7854.6 ms | **4076** | 1 | 24489.2 ms | **2616** |
| `b200_sxm` | `EMPIRICAL` | 64 | 4185.8 ms | **61160** | 6 | 4657.6 ms | **41224** | 2 | 4262.6 ms | **30032** |
| `h100_sxm` | `EMPIRICAL` | 23 | 3693.4 ms | **24909** | 2 | 3721.3 ms | **17200** | 1 | 5036.0 ms | **12712** |
| `gb200` | `EMPIRICAL` | 64 | 4087.5 ms | **62630** | 6 | 4432.2 ms | **43319** | 2 | 3996.8 ms | **32026** |
| `ascend_950pr` | `EMPIRICAL` | 11 | 4905.4 ms | **8970** | 1 | 4991.1 ms | **6408** | 1 | 13227.5 ms | **4832** |
| `l20` | `EMPIRICAL` | 2 | 3980.4 ms | **2010** | 1 | 18285.4 ms | **1752** | 1 | 42005.6 ms | **1520** |
| `mi308x` | `EMPIRICAL` | 12 | 4950.8 ms | **9696** | 1 | 6104.5 ms | **5244** | 1 | 18608.8 ms | **3440** |
| `gb300` | `EMPIRICAL` | 64 | 3879.5 ms | **65988** | 7 | 4988.0 ms | **44908** | 2 | 3892.8 ms | **32882** |
| `h800_sxm` | `EMPIRICAL` | 17 | 4762.4 ms | **14278** | 1 | 2818.9 ms | **11352** | 1 | 6946.4 ms | **9216** |
| `rtx4090` | `EMPIRICAL` | 1 | 1737.7 ms | **2302** | 1 | 15582.4 ms | **2052** | 1 | 35093.6 ms | **1824** |
| `h200_sxm` | `EMPIRICAL` | 31 | 4929.7 ms | **25154** | 2 | 3697.3 ms | **17308** | 1 | 5012.0 ms | **12768** |
| `rtx_pro_6000` | `EMPIRICAL` | 5 | 4886.5 ms | **4093** | 1 | 8952.9 ms | **3576** | 1 | 20500.9 ms | **3120** |
| `rtx4090_48gb` | `EMPIRICAL` | 2 | 3469.4 ms | **2306** | 1 | 15582.4 ms | **2052** | 1 | 35093.6 ms | **1824** |
| `ppu_m890l` | `EMPIRICAL` | 33 | 4946.0 ms | **26688** | 1 | 2688.3 ms | **11904** | 1 | 8766.2 ms | **7301** |
| `ppu_m890p` | `EMPIRICAL` | 35 | 4998.6 ms | **28008** | 1 | 2517.4 ms | **12712** | 1 | 8162.5 ms | **7841** |
| `mi355x` | `EMPIRICAL` | 44 | 4981.0 ms | **35334** | 4 | 4528.2 ms | **28268** | 1 | 2783.5 ms | **22992** |
| `ppu_m530` | `EMPIRICAL` | 19 | 4880.4 ms | **15573** | 1 | 4375.1 ms | **7314** | 1 | 14041.1 ms | **4558** |
| `rtx_pro_5000` | `EMPIRICAL` | 4 | 4146.4 ms | **3859** | 1 | 10359.7 ms | **3088** | 1 | 25450.9 ms | **2512** |
| `rtx5090` | `EMPIRICAL` | 5 | 4946.8 ms | **4043** | 1 | 9269.4 ms | **3452** | 1 | 21636.7 ms | **2960** |
| `ppu_zw810e` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `b300_sxm` | `SOL` | 95.1% | 11.8% | 0% | 95.7% | 10.5% | 0% | 96.1% | 9.4% | 0% |
| `mi308x` | `SOL` | 99.1% | 3.1% | 0% | 99.2% | 2.8% | 0% | 99.3% | 2.3% | 0% |
| `rtx5090` | `SOL` | 98.7% | 3.7% | 0% | 98.7% | 3.4% | 0% | 98.8% | 3.2% | 0% |
| `ppu_m890l` | `SOL` | 95.8% | 10.3% | 0% | 96.7% | 8.2% | 0% | 97.3% | 6.7% | 0% |
| `l20` | `SOL` | 98.6% | 5.5% | 0% | 98.7% | 4.9% | 0% | 98.7% | 4.5% | 0% |
| `h800_sxm` | `SOL` | 97.5% | 8.4% | 0% | 97.7% | 8.1% | 0% | 97.8% | 7.6% | 0% |
| `rtx_pro_6000` | `SOL` | 98.4% | 4.0% | 0% | 98.5% | 3.9% | 0% | 98.5% | 3.6% | 0% |
| `rtx4090_48gb` | `SOL` | 98.6% | 5.2% | 0% | 98.6% | 4.9% | 0% | 98.7% | 4.5% | 0% |
| `h20` | `SOL` | 99.1% | 3.3% | 0% | 99.2% | 2.9% | 0% | 99.3% | 2.4% | 0% |
| `mi355x` | `SOL` | 97.3% | 6.5% | 0% | 97.5% | 6.1% | 0% | 97.6% | 5.8% | 0% |
| `h100_sxm` | `SOL` | 96.0% | 13.8% | 0% | 96.3% | 12.8% | 0% | 96.6% | 11.7% | 0% |
| `rtx_pro_5000` | `SOL` | 98.3% | 4.5% | 0% | 98.4% | 4.2% | 0% | 98.5% | 3.9% | 0% |
| `h20_96gb` | `SOL` | 99.1% | 3.3% | 0% | 99.2% | 2.9% | 0% | 99.3% | 2.4% | 0% |
| `ascend_950pr` | `SOL` | 96.7% | 8.4% | 0% | 97.0% | 8.3% | 0% | 97.2% | 7.2% | 0% |
| `ppu_m530` | `SOL` | 96.5% | 8.7% | 0% | 97.2% | 7.1% | 0% | 97.7% | 5.7% | 0% |
| `rtx4090` | `SOL` | 98.6% | 7.9% | 0% | 98.6% | 4.9% | 0% | 98.7% | 4.5% | 0% |
| `ppu_m890p` | `SOL` | 95.6% | 10.9% | 0% | 96.5% | 8.7% | 0% | 97.1% | 7.1% | 0% |
| `h200_sxm` | `SOL` | 97.2% | 9.6% | 0% | 97.5% | 8.9% | 0% | 97.7% | 8.2% | 0% |
| `b200_sxm` | `SOL` | 95.5% | 10.9% | 0% | 96.0% | 9.8% | 0% | 96.4% | 8.8% | 0% |
| `gb200` | `SOL` | 95.4% | 11.1% | 0% | 95.8% | 10.1% | 0% | 96.2% | 9.1% | 0% |
| `gb300` | `SOL` | 95.0% | 12.0% | 0% | 95.5% | 10.8% | 0% | 95.9% | 9.7% | 0% |
| `h20` | `EMPIRICAL` | 72.3% | 2.5% | 0% | 70.1% | 2.0% | 0% | 68.4% | 1.6% | 0% |
| `b300_sxm` | `EMPIRICAL` | 52.4% | 6.5% | 0% | 53.1% | 5.9% | 0% | 53.8% | 5.3% | 0% |
| `h20_96gb` | `EMPIRICAL` | 72.3% | 2.5% | 0% | 70.1% | 2.0% | 0% | 68.4% | 1.6% | 0% |
| `b200_sxm` | `EMPIRICAL` | 53.9% | 6.1% | 0% | 54.5% | 5.6% | 0% | 55.0% | 5.1% | 0% |
| `h100_sxm` | `EMPIRICAL` | 58.4% | 8.4% | 0% | 58.5% | 7.8% | 0% | 58.7% | 7.1% | 0% |
| `gb200` | `EMPIRICAL` | 53.4% | 6.2% | 0% | 54.0% | 5.7% | 0% | 54.5% | 5.2% | 0% |
| `ascend_950pr` | `EMPIRICAL` | 53.4% | 4.9% | 0% | 53.9% | 4.6% | 0% | 54.4% | 4.0% | 0% |
| `l20` | `EMPIRICAL` | 52.7% | 3.4% | 0% | 53.0% | 2.6% | 0% | 53.2% | 2.4% | 0% |
| `mi308x` | `EMPIRICAL` | 69.4% | 2.2% | 0% | 67.9% | 1.9% | 0% | 66.7% | 1.6% | 0% |
| `gb300` | `EMPIRICAL` | 51.9% | 6.6% | 0% | 52.6% | 6.0% | 0% | 53.3% | 5.4% | 0% |
| `h800_sxm` | `EMPIRICAL` | 54.7% | 4.8% | 0% | 55.0% | 4.7% | 0% | 55.2% | 4.3% | 0% |
| `rtx4090` | `EMPIRICAL` | 52.2% | 4.2% | 0% | 52.4% | 2.6% | 0% | 52.6% | 2.4% | 0% |
| `h200_sxm` | `EMPIRICAL` | 59.0% | 5.9% | 0% | 59.1% | 5.5% | 0% | 59.1% | 5.0% | 0% |
| `rtx_pro_6000` | `EMPIRICAL` | 51.1% | 2.2% | 0% | 51.3% | 2.0% | 0% | 51.6% | 1.9% | 0% |
| `rtx4090_48gb` | `EMPIRICAL` | 52.2% | 3.3% | 0% | 52.4% | 2.6% | 0% | 52.6% | 2.4% | 0% |
| `ppu_m890l` | `EMPIRICAL` | 63.8% | 6.9% | 0% | 62.9% | 5.4% | 0% | 62.3% | 4.3% | 0% |
| `ppu_m890p` | `EMPIRICAL` | 63.2% | 7.2% | 0% | 62.4% | 5.7% | 0% | 62.0% | 4.5% | 0% |
| `mi355x` | `EMPIRICAL` | 51.9% | 3.5% | 0% | 52.3% | 3.3% | 0% | 52.7% | 3.2% | 0% |
| `ppu_m530` | `EMPIRICAL` | 62.5% | 5.6% | 0% | 62.0% | 4.5% | 0% | 61.6% | 3.6% | 0% |
| `rtx_pro_5000` | `EMPIRICAL` | 52.2% | 2.5% | 0% | 52.6% | 2.3% | 0% | 53.0% | 2.1% | 0% |
| `rtx5090` | `EMPIRICAL` | 51.4% | 1.9% | 0% | 51.7% | 1.8% | 0% | 52.0% | 1.7% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TTFT ms | `b300_sxm` (SOL) tok/s/gpu | `mi308x` (SOL) BS | `mi308x` (SOL) TTFT ms | `mi308x` (SOL) tok/s/gpu | `rtx5090` (SOL) BS | `rtx5090` (SOL) TTFT ms | `rtx5090` (SOL) tok/s/gpu | `ppu_m890l` (SOL) BS | `ppu_m890l` (SOL) TTFT ms | `ppu_m890l` (SOL) tok/s/gpu | `l20` (SOL) BS | `l20` (SOL) TTFT ms | `l20` (SOL) tok/s/gpu | `h800_sxm` (SOL) BS | `h800_sxm` (SOL) TTFT ms | `h800_sxm` (SOL) tok/s/gpu | `rtx_pro_6000` (SOL) BS | `rtx_pro_6000` (SOL) TTFT ms | `rtx_pro_6000` (SOL) tok/s/gpu | `rtx4090_48gb` (SOL) BS | `rtx4090_48gb` (SOL) TTFT ms | `rtx4090_48gb` (SOL) tok/s/gpu | `h20` (SOL) BS | `h20` (SOL) TTFT ms | `h20` (SOL) tok/s/gpu | `mi355x` (SOL) BS | `mi355x` (SOL) TTFT ms | `mi355x` (SOL) tok/s/gpu | `h100_sxm` (SOL) BS | `h100_sxm` (SOL) TTFT ms | `h100_sxm` (SOL) tok/s/gpu | `rtx_pro_5000` (SOL) BS | `rtx_pro_5000` (SOL) TTFT ms | `rtx_pro_5000` (SOL) tok/s/gpu | `h20_96gb` (SOL) BS | `h20_96gb` (SOL) TTFT ms | `h20_96gb` (SOL) tok/s/gpu | `ascend_950pr` (SOL) BS | `ascend_950pr` (SOL) TTFT ms | `ascend_950pr` (SOL) tok/s/gpu | `ppu_m530` (SOL) BS | `ppu_m530` (SOL) TTFT ms | `ppu_m530` (SOL) tok/s/gpu | `rtx4090` (SOL) BS | `rtx4090` (SOL) TTFT ms | `rtx4090` (SOL) tok/s/gpu | `ppu_m890p` (SOL) BS | `ppu_m890p` (SOL) TTFT ms | `ppu_m890p` (SOL) tok/s/gpu | `h200_sxm` (SOL) BS | `h200_sxm` (SOL) TTFT ms | `h200_sxm` (SOL) tok/s/gpu | `b200_sxm` (SOL) BS | `b200_sxm` (SOL) TTFT ms | `b200_sxm` (SOL) tok/s/gpu | `gb200` (SOL) BS | `gb200` (SOL) TTFT ms | `gb200` (SOL) tok/s/gpu | `gb300` (SOL) BS | `gb300` (SOL) TTFT ms | `gb300` (SOL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TTFT ms | `h20` (EMPIRICAL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TTFT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `h20_96gb` (EMPIRICAL) BS | `h20_96gb` (EMPIRICAL) TTFT ms | `h20_96gb` (EMPIRICAL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TTFT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu | `h100_sxm` (EMPIRICAL) BS | `h100_sxm` (EMPIRICAL) TTFT ms | `h100_sxm` (EMPIRICAL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TTFT ms | `gb200` (EMPIRICAL) tok/s/gpu | `ascend_950pr` (EMPIRICAL) BS | `ascend_950pr` (EMPIRICAL) TTFT ms | `ascend_950pr` (EMPIRICAL) tok/s/gpu | `l20` (EMPIRICAL) BS | `l20` (EMPIRICAL) TTFT ms | `l20` (EMPIRICAL) tok/s/gpu | `mi308x` (EMPIRICAL) BS | `mi308x` (EMPIRICAL) TTFT ms | `mi308x` (EMPIRICAL) tok/s/gpu | `gb300` (EMPIRICAL) BS | `gb300` (EMPIRICAL) TTFT ms | `gb300` (EMPIRICAL) tok/s/gpu | `h800_sxm` (EMPIRICAL) BS | `h800_sxm` (EMPIRICAL) TTFT ms | `h800_sxm` (EMPIRICAL) tok/s/gpu | `rtx4090` (EMPIRICAL) BS | `rtx4090` (EMPIRICAL) TTFT ms | `rtx4090` (EMPIRICAL) tok/s/gpu | `h200_sxm` (EMPIRICAL) BS | `h200_sxm` (EMPIRICAL) TTFT ms | `h200_sxm` (EMPIRICAL) tok/s/gpu | `rtx_pro_6000` (EMPIRICAL) BS | `rtx_pro_6000` (EMPIRICAL) TTFT ms | `rtx_pro_6000` (EMPIRICAL) tok/s/gpu | `rtx4090_48gb` (EMPIRICAL) BS | `rtx4090_48gb` (EMPIRICAL) TTFT ms | `rtx4090_48gb` (EMPIRICAL) tok/s/gpu | `ppu_m890l` (EMPIRICAL) BS | `ppu_m890l` (EMPIRICAL) TTFT ms | `ppu_m890l` (EMPIRICAL) tok/s/gpu | `ppu_m890p` (EMPIRICAL) BS | `ppu_m890p` (EMPIRICAL) TTFT ms | `ppu_m890p` (EMPIRICAL) tok/s/gpu | `mi355x` (EMPIRICAL) BS | `mi355x` (EMPIRICAL) TTFT ms | `mi355x` (EMPIRICAL) tok/s/gpu | `ppu_m530` (EMPIRICAL) BS | `ppu_m530` (EMPIRICAL) TTFT ms | `ppu_m530` (EMPIRICAL) tok/s/gpu | `rtx_pro_5000` (EMPIRICAL) BS | `rtx_pro_5000` (EMPIRICAL) TTFT ms | `rtx_pro_5000` (EMPIRICAL) tok/s/gpu | `rtx5090` (EMPIRICAL) BS | `rtx5090` (EMPIRICAL) TTFT ms | `rtx5090` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 64 | 2195.6 | **116595** | 17 | 4841.3 | **14046** | 5 | 2585.8 | **7734** | 44 | 4328.0 | **40665** | 4 | 4262.2 | **3754** | 23 | 3618.6 | **25424** | 9 | 4573.6 | **7872** | 5 | 4593.7 | **4354** | 13 | 4657.3 | **11165** | 64 | 3873.4 | **66092** | 23 | 2244.8 | **40984** | 9 | 4968.5 | **7246** | 13 | 4657.3 | **11165** | 20 | 4937.3 | **16203** | 28 | 4613.5 | **24277** | 1 | 919.8 | **4348** | 53 | 4935.8 | **42952** | 51 | 4914.9 | **41507** | 64 | 2370.0 | **108018** | 64 | 2297.2 | **111441** | 64 | 2130.7 | **120146** | 9 | 4511.7 | **7979** | 64 | 3967.8 | **64519** | 9 | 4511.7 | **7979** | 64 | 4185.8 | **61160** | 23 | 3693.4 | **24909** | 64 | 4087.5 | **62630** | 11 | 4905.4 | **8970** | 2 | 3980.4 | **2010** | 12 | 4950.8 | **9696** | 64 | 3879.5 | **65988** | 17 | 4762.4 | **14278** | 1 | 1737.7 | **2302** | 31 | 4929.7 | **25154** | 5 | 4886.5 | **4093** | 2 | 3469.4 | **2306** | 33 | 4946.0 | **26688** | 35 | 4998.6 | **28008** | 44 | 4981.0 | **35334** | 19 | 4880.4 | **15573** | 4 | 4146.4 | **3859** | 5 | 4946.8 | **4043** |
| 32000 | 11 | 4687.2 | **75100** | 1 | 3960.2 | **8080** | 1 | 4951.1 | **6464** | 2 | 3356.9 | **19065** | 1 | 9951.1 | **3216** | 2 | 3207.5 | **19952** | 1 | 4748.2 | **6740** | 1 | 8381.9 | **3816** | 1 | 5172.7 | **6188** | 8 | 4958.4 | **51628** | 2 | 2252.2 | **28416** | 1 | 5660.0 | **5652** | 1 | 5172.7 | **6188** | 1 | 2829.0 | **11312** | 1 | 2709.3 | **11811** | 1 | 8381.9 | **3816** | 3 | 4703.1 | **20412** | 4 | 4464.7 | **28668** | 10 | 4479.1 | **71444** | 11 | 4659.9 | **75538** | 12 | 4833.8 | **79441** | 1 | 7854.6 | **4076** | 6 | 4494.1 | **42724** | 1 | 7854.6 | **4076** | 6 | 4657.6 | **41224** | 2 | 3721.3 | **17200** | 6 | 4432.2 | **43319** | 1 | 4991.1 | **6408** | 1 | 18285.4 | **1752** | 1 | 6104.5 | **5244** | 7 | 4988.0 | **44908** | 1 | 2818.9 | **11352** | 1 | 15582.4 | **2052** | 2 | 3697.3 | **17308** | 1 | 8952.9 | **3576** | 1 | 15582.4 | **2052** | 1 | 2688.3 | **11904** | 1 | 2517.4 | **12712** | 4 | 4528.2 | **28268** | 1 | 4375.1 | **7314** | 1 | 10359.7 | **3088** | 1 | 9269.4 | **3452** |
| 64000 | 4 | 4796.1 | **53376** | 1 | 11762.3 | **5440** | 1 | 11762.8 | **5440** | 1 | 5393.9 | **11865** | 1 | 23165.0 | **2760** | 1 | 3996.0 | **16016** | 1 | 11055.3 | **5792** | 1 | 19122.9 | **3344** | 1 | 15615.3 | **4096** | 3 | 4649.2 | **41296** | 1 | 3041.0 | **21048** | 1 | 14160.7 | **4520** | 1 | 15615.3 | **4096** | 1 | 7607.0 | **8416** | 1 | 8595.1 | **7446** | 1 | 19122.9 | **3344** | 1 | 5015.6 | **12760** | 1 | 3021.8 | **21176** | 4 | 4970.5 | **51504** | 4 | 4637.6 | **55201** | 4 | 4471.2 | **57256** | 1 | 24489.2 | **2616** | 2 | 4153.6 | **30816** | 1 | 24489.2 | **2616** | 2 | 4262.6 | **30032** | 1 | 5036.0 | **12712** | 2 | 3996.8 | **32026** | 1 | 13227.5 | **4832** | 1 | 42005.6 | **1520** | 1 | 18608.8 | **3440** | 2 | 3892.8 | **32882** | 1 | 6946.4 | **9216** | 1 | 35093.6 | **1824** | 1 | 5012.0 | **12768** | 1 | 20500.9 | **3120** | 1 | 35093.6 | **1824** | 1 | 8766.2 | **7301** | 1 | 8162.5 | **7841** | 1 | 2783.5 | **22992** | 1 | 14041.1 | **4558** | 1 | 25450.9 | **2512** | 1 | 21636.7 | **2960** |
# 各 ISL 详细拆解

## ISL=4000, `b300_sxm` (SOL), BS=64, TTFT=2195.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 141.188 | 6.9% | `context_qkv_gemm` (query_gemm, compute): GEMM 256000×8192×3072 (nvfp4)  → 单次 **0.9817 ms** × 62 层 = **60.866 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 256000×3072×6144 (nvfp4)  → 单次 **0.7363 ms** × 62 层 = **45.649 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.5592 ms** × 62 层 = **34.673 ms** |
| Logits + Other | 0.197 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 1 层 = **0.197 ms** |
| * Elementwise / Norm | 97.518 | 4.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 62 层 = **48.759 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 62 层 = **48.759 ms** |
| * GEMM | 13.218 | 0.6% | `context_router_gemm` (query_gemm, memory): GEMM 256000×256×3072 (float16)  → 单次 **0.2132 ms** × 62 层 = **13.218 ms** |
| * MoE Communication | 1530.927 | 74.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=3072, D+C=6,291,456,000+12,582,912,000B, intra on bw=900,000,000,000B/s  → 单次 **24.6924 ms** × 62 层 = **1530.927 ms** |
| * MoE Compute | 273.896 | 13.3% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.4177 ms** × 62 层 = **273.896 ms** |
| **总计** | **2056.944** | **100%** | |

> 通信合计:1530.93 ms(74.4%)  — 计算合计:526.02 ms(25.6%)  — 通信/计算 = 2.91×

## ISL=4000, `mi308x` (SOL), BS=17, TTFT=4841.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1016.729 | 22.9% | `context_qkv_gemm` (query_gemm, compute): GEMM 68000×8192×3072 (fp8)  → 单次 **8.4299 ms** × 62 层 = **522.656 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 68000×3072×6144 (fp8)  → 单次 **6.3224 ms** × 62 层 = **391.992 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **1.6465 ms** × 62 层 = **102.081 ms** |
| Logits + Other | 0.079 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 417,792,000B  → 单次 **0.0788 ms** × 1 层 = **0.079 ms** |
| * Elementwise / Norm | 39.099 | 0.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,671,168,000B  → 单次 **0.3153 ms** × 62 层 = **19.550 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,671,168,000B  → 单次 **0.3153 ms** × 62 层 = **19.550 ms** |
| * GEMM | 32.666 | 0.7% | `context_router_gemm` (query_gemm, compute): GEMM 68000×256×3072 (float16)  → 单次 **0.5269 ms** × 62 层 = **32.666 ms** |
| * MoE Communication | 992.430 | 22.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=68000·topk=8, H=3072, D+C=1,671,168,000+3,342,336,000B, intra on bw=4.480e+11B/s  → 单次 **16.0069 ms** × 62 层 = **992.430 ms** |
| * MoE Compute | 2351.951 | 53.1% | `context_moe` (query_moe, compute): MoE tok=544000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **37.9347 ms** × 62 层 = **2351.951 ms** |
| **总计** | **4432.954** | **100%** | |

> 通信合计:992.43 ms(22.4%)  — 计算合计:3440.52 ms(77.6%)  — 通信/计算 = 0.29×

## ISL=4000, `rtx5090` (SOL), BS=5, TTFT=2585.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 79.636 | 3.2% | `context_qkv_gemm` (query_gemm, compute): GEMM 20000×8192×3072 (nvfp4)  → 单次 **0.5999 ms** × 62 层 = **37.194 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 20000×3072×6144 (nvfp4)  → 单次 **0.4499 ms** × 62 层 = **27.895 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.2346 ms** × 62 层 = **14.546 ms** |
| Logits + Other | 0.068 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 122,880,000B  → 单次 **0.0683 ms** × 1 层 = **0.068 ms** |
| * Elementwise / Norm | 33.860 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 491,520,000B  → 单次 **0.2731 ms** × 62 层 = **16.930 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 491,520,000B  → 单次 **0.2731 ms** × 62 层 = **16.930 ms** |
| * GEMM | 4.655 | 0.2% | `context_router_gemm` (query_gemm, compute): GEMM 20000×256×3072 (float16)  → 单次 **0.0751 ms** × 62 层 = **4.655 ms** |
| * MoE Communication | 2241.993 | 88.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=20000·topk=8, H=3072, D+C=491,520,000+983,040,000B, intra on bw=48,000,000,000B/s  → 单次 **36.1612 ms** × 62 层 = **2241.993 ms** |
| * MoE Compute | 167.372 | 6.6% | `context_moe` (query_moe, compute): MoE tok=160000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **2.6996 ms** × 62 层 = **167.372 ms** |
| **总计** | **2527.584** | **100%** | |

> 通信合计:2241.99 ms(88.7%)  — 计算合计:285.59 ms(11.3%)  — 通信/计算 = 7.85×

## ISL=4000, `ppu_m890l` (SOL), BS=44, TTFT=4328.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 767.410 | 20.4% | `context_qkv_gemm` (query_gemm, compute): GEMM 176000×8192×3072 (nvfp4)  → 单次 **5.7822 ms** × 62 层 = **358.498 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 176000×3072×6144 (nvfp4)  → 单次 **4.3367 ms** × 62 层 = **268.874 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **2.2587 ms** × 62 层 = **140.038 ms** |
| Logits + Other | 0.318 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,081,344,000B  → 单次 **0.3180 ms** × 1 层 = **0.318 ms** |
| * Elementwise / Norm | 157.749 | 4.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 4,325,376,000B  → 单次 **1.2722 ms** × 62 层 = **78.875 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 4,325,376,000B  → 单次 **1.2722 ms** × 62 层 = **78.875 ms** |
| * GEMM | 44.812 | 1.2% | `context_router_gemm` (query_gemm, compute): GEMM 176000×256×3072 (float16)  → 单次 **0.7228 ms** × 62 层 = **44.812 ms** |
| * MoE Communication | 1184.358 | 31.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=176000·topk=8, H=3072, D+C=4,325,376,000+8,650,752,000B, intra on bw=800,000,000,000B/s  → 单次 **19.1025 ms** × 62 层 = **1184.358 ms** |
| * MoE Compute | 1613.241 | 42.8% | `context_moe` (query_moe, compute): MoE tok=11264000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **26.0200 ms** × 62 层 = **1613.241 ms** |
| **总计** | **3767.888** | **100%** | |

> 通信合计:1184.36 ms(31.4%)  — 计算合计:2583.53 ms(68.6%)  — 通信/计算 = 0.46×

## ISL=4000, `l20` (SOL), BS=4, TTFT=4262.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 203.196 | 4.9% | `context_qkv_gemm` (query_gemm, compute): GEMM 16000×8192×3072 (fp8)  → 单次 **1.6847 ms** × 62 层 = **104.454 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×3072×6144 (fp8)  → 单次 **1.2636 ms** × 62 层 = **78.340 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.3291 ms** × 62 层 = **20.402 ms** |
| Logits + Other | 0.114 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.1138 ms** × 1 层 = **0.114 ms** |
| * Elementwise / Norm | 56.434 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.4551 ms** × 62 层 = **28.217 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.4551 ms** × 62 层 = **28.217 ms** |
| * GEMM | 7.755 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 16000×256×3072 (float16)  → 单次 **0.1251 ms** × 62 层 = **7.755 ms** |
| * MoE Communication | 3443.037 | 82.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=3072, D+C=393,216,000+786,432,000B, intra on bw=25,000,000,000B/s  → 单次 **55.5328 ms** × 62 层 = **3443.037 ms** |
| * MoE Compute | 470.043 | 11.2% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **7.5813 ms** × 62 层 = **470.043 ms** |
| **总计** | **4180.578** | **100%** | |

> 通信合计:3443.04 ms(82.4%)  — 计算合计:737.54 ms(17.6%)  — 通信/计算 = 4.67×

## ISL=4000, `h800_sxm` (SOL), BS=23, TTFT=3618.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 282.205 | 8.1% | `context_qkv_gemm` (query_gemm, compute): GEMM 92000×8192×3072 (fp8)  → 单次 **2.3398 ms** × 62 层 = **145.069 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 92000×3072×6144 (fp8)  → 单次 **1.7549 ms** × 62 层 = **108.802 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.4570 ms** × 62 层 = **28.334 ms** |
| Logits + Other | 0.169 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 565,248,000B  → 单次 **0.1687 ms** × 1 层 = **0.169 ms** |
| * Elementwise / Norm | 83.690 | 2.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,260,992,000B  → 单次 **0.6749 ms** × 62 层 = **41.845 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,260,992,000B  → 单次 **0.6749 ms** × 62 层 = **41.845 ms** |
| * GEMM | 11.362 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 92000×256×3072 (float16)  → 单次 **0.1833 ms** × 62 层 = **11.362 ms** |
| * MoE Communication | 2475.031 | 70.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=92000·topk=8, H=3072, D+C=2,260,992,000+4,521,984,000B, intra on bw=200,000,000,000B/s  → 单次 **39.9199 ms** × 62 层 = **2475.031 ms** |
| * MoE Compute | 652.811 | 18.6% | `context_moe` (query_moe, compute): MoE tok=736000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **10.5292 ms** × 62 层 = **652.811 ms** |
| **总计** | **3505.268** | **100%** | |

> 通信合计:2475.03 ms(70.6%)  — 计算合计:1030.24 ms(29.4%)  — 通信/计算 = 2.40×

## ISL=4000, `rtx_pro_6000` (SOL), BS=9, TTFT=4573.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 120.239 | 2.7% | `context_qkv_gemm` (query_gemm, compute): GEMM 36000×8192×3072 (nvfp4)  → 单次 **0.9060 ms** × 62 层 = **56.170 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 36000×3072×6144 (nvfp4)  → 单次 **0.6795 ms** × 62 层 = **42.128 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.3539 ms** × 62 层 = **21.942 ms** |
| Logits + Other | 0.138 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 221,184,000B  → 单次 **0.1385 ms** × 1 层 = **0.138 ms** |
| * Elementwise / Norm | 68.696 | 1.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 884,736,000B  → 单次 **0.5540 ms** × 62 层 = **34.348 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 884,736,000B  → 单次 **0.5540 ms** × 62 层 = **34.348 ms** |
| * GEMM | 9.364 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 36000×256×3072 (float16)  → 单次 **0.1510 ms** × 62 层 = **9.364 ms** |
| * MoE Communication | 4034.595 | 89.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=36000·topk=8, H=3072, D+C=884,736,000+1,769,472,000B, intra on bw=48,000,000,000B/s  → 单次 **65.0741 ms** × 62 层 = **4034.595 ms** |
| * MoE Compute | 252.766 | 5.6% | `context_moe` (query_moe, compute): MoE tok=288000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.0769 ms** × 62 层 = **252.766 ms** |
| **总计** | **4485.798** | **100%** | |

> 通信合计:4034.60 ms(89.9%)  — 计算合计:451.20 ms(10.1%)  — 通信/计算 = 8.94×

## ISL=4000, `rtx4090_48gb` (SOL), BS=5, TTFT=4593.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 183.676 | 4.1% | `context_qkv_gemm` (query_gemm, compute): GEMM 20000×8192×3072 (fp8)  → 单次 **1.5229 ms** × 62 层 = **94.419 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 20000×3072×6144 (fp8)  → 单次 **1.1422 ms** × 62 层 = **70.815 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.2974 ms** × 62 层 = **18.442 ms** |
| Logits + Other | 0.122 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 122,880,000B  → 单次 **0.1219 ms** × 1 层 = **0.122 ms** |
| * Elementwise / Norm | 60.465 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 491,520,000B  → 单次 **0.4876 ms** × 62 层 = **30.232 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 491,520,000B  → 单次 **0.4876 ms** × 62 层 = **30.232 ms** |
| * GEMM | 8.285 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 20000×256×3072 (float16)  → 单次 **0.1336 ms** × 62 层 = **8.285 ms** |
| * MoE Communication | 3842.531 | 85.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=20000·topk=8, H=3072, D+C=491,520,000+983,040,000B, intra on bw=28,000,000,000B/s  → 单次 **61.9763 ms** × 62 层 = **3842.531 ms** |
| * MoE Compute | 424.887 | 9.4% | `context_moe` (query_moe, compute): MoE tok=160000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **6.8530 ms** × 62 层 = **424.887 ms** |
| **总计** | **4519.965** | **100%** | |

> 通信合计:3842.53 ms(85.0%)  — 计算合计:677.43 ms(15.0%)  — 通信/计算 = 5.67×

## ISL=4000, `h20` (SOL), BS=13, TTFT=4657.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1066.434 | 25.2% | `context_qkv_gemm` (query_gemm, compute): GEMM 52000×8192×3072 (fp8)  → 单次 **8.8420 ms** × 62 层 = **548.207 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 52000×3072×6144 (fp8)  → 单次 **6.6315 ms** × 62 层 = **411.155 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **1.7270 ms** × 62 层 = **107.072 ms** |
| Logits + Other | 0.078 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 319,488,000B  → 单次 **0.0779 ms** × 1 层 = **0.078 ms** |
| * Elementwise / Norm | 38.650 | 0.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,277,952,000B  → 单次 **0.3117 ms** × 62 层 = **19.325 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,277,952,000B  → 单次 **0.3117 ms** × 62 层 = **19.325 ms** |
| * GEMM | 34.263 | 0.8% | `context_router_gemm` (query_gemm, compute): GEMM 52000×256×3072 (float16)  → 单次 **0.5526 ms** × 62 层 = **34.263 ms** |
| * MoE Communication | 622.675 | 14.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=52000·topk=8, H=3072, D+C=1,277,952,000+2,555,904,000B, intra on bw=450,000,000,000B/s  → 单次 **10.0432 ms** × 62 层 = **622.675 ms** |
| * MoE Compute | 2466.931 | 58.3% | `context_moe` (query_moe, compute): MoE tok=416000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **39.7892 ms** × 62 层 = **2466.931 ms** |
| **总计** | **4229.031** | **100%** | |

> 通信合计:622.68 ms(14.7%)  — 计算合计:3606.36 ms(85.3%)  — 通信/计算 = 0.17×

## ISL=4000, `mi355x` (SOL), BS=64, TTFT=3873.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 169.886 | 4.5% | `context_qkv_gemm` (query_gemm, compute): GEMM 256000×8192×3072 (nvfp4)  → 单次 **1.2800 ms** × 62 层 = **79.363 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 256000×3072×6144 (nvfp4)  → 单次 **0.9600 ms** × 62 层 = **59.522 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.5000 ms** × 62 层 = **31.001 ms** |
| Logits + Other | 0.197 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 1 层 = **0.197 ms** |
| * Elementwise / Norm | 97.518 | 2.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 62 层 = **48.759 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 62 层 = **48.759 ms** |
| * GEMM | 13.218 | 0.4% | `context_router_gemm` (query_gemm, memory): GEMM 256000×256×3072 (float16)  → 单次 **0.2132 ms** × 62 层 = **13.218 ms** |
| * MoE Communication | 3111.435 | 83.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=3072, D+C=6,291,456,000+12,582,912,000B, intra on bw=5.375e+11B/s  → 单次 **50.1844 ms** × 62 层 = **3111.435 ms** |
| * MoE Compute | 357.132 | 9.5% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **5.7602 ms** × 62 层 = **357.132 ms** |
| **总计** | **3749.384** | **100%** | |

> 通信合计:3111.43 ms(83.0%)  — 计算合计:637.95 ms(17.0%)  — 通信/计算 = 4.88×

## ISL=4000, `h100_sxm` (SOL), BS=23, TTFT=2244.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 282.347 | 13.2% | `context_qkv_gemm` (query_gemm, compute): GEMM 92000×8192×3072 (fp8)  → 单次 **2.3410 ms** × 62 层 = **145.142 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 92000×3072×6144 (fp8)  → 单次 **1.7558 ms** × 62 层 = **108.857 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.4572 ms** × 62 层 = **28.348 ms** |
| Logits + Other | 0.169 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 565,248,000B  → 单次 **0.1687 ms** × 1 层 = **0.169 ms** |
| * Elementwise / Norm | 83.690 | 3.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,260,992,000B  → 单次 **0.6749 ms** × 62 层 = **41.845 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,260,992,000B  → 单次 **0.6749 ms** × 62 层 = **41.845 ms** |
| * GEMM | 11.362 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 92000×256×3072 (float16)  → 单次 **0.1833 ms** × 62 层 = **11.362 ms** |
| * MoE Communication | 1100.703 | 51.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=92000·topk=8, H=3072, D+C=2,260,992,000+4,521,984,000B, intra on bw=450,000,000,000B/s  → 单次 **17.7533 ms** × 62 层 = **1100.703 ms** |
| * MoE Compute | 653.141 | 30.6% | `context_moe` (query_moe, compute): MoE tok=736000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **10.5345 ms** × 62 层 = **653.141 ms** |
| **总计** | **2131.413** | **100%** | |

> 通信合计:1100.70 ms(51.6%)  — 计算合计:1030.71 ms(48.4%)  — 通信/计算 = 1.07×

## ISL=4000, `rtx_pro_5000` (SOL), BS=9, TTFT=4968.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 219.015 | 4.6% | `context_qkv_gemm` (query_gemm, compute): GEMM 36000×8192×3072 (nvfp4)  → 单次 **1.6502 ms** × 62 层 = **102.314 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 36000×3072×6144 (nvfp4)  → 单次 **1.2377 ms** × 62 层 = **76.735 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.6446 ms** × 62 层 = **39.966 ms** |
| Logits + Other | 0.165 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 221,184,000B  → 单次 **0.1646 ms** × 1 层 = **0.165 ms** |
| * Elementwise / Norm | 81.627 | 1.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 884,736,000B  → 单次 **0.6583 ms** × 62 层 = **40.814 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 884,736,000B  → 单次 **0.6583 ms** × 62 层 = **40.814 ms** |
| * GEMM | 12.813 | 0.3% | `context_router_gemm` (query_gemm, compute): GEMM 36000×256×3072 (float16)  → 单次 **0.2067 ms** × 62 层 = **12.813 ms** |
| * MoE Communication | 4034.595 | 83.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=36000·topk=8, H=3072, D+C=884,736,000+1,769,472,000B, intra on bw=48,000,000,000B/s  → 单次 **65.0741 ms** × 62 层 = **4034.595 ms** |
| * MoE Compute | 460.411 | 9.6% | `context_moe` (query_moe, compute): MoE tok=288000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **7.4260 ms** × 62 层 = **460.411 ms** |
| **总计** | **4808.626** | **100%** | |

> 通信合计:4034.60 ms(83.9%)  — 计算合计:774.03 ms(16.1%)  — 通信/计算 = 5.21×

## ISL=4000, `h20_96gb` (SOL), BS=13, TTFT=4657.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1066.434 | 25.2% | `context_qkv_gemm` (query_gemm, compute): GEMM 52000×8192×3072 (fp8)  → 单次 **8.8420 ms** × 62 层 = **548.207 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 52000×3072×6144 (fp8)  → 单次 **6.6315 ms** × 62 层 = **411.155 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **1.7270 ms** × 62 层 = **107.072 ms** |
| Logits + Other | 0.078 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 319,488,000B  → 单次 **0.0779 ms** × 1 层 = **0.078 ms** |
| * Elementwise / Norm | 38.650 | 0.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,277,952,000B  → 单次 **0.3117 ms** × 62 层 = **19.325 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,277,952,000B  → 单次 **0.3117 ms** × 62 层 = **19.325 ms** |
| * GEMM | 34.263 | 0.8% | `context_router_gemm` (query_gemm, compute): GEMM 52000×256×3072 (float16)  → 单次 **0.5526 ms** × 62 层 = **34.263 ms** |
| * MoE Communication | 622.675 | 14.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=52000·topk=8, H=3072, D+C=1,277,952,000+2,555,904,000B, intra on bw=450,000,000,000B/s  → 单次 **10.0432 ms** × 62 层 = **622.675 ms** |
| * MoE Compute | 2466.931 | 58.3% | `context_moe` (query_moe, compute): MoE tok=416000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **39.7892 ms** × 62 层 = **2466.931 ms** |
| **总计** | **4229.031** | **100%** | |

> 通信合计:622.68 ms(14.7%)  — 计算合计:3606.36 ms(85.3%)  — 通信/计算 = 0.17×

## ISL=4000, `ascend_950pr` (SOL), BS=20, TTFT=4937.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 333.998 | 7.1% | `context_qkv_gemm` (query_gemm, compute): GEMM 80000×8192×3072 (nvfp4)  → 单次 **2.5166 ms** × 62 层 = **156.028 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 80000×3072×6144 (nvfp4)  → 单次 **1.8874 ms** × 62 层 = **117.021 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.9830 ms** × 62 层 = **60.949 ms** |
| Logits + Other | 0.307 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 491,520,000B  → 单次 **0.3072 ms** × 1 层 = **0.307 ms** |
| * Elementwise / Norm | 152.371 | 3.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,966,080,000B  → 单次 **1.2288 ms** × 62 层 = **76.186 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,966,080,000B  → 单次 **1.2288 ms** × 62 层 = **76.186 ms** |
| * GEMM | 20.695 | 0.4% | `context_router_gemm` (query_gemm, memory): GEMM 80000×256×3072 (float16)  → 单次 **0.3338 ms** × 62 层 = **20.695 ms** |
| * MoE Communication | 3484.010 | 74.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=80000·topk=8, H=3072, D+C=1,966,080,000+3,932,160,000B, intra on bw=1.500e+11B/s  → 单次 **56.1937 ms** × 62 层 = **3484.010 ms** |
| * MoE Compute | 702.126 | 15.0% | `context_moe` (query_moe, compute): MoE tok=320000·topk=8, H=3072, I=1536, E=256/EP=4  → 单次 **11.3246 ms** × 62 层 = **702.126 ms** |
| **总计** | **4693.508** | **100%** | |

> 通信合计:3484.01 ms(74.2%)  — 计算合计:1209.50 ms(25.8%)  — 通信/计算 = 2.88×

## ISL=4000, `ppu_m530` (SOL), BS=28, TTFT=4613.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 761.869 | 18.8% | `context_qkv_gemm` (query_gemm, compute): GEMM 112000×8192×3072 (nvfp4)  → 单次 **5.7405 ms** × 62 层 = **355.909 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 112000×3072×6144 (nvfp4)  → 单次 **4.3054 ms** × 62 层 = **266.932 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **2.2424 ms** × 62 层 = **139.027 ms** |
| Logits + Other | 0.287 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 688,128,000B  → 单次 **0.2867 ms** × 1 层 = **0.287 ms** |
| * Elementwise / Norm | 142.213 | 3.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,752,512,000B  → 单次 **1.1469 ms** × 62 层 = **71.107 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,752,512,000B  → 单次 **1.1469 ms** × 62 层 = **71.107 ms** |
| * GEMM | 44.398 | 1.1% | `context_router_gemm` (query_gemm, compute): GEMM 112000×256×3072 (float16)  → 单次 **0.7161 ms** × 62 层 = **44.398 ms** |
| * MoE Communication | 1507.026 | 37.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=112000·topk=8, H=3072, D+C=2,752,512,000+5,505,024,000B, intra on bw=400,000,000,000B/s  → 单次 **24.3069 ms** × 62 层 = **1507.026 ms** |
| * MoE Compute | 1601.592 | 39.5% | `context_moe` (query_moe, compute): MoE tok=7168000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **25.8321 ms** × 62 层 = **1601.592 ms** |
| **总计** | **4057.385** | **100%** | |

> 通信合计:1507.03 ms(37.1%)  — 计算合计:2550.36 ms(62.9%)  — 通信/计算 = 0.59×

## ISL=4000, `rtx4090` (SOL), BS=1, TTFT=919.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 36.735 | 4.1% | `context_qkv_gemm` (query_gemm, compute): GEMM 4000×8192×3072 (fp8)  → 单次 **0.3046 ms** × 62 层 = **18.884 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 4000×3072×6144 (fp8)  → 单次 **0.2284 ms** × 62 层 = **14.163 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.0595 ms** × 62 层 = **3.689 ms** |
| Logits + Other | 0.024 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0244 ms** × 1 层 = **0.024 ms** |
| * Elementwise / Norm | 12.093 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0975 ms** × 62 层 = **6.046 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0975 ms** × 62 层 = **6.046 ms** |
| * GEMM | 1.734 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 4000×256×3072 (float16)  → 单次 **0.0280 ms** × 62 层 = **1.734 ms** |
| * MoE Communication | 769.498 | 85.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=4000·topk=8, H=3072, D+C=98,304,000+196,608,000B, intra on bw=28,000,000,000B/s  → 单次 **12.4113 ms** × 62 层 = **769.498 ms** |
| * MoE Compute | 84.977 | 9.4% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **1.3706 ms** × 62 层 = **84.977 ms** |
| **总计** | **905.063** | **100%** | |

> 通信合计:769.50 ms(85.0%)  — 计算合计:135.56 ms(15.0%)  — 通信/计算 = 5.68×

## ISL=4000, `ppu_m890p` (SOL), BS=53, TTFT=4935.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 853.103 | 19.8% | `context_qkv_gemm` (query_gemm, compute): GEMM 212000×8192×3072 (nvfp4)  → 单次 **6.4279 ms** × 62 层 = **398.530 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 212000×3072×6144 (nvfp4)  → 单次 **4.8209 ms** × 62 层 = **298.897 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **2.5109 ms** × 62 层 = **155.676 ms** |
| Logits + Other | 0.383 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,302,528,000B  → 单次 **0.3831 ms** × 1 层 = **0.383 ms** |
| * Elementwise / Norm | 190.016 | 4.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 5,210,112,000B  → 单次 **1.5324 ms** × 62 层 = **95.008 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 5,210,112,000B  → 单次 **1.5324 ms** × 62 层 = **95.008 ms** |
| * GEMM | 49.816 | 1.2% | `context_router_gemm` (query_gemm, compute): GEMM 212000×256×3072 (float16)  → 单次 **0.8035 ms** × 62 层 = **49.816 ms** |
| * MoE Communication | 1426.359 | 33.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=212000·topk=8, H=3072, D+C=5,210,112,000+10,420,224,000B, intra on bw=800,000,000,000B/s  → 单次 **23.0058 ms** × 62 层 = **1426.359 ms** |
| * MoE Compute | 1793.383 | 41.6% | `context_moe` (query_moe, compute): MoE tok=13568000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **28.9255 ms** × 62 层 = **1793.383 ms** |
| **总计** | **4313.060** | **100%** | |

> 通信合计:1426.36 ms(33.1%)  — 计算合计:2886.70 ms(66.9%)  — 通信/计算 = 0.49×

## ISL=4000, `h200_sxm` (SOL), BS=51, TTFT=4914.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 626.075 | 13.4% | `context_qkv_gemm` (query_gemm, compute): GEMM 204000×8192×3072 (fp8)  → 单次 **5.1909 ms** × 62 层 = **321.838 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 204000×3072×6144 (fp8)  → 单次 **3.8932 ms** × 62 层 = **241.378 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **1.0139 ms** × 62 层 = **62.859 ms** |
| Logits + Other | 0.261 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,253,376,000B  → 单次 **0.2611 ms** × 1 层 = **0.261 ms** |
| * Elementwise / Norm | 129.516 | 2.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 5,013,504,000B  → 单次 **1.0445 ms** × 62 层 = **64.758 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 5,013,504,000B  → 单次 **1.0445 ms** × 62 层 = **64.758 ms** |
| * GEMM | 20.115 | 0.4% | `context_router_gemm` (query_gemm, compute): GEMM 204000×256×3072 (float16)  → 单次 **0.3244 ms** × 62 层 = **20.115 ms** |
| * MoE Communication | 2439.179 | 52.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=204000·topk=8, H=3072, D+C=5,013,504,000+10,027,008,000B, intra on bw=450,000,000,000B/s  → 单次 **39.3416 ms** × 62 层 = **2439.179 ms** |
| * MoE Compute | 1448.269 | 31.1% | `context_moe` (query_moe, compute): MoE tok=1632000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **23.3592 ms** × 62 层 = **1448.269 ms** |
| **总计** | **4663.414** | **100%** | |

> 通信合计:2439.18 ms(52.3%)  — 计算合计:2224.24 ms(47.7%)  — 通信/计算 = 1.10×

## ISL=4000, `b200_sxm` (SOL), BS=64, TTFT=2370.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 190.008 | 8.5% | `context_qkv_gemm` (query_gemm, compute): GEMM 256000×8192×3072 (nvfp4)  → 单次 **1.4317 ms** × 62 层 = **88.763 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 256000×3072×6144 (nvfp4)  → 单次 **1.0737 ms** × 62 层 = **66.572 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.5592 ms** × 62 层 = **34.673 ms** |
| Logits + Other | 0.197 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 1 层 = **0.197 ms** |
| * Elementwise / Norm | 97.518 | 4.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 62 层 = **48.759 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 62 层 = **48.759 ms** |
| * GEMM | 13.218 | 0.6% | `context_router_gemm` (query_gemm, memory): GEMM 256000×256×3072 (float16)  → 单次 **0.2132 ms** × 62 层 = **13.218 ms** |
| * MoE Communication | 1530.927 | 68.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=3072, D+C=6,291,456,000+12,582,912,000B, intra on bw=900,000,000,000B/s  → 单次 **24.6924 ms** × 62 层 = **1530.927 ms** |
| * MoE Compute | 399.432 | 17.9% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **6.4425 ms** × 62 层 = **399.432 ms** |
| **总计** | **2231.299** | **100%** | |

> 通信合计:1530.93 ms(68.6%)  — 计算合计:700.37 ms(31.4%)  — 通信/计算 = 2.19×

## ISL=4000, `gb200` (SOL), BS=64, TTFT=2297.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 171.007 | 7.9% | `context_qkv_gemm` (query_gemm, compute): GEMM 256000×8192×3072 (nvfp4)  → 单次 **1.2885 ms** × 62 层 = **79.886 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 256000×3072×6144 (nvfp4)  → 单次 **0.9664 ms** × 62 层 = **59.915 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.5033 ms** × 62 层 = **31.206 ms** |
| Logits + Other | 0.197 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 1 层 = **0.197 ms** |
| * Elementwise / Norm | 97.518 | 4.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 62 层 = **48.759 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 62 层 = **48.759 ms** |
| * GEMM | 13.218 | 0.6% | `context_router_gemm` (query_gemm, memory): GEMM 256000×256×3072 (float16)  → 单次 **0.2132 ms** × 62 层 = **13.218 ms** |
| * MoE Communication | 1530.927 | 70.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=3072, D+C=6,291,456,000+12,582,912,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **24.6924 ms** × 62 层 = **1530.927 ms** |
| * MoE Compute | 359.489 | 16.5% | `context_moe` (query_moe, compute): MoE tok=16384000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **5.7982 ms** × 62 层 = **359.489 ms** |
| **总计** | **2172.355** | **100%** | |

> 通信合计:1530.93 ms(70.5%)  — 计算合计:641.43 ms(29.5%)  — 通信/计算 = 2.39×

## ISL=4000, `gb300` (SOL), BS=64, TTFT=2130.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 124.406 | 6.2% | `context_qkv_gemm` (query_gemm, compute): GEMM 256000×8192×3072 (nvfp4)  → 单次 **0.8590 ms** × 62 层 = **53.258 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 256000×3072×6144 (nvfp4)  → 单次 **0.6442 ms** × 62 层 = **39.943 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.5033 ms** × 62 层 = **31.206 ms** |
| Logits + Other | 0.197 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 1 层 = **0.197 ms** |
| * Elementwise / Norm | 97.518 | 4.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 62 层 = **48.759 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 62 层 = **48.759 ms** |
| * GEMM | 13.218 | 0.7% | `context_router_gemm` (query_gemm, memory): GEMM 256000×256×3072 (float16)  → 单次 **0.2132 ms** × 62 层 = **13.218 ms** |
| * MoE Communication | 1530.927 | 76.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=3072, D+C=6,291,456,000+12,582,912,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **24.6924 ms** × 62 层 = **1530.927 ms** |
| * MoE Compute | 239.659 | 11.9% | `context_moe` (query_moe, compute): MoE tok=16384000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **3.8655 ms** × 62 层 = **239.659 ms** |
| **总计** | **2005.925** | **100%** | |

> 通信合计:1530.93 ms(76.3%)  — 计算合计:475.00 ms(23.7%)  — 通信/计算 = 3.22×

## ISL=32000, `h20` (SOL), BS=1, TTFT=5172.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1117.499 | 36.5% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **8.5020 ms** × 62 层 = **527.122 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×8192×3072 (fp8)  → 单次 **5.4413 ms** × 62 层 = **337.358 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×3072×6144 (fp8)  → 单次 **4.0809 ms** × 62 层 = **253.019 ms** |
| Logits + Other | 0.048 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0480 ms** × 1 层 = **0.048 ms** |
| * Elementwise / Norm | 23.785 | 0.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 62 层 = **11.892 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 62 层 = **11.892 ms** |
| * GEMM | 21.085 | 0.7% | `context_router_gemm` (query_gemm, compute): GEMM 32000×256×3072 (float16)  → 单次 **0.3401 ms** × 62 层 = **21.085 ms** |
| * MoE Communication | 383.662 | 12.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=450,000,000,000B/s  → 单次 **6.1881 ms** × 62 层 = **383.662 ms** |
| * MoE Compute | 1518.111 | 49.5% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **24.4857 ms** × 62 层 = **1518.111 ms** |
| **总计** | **3064.189** | **100%** | |

> 通信合计:383.66 ms(12.5%)  — 计算合计:2680.53 ms(87.5%)  — 通信/计算 = 0.14×

## ISL=32000, `gb200` (SOL), BS=11, TTFT=4659.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 535.489 | 16.3% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **5.5365 ms** × 62 层 = **343.262 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 352000×8192×3072 (nvfp4)  → 单次 **1.7717 ms** × 62 层 = **109.844 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 352000×3072×6144 (nvfp4)  → 单次 **1.3288 ms** × 62 层 = **82.383 ms** |
| Logits + Other | 0.270 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 2,162,688,000B  → 单次 **0.2703 ms** × 1 层 = **0.270 ms** |
| * Elementwise / Norm | 134.087 | 4.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 8,650,752,000B  → 单次 **1.0813 ms** × 62 层 = **67.043 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 8,650,752,000B  → 单次 **1.0813 ms** × 62 层 = **67.043 ms** |
| * GEMM | 18.170 | 0.6% | `context_router_gemm` (query_gemm, memory): GEMM 352000×256×3072 (float16)  → 单次 **0.2931 ms** × 62 层 = **18.170 ms** |
| * MoE Communication | 2104.560 | 64.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=352000·topk=8, H=3072, D+C=8,650,752,000+17,301,504,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **33.9445 ms** × 62 层 = **2104.560 ms** |
| * MoE Compute | 494.297 | 15.0% | `context_moe` (query_moe, compute): MoE tok=22528000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **7.9725 ms** × 62 层 = **494.297 ms** |
| **总计** | **3286.872** | **100%** | |

> 通信合计:2104.56 ms(64.0%)  — 计算合计:1182.31 ms(36.0%)  — 通信/计算 = 1.78×

## ISL=32000, `b200_sxm` (SOL), BS=10, TTFT=4479.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 540.897 | 17.5% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **5.5924 ms** × 62 层 = **346.729 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 320000×8192×3072 (nvfp4)  → 单次 **1.7896 ms** × 62 层 = **110.953 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 320000×3072×6144 (nvfp4)  → 单次 **1.3422 ms** × 62 层 = **83.215 ms** |
| Logits + Other | 0.246 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,966,080,000B  → 单次 **0.2458 ms** × 1 层 = **0.246 ms** |
| * Elementwise / Norm | 121.897 | 3.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 7,864,320,000B  → 单次 **0.9830 ms** × 62 层 = **60.948 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 7,864,320,000B  → 单次 **0.9830 ms** × 62 层 = **60.948 ms** |
| * GEMM | 16.519 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 320000×256×3072 (float16)  → 单次 **0.2664 ms** × 62 层 = **16.519 ms** |
| * MoE Communication | 1913.349 | 61.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=320000·topk=8, H=3072, D+C=7,864,320,000+15,728,640,000B, intra on bw=900,000,000,000B/s  → 单次 **30.8605 ms** × 62 层 = **1913.349 ms** |
| * MoE Compute | 499.290 | 16.1% | `context_moe` (query_moe, compute): MoE tok=2560000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **8.0531 ms** × 62 层 = **499.290 ms** |
| **总计** | **3092.198** | **100%** | |

> 通信合计:1913.35 ms(61.9%)  — 计算合计:1178.85 ms(38.1%)  — 通信/计算 = 1.62×

## ISL=32000, `b300_sxm` (SOL), BS=11, TTFT=4687.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 527.860 | 16.7% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **6.1516 ms** × 62 层 = **381.402 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 352000×8192×3072 (nvfp4)  → 单次 **1.3498 ms** × 62 层 = **83.691 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 352000×3072×6144 (nvfp4)  → 单次 **1.0124 ms** × 62 层 = **62.768 ms** |
| Logits + Other | 0.270 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 2,162,688,000B  → 单次 **0.2703 ms** × 1 层 = **0.270 ms** |
| * Elementwise / Norm | 134.087 | 4.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 8,650,752,000B  → 单次 **1.0813 ms** × 62 层 = **67.043 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 8,650,752,000B  → 单次 **1.0813 ms** × 62 层 = **67.043 ms** |
| * GEMM | 18.170 | 0.6% | `context_router_gemm` (query_gemm, memory): GEMM 352000×256×3072 (float16)  → 单次 **0.2931 ms** × 62 层 = **18.170 ms** |
| * MoE Communication | 2104.560 | 66.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=352000·topk=8, H=3072, D+C=8,650,752,000+17,301,504,000B, intra on bw=900,000,000,000B/s  → 单次 **33.9445 ms** × 62 层 = **2104.560 ms** |
| * MoE Compute | 376.607 | 11.9% | `context_moe` (query_moe, compute): MoE tok=2816000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **6.0743 ms** × 62 层 = **376.607 ms** |
| **总计** | **3161.555** | **100%** | |

> 通信合计:2104.56 ms(66.6%)  — 计算合计:1056.99 ms(33.4%)  — 通信/计算 = 1.99×

## ISL=32000, `ascend_950pr` (SOL), BS=1, TTFT=2829.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 304.255 | 14.9% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **3.1457 ms** × 62 层 = **195.035 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×8192×3072 (nvfp4)  → 单次 **1.0066 ms** × 62 层 = **62.411 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×3072×6144 (nvfp4)  → 单次 **0.7550 ms** × 62 层 = **46.808 ms** |
| Logits + Other | 0.123 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1229 ms** × 1 层 = **0.123 ms** |
| * Elementwise / Norm | 60.948 | 3.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4915 ms** × 62 层 = **30.474 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4915 ms** × 62 层 = **30.474 ms** |
| * GEMM | 8.314 | 0.4% | `context_router_gemm` (query_gemm, memory): GEMM 32000×256×3072 (float16)  → 单次 **0.1341 ms** × 62 层 = **8.314 ms** |
| * MoE Communication | 1394.348 | 68.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=1.500e+11B/s  → 单次 **22.4895 ms** × 62 层 = **1394.348 ms** |
| * MoE Compute | 280.851 | 13.7% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=4  → 单次 **4.5298 ms** × 62 层 = **280.851 ms** |
| **总计** | **2048.840** | **100%** | |

> 通信合计:1394.35 ms(68.1%)  — 计算合计:654.49 ms(31.9%)  — 通信/计算 = 2.13×

## ISL=32000, `h20_96gb` (SOL), BS=1, TTFT=5172.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1117.499 | 36.5% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **8.5020 ms** × 62 层 = **527.122 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×8192×3072 (fp8)  → 单次 **5.4413 ms** × 62 层 = **337.358 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×3072×6144 (fp8)  → 单次 **4.0809 ms** × 62 层 = **253.019 ms** |
| Logits + Other | 0.048 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0480 ms** × 1 层 = **0.048 ms** |
| * Elementwise / Norm | 23.785 | 0.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 62 层 = **11.892 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 62 层 = **11.892 ms** |
| * GEMM | 21.085 | 0.7% | `context_router_gemm` (query_gemm, compute): GEMM 32000×256×3072 (float16)  → 单次 **0.3401 ms** × 62 层 = **21.085 ms** |
| * MoE Communication | 383.662 | 12.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=450,000,000,000B/s  → 单次 **6.1881 ms** × 62 层 = **383.662 ms** |
| * MoE Compute | 1518.111 | 49.5% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **24.4857 ms** × 62 层 = **1518.111 ms** |
| **总计** | **3064.189** | **100%** | |

> 通信合计:383.66 ms(12.5%)  — 计算合计:2680.53 ms(87.5%)  — 通信/计算 = 0.14×

## ISL=32000, `h100_sxm` (SOL), BS=2, TTFT=2252.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 334.459 | 20.6% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **2.5446 ms** × 62 层 = **157.764 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (fp8)  → 单次 **1.6285 ms** × 62 层 = **100.969 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (fp8)  → 单次 **1.2214 ms** × 62 层 = **75.726 ms** |
| Logits + Other | 0.117 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1174 ms** × 1 层 = **0.117 ms** |
| * Elementwise / Norm | 58.219 | 3.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 62 层 = **29.110 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 62 层 = **29.110 ms** |
| * GEMM | 7.913 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 64000×256×3072 (float16)  → 单次 **0.1276 ms** × 62 层 = **7.913 ms** |
| * MoE Communication | 766.084 | 47.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=450,000,000,000B/s  → 单次 **12.3562 ms** × 62 层 = **766.084 ms** |
| * MoE Compute | 454.359 | 28.0% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **7.3284 ms** × 62 层 = **454.359 ms** |
| **总计** | **1621.151** | **100%** | |

> 通信合计:766.08 ms(47.3%)  — 计算合计:855.07 ms(52.7%)  — 通信/计算 = 0.90×

## ISL=32000, `h800_sxm` (SOL), BS=2, TTFT=3207.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 334.290 | 13.0% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **2.5433 ms** × 62 层 = **157.684 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (fp8)  → 单次 **1.6277 ms** × 62 层 = **100.918 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (fp8)  → 单次 **1.2208 ms** × 62 层 = **75.688 ms** |
| Logits + Other | 0.117 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1174 ms** × 1 层 = **0.117 ms** |
| * Elementwise / Norm | 58.219 | 2.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 62 层 = **29.110 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 62 层 = **29.110 ms** |
| * GEMM | 7.913 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 64000×256×3072 (float16)  → 单次 **0.1276 ms** × 62 层 = **7.913 ms** |
| * MoE Communication | 1722.138 | 66.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=200,000,000,000B/s  → 单次 **27.7764 ms** × 62 层 = **1722.138 ms** |
| * MoE Compute | 454.129 | 17.6% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **7.3247 ms** × 62 层 = **454.129 ms** |
| **总计** | **2576.807** | **100%** | |

> 通信合计:1722.14 ms(66.8%)  — 计算合计:854.67 ms(33.2%)  — 通信/计算 = 2.01×

## ISL=32000, `mi355x` (SOL), BS=8, TTFT=4958.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 386.893 | 9.8% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **4.0001 ms** × 62 层 = **248.008 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 256000×8192×3072 (nvfp4)  → 单次 **1.2800 ms** × 62 层 = **79.363 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 256000×3072×6144 (nvfp4)  → 单次 **0.9600 ms** × 62 层 = **59.522 ms** |
| Logits + Other | 0.197 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 1 层 = **0.197 ms** |
| * Elementwise / Norm | 97.518 | 2.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 62 层 = **48.759 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 62 层 = **48.759 ms** |
| * GEMM | 13.218 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 256000×256×3072 (float16)  → 单次 **0.2132 ms** × 62 层 = **13.218 ms** |
| * MoE Communication | 3111.435 | 78.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=3072, D+C=6,291,456,000+12,582,912,000B, intra on bw=5.375e+11B/s  → 单次 **50.1844 ms** × 62 层 = **3111.435 ms** |
| * MoE Compute | 357.132 | 9.0% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **5.7602 ms** × 62 层 = **357.132 ms** |
| **总计** | **3966.391** | **100%** | |

> 通信合计:3111.43 ms(78.4%)  — 计算合计:854.96 ms(21.6%)  — 通信/计算 = 3.64×

## ISL=32000, `h200_sxm` (SOL), BS=4, TTFT=4464.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 668.917 | 20.9% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **5.0891 ms** × 62 层 = **315.527 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 128000×8192×3072 (fp8)  → 单次 **3.2571 ms** × 62 层 = **201.937 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×3072×6144 (fp8)  → 单次 **2.4428 ms** × 62 层 = **151.453 ms** |
| Logits + Other | 0.164 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1638 ms** × 1 层 = **0.164 ms** |
| * Elementwise / Norm | 81.265 | 2.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.6554 ms** × 62 层 = **40.632 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **0.6554 ms** × 62 层 = **40.632 ms** |
| * GEMM | 12.621 | 0.4% | `context_router_gemm` (query_gemm, compute): GEMM 128000×256×3072 (float16)  → 单次 **0.2036 ms** × 62 层 = **12.621 ms** |
| * MoE Communication | 1530.927 | 47.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=3072, D+C=3,145,728,000+6,291,456,000B, intra on bw=450,000,000,000B/s  → 单次 **24.6924 ms** × 62 层 = **1530.927 ms** |
| * MoE Compute | 908.718 | 28.4% | `context_moe` (query_moe, compute): MoE tok=1024000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **14.6567 ms** × 62 层 = **908.718 ms** |
| **总计** | **3202.612** | **100%** | |

> 通信合计:1530.93 ms(47.8%)  — 计算合计:1671.68 ms(52.2%)  — 通信/计算 = 0.92×

## ISL=32000, `gb300` (SOL), BS=12, TTFT=4833.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 514.269 | 15.4% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **6.0398 ms** × 62 层 = **374.468 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 384000×8192×3072 (nvfp4)  → 单次 **1.2885 ms** × 62 层 = **79.886 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 384000×3072×6144 (nvfp4)  → 单次 **0.9664 ms** × 62 层 = **59.915 ms** |
| Logits + Other | 0.295 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 2,359,296,000B  → 单次 **0.2949 ms** × 1 层 = **0.295 ms** |
| * Elementwise / Norm | 146.276 | 4.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 9,437,184,000B  → 单次 **1.1796 ms** × 62 层 = **73.138 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 9,437,184,000B  → 单次 **1.1796 ms** × 62 层 = **73.138 ms** |
| * GEMM | 19.820 | 0.6% | `context_router_gemm` (query_gemm, memory): GEMM 384000×256×3072 (float16)  → 单次 **0.3197 ms** × 62 层 = **19.820 ms** |
| * MoE Communication | 2295.771 | 68.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=384000·topk=8, H=3072, D+C=9,437,184,000+18,874,368,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **37.0286 ms** × 62 层 = **2295.771 ms** |
| * MoE Compute | 359.489 | 10.8% | `context_moe` (query_moe, compute): MoE tok=24576000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **5.7982 ms** × 62 层 = **359.489 ms** |
| **总计** | **3335.920** | **100%** | |

> 通信合计:2295.77 ms(68.8%)  — 计算合计:1040.15 ms(31.2%)  — 通信/计算 = 2.21×

## ISL=32000, `rtx5090` (SOL), BS=1, TTFT=4951.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 290.334 | 6.9% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **3.0031 ms** × 62 层 = **186.191 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×8192×3072 (nvfp4)  → 单次 **0.9598 ms** × 62 层 = **59.510 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×3072×6144 (nvfp4)  → 单次 **0.7199 ms** × 62 层 = **44.633 ms** |
| Logits + Other | 0.109 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1092 ms** × 1 层 = **0.109 ms** |
| * Elementwise / Norm | 54.176 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4369 ms** × 62 层 = **27.088 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4369 ms** × 62 层 = **27.088 ms** |
| * GEMM | 7.448 | 0.2% | `context_router_gemm` (query_gemm, compute): GEMM 32000×256×3072 (float16)  → 单次 **0.1201 ms** × 62 层 = **7.448 ms** |
| * MoE Communication | 3586.445 | 85.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=48,000,000,000B/s  → 单次 **57.8459 ms** × 62 层 = **3586.445 ms** |
| * MoE Compute | 267.796 | 6.4% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.3193 ms** × 62 层 = **267.796 ms** |
| **总计** | **4206.308** | **100%** | |

> 通信合计:3586.44 ms(85.3%)  — 计算合计:619.86 ms(14.7%)  — 通信/计算 = 5.79×

## ISL=32000, `rtx4090_48gb` (SOL), BS=1, TTFT=8381.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 500.423 | 6.7% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **3.8072 ms** × 62 层 = **236.049 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×8192×3072 (fp8)  → 单次 **2.4366 ms** × 62 层 = **151.071 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×3072×6144 (fp8)  → 单次 **1.8275 ms** × 62 层 = **113.303 ms** |
| Logits + Other | 0.195 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1950 ms** × 1 层 = **0.195 ms** |
| * Elementwise / Norm | 96.744 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.7802 ms** × 62 层 = **48.372 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.7802 ms** × 62 层 = **48.372 ms** |
| * GEMM | 13.197 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 32000×256×3072 (float16)  → 单次 **0.2129 ms** × 62 层 = **13.197 ms** |
| * MoE Communication | 6147.305 | 82.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=28,000,000,000B/s  → 单次 **99.1501 ms** × 62 层 = **6147.305 ms** |
| * MoE Compute | 679.820 | 9.1% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **10.9648 ms** × 62 层 = **679.820 ms** |
| **总计** | **7437.685** | **100%** | |

> 通信合计:6147.31 ms(82.7%)  — 计算合计:1290.38 ms(17.3%)  — 通信/计算 = 4.76×

## ISL=32000, `l20` (SOL), BS=1, TTFT=9951.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 692.008 | 8.0% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **5.2648 ms** × 62 层 = **326.419 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×8192×3072 (fp8)  → 单次 **3.3695 ms** × 62 层 = **208.908 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×3072×6144 (fp8)  → 单次 **2.5271 ms** × 62 层 = **156.681 ms** |
| Logits + Other | 0.228 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.2276 ms** × 1 层 = **0.228 ms** |
| * Elementwise / Norm | 112.868 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.9102 ms** × 62 层 = **56.434 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.9102 ms** × 62 层 = **56.434 ms** |
| * GEMM | 15.397 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 32000×256×3072 (float16)  → 单次 **0.2483 ms** × 62 层 = **15.397 ms** |
| * MoE Communication | 6884.833 | 79.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=25,000,000,000B/s  → 单次 **111.0457 ms** × 62 层 = **6884.833 ms** |
| * MoE Compute | 940.086 | 10.9% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **15.1627 ms** × 62 层 = **940.086 ms** |
| **总计** | **8645.419** | **100%** | |

> 通信合计:6884.83 ms(79.6%)  — 计算合计:1760.59 ms(20.4%)  — 通信/计算 = 3.91×

## ISL=32000, `ppu_m530` (SOL), BS=1, TTFT=2709.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 495.731 | 34.5% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **5.1254 ms** × 62 层 = **317.776 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×8192×3072 (nvfp4)  → 单次 **1.6401 ms** × 62 层 = **101.688 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×3072×6144 (nvfp4)  → 单次 **1.2301 ms** × 62 层 = **76.266 ms** |
| Logits + Other | 0.082 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0819 ms** × 1 层 = **0.082 ms** |
| * Elementwise / Norm | 40.632 | 2.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.3277 ms** × 62 层 = **20.316 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.3277 ms** × 62 层 = **20.316 ms** |
| * GEMM | 12.685 | 0.9% | `context_router_gemm` (query_gemm, compute): GEMM 32000×256×3072 (float16)  → 单次 **0.2046 ms** × 62 层 = **12.685 ms** |
| * MoE Communication | 431.465 | 30.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=400,000,000,000B/s  → 单次 **6.9591 ms** × 62 层 = **431.465 ms** |
| * MoE Compute | 457.598 | 31.8% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **7.3806 ms** × 62 层 = **457.598 ms** |
| **总计** | **1438.193** | **100%** | |

> 通信合计:431.46 ms(30.0%)  — 计算合计:1006.73 ms(70.0%)  — 通信/计算 = 0.43×

## ISL=32000, `mi308x` (SOL), BS=1, TTFT=3960.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 814.728 | 33.6% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **6.1985 ms** × 62 层 = **384.306 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×8192×3072 (fp8)  → 单次 **3.9670 ms** × 62 层 = **245.956 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×3072×6144 (fp8)  → 单次 **2.9753 ms** × 62 层 = **184.467 ms** |
| Logits + Other | 0.037 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0371 ms** × 1 层 = **0.037 ms** |
| * Elementwise / Norm | 18.400 | 0.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1484 ms** × 62 层 = **9.200 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1484 ms** × 62 层 = **9.200 ms** |
| * GEMM | 15.372 | 0.6% | `context_router_gemm` (query_gemm, compute): GEMM 32000×256×3072 (float16)  → 单次 **0.2479 ms** × 62 层 = **15.372 ms** |
| * MoE Communication | 467.682 | 19.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=4.480e+11B/s  → 单次 **7.5433 ms** × 62 层 = **467.682 ms** |
| * MoE Compute | 1106.800 | 45.7% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **17.8516 ms** × 62 层 = **1106.800 ms** |
| **总计** | **2423.020** | **100%** | |

> 通信合计:467.68 ms(19.3%)  — 计算合计:1955.34 ms(80.7%)  — 通信/计算 = 0.24×

## ISL=32000, `rtx_pro_6000` (SOL), BS=1, TTFT=4748.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 243.404 | 5.9% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **2.5166 ms** × 62 层 = **156.028 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×8192×3072 (nvfp4)  → 单次 **0.8053 ms** × 62 层 = **49.929 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×3072×6144 (nvfp4)  → 单次 **0.6040 ms** × 62 层 = **37.447 ms** |
| Logits + Other | 0.123 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1231 ms** × 1 层 = **0.123 ms** |
| * Elementwise / Norm | 61.063 | 1.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4924 ms** × 62 层 = **30.531 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4924 ms** × 62 层 = **30.531 ms** |
| * GEMM | 8.330 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 32000×256×3072 (float16)  → 单次 **0.1344 ms** × 62 层 = **8.330 ms** |
| * MoE Communication | 3586.445 | 87.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=48,000,000,000B/s  → 单次 **57.8459 ms** × 62 层 = **3586.445 ms** |
| * MoE Compute | 224.680 | 5.4% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **3.6239 ms** × 62 层 = **224.680 ms** |
| **总计** | **4124.045** | **100%** | |

> 通信合计:3586.44 ms(87.0%)  — 计算合计:537.60 ms(13.0%)  — 通信/计算 = 6.67×

## ISL=32000, `ppu_m890l` (SOL), BS=2, TTFT=3356.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 635.519 | 36.8% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **6.5707 ms** × 62 层 = **407.384 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (nvfp4)  → 单次 **2.1026 ms** × 62 层 = **130.363 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (nvfp4)  → 单次 **1.5770 ms** × 62 层 = **97.772 ms** |
| Logits + Other | 0.116 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1157 ms** × 1 层 = **0.116 ms** |
| * Elementwise / Norm | 57.363 | 3.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4626 ms** × 62 层 = **28.682 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4626 ms** × 62 层 = **28.682 ms** |
| * GEMM | 16.295 | 0.9% | `context_router_gemm` (query_gemm, compute): GEMM 64000×256×3072 (float16)  → 单次 **0.2628 ms** × 62 层 = **16.295 ms** |
| * MoE Communication | 431.465 | 25.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=800,000,000,000B/s  → 单次 **6.9591 ms** × 62 层 = **431.465 ms** |
| * MoE Compute | 586.633 | 34.0% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **9.4618 ms** × 62 层 = **586.633 ms** |
| **总计** | **1727.391** | **100%** | |

> 通信合计:431.46 ms(25.0%)  — 计算合计:1295.93 ms(75.0%)  — 通信/计算 = 0.33×

## ISL=32000, `rtx4090` (SOL), BS=1, TTFT=8381.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 500.423 | 6.7% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **3.8072 ms** × 62 层 = **236.049 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×8192×3072 (fp8)  → 单次 **2.4366 ms** × 62 层 = **151.071 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×3072×6144 (fp8)  → 单次 **1.8275 ms** × 62 层 = **113.303 ms** |
| Logits + Other | 0.195 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1950 ms** × 1 层 = **0.195 ms** |
| * Elementwise / Norm | 96.744 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.7802 ms** × 62 层 = **48.372 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.7802 ms** × 62 层 = **48.372 ms** |
| * GEMM | 13.197 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 32000×256×3072 (float16)  → 单次 **0.2129 ms** × 62 层 = **13.197 ms** |
| * MoE Communication | 6147.305 | 82.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=28,000,000,000B/s  → 单次 **99.1501 ms** × 62 层 = **6147.305 ms** |
| * MoE Compute | 679.820 | 9.1% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **10.9648 ms** × 62 层 = **679.820 ms** |
| **总计** | **7437.685** | **100%** | |

> 通信合计:6147.31 ms(82.7%)  — 计算合计:1290.38 ms(17.3%)  — 通信/计算 = 4.76×

## ISL=32000, `rtx_pro_5000` (SOL), BS=1, TTFT=5660.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 443.359 | 9.8% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **4.5839 ms** × 62 层 = **284.204 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×8192×3072 (nvfp4)  → 单次 **1.4669 ms** × 62 层 = **90.945 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×3072×6144 (nvfp4)  → 单次 **1.1001 ms** × 62 层 = **68.209 ms** |
| Logits + Other | 0.146 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1463 ms** × 1 层 = **0.146 ms** |
| * Elementwise / Norm | 72.558 | 1.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.5851 ms** × 62 层 = **36.279 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.5851 ms** × 62 层 = **36.279 ms** |
| * GEMM | 11.389 | 0.3% | `context_router_gemm` (query_gemm, compute): GEMM 32000×256×3072 (float16)  → 单次 **0.1837 ms** × 62 层 = **11.389 ms** |
| * MoE Communication | 3586.445 | 79.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=48,000,000,000B/s  → 单次 **57.8459 ms** × 62 层 = **3586.445 ms** |
| * MoE Compute | 409.254 | 9.0% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **6.6009 ms** × 62 层 = **409.254 ms** |
| **总计** | **4523.151** | **100%** | |

> 通信合计:3586.44 ms(79.3%)  — 计算合计:936.71 ms(20.7%)  — 通信/计算 = 3.83×

## ISL=32000, `ppu_m890p` (SOL), BS=3, TTFT=4703.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 879.773 | 35.9% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **9.0961 ms** × 62 层 = **563.957 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 96000×8192×3072 (nvfp4)  → 单次 **2.9107 ms** × 62 层 = **180.466 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 96000×3072×6144 (nvfp4)  → 单次 **2.1831 ms** × 62 层 = **135.350 ms** |
| Logits + Other | 0.173 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.1735 ms** × 1 层 = **0.173 ms** |
| * Elementwise / Norm | 86.045 | 3.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,359,296,000B  → 单次 **0.6939 ms** × 62 层 = **43.022 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,359,296,000B  → 单次 **0.6939 ms** × 62 层 = **43.022 ms** |
| * GEMM | 22.558 | 0.9% | `context_router_gemm` (query_gemm, compute): GEMM 96000×256×3072 (float16)  → 单次 **0.3638 ms** × 62 层 = **22.558 ms** |
| * MoE Communication | 646.577 | 26.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=96000·topk=8, H=3072, D+C=2,359,296,000+4,718,592,000B, intra on bw=800,000,000,000B/s  → 单次 **10.4287 ms** × 62 层 = **646.577 ms** |
| * MoE Compute | 812.098 | 33.2% | `context_moe` (query_moe, compute): MoE tok=6144000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **13.0984 ms** × 62 层 = **812.098 ms** |
| **总计** | **2447.225** | **100%** | |

> 通信合计:646.58 ms(26.4%)  — 计算合计:1800.65 ms(73.6%)  — 通信/计算 = 0.36×

## ISL=64000, `gb200` (SOL), BS=4, TTFT=4637.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 639.091 | 24.2% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **8.0531 ms** × 62 层 = **499.290 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 256000×8192×3072 (nvfp4)  → 单次 **1.2885 ms** × 62 层 = **79.886 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 256000×3072×6144 (nvfp4)  → 单次 **0.9664 ms** × 62 层 = **59.915 ms** |
| Logits + Other | 0.197 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 1 层 = **0.197 ms** |
| * Elementwise / Norm | 97.518 | 3.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 62 层 = **48.759 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 62 层 = **48.759 ms** |
| * GEMM | 13.218 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 256000×256×3072 (float16)  → 单次 **0.2132 ms** × 62 层 = **13.218 ms** |
| * MoE Communication | 1530.927 | 58.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=3072, D+C=6,291,456,000+12,582,912,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **24.6924 ms** × 62 层 = **1530.927 ms** |
| * MoE Compute | 359.489 | 13.6% | `context_moe` (query_moe, compute): MoE tok=16384000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **5.7982 ms** × 62 层 = **359.489 ms** |
| **总计** | **2640.439** | **100%** | |

> 通信合计:1530.93 ms(58.0%)  — 计算合计:1109.51 ms(42.0%)  — 通信/计算 = 1.38×

## ISL=64000, `b300_sxm` (SOL), BS=4, TTFT=4796.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 661.282 | 25.7% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **8.9478 ms** × 62 层 = **554.767 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 256000×8192×3072 (nvfp4)  → 单次 **0.9817 ms** × 62 层 = **60.866 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 256000×3072×6144 (nvfp4)  → 单次 **0.7363 ms** × 62 层 = **45.649 ms** |
| Logits + Other | 0.197 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 1 层 = **0.197 ms** |
| * Elementwise / Norm | 97.518 | 3.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 62 层 = **48.759 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 62 层 = **48.759 ms** |
| * GEMM | 13.218 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 256000×256×3072 (float16)  → 单次 **0.2132 ms** × 62 层 = **13.218 ms** |
| * MoE Communication | 1530.927 | 59.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=3072, D+C=6,291,456,000+12,582,912,000B, intra on bw=900,000,000,000B/s  → 单次 **24.6924 ms** × 62 层 = **1530.927 ms** |
| * MoE Compute | 273.896 | 10.6% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.4177 ms** × 62 层 = **273.896 ms** |
| **总计** | **2577.037** | **100%** | |

> 通信合计:1530.93 ms(59.4%)  — 计算合计:1046.11 ms(40.6%)  — 通信/计算 = 1.46×

## ISL=64000, `b200_sxm` (SOL), BS=4, TTFT=4970.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 710.101 | 25.8% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **8.9478 ms** × 62 层 = **554.767 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 256000×8192×3072 (nvfp4)  → 单次 **1.4317 ms** × 62 层 = **88.763 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 256000×3072×6144 (nvfp4)  → 单次 **1.0737 ms** × 62 层 = **66.572 ms** |
| Logits + Other | 0.197 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 1 层 = **0.197 ms** |
| * Elementwise / Norm | 97.518 | 3.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 62 层 = **48.759 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 62 层 = **48.759 ms** |
| * GEMM | 13.218 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 256000×256×3072 (float16)  → 单次 **0.2132 ms** × 62 层 = **13.218 ms** |
| * MoE Communication | 1530.927 | 55.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=3072, D+C=6,291,456,000+12,582,912,000B, intra on bw=900,000,000,000B/s  → 单次 **24.6924 ms** × 62 层 = **1530.927 ms** |
| * MoE Compute | 399.432 | 14.5% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **6.4425 ms** × 62 层 = **399.432 ms** |
| **总计** | **2751.392** | **100%** | |

> 通信合计:1530.93 ms(55.6%)  — 计算合计:1220.47 ms(44.4%)  — 通信/计算 = 1.25×

## ISL=64000, `h20_96gb` (SOL), BS=1, TTFT=15615.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3289.241 | 45.8% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **34.0079 ms** × 62 层 = **2108.488 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (fp8)  → 单次 **10.8825 ms** × 62 层 = **674.716 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (fp8)  → 单次 **8.1619 ms** × 62 层 = **506.037 ms** |
| Logits + Other | 0.096 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0959 ms** × 1 层 = **0.096 ms** |
| * Elementwise / Norm | 47.570 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.3836 ms** × 62 层 = **23.785 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.3836 ms** × 62 层 = **23.785 ms** |
| * GEMM | 42.170 | 0.6% | `context_router_gemm` (query_gemm, compute): GEMM 64000×256×3072 (float16)  → 单次 **0.6802 ms** × 62 层 = **42.170 ms** |
| * MoE Communication | 766.084 | 10.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=450,000,000,000B/s  → 单次 **12.3562 ms** × 62 层 = **766.084 ms** |
| * MoE Compute | 3036.223 | 42.3% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **48.9713 ms** × 62 层 = **3036.223 ms** |
| **总计** | **7181.383** | **100%** | |

> 通信合计:766.08 ms(10.7%)  — 计算合计:6415.30 ms(89.3%)  — 通信/计算 = 0.12×

## ISL=64000, `h20` (SOL), BS=1, TTFT=15615.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3289.241 | 45.8% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **34.0079 ms** × 62 层 = **2108.488 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (fp8)  → 单次 **10.8825 ms** × 62 层 = **674.716 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (fp8)  → 单次 **8.1619 ms** × 62 层 = **506.037 ms** |
| Logits + Other | 0.096 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0959 ms** × 1 层 = **0.096 ms** |
| * Elementwise / Norm | 47.570 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.3836 ms** × 62 层 = **23.785 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.3836 ms** × 62 层 = **23.785 ms** |
| * GEMM | 42.170 | 0.6% | `context_router_gemm` (query_gemm, compute): GEMM 64000×256×3072 (float16)  → 单次 **0.6802 ms** × 62 层 = **42.170 ms** |
| * MoE Communication | 766.084 | 10.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=450,000,000,000B/s  → 单次 **12.3562 ms** × 62 层 = **766.084 ms** |
| * MoE Compute | 3036.223 | 42.3% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **48.9713 ms** × 62 层 = **3036.223 ms** |
| **总计** | **7181.383** | **100%** | |

> 通信合计:766.08 ms(10.7%)  — 计算合计:6415.30 ms(89.3%)  — 通信/计算 = 0.12×

## ISL=64000, `gb300` (SOL), BS=4, TTFT=4471.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 592.491 | 23.9% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **8.0531 ms** × 62 层 = **499.290 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 256000×8192×3072 (nvfp4)  → 单次 **0.8590 ms** × 62 层 = **53.258 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 256000×3072×6144 (nvfp4)  → 单次 **0.6442 ms** × 62 层 = **39.943 ms** |
| Logits + Other | 0.197 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 1 层 = **0.197 ms** |
| * Elementwise / Norm | 97.518 | 3.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 62 层 = **48.759 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 6,291,456,000B  → 单次 **0.7864 ms** × 62 层 = **48.759 ms** |
| * GEMM | 13.218 | 0.5% | `context_router_gemm` (query_gemm, memory): GEMM 256000×256×3072 (float16)  → 单次 **0.2132 ms** × 62 层 = **13.218 ms** |
| * MoE Communication | 1530.927 | 61.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=3072, D+C=6,291,456,000+12,582,912,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **24.6924 ms** × 62 层 = **1530.927 ms** |
| * MoE Compute | 239.659 | 9.7% | `context_moe` (query_moe, compute): MoE tok=16384000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **3.8655 ms** × 62 层 = **239.659 ms** |
| **总计** | **2474.009** | **100%** | |

> 通信合计:1530.93 ms(61.9%)  — 计算合计:943.08 ms(38.1%)  — 通信/计算 = 1.62×

## ISL=64000, `h100_sxm` (SOL), BS=1, TTFT=3041.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 492.222 | 27.7% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **5.0891 ms** × 62 层 = **315.527 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (fp8)  → 单次 **1.6285 ms** × 62 层 = **100.969 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (fp8)  → 单次 **1.2214 ms** × 62 层 = **75.726 ms** |
| Logits + Other | 0.117 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1174 ms** × 1 层 = **0.117 ms** |
| * Elementwise / Norm | 58.219 | 3.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 62 层 = **29.110 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 62 层 = **29.110 ms** |
| * GEMM | 7.913 | 0.4% | `context_router_gemm` (query_gemm, memory): GEMM 64000×256×3072 (float16)  → 单次 **0.1276 ms** × 62 层 = **7.913 ms** |
| * MoE Communication | 766.084 | 43.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=450,000,000,000B/s  → 单次 **12.3562 ms** × 62 层 = **766.084 ms** |
| * MoE Compute | 454.359 | 25.5% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **7.3284 ms** × 62 层 = **454.359 ms** |
| **总计** | **1778.915** | **100%** | |

> 通信合计:766.08 ms(43.1%)  — 计算合计:1012.83 ms(56.9%)  — 通信/计算 = 0.76×

## ISL=64000, `mi355x` (SOL), BS=3, TTFT=4649.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 476.176 | 15.1% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **6.0002 ms** × 62 层 = **372.012 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 192000×8192×3072 (nvfp4)  → 单次 **0.9600 ms** × 62 层 = **59.522 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 192000×3072×6144 (nvfp4)  → 单次 **0.7200 ms** × 62 层 = **44.641 ms** |
| Logits + Other | 0.147 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.1475 ms** × 1 层 = **0.147 ms** |
| * Elementwise / Norm | 73.138 | 2.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 4,718,592,000B  → 单次 **0.5898 ms** × 62 层 = **36.569 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 4,718,592,000B  → 单次 **0.5898 ms** × 62 层 = **36.569 ms** |
| * GEMM | 9.916 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 192000×256×3072 (float16)  → 单次 **0.1599 ms** × 62 层 = **9.916 ms** |
| * MoE Communication | 2333.886 | 73.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=192000·topk=8, H=3072, D+C=4,718,592,000+9,437,184,000B, intra on bw=5.375e+11B/s  → 单次 **37.6433 ms** × 62 层 = **2333.886 ms** |
| * MoE Compute | 267.849 | 8.5% | `context_moe` (query_moe, compute): MoE tok=1536000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.3201 ms** × 62 层 = **267.849 ms** |
| **总计** | **3161.113** | **100%** | |

> 通信合计:2333.89 ms(73.8%)  — 计算合计:827.23 ms(26.2%)  — 通信/计算 = 2.82×

## ISL=64000, `ascend_950pr` (SOL), BS=1, TTFT=7607.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 998.580 | 22.3% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **12.5829 ms** × 62 层 = **780.141 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (nvfp4)  → 单次 **2.0133 ms** × 62 层 = **124.822 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (nvfp4)  → 单次 **1.5099 ms** × 62 层 = **93.617 ms** |
| Logits + Other | 0.246 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2458 ms** × 1 层 = **0.246 ms** |
| * Elementwise / Norm | 121.897 | 2.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.9830 ms** × 62 层 = **60.948 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.9830 ms** × 62 层 = **60.948 ms** |
| * GEMM | 16.568 | 0.4% | `context_router_gemm` (query_gemm, memory): GEMM 64000×256×3072 (float16)  → 单次 **0.2672 ms** × 62 层 = **16.568 ms** |
| * MoE Communication | 2787.456 | 62.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=1.500e+11B/s  → 单次 **44.9590 ms** × 62 层 = **2787.456 ms** |
| * MoE Compute | 561.701 | 12.5% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=4  → 单次 **9.0597 ms** × 62 层 = **561.701 ms** |
| **总计** | **4486.448** | **100%** | |

> 通信合计:2787.46 ms(62.1%)  — 计算合计:1698.99 ms(37.9%)  — 通信/计算 = 1.64×

## ISL=64000, `l20` (SOL), BS=1, TTFT=23165.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2036.853 | 11.4% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **21.0593 ms** × 62 层 = **1305.675 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (fp8)  → 单次 **6.7390 ms** × 62 层 = **417.816 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (fp8)  → 单次 **5.0542 ms** × 62 层 = **313.362 ms** |
| Logits + Other | 0.455 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.4551 ms** × 1 层 = **0.455 ms** |
| * Elementwise / Norm | 225.735 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.8204 ms** × 62 层 = **112.868 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.8204 ms** × 62 层 = **112.868 ms** |
| * GEMM | 30.681 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 64000×256×3072 (float16)  → 单次 **0.4949 ms** × 62 层 = **30.681 ms** |
| * MoE Communication | 13768.426 | 76.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=25,000,000,000B/s  → 单次 **222.0714 ms** × 62 层 = **13768.426 ms** |
| * MoE Compute | 1880.171 | 10.5% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **30.3253 ms** × 62 层 = **1880.171 ms** |
| **总计** | **17942.322** | **100%** | |

> 通信合计:13768.43 ms(76.7%)  — 计算合计:4173.90 ms(23.3%)  — 通信/计算 = 3.30×

## ISL=64000, `rtx_pro_6000` (SOL), BS=1, TTFT=11055.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 798.864 | 9.3% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **10.0663 ms** × 62 层 = **624.113 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (nvfp4)  → 单次 **1.6106 ms** × 62 层 = **99.858 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (nvfp4)  → 单次 **1.2080 ms** × 62 层 = **74.893 ms** |
| Logits + Other | 0.246 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2462 ms** × 1 层 = **0.246 ms** |
| * Elementwise / Norm | 122.126 | 1.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.9849 ms** × 62 层 = **61.063 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.9849 ms** × 62 层 = **61.063 ms** |
| * GEMM | 16.599 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 64000×256×3072 (float16)  → 单次 **0.2677 ms** × 62 层 = **16.599 ms** |
| * MoE Communication | 7171.649 | 83.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=48,000,000,000B/s  → 单次 **115.6718 ms** × 62 层 = **7171.649 ms** |
| * MoE Compute | 449.361 | 5.3% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **7.2478 ms** × 62 层 = **449.361 ms** |
| **总计** | **8558.846** | **100%** | |

> 通信合计:7171.65 ms(83.8%)  — 计算合计:1387.20 ms(16.2%)  — 通信/计算 = 5.17×

## ISL=64000, `rtx_pro_5000` (SOL), BS=1, TTFT=14160.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1455.126 | 15.1% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **18.3358 ms** × 62 层 = **1136.817 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (nvfp4)  → 单次 **2.9337 ms** × 62 层 = **181.891 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (nvfp4)  → 单次 **2.2003 ms** × 62 层 = **136.418 ms** |
| Logits + Other | 0.293 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2926 ms** × 1 层 = **0.293 ms** |
| * Elementwise / Norm | 145.115 | 1.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.1703 ms** × 62 层 = **72.558 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.1703 ms** × 62 层 = **72.558 ms** |
| * GEMM | 22.778 | 0.2% | `context_router_gemm` (query_gemm, compute): GEMM 64000×256×3072 (float16)  → 单次 **0.3674 ms** × 62 层 = **22.778 ms** |
| * MoE Communication | 7171.649 | 74.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=48,000,000,000B/s  → 单次 **115.6718 ms** × 62 层 = **7171.649 ms** |
| * MoE Compute | 818.508 | 8.5% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **13.2017 ms** × 62 层 = **818.508 ms** |
| **总计** | **9613.469** | **100%** | |

> 通信合计:7171.65 ms(74.6%)  — 计算合计:2441.82 ms(25.4%)  — 通信/计算 = 2.94×

## ISL=64000, `h200_sxm` (SOL), BS=1, TTFT=3021.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 492.222 | 28.0% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **5.0891 ms** × 62 层 = **315.527 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (fp8)  → 单次 **1.6285 ms** × 62 层 = **100.969 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (fp8)  → 单次 **1.2214 ms** × 62 层 = **75.726 ms** |
| Logits + Other | 0.082 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0819 ms** × 1 层 = **0.082 ms** |
| * Elementwise / Norm | 40.632 | 2.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.3277 ms** × 62 层 = **20.316 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.3277 ms** × 62 层 = **20.316 ms** |
| * GEMM | 6.311 | 0.4% | `context_router_gemm` (query_gemm, compute): GEMM 64000×256×3072 (float16)  → 单次 **0.1018 ms** × 62 层 = **6.311 ms** |
| * MoE Communication | 766.084 | 43.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=450,000,000,000B/s  → 单次 **12.3562 ms** × 62 层 = **766.084 ms** |
| * MoE Compute | 454.359 | 25.8% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **7.3284 ms** × 62 层 = **454.359 ms** |
| **总计** | **1759.690** | **100%** | |

> 通信合计:766.08 ms(43.5%)  — 计算合计:993.61 ms(56.5%)  — 通信/计算 = 0.77×

## ISL=64000, `rtx4090` (SOL), BS=1, TTFT=19122.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1472.943 | 9.6% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **15.2289 ms** × 62 层 = **944.195 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (fp8)  → 单次 **4.8733 ms** × 62 层 = **302.142 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (fp8)  → 单次 **3.6549 ms** × 62 层 = **226.607 ms** |
| Logits + Other | 0.390 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.3901 ms** × 1 层 = **0.390 ms** |
| * Elementwise / Norm | 193.487 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.5604 ms** × 62 层 = **96.744 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.5604 ms** × 62 层 = **96.744 ms** |
| * GEMM | 26.298 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 64000×256×3072 (float16)  → 单次 **0.4242 ms** × 62 层 = **26.298 ms** |
| * MoE Communication | 12293.370 | 80.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=28,000,000,000B/s  → 单次 **198.2802 ms** × 62 层 = **12293.370 ms** |
| * MoE Compute | 1359.640 | 8.9% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **21.9297 ms** × 62 层 = **1359.640 ms** |
| **总计** | **15346.129** | **100%** | |

> 通信合计:12293.37 ms(80.1%)  — 计算合计:3052.76 ms(19.9%)  — 通信/计算 = 4.03×

## ISL=64000, `rtx4090_48gb` (SOL), BS=1, TTFT=19122.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1472.943 | 9.6% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **15.2289 ms** × 62 层 = **944.195 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (fp8)  → 单次 **4.8733 ms** × 62 层 = **302.142 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (fp8)  → 单次 **3.6549 ms** × 62 层 = **226.607 ms** |
| Logits + Other | 0.390 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.3901 ms** × 1 层 = **0.390 ms** |
| * Elementwise / Norm | 193.487 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.5604 ms** × 62 层 = **96.744 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **1.5604 ms** × 62 层 = **96.744 ms** |
| * GEMM | 26.298 | 0.2% | `context_router_gemm` (query_gemm, memory): GEMM 64000×256×3072 (float16)  → 单次 **0.4242 ms** × 62 层 = **26.298 ms** |
| * MoE Communication | 12293.370 | 80.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=28,000,000,000B/s  → 单次 **198.2802 ms** × 62 层 = **12293.370 ms** |
| * MoE Compute | 1359.640 | 8.9% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **21.9297 ms** × 62 层 = **1359.640 ms** |
| **总计** | **15346.129** | **100%** | |

> 通信合计:12293.37 ms(80.1%)  — 计算合计:3052.76 ms(19.9%)  — 通信/计算 = 4.03×

## ISL=64000, `h800_sxm` (SOL), BS=1, TTFT=3996.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 491.974 | 18.0% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **5.0866 ms** × 62 层 = **315.368 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (fp8)  → 单次 **1.6277 ms** × 62 层 = **100.918 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (fp8)  → 单次 **1.2208 ms** × 62 层 = **75.688 ms** |
| Logits + Other | 0.117 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1174 ms** × 1 层 = **0.117 ms** |
| * Elementwise / Norm | 58.219 | 2.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 62 层 = **29.110 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4695 ms** × 62 层 = **29.110 ms** |
| * GEMM | 7.913 | 0.3% | `context_router_gemm` (query_gemm, memory): GEMM 64000×256×3072 (float16)  → 单次 **0.1276 ms** × 62 层 = **7.913 ms** |
| * MoE Communication | 1722.138 | 63.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=200,000,000,000B/s  → 单次 **27.7764 ms** × 62 层 = **1722.138 ms** |
| * MoE Compute | 454.129 | 16.6% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **7.3247 ms** × 62 层 = **454.129 ms** |
| **总计** | **2734.491** | **100%** | |

> 通信合计:1722.14 ms(63.0%)  — 计算合计:1012.35 ms(37.0%)  — 通信/计算 = 1.70×

## ISL=64000, `rtx5090` (SOL), BS=1, TTFT=11762.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 953.050 | 10.9% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **12.0123 ms** × 62 层 = **744.764 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (nvfp4)  → 单次 **1.9197 ms** × 62 层 = **119.020 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (nvfp4)  → 单次 **1.4398 ms** × 62 层 = **89.265 ms** |
| Logits + Other | 0.218 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2185 ms** × 1 层 = **0.218 ms** |
| * Elementwise / Norm | 108.353 | 1.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.8738 ms** × 62 层 = **54.176 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.8738 ms** × 62 层 = **54.176 ms** |
| * GEMM | 14.895 | 0.2% | `context_router_gemm` (query_gemm, compute): GEMM 64000×256×3072 (float16)  → 单次 **0.2402 ms** × 62 层 = **14.895 ms** |
| * MoE Communication | 7171.649 | 81.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=48,000,000,000B/s  → 单次 **115.6718 ms** × 62 层 = **7171.649 ms** |
| * MoE Compute | 535.591 | 6.1% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **8.6386 ms** × 62 层 = **535.591 ms** |
| **总计** | **8783.757** | **100%** | |

> 通信合计:7171.65 ms(81.6%)  — 计算合计:1612.11 ms(18.4%)  — 通信/计算 = 4.45×

## ISL=64000, `ppu_m890l` (SOL), BS=1, TTFT=5393.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1042.903 | 48.9% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **13.1414 ms** × 62 层 = **814.768 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (nvfp4)  → 单次 **2.1026 ms** × 62 层 = **130.363 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (nvfp4)  → 单次 **1.5770 ms** × 62 层 = **97.772 ms** |
| Logits + Other | 0.116 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1157 ms** × 1 层 = **0.116 ms** |
| * Elementwise / Norm | 57.363 | 2.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4626 ms** × 62 层 = **28.682 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4626 ms** × 62 层 = **28.682 ms** |
| * GEMM | 16.295 | 0.8% | `context_router_gemm` (query_gemm, compute): GEMM 64000×256×3072 (float16)  → 单次 **0.2628 ms** × 62 层 = **16.295 ms** |
| * MoE Communication | 431.465 | 20.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=800,000,000,000B/s  → 单次 **6.9591 ms** × 62 层 = **431.465 ms** |
| * MoE Compute | 586.633 | 27.5% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **9.4618 ms** × 62 层 = **586.633 ms** |
| **总计** | **2134.775** | **100%** | |

> 通信合计:431.46 ms(20.2%)  — 计算合计:1703.31 ms(79.8%)  — 通信/计算 = 0.25×

## ISL=64000, `ppu_m890p` (SOL), BS=1, TTFT=5015.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 962.487 | 47.9% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **12.1281 ms** × 62 层 = **751.943 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (nvfp4)  → 单次 **1.9405 ms** × 62 层 = **120.311 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (nvfp4)  → 单次 **1.4554 ms** × 62 层 = **90.233 ms** |
| Logits + Other | 0.116 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1157 ms** × 1 层 = **0.116 ms** |
| * Elementwise / Norm | 57.363 | 2.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4626 ms** × 62 层 = **28.682 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.4626 ms** × 62 层 = **28.682 ms** |
| * GEMM | 15.039 | 0.7% | `context_router_gemm` (query_gemm, compute): GEMM 64000×256×3072 (float16)  → 单次 **0.2426 ms** × 62 层 = **15.039 ms** |
| * MoE Communication | 431.465 | 21.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=800,000,000,000B/s  → 单次 **6.9591 ms** × 62 层 = **431.465 ms** |
| * MoE Compute | 541.399 | 27.0% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **8.7322 ms** × 62 层 = **541.399 ms** |
| **总计** | **2007.868** | **100%** | |

> 通信合计:431.46 ms(21.5%)  — 计算合计:1576.40 ms(78.5%)  — 通信/计算 = 0.27×

## ISL=64000, `ppu_m530` (SOL), BS=1, TTFT=8595.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1627.014 | 46.3% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **20.5017 ms** × 62 层 = **1271.105 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (nvfp4)  → 单次 **3.2803 ms** × 62 层 = **203.377 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (nvfp4)  → 单次 **2.4602 ms** × 62 层 = **152.533 ms** |
| Logits + Other | 0.164 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1638 ms** × 1 层 = **0.164 ms** |
| * Elementwise / Norm | 81.265 | 2.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.6554 ms** × 62 层 = **40.632 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.6554 ms** × 62 层 = **40.632 ms** |
| * GEMM | 25.370 | 0.7% | `context_router_gemm` (query_gemm, compute): GEMM 64000×256×3072 (float16)  → 单次 **0.4092 ms** × 62 层 = **25.370 ms** |
| * MoE Communication | 861.689 | 24.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=400,000,000,000B/s  → 单次 **13.8982 ms** × 62 层 = **861.689 ms** |
| * MoE Compute | 915.195 | 26.1% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **14.7612 ms** × 62 层 = **915.195 ms** |
| **总计** | **3510.698** | **100%** | |

> 通信合计:861.69 ms(24.5%)  — 计算合计:2649.01 ms(75.5%)  — 通信/计算 = 0.33×

## ISL=64000, `mi308x` (SOL), BS=1, TTFT=11762.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2398.068 | 42.7% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **24.7939 ms** × 62 层 = **1537.223 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×8192×3072 (fp8)  → 单次 **7.9341 ms** × 62 层 = **491.911 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×3072×6144 (fp8)  → 单次 **5.9505 ms** × 62 层 = **368.933 ms** |
| Logits + Other | 0.074 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0742 ms** × 1 层 = **0.074 ms** |
| * Elementwise / Norm | 36.799 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.2968 ms** × 62 层 = **18.400 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.2968 ms** × 62 层 = **18.400 ms** |
| * GEMM | 30.744 | 0.5% | `context_router_gemm` (query_gemm, compute): GEMM 64000×256×3072 (float16)  → 单次 **0.4959 ms** × 62 层 = **30.744 ms** |
| * MoE Communication | 934.125 | 16.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=4.480e+11B/s  → 单次 **15.0665 ms** × 62 层 = **934.125 ms** |
| * MoE Compute | 2213.601 | 39.4% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **35.7032 ms** × 62 层 = **2213.601 ms** |
| **总计** | **5613.411** | **100%** | |

> 通信合计:934.12 ms(16.6%)  — 计算合计:4679.29 ms(83.4%)  — 通信/计算 = 0.20×

## ISL=4000, `h20` (EMPIRICAL), BS=9, TTFT=4511.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 953.910 | 23.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 36000×8192×3072 (fp8)  → 单次 **7.6518 ms** × 62 层 = **474.410 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 36000×3072×6144 (fp8)  → 单次 **5.7388 ms** × 62 层 = **355.807 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷8.3e-05): mem-op 1,024B  → 单次 **1.9951 ms** × 62 层 = **123.693 ms** |
| Logits + Other | 0.070 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 221,184,000B  → 单次 **0.0704 ms** × 1 层 = **0.070 ms** |
| * Elementwise / Norm | 33.819 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 884,736,000B  → 单次 **0.2727 ms** × 62 层 = **16.910 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 884,736,000B  → 单次 **0.2727 ms** × 62 层 = **16.910 ms** |
| * GEMM | 29.651 | 0.7% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 36000×256×3072 (float16)  → 单次 **0.4782 ms** × 62 层 = **29.651 ms** |
| * MoE Communication | 862.929 | 21.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=36000·topk=8, H=3072, D+C=884,736,000+1,769,472,000B, intra on bw=450,000,000,000B/s  → 单次 **13.9182 ms** × 62 层 = **862.929 ms** |
| * MoE Compute | 2134.844 | 53.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=288000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **34.4330 ms** × 62 层 = **2134.844 ms** |
| **总计** | **4015.224** | **100%** | |

> 通信合计:862.93 ms(21.5%)  — 计算合计:3152.29 ms(78.5%)  — 通信/计算 = 0.27×

## ISL=4000, `b300_sxm` (EMPIRICAL), BS=64, TTFT=3967.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 191.081 | 5.1% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×8192×3072 (nvfp4)  → 单次 **1.2271 ms** × 62 层 = **76.082 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **0.9345 ms** × 62 层 = **57.937 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×3072×6144 (nvfp4)  → 单次 **0.9204 ms** × 62 层 = **57.062 ms** |
| Logits + Other | 0.249 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 1 层 = **0.249 ms** |
| * Elementwise / Norm | 122.269 | 3.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 6,291,456,000B  → 单次 **0.9860 ms** × 62 层 = **61.134 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 6,291,456,000B  → 单次 **0.9860 ms** × 62 层 = **61.134 ms** |
| * GEMM | 16.522 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 256000×256×3072 (float16)  → 单次 **0.2665 ms** × 62 层 = **16.522 ms** |
| * MoE Communication | 3061.855 | 82.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=256000·topk=8, H=3072, D+C=6,291,456,000+12,582,912,000B, intra on bw=900,000,000,000B/s  → 单次 **49.3848 ms** × 62 层 = **3061.855 ms** |
| * MoE Compute | 342.370 | 9.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **5.5221 ms** × 62 层 = **342.370 ms** |
| **总计** | **3734.346** | **100%** | |

> 通信合计:3061.85 ms(82.0%)  — 计算合计:672.49 ms(18.0%)  — 通信/计算 = 4.55×

## ISL=4000, `h20_96gb` (EMPIRICAL), BS=9, TTFT=4511.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 953.910 | 23.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 36000×8192×3072 (fp8)  → 单次 **7.6518 ms** × 62 层 = **474.410 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 36000×3072×6144 (fp8)  → 单次 **5.7388 ms** × 62 层 = **355.807 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷8.3e-05): mem-op 1,024B  → 单次 **1.9951 ms** × 62 层 = **123.693 ms** |
| Logits + Other | 0.070 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 221,184,000B  → 单次 **0.0704 ms** × 1 层 = **0.070 ms** |
| * Elementwise / Norm | 33.819 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 884,736,000B  → 单次 **0.2727 ms** × 62 层 = **16.910 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 884,736,000B  → 单次 **0.2727 ms** × 62 层 = **16.910 ms** |
| * GEMM | 29.651 | 0.7% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 36000×256×3072 (float16)  → 单次 **0.4782 ms** × 62 层 = **29.651 ms** |
| * MoE Communication | 862.929 | 21.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=36000·topk=8, H=3072, D+C=884,736,000+1,769,472,000B, intra on bw=450,000,000,000B/s  → 单次 **13.9182 ms** × 62 层 = **862.929 ms** |
| * MoE Compute | 2134.844 | 53.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=288000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **34.4330 ms** × 62 层 = **2134.844 ms** |
| **总计** | **4015.224** | **100%** | |

> 通信合计:862.93 ms(21.5%)  — 计算合计:3152.29 ms(78.5%)  — 通信/计算 = 0.27×

## ISL=4000, `b200_sxm` (EMPIRICAL), BS=64, TTFT=4185.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 252.105 | 6.4% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×8192×3072 (nvfp4)  → 单次 **1.7896 ms** × 62 层 = **110.953 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×3072×6144 (nvfp4)  → 单次 **1.3422 ms** × 62 层 = **83.215 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **0.9345 ms** × 62 层 = **57.937 ms** |
| Logits + Other | 0.249 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 1 层 = **0.249 ms** |
| * Elementwise / Norm | 122.269 | 3.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 6,291,456,000B  → 单次 **0.9860 ms** × 62 层 = **61.134 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 6,291,456,000B  → 单次 **0.9860 ms** × 62 层 = **61.134 ms** |
| * GEMM | 16.522 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 256000×256×3072 (float16)  → 单次 **0.2665 ms** × 62 层 = **16.522 ms** |
| * MoE Communication | 3061.855 | 77.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=256000·topk=8, H=3072, D+C=6,291,456,000+12,582,912,000B, intra on bw=900,000,000,000B/s  → 单次 **49.3848 ms** × 62 层 = **3061.855 ms** |
| * MoE Compute | 499.290 | 12.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **8.0531 ms** × 62 层 = **499.290 ms** |
| **总计** | **3952.290** | **100%** | |

> 通信合计:3061.85 ms(77.5%)  — 计算合计:890.44 ms(22.5%)  — 通信/计算 = 3.44×

## ISL=4000, `h100_sxm` (EMPIRICAL), BS=23, TTFT=3693.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 364.895 | 10.4% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 92000×8192×3072 (fp8)  → 单次 **2.9263 ms** × 62 层 = **181.428 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 92000×3072×6144 (fp8)  → 单次 **2.1947 ms** × 62 层 = **136.071 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **0.7644 ms** × 62 层 = **47.396 ms** |
| Logits + Other | 0.214 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 565,248,000B  → 单次 **0.2139 ms** × 1 层 = **0.214 ms** |
| * Elementwise / Norm | 104.985 | 3.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 2,260,992,000B  → 单次 **0.8467 ms** × 62 层 = **52.493 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 2,260,992,000B  → 单次 **0.8467 ms** × 62 层 = **52.493 ms** |
| * GEMM | 14.203 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 92000×256×3072 (float16)  → 单次 **0.2291 ms** × 62 层 = **14.203 ms** |
| * MoE Communication | 2201.406 | 62.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=92000·topk=8, H=3072, D+C=2,260,992,000+4,521,984,000B, intra on bw=450,000,000,000B/s  → 单次 **35.5065 ms** × 62 层 = **2201.406 ms** |
| * MoE Compute | 816.426 | 23.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=736000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **13.1682 ms** × 62 层 = **816.426 ms** |
| **总计** | **3502.128** | **100%** | |

> 通信合计:2201.41 ms(62.9%)  — 计算合计:1300.72 ms(37.1%)  — 通信/计算 = 1.69×

## ISL=4000, `gb200` (EMPIRICAL), BS=64, TTFT=4087.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 226.910 | 5.9% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×8192×3072 (nvfp4)  → 单次 **1.6106 ms** × 62 层 = **99.858 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×3072×6144 (nvfp4)  → 单次 **1.2080 ms** × 62 层 = **74.893 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **0.8413 ms** × 62 层 = **52.158 ms** |
| Logits + Other | 0.249 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 1 层 = **0.249 ms** |
| * Elementwise / Norm | 122.269 | 3.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 6,291,456,000B  → 单次 **0.9860 ms** × 62 层 = **61.134 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 6,291,456,000B  → 单次 **0.9860 ms** × 62 层 = **61.134 ms** |
| * GEMM | 16.522 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 256000×256×3072 (float16)  → 单次 **0.2665 ms** × 62 层 = **16.522 ms** |
| * MoE Communication | 3061.855 | 79.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=256000·topk=8, H=3072, D+C=6,291,456,000+12,582,912,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **49.3848 ms** × 62 层 = **3061.855 ms** |
| * MoE Compute | 449.361 | 11.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16384000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **7.2478 ms** × 62 层 = **449.361 ms** |
| **总计** | **3877.165** | **100%** | |

> 通信合计:3061.85 ms(79.0%)  — 计算合计:815.31 ms(21.0%)  — 通信/计算 = 3.76×

## ISL=4000, `ascend_950pr` (EMPIRICAL), BS=11, TTFT=4905.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 243.740 | 5.2% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 44000×8192×3072 (nvfp4)  → 单次 **1.7302 ms** × 62 层 = **107.269 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 44000×3072×6144 (nvfp4)  → 单次 **1.2976 ms** × 62 层 = **80.452 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00021): mem-op 1,024B  → 单次 **0.9035 ms** × 62 层 = **56.019 ms** |
| Logits + Other | 0.214 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 270,336,000B  → 单次 **0.2142 ms** × 1 层 = **0.214 ms** |
| * Elementwise / Norm | 105.127 | 2.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,081,344,000B  → 单次 **0.8478 ms** × 62 层 = **52.564 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,081,344,000B  → 单次 **0.8478 ms** × 62 层 = **52.564 ms** |
| * GEMM | 14.262 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 44000×256×3072 (float16)  → 单次 **0.2300 ms** × 62 层 = **14.262 ms** |
| * MoE Communication | 3833.527 | 81.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=44000·topk=8, H=3072, D+C=1,081,344,000+2,162,688,000B, intra on bw=1.500e+11B/s  → 单次 **61.8311 ms** × 62 层 = **3833.527 ms** |
| * MoE Compute | 482.712 | 10.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=176000·topk=8, H=3072, I=1536, E=256/EP=4  → 单次 **7.7857 ms** × 62 层 = **482.712 ms** |
| **总计** | **4679.582** | **100%** | |

> 通信合计:3833.53 ms(81.9%)  — 计算合计:846.05 ms(18.1%)  — 通信/计算 = 4.53×

## ISL=4000, `l20` (EMPIRICAL), BS=2, TTFT=3980.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 131.397 | 3.4% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×8192×3072 (fp8)  → 单次 **1.0530 ms** × 62 层 = **65.284 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×3072×6144 (fp8)  → 单次 **0.7897 ms** × 62 层 = **48.963 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00039): mem-op 1,024B  → 单次 **0.2766 ms** × 62 层 = **17.150 ms** |
| Logits + Other | 0.074 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 49,152,000B  → 单次 **0.0741 ms** × 1 层 = **0.074 ms** |
| * Elementwise / Norm | 35.643 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2874 ms** × 62 层 = **17.822 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2874 ms** × 62 层 = **17.822 ms** |
| * GEMM | 4.917 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8000×256×3072 (float16)  → 单次 **0.0793 ms** × 62 层 = **4.917 ms** |
| * MoE Communication | 3444.277 | 88.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=8000·topk=8, H=3072, D+C=196,608,000+393,216,000B, intra on bw=25,000,000,000B/s  → 单次 **55.5528 ms** × 62 层 = **3444.277 ms** |
| * MoE Compute | 293.777 | 7.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.7383 ms** × 62 层 = **293.777 ms** |
| **总计** | **3910.085** | **100%** | |

> 通信合计:3444.28 ms(88.1%)  — 计算合计:465.81 ms(11.9%)  — 通信/计算 = 7.39×

## ISL=4000, `mi308x` (EMPIRICAL), BS=12, TTFT=4950.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 927.286 | 20.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 48000×8192×3072 (fp8)  → 单次 **7.4382 ms** × 62 层 = **461.167 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 48000×3072×6144 (fp8)  → 单次 **5.5786 ms** × 62 层 = **345.875 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷6.4e-05): mem-op 1,024B  → 单次 **1.9394 ms** × 62 层 = **120.244 ms** |
| Logits + Other | 0.073 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 294,912,000B  → 单次 **0.0726 ms** × 1 层 = **0.073 ms** |
| * Elementwise / Norm | 34.871 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.2812 ms** × 62 层 = **17.436 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.2812 ms** × 62 层 = **17.436 ms** |
| * GEMM | 28.823 | 0.6% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 48000×256×3072 (float16)  → 单次 **0.4649 ms** × 62 层 = **28.823 ms** |
| * MoE Communication | 1401.807 | 31.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=48000·topk=8, H=3072, D+C=1,179,648,000+2,359,296,000B, intra on bw=4.480e+11B/s  → 单次 **22.6098 ms** × 62 层 = **1401.807 ms** |
| * MoE Compute | 2075.251 | 46.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=384000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **33.4718 ms** × 62 层 = **2075.251 ms** |
| **总计** | **4468.111** | **100%** | |

> 通信合计:1401.81 ms(31.4%)  — 计算合计:3066.30 ms(68.6%)  — 通信/计算 = 0.46×

## ISL=4000, `gb300` (EMPIRICAL), BS=64, TTFT=3879.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 168.659 | 4.6% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×8192×3072 (nvfp4)  → 单次 **1.0737 ms** × 62 层 = **66.572 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **0.8413 ms** × 62 层 = **52.158 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×3072×6144 (nvfp4)  → 单次 **0.8053 ms** × 62 层 = **49.929 ms** |
| Logits + Other | 0.249 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 1 层 = **0.249 ms** |
| * Elementwise / Norm | 122.269 | 3.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 6,291,456,000B  → 单次 **0.9860 ms** × 62 层 = **61.134 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 6,291,456,000B  → 单次 **0.9860 ms** × 62 层 = **61.134 ms** |
| * GEMM | 16.522 | 0.5% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 256000×256×3072 (float16)  → 单次 **0.2665 ms** × 62 层 = **16.522 ms** |
| * MoE Communication | 3061.855 | 83.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=256000·topk=8, H=3072, D+C=6,291,456,000+12,582,912,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **49.3848 ms** × 62 层 = **3061.855 ms** |
| * MoE Compute | 299.574 | 8.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16384000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **4.8318 ms** × 62 层 = **299.574 ms** |
| **总计** | **3669.128** | **100%** | |

> 通信合计:3061.85 ms(83.4%)  — 计算合计:607.27 ms(16.6%)  — 通信/计算 = 5.04×

## ISL=4000, `h800_sxm` (EMPIRICAL), BS=17, TTFT=4762.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 269.608 | 5.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 68000×8192×3072 (fp8)  → 单次 **2.1618 ms** × 62 层 = **134.031 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 68000×3072×6144 (fp8)  → 单次 **1.6213 ms** × 62 层 = **100.523 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **0.5654 ms** × 62 层 = **35.053 ms** |
| Logits + Other | 0.159 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 417,792,000B  → 单次 **0.1589 ms** × 1 层 = **0.159 ms** |
| * Elementwise / Norm | 77.695 | 1.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,671,168,000B  → 单次 **0.6266 ms** × 62 层 = **38.847 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,671,168,000B  → 单次 **0.6266 ms** × 62 层 = **38.847 ms** |
| * GEMM | 10.507 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 68000×256×3072 (float16)  → 单次 **0.1695 ms** × 62 层 = **10.507 ms** |
| * MoE Communication | 3659.389 | 79.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=68000·topk=8, H=3072, D+C=1,671,168,000+3,342,336,000B, intra on bw=200,000,000,000B/s  → 单次 **59.0224 ms** × 62 层 = **3659.389 ms** |
| * MoE Compute | 603.140 | 13.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=544000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **9.7281 ms** × 62 层 = **603.140 ms** |
| **总计** | **4620.498** | **100%** | |

> 通信合计:3659.39 ms(79.2%)  — 计算合计:961.11 ms(20.8%)  — 通信/计算 = 3.81×

## ISL=4000, `rtx4090` (EMPIRICAL), BS=1, TTFT=1737.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 47.605 | 2.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×8192×3072 (fp8)  → 单次 **0.3807 ms** × 62 层 = **23.605 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×3072×6144 (fp8)  → 单次 **0.2855 ms** × 62 层 = **17.704 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00034): mem-op 1,024B  → 单次 **0.1016 ms** × 62 层 = **6.296 ms** |
| Logits + Other | 0.033 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.73): mem-op 24,576,000B  → 单次 **0.0335 ms** × 1 层 = **0.033 ms** |
| * Elementwise / Norm | 15.488 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 98,304,000B  → 单次 **0.1249 ms** × 62 层 = **7.744 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 98,304,000B  → 单次 **0.1249 ms** × 62 层 = **7.744 ms** |
| * GEMM | 2.478 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4000×256×3072 (float16)  → 单次 **0.0400 ms** × 62 层 = **2.478 ms** |
| * MoE Communication | 1538.996 | 90.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=4000·topk=8, H=3072, D+C=98,304,000+196,608,000B, intra on bw=28,000,000,000B/s  → 单次 **24.8225 ms** × 62 层 = **1538.996 ms** |
| * MoE Compute | 106.222 | 6.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **1.7133 ms** × 62 层 = **106.222 ms** |
| **总计** | **1710.823** | **100%** | |

> 通信合计:1539.00 ms(90.0%)  — 计算合计:171.83 ms(10.0%)  — 通信/计算 = 8.96×

## ISL=4000, `h200_sxm` (EMPIRICAL), BS=31, TTFT=4929.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 491.763 | 10.5% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 124000×8192×3072 (fp8)  → 单次 **3.9441 ms** × 62 层 = **244.533 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 124000×3072×6144 (fp8)  → 单次 **2.9581 ms** × 62 层 = **183.400 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷7.1e-05): mem-op 1,024B  → 单次 **1.0295 ms** × 62 层 = **63.829 ms** |
| Logits + Other | 0.201 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 761,856,000B  → 单次 **0.2014 ms** × 1 层 = **0.201 ms** |
| * Elementwise / Norm | 98.778 | 2.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,047,424,000B  → 单次 **0.7966 ms** × 62 层 = **49.389 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,047,424,000B  → 单次 **0.7966 ms** × 62 层 = **49.389 ms** |
| * GEMM | 15.283 | 0.3% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 124000×256×3072 (float16)  → 单次 **0.2465 ms** × 62 层 = **15.283 ms** |
| * MoE Communication | 2966.249 | 63.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=124000·topk=8, H=3072, D+C=3,047,424,000+6,094,848,000B, intra on bw=450,000,000,000B/s  → 单次 **47.8427 ms** × 62 层 = **2966.249 ms** |
| * MoE Compute | 1100.400 | 23.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=992000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **17.7484 ms** × 62 层 = **1100.400 ms** |
| **总计** | **4672.676** | **100%** | |

> 通信合计:2966.25 ms(63.5%)  — 计算合计:1706.43 ms(36.5%)  — 通信/计算 = 1.74×

## ISL=4000, `rtx_pro_6000` (EMPIRICAL), BS=5, TTFT=4886.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 88.728 | 1.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 20000×8192×3072 (nvfp4)  → 单次 **0.6291 ms** × 62 层 = **39.007 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 20000×3072×6144 (nvfp4)  → 单次 **0.4719 ms** × 62 层 = **29.255 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00021): mem-op 1,024B  → 单次 **0.3301 ms** × 62 层 = **20.465 ms** |
| Logits + Other | 0.099 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 122,880,000B  → 单次 **0.0992 ms** × 1 层 = **0.099 ms** |
| * Elementwise / Norm | 48.077 | 1.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 491,520,000B  → 单次 **0.3877 ms** × 62 层 = **24.039 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 491,520,000B  → 单次 **0.3877 ms** × 62 层 = **24.039 ms** |
| * GEMM | 6.536 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 20000×256×3072 (float16)  → 单次 **0.1054 ms** × 62 层 = **6.536 ms** |
| * MoE Communication | 4483.986 | 93.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=20000·topk=8, H=3072, D+C=491,520,000+983,040,000B, intra on bw=48,000,000,000B/s  → 单次 **72.3224 ms** × 62 层 = **4483.986 ms** |
| * MoE Compute | 175.532 | 3.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=160000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **2.8312 ms** × 62 层 = **175.532 ms** |
| **总计** | **4802.958** | **100%** | |

> 通信合计:4483.99 ms(93.4%)  — 计算合计:318.97 ms(6.6%)  — 通信/计算 = 14.06×

## ISL=4000, `rtx4090_48gb` (EMPIRICAL), BS=2, TTFT=3469.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 95.060 | 2.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×8192×3072 (fp8)  → 单次 **0.7614 ms** × 62 层 = **47.210 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×3072×6144 (fp8)  → 单次 **0.5711 ms** × 62 层 = **35.407 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00034): mem-op 1,024B  → 单次 **0.2007 ms** × 62 层 = **12.443 ms** |
| Logits + Other | 0.064 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 49,152,000B  → 单次 **0.0640 ms** × 1 层 = **0.064 ms** |
| * Elementwise / Norm | 30.604 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2468 ms** × 62 层 = **15.302 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2468 ms** × 62 层 = **15.302 ms** |
| * GEMM | 4.215 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8000×256×3072 (float16)  → 单次 **0.0680 ms** × 62 层 = **4.215 ms** |
| * MoE Communication | 3075.513 | 90.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=8000·topk=8, H=3072, D+C=196,608,000+393,216,000B, intra on bw=28,000,000,000B/s  → 单次 **49.6050 ms** × 62 层 = **3075.513 ms** |
| * MoE Compute | 212.444 | 6.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **3.4265 ms** × 62 层 = **212.444 ms** |
| **总计** | **3417.900** | **100%** | |

> 通信合计:3075.51 ms(90.0%)  — 计算合计:342.39 ms(10.0%)  — 通信/计算 = 8.98×

## ISL=4000, `ppu_m890l` (EMPIRICAL), BS=33, TTFT=4946.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 763.358 | 18.0% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 132000×8192×3072 (nvfp4)  → 单次 **5.4208 ms** × 62 层 = **336.092 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 132000×3072×6144 (nvfp4)  → 单次 **4.0656 ms** × 62 层 = **252.069 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **2.8258 ms** × 62 层 = **175.197 ms** |
| Logits + Other | 0.301 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 811,008,000B  → 单次 **0.3012 ms** × 1 层 = **0.301 ms** |
| * Elementwise / Norm | 148.262 | 3.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,244,032,000B  → 单次 **1.1957 ms** × 62 层 = **74.131 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,244,032,000B  → 单次 **1.1957 ms** × 62 层 = **74.131 ms** |
| * GEMM | 42.011 | 1.0% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 132000×256×3072 (float16)  → 单次 **0.6776 ms** × 62 层 = **42.011 ms** |
| * MoE Communication | 1777.156 | 41.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=132000·topk=8, H=3072, D+C=3,244,032,000+6,488,064,000B, intra on bw=800,000,000,000B/s  → 单次 **28.6638 ms** × 62 层 = **1777.156 ms** |
| * MoE Compute | 1512.413 | 35.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=8448000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **24.3938 ms** × 62 层 = **1512.413 ms** |
| **总计** | **4243.502** | **100%** | |

> 通信合计:1777.16 ms(41.9%)  — 计算合计:2466.35 ms(58.1%)  — 通信/计算 = 0.72×

## ISL=4000, `ppu_m890p` (EMPIRICAL), BS=35, TTFT=4998.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 747.196 | 17.3% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 140000×8192×3072 (nvfp4)  → 单次 **5.3060 ms** × 62 层 = **328.975 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 140000×3072×6144 (nvfp4)  → 单次 **3.9795 ms** × 62 层 = **246.731 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **2.7660 ms** × 62 层 = **171.490 ms** |
| Logits + Other | 0.319 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 860,160,000B  → 单次 **0.3192 ms** × 1 层 = **0.319 ms** |
| * Elementwise / Norm | 157.225 | 3.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,440,640,000B  → 单次 **1.2679 ms** × 62 层 = **78.612 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,440,640,000B  → 单次 **1.2679 ms** × 62 层 = **78.612 ms** |
| * GEMM | 41.122 | 1.0% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 140000×256×3072 (float16)  → 单次 **0.6633 ms** × 62 层 = **41.122 ms** |
| * MoE Communication | 1884.712 | 43.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=140000·topk=8, H=3072, D+C=3,440,640,000+6,881,280,000B, intra on bw=800,000,000,000B/s  → 单次 **30.3986 ms** × 62 层 = **1884.712 ms** |
| * MoE Compute | 1480.387 | 34.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=8960000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **23.8772 ms** × 62 层 = **1480.387 ms** |
| **总计** | **4310.962** | **100%** | |

> 通信合计:1884.71 ms(43.7%)  — 计算合计:2426.25 ms(56.3%)  — 通信/计算 = 0.78×

## ISL=4000, `mi355x` (EMPIRICAL), BS=44, TTFT=4981.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 155.025 | 3.2% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 176000×8192×3072 (nvfp4)  → 单次 **1.1000 ms** × 62 层 = **68.202 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 176000×3072×6144 (nvfp4)  → 单次 **0.8250 ms** × 62 层 = **51.152 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **0.5753 ms** × 62 层 = **35.671 ms** |
| Logits + Other | 0.172 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,081,344,000B  → 单次 **0.1720 ms** × 1 层 = **0.172 ms** |
| * Elementwise / Norm | 84.176 | 1.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 4,325,376,000B  → 单次 **0.6788 ms** × 62 层 = **42.088 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 4,325,376,000B  → 单次 **0.6788 ms** × 62 层 = **42.088 ms** |
| * GEMM | 11.364 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 176000×256×3072 (float16)  → 单次 **0.1833 ms** × 62 层 = **11.364 ms** |
| * MoE Communication | 4278.998 | 88.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=176000·topk=8, H=3072, D+C=4,325,376,000+8,650,752,000B, intra on bw=5.375e+11B/s  → 单次 **69.0161 ms** × 62 层 = **4278.998 ms** |
| * MoE Compute | 306.910 | 6.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1408000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.9502 ms** × 62 层 = **306.910 ms** |
| **总计** | **4836.645** | **100%** | |

> 通信合计:4279.00 ms(88.5%)  — 计算合计:557.65 ms(11.5%)  — 通信/计算 = 7.67×

## ISL=4000, `ppu_m530` (EMPIRICAL), BS=19, TTFT=4880.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 685.685 | 16.1% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 76000×8192×3072 (nvfp4)  → 单次 **4.8692 ms** × 62 层 = **301.887 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 76000×3072×6144 (nvfp4)  → 单次 **3.6519 ms** × 62 层 = **226.416 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00014): mem-op 1,024B  → 单次 **2.5384 ms** × 62 层 = **157.382 ms** |
| Logits + Other | 0.246 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 466,944,000B  → 单次 **0.2462 ms** × 1 层 = **0.246 ms** |
| * Elementwise / Norm | 120.999 | 2.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,867,776,000B  → 单次 **0.9758 ms** × 62 层 = **60.500 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,867,776,000B  → 单次 **0.9758 ms** × 62 层 = **60.500 ms** |
| * GEMM | 37.659 | 0.9% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 76000×256×3072 (float16)  → 单次 **0.6074 ms** × 62 层 = **37.659 ms** |
| * MoE Communication | 2046.047 | 48.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=76000·topk=8, H=3072, D+C=1,867,776,000+3,735,552,000B, intra on bw=400,000,000,000B/s  → 单次 **33.0008 ms** × 62 层 = **2046.047 ms** |
| * MoE Compute | 1358.493 | 32.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4864000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **21.9112 ms** × 62 层 = **1358.493 ms** |
| **总计** | **4249.129** | **100%** | |

> 通信合计:2046.05 ms(48.2%)  — 计算合计:2203.08 ms(51.8%)  — 通信/计算 = 0.93×

## ISL=4000, `rtx_pro_5000` (EMPIRICAL), BS=4, TTFT=4146.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 129.225 | 3.2% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×8192×3072 (nvfp4)  → 单次 **0.9168 ms** × 62 层 = **56.841 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×3072×6144 (nvfp4)  → 单次 **0.6876 ms** × 62 层 = **42.631 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00025): mem-op 1,024B  → 单次 **0.4799 ms** × 62 层 = **29.754 ms** |
| Logits + Other | 0.094 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 98,304,000B  → 单次 **0.0944 ms** × 1 层 = **0.094 ms** |
| * Elementwise / Norm | 45.721 | 1.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3687 ms** × 62 层 = **22.860 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3687 ms** × 62 层 = **22.860 ms** |
| * GEMM | 7.118 | 0.2% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×256×3072 (float16)  → 单次 **0.1148 ms** × 62 层 = **7.118 ms** |
| * MoE Communication | 3587.685 | 89.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=3072, D+C=393,216,000+786,432,000B, intra on bw=48,000,000,000B/s  → 单次 **57.8659 ms** × 62 层 = **3587.685 ms** |
| * MoE Compute | 255.784 | 6.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.1255 ms** × 62 层 = **255.784 ms** |
| **总计** | **4025.627** | **100%** | |

> 通信合计:3587.68 ms(89.1%)  — 计算合计:437.94 ms(10.9%)  — 通信/计算 = 8.19×

## ISL=4000, `rtx5090` (EMPIRICAL), BS=5, TTFT=4946.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 105.754 | 2.2% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 20000×8192×3072 (nvfp4)  → 单次 **0.7499 ms** × 62 层 = **46.492 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 20000×3072×6144 (nvfp4)  → 单次 **0.5624 ms** × 62 层 = **34.869 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00019): mem-op 1,024B  → 单次 **0.3934 ms** × 62 层 = **24.393 ms** |
| Logits + Other | 0.088 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 122,880,000B  → 单次 **0.0883 ms** × 1 层 = **0.088 ms** |
| * Elementwise / Norm | 42.697 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 491,520,000B  → 单次 **0.3443 ms** × 62 层 = **21.349 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 491,520,000B  → 单次 **0.3443 ms** × 62 层 = **21.349 ms** |
| * GEMM | 5.818 | 0.1% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 20000×256×3072 (float16)  → 单次 **0.0938 ms** × 62 层 = **5.818 ms** |
| * MoE Communication | 4483.986 | 92.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=20000·topk=8, H=3072, D+C=491,520,000+983,040,000B, intra on bw=48,000,000,000B/s  → 单次 **72.3224 ms** × 62 层 = **4483.986 ms** |
| * MoE Compute | 209.215 | 4.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=160000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **3.3744 ms** × 62 层 = **209.215 ms** |
| **总计** | **4847.559** | **100%** | |

> 通信合计:4483.99 ms(92.5%)  — 计算合计:363.57 ms(7.5%)  — 通信/计算 = 12.33×

## ISL=32000, `gb300` (EMPIRICAL), BS=7, TTFT=4988.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 466.153 | 13.2% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **5.8744 ms** × 62 层 = **364.214 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 224000×8192×3072 (nvfp4)  → 单次 **0.9395 ms** × 62 层 = **58.250 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 224000×3072×6144 (nvfp4)  → 单次 **0.7046 ms** × 62 层 = **43.688 ms** |
| Logits + Other | 0.218 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,376,256,000B  → 单次 **0.2180 ms** × 1 层 = **0.218 ms** |
| * Elementwise / Norm | 107.032 | 3.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 5,505,024,000B  → 单次 **0.8632 ms** × 62 层 = **53.516 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 5,505,024,000B  → 单次 **0.8632 ms** × 62 层 = **53.516 ms** |
| * GEMM | 14.459 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 224000×256×3072 (float16)  → 单次 **0.2332 ms** × 62 层 = **14.459 ms** |
| * MoE Communication | 2679.433 | 75.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=224000·topk=8, H=3072, D+C=5,505,024,000+11,010,048,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **43.2167 ms** × 62 层 = **2679.433 ms** |
| * MoE Compute | 262.127 | 7.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=14336000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **4.2279 ms** × 62 层 = **262.127 ms** |
| **总计** | **3529.422** | **100%** | |

> 通信合计:2679.43 ms(75.9%)  — 计算合计:849.99 ms(24.1%)  — 通信/计算 = 3.15×

## ISL=32000, `b200_sxm` (EMPIRICAL), BS=6, TTFT=4657.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 492.504 | 15.1% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **5.5948 ms** × 62 层 = **346.878 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×8192×3072 (nvfp4)  → 单次 **1.3422 ms** × 62 层 = **83.215 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×3072×6144 (nvfp4)  → 单次 **1.0066 ms** × 62 层 = **62.411 ms** |
| Logits + Other | 0.187 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.1873 ms** × 1 层 = **0.187 ms** |
| * Elementwise / Norm | 91.795 | 2.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 4,718,592,000B  → 单次 **0.7403 ms** × 62 层 = **45.897 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 4,718,592,000B  → 单次 **0.7403 ms** × 62 层 = **45.897 ms** |
| * GEMM | 12.395 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 192000×256×3072 (float16)  → 单次 **0.1999 ms** × 62 层 = **12.395 ms** |
| * MoE Communication | 2297.011 | 70.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=192000·topk=8, H=3072, D+C=4,718,592,000+9,437,184,000B, intra on bw=900,000,000,000B/s  → 单次 **37.0486 ms** × 62 层 = **2297.011 ms** |
| * MoE Compute | 374.467 | 11.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1536000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **6.0398 ms** × 62 层 = **374.467 ms** |
| **总计** | **3268.360** | **100%** | |

> 通信合计:2297.01 ms(70.3%)  — 计算合计:971.35 ms(29.7%)  — 通信/计算 = 2.36×

## ISL=32000, `h20` (EMPIRICAL), BS=1, TTFT=7854.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1616.656 | 37.3% | `context_attention` (query_mem_op, memory, empirical ÷8.3e-05): mem-op 1,024B  → 单次 **14.1723 ms** × 62 层 = **878.686 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (fp8)  → 单次 **6.8016 ms** × 62 层 = **421.698 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (fp8)  → 单次 **5.1012 ms** × 62 层 = **316.273 ms** |
| Logits + Other | 0.063 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 196,608,000B  → 单次 **0.0629 ms** × 1 层 = **0.063 ms** |
| * Elementwise / Norm | 30.103 | 0.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2428 ms** × 62 层 = **15.051 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2428 ms** × 62 层 = **15.051 ms** |
| * GEMM | 26.356 | 0.6% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.4251 ms** × 62 层 = **26.356 ms** |
| * MoE Communication | 767.324 | 17.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=450,000,000,000B/s  → 单次 **12.3762 ms** × 62 层 = **767.324 ms** |
| * MoE Compute | 1897.639 | 43.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **30.6071 ms** × 62 层 = **1897.639 ms** |
| **总计** | **4338.141** | **100%** | |

> 通信合计:767.32 ms(17.7%)  — 计算合计:3570.82 ms(82.3%)  — 通信/计算 = 0.21×

## ISL=32000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=7854.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1616.656 | 37.3% | `context_attention` (query_mem_op, memory, empirical ÷8.3e-05): mem-op 1,024B  → 单次 **14.1723 ms** × 62 层 = **878.686 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (fp8)  → 单次 **6.8016 ms** × 62 层 = **421.698 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (fp8)  → 单次 **5.1012 ms** × 62 层 = **316.273 ms** |
| Logits + Other | 0.063 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 196,608,000B  → 单次 **0.0629 ms** × 1 层 = **0.063 ms** |
| * Elementwise / Norm | 30.103 | 0.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2428 ms** × 62 层 = **15.051 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2428 ms** × 62 层 = **15.051 ms** |
| * GEMM | 26.356 | 0.6% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.4251 ms** × 62 层 = **26.356 ms** |
| * MoE Communication | 767.324 | 17.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=450,000,000,000B/s  → 单次 **12.3762 ms** × 62 层 = **767.324 ms** |
| * MoE Compute | 1897.639 | 43.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **30.6071 ms** × 62 层 = **1897.639 ms** |
| **总计** | **4338.141** | **100%** | |

> 通信合计:767.32 ms(17.7%)  — 计算合计:3570.82 ms(82.3%)  — 通信/计算 = 0.21×

## ISL=32000, `h100_sxm` (EMPIRICAL), BS=2, TTFT=3721.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 483.957 | 18.1% | `context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **4.2434 ms** × 62 层 = **263.088 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×8192×3072 (fp8)  → 单次 **2.0357 ms** × 62 层 = **126.211 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×3072×6144 (fp8)  → 单次 **1.5267 ms** × 62 层 = **94.658 ms** |
| Logits + Other | 0.150 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1497 ms** × 1 层 = **0.150 ms** |
| * Elementwise / Norm | 73.146 | 2.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5899 ms** × 62 层 = **36.573 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5899 ms** × 62 层 = **36.573 ms** |
| * GEMM | 9.891 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×256×3072 (float16)  → 单次 **0.1595 ms** × 62 层 = **9.891 ms** |
| * MoE Communication | 1532.167 | 57.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=450,000,000,000B/s  → 单次 **24.7124 ms** × 62 层 = **1532.167 ms** |
| * MoE Compute | 567.949 | 21.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **9.1605 ms** × 62 层 = **567.949 ms** |
| **总计** | **2667.260** | **100%** | |

> 通信合计:1532.17 ms(57.4%)  — 计算合计:1135.09 ms(42.6%)  — 通信/计算 = 1.35×

## ISL=32000, `b300_sxm` (EMPIRICAL), BS=6, TTFT=4494.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 446.736 | 14.4% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **5.5948 ms** × 62 层 = **346.878 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×8192×3072 (nvfp4)  → 单次 **0.9204 ms** × 62 层 = **57.062 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×3072×6144 (nvfp4)  → 单次 **0.6903 ms** × 62 层 = **42.796 ms** |
| Logits + Other | 0.187 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.1873 ms** × 1 层 = **0.187 ms** |
| * Elementwise / Norm | 91.795 | 3.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 4,718,592,000B  → 单次 **0.7403 ms** × 62 层 = **45.897 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 4,718,592,000B  → 单次 **0.7403 ms** × 62 层 = **45.897 ms** |
| * GEMM | 12.395 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 192000×256×3072 (float16)  → 单次 **0.1999 ms** × 62 层 = **12.395 ms** |
| * MoE Communication | 2297.011 | 74.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=192000·topk=8, H=3072, D+C=4,718,592,000+9,437,184,000B, intra on bw=900,000,000,000B/s  → 单次 **37.0486 ms** × 62 层 = **2297.011 ms** |
| * MoE Compute | 256.778 | 8.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1536000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.1416 ms** × 62 层 = **256.778 ms** |
| **总计** | **3104.902** | **100%** | |

> 通信合计:2297.01 ms(74.0%)  — 计算合计:807.89 ms(26.0%)  — 通信/计算 = 2.84×

## ISL=32000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=4991.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 461.732 | 12.5% | `context_attention` (query_mem_op, memory, empirical ÷0.00021): mem-op 1,024B  → 单次 **5.2453 ms** × 62 层 = **325.208 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (nvfp4)  → 单次 **1.2583 ms** × 62 层 = **78.014 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (nvfp4)  → 单次 **0.9437 ms** × 62 层 = **58.511 ms** |
| Logits + Other | 0.157 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1566 ms** × 1 层 = **0.157 ms** |
| * Elementwise / Norm | 76.558 | 2.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.6174 ms** × 62 层 = **38.279 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.6174 ms** × 62 层 = **38.279 ms** |
| * GEMM | 10.393 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.1676 ms** × 62 层 = **10.393 ms** |
| * MoE Communication | 2788.696 | 75.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=1.500e+11B/s  → 单次 **44.9790 ms** × 62 层 = **2788.696 ms** |
| * MoE Compute | 351.063 | 9.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=3072, I=1536, E=256/EP=4  → 单次 **5.6623 ms** × 62 层 = **351.063 ms** |
| **总计** | **3688.599** | **100%** | |

> 通信合计:2788.70 ms(75.6%)  — 计算合计:899.90 ms(24.4%)  — 通信/计算 = 3.10×

## ISL=32000, `gb200` (EMPIRICAL), BS=6, TTFT=4432.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 443.269 | 13.9% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **5.0356 ms** × 62 层 = **312.205 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×8192×3072 (nvfp4)  → 单次 **1.2080 ms** × 62 层 = **74.893 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×3072×6144 (nvfp4)  → 单次 **0.9060 ms** × 62 层 = **56.170 ms** |
| Logits + Other | 0.187 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.1873 ms** × 1 层 = **0.187 ms** |
| * Elementwise / Norm | 91.795 | 2.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 4,718,592,000B  → 单次 **0.7403 ms** × 62 层 = **45.897 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 4,718,592,000B  → 单次 **0.7403 ms** × 62 层 = **45.897 ms** |
| * GEMM | 12.395 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 192000×256×3072 (float16)  → 单次 **0.1999 ms** × 62 层 = **12.395 ms** |
| * MoE Communication | 2297.011 | 72.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=192000·topk=8, H=3072, D+C=4,718,592,000+9,437,184,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **37.0486 ms** × 62 层 = **2297.011 ms** |
| * MoE Compute | 337.021 | 10.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=12288000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **5.4358 ms** × 62 层 = **337.021 ms** |
| **总计** | **3181.678** | **100%** | |

> 通信合计:2297.01 ms(72.2%)  — 计算合计:884.67 ms(27.8%)  — 通信/计算 = 2.60×

## ISL=32000, `h200_sxm` (EMPIRICAL), BS=2, TTFT=3697.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 483.957 | 18.3% | `context_attention` (query_mem_op, memory, empirical ÷7.1e-05): mem-op 1,024B  → 单次 **4.2434 ms** × 62 层 = **263.088 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×8192×3072 (fp8)  → 单次 **2.0357 ms** × 62 层 = **126.211 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×3072×6144 (fp8)  → 单次 **1.5267 ms** × 62 层 = **94.658 ms** |
| Logits + Other | 0.105 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1054 ms** × 1 层 = **0.105 ms** |
| * Elementwise / Norm | 51.162 | 1.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.4126 ms** × 62 层 = **25.581 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.4126 ms** × 62 层 = **25.581 ms** |
| * GEMM | 7.888 | 0.3% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×256×3072 (float16)  → 单次 **0.1272 ms** × 62 层 = **7.888 ms** |
| * MoE Communication | 1532.167 | 58.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=450,000,000,000B/s  → 单次 **24.7124 ms** × 62 层 = **1532.167 ms** |
| * MoE Compute | 567.949 | 21.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **9.1605 ms** × 62 层 = **567.949 ms** |
| **总计** | **2643.229** | **100%** | |

> 通信合计:1532.17 ms(58.0%)  — 计算合计:1111.06 ms(42.0%)  — 通信/计算 = 1.38×

## ISL=32000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=2818.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 241.931 | 10.6% | `context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **2.1218 ms** × 62 层 = **131.552 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (fp8)  → 单次 **1.0173 ms** × 62 层 = **63.074 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (fp8)  → 单次 **0.7630 ms** × 62 层 = **47.305 ms** |
| Logits + Other | 0.076 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 196,608,000B  → 单次 **0.0764 ms** × 1 层 = **0.076 ms** |
| * Elementwise / Norm | 36.759 | 1.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2964 ms** × 62 层 = **18.380 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2964 ms** × 62 层 = **18.380 ms** |
| * GEMM | 4.964 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.0801 ms** × 62 层 = **4.964 ms** |
| * MoE Communication | 1723.378 | 75.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=200,000,000,000B/s  → 单次 **27.7964 ms** × 62 层 = **1723.378 ms** |
| * MoE Compute | 283.831 | 12.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.5779 ms** × 62 层 = **283.831 ms** |
| **总计** | **2290.939** | **100%** | |

> 通信合计:1723.38 ms(75.2%)  — 计算合计:567.56 ms(24.8%)  — 通信/计算 = 3.04×

## ISL=32000, `mi355x` (EMPIRICAL), BS=4, TTFT=4528.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 293.625 | 7.9% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **3.3358 ms** × 62 层 = **206.822 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×8192×3072 (nvfp4)  → 单次 **0.8000 ms** × 62 层 = **49.602 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×3072×6144 (nvfp4)  → 单次 **0.6000 ms** × 62 层 = **37.201 ms** |
| Logits + Other | 0.126 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 1 层 = **0.126 ms** |
| * Elementwise / Norm | 61.320 | 1.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms** |
| * GEMM | 8.269 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 128000×256×3072 (float16)  → 单次 **0.1334 ms** × 62 层 = **8.269 ms** |
| * MoE Communication | 3112.675 | 84.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=128000·topk=8, H=3072, D+C=3,145,728,000+6,291,456,000B, intra on bw=5.375e+11B/s  → 单次 **50.2044 ms** × 62 层 = **3112.675 ms** |
| * MoE Compute | 223.207 | 6.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1024000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **3.6001 ms** × 62 层 = **223.207 ms** |
| **总计** | **3699.222** | **100%** | |

> 通信合计:3112.67 ms(84.1%)  — 计算合计:586.55 ms(15.9%)  — 通信/计算 = 5.31×

## ISL=32000, `l20` (EMPIRICAL), BS=1, TTFT=18285.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1001.166 | 6.2% | `context_attention` (query_mem_op, memory, empirical ÷0.00039): mem-op 1,024B  → 单次 **8.7771 ms** × 62 层 = **544.180 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (fp8)  → 单次 **4.2119 ms** × 62 层 = **261.135 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (fp8)  → 单次 **3.1589 ms** × 62 层 = **195.851 ms** |
| Logits + Other | 0.287 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2874 ms** × 1 层 = **0.287 ms** |
| * Elementwise / Norm | 141.456 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **1.1408 ms** × 62 层 = **70.728 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **1.1408 ms** × 62 层 = **70.728 ms** |
| * GEMM | 19.246 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.3104 ms** × 62 层 = **19.246 ms** |
| * MoE Communication | 13769.666 | 85.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=25,000,000,000B/s  → 单次 **222.0914 ms** × 62 层 = **13769.666 ms** |
| * MoE Compute | 1175.107 | 7.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **18.9533 ms** × 62 层 = **1175.107 ms** |
| **总计** | **16106.930** | **100%** | |

> 通信合计:13769.67 ms(85.5%)  — 计算合计:2337.26 ms(14.5%)  — 通信/计算 = 5.89×

## ISL=32000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=15582.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 724.032 | 5.2% | `context_attention` (query_mem_op, memory, empirical ÷0.00034): mem-op 1,024B  → 单次 **6.3478 ms** × 62 层 = **393.564 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (fp8)  → 单次 **3.0458 ms** × 62 层 = **188.839 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (fp8)  → 单次 **2.2843 ms** × 62 层 = **141.629 ms** |
| Logits + Other | 0.247 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2468 ms** × 1 层 = **0.247 ms** |
| * Elementwise / Norm | 121.302 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.9782 ms** × 62 层 = **60.651 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.9782 ms** × 62 层 = **60.651 ms** |
| * GEMM | 16.497 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.2661 ms** × 62 层 = **16.497 ms** |
| * MoE Communication | 12294.610 | 87.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=28,000,000,000B/s  → 单次 **198.3002 ms** × 62 层 = **12294.610 ms** |
| * MoE Compute | 849.775 | 6.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **13.7060 ms** × 62 层 = **849.775 ms** |
| **总计** | **14006.462** | **100%** | |

> 通信合计:12294.61 ms(87.8%)  — 计算合计:1711.85 ms(12.2%)  — 通信/计算 = 7.18×

## ISL=32000, `mi308x` (EMPIRICAL), BS=1, TTFT=6104.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1178.686 | 33.3% | `context_attention` (query_mem_op, memory, empirical ÷6.4e-05): mem-op 1,024B  → 单次 **10.3332 ms** × 62 层 = **640.658 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (fp8)  → 单次 **4.9588 ms** × 62 层 = **307.445 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (fp8)  → 单次 **3.7191 ms** × 62 层 = **230.583 ms** |
| Logits + Other | 0.049 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 196,608,000B  → 单次 **0.0494 ms** × 1 层 = **0.049 ms** |
| * Elementwise / Norm | 23.371 | 0.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.1885 ms** × 62 层 = **11.686 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.1885 ms** × 62 层 = **11.686 ms** |
| * GEMM | 19.215 | 0.5% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.3099 ms** × 62 层 = **19.215 ms** |
| * MoE Communication | 935.365 | 26.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=4.480e+11B/s  → 单次 **15.0865 ms** × 62 层 = **935.365 ms** |
| * MoE Compute | 1383.500 | 39.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **22.3145 ms** × 62 层 = **1383.500 ms** |
| **总计** | **3540.188** | **100%** | |

> 通信合计:935.36 ms(26.4%)  — 计算合计:2604.82 ms(73.6%)  — 通信/计算 = 0.36×

## ISL=32000, `rtx5090` (EMPIRICAL), BS=1, TTFT=9269.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 440.646 | 5.5% | `context_attention` (query_mem_op, memory, empirical ÷0.00019): mem-op 1,024B  → 单次 **5.0075 ms** × 62 层 = **310.467 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (nvfp4)  → 单次 **1.1998 ms** × 62 层 = **74.388 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (nvfp4)  → 单次 **0.8999 ms** × 62 层 = **55.791 ms** |
| Logits + Other | 0.140 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1395 ms** × 1 层 = **0.140 ms** |
| * Elementwise / Norm | 68.093 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.5491 ms** × 62 层 = **34.046 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.5491 ms** × 62 层 = **34.046 ms** |
| * GEMM | 9.310 | 0.1% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.1502 ms** × 62 层 = **9.310 ms** |
| * MoE Communication | 7172.889 | 89.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=48,000,000,000B/s  → 单次 **115.6918 ms** × 62 层 = **7172.889 ms** |
| * MoE Compute | 334.744 | 4.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **5.3991 ms** × 62 层 = **334.744 ms** |
| **总计** | **8025.821** | **100%** | |

> 通信合计:7172.89 ms(89.4%)  — 计算合计:852.93 ms(10.6%)  — 通信/计算 = 8.41×

## ISL=32000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=10359.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 672.766 | 7.9% | `context_attention` (query_mem_op, memory, empirical ÷0.00025): mem-op 1,024B  → 单次 **7.6423 ms** × 62 层 = **473.823 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (nvfp4)  → 单次 **1.8336 ms** × 62 层 = **113.682 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (nvfp4)  → 单次 **1.3752 ms** × 62 层 = **85.261 ms** |
| Logits + Other | 0.186 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.1859 ms** × 1 层 = **0.186 ms** |
| * Elementwise / Norm | 91.069 | 1.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.7344 ms** × 62 层 = **45.535 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.7344 ms** × 62 层 = **45.535 ms** |
| * GEMM | 14.236 | 0.2% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.2296 ms** × 62 层 = **14.236 ms** |
| * MoE Communication | 7172.889 | 84.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=48,000,000,000B/s  → 单次 **115.6918 ms** × 62 层 = **7172.889 ms** |
| * MoE Compute | 511.568 | 6.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **8.2511 ms** × 62 层 = **511.568 ms** |
| **总计** | **8462.714** | **100%** | |

> 通信合计:7172.89 ms(84.8%)  — 计算合计:1289.82 ms(15.2%)  — 通信/计算 = 5.56×

## ISL=32000, `ppu_m890l` (EMPIRICAL), BS=1, TTFT=2688.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 482.220 | 36.3% | `context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **5.4780 ms** × 62 层 = **339.636 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (nvfp4)  → 单次 **1.3141 ms** × 62 层 = **81.477 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (nvfp4)  → 单次 **0.9856 ms** × 62 层 = **61.108 ms** |
| Logits + Other | 0.075 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 196,608,000B  → 单次 **0.0753 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 36.224 | 2.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2921 ms** × 62 层 = **18.112 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2921 ms** × 62 层 = **18.112 ms** |
| * GEMM | 10.185 | 0.8% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.1643 ms** × 62 层 = **10.185 ms** |
| * MoE Communication | 432.705 | 32.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=800,000,000,000B/s  → 单次 **6.9791 ms** × 62 层 = **432.705 ms** |
| * MoE Compute | 366.646 | 27.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **5.9136 ms** × 62 层 = **366.646 ms** |
| **总计** | **1328.054** | **100%** | |

> 通信合计:432.70 ms(32.6%)  — 计算合计:895.35 ms(67.4%)  — 通信/计算 = 0.48×

## ISL=32000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=8952.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 369.416 | 4.7% | `context_attention` (query_mem_op, memory, empirical ÷0.00021): mem-op 1,024B  → 单次 **4.1967 ms** × 62 层 = **260.196 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (nvfp4)  → 单次 **1.0066 ms** × 62 层 = **62.411 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (nvfp4)  → 单次 **0.7550 ms** × 62 层 = **46.808 ms** |
| Logits + Other | 0.157 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1569 ms** × 1 层 = **0.157 ms** |
| * Elementwise / Norm | 76.701 | 1.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.6186 ms** × 62 层 = **38.350 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.6186 ms** × 62 层 = **38.350 ms** |
| * GEMM | 10.413 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.1679 ms** × 62 层 = **10.413 ms** |
| * MoE Communication | 7172.889 | 90.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=48,000,000,000B/s  → 单次 **115.6918 ms** × 62 层 = **7172.889 ms** |
| * MoE Compute | 280.851 | 3.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.5298 ms** × 62 层 = **280.851 ms** |
| **总计** | **7910.426** | **100%** | |

> 通信合计:7172.89 ms(90.7%)  — 计算合计:737.54 ms(9.3%)  — 通信/计算 = 9.73×

## ISL=32000, `ppu_m890p` (EMPIRICAL), BS=1, TTFT=2517.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 445.048 | 35.3% | `context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **5.0558 ms** × 62 层 = **313.458 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (nvfp4)  → 单次 **1.2128 ms** × 62 层 = **75.194 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (nvfp4)  → 单次 **0.9096 ms** × 62 层 = **56.396 ms** |
| Logits + Other | 0.075 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 196,608,000B  → 单次 **0.0753 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 36.224 | 2.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2921 ms** × 62 层 = **18.112 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2921 ms** × 62 层 = **18.112 ms** |
| * GEMM | 9.399 | 0.7% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.1516 ms** × 62 层 = **9.399 ms** |
| * MoE Communication | 432.705 | 34.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=800,000,000,000B/s  → 单次 **6.9791 ms** × 62 层 = **432.705 ms** |
| * MoE Compute | 338.374 | 26.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **5.4576 ms** × 62 层 = **338.374 ms** |
| **总计** | **1261.826** | **100%** | |

> 通信合计:432.70 ms(34.3%)  — 计算合计:829.12 ms(65.7%)  — 通信/计算 = 0.52×

## ISL=32000, `ppu_m530` (EMPIRICAL), BS=1, TTFT=4375.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 752.219 | 33.4% | `context_attention` (query_mem_op, memory, empirical ÷0.00014): mem-op 1,024B  → 单次 **8.5448 ms** × 62 层 = **529.776 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (nvfp4)  → 单次 **2.0502 ms** × 62 层 = **127.110 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (nvfp4)  → 单次 **1.5376 ms** × 62 层 = **95.333 ms** |
| Logits + Other | 0.105 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1054 ms** × 1 层 = **0.105 ms** |
| * Elementwise / Norm | 51.162 | 2.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.4126 ms** × 62 层 = **25.581 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.4126 ms** × 62 层 = **25.581 ms** |
| * GEMM | 15.857 | 0.7% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.2558 ms** × 62 层 = **15.857 ms** |
| * MoE Communication | 862.929 | 38.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=400,000,000,000B/s  → 单次 **13.9182 ms** × 62 层 = **862.929 ms** |
| * MoE Compute | 571.997 | 25.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **9.2258 ms** × 62 层 = **571.997 ms** |
| **总计** | **2254.270** | **100%** | |

> 通信合计:862.93 ms(38.3%)  — 计算合计:1391.34 ms(61.7%)  — 通信/计算 = 0.62×

## ISL=32000, `rtx4090` (EMPIRICAL), BS=1, TTFT=15582.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 724.032 | 5.2% | `context_attention` (query_mem_op, memory, empirical ÷0.00034): mem-op 1,024B  → 单次 **6.3478 ms** × 62 层 = **393.564 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×8192×3072 (fp8)  → 单次 **3.0458 ms** × 62 层 = **188.839 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×3072×6144 (fp8)  → 单次 **2.2843 ms** × 62 层 = **141.629 ms** |
| Logits + Other | 0.247 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2468 ms** × 1 层 = **0.247 ms** |
| * Elementwise / Norm | 121.302 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.9782 ms** × 62 层 = **60.651 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.9782 ms** × 62 层 = **60.651 ms** |
| * GEMM | 16.497 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×256×3072 (float16)  → 单次 **0.2661 ms** × 62 层 = **16.497 ms** |
| * MoE Communication | 12294.610 | 87.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=3072, D+C=786,432,000+1,572,864,000B, intra on bw=28,000,000,000B/s  → 单次 **198.3002 ms** × 62 层 = **12294.610 ms** |
| * MoE Compute | 849.775 | 6.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **13.7060 ms** × 62 层 = **849.775 ms** |
| **总计** | **14006.462** | **100%** | |

> 通信合计:12294.61 ms(87.8%)  — 计算合计:1711.85 ms(12.2%)  — 通信/计算 = 7.18×

## ISL=64000, `h20` (EMPIRICAL), BS=1, TTFT=24489.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4990.237 | 47.8% | `context_attention` (query_mem_op, memory, empirical ÷8.3e-05): mem-op 1,024B  → 单次 **56.6822 ms** × 62 层 = **3514.296 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×8192×3072 (fp8)  → 单次 **13.6031 ms** × 62 层 = **843.395 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×3072×6144 (fp8)  → 单次 **10.2024 ms** × 62 层 = **632.546 ms** |
| Logits + Other | 0.123 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1229 ms** × 1 层 = **0.123 ms** |
| * Elementwise / Norm | 59.834 | 0.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.4825 ms** × 62 层 = **29.917 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.4825 ms** × 62 层 = **29.917 ms** |
| * GEMM | 52.712 | 0.5% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×256×3072 (float16)  → 单次 **0.8502 ms** × 62 层 = **52.712 ms** |
| * MoE Communication | 1532.167 | 14.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=450,000,000,000B/s  → 单次 **24.7124 ms** × 62 层 = **1532.167 ms** |
| * MoE Compute | 3795.278 | 36.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **61.2142 ms** × 62 层 = **3795.278 ms** |
| **总计** | **10430.352** | **100%** | |

> 通信合计:1532.17 ms(14.7%)  — 计算合计:8898.18 ms(85.3%)  — 通信/计算 = 0.17×

## ISL=64000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=24489.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4990.237 | 47.8% | `context_attention` (query_mem_op, memory, empirical ÷8.3e-05): mem-op 1,024B  → 单次 **56.6822 ms** × 62 层 = **3514.296 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×8192×3072 (fp8)  → 单次 **13.6031 ms** × 62 层 = **843.395 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×3072×6144 (fp8)  → 单次 **10.2024 ms** × 62 层 = **632.546 ms** |
| Logits + Other | 0.123 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1229 ms** × 1 层 = **0.123 ms** |
| * Elementwise / Norm | 59.834 | 0.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.4825 ms** × 62 层 = **29.917 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.4825 ms** × 62 层 = **29.917 ms** |
| * GEMM | 52.712 | 0.5% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×256×3072 (float16)  → 单次 **0.8502 ms** × 62 层 = **52.712 ms** |
| * MoE Communication | 1532.167 | 14.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=450,000,000,000B/s  → 单次 **24.7124 ms** × 62 层 = **1532.167 ms** |
| * MoE Compute | 3795.278 | 36.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **61.2142 ms** × 62 层 = **3795.278 ms** |
| **总计** | **10430.352** | **100%** | |

> 通信合计:1532.17 ms(14.7%)  — 计算合计:8898.18 ms(85.3%)  — 通信/计算 = 0.17×

## ISL=64000, `b300_sxm` (EMPIRICAL), BS=2, TTFT=4153.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 529.026 | 23.0% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **7.4589 ms** × 62 层 = **462.454 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×8192×3072 (nvfp4)  → 单次 **0.6136 ms** × 62 层 = **38.041 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×3072×6144 (nvfp4)  → 单次 **0.4602 ms** × 62 层 = **28.531 ms** |
| Logits + Other | 0.126 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 1 层 = **0.126 ms** |
| * Elementwise / Norm | 61.320 | 2.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms** |
| * GEMM | 8.269 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 128000×256×3072 (float16)  → 单次 **0.1334 ms** × 62 层 = **8.269 ms** |
| * MoE Communication | 1532.167 | 66.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=128000·topk=8, H=3072, D+C=3,145,728,000+6,291,456,000B, intra on bw=900,000,000,000B/s  → 单次 **24.7124 ms** × 62 层 = **1532.167 ms** |
| * MoE Compute | 171.185 | 7.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1024000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **2.7611 ms** × 62 层 = **171.185 ms** |
| **总计** | **2302.094** | **100%** | |

> 通信合计:1532.17 ms(66.6%)  — 计算合计:769.93 ms(33.4%)  — 通信/计算 = 1.99×

## ISL=64000, `b200_sxm` (EMPIRICAL), BS=2, TTFT=4262.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 559.539 | 23.2% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **7.4589 ms** × 62 层 = **462.454 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×8192×3072 (nvfp4)  → 单次 **0.8948 ms** × 62 层 = **55.477 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×3072×6144 (nvfp4)  → 单次 **0.6711 ms** × 62 层 = **41.607 ms** |
| Logits + Other | 0.126 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 1 层 = **0.126 ms** |
| * Elementwise / Norm | 61.320 | 2.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms** |
| * GEMM | 8.269 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 128000×256×3072 (float16)  → 单次 **0.1334 ms** × 62 层 = **8.269 ms** |
| * MoE Communication | 1532.167 | 63.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=128000·topk=8, H=3072, D+C=3,145,728,000+6,291,456,000B, intra on bw=900,000,000,000B/s  → 单次 **24.7124 ms** × 62 层 = **1532.167 ms** |
| * MoE Compute | 249.645 | 10.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1024000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **4.0265 ms** × 62 层 = **249.645 ms** |
| **总计** | **2411.066** | **100%** | |

> 通信合计:1532.17 ms(63.5%)  — 计算合计:878.90 ms(36.5%)  — 通信/计算 = 1.74×

## ISL=64000, `ppu_m890l` (EMPIRICAL), BS=1, TTFT=8766.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1643.265 | 49.3% | `context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **21.9048 ms** × 62 层 = **1358.096 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×8192×3072 (nvfp4)  → 单次 **2.6283 ms** × 62 层 = **162.954 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×3072×6144 (nvfp4)  → 单次 **1.9712 ms** × 62 层 = **122.215 ms** |
| Logits + Other | 0.148 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1476 ms** × 1 层 = **0.148 ms** |
| * Elementwise / Norm | 72.076 | 2.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5813 ms** × 62 层 = **36.038 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5813 ms** × 62 层 = **36.038 ms** |
| * GEMM | 20.369 | 0.6% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×256×3072 (float16)  → 单次 **0.3285 ms** × 62 层 = **20.369 ms** |
| * MoE Communication | 862.929 | 25.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=800,000,000,000B/s  → 单次 **13.9182 ms** × 62 层 = **862.929 ms** |
| * MoE Compute | 733.291 | 22.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **11.8273 ms** × 62 层 = **733.291 ms** |
| **总计** | **3332.078** | **100%** | |

> 通信合计:862.93 ms(25.9%)  — 计算合计:2469.15 ms(74.1%)  — 通信/计算 = 0.35×

## ISL=64000, `gb300` (EMPIRICAL), BS=2, TTFT=3892.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 474.474 | 21.3% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **6.7133 ms** × 62 层 = **416.224 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×8192×3072 (nvfp4)  → 单次 **0.5369 ms** × 62 层 = **33.286 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×3072×6144 (nvfp4)  → 单次 **0.4027 ms** × 62 层 = **24.964 ms** |
| Logits + Other | 0.126 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 1 层 = **0.126 ms** |
| * Elementwise / Norm | 61.320 | 2.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms** |
| * GEMM | 8.269 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 128000×256×3072 (float16)  → 单次 **0.1334 ms** × 62 层 = **8.269 ms** |
| * MoE Communication | 1532.167 | 68.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=128000·topk=8, H=3072, D+C=3,145,728,000+6,291,456,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **24.7124 ms** × 62 层 = **1532.167 ms** |
| * MoE Compute | 149.787 | 6.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=8192000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **2.4159 ms** × 62 层 = **149.787 ms** |
| **总计** | **2226.144** | **100%** | |

> 通信合计:1532.17 ms(68.8%)  — 计算合计:693.98 ms(31.2%)  — 通信/计算 = 2.21×

## ISL=64000, `gb200` (EMPIRICAL), BS=2, TTFT=3996.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 503.600 | 21.6% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **6.7133 ms** × 62 层 = **416.224 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×8192×3072 (nvfp4)  → 单次 **0.8053 ms** × 62 层 = **49.929 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×3072×6144 (nvfp4)  → 单次 **0.6040 ms** × 62 层 = **37.447 ms** |
| Logits + Other | 0.126 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 1 层 = **0.126 ms** |
| * Elementwise / Norm | 61.320 | 2.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **0.4945 ms** × 62 层 = **30.660 ms** |
| * GEMM | 8.269 | 0.4% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 128000×256×3072 (float16)  → 单次 **0.1334 ms** × 62 层 = **8.269 ms** |
| * MoE Communication | 1532.167 | 65.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=128000·topk=8, H=3072, D+C=3,145,728,000+6,291,456,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **24.7124 ms** × 62 层 = **1532.167 ms** |
| * MoE Compute | 224.680 | 9.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=8192000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **3.6239 ms** × 62 层 = **224.680 ms** |
| **总计** | **2330.162** | **100%** | |

> 通信合计:1532.17 ms(65.8%)  — 计算合计:798.00 ms(34.2%)  — 通信/计算 = 1.92×

## ISL=64000, `mi308x` (EMPIRICAL), BS=1, TTFT=18608.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3638.243 | 43.5% | `context_attention` (query_mem_op, memory, empirical ÷6.4e-05): mem-op 1,024B  → 单次 **41.3256 ms** × 62 层 = **2562.187 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×8192×3072 (fp8)  → 单次 **9.9176 ms** × 62 层 = **614.889 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×3072×6144 (fp8)  → 单次 **7.4382 ms** × 62 层 = **461.167 ms** |
| Logits + Other | 0.096 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 393,216,000B  → 单次 **0.0957 ms** × 1 层 = **0.096 ms** |
| * Elementwise / Norm | 46.371 | 0.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.3740 ms** × 62 层 = **23.185 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.3740 ms** × 62 层 = **23.185 ms** |
| * GEMM | 38.431 | 0.5% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×256×3072 (float16)  → 单次 **0.6198 ms** × 62 层 = **38.431 ms** |
| * MoE Communication | 1868.250 | 22.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=4.480e+11B/s  → 单次 **30.1331 ms** × 62 层 = **1868.250 ms** |
| * MoE Compute | 2767.001 | 33.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **44.6290 ms** × 62 层 = **2767.001 ms** |
| **总计** | **8358.391** | **100%** | |

> 通信合计:1868.25 ms(22.4%)  — 计算合计:6490.14 ms(77.6%)  — 通信/计算 = 0.29×

## ISL=64000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=6946.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 746.519 | 15.4% | `context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **8.4800 ms** × 62 层 = **525.762 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×8192×3072 (fp8)  → 单次 **2.0346 ms** × 62 层 = **126.147 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×3072×6144 (fp8)  → 单次 **1.5260 ms** × 62 层 = **94.610 ms** |
| Logits + Other | 0.150 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1497 ms** × 1 层 = **0.150 ms** |
| * Elementwise / Norm | 73.146 | 1.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5899 ms** × 62 层 = **36.573 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5899 ms** × 62 层 = **36.573 ms** |
| * GEMM | 9.891 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×256×3072 (float16)  → 单次 **0.1595 ms** × 62 层 = **9.891 ms** |
| * MoE Communication | 3444.277 | 71.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=200,000,000,000B/s  → 单次 **55.5528 ms** × 62 层 = **3444.277 ms** |
| * MoE Compute | 567.662 | 11.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **9.1558 ms** × 62 层 = **567.662 ms** |
| **总计** | **4841.644** | **100%** | |

> 通信合计:3444.28 ms(71.1%)  — 计算合计:1397.37 ms(28.9%)  — 通信/计算 = 2.46×

## ISL=64000, `rtx5090` (EMPIRICAL), BS=1, TTFT=21636.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1501.780 | 9.0% | `context_attention` (query_mem_op, memory, empirical ÷0.00019): mem-op 1,024B  → 单次 **20.0229 ms** × 62 层 = **1241.423 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×8192×3072 (nvfp4)  → 单次 **2.3996 ms** × 62 层 = **148.775 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×3072×6144 (nvfp4)  → 单次 **1.7997 ms** × 62 层 = **111.581 ms** |
| Logits + Other | 0.276 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.2761 ms** × 1 层 = **0.276 ms** |
| * Elementwise / Norm | 135.813 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.0953 ms** × 62 层 = **67.907 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.0953 ms** × 62 层 = **67.907 ms** |
| * GEMM | 18.619 | 0.1% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×256×3072 (float16)  → 单次 **0.3003 ms** × 62 层 = **18.619 ms** |
| * MoE Communication | 14343.299 | 86.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=48,000,000,000B/s  → 单次 **231.3435 ms** × 62 层 = **14343.299 ms** |
| * MoE Compute | 669.489 | 4.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **10.7982 ms** × 62 层 = **669.489 ms** |
| **总计** | **16669.276** | **100%** | |

> 通信合计:14343.30 ms(86.0%)  — 计算合计:2325.98 ms(14.0%)  — 通信/计算 = 6.17×

## ISL=64000, `ppu_m530` (EMPIRICAL), BS=1, TTFT=14041.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2563.544 | 46.1% | `context_attention` (query_mem_op, memory, empirical ÷0.00014): mem-op 1,024B  → 单次 **34.1719 ms** × 62 层 = **2118.657 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×8192×3072 (nvfp4)  → 单次 **4.1003 ms** × 62 层 = **254.221 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×3072×6144 (nvfp4)  → 单次 **3.0753 ms** × 62 层 = **190.666 ms** |
| Logits + Other | 0.208 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.2078 ms** × 1 层 = **0.208 ms** |
| * Elementwise / Norm | 101.953 | 1.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.8222 ms** × 62 层 = **50.976 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.8222 ms** × 62 层 = **50.976 ms** |
| * GEMM | 31.713 | 0.6% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×256×3072 (float16)  → 单次 **0.5115 ms** × 62 层 = **31.713 ms** |
| * MoE Communication | 1723.378 | 31.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=400,000,000,000B/s  → 单次 **27.7964 ms** × 62 层 = **1723.378 ms** |
| * MoE Compute | 1143.994 | 20.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **18.4515 ms** × 62 层 = **1143.994 ms** |
| **总计** | **5564.790** | **100%** | |

> 通信合计:1723.38 ms(31.0%)  — 计算合计:3841.41 ms(69.0%)  — 通信/计算 = 0.45×

## ISL=64000, `l20` (EMPIRICAL), BS=1, TTFT=42005.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3090.246 | 9.3% | `context_attention` (query_mem_op, memory, empirical ÷0.00039): mem-op 1,024B  → 单次 **35.1012 ms** × 62 层 = **2176.274 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×8192×3072 (fp8)  → 单次 **8.4237 ms** × 62 层 = **522.270 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×3072×6144 (fp8)  → 单次 **6.3178 ms** × 62 层 = **391.702 ms** |
| Logits + Other | 0.572 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.5719 ms** × 1 层 = **0.572 ms** |
| * Elementwise / Norm | 282.541 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **2.2786 ms** × 62 层 = **141.270 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **2.2786 ms** × 62 层 = **141.270 ms** |
| * GEMM | 38.351 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×256×3072 (float16)  → 单次 **0.6186 ms** × 62 层 = **38.351 ms** |
| * MoE Communication | 27536.852 | 82.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=25,000,000,000B/s  → 单次 **444.1428 ms** × 62 层 = **27536.852 ms** |
| * MoE Compute | 2350.214 | 7.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **37.9067 ms** × 62 层 = **2350.214 ms** |
| **总计** | **33298.776** | **100%** | |

> 通信合计:27536.85 ms(82.7%)  — 计算合计:5761.92 ms(17.3%)  — 通信/计算 = 4.78×

## ISL=64000, `mi355x` (EMPIRICAL), BS=1, TTFT=2783.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 250.224 | 12.8% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **3.3358 ms** × 62 层 = **206.822 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×8192×3072 (nvfp4)  → 单次 **0.4000 ms** × 62 层 = **24.801 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×3072×6144 (nvfp4)  → 单次 **0.3000 ms** × 62 层 = **18.601 ms** |
| Logits + Other | 0.064 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 1 层 = **0.064 ms** |
| * Elementwise / Norm | 30.846 | 1.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 62 层 = **15.423 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.2488 ms** × 62 层 = **15.423 ms** |
| * GEMM | 4.142 | 0.2% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×256×3072 (float16)  → 单次 **0.0668 ms** × 62 层 = **4.142 ms** |
| * MoE Communication | 1557.577 | 79.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=5.375e+11B/s  → 单次 **25.1222 ms** × 62 层 = **1557.577 ms** |
| * MoE Compute | 111.604 | 5.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **1.8001 ms** × 62 层 = **111.604 ms** |
| **总计** | **1954.457** | **100%** | |

> 通信合计:1557.58 ms(79.7%)  — 计算合计:396.88 ms(20.3%)  — 通信/计算 = 3.92×

## ISL=64000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=5036.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 746.896 | 25.5% | `context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **8.4843 ms** × 62 层 = **526.027 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×8192×3072 (fp8)  → 单次 **2.0357 ms** × 62 层 = **126.211 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×3072×6144 (fp8)  → 单次 **1.5267 ms** × 62 层 = **94.658 ms** |
| Logits + Other | 0.150 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1497 ms** × 1 层 = **0.150 ms** |
| * Elementwise / Norm | 73.146 | 2.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5899 ms** × 62 层 = **36.573 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5899 ms** × 62 层 = **36.573 ms** |
| * GEMM | 9.891 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×256×3072 (float16)  → 单次 **0.1595 ms** × 62 层 = **9.891 ms** |
| * MoE Communication | 1532.167 | 52.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=450,000,000,000B/s  → 单次 **24.7124 ms** × 62 层 = **1532.167 ms** |
| * MoE Compute | 567.949 | 19.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **9.1605 ms** × 62 层 = **567.949 ms** |
| **总计** | **2930.199** | **100%** | |

> 通信合计:1532.17 ms(52.3%)  — 计算合计:1398.03 ms(47.7%)  — 通信/计算 = 1.10×

## ISL=64000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=13227.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1573.433 | 19.6% | `context_attention` (query_mem_op, memory, empirical ÷0.00021): mem-op 1,024B  → 单次 **20.9739 ms** × 62 层 = **1300.383 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×8192×3072 (nvfp4)  → 单次 **2.5166 ms** × 62 层 = **156.028 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×3072×6144 (nvfp4)  → 单次 **1.8874 ms** × 62 层 = **117.021 ms** |
| Logits + Other | 0.310 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3102 ms** × 1 层 = **0.310 ms** |
| * Elementwise / Norm | 152.743 | 1.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.2318 ms** × 62 层 = **76.372 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.2318 ms** × 62 层 = **76.372 ms** |
| * GEMM | 20.710 | 0.3% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×256×3072 (float16)  → 单次 **0.3340 ms** × 62 层 = **20.710 ms** |
| * MoE Communication | 5574.912 | 69.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=1.500e+11B/s  → 单次 **89.9179 ms** × 62 层 = **5574.912 ms** |
| * MoE Compute | 702.126 | 8.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=3072, I=1536, E=256/EP=4  → 单次 **11.3246 ms** × 62 层 = **702.126 ms** |
| **总计** | **8024.235** | **100%** | |

> 通信合计:5574.91 ms(69.5%)  — 计算合计:2449.32 ms(30.5%)  — 通信/计算 = 2.28×

## ISL=64000, `h200_sxm` (EMPIRICAL), BS=1, TTFT=5012.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 746.896 | 25.7% | `context_attention` (query_mem_op, memory, empirical ÷7.1e-05): mem-op 1,024B  → 单次 **8.4843 ms** × 62 层 = **526.027 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×8192×3072 (fp8)  → 单次 **2.0357 ms** × 62 层 = **126.211 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×3072×6144 (fp8)  → 单次 **1.5267 ms** × 62 层 = **94.658 ms** |
| Logits + Other | 0.105 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1054 ms** × 1 层 = **0.105 ms** |
| * Elementwise / Norm | 51.162 | 1.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.4126 ms** × 62 层 = **25.581 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,572,864,000B  → 单次 **0.4126 ms** × 62 层 = **25.581 ms** |
| * GEMM | 7.888 | 0.3% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×256×3072 (float16)  → 单次 **0.1272 ms** × 62 层 = **7.888 ms** |
| * MoE Communication | 1532.167 | 52.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=450,000,000,000B/s  → 单次 **24.7124 ms** × 62 层 = **1532.167 ms** |
| * MoE Compute | 567.949 | 19.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **9.1605 ms** × 62 层 = **567.949 ms** |
| **总计** | **2906.168** | **100%** | |

> 通信合计:1532.17 ms(52.7%)  — 计算合计:1374.00 ms(47.3%)  — 通信/计算 = 1.12×

## ISL=64000, `ppu_m890p` (EMPIRICAL), BS=1, TTFT=8162.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1516.567 | 48.2% | `context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **20.2159 ms** × 62 层 = **1253.387 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×8192×3072 (nvfp4)  → 单次 **2.4256 ms** × 62 层 = **150.389 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×3072×6144 (nvfp4)  → 单次 **1.8192 ms** × 62 层 = **112.791 ms** |
| Logits + Other | 0.148 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1476 ms** × 1 层 = **0.148 ms** |
| * Elementwise / Norm | 72.076 | 2.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5813 ms** × 62 层 = **36.038 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.5813 ms** × 62 层 = **36.038 ms** |
| * GEMM | 18.799 | 0.6% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×256×3072 (float16)  → 单次 **0.3032 ms** × 62 层 = **18.799 ms** |
| * MoE Communication | 862.929 | 27.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=800,000,000,000B/s  → 单次 **13.9182 ms** × 62 层 = **862.929 ms** |
| * MoE Compute | 676.748 | 21.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **10.9153 ms** × 62 层 = **676.748 ms** |
| **总计** | **3147.266** | **100%** | |

> 通信合计:862.93 ms(27.4%)  — 计算合计:2284.34 ms(72.6%)  — 通信/计算 = 0.38×

## ISL=64000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=20500.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1258.776 | 7.7% | `context_attention` (query_mem_op, memory, empirical ÷0.00021): mem-op 1,024B  → 单次 **16.7796 ms** × 62 层 = **1040.336 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×8192×3072 (nvfp4)  → 单次 **2.0133 ms** × 62 层 = **124.822 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×3072×6144 (nvfp4)  → 单次 **1.5099 ms** × 62 层 = **93.617 ms** |
| Logits + Other | 0.311 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3108 ms** × 1 层 = **0.311 ms** |
| * Elementwise / Norm | 153.029 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.2341 ms** × 62 层 = **76.515 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.2341 ms** × 62 层 = **76.515 ms** |
| * GEMM | 20.749 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×256×3072 (float16)  → 单次 **0.3347 ms** × 62 层 = **20.749 ms** |
| * MoE Communication | 14343.299 | 87.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=48,000,000,000B/s  → 单次 **231.3435 ms** × 62 层 = **14343.299 ms** |
| * MoE Compute | 561.701 | 3.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **9.0597 ms** × 62 层 = **561.701 ms** |
| **总计** | **16337.865** | **100%** | |

> 通信合计:14343.30 ms(87.8%)  — 计算合计:1994.57 ms(12.2%)  — 通信/计算 = 7.19×

## ISL=64000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=25450.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2292.730 | 12.8% | `context_attention` (query_mem_op, memory, empirical ÷0.00025): mem-op 1,024B  → 单次 **30.5620 ms** × 62 层 = **1894.844 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×8192×3072 (nvfp4)  → 单次 **3.6672 ms** × 62 层 = **227.363 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×3072×6144 (nvfp4)  → 单次 **2.7504 ms** × 62 层 = **170.523 ms** |
| Logits + Other | 0.369 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3687 ms** × 1 层 = **0.369 ms** |
| * Elementwise / Norm | 181.766 | 1.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.4659 ms** × 62 层 = **90.883 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.4659 ms** × 62 层 = **90.883 ms** |
| * GEMM | 28.472 | 0.2% | `context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×256×3072 (float16)  → 单次 **0.4592 ms** × 62 层 = **28.472 ms** |
| * MoE Communication | 14343.299 | 80.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=48,000,000,000B/s  → 单次 **231.3435 ms** × 62 层 = **14343.299 ms** |
| * MoE Compute | 1023.135 | 5.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **16.5022 ms** × 62 层 = **1023.135 ms** |
| **总计** | **17869.771** | **100%** | |

> 通信合计:14343.30 ms(80.3%)  — 计算合计:3526.47 ms(19.7%)  — 通信/计算 = 4.07×

## ISL=64000, `rtx4090` (EMPIRICAL), BS=1, TTFT=35093.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2234.742 | 7.8% | `context_attention` (query_mem_op, memory, empirical ÷0.00034): mem-op 1,024B  → 单次 **25.3840 ms** × 62 层 = **1573.806 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×8192×3072 (fp8)  → 单次 **6.0916 ms** × 62 层 = **377.678 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×3072×6144 (fp8)  → 单次 **4.5687 ms** × 62 层 = **283.258 ms** |
| Logits + Other | 0.491 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.4906 ms** × 1 层 = **0.491 ms** |
| * Elementwise / Norm | 242.231 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.9535 ms** × 62 层 = **121.116 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.9535 ms** × 62 层 = **121.116 ms** |
| * GEMM | 32.873 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×256×3072 (float16)  → 单次 **0.5302 ms** × 62 层 = **32.873 ms** |
| * MoE Communication | 24586.741 | 85.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=28,000,000,000B/s  → 单次 **396.5603 ms** × 62 层 = **24586.741 ms** |
| * MoE Compute | 1699.550 | 5.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **27.4121 ms** × 62 层 = **1699.550 ms** |
| **总计** | **28796.627** | **100%** | |

> 通信合计:24586.74 ms(85.4%)  — 计算合计:4209.89 ms(14.6%)  — 通信/计算 = 5.84×

## ISL=64000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=35093.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2234.742 | 7.8% | `context_attention` (query_mem_op, memory, empirical ÷0.00034): mem-op 1,024B  → 单次 **25.3840 ms** × 62 层 = **1573.806 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×8192×3072 (fp8)  → 单次 **6.0916 ms** × 62 层 = **377.678 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×3072×6144 (fp8)  → 单次 **4.5687 ms** × 62 层 = **283.258 ms** |
| Logits + Other | 0.491 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.4906 ms** × 1 层 = **0.491 ms** |
| * Elementwise / Norm | 242.231 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.9535 ms** × 62 层 = **121.116 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **1.9535 ms** × 62 层 = **121.116 ms** |
| * GEMM | 32.873 | 0.1% | `context_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×256×3072 (float16)  → 单次 **0.5302 ms** × 62 层 = **32.873 ms** |
| * MoE Communication | 24586.741 | 85.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=3072, D+C=1,572,864,000+3,145,728,000B, intra on bw=28,000,000,000B/s  → 单次 **396.5603 ms** × 62 层 = **24586.741 ms** |
| * MoE Compute | 1699.550 | 5.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **27.4121 ms** × 62 层 = **1699.550 ms** |
| **总计** | **28796.627** | **100%** | |

> 通信合计:24586.74 ms(85.4%)  — 计算合计:4209.89 ms(14.6%)  — 通信/计算 = 5.84×

## 通信 vs 计算汇总


**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1530.93 | 74.4% | 526.02 | 25.6% | 2.91× |
| 32000 | 2104.56 | 66.6% | 1056.99 | 33.4% | 1.99× |
| 64000 | 1530.93 | 59.4% | 1046.11 | 40.6% | 1.46× |

**`mi308x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 992.43 | 22.4% | 3440.52 | 77.6% | 0.29× |
| 32000 | 467.68 | 19.3% | 1955.34 | 80.7% | 0.24× |
| 64000 | 934.12 | 16.6% | 4679.29 | 83.4% | 0.20× |

**`rtx5090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2241.99 | 88.7% | 285.59 | 11.3% | 7.85× |
| 32000 | 3586.44 | 85.3% | 619.86 | 14.7% | 5.79× |
| 64000 | 7171.65 | 81.6% | 1612.11 | 18.4% | 4.45× |

**`ppu_m890l` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1184.36 | 31.4% | 2583.53 | 68.6% | 0.46× |
| 32000 | 431.46 | 25.0% | 1295.93 | 75.0% | 0.33× |
| 64000 | 431.46 | 20.2% | 1703.31 | 79.8% | 0.25× |

**`l20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3443.04 | 82.4% | 737.54 | 17.6% | 4.67× |
| 32000 | 6884.83 | 79.6% | 1760.59 | 20.4% | 3.91× |
| 64000 | 13768.43 | 76.7% | 4173.90 | 23.3% | 3.30× |

**`h800_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2475.03 | 70.6% | 1030.24 | 29.4% | 2.40× |
| 32000 | 1722.14 | 66.8% | 854.67 | 33.2% | 2.01× |
| 64000 | 1722.14 | 63.0% | 1012.35 | 37.0% | 1.70× |

**`rtx_pro_6000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4034.60 | 89.9% | 451.20 | 10.1% | 8.94× |
| 32000 | 3586.44 | 87.0% | 537.60 | 13.0% | 6.67× |
| 64000 | 7171.65 | 83.8% | 1387.20 | 16.2% | 5.17× |

**`rtx4090_48gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3842.53 | 85.0% | 677.43 | 15.0% | 5.67× |
| 32000 | 6147.31 | 82.7% | 1290.38 | 17.3% | 4.76× |
| 64000 | 12293.37 | 80.1% | 3052.76 | 19.9% | 4.03× |

**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 622.68 | 14.7% | 3606.36 | 85.3% | 0.17× |
| 32000 | 383.66 | 12.5% | 2680.53 | 87.5% | 0.14× |
| 64000 | 766.08 | 10.7% | 6415.30 | 89.3% | 0.12× |

**`mi355x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3111.43 | 83.0% | 637.95 | 17.0% | 4.88× |
| 32000 | 3111.43 | 78.4% | 854.96 | 21.6% | 3.64× |
| 64000 | 2333.89 | 73.8% | 827.23 | 26.2% | 2.82× |

**`h100_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1100.70 | 51.6% | 1030.71 | 48.4% | 1.07× |
| 32000 | 766.08 | 47.3% | 855.07 | 52.7% | 0.90× |
| 64000 | 766.08 | 43.1% | 1012.83 | 56.9% | 0.76× |

**`rtx_pro_5000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4034.60 | 83.9% | 774.03 | 16.1% | 5.21× |
| 32000 | 3586.44 | 79.3% | 936.71 | 20.7% | 3.83× |
| 64000 | 7171.65 | 74.6% | 2441.82 | 25.4% | 2.94× |

**`h20_96gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 622.68 | 14.7% | 3606.36 | 85.3% | 0.17× |
| 32000 | 383.66 | 12.5% | 2680.53 | 87.5% | 0.14× |
| 64000 | 766.08 | 10.7% | 6415.30 | 89.3% | 0.12× |

**`ascend_950pr` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3484.01 | 74.2% | 1209.50 | 25.8% | 2.88× |
| 32000 | 1394.35 | 68.1% | 654.49 | 31.9% | 2.13× |
| 64000 | 2787.46 | 62.1% | 1698.99 | 37.9% | 1.64× |

**`ppu_m530` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1507.03 | 37.1% | 2550.36 | 62.9% | 0.59× |
| 32000 | 431.46 | 30.0% | 1006.73 | 70.0% | 0.43× |
| 64000 | 861.69 | 24.5% | 2649.01 | 75.5% | 0.33× |

**`rtx4090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 769.50 | 85.0% | 135.56 | 15.0% | 5.68× |
| 32000 | 6147.31 | 82.7% | 1290.38 | 17.3% | 4.76× |
| 64000 | 12293.37 | 80.1% | 3052.76 | 19.9% | 4.03× |

**`ppu_m890p` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1426.36 | 33.1% | 2886.70 | 66.9% | 0.49× |
| 32000 | 646.58 | 26.4% | 1800.65 | 73.6% | 0.36× |
| 64000 | 431.46 | 21.5% | 1576.40 | 78.5% | 0.27× |

**`h200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2439.18 | 52.3% | 2224.24 | 47.7% | 1.10× |
| 32000 | 1530.93 | 47.8% | 1671.68 | 52.2% | 0.92× |
| 64000 | 766.08 | 43.5% | 993.61 | 56.5% | 0.77× |

**`b200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1530.93 | 68.6% | 700.37 | 31.4% | 2.19× |
| 32000 | 1913.35 | 61.9% | 1178.85 | 38.1% | 1.62× |
| 64000 | 1530.93 | 55.6% | 1220.47 | 44.4% | 1.25× |

**`gb200` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1530.93 | 70.5% | 641.43 | 29.5% | 2.39× |
| 32000 | 2104.56 | 64.0% | 1182.31 | 36.0% | 1.78× |
| 64000 | 1530.93 | 58.0% | 1109.51 | 42.0% | 1.38× |

**`gb300` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1530.93 | 76.3% | 475.00 | 23.7% | 3.22× |
| 32000 | 2295.77 | 68.8% | 1040.15 | 31.2% | 2.21× |
| 64000 | 1530.93 | 61.9% | 943.08 | 38.1% | 1.62× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 862.93 | 21.5% | 3152.29 | 78.5% | 0.27× |
| 32000 | 767.32 | 17.7% | 3570.82 | 82.3% | 0.21× |
| 64000 | 1532.17 | 14.7% | 8898.18 | 85.3% | 0.17× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3061.85 | 82.0% | 672.49 | 18.0% | 4.55× |
| 32000 | 2297.01 | 74.0% | 807.89 | 26.0% | 2.84× |
| 64000 | 1532.17 | 66.6% | 769.93 | 33.4% | 1.99× |

**`h20_96gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 862.93 | 21.5% | 3152.29 | 78.5% | 0.27× |
| 32000 | 767.32 | 17.7% | 3570.82 | 82.3% | 0.21× |
| 64000 | 1532.17 | 14.7% | 8898.18 | 85.3% | 0.17× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3061.85 | 77.5% | 890.44 | 22.5% | 3.44× |
| 32000 | 2297.01 | 70.3% | 971.35 | 29.7% | 2.36× |
| 64000 | 1532.17 | 63.5% | 878.90 | 36.5% | 1.74× |

**`h100_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2201.41 | 62.9% | 1300.72 | 37.1% | 1.69× |
| 32000 | 1532.17 | 57.4% | 1135.09 | 42.6% | 1.35× |
| 64000 | 1532.17 | 52.3% | 1398.03 | 47.7% | 1.10× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3061.85 | 79.0% | 815.31 | 21.0% | 3.76× |
| 32000 | 2297.01 | 72.2% | 884.67 | 27.8% | 2.60× |
| 64000 | 1532.17 | 65.8% | 798.00 | 34.2% | 1.92× |

**`ascend_950pr` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3833.53 | 81.9% | 846.05 | 18.1% | 4.53× |
| 32000 | 2788.70 | 75.6% | 899.90 | 24.4% | 3.10× |
| 64000 | 5574.91 | 69.5% | 2449.32 | 30.5% | 2.28× |

**`l20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3444.28 | 88.1% | 465.81 | 11.9% | 7.39× |
| 32000 | 13769.67 | 85.5% | 2337.26 | 14.5% | 5.89× |
| 64000 | 27536.85 | 82.7% | 5761.92 | 17.3% | 4.78× |

**`mi308x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1401.81 | 31.4% | 3066.30 | 68.6% | 0.46× |
| 32000 | 935.36 | 26.4% | 2604.82 | 73.6% | 0.36× |
| 64000 | 1868.25 | 22.4% | 6490.14 | 77.6% | 0.29× |

**`gb300` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3061.85 | 83.4% | 607.27 | 16.6% | 5.04× |
| 32000 | 2679.43 | 75.9% | 849.99 | 24.1% | 3.15× |
| 64000 | 1532.17 | 68.8% | 693.98 | 31.2% | 2.21× |

**`h800_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3659.39 | 79.2% | 961.11 | 20.8% | 3.81× |
| 32000 | 1723.38 | 75.2% | 567.56 | 24.8% | 3.04× |
| 64000 | 3444.28 | 71.1% | 1397.37 | 28.9% | 2.46× |

**`rtx4090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1539.00 | 90.0% | 171.83 | 10.0% | 8.96× |
| 32000 | 12294.61 | 87.8% | 1711.85 | 12.2% | 7.18× |
| 64000 | 24586.74 | 85.4% | 4209.89 | 14.6% | 5.84× |

**`h200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2966.25 | 63.5% | 1706.43 | 36.5% | 1.74× |
| 32000 | 1532.17 | 58.0% | 1111.06 | 42.0% | 1.38× |
| 64000 | 1532.17 | 52.7% | 1374.00 | 47.3% | 1.12× |

**`rtx_pro_6000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4483.99 | 93.4% | 318.97 | 6.6% | 14.06× |
| 32000 | 7172.89 | 90.7% | 737.54 | 9.3% | 9.73× |
| 64000 | 14343.30 | 87.8% | 1994.57 | 12.2% | 7.19× |

**`rtx4090_48gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3075.51 | 90.0% | 342.39 | 10.0% | 8.98× |
| 32000 | 12294.61 | 87.8% | 1711.85 | 12.2% | 7.18× |
| 64000 | 24586.74 | 85.4% | 4209.89 | 14.6% | 5.84× |

**`ppu_m890l` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1777.16 | 41.9% | 2466.35 | 58.1% | 0.72× |
| 32000 | 432.70 | 32.6% | 895.35 | 67.4% | 0.48× |
| 64000 | 862.93 | 25.9% | 2469.15 | 74.1% | 0.35× |

**`ppu_m890p` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1884.71 | 43.7% | 2426.25 | 56.3% | 0.78× |
| 32000 | 432.70 | 34.3% | 829.12 | 65.7% | 0.52× |
| 64000 | 862.93 | 27.4% | 2284.34 | 72.6% | 0.38× |

**`mi355x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4279.00 | 88.5% | 557.65 | 11.5% | 7.67× |
| 32000 | 3112.67 | 84.1% | 586.55 | 15.9% | 5.31× |
| 64000 | 1557.58 | 79.7% | 396.88 | 20.3% | 3.92× |

**`ppu_m530` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2046.05 | 48.2% | 2203.08 | 51.8% | 0.93× |
| 32000 | 862.93 | 38.3% | 1391.34 | 61.7% | 0.62× |
| 64000 | 1723.38 | 31.0% | 3841.41 | 69.0% | 0.45× |

**`rtx_pro_5000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3587.68 | 89.1% | 437.94 | 10.9% | 8.19× |
| 32000 | 7172.89 | 84.8% | 1289.82 | 15.2% | 5.56× |
| 64000 | 14343.30 | 80.3% | 3526.47 | 19.7% | 4.07× |

**`rtx5090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4483.99 | 92.5% | 363.57 | 7.5% | 12.33× |
| 32000 | 7172.89 | 89.4% | 852.93 | 10.6% | 8.41× |
| 64000 | 14343.30 | 86.0% | 2325.98 | 14.0% | 6.17× |

# 系统对比总览

## 硬件规格对比

| 指标 | b300_sxm | mi308x | rtx5090 | ppu_m890l | l20 | h800_sxm | rtx_pro_6000 | rtx4090_48gb | h20 | mi355x | h100_sxm | rtx_pro_5000 | h20_96gb | ascend_950pr | ppu_m530 | rtx4090 | ppu_m890p | h200_sxm | b200_sxm | gb200 | gb300 | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 288 GiB | 192 GiB | 32 GiB | 96 GiB | 48 GiB | 80 GiB | 96 GiB | 48 GiB | 141 GiB | 288 GiB | 80 GiB | 72 GiB | 96 GiB | 128 GiB | 64 GiB | 24 GiB | 144 GiB | 141 GiB | 180 GiB | 185 GiB | 278 GiB | mi308x=0.67×, rtx5090=0.11×, ppu_m890l=0.33×, l20=0.17×, h800_sxm=0.28×, rtx_pro_6000=0.33×, rtx4090_48gb=0.17×, h20=0.49×, mi355x=1.00×, h100_sxm=0.28×, rtx_pro_5000=0.25×, h20_96gb=0.33×, ascend_950pr=0.44×, ppu_m530=0.22×, rtx4090=0.08×, ppu_m890p=0.50×, h200_sxm=0.49×, b200_sxm=0.62×, gb200=0.64×, gb300=0.96× |
| HBM 带宽 | 8.0 TB/s | 5.3 TB/s | 1.8 TB/s | 3.4 TB/s | 0.9 TB/s | 3.4 TB/s | 1.6 TB/s | 1.0 TB/s | 4.1 TB/s | 8.0 TB/s | 3.4 TB/s | 1.3 TB/s | 4.1 TB/s | 1.6 TB/s | 2.4 TB/s | 1.0 TB/s | 3.4 TB/s | 4.8 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | mi308x=0.66×, rtx5090=0.23×, ppu_m890l=0.42×, l20=0.11×, h800_sxm=0.42×, rtx_pro_6000=0.20×, rtx4090_48gb=0.13×, h20=0.51×, mi355x=1.00×, h100_sxm=0.42×, rtx_pro_5000=0.17×, h20_96gb=0.51×, ascend_950pr=0.20×, ppu_m530=0.30×, rtx4090=0.13×, ppu_m890p=0.42×, h200_sxm=0.60×, b200_sxm=1.00×, gb200=1.00×, gb300=1.00× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 203 TFLOPS | 419 TFLOPS | 383 TFLOPS | 239 TFLOPS | 989 TFLOPS | 468 TFLOPS | 330 TFLOPS | 148 TFLOPS | 2517 TFLOPS | 989 TFLOPS | 274 TFLOPS | 148 TFLOPS | 425 TFLOPS | 246 TFLOPS | 330 TFLOPS | 415 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | mi308x=0.09×, rtx5090=0.19×, ppu_m890l=0.17×, l20=0.11×, h800_sxm=0.44×, rtx_pro_6000=0.21×, rtx4090_48gb=0.15×, h20=0.07×, mi355x=1.12×, h100_sxm=0.44×, rtx_pro_5000=0.12×, h20_96gb=0.07×, ascend_950pr=0.19×, ppu_m530=0.11×, rtx4090=0.15×, ppu_m890p=0.18×, h200_sxm=0.44×, b200_sxm=1.00×, gb200=1.11×, gb300=1.11× |
| FP8 TFLOPS | 4500 TFLOPS | 406 TFLOPS | 838 TFLOPS | 766 TFLOPS | 478 TFLOPS | 1979 TFLOPS | 1000 TFLOPS | 661 TFLOPS | 296 TFLOPS | 5033 TFLOPS | 1978 TFLOPS | 549 TFLOPS | 296 TFLOPS | 800 TFLOPS | 491 TFLOPS | 661 TFLOPS | 830 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | mi308x=0.09×, rtx5090=0.19×, ppu_m890l=0.17×, l20=0.11×, h800_sxm=0.44×, rtx_pro_6000=0.22×, rtx4090_48gb=0.15×, h20=0.07×, mi355x=1.12×, h100_sxm=0.44×, rtx_pro_5000=0.12×, h20_96gb=0.07×, ascend_950pr=0.18×, ppu_m530=0.11×, rtx4090=0.15×, ppu_m890p=0.18×, h200_sxm=0.44×, b200_sxm=1.00×, gb200=1.11×, gb300=1.11× |
| FP4 TFLOPS | 13125 TFLOPS | — | 1678 TFLOPS | 1532 TFLOPS | — | — | 2000 TFLOPS | — | — | 10066 TFLOPS | — | 1098 TFLOPS | — | 1600 TFLOPS | 982 TFLOPS | — | 1660 TFLOPS | — | 9000 TFLOPS | 10000 TFLOPS | 15000 TFLOPS | mi308x=—, rtx5090=0.13×, ppu_m890l=0.12×, l20=—, h800_sxm=—, rtx_pro_6000=0.15×, rtx4090_48gb=—, h20=—, mi355x=0.77×, h100_sxm=—, rtx_pro_5000=0.08×, h20_96gb=—, ascend_950pr=0.12×, ppu_m530=0.07×, rtx4090=—, ppu_m890p=0.13×, h200_sxm=—, b200_sxm=0.69×, gb200=0.76×, gb300=1.14× |
| TDP | 1400 W | 650 W | 575 W | 850 W | 275 W | 700 W | 600 W | 450 W | 400 W | 750 W | 700 W | 250 W | 500 W | 600 W | 450 W | 450 W | 1000 W | 700 W | 1000 W | 1200 W | 1400 W | mi308x=0.46×, rtx5090=0.41×, ppu_m890l=0.61×, l20=0.20×, h800_sxm=0.50×, rtx_pro_6000=0.43×, rtx4090_48gb=0.32×, h20=0.29×, mi355x=0.54×, h100_sxm=0.50×, rtx_pro_5000=0.18×, h20_96gb=0.36×, ascend_950pr=0.43×, ppu_m530=0.32×, rtx4090=0.32×, ppu_m890p=0.71×, h200_sxm=0.50×, b200_sxm=0.71×, gb200=0.86×, gb300=1.00× |
| SM 架构版本 | 103 | 0 | 100 | 0 | 89 | 90 | 100 | 89 | 90 | 0 | 90 | 100 | 90 | 0 | 0 | 89 | 0 | 90 | 100 | 100 | 103 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 64 | 8 | 64 | 8 | 8 | 4 | 4 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 448 GB/s | 48 GB/s | 800 GB/s | 25 GB/s | 200 GB/s | 48 GB/s | 28 GB/s | 450 GB/s | 538 GB/s | 450 GB/s | 48 GB/s | 450 GB/s | 150 GB/s | 400 GB/s | 28 GB/s | 800 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | mi308x=0.50×, rtx5090=0.05×, ppu_m890l=0.89×, l20=0.03×, h800_sxm=0.22×, rtx_pro_6000=0.05×, rtx4090_48gb=0.03×, h20=0.50×, mi355x=0.60×, h100_sxm=0.50×, rtx_pro_5000=0.05×, h20_96gb=0.50×, ascend_950pr=0.17×, ppu_m530=0.44×, rtx4090=0.03×, ppu_m890p=0.89×, h200_sxm=0.50×, b200_sxm=1.00×, gb200=1.00×, gb300=1.00× |
| 节点间单 GPU 带宽 | 100 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 900 GB/s | mi308x=0.50×, rtx5090=0.50×, ppu_m890l=8.00×, l20=0.50×, h800_sxm=0.50×, rtx_pro_6000=0.50×, rtx4090_48gb=0.50×, h20=0.50×, mi355x=0.50×, h100_sxm=0.50×, rtx_pro_5000=0.50×, h20_96gb=0.50×, ascend_950pr=0.50×, ppu_m530=4.00×, rtx4090=0.50×, ppu_m890p=8.00×, h200_sxm=0.50×, b200_sxm=1.00×, gb200=9.00×, gb300=9.00× |
| 互联拓扑 | nvswitch | fullmesh | pcie | icn_switch | pcie | nvswitch | pcie | pcie | nvswitch | fullmesh | nvswitch | pcie | nvswitch | fullmesh | icn_switch | pcie | icn_switch | nvswitch | nvswitch | nvswitch | nvswitch | — |
| PCIe 带宽 | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | mi308x=0.50×, rtx5090=0.50×, ppu_m890l=1.00×, l20=0.25×, h800_sxm=0.50×, rtx_pro_6000=0.50×, rtx4090_48gb=0.25×, h20=0.50×, mi355x=0.50×, h100_sxm=0.50×, rtx_pro_5000=0.50×, h20_96gb=0.50×, ascend_950pr=0.50×, ppu_m530=1.00×, rtx4090=0.25×, ppu_m890p=1.00×, h200_sxm=0.50×, b200_sxm=1.00×, gb200=0.50×, gb300=0.50× |

## 端到端对比

| 指标 | b300_sxm | mi308x | rtx5090 | ppu_m890l | l20 | h800_sxm | rtx_pro_6000 | rtx4090_48gb | h20 | mi355x | h100_sxm | rtx_pro_5000 | h20_96gb | ascend_950pr | ppu_m530 | rtx4090 | ppu_m890p | h200_sxm | b200_sxm | gb200 | gb300 | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **64** | **17** | **5** | **44** | **4** | **23** | **9** | **5** | **13** | **64** | **23** | **9** | **13** | **20** | **28** | **1** | **53** | **51** | **64** | **64** | **64** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 512 | 136 | 40 | 2816 | 32 | 184 | 72 | 40 | 104 | 512 | 184 | 72 | 104 | 80 | 1792 | 8 | 3392 | 408 | 512 | 4096 | 4096 | — |
| TTFT | 2195.636 ms | 4841.280 ms | 2585.772 ms | 4328.043 ms | 4262.189 ms | 3618.605 ms | 4573.568 ms | 4593.736 ms | 4657.319 ms | 3873.389 ms | 2244.807 ms | 4968.495 ms | 4657.319 ms | 4937.305 ms | 4613.495 ms | 919.821 ms | 4935.764 ms | 4914.851 ms | 2369.991 ms | 2297.178 ms | 2130.748 ms | mi308x=2.20×, rtx5090=1.18×, ppu_m890l=1.97×, l20=1.94×, h800_sxm=1.65×, rtx_pro_6000=2.08×, rtx4090_48gb=2.09×, h20=2.12×, mi355x=1.76×, h100_sxm=1.02×, rtx_pro_5000=2.26×, h20_96gb=2.12×, ascend_950pr=2.25×, ppu_m530=2.10×, rtx4090=0.42×, ppu_m890p=2.25×, h200_sxm=2.24×, b200_sxm=1.08×, gb200=1.05×, gb300=0.97×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | mi308x=—, rtx5090=—, ppu_m890l=—, l20=—, h800_sxm=—, rtx_pro_6000=—, rtx4090_48gb=—, h20=—, mi355x=—, h100_sxm=—, rtx_pro_5000=—, h20_96gb=—, ascend_950pr=—, ppu_m530=—, rtx4090=—, ppu_m890p=—, h200_sxm=—, b200_sxm=—, gb200=—, gb300=—  (越低越好) |
| tokens/s/gpu | 29.149 | 3.511 | 1.934 | 10.166 | 0.938 | 6.356 | 1.968 | 1.088 | 2.791 | 16.523 | 10.246 | 1.811 | 2.791 | 4.051 | 6.069 | 1.087 | 10.738 | 10.377 | 27.004 | 27.860 | 30.036 | mi308x=0.12×, rtx5090=0.07×, ppu_m890l=0.35×, l20=0.03×, h800_sxm=0.22×, rtx_pro_6000=0.07×, rtx4090_48gb=0.04×, h20=0.10×, mi355x=0.57×, h100_sxm=0.35×, rtx_pro_5000=0.06×, h20_96gb=0.10×, ascend_950pr=0.14×, ppu_m530=0.21×, rtx4090=0.04×, ppu_m890p=0.37×, h200_sxm=0.36×, b200_sxm=0.93×, gb200=0.96×, gb300=1.03×  (越高越好) |
| Σ sol_math(SDK 口径) | 1957.107 ms | 4393.776 ms | 2493.655 ms | 3609.821 ms | 4122.803 ms | 3419.118 ms | 4415.101 ms | 4457.004 ms | 4190.303 ms | 3648.372 ms | 2045.262 ms | 4726.833 ms | 4190.303 ms | 4538.491 ms | 3914.885 ms | 892.393 ms | 4122.661 ms | 4533.638 ms | 2131.462 ms | 2071.409 ms | 1904.979 ms | mi308x=2.25×, rtx5090=1.27×, ppu_m890l=1.84×, l20=2.11×, h800_sxm=1.75×, rtx_pro_6000=2.26×, rtx4090_48gb=2.28×, h20=2.14×, mi355x=1.86×, h100_sxm=1.05×, rtx_pro_5000=2.42×, h20_96gb=2.14×, ascend_950pr=2.32×, ppu_m530=2.00×, rtx4090=0.46×, ppu_m890p=2.11×, h200_sxm=2.32×, b200_sxm=1.09×, gb200=1.06×, gb300=0.97×  (越低越好) |
| Σ sol_mem(SDK 口径) | 242.513 ms | 139.256 ms | 93.133 ms | 389.836 ms | 228.356 ms | 294.816 ms | 180.217 ms | 237.000 ms | 139.431 ms | 242.513 ms | 294.816 ms | 214.142 ms | 139.431 ms | 396.290 ms | 351.990 ms | 71.934 ms | 469.358 ms | 448.403 ms | 242.513 ms | 240.785 ms | 240.785 ms | mi308x=0.57×, rtx5090=0.38×, ppu_m890l=1.61×, l20=0.94×, h800_sxm=1.22×, rtx_pro_6000=0.74×, rtx4090_48gb=0.98×, h20=0.57×, mi355x=1.00×, h100_sxm=1.22×, rtx_pro_5000=0.88×, h20_96gb=0.57×, ascend_950pr=1.63×, ppu_m530=1.45×, rtx4090=0.30×, ppu_m890p=1.94×, h200_sxm=1.85×, b200_sxm=1.00×, gb200=0.99×, gb300=0.99×  (越低越好) |
| MFU | 95.15 % | 99.12 % | 98.66 % | 95.80 % | 98.62 % | 97.54 % | 98.42 % | 98.61 % | 99.08 % | 97.31 % | 95.96 % | 98.30 % | 99.08 % | 96.70 % | 96.49 % | 98.60 % | 95.59 % | 97.22 % | 95.53 % | 95.35 % | 94.97 % | mi308x=1.04×, rtx5090=1.04×, ppu_m890l=1.01×, l20=1.04×, h800_sxm=1.03×, rtx_pro_6000=1.03×, rtx4090_48gb=1.04×, h20=1.04×, mi355x=1.02×, h100_sxm=1.01×, rtx_pro_5000=1.03×, h20_96gb=1.04×, ascend_950pr=1.02×, ppu_m530=1.01×, rtx4090=1.04×, ppu_m890p=1.00×, h200_sxm=1.02×, b200_sxm=1.00×, gb200=1.00×, gb300=1.00×  (越高越好) |
| MBU | 11.79 % | 3.14 % | 3.68 % | 10.35 % | 5.46 % | 8.41 % | 4.02 % | 5.24 % | 3.30 % | 6.47 % | 13.83 % | 4.45 % | 3.30 % | 8.44 % | 8.68 % | 7.95 % | 10.88 % | 9.62 % | 10.87 % | 11.08 % | 12.00 % | mi308x=0.27×, rtx5090=0.31×, ppu_m890l=0.88×, l20=0.46×, h800_sxm=0.71×, rtx_pro_6000=0.34×, rtx4090_48gb=0.44×, h20=0.28×, mi355x=0.55×, h100_sxm=1.17×, rtx_pro_5000=0.38×, h20_96gb=0.28×, ascend_950pr=0.72×, ppu_m530=0.74×, rtx4090=0.67×, ppu_m890p=0.92×, h200_sxm=0.82×, b200_sxm=0.92×, gb200=0.94×, gb300=1.02×  (越高越好) |
| 显存合计 / 容量 | 146.2 / 288 GiB (✅) | 67.2 / 192 GiB (✅) | 31.3 / 32 GiB (✅) | 94.4 / 96 GiB (✅) | 41.9 / 48 GiB (✅) | 78.9 / 80 GiB (✅) | 39.1 / 96 GiB (✅) | 43.9 / 48 GiB (✅) | 59.4 / 141 GiB (✅) | 146.2 / 288 GiB (✅) | 78.9 / 80 GiB (✅) | 39.1 / 72 GiB (✅) | 59.4 / 96 GiB (✅) | 75.2 / 128 GiB (✅) | 63.2 / 64 GiB (✅) | 36.1 / 24 GiB (❌ OOM) | 111.9 / 144 GiB (✅) | 133.4 / 141 GiB (✅) | 146.2 / 180 GiB (✅) | 133.3 / 185 GiB (✅) | 133.3 / 278 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | b300_sxm | mi308x | rtx5090 | ppu_m890l | l20 | h800_sxm | rtx_pro_6000 | rtx4090_48gb | h20 | mi355x | h100_sxm | rtx_pro_5000 | h20_96gb | ascend_950pr | ppu_m530 | rtx4090 | ppu_m890p | h200_sxm | b200_sxm | gb200 | gb300 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | max_bs=64  TPOT=2195.64ms  tok/s/gpu=932760.0 | max_bs=17  TPOT=4841.28ms  tok/s/gpu=112368.0 | max_bs=5  TPOT=2585.77ms  tok/s/gpu=61876.0 | max_bs=44  TPOT=4328.04ms  tok/s/gpu=2602564.0 | max_bs=4  TPOT=4262.19ms  tok/s/gpu=30032.0 | — | max_bs=23  TPOT=3618.61ms  tok/s/gpu=203392.0 | max_bs=9  TPOT=4573.57ms  tok/s/gpu=62972.0 | max_bs=5  TPOT=4593.74ms  tok/s/gpu=34832.0 | max_bs=13  TPOT=4657.32ms  tok/s/gpu=89320.0 | max_bs=64  TPOT=3873.39ms  tok/s/gpu=528736.0 | max_bs=23  TPOT=2244.81ms  tok/s/gpu=327868.0 | max_bs=9  TPOT=4968.49ms  tok/s/gpu=57964.0 | max_bs=13  TPOT=4657.32ms  tok/s/gpu=89320.0 | — | max_bs=20  TPOT=4937.31ms  tok/s/gpu=64812.0 | max_bs=28  TPOT=4613.49ms  tok/s/gpu=1553704.0 | — | max_bs=53  TPOT=4935.76ms  tok/s/gpu=2748916.0 | — | max_bs=51  TPOT=4914.85ms  tok/s/gpu=332056.0 | max_bs=64  TPOT=2369.99ms  tok/s/gpu=864140.0 | max_bs=64  TPOT=2297.18ms  tok/s/gpu=7132228.0 | max_bs=64  TPOT=2130.75ms  tok/s/gpu=7689320.0 |

## 大类耗时对比

| 算子大类 | b300_sxm | mi308x | rtx5090 | ppu_m890l | l20 | h800_sxm | rtx_pro_6000 | rtx4090_48gb | h20 | mi355x | h100_sxm | rtx_pro_5000 | h20_96gb | ascend_950pr | ppu_m530 | rtx4090 | ppu_m890p | h200_sxm | b200_sxm | gb200 | gb300 | 差值(vs b300_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1530.927 ms | 992.430 ms | 2241.993 ms | 1184.358 ms | 3443.037 ms | 2475.031 ms | 4034.595 ms | 3842.531 ms | 622.675 ms | 3111.435 ms | 1100.703 ms | 4034.595 ms | 622.675 ms | 3484.010 ms | 1507.026 ms | 769.498 ms | 1426.359 ms | 2439.179 ms | 1530.927 ms | 1530.927 ms | 1530.927 ms | -538.497 ms | 0.65× |
| MoE 计算 | 273.896 ms | 2351.951 ms | 167.372 ms | 1613.241 ms | 470.043 ms | 652.811 ms | 252.766 ms | 424.887 ms | 2466.931 ms | 357.132 ms | 653.141 ms | 460.411 ms | 2466.931 ms | 702.126 ms | 1601.592 ms | 84.977 ms | 1793.383 ms | 1448.269 ms | 399.432 ms | 359.489 ms | 239.659 ms | +2078.055 ms | 8.59× |
| GEMM | 119.733 ms | 947.314 ms | 69.744 ms | 672.184 ms | 190.549 ms | 265.233 ms | 107.661 ms | 173.519 ms | 993.625 ms | 152.102 ms | 265.361 ms | 191.861 ms | 993.625 ms | 293.744 ms | 667.240 ms | 34.781 ms | 747.243 ms | 583.331 ms | 168.552 ms | 153.019 ms | 106.418 ms | +827.581 ms | 7.91× |
| Elementwise / Norm | 97.714 ms | 39.178 ms | 33.929 ms | 158.067 ms | 56.548 ms | 83.859 ms | 68.834 ms | 60.587 ms | 38.728 ms | 97.714 ms | 83.859 ms | 81.792 ms | 38.728 ms | 152.678 ms | 142.500 ms | 12.117 ms | 190.399 ms | 129.777 ms | 97.714 ms | 97.714 ms | 97.714 ms | -58.536 ms | 0.40× |
| Attention | 34.673 ms | 102.081 ms | 14.546 ms | 140.038 ms | 20.402 ms | 28.334 ms | 21.942 ms | 18.442 ms | 107.072 ms | 31.001 ms | 28.348 ms | 39.966 ms | 107.072 ms | 60.949 ms | 139.027 ms | 3.689 ms | 155.676 ms | 62.859 ms | 34.673 ms | 31.206 ms | 31.206 ms | +67.408 ms | 2.94× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`mi308x` 单卡吞吐(tokens/s/gpu)= **3.5**,`b300_sxm` = **29.1**,后者高 **8.30×**。问:为什么 `mi308x` 吞吐更低?

### 第一步:`mi308x` 的 max batch 受什么限制?

- 没有触发 OOM 也没有触发 SLO,max batch 撞到搜索上界。

### 第二步:在各自 max_bs 上,哪个 stage 占了 `mi308x` 的 TTFT?

| 算子大类 | `mi308x` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| MoE 计算 | 2351.951  (53.1%) | 273.896  (13.3%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 992.430  (22.4%) | 1530.927  (74.4%) |
| GEMM | 947.314  (21.4%) | 119.733  (5.8%) |
| Attention | 102.081  (2.3%) | 34.673  (1.7%) |

### 第三步:根因 —— 哪个硬件轴让 `mi308x` 受限?

- **MoE 计算**(`mi308x` 耗 **2351.95 ms**,占 53%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `mi308x` 此轴 = 4.500e+15,`b300_sxm` = 4.060e+14(差 **0.09×**)。  若 `mi308x` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 26068.42 ms(省 -23716.47 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`mi308x` 耗 **992.43 ms**,占 22%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `mi308x` 此轴 = 4.500e+15,`b300_sxm` = 4.060e+14(差 **0.09×**)。  若 `mi308x` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 10999.84 ms(省 -10007.41 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`mi308x` 耗 **947.31 ms**,占 21%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `mi308x` 此轴 = 4.500e+15,`b300_sxm` = 4.060e+14(差 **0.09×**)。  若 `mi308x` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 10499.78 ms(省 -9552.47 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2195.636 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **932760.0** |
| prefill tokens/s(单 prefill worker) | 932760.0 |
| seq/s(请求速率) | 233.190 |
| seq/s/gpu | 29.1490 |
| tokens/s/gpu(SDK 口径,仅首 token) | 29.149 |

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
| TTFT(单请求 prefill) | 2195.636 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 29.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1957.107 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 242.513 ms |
| MFU(Σ sol_math / 每步实测) | 95.15% |
| MBU(Σ sol_mem / 每步实测)  | 11.79% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1530.927 | 74.4% | 1 |
| MoE 计算 | 273.896 | 13.3% | 1 |
| GEMM | 119.733 | 5.8% | 3 |
| Elementwise / Norm | 97.714 | 4.8% | 3 |
| Attention | 34.673 | 1.7% | 5 |
| **合计** | **2056.944** | 100.0% | 13 |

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


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**17**

### 在 max_bs=17 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4841.280 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **112368.0** |
| prefill tokens/s(单 prefill worker) | 112368.0 |
| seq/s(请求速率) | 28.092 |
| seq/s/gpu | 3.5110 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.511 |

### 在 max_bs=17 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 8.04 |
| 激活 activations | 25.06 |
| NCCL / 其他       | 4.20 |
| **合计**          | **67.24** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=17 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=17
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
| TTFT(单请求 prefill) | 4841.280 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4393.776 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 139.256 ms |
| MFU(Σ sol_math / 每步实测) | 99.12% |
| MBU(Σ sol_mem / 每步实测)  | 3.14% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 8.04 |
| 激活 activations  | 25.06 |
| NCCL / 其他        | 4.20 |
| **合计**           | **67.24** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2351.951 | 53.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 992.430 | 22.4% | 1 |
| GEMM | 947.314 | 21.4% | 3 |
| Attention | 102.081 | 2.3% | 5 |
| Elementwise / Norm | 39.178 | 0.9% | 3 |
| **合计** | **4432.954** | 100.0% | 13 |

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


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2585.772 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **61876.0** |
| prefill tokens/s(单 prefill worker) | 61876.0 |
| seq/s(请求速率) | 15.469 |
| seq/s/gpu | 1.9340 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.934 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 2.37 |
| 激活 activations | 7.37 |
| NCCL / 其他       | 4.20 |
| **合计**          | **31.31** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=5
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
| TTFT(单请求 prefill) | 2585.772 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2493.655 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 93.133 ms |
| MFU(Σ sol_math / 每步实测) | 98.66% |
| MBU(Σ sol_mem / 每步实测)  | 3.68% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 2.37 |
| 激活 activations  | 7.37 |
| NCCL / 其他        | 4.20 |
| **合计**           | **31.31** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2241.993 | 88.7% | 1 |
| MoE 计算 | 167.372 | 6.6% | 1 |
| GEMM | 69.744 | 2.8% | 3 |
| Elementwise / Norm | 33.929 | 1.3% | 3 |
| Attention | 14.546 | 0.6% | 5 |
| **合计** | **2527.584** | 100.0% | 13 |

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


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**44**

### 在 max_bs=44 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4328.043 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **2602564.0** |
| prefill tokens/s(单 prefill worker) | 2602564.0 |
| seq/s(请求速率) | 650.641 |
| seq/s/gpu | 10.1660 |
| tokens/s/gpu(SDK 口径,仅首 token) | 10.166 |

### 在 max_bs=44 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 20.82 |
| 激活 activations | 64.86 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.38** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=44 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=44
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
| TTFT(单请求 prefill) | 4328.043 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 10.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3609.821 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 389.836 ms |
| MFU(Σ sol_math / 每步实测) | 95.80% |
| MBU(Σ sol_mem / 每步实测)  | 10.35% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 20.82 |
| 激活 activations  | 64.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.38** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1613.241 | 42.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1184.358 | 31.4% | 1 |
| GEMM | 672.184 | 17.8% | 3 |
| Elementwise / Norm | 158.067 | 4.2% | 3 |
| Attention | 140.038 | 3.7% | 5 |
| **合计** | **3767.888** | 100.0% | 13 |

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


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4262.189 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **30032.0** |
| prefill tokens/s(单 prefill worker) | 30032.0 |
| seq/s(请求速率) | 7.508 |
| seq/s/gpu | 0.9380 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.938 |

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
| TTFT(单请求 prefill) | 4262.189 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4122.803 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 228.356 ms |
| MFU(Σ sol_math / 每步实测) | 98.62% |
| MBU(Σ sol_mem / 每步实测)  | 5.46% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3443.037 | 82.4% | 1 |
| MoE 计算 | 470.043 | 11.2% | 1 |
| GEMM | 190.549 | 4.6% | 3 |
| Elementwise / Norm | 56.548 | 1.4% | 3 |
| Attention | 20.402 | 0.5% | 5 |
| **合计** | **4180.578** | 100.0% | 13 |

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


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**23**

### 在 max_bs=23 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3618.605 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **203392.0** |
| prefill tokens/s(单 prefill worker) | 203392.0 |
| seq/s(请求速率) | 50.848 |
| seq/s/gpu | 6.3560 |
| tokens/s/gpu(SDK 口径,仅首 token) | 6.356 |

### 在 max_bs=23 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 10.88 |
| 激活 activations | 33.90 |
| NCCL / 其他       | 4.20 |
| **合计**          | **78.92** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=23 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=23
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
| TTFT(单请求 prefill) | 3618.605 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 6.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3419.118 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 294.816 ms |
| MFU(Σ sol_math / 每步实测) | 97.54% |
| MBU(Σ sol_mem / 每步实测)  | 8.41% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 10.88 |
| 激活 activations  | 33.90 |
| NCCL / 其他        | 4.20 |
| **合计**           | **78.92** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2475.031 | 70.6% | 1 |
| MoE 计算 | 652.811 | 18.6% | 1 |
| GEMM | 265.233 | 7.6% | 3 |
| Elementwise / Norm | 83.859 | 2.4% | 3 |
| Attention | 28.334 | 0.8% | 5 |
| **合计** | **3505.268** | 100.0% | 13 |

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


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4573.568 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **62972.0** |
| prefill tokens/s(单 prefill worker) | 62972.0 |
| seq/s(请求速率) | 15.743 |
| seq/s/gpu | 1.9680 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.968 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 4.26 |
| 激活 activations | 13.27 |
| NCCL / 其他       | 4.20 |
| **合计**          | **39.10** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=9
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
| TTFT(单请求 prefill) | 4573.568 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4415.101 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 180.217 ms |
| MFU(Σ sol_math / 每步实测) | 98.42% |
| MBU(Σ sol_mem / 每步实测)  | 4.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 4.26 |
| 激活 activations  | 13.27 |
| NCCL / 其他        | 4.20 |
| **合计**           | **39.10** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4034.595 | 89.9% | 1 |
| MoE 计算 | 252.766 | 5.6% | 1 |
| GEMM | 107.661 | 2.4% | 3 |
| Elementwise / Norm | 68.834 | 1.5% | 3 |
| Attention | 21.942 | 0.5% | 5 |
| **合计** | **4485.798** | 100.0% | 13 |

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

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4593.736 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **34832.0** |
| prefill tokens/s(单 prefill worker) | 34832.0 |
| seq/s(请求速率) | 8.708 |
| seq/s/gpu | 1.0880 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.088 |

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
| TTFT(单请求 prefill) | 4593.736 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4457.004 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 237.000 ms |
| MFU(Σ sol_math / 每步实测) | 98.61% |
| MBU(Σ sol_mem / 每步实测)  | 5.24% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3842.531 | 85.0% | 1 |
| MoE 计算 | 424.887 | 9.4% | 1 |
| GEMM | 173.519 | 3.8% | 3 |
| Elementwise / Norm | 60.587 | 1.3% | 3 |
| Attention | 18.442 | 0.4% | 5 |
| **合计** | **4519.965** | 100.0% | 13 |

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


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**13**

### 在 max_bs=13 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4657.319 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **89320.0** |
| prefill tokens/s(单 prefill worker) | 89320.0 |
| seq/s(请求速率) | 22.330 |
| seq/s/gpu | 2.7910 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.791 |

### 在 max_bs=13 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 6.15 |
| 激活 activations | 19.16 |
| NCCL / 其他       | 4.20 |
| **合计**          | **59.45** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=13 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=13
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
| TTFT(单请求 prefill) | 4657.319 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4190.303 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 139.431 ms |
| MFU(Σ sol_math / 每步实测) | 99.08% |
| MBU(Σ sol_mem / 每步实测)  | 3.30% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 6.15 |
| 激活 activations  | 19.16 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.45** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2466.931 | 58.3% | 1 |
| GEMM | 993.625 | 23.5% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 622.675 | 14.7% | 1 |
| Attention | 107.072 | 2.5% | 5 |
| Elementwise / Norm | 38.728 | 0.9% | 3 |
| **合计** | **4229.031** | 100.0% | 13 |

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


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3873.389 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **528736.0** |
| prefill tokens/s(单 prefill worker) | 528736.0 |
| seq/s(请求速率) | 132.184 |
| seq/s/gpu | 16.5230 |
| tokens/s/gpu(SDK 口径,仅首 token) | 16.523 |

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
| TTFT(单请求 prefill) | 3873.389 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 16.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3648.372 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 242.513 ms |
| MFU(Σ sol_math / 每步实测) | 97.31% |
| MBU(Σ sol_mem / 每步实测)  | 6.47% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3111.435 | 83.0% | 1 |
| MoE 计算 | 357.132 | 9.5% | 1 |
| GEMM | 152.102 | 4.1% | 3 |
| Elementwise / Norm | 97.714 | 2.6% | 3 |
| Attention | 31.001 | 0.8% | 5 |
| **合计** | **3749.384** | 100.0% | 13 |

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


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**23**

### 在 max_bs=23 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2244.807 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **327868.0** |
| prefill tokens/s(单 prefill worker) | 327868.0 |
| seq/s(请求速率) | 81.967 |
| seq/s/gpu | 10.2460 |
| tokens/s/gpu(SDK 口径,仅首 token) | 10.246 |

### 在 max_bs=23 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 10.88 |
| 激活 activations | 33.90 |
| NCCL / 其他       | 4.20 |
| **合计**          | **78.92** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=23 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=23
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
| TTFT(单请求 prefill) | 2244.807 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 10.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2045.262 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 294.816 ms |
| MFU(Σ sol_math / 每步实测) | 95.96% |
| MBU(Σ sol_mem / 每步实测)  | 13.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 10.88 |
| 激活 activations  | 33.90 |
| NCCL / 其他        | 4.20 |
| **合计**           | **78.92** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1100.703 | 51.6% | 1 |
| MoE 计算 | 653.141 | 30.6% | 1 |
| GEMM | 265.361 | 12.5% | 3 |
| Elementwise / Norm | 83.859 | 3.9% | 3 |
| Attention | 28.348 | 1.3% | 5 |
| **合计** | **2131.413** | 100.0% | 13 |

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


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4968.495 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **57964.0** |
| prefill tokens/s(单 prefill worker) | 57964.0 |
| seq/s(请求速率) | 14.491 |
| seq/s/gpu | 1.8110 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.811 |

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
| TTFT(单请求 prefill) | 4968.495 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4726.833 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 214.142 ms |
| MFU(Σ sol_math / 每步实测) | 98.30% |
| MBU(Σ sol_mem / 每步实测)  | 4.45% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4034.595 | 83.9% | 1 |
| MoE 计算 | 460.411 | 9.6% | 1 |
| GEMM | 191.861 | 4.0% | 3 |
| Elementwise / Norm | 81.792 | 1.7% | 3 |
| Attention | 39.966 | 0.8% | 5 |
| **合计** | **4808.626** | 100.0% | 13 |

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


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**13**

### 在 max_bs=13 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4657.319 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **89320.0** |
| prefill tokens/s(单 prefill worker) | 89320.0 |
| seq/s(请求速率) | 22.330 |
| seq/s/gpu | 2.7910 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.791 |

### 在 max_bs=13 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 6.15 |
| 激活 activations | 19.16 |
| NCCL / 其他       | 4.20 |
| **合计**          | **59.45** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=13 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=13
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
| TTFT(单请求 prefill) | 4657.319 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4190.303 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 139.431 ms |
| MFU(Σ sol_math / 每步实测) | 99.08% |
| MBU(Σ sol_mem / 每步实测)  | 3.30% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 6.15 |
| 激活 activations  | 19.16 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.45** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2466.931 | 58.3% | 1 |
| GEMM | 993.625 | 23.5% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 622.675 | 14.7% | 1 |
| Attention | 107.072 | 2.5% | 5 |
| Elementwise / Norm | 38.728 | 0.9% | 3 |
| **合计** | **4229.031** | 100.0% | 13 |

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


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**20**

### 在 max_bs=20 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4937.305 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **64812.0** |
| prefill tokens/s(单 prefill worker) | 64812.0 |
| seq/s(请求速率) | 16.203 |
| seq/s/gpu | 4.0510 |
| tokens/s/gpu(SDK 口径,仅首 token) | 4.051 |

### 在 max_bs=20 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 32.09 |
| KV cache         | 9.46 |
| 激活 activations | 29.48 |
| NCCL / 其他       | 4.20 |
| **合计**          | **75.23** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=20 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=1, BS=20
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
| TTFT(单请求 prefill) | 4937.305 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 4.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4538.491 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 396.290 ms |
| MFU(Σ sol_math / 每步实测) | 96.70% |
| MBU(Σ sol_mem / 每步实测)  | 8.44% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 32.09 |
| KV cache          | 9.46 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.23** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3484.010 | 74.2% | 1 |
| MoE 计算 | 702.126 | 15.0% | 1 |
| GEMM | 293.744 | 6.3% | 3 |
| Elementwise / Norm | 152.678 | 3.3% | 3 |
| Attention | 60.949 | 1.3% | 5 |
| **合计** | **4693.508** | 100.0% | 13 |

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


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**28**

### 在 max_bs=28 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4613.495 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1553704.0** |
| prefill tokens/s(单 prefill worker) | 1553704.0 |
| seq/s(请求速率) | 388.426 |
| seq/s/gpu | 6.0690 |
| tokens/s/gpu(SDK 口径,仅首 token) | 6.069 |

### 在 max_bs=28 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 13.25 |
| 激活 activations | 41.27 |
| NCCL / 其他       | 4.20 |
| **合计**          | **63.23** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=28 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=28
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
| TTFT(单请求 prefill) | 4613.495 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 6.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3914.885 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 351.990 ms |
| MFU(Σ sol_math / 每步实测) | 96.49% |
| MBU(Σ sol_mem / 每步实测)  | 8.68% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 13.25 |
| 激活 activations  | 41.27 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.23** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1601.592 | 39.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1507.026 | 37.1% | 1 |
| GEMM | 667.240 | 16.4% | 3 |
| Elementwise / Norm | 142.500 | 3.5% | 3 |
| Attention | 139.027 | 3.4% | 5 |
| **合计** | **4057.385** | 100.0% | 13 |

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


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 919.821 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 892.393 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 71.934 ms |
| MFU(Σ sol_math / 每步实测) | 98.60% |
| MBU(Σ sol_mem / 每步实测)  | 7.95% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 769.498 | 85.0% | 1 |
| MoE 计算 | 84.977 | 9.4% | 1 |
| GEMM | 34.781 | 3.8% | 3 |
| Elementwise / Norm | 12.117 | 1.3% | 3 |
| Attention | 3.689 | 0.4% | 5 |
| **合计** | **905.063** | 100.0% | 13 |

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


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**53**

### 在 max_bs=53 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4935.764 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **2748916.0** |
| prefill tokens/s(单 prefill worker) | 2748916.0 |
| seq/s(请求速率) | 687.229 |
| seq/s/gpu | 10.7380 |
| tokens/s/gpu(SDK 口径,仅首 token) | 10.738 |

### 在 max_bs=53 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 25.08 |
| 激活 activations | 78.12 |
| NCCL / 其他       | 4.20 |
| **合计**          | **111.90** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=53 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=53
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
| TTFT(单请求 prefill) | 4935.764 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 10.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4122.661 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 469.358 ms |
| MFU(Σ sol_math / 每步实测) | 95.59% |
| MBU(Σ sol_mem / 每步实测)  | 10.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 25.08 |
| 激活 activations  | 78.12 |
| NCCL / 其他        | 4.20 |
| **合计**           | **111.90** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1793.383 | 41.6% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1426.359 | 33.1% | 1 |
| GEMM | 747.243 | 17.3% | 3 |
| Elementwise / Norm | 190.399 | 4.4% | 3 |
| Attention | 155.676 | 3.6% | 5 |
| **合计** | **4313.060** | 100.0% | 13 |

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


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**51**

### 在 max_bs=51 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4914.851 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **332056.0** |
| prefill tokens/s(单 prefill worker) | 332056.0 |
| seq/s(请求速率) | 83.014 |
| seq/s/gpu | 10.3770 |
| tokens/s/gpu(SDK 口径,仅首 token) | 10.377 |

### 在 max_bs=51 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 24.13 |
| 激活 activations | 75.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **133.44** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=51 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=51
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
| TTFT(单请求 prefill) | 4914.851 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 10.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4533.638 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 448.403 ms |
| MFU(Σ sol_math / 每步实测) | 97.22% |
| MBU(Σ sol_mem / 每步实测)  | 9.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 24.13 |
| 激活 activations  | 75.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **133.44** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2439.179 | 52.3% | 1 |
| MoE 计算 | 1448.269 | 31.1% | 1 |
| GEMM | 583.331 | 12.5% | 3 |
| Elementwise / Norm | 129.777 | 2.8% | 3 |
| Attention | 62.859 | 1.3% | 5 |
| **合计** | **4663.414** | 100.0% | 13 |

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
| 实测 TTFT | 2369.991 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **864140.0** |
| prefill tokens/s(单 prefill worker) | 864140.0 |
| seq/s(请求速率) | 216.035 |
| seq/s/gpu | 27.0040 |
| tokens/s/gpu(SDK 口径,仅首 token) | 27.004 |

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
| TTFT(单请求 prefill) | 2369.991 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 27.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2131.462 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 242.513 ms |
| MFU(Σ sol_math / 每步实测) | 95.53% |
| MBU(Σ sol_mem / 每步实测)  | 10.87% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1530.927 | 68.6% | 1 |
| MoE 计算 | 399.432 | 17.9% | 1 |
| GEMM | 168.552 | 7.6% | 3 |
| Elementwise / Norm | 97.714 | 4.4% | 3 |
| Attention | 34.673 | 1.6% | 5 |
| **合计** | **2231.299** | 100.0% | 13 |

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
| 实测 TTFT | 2297.178 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **7132228.0** |
| prefill tokens/s(单 prefill worker) | 7132228.0 |
| seq/s(请求速率) | 1783.057 |
| seq/s/gpu | 27.8600 |
| tokens/s/gpu(SDK 口径,仅首 token) | 27.860 |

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
| TTFT(单请求 prefill) | 2297.178 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 27.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2071.409 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 240.785 ms |
| MFU(Σ sol_math / 每步实测) | 95.35% |
| MBU(Σ sol_mem / 每步实测)  | 11.08% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1530.927 | 70.5% | 1 |
| MoE 计算 | 359.489 | 16.5% | 1 |
| GEMM | 153.019 | 7.0% | 3 |
| Elementwise / Norm | 97.714 | 4.5% | 3 |
| Attention | 31.206 | 1.4% | 5 |
| **合计** | **2172.355** | 100.0% | 13 |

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
| 实测 TTFT | 2130.748 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **7689320.0** |
| prefill tokens/s(单 prefill worker) | 7689320.0 |
| seq/s(请求速率) | 1922.330 |
| seq/s/gpu | 30.0360 |
| tokens/s/gpu(SDK 口径,仅首 token) | 30.036 |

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
| TTFT(单请求 prefill) | 2130.748 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 30.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1904.979 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 240.785 ms |
| MFU(Σ sol_math / 每步实测) | 94.97% |
| MBU(Σ sol_mem / 每步实测)  | 12.00% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1530.927 | 76.3% | 1 |
| MoE 计算 | 239.659 | 11.9% | 1 |
| GEMM | 106.418 | 5.3% | 3 |
| Elementwise / Norm | 97.714 | 4.9% | 3 |
| Attention | 31.206 | 1.6% | 5 |
| **合计** | **2005.925** | 100.0% | 13 |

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

| 指标 | h20 | gb200 | b200_sxm | b300_sxm | ascend_950pr | h20_96gb | h100_sxm | h800_sxm | mi355x | h200_sxm | gb300 | rtx5090 | rtx4090_48gb | l20 | ppu_m530 | mi308x | rtx_pro_6000 | ppu_m890l | rtx4090 | rtx_pro_5000 | ppu_m890p | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 185 GiB | 180 GiB | 288 GiB | 128 GiB | 96 GiB | 80 GiB | 80 GiB | 288 GiB | 141 GiB | 278 GiB | 32 GiB | 48 GiB | 48 GiB | 64 GiB | 192 GiB | 96 GiB | 96 GiB | 24 GiB | 72 GiB | 144 GiB | gb200=1.31×, b200_sxm=1.28×, b300_sxm=2.04×, ascend_950pr=0.91×, h20_96gb=0.68×, h100_sxm=0.57×, h800_sxm=0.57×, mi355x=2.04×, h200_sxm=1.00×, gb300=1.97×, rtx5090=0.23×, rtx4090_48gb=0.34×, l20=0.34×, ppu_m530=0.45×, mi308x=1.36×, rtx_pro_6000=0.68×, ppu_m890l=0.68×, rtx4090=0.17×, rtx_pro_5000=0.51×, ppu_m890p=1.02× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 1.6 TB/s | 4.1 TB/s | 3.4 TB/s | 3.4 TB/s | 8.0 TB/s | 4.8 TB/s | 8.0 TB/s | 1.8 TB/s | 1.0 TB/s | 0.9 TB/s | 2.4 TB/s | 5.3 TB/s | 1.6 TB/s | 3.4 TB/s | 1.0 TB/s | 1.3 TB/s | 3.4 TB/s | gb200=1.95×, b200_sxm=1.95×, b300_sxm=1.95×, ascend_950pr=0.39×, h20_96gb=1.00×, h100_sxm=0.82×, h800_sxm=0.82×, mi355x=1.95×, h200_sxm=1.17×, gb300=1.95×, rtx5090=0.44×, rtx4090_48gb=0.25×, l20=0.21×, ppu_m530=0.59×, mi308x=1.29×, rtx_pro_6000=0.39×, ppu_m890l=0.83×, rtx4090=0.25×, rtx_pro_5000=0.33×, ppu_m890p=0.83× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 425 TFLOPS | 148 TFLOPS | 989 TFLOPS | 989 TFLOPS | 2517 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 419 TFLOPS | 330 TFLOPS | 239 TFLOPS | 246 TFLOPS | 203 TFLOPS | 468 TFLOPS | 383 TFLOPS | 330 TFLOPS | 274 TFLOPS | 415 TFLOPS | gb200=16.89×, b200_sxm=15.20×, b300_sxm=15.20×, ascend_950pr=2.87×, h20_96gb=1.00×, h100_sxm=6.68×, h800_sxm=6.68×, mi355x=17.00×, h200_sxm=6.68×, gb300=16.89×, rtx5090=2.83×, rtx4090_48gb=2.23×, l20=1.61×, ppu_m530=1.66×, mi308x=1.37×, rtx_pro_6000=3.16×, ppu_m890l=2.59×, rtx4090=2.23×, rtx_pro_5000=1.85×, ppu_m890p=2.80× |
| FP8 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 800 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 1979 TFLOPS | 5033 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 838 TFLOPS | 661 TFLOPS | 478 TFLOPS | 491 TFLOPS | 406 TFLOPS | 1000 TFLOPS | 766 TFLOPS | 661 TFLOPS | 549 TFLOPS | 830 TFLOPS | gb200=16.89×, b200_sxm=15.20×, b300_sxm=15.20×, ascend_950pr=2.70×, h20_96gb=1.00×, h100_sxm=6.68×, h800_sxm=6.69×, mi355x=17.00×, h200_sxm=6.68×, gb300=16.89×, rtx5090=2.83×, rtx4090_48gb=2.23×, l20=1.61×, ppu_m530=1.66×, mi308x=1.37×, rtx_pro_6000=3.38×, ppu_m890l=2.59×, rtx4090=2.23×, rtx_pro_5000=1.85×, ppu_m890p=2.80× |
| FP4 TFLOPS | — | 10000 TFLOPS | 9000 TFLOPS | 13125 TFLOPS | 1600 TFLOPS | — | — | — | 10066 TFLOPS | — | 15000 TFLOPS | 1678 TFLOPS | — | — | 982 TFLOPS | — | 2000 TFLOPS | 1532 TFLOPS | — | 1098 TFLOPS | 1660 TFLOPS | gb200=—, b200_sxm=—, b300_sxm=—, ascend_950pr=—, h20_96gb=—, h100_sxm=—, h800_sxm=—, mi355x=—, h200_sxm=—, gb300=—, rtx5090=—, rtx4090_48gb=—, l20=—, ppu_m530=—, mi308x=—, rtx_pro_6000=—, ppu_m890l=—, rtx4090=—, rtx_pro_5000=—, ppu_m890p=— |
| TDP | 400 W | 1200 W | 1000 W | 1400 W | 600 W | 500 W | 700 W | 700 W | 750 W | 700 W | 1400 W | 575 W | 450 W | 275 W | 450 W | 650 W | 600 W | 850 W | 450 W | 250 W | 1000 W | gb200=3.00×, b200_sxm=2.50×, b300_sxm=3.50×, ascend_950pr=1.50×, h20_96gb=1.25×, h100_sxm=1.75×, h800_sxm=1.75×, mi355x=1.88×, h200_sxm=1.75×, gb300=3.50×, rtx5090=1.44×, rtx4090_48gb=1.12×, l20=0.69×, ppu_m530=1.12×, mi308x=1.62×, rtx_pro_6000=1.50×, ppu_m890l=2.12×, rtx4090=1.12×, rtx_pro_5000=0.62×, ppu_m890p=2.50× |
| SM 架构版本 | 90 | 100 | 100 | 103 | 0 | 90 | 90 | 90 | 0 | 90 | 103 | 100 | 89 | 89 | 0 | 0 | 100 | 0 | 89 | 100 | 0 | — |
| 每节点 GPU 数 | 8 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 64 | 8 | 8 | 64 | 8 | 8 | 64 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 150 GB/s | 450 GB/s | 450 GB/s | 200 GB/s | 538 GB/s | 450 GB/s | 900 GB/s | 48 GB/s | 28 GB/s | 25 GB/s | 400 GB/s | 448 GB/s | 48 GB/s | 800 GB/s | 28 GB/s | 48 GB/s | 800 GB/s | gb200=2.00×, b200_sxm=2.00×, b300_sxm=2.00×, ascend_950pr=0.33×, h20_96gb=1.00×, h100_sxm=1.00×, h800_sxm=0.44×, mi355x=1.19×, h200_sxm=1.00×, gb300=2.00×, rtx5090=0.11×, rtx4090_48gb=0.06×, l20=0.06×, ppu_m530=0.89×, mi308x=1.00×, rtx_pro_6000=0.11×, ppu_m890l=1.78×, rtx4090=0.06×, rtx_pro_5000=0.11×, ppu_m890p=1.78× |
| 节点间单 GPU 带宽 | 50 GB/s | 900 GB/s | 100 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | gb200=18.00×, b200_sxm=2.00×, b300_sxm=2.00×, ascend_950pr=1.00×, h20_96gb=1.00×, h100_sxm=1.00×, h800_sxm=1.00×, mi355x=1.00×, h200_sxm=1.00×, gb300=18.00×, rtx5090=1.00×, rtx4090_48gb=1.00×, l20=1.00×, ppu_m530=8.00×, mi308x=1.00×, rtx_pro_6000=1.00×, ppu_m890l=16.00×, rtx4090=1.00×, rtx_pro_5000=1.00×, ppu_m890p=16.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | pcie | pcie | pcie | icn_switch | fullmesh | pcie | icn_switch | pcie | pcie | icn_switch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | gb200=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, ascend_950pr=1.00×, h20_96gb=1.00×, h100_sxm=1.00×, h800_sxm=1.00×, mi355x=1.00×, h200_sxm=1.00×, gb300=1.00×, rtx5090=1.00×, rtx4090_48gb=0.50×, l20=0.50×, ppu_m530=2.00×, mi308x=1.00×, rtx_pro_6000=1.00×, ppu_m890l=2.00×, rtx4090=0.50×, rtx_pro_5000=1.00×, ppu_m890p=2.00× |

## 端到端对比

| 指标 | h20 | gb200 | b200_sxm | b300_sxm | ascend_950pr | h20_96gb | h100_sxm | h800_sxm | mi355x | h200_sxm | gb300 | rtx5090 | rtx4090_48gb | l20 | ppu_m530 | mi308x | rtx_pro_6000 | ppu_m890l | rtx4090 | rtx_pro_5000 | ppu_m890p | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **11** | **10** | **11** | **1** | **1** | **2** | **2** | **8** | **4** | **12** | **1** | **1** | **1** | **1** | **1** | **1** | **2** | **1** | **1** | **3** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 704 | 80 | 88 | 4 | 8 | 16 | 16 | 64 | 32 | 768 | 8 | 8 | 8 | 64 | 8 | 8 | 128 | 8 | 8 | 192 | — |
| TTFT | 5172.679 ms | 4659.920 ms | 4479.116 ms | 4687.163 ms | 2828.984 ms | 5172.679 ms | 2252.207 ms | 3207.544 ms | 4958.424 ms | 4464.721 ms | 4833.791 ms | 4951.075 ms | 8381.884 ms | 9951.100 ms | 2709.300 ms | 3960.244 ms | 4748.161 ms | 3356.929 ms | 8381.884 ms | 5659.972 ms | 4703.054 ms | gb200=0.90×, b200_sxm=0.87×, b300_sxm=0.91×, ascend_950pr=0.55×, h20_96gb=1.00×, h100_sxm=0.44×, h800_sxm=0.62×, mi355x=0.96×, h200_sxm=0.86×, gb300=0.93×, rtx5090=0.96×, rtx4090_48gb=1.62×, l20=1.92×, ppu_m530=0.52×, mi308x=0.77×, rtx_pro_6000=0.92×, ppu_m890l=0.65×, rtx4090=1.62×, rtx_pro_5000=1.09×, ppu_m890p=0.91×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | gb200=—, b200_sxm=—, b300_sxm=—, ascend_950pr=—, h20_96gb=—, h100_sxm=—, h800_sxm=—, mi355x=—, h200_sxm=—, gb300=—, rtx5090=—, rtx4090_48gb=—, l20=—, ppu_m530=—, mi308x=—, rtx_pro_6000=—, ppu_m890l=—, rtx4090=—, rtx_pro_5000=—, ppu_m890p=—  (越低越好) |
| tokens/s/gpu | 0.193 | 2.361 | 2.233 | 2.347 | 0.353 | 0.193 | 0.888 | 0.624 | 1.613 | 0.896 | 2.483 | 0.202 | 0.119 | 0.100 | 0.369 | 0.253 | 0.211 | 0.596 | 0.119 | 0.177 | 0.638 | gb200=12.23×, b200_sxm=11.57×, b300_sxm=12.16×, ascend_950pr=1.83×, h20_96gb=1.00×, h100_sxm=4.60×, h800_sxm=3.23×, mi355x=8.36×, h200_sxm=4.64×, gb300=12.87×, rtx5090=1.05×, rtx4090_48gb=0.62×, l20=0.52×, ppu_m530=1.91×, mi308x=1.31×, rtx_pro_6000=1.09×, ppu_m890l=3.09×, rtx4090=0.62×, rtx_pro_5000=0.92×, ppu_m890p=3.31×  (越高越好) |
| Σ sol_math(SDK 口径) | 3040.357 ms | 3148.076 ms | 2967.406 ms | 3024.284 ms | 1986.796 ms | 3040.357 ms | 1561.212 ms | 2516.868 ms | 3865.379 ms | 3121.183 ms | 3184.507 ms | 4152.022 ms | 7337.004 ms | 8529.983 ms | 1397.478 ms | 2404.583 ms | 4061.197 ms | 1669.912 ms | 7337.004 ms | 4450.446 ms | 2361.006 ms | gb200=1.04×, b200_sxm=0.98×, b300_sxm=0.99×, ascend_950pr=0.65×, h20_96gb=1.00×, h100_sxm=0.51×, h800_sxm=0.83×, mi355x=1.27×, h200_sxm=1.03×, gb300=1.05×, rtx5090=1.37×, rtx4090_48gb=2.41×, l20=2.81×, ppu_m530=0.46×, mi308x=0.79×, rtx_pro_6000=1.34×, ppu_m890l=0.55×, rtx4090=2.41×, rtx_pro_5000=1.46×, ppu_m890p=0.78×  (越低越好) |
| Σ sol_mem(SDK 口径) | 88.704 ms | 330.910 ms | 302.596 ms | 332.638 ms | 170.977 ms | 88.704 ms | 207.898 ms | 207.898 ms | 242.513 ms | 283.750 ms | 360.951 ms | 143.203 ms | 360.799 ms | 420.932 ms | 101.643 ms | 68.620 ms | 161.406 ms | 142.434 ms | 360.799 ms | 191.790 ms | 213.120 ms | gb200=3.73×, b200_sxm=3.41×, b300_sxm=3.75×, ascend_950pr=1.93×, h20_96gb=1.00×, h100_sxm=2.34×, h800_sxm=2.34×, mi355x=2.73×, h200_sxm=3.20×, gb300=4.07×, rtx5090=1.61×, rtx4090_48gb=4.07×, l20=4.75×, ppu_m530=1.15×, mi308x=0.77×, rtx_pro_6000=1.82×, ppu_m890l=1.61×, rtx4090=4.07×, rtx_pro_5000=2.16×, ppu_m890p=2.40×  (越低越好) |
| MFU | 99.22 % | 95.78 % | 95.96 % | 95.66 % | 96.97 % | 99.22 % | 96.30 % | 97.67 % | 97.45 % | 97.46 % | 95.46 % | 98.71 % | 98.65 % | 98.66 % | 97.17 % | 99.24 % | 98.48 % | 96.67 % | 98.65 % | 98.39 % | 96.48 % | gb200=0.97×, b200_sxm=0.97×, b300_sxm=0.96×, ascend_950pr=0.98×, h20_96gb=1.00×, h100_sxm=0.97×, h800_sxm=0.98×, mi355x=0.98×, h200_sxm=0.98×, gb300=0.96×, rtx5090=0.99×, rtx4090_48gb=0.99×, l20=0.99×, ppu_m530=0.98×, mi308x=1.00×, rtx_pro_6000=0.99×, ppu_m890l=0.97×, rtx4090=0.99×, rtx_pro_5000=0.99×, ppu_m890p=0.97×  (越高越好) |
| MBU | 2.89 % | 10.07 % | 9.79 % | 10.52 % | 8.35 % | 2.89 % | 12.82 % | 8.07 % | 6.11 % | 8.86 % | 10.82 % | 3.40 % | 4.85 % | 4.87 % | 7.07 % | 2.83 % | 3.91 % | 8.25 % | 4.85 % | 4.24 % | 8.71 % | gb200=3.48×, b200_sxm=3.38×, b300_sxm=3.63×, ascend_950pr=2.88×, h20_96gb=1.00×, h100_sxm=4.43×, h800_sxm=2.79×, mi355x=2.11×, h200_sxm=3.06×, gb300=3.74×, rtx5090=1.18×, rtx4090_48gb=1.68×, l20=1.68×, ppu_m530=2.44×, mi308x=0.98×, rtx_pro_6000=1.35×, ppu_m890l=2.85×, rtx4090=1.68×, rtx_pro_5000=1.46×, ppu_m890p=3.01×  (越高越好) |
| 显存合计 / 容量 | 49.7 / 141 GiB (✅) | 180.0 / 185 GiB (✅) | 177.3 / 180 GiB (✅) | 192.9 / 288 GiB (✅) | 51.9 / 128 GiB (✅) | 49.7 / 96 GiB (✅) | 65.3 / 80 GiB (✅) | 65.3 / 80 GiB (✅) | 146.2 / 288 GiB (✅) | 96.4 / 141 GiB (✅) | 195.6 / 278 GiB (✅) | 37.2 / 32 GiB (❌ OOM) | 49.7 / 48 GiB (❌ OOM) | 49.7 / 48 GiB (❌ OOM) | 24.3 / 64 GiB (✅) | 49.7 / 192 GiB (✅) | 37.2 / 96 GiB (✅) | 39.9 / 96 GiB (✅) | 49.7 / 24 GiB (❌ OOM) | 37.2 / 72 GiB (✅) | 55.4 / 144 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | gb200 | b200_sxm | b300_sxm | ascend_950pr | h20_96gb | h100_sxm | h800_sxm | mi355x | h200_sxm | gb300 | rtx5090 | rtx4090_48gb | l20 | ppu_m530 | mi308x | rtx_pro_6000 | ppu_m890l | rtx4090 | rtx_pro_5000 | ppu_m890p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | max_bs=11  TPOT=4659.92ms  tok/s/gpu=4834432.0 | — | max_bs=10  TPOT=4479.12ms  tok/s/gpu=571552.0 | max_bs=11  TPOT=4687.16ms  tok/s/gpu=600800.0 | max_bs=1  TPOT=2828.98ms  tok/s/gpu=45248.0 | — | max_bs=2  TPOT=2252.21ms  tok/s/gpu=227328.0 | — | — | max_bs=2  TPOT=3207.54ms  tok/s/gpu=159616.0 | max_bs=8  TPOT=4958.42ms  tok/s/gpu=413024.0 | max_bs=4  TPOT=4464.72ms  tok/s/gpu=229344.0 | max_bs=12  TPOT=4833.79ms  tok/s/gpu=5084224.0 | — | — | — | max_bs=1  TPOT=2709.30ms  tok/s/gpu=755904.0 | max_bs=1  TPOT=3960.24ms  tok/s/gpu=64640.0 | max_bs=1  TPOT=4748.16ms  tok/s/gpu=53920.0 | max_bs=2  TPOT=3356.93ms  tok/s/gpu=1220160.0 | — | — | max_bs=3  TPOT=4703.05ms  tok/s/gpu=1306400.0 |

## 大类耗时对比

| 算子大类 | h20 | gb200 | b200_sxm | b300_sxm | ascend_950pr | h20_96gb | h100_sxm | h800_sxm | mi355x | h200_sxm | gb300 | rtx5090 | rtx4090_48gb | l20 | ppu_m530 | mi308x | rtx_pro_6000 | ppu_m890l | rtx4090 | rtx_pro_5000 | ppu_m890p | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 383.662 ms | 2104.560 ms | 1913.349 ms | 2104.560 ms | 1394.348 ms | 383.662 ms | 766.084 ms | 1722.138 ms | 3111.435 ms | 1530.927 ms | 2295.771 ms | 3586.445 ms | 6147.305 ms | 6884.833 ms | 431.465 ms | 467.682 ms | 3586.445 ms | 431.465 ms | 6147.305 ms | 3586.445 ms | 646.577 ms | +1720.898 ms | 5.49× |
| MoE 计算 | 1518.111 ms | 494.297 ms | 499.290 ms | 376.607 ms | 280.851 ms | 1518.111 ms | 454.359 ms | 454.129 ms | 357.132 ms | 908.718 ms | 359.489 ms | 267.796 ms | 679.820 ms | 940.086 ms | 457.598 ms | 1106.800 ms | 224.680 ms | 586.633 ms | 679.820 ms | 409.254 ms | 812.098 ms | -1023.814 ms | 0.33× |
| GEMM | 611.462 ms | 210.396 ms | 210.687 ms | 164.628 ms | 117.534 ms | 611.462 ms | 184.608 ms | 184.519 ms | 152.102 ms | 366.011 ms | 159.622 ms | 111.590 ms | 277.572 ms | 380.986 ms | 190.640 ms | 445.795 ms | 95.706 ms | 244.430 ms | 277.572 ms | 170.543 ms | 338.374 ms | -401.065 ms | 0.34× |
| Attention | 527.122 ms | 343.262 ms | 346.729 ms | 381.402 ms | 195.035 ms | 527.122 ms | 157.764 ms | 157.684 ms | 248.008 ms | 315.527 ms | 374.468 ms | 186.191 ms | 236.049 ms | 326.419 ms | 317.776 ms | 384.306 ms | 156.028 ms | 407.384 ms | 236.049 ms | 284.204 ms | 563.957 ms | -183.860 ms | 0.65× |
| Elementwise / Norm | 23.833 ms | 134.357 ms | 122.143 ms | 134.357 ms | 61.071 ms | 23.833 ms | 58.337 ms | 58.337 ms | 97.714 ms | 81.428 ms | 146.571 ms | 54.286 ms | 96.939 ms | 113.095 ms | 40.714 ms | 18.437 ms | 61.186 ms | 57.479 ms | 96.939 ms | 72.704 ms | 86.218 ms | +110.524 ms | 5.64× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.2**,`gb200` = **2.4**,后者高 **12.23×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `gb200` ms(占比) |
|---|---|---|
| MoE 计算 | 1518.111  (49.5%) | 494.297  (15.0%) |
| GEMM | 611.462  (20.0%) | 210.396  (6.4%) |
| Attention | 527.122  (17.2%) | 343.262  (10.4%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 383.662  (12.5%) | 2104.560  (64.0%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **1518.11 ms**,占 50%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`gb200` = 5.000e+15(差 **16.89×**)。  若 `h20` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 89.87 ms(省 1428.24 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **611.46 ms**,占 20%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`gb200` = 5.000e+15(差 **16.89×**)。  若 `h20` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 36.20 ms(省 575.26 ms),TTFT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **527.12 ms**,占 17%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`gb200` = 5.000e+15(差 **16.89×**)。  若 `h20` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 31.21 ms(省 495.92 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 5172.679 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3040.357 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 88.704 ms |
| MFU(Σ sol_math / 每步实测) | 99.22% |
| MBU(Σ sol_mem / 每步实测)  | 2.89% |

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
| MoE 计算 | 1518.111 | 49.5% | 1 |
| GEMM | 611.462 | 20.0% | 3 |
| Attention | 527.122 | 17.2% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 383.662 | 12.5% | 1 |
| Elementwise / Norm | 23.833 | 0.8% | 3 |
| **合计** | **3064.189** | 100.0% | 13 |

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

- **最大 prefill batch size**:**11**

### 在 max_bs=11 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4659.920 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **4834432.0** |
| prefill tokens/s(单 prefill worker) | 4834432.0 |
| seq/s(请求速率) | 151.076 |
| seq/s/gpu | 2.3610 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.361 |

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
| TTFT(单请求 prefill) | 4659.920 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3148.076 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 330.910 ms |
| MFU(Σ sol_math / 每步实测) | 95.78% |
| MBU(Σ sol_mem / 每步实测)  | 10.07% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2104.560 | 64.0% | 1 |
| MoE 计算 | 494.297 | 15.0% | 1 |
| Attention | 343.262 | 10.4% | 5 |
| GEMM | 210.396 | 6.4% | 3 |
| Elementwise / Norm | 134.357 | 4.1% | 3 |
| **合计** | **3286.872** | 100.0% | 13 |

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


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**10**

### 在 max_bs=10 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4479.116 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **571552.0** |
| prefill tokens/s(单 prefill worker) | 571552.0 |
| seq/s(请求速率) | 17.861 |
| seq/s/gpu | 2.2330 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.233 |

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
| TTFT(单请求 prefill) | 4479.116 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2967.406 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 302.596 ms |
| MFU(Σ sol_math / 每步实测) | 95.96% |
| MBU(Σ sol_mem / 每步实测)  | 9.79% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1913.349 | 61.9% | 1 |
| MoE 计算 | 499.290 | 16.1% | 1 |
| Attention | 346.729 | 11.2% | 5 |
| GEMM | 210.687 | 6.8% | 3 |
| Elementwise / Norm | 122.143 | 4.0% | 3 |
| **合计** | **3092.198** | 100.0% | 13 |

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

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**11**

### 在 max_bs=11 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4687.163 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **600800.0** |
| prefill tokens/s(单 prefill worker) | 600800.0 |
| seq/s(请求速率) | 18.775 |
| seq/s/gpu | 2.3470 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.347 |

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
| TTFT(单请求 prefill) | 4687.163 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3024.284 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 332.638 ms |
| MFU(Σ sol_math / 每步实测) | 95.66% |
| MBU(Σ sol_mem / 每步实测)  | 10.52% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2104.560 | 66.6% | 1 |
| Attention | 381.402 | 12.1% | 5 |
| MoE 计算 | 376.607 | 11.9% | 1 |
| GEMM | 164.628 | 5.2% | 3 |
| Elementwise / Norm | 134.357 | 4.2% | 3 |
| **合计** | **3161.555** | 100.0% | 13 |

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


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2828.984 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **45248.0** |
| prefill tokens/s(单 prefill worker) | 45248.0 |
| seq/s(请求速率) | 1.414 |
| seq/s/gpu | 0.3530 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.353 |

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
| TTFT(单请求 prefill) | 2828.984 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1986.796 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 170.977 ms |
| MFU(Σ sol_math / 每步实测) | 96.97% |
| MBU(Σ sol_mem / 每步实测)  | 8.35% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1394.348 | 68.1% | 1 |
| MoE 计算 | 280.851 | 13.7% | 1 |
| Attention | 195.035 | 9.5% | 5 |
| GEMM | 117.534 | 5.7% | 3 |
| Elementwise / Norm | 61.071 | 3.0% | 3 |
| **合计** | **2048.840** | 100.0% | 13 |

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


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 5172.679 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3040.357 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 88.704 ms |
| MFU(Σ sol_math / 每步实测) | 99.22% |
| MBU(Σ sol_mem / 每步实测)  | 2.89% |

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
| MoE 计算 | 1518.111 | 49.5% | 1 |
| GEMM | 611.462 | 20.0% | 3 |
| Attention | 527.122 | 17.2% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 383.662 | 12.5% | 1 |
| Elementwise / Norm | 23.833 | 0.8% | 3 |
| **合计** | **3064.189** | 100.0% | 13 |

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
| 实测 TTFT | 2252.207 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **227328.0** |
| prefill tokens/s(单 prefill worker) | 227328.0 |
| seq/s(请求速率) | 7.104 |
| seq/s/gpu | 0.8880 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.888 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 7.57 |
| 激活 activations | 23.58 |
| NCCL / 其他       | 4.20 |
| **合计**          | **65.29** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 2252.207 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1561.212 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 207.898 ms |
| MFU(Σ sol_math / 每步实测) | 96.30% |
| MBU(Σ sol_mem / 每步实测)  | 12.82% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 766.084 | 47.3% | 1 |
| MoE 计算 | 454.359 | 28.0% | 1 |
| GEMM | 184.608 | 11.4% | 3 |
| Attention | 157.764 | 9.7% | 5 |
| Elementwise / Norm | 58.337 | 3.6% | 3 |
| **合计** | **1621.151** | 100.0% | 13 |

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


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3207.544 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **159616.0** |
| prefill tokens/s(单 prefill worker) | 159616.0 |
| seq/s(请求速率) | 4.988 |
| seq/s/gpu | 0.6240 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.624 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 7.57 |
| 激活 activations | 23.58 |
| NCCL / 其他       | 4.20 |
| **合计**          | **65.29** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 3207.544 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2516.868 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 207.898 ms |
| MFU(Σ sol_math / 每步实测) | 97.67% |
| MBU(Σ sol_mem / 每步实测)  | 8.07% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1722.138 | 66.8% | 1 |
| MoE 计算 | 454.129 | 17.6% | 1 |
| GEMM | 184.519 | 7.2% | 3 |
| Attention | 157.684 | 6.1% | 5 |
| Elementwise / Norm | 58.337 | 2.3% | 3 |
| **合计** | **2576.807** | 100.0% | 13 |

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

- **最大 prefill batch size**:**8**

### 在 max_bs=8 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4958.424 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **413024.0** |
| prefill tokens/s(单 prefill worker) | 413024.0 |
| seq/s(请求速率) | 12.907 |
| seq/s/gpu | 1.6130 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.613 |

### 在 max_bs=8 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 30.27 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **146.19** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=8 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=8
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
| TTFT(单请求 prefill) | 4958.424 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3865.379 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 242.513 ms |
| MFU(Σ sol_math / 每步实测) | 97.45% |
| MBU(Σ sol_mem / 每步实测)  | 6.11% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 30.27 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.19** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3111.435 | 78.4% | 1 |
| MoE 计算 | 357.132 | 9.0% | 1 |
| Attention | 248.008 | 6.3% | 5 |
| GEMM | 152.102 | 3.8% | 3 |
| Elementwise / Norm | 97.714 | 2.5% | 3 |
| **合计** | **3966.391** | 100.0% | 13 |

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

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4464.721 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **229344.0** |
| prefill tokens/s(单 prefill worker) | 229344.0 |
| seq/s(请求速率) | 7.167 |
| seq/s/gpu | 0.8960 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.896 |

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
| TTFT(单请求 prefill) | 4464.721 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3121.183 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 283.750 ms |
| MFU(Σ sol_math / 每步实测) | 97.46% |
| MBU(Σ sol_mem / 每步实测)  | 8.86% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1530.927 | 47.8% | 1 |
| MoE 计算 | 908.718 | 28.4% | 1 |
| GEMM | 366.011 | 11.4% | 3 |
| Attention | 315.527 | 9.9% | 5 |
| Elementwise / Norm | 81.428 | 2.5% | 3 |
| **合计** | **3202.612** | 100.0% | 13 |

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


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**12**

### 在 max_bs=12 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4833.791 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **5084224.0** |
| prefill tokens/s(单 prefill worker) | 5084224.0 |
| seq/s(请求速率) | 158.882 |
| seq/s/gpu | 2.4830 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.483 |

### 在 max_bs=12 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 45.41 |
| 激活 activations | 141.50 |
| NCCL / 其他       | 4.20 |
| **合计**          | **195.62** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=12 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=12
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
| TTFT(单请求 prefill) | 4833.791 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3184.507 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 360.951 ms |
| MFU(Σ sol_math / 每步实测) | 95.46% |
| MBU(Σ sol_mem / 每步实测)  | 10.82% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2295.771 | 68.8% | 1 |
| Attention | 374.468 | 11.2% | 5 |
| MoE 计算 | 359.489 | 10.8% | 1 |
| GEMM | 159.622 | 4.8% | 3 |
| Elementwise / Norm | 146.571 | 4.4% | 3 |
| **合计** | **3335.920** | 100.0% | 13 |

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


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 4951.075 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4152.022 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 143.203 ms |
| MFU(Σ sol_math / 每步实测) | 98.71% |
| MBU(Σ sol_mem / 每步实测)  | 3.40% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **37.16** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3586.445 | 85.3% | 1 |
| MoE 计算 | 267.796 | 6.4% | 1 |
| Attention | 186.191 | 4.4% | 5 |
| GEMM | 111.590 | 2.7% | 3 |
| Elementwise / Norm | 54.286 | 1.3% | 3 |
| **合计** | **4206.308** | 100.0% | 13 |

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


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 8381.884 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7337.004 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 360.799 ms |
| MFU(Σ sol_math / 每步实测) | 98.65% |
| MBU(Σ sol_mem / 每步实测)  | 4.85% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **49.71** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6147.305 | 82.7% | 1 |
| MoE 计算 | 679.820 | 9.1% | 1 |
| GEMM | 277.572 | 3.7% | 3 |
| Attention | 236.049 | 3.2% | 5 |
| Elementwise / Norm | 96.939 | 1.3% | 3 |
| **合计** | **7437.685** | 100.0% | 13 |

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


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 9951.100 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8529.983 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 420.932 ms |
| MFU(Σ sol_math / 每步实测) | 98.66% |
| MBU(Σ sol_mem / 每步实测)  | 4.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **49.71** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6884.833 | 79.6% | 1 |
| MoE 计算 | 940.086 | 10.9% | 1 |
| GEMM | 380.986 | 4.4% | 3 |
| Attention | 326.419 | 3.8% | 5 |
| Elementwise / Norm | 113.095 | 1.3% | 3 |
| **合计** | **8645.419** | 100.0% | 13 |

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


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2709.300 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **755904.0** |
| prefill tokens/s(单 prefill worker) | 755904.0 |
| seq/s(请求速率) | 23.622 |
| seq/s/gpu | 0.3690 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.369 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 3.78 |
| 激活 activations | 11.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **24.28** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 2709.300 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1397.478 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 101.643 ms |
| MFU(Σ sol_math / 每步实测) | 97.17% |
| MBU(Σ sol_mem / 每步实测)  | 7.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **24.28** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 457.598 | 31.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 431.465 | 30.0% | 1 |
| Attention | 317.776 | 22.1% | 5 |
| GEMM | 190.640 | 13.3% | 3 |
| Elementwise / Norm | 40.714 | 2.8% | 3 |
| **合计** | **1438.193** | 100.0% | 13 |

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


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3960.244 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **64640.0** |
| prefill tokens/s(单 prefill worker) | 64640.0 |
| seq/s(请求速率) | 2.020 |
| seq/s/gpu | 0.2530 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.253 |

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
| TTFT(单请求 prefill) | 3960.244 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2404.583 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 68.620 ms |
| MFU(Σ sol_math / 每步实测) | 99.24% |
| MBU(Σ sol_mem / 每步实测)  | 2.83% |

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
| MoE 计算 | 1106.800 | 45.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 467.682 | 19.3% | 1 |
| GEMM | 445.795 | 18.4% | 3 |
| Attention | 384.306 | 15.9% | 5 |
| Elementwise / Norm | 18.437 | 0.8% | 3 |
| **合计** | **2423.020** | 100.0% | 13 |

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

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4748.161 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **53920.0** |
| prefill tokens/s(单 prefill worker) | 53920.0 |
| seq/s(请求速率) | 1.685 |
| seq/s/gpu | 0.2110 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.211 |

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
| TTFT(单请求 prefill) | 4748.161 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4061.197 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 161.406 ms |
| MFU(Σ sol_math / 每步实测) | 98.48% |
| MBU(Σ sol_mem / 每步实测)  | 3.91% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3586.445 | 87.0% | 1 |
| MoE 计算 | 224.680 | 5.4% | 1 |
| Attention | 156.028 | 3.8% | 5 |
| GEMM | 95.706 | 2.3% | 3 |
| Elementwise / Norm | 61.186 | 1.5% | 3 |
| **合计** | **4124.045** | 100.0% | 13 |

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


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3356.929 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1220160.0** |
| prefill tokens/s(单 prefill worker) | 1220160.0 |
| seq/s(请求速率) | 38.130 |
| seq/s/gpu | 0.5960 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.596 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 7.57 |
| 激活 activations | 23.58 |
| NCCL / 其他       | 4.20 |
| **合计**          | **39.86** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 3356.929 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1669.912 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 142.434 ms |
| MFU(Σ sol_math / 每步实测) | 96.67% |
| MBU(Σ sol_mem / 每步实测)  | 8.25% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **39.86** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 586.633 | 34.0% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 431.465 | 25.0% | 1 |
| Attention | 407.384 | 23.6% | 5 |
| GEMM | 244.430 | 14.2% | 3 |
| Elementwise / Norm | 57.479 | 3.3% | 3 |
| **合计** | **1727.391** | 100.0% | 13 |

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


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 8381.884 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7337.004 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 360.799 ms |
| MFU(Σ sol_math / 每步实测) | 98.65% |
| MBU(Σ sol_mem / 每步实测)  | 4.85% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6147.305 | 82.7% | 1 |
| MoE 计算 | 679.820 | 9.1% | 1 |
| GEMM | 277.572 | 3.7% | 3 |
| Attention | 236.049 | 3.2% | 5 |
| Elementwise / Norm | 96.939 | 1.3% | 3 |
| **合计** | **7437.685** | 100.0% | 13 |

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

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 5659.972 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4450.446 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 191.790 ms |
| MFU(Σ sol_math / 每步实测) | 98.39% |
| MBU(Σ sol_mem / 每步实测)  | 4.24% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3586.445 | 79.3% | 1 |
| MoE 计算 | 409.254 | 9.0% | 1 |
| Attention | 284.204 | 6.3% | 5 |
| GEMM | 170.543 | 3.8% | 3 |
| Elementwise / Norm | 72.704 | 1.6% | 3 |
| **合计** | **4523.151** | 100.0% | 13 |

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


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4703.054 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1306400.0** |
| prefill tokens/s(单 prefill worker) | 1306400.0 |
| seq/s(请求速率) | 40.825 |
| seq/s/gpu | 0.6380 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.638 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 11.35 |
| 激活 activations | 35.38 |
| NCCL / 其他       | 4.20 |
| **合计**          | **55.43** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4703.054 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2361.006 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 213.120 ms |
| MFU(Σ sol_math / 每步实测) | 96.48% |
| MBU(Σ sol_mem / 每步实测)  | 8.71% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 11.35 |
| 激活 activations  | 35.38 |
| NCCL / 其他        | 4.20 |
| **合计**           | **55.43** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 812.098 | 33.2% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 646.577 | 26.4% | 1 |
| Attention | 563.957 | 23.0% | 5 |
| GEMM | 338.374 | 13.8% | 3 |
| Elementwise / Norm | 86.218 | 3.5% | 3 |
| **合计** | **2447.225** | 100.0% | 13 |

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

# 系统对比总览

## 硬件规格对比

| 指标 | gb200 | b300_sxm | b200_sxm | h20_96gb | h20 | gb300 | h100_sxm | mi355x | ascend_950pr | l20 | rtx_pro_6000 | rtx_pro_5000 | h200_sxm | rtx4090 | rtx4090_48gb | h800_sxm | rtx5090 | ppu_m890l | ppu_m890p | ppu_m530 | mi308x | 对比(vs gb200) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 185 GiB | 288 GiB | 180 GiB | 96 GiB | 141 GiB | 278 GiB | 80 GiB | 288 GiB | 128 GiB | 48 GiB | 96 GiB | 72 GiB | 141 GiB | 24 GiB | 48 GiB | 80 GiB | 32 GiB | 96 GiB | 144 GiB | 64 GiB | 192 GiB | b300_sxm=1.56×, b200_sxm=0.97×, h20_96gb=0.52×, h20=0.76×, gb300=1.50×, h100_sxm=0.43×, mi355x=1.56×, ascend_950pr=0.69×, l20=0.26×, rtx_pro_6000=0.52×, rtx_pro_5000=0.39×, h200_sxm=0.76×, rtx4090=0.13×, rtx4090_48gb=0.26×, h800_sxm=0.43×, rtx5090=0.17×, ppu_m890l=0.52×, ppu_m890p=0.78×, ppu_m530=0.35×, mi308x=1.04× |
| HBM 带宽 | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 1.6 TB/s | 0.9 TB/s | 1.6 TB/s | 1.3 TB/s | 4.8 TB/s | 1.0 TB/s | 1.0 TB/s | 3.4 TB/s | 1.8 TB/s | 3.4 TB/s | 3.4 TB/s | 2.4 TB/s | 5.3 TB/s | b300_sxm=1.00×, b200_sxm=1.00×, h20_96gb=0.51×, h20=0.51×, gb300=1.00×, h100_sxm=0.42×, mi355x=1.00×, ascend_950pr=0.20×, l20=0.11×, rtx_pro_6000=0.20×, rtx_pro_5000=0.17×, h200_sxm=0.60×, rtx4090=0.13×, rtx4090_48gb=0.13×, h800_sxm=0.42×, rtx5090=0.23×, ppu_m890l=0.42×, ppu_m890p=0.42×, ppu_m530=0.30×, mi308x=0.66× |
| BF16/FP16 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 2517 TFLOPS | 425 TFLOPS | 239 TFLOPS | 468 TFLOPS | 274 TFLOPS | 989 TFLOPS | 330 TFLOPS | 330 TFLOPS | 989 TFLOPS | 419 TFLOPS | 383 TFLOPS | 415 TFLOPS | 246 TFLOPS | 203 TFLOPS | b300_sxm=0.90×, b200_sxm=0.90×, h20_96gb=0.06×, h20=0.06×, gb300=1.00×, h100_sxm=0.40×, mi355x=1.01×, ascend_950pr=0.17×, l20=0.10×, rtx_pro_6000=0.19×, rtx_pro_5000=0.11×, h200_sxm=0.40×, rtx4090=0.13×, rtx4090_48gb=0.13×, h800_sxm=0.40×, rtx5090=0.17×, ppu_m890l=0.15×, ppu_m890p=0.17×, ppu_m530=0.10×, mi308x=0.08× |
| FP8 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 5033 TFLOPS | 800 TFLOPS | 478 TFLOPS | 1000 TFLOPS | 549 TFLOPS | 1978 TFLOPS | 661 TFLOPS | 661 TFLOPS | 1979 TFLOPS | 838 TFLOPS | 766 TFLOPS | 830 TFLOPS | 491 TFLOPS | 406 TFLOPS | b300_sxm=0.90×, b200_sxm=0.90×, h20_96gb=0.06×, h20=0.06×, gb300=1.00×, h100_sxm=0.40×, mi355x=1.01×, ascend_950pr=0.16×, l20=0.10×, rtx_pro_6000=0.20×, rtx_pro_5000=0.11×, h200_sxm=0.40×, rtx4090=0.13×, rtx4090_48gb=0.13×, h800_sxm=0.40×, rtx5090=0.17×, ppu_m890l=0.15×, ppu_m890p=0.17×, ppu_m530=0.10×, mi308x=0.08× |
| FP4 TFLOPS | 10000 TFLOPS | 13125 TFLOPS | 9000 TFLOPS | — | — | 15000 TFLOPS | — | 10066 TFLOPS | 1600 TFLOPS | — | 2000 TFLOPS | 1098 TFLOPS | — | — | — | — | 1678 TFLOPS | 1532 TFLOPS | 1660 TFLOPS | 982 TFLOPS | — | b300_sxm=1.31×, b200_sxm=0.90×, h20_96gb=—, h20=—, gb300=1.50×, h100_sxm=—, mi355x=1.01×, ascend_950pr=0.16×, l20=—, rtx_pro_6000=0.20×, rtx_pro_5000=0.11×, h200_sxm=—, rtx4090=—, rtx4090_48gb=—, h800_sxm=—, rtx5090=0.17×, ppu_m890l=0.15×, ppu_m890p=0.17×, ppu_m530=0.10×, mi308x=— |
| TDP | 1200 W | 1400 W | 1000 W | 500 W | 400 W | 1400 W | 700 W | 750 W | 600 W | 275 W | 600 W | 250 W | 700 W | 450 W | 450 W | 700 W | 575 W | 850 W | 1000 W | 450 W | 650 W | b300_sxm=1.17×, b200_sxm=0.83×, h20_96gb=0.42×, h20=0.33×, gb300=1.17×, h100_sxm=0.58×, mi355x=0.62×, ascend_950pr=0.50×, l20=0.23×, rtx_pro_6000=0.50×, rtx_pro_5000=0.21×, h200_sxm=0.58×, rtx4090=0.38×, rtx4090_48gb=0.38×, h800_sxm=0.58×, rtx5090=0.48×, ppu_m890l=0.71×, ppu_m890p=0.83×, ppu_m530=0.38×, mi308x=0.54× |
| SM 架构版本 | 100 | 103 | 100 | 90 | 90 | 103 | 90 | 0 | 0 | 89 | 100 | 100 | 90 | 89 | 89 | 90 | 100 | 0 | 0 | 0 | 0 | — |
| 每节点 GPU 数 | 4 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 64 | 64 | 8 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 538 GB/s | 150 GB/s | 25 GB/s | 48 GB/s | 48 GB/s | 450 GB/s | 28 GB/s | 28 GB/s | 200 GB/s | 48 GB/s | 800 GB/s | 800 GB/s | 400 GB/s | 448 GB/s | b300_sxm=1.00×, b200_sxm=1.00×, h20_96gb=0.50×, h20=0.50×, gb300=1.00×, h100_sxm=0.50×, mi355x=0.60×, ascend_950pr=0.17×, l20=0.03×, rtx_pro_6000=0.05×, rtx_pro_5000=0.05×, h200_sxm=0.50×, rtx4090=0.03×, rtx4090_48gb=0.03×, h800_sxm=0.22×, rtx5090=0.05×, ppu_m890l=0.89×, ppu_m890p=0.89×, ppu_m530=0.44×, mi308x=0.50× |
| 节点间单 GPU 带宽 | 900 GB/s | 100 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 800 GB/s | 400 GB/s | 50 GB/s | b300_sxm=0.11×, b200_sxm=0.11×, h20_96gb=0.06×, h20=0.06×, gb300=1.00×, h100_sxm=0.06×, mi355x=0.06×, ascend_950pr=0.06×, l20=0.06×, rtx_pro_6000=0.06×, rtx_pro_5000=0.06×, h200_sxm=0.06×, rtx4090=0.06×, rtx4090_48gb=0.06×, h800_sxm=0.06×, rtx5090=0.06×, ppu_m890l=0.89×, ppu_m890p=0.89×, ppu_m530=0.44×, mi308x=0.06× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | fullmesh | pcie | pcie | pcie | nvswitch | pcie | pcie | nvswitch | pcie | icn_switch | icn_switch | icn_switch | fullmesh | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | b300_sxm=2.00×, b200_sxm=2.00×, h20_96gb=1.00×, h20=1.00×, gb300=1.00×, h100_sxm=1.00×, mi355x=1.00×, ascend_950pr=1.00×, l20=0.50×, rtx_pro_6000=1.00×, rtx_pro_5000=1.00×, h200_sxm=1.00×, rtx4090=0.50×, rtx4090_48gb=0.50×, h800_sxm=1.00×, rtx5090=1.00×, ppu_m890l=2.00×, ppu_m890p=2.00×, ppu_m530=2.00×, mi308x=1.00× |

## 端到端对比

| 指标 | gb200 | b300_sxm | b200_sxm | h20_96gb | h20 | gb300 | h100_sxm | mi355x | ascend_950pr | l20 | rtx_pro_6000 | rtx_pro_5000 | h200_sxm | rtx4090 | rtx4090_48gb | h800_sxm | rtx5090 | ppu_m890l | ppu_m890p | ppu_m530 | mi308x | 对比(vs gb200) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **4** | **4** | **4** | **1** | **1** | **4** | **1** | **3** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 256 | 32 | 32 | 8 | 8 | 256 | 8 | 24 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 64 | 64 | 8 | — |
| TTFT | 4637.600 ms | 4796.104 ms | 4970.460 ms | 15615.336 ms | 15615.336 ms | 4471.170 ms | 3041.024 ms | 4649.162 ms | 7607.014 ms | 23165.026 ms | 11055.299 ms | 14160.741 ms | 3021.799 ms | 19122.912 ms | 19122.912 ms | 3995.963 ms | 11762.817 ms | 5393.850 ms | 5015.640 ms | 8595.119 ms | 11762.303 ms | b300_sxm=1.03×, b200_sxm=1.07×, h20_96gb=3.37×, h20=3.37×, gb300=0.96×, h100_sxm=0.66×, mi355x=1.00×, ascend_950pr=1.64×, l20=5.00×, rtx_pro_6000=2.38×, rtx_pro_5000=3.05×, h200_sxm=0.65×, rtx4090=4.12×, rtx4090_48gb=4.12×, h800_sxm=0.86×, rtx5090=2.54×, ppu_m890l=1.16×, ppu_m890p=1.08×, ppu_m530=1.85×, mi308x=2.54×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | b300_sxm=—, b200_sxm=—, h20_96gb=—, h20=—, gb300=—, h100_sxm=—, mi355x=—, ascend_950pr=—, l20=—, rtx_pro_6000=—, rtx_pro_5000=—, h200_sxm=—, rtx4090=—, rtx4090_48gb=—, h800_sxm=—, rtx5090=—, ppu_m890l=—, ppu_m890p=—, ppu_m530=—, mi308x=—  (越低越好) |
| tokens/s/gpu | 0.863 | 0.834 | 0.805 | 0.064 | 0.064 | 0.895 | 0.329 | 0.645 | 0.131 | 0.043 | 0.090 | 0.071 | 0.331 | 0.052 | 0.052 | 0.250 | 0.085 | 0.185 | 0.199 | 0.116 | 0.085 | b300_sxm=0.97×, b200_sxm=0.93×, h20_96gb=0.07×, h20=0.07×, gb300=1.04×, h100_sxm=0.38×, mi355x=0.75×, ascend_950pr=0.15×, l20=0.05×, rtx_pro_6000=0.10×, rtx_pro_5000=0.08×, h200_sxm=0.38×, rtx4090=0.06×, rtx4090_48gb=0.06×, h800_sxm=0.29×, rtx5090=0.10×, ppu_m890l=0.21×, ppu_m890p=0.23×, ppu_m530=0.13×, mi308x=0.10×  (越高越好) |
| Σ sol_math(SDK 口径) | 2539.493 ms | 2477.201 ms | 2651.556 ms | 7133.717 ms | 7133.717 ms | 2373.063 ms | 1718.975 ms | 3085.350 ms | 4362.422 ms | 17711.563 ms | 8433.210 ms | 9468.061 ms | 1718.975 ms | 15144.866 ms | 15144.866 ms | 2674.552 ms | 8675.186 ms | 2077.296 ms | 1950.389 ms | 3429.269 ms | 5576.538 ms | b300_sxm=0.98×, b200_sxm=1.04×, h20_96gb=2.81×, h20=2.81×, gb300=0.93×, h100_sxm=0.68×, mi355x=1.21×, ascend_950pr=1.72×, l20=6.97×, rtx_pro_6000=3.32×, rtx_pro_5000=3.73×, h200_sxm=0.68×, rtx4090=5.96×, rtx4090_48gb=5.96×, h800_sxm=1.05×, rtx5090=3.42×, ppu_m890l=0.82×, ppu_m890p=0.77×, ppu_m530=1.35×, mi308x=2.20×  (越低越好) |
| Σ sol_mem(SDK 口径) | 240.785 ms | 242.513 ms | 242.513 ms | 169.868 ms | 169.868 ms | 240.785 ms | 207.898 ms | 182.429 ms | 321.185 ms | 806.085 ms | 311.897 ms | 370.609 ms | 145.095 ms | 690.930 ms | 690.930 ms | 207.898 ms | 276.722 ms | 142.434 ms | 142.434 ms | 201.782 ms | 131.407 ms | b300_sxm=1.01×, b200_sxm=1.01×, h20_96gb=0.71×, h20=0.71×, gb300=1.00×, h100_sxm=0.86×, mi355x=0.76×, ascend_950pr=1.33×, l20=3.35×, rtx_pro_6000=1.30×, rtx_pro_5000=1.54×, h200_sxm=0.60×, rtx4090=2.87×, rtx4090_48gb=2.87×, h800_sxm=0.86×, rtx5090=1.15×, ppu_m890l=0.59×, ppu_m890p=0.59×, ppu_m530=0.84×, mi308x=0.55×  (越低越好) |
| MFU | 96.18 % | 96.13 % | 96.37 % | 99.34 % | 99.34 % | 95.92 % | 96.63 % | 97.60 % | 97.24 % | 98.71 % | 98.53 % | 98.49 % | 97.69 % | 98.69 % | 98.69 % | 97.81 % | 98.76 % | 97.31 % | 97.14 % | 97.68 % | 99.34 % | b300_sxm=1.00×, b200_sxm=1.00×, h20_96gb=1.03×, h20=1.03×, gb300=1.00×, h100_sxm=1.00×, mi355x=1.01×, ascend_950pr=1.01×, l20=1.03×, rtx_pro_6000=1.02×, rtx_pro_5000=1.02×, h200_sxm=1.02×, rtx4090=1.03×, rtx4090_48gb=1.03×, h800_sxm=1.02×, rtx5090=1.03×, ppu_m890l=1.01×, ppu_m890p=1.01×, ppu_m530=1.02×, mi308x=1.03×  (越高越好) |
| MBU | 9.12 % | 9.41 % | 8.81 % | 2.37 % | 2.37 % | 9.73 % | 11.69 % | 5.77 % | 7.16 % | 4.49 % | 3.64 % | 3.86 % | 8.25 % | 4.50 % | 4.50 % | 7.60 % | 3.15 % | 6.67 % | 7.09 % | 5.75 % | 2.34 % | b300_sxm=1.03×, b200_sxm=0.97×, h20_96gb=0.26×, h20=0.26×, gb300=1.07×, h100_sxm=1.28×, mi355x=0.63×, ascend_950pr=0.79×, l20=0.49×, rtx_pro_6000=0.40×, rtx_pro_5000=0.42×, h200_sxm=0.90×, rtx4090=0.49×, rtx4090_48gb=0.49×, h800_sxm=0.83×, rtx5090=0.35×, ppu_m890l=0.73×, ppu_m890p=0.78×, ppu_m530=0.63×, mi308x=0.26×  (越高越好) |
| 显存合计 / 容量 | 133.3 / 185 GiB (✅) | 146.2 / 288 GiB (✅) | 146.2 / 180 GiB (✅) | 65.3 / 96 GiB (✅) | 65.3 / 141 GiB (✅) | 133.3 / 278 GiB (✅) | 65.3 / 80 GiB (✅) | 115.0 / 288 GiB (✅) | 67.4 / 128 GiB (✅) | 65.3 / 48 GiB (❌ OOM) | 52.7 / 96 GiB (✅) | 52.7 / 72 GiB (✅) | 65.3 / 141 GiB (✅) | 65.3 / 24 GiB (❌ OOM) | 65.3 / 48 GiB (❌ OOM) | 65.3 / 80 GiB (✅) | 52.7 / 32 GiB (❌ OOM) | 39.9 / 96 GiB (✅) | 39.9 / 144 GiB (✅) | 39.9 / 64 GiB (✅) | 65.3 / 192 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | gb200 | b300_sxm | b200_sxm | h20_96gb | h20 | gb300 | h100_sxm | mi355x | ascend_950pr | l20 | rtx_pro_6000 | rtx_pro_5000 | h200_sxm | rtx4090 | rtx4090_48gb | h800_sxm | rtx5090 | ppu_m890l | ppu_m890p | ppu_m530 | mi308x |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=4  TPOT=4637.60ms  tok/s/gpu=3532864.0 | max_bs=4  TPOT=4796.10ms  tok/s/gpu=427008.0 | — | max_bs=4  TPOT=4970.46ms  tok/s/gpu=412032.0 | — | — | — | — | — | max_bs=4  TPOT=4471.17ms  tok/s/gpu=3664384.0 | max_bs=1  TPOT=3041.02ms  tok/s/gpu=168384.0 | max_bs=3  TPOT=4649.16ms  tok/s/gpu=330368.0 | — | — | — | — | max_bs=1  TPOT=3021.80ms  tok/s/gpu=169408.0 | — | — | max_bs=1  TPOT=3995.96ms  tok/s/gpu=128128.0 | — | — | — | — | — |

## 大类耗时对比

| 算子大类 | gb200 | b300_sxm | b200_sxm | h20_96gb | h20 | gb300 | h100_sxm | mi355x | ascend_950pr | l20 | rtx_pro_6000 | rtx_pro_5000 | h200_sxm | rtx4090 | rtx4090_48gb | h800_sxm | rtx5090 | ppu_m890l | ppu_m890p | ppu_m530 | mi308x | 差值(vs gb200) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1530.927 ms | 1530.927 ms | 1530.927 ms | 766.084 ms | 766.084 ms | 1530.927 ms | 766.084 ms | 2333.886 ms | 2787.456 ms | 13768.426 ms | 7171.649 ms | 7171.649 ms | 766.084 ms | 12293.370 ms | 12293.370 ms | 1722.138 ms | 7171.649 ms | 431.465 ms | 431.465 ms | 861.689 ms | 934.125 ms | 0.000 ms | 1.00× |
| MoE 计算 | 359.489 ms | 273.896 ms | 399.432 ms | 3036.223 ms | 3036.223 ms | 239.659 ms | 454.359 ms | 267.849 ms | 561.701 ms | 1880.171 ms | 449.361 ms | 818.508 ms | 454.359 ms | 1359.640 ms | 1359.640 ms | 454.129 ms | 535.591 ms | 586.633 ms | 541.399 ms | 915.195 ms | 2213.601 ms | -85.593 ms | 0.76× |
| Attention | 499.290 ms | 554.767 ms | 554.767 ms | 2108.488 ms | 2108.488 ms | 499.290 ms | 315.527 ms | 372.012 ms | 780.141 ms | 1305.675 ms | 624.113 ms | 1136.817 ms | 315.527 ms | 944.195 ms | 944.195 ms | 315.368 ms | 744.764 ms | 814.768 ms | 751.943 ms | 1271.105 ms | 1537.223 ms | +55.477 ms | 1.11× |
| GEMM | 153.019 ms | 119.733 ms | 168.552 ms | 1222.923 ms | 1222.923 ms | 106.418 ms | 184.608 ms | 114.080 ms | 235.007 ms | 761.859 ms | 191.350 ms | 341.087 ms | 183.006 ms | 555.047 ms | 555.047 ms | 184.519 ms | 223.181 ms | 244.430 ms | 225.583 ms | 381.280 ms | 891.589 ms | -33.286 ms | 0.78× |
| Elementwise / Norm | 97.714 ms | 97.714 ms | 97.714 ms | 47.665 ms | 47.665 ms | 97.714 ms | 58.337 ms | 73.286 ms | 122.143 ms | 226.190 ms | 122.372 ms | 145.408 ms | 40.714 ms | 193.877 ms | 193.877 ms | 58.337 ms | 108.571 ms | 57.479 ms | 57.479 ms | 81.428 ms | 36.873 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`b300_sxm` 单卡吞吐(tokens/s/gpu)= **0.8**,`gb200` = **0.9**,后者高 **1.03×**。问:为什么 `b300_sxm` 吞吐更低?

### 第一步:`b300_sxm` 的 max batch 受什么限制?

- **TTFT SLO 限制**:在 bs=4 时 TTFT 已 = **4796.10 ms**,逼近 SLO,再加 batch 会超标。  此时显存只占 146.2 / 288 GiB,HBM 还有富余 → **瓶颈不在显存,而在延时**。

### 第二步:在各自 max_bs 上,哪个 stage 占了 `b300_sxm` 的 TTFT?

| 算子大类 | `b300_sxm` ms(占比) | `gb200` ms(占比) |
|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1530.927  (59.4%) | 1530.927  (58.0%) |
| Attention | 554.767  (21.5%) | 499.290  (18.9%) |
| MoE 计算 | 273.896  (10.6%) | 359.489  (13.6%) |
| GEMM | 119.733  (4.6%) | 153.019  (5.8%) |
| Elementwise / Norm | 97.714  (3.8%) | 97.714  (3.7%) |

### 第三步:根因 —— 哪个硬件轴让 `b300_sxm` 受限?

- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`b300_sxm` 耗 **1530.93 ms**,占 59%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `b300_sxm` 此轴 = 5.000e+15,`gb200` = 4.500e+15(差 **0.90×**)。  若 `b300_sxm` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 1701.03 ms(省 -170.10 ms),TTFT 放松后 max batch 才能拉大。
- **Attention**(`b300_sxm` 耗 **554.77 ms**,占 22%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `b300_sxm` 此轴 = 5.000e+15,`gb200` = 4.500e+15(差 **0.90×**)。  若 `b300_sxm` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 616.41 ms(省 -61.64 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`b300_sxm` 耗 **273.90 ms**,占 11%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `b300_sxm` 此轴 = 5.000e+15,`gb200` = 4.500e+15(差 **0.90×**)。  若 `b300_sxm` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 304.33 ms(省 -30.43 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4637.600 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **3532864.0** |
| prefill tokens/s(单 prefill worker) | 3532864.0 |
| seq/s(请求速率) | 55.201 |
| seq/s/gpu | 0.8630 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.863 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 30.27 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **133.31** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=4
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
| TTFT(单请求 prefill) | 4637.600 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2539.493 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 240.785 ms |
| MFU(Σ sol_math / 每步实测) | 96.18% |
| MBU(Σ sol_mem / 每步实测)  | 9.12% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 30.27 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **133.31** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1530.927 | 58.0% | 1 |
| Attention | 499.290 | 18.9% | 5 |
| MoE 计算 | 359.489 | 13.6% | 1 |
| GEMM | 153.019 | 5.8% | 3 |
| Elementwise / Norm | 97.714 | 3.7% | 3 |
| **合计** | **2640.439** | 100.0% | 13 |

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


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4796.104 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **427008.0** |
| prefill tokens/s(单 prefill worker) | 427008.0 |
| seq/s(请求速率) | 6.672 |
| seq/s/gpu | 0.8340 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.834 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 30.27 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **146.19** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=4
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
| TTFT(单请求 prefill) | 4796.104 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2477.201 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 242.513 ms |
| MFU(Σ sol_math / 每步实测) | 96.13% |
| MBU(Σ sol_mem / 每步实测)  | 9.41% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 30.27 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.19** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1530.927 | 59.4% | 1 |
| Attention | 554.767 | 21.5% | 5 |
| MoE 计算 | 273.896 | 10.6% | 1 |
| GEMM | 119.733 | 4.6% | 3 |
| Elementwise / Norm | 97.714 | 3.8% | 3 |
| **合计** | **2577.037** | 100.0% | 13 |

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


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4970.460 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **412032.0** |
| prefill tokens/s(单 prefill worker) | 412032.0 |
| seq/s(请求速率) | 6.438 |
| seq/s/gpu | 0.8050 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.805 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 30.27 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **146.19** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=4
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
| TTFT(单请求 prefill) | 4970.460 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2651.556 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 242.513 ms |
| MFU(Σ sol_math / 每步实测) | 96.37% |
| MBU(Σ sol_mem / 每步实测)  | 8.81% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 30.27 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.19** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1530.927 | 55.6% | 1 |
| Attention | 554.767 | 20.2% | 5 |
| MoE 计算 | 399.432 | 14.5% | 1 |
| GEMM | 168.552 | 6.1% | 3 |
| Elementwise / Norm | 97.714 | 3.6% | 3 |
| **合计** | **2751.392** | 100.0% | 13 |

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


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 15615.336 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7133.717 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 169.868 ms |
| MFU(Σ sol_math / 每步实测) | 99.34% |
| MBU(Σ sol_mem / 每步实测)  | 2.37% |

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
| MoE 计算 | 3036.223 | 42.3% | 1 |
| Attention | 2108.488 | 29.4% | 5 |
| GEMM | 1222.923 | 17.0% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 766.084 | 10.7% | 1 |
| Elementwise / Norm | 47.665 | 0.7% | 3 |
| **合计** | **7181.383** | 100.0% | 13 |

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
| TTFT(单请求 prefill) | 15615.336 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7133.717 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 169.868 ms |
| MFU(Σ sol_math / 每步实测) | 99.34% |
| MBU(Σ sol_mem / 每步实测)  | 2.37% |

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
| MoE 计算 | 3036.223 | 42.3% | 1 |
| Attention | 2108.488 | 29.4% | 5 |
| GEMM | 1222.923 | 17.0% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 766.084 | 10.7% | 1 |
| Elementwise / Norm | 47.665 | 0.7% | 3 |
| **合计** | **7181.383** | 100.0% | 13 |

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

# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4471.170 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **3664384.0** |
| prefill tokens/s(单 prefill worker) | 3664384.0 |
| seq/s(请求速率) | 57.256 |
| seq/s/gpu | 0.8950 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.895 |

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
| TTFT(单请求 prefill) | 4471.170 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2373.063 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 240.785 ms |
| MFU(Σ sol_math / 每步实测) | 95.92% |
| MBU(Σ sol_mem / 每步实测)  | 9.73% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1530.927 | 61.9% | 1 |
| Attention | 499.290 | 20.2% | 5 |
| MoE 计算 | 239.659 | 9.7% | 1 |
| GEMM | 106.418 | 4.3% | 3 |
| Elementwise / Norm | 97.714 | 3.9% | 3 |
| **合计** | **2474.009** | 100.0% | 13 |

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
| 实测 TTFT | 3041.024 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **168384.0** |
| prefill tokens/s(单 prefill worker) | 168384.0 |
| seq/s(请求速率) | 2.631 |
| seq/s/gpu | 0.3290 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.329 |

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
| TTFT(单请求 prefill) | 3041.024 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1718.975 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 207.898 ms |
| MFU(Σ sol_math / 每步实测) | 96.63% |
| MBU(Σ sol_mem / 每步实测)  | 11.69% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 766.084 | 43.1% | 1 |
| MoE 计算 | 454.359 | 25.5% | 1 |
| Attention | 315.527 | 17.7% | 5 |
| GEMM | 184.608 | 10.4% | 3 |
| Elementwise / Norm | 58.337 | 3.3% | 3 |
| **合计** | **1778.915** | 100.0% | 13 |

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


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4649.162 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **330368.0** |
| prefill tokens/s(单 prefill worker) | 330368.0 |
| seq/s(请求速率) | 5.162 |
| seq/s/gpu | 0.6450 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.645 |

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
| TTFT(单请求 prefill) | 4649.162 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3085.350 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 182.429 ms |
| MFU(Σ sol_math / 每步实测) | 97.60% |
| MBU(Σ sol_mem / 每步实测)  | 5.77% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2333.886 | 73.8% | 1 |
| Attention | 372.012 | 11.8% | 5 |
| MoE 计算 | 267.849 | 8.5% | 1 |
| GEMM | 114.080 | 3.6% | 3 |
| Elementwise / Norm | 73.286 | 2.3% | 3 |
| **合计** | **3161.113** | 100.0% | 13 |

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


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 7607.014 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4362.422 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 321.185 ms |
| MFU(Σ sol_math / 每步实测) | 97.24% |
| MBU(Σ sol_mem / 每步实测)  | 7.16% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2787.456 | 62.1% | 1 |
| Attention | 780.141 | 17.4% | 5 |
| MoE 计算 | 561.701 | 12.5% | 1 |
| GEMM | 235.007 | 5.2% | 3 |
| Elementwise / Norm | 122.143 | 2.7% | 3 |
| **合计** | **4486.448** | 100.0% | 13 |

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


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 23165.026 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 17711.563 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 806.085 ms |
| MFU(Σ sol_math / 每步实测) | 98.71% |
| MBU(Σ sol_mem / 每步实测)  | 4.49% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 13768.426 | 76.7% | 1 |
| MoE 计算 | 1880.171 | 10.5% | 1 |
| Attention | 1305.675 | 7.3% | 5 |
| GEMM | 761.859 | 4.2% | 3 |
| Elementwise / Norm | 226.190 | 1.3% | 3 |
| **合计** | **17942.322** | 100.0% | 13 |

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


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 11055.299 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8433.210 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 311.897 ms |
| MFU(Σ sol_math / 每步实测) | 98.53% |
| MBU(Σ sol_mem / 每步实测)  | 3.64% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7171.649 | 83.8% | 1 |
| Attention | 624.113 | 7.3% | 5 |
| MoE 计算 | 449.361 | 5.3% | 1 |
| GEMM | 191.350 | 2.2% | 3 |
| Elementwise / Norm | 122.372 | 1.4% | 3 |
| **合计** | **8558.846** | 100.0% | 13 |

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


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 14160.741 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9468.061 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 370.609 ms |
| MFU(Σ sol_math / 每步实测) | 98.49% |
| MBU(Σ sol_mem / 每步实测)  | 3.86% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7171.649 | 74.6% | 1 |
| Attention | 1136.817 | 11.8% | 5 |
| MoE 计算 | 818.508 | 8.5% | 1 |
| GEMM | 341.087 | 3.5% | 3 |
| Elementwise / Norm | 145.408 | 1.5% | 3 |
| **合计** | **9613.469** | 100.0% | 13 |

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


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3021.799 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **169408.0** |
| prefill tokens/s(单 prefill worker) | 169408.0 |
| seq/s(请求速率) | 2.647 |
| seq/s/gpu | 0.3310 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.331 |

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
| TTFT(单请求 prefill) | 3021.799 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1718.975 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 145.095 ms |
| MFU(Σ sol_math / 每步实测) | 97.69% |
| MBU(Σ sol_mem / 每步实测)  | 8.25% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 766.084 | 43.5% | 1 |
| MoE 计算 | 454.359 | 25.8% | 1 |
| Attention | 315.527 | 17.9% | 5 |
| GEMM | 183.006 | 10.4% | 3 |
| Elementwise / Norm | 40.714 | 2.3% | 3 |
| **合计** | **1759.690** | 100.0% | 13 |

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

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 19122.912 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15144.866 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 690.930 ms |
| MFU(Σ sol_math / 每步实测) | 98.69% |
| MBU(Σ sol_mem / 每步实测)  | 4.50% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12293.370 | 80.1% | 1 |
| MoE 计算 | 1359.640 | 8.9% | 1 |
| Attention | 944.195 | 6.2% | 5 |
| GEMM | 555.047 | 3.6% | 3 |
| Elementwise / Norm | 193.877 | 1.3% | 3 |
| **合计** | **15346.129** | 100.0% | 13 |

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


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 19122.912 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15144.866 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 690.930 ms |
| MFU(Σ sol_math / 每步实测) | 98.69% |
| MBU(Σ sol_mem / 每步实测)  | 4.50% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12293.370 | 80.1% | 1 |
| MoE 计算 | 1359.640 | 8.9% | 1 |
| Attention | 944.195 | 6.2% | 5 |
| GEMM | 555.047 | 3.6% | 3 |
| Elementwise / Norm | 193.877 | 1.3% | 3 |
| **合计** | **15346.129** | 100.0% | 13 |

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


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3995.963 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **128128.0** |
| prefill tokens/s(单 prefill worker) | 128128.0 |
| seq/s(请求速率) | 2.002 |
| seq/s/gpu | 0.2500 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.250 |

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
| TTFT(单请求 prefill) | 3995.963 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2674.552 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 207.898 ms |
| MFU(Σ sol_math / 每步实测) | 97.81% |
| MBU(Σ sol_mem / 每步实测)  | 7.60% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1722.138 | 63.0% | 1 |
| MoE 计算 | 454.129 | 16.6% | 1 |
| Attention | 315.368 | 11.5% | 5 |
| GEMM | 184.519 | 6.7% | 3 |
| Elementwise / Norm | 58.337 | 2.1% | 3 |
| **合计** | **2734.491** | 100.0% | 13 |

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


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 11762.817 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8675.186 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 276.722 ms |
| MFU(Σ sol_math / 每步实测) | 98.76% |
| MBU(Σ sol_mem / 每步实测)  | 3.15% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7171.649 | 81.6% | 1 |
| Attention | 744.764 | 8.5% | 5 |
| MoE 计算 | 535.591 | 6.1% | 1 |
| GEMM | 223.181 | 2.5% | 3 |
| Elementwise / Norm | 108.571 | 1.2% | 3 |
| **合计** | **8783.757** | 100.0% | 13 |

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


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 5393.850 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2077.296 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 142.434 ms |
| MFU(Σ sol_math / 每步实测) | 97.31% |
| MBU(Σ sol_mem / 每步实测)  | 6.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **39.86** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 814.768 | 38.2% | 5 |
| MoE 计算 | 586.633 | 27.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 431.465 | 20.2% | 1 |
| GEMM | 244.430 | 11.4% | 3 |
| Elementwise / Norm | 57.479 | 2.7% | 3 |
| **合计** | **2134.775** | 100.0% | 13 |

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


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 5015.640 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1950.389 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 142.434 ms |
| MFU(Σ sol_math / 每步实测) | 97.14% |
| MBU(Σ sol_mem / 每步实测)  | 7.09% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **39.86** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 751.943 | 37.4% | 5 |
| MoE 计算 | 541.399 | 27.0% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 431.465 | 21.5% | 1 |
| GEMM | 225.583 | 11.2% | 3 |
| Elementwise / Norm | 57.479 | 2.9% | 3 |
| **合计** | **2007.868** | 100.0% | 13 |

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


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 8595.119 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3429.269 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 201.782 ms |
| MFU(Σ sol_math / 每步实测) | 97.68% |
| MBU(Σ sol_mem / 每步实测)  | 5.75% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **39.86** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1271.105 | 36.2% | 5 |
| MoE 计算 | 915.195 | 26.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 861.689 | 24.5% | 1 |
| GEMM | 381.280 | 10.9% | 3 |
| Elementwise / Norm | 81.428 | 2.3% | 3 |
| **合计** | **3510.698** | 100.0% | 13 |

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


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 11762.303 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5576.538 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 131.407 ms |
| MFU(Σ sol_math / 每步实测) | 99.34% |
| MBU(Σ sol_mem / 每步实测)  | 2.34% |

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
| MoE 计算 | 2213.601 | 39.4% | 1 |
| Attention | 1537.223 | 27.4% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 934.125 | 16.6% | 1 |
| GEMM | 891.589 | 15.9% | 3 |
| Elementwise / Norm | 36.873 | 0.7% | 3 |
| **合计** | **5613.411** | 100.0% | 13 |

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

| 指标 | h20 | b300_sxm | h20_96gb | b200_sxm | h100_sxm | gb200 | ascend_950pr | l20 | mi308x | gb300 | h800_sxm | rtx4090 | h200_sxm | rtx_pro_6000 | rtx4090_48gb | ppu_m890l | ppu_m890p | mi355x | ppu_m530 | rtx_pro_5000 | rtx5090 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 288 GiB | 96 GiB | 180 GiB | 80 GiB | 185 GiB | 128 GiB | 48 GiB | 192 GiB | 278 GiB | 80 GiB | 24 GiB | 141 GiB | 96 GiB | 48 GiB | 96 GiB | 144 GiB | 288 GiB | 64 GiB | 72 GiB | 32 GiB | b300_sxm=2.04×, h20_96gb=0.68×, b200_sxm=1.28×, h100_sxm=0.57×, gb200=1.31×, ascend_950pr=0.91×, l20=0.34×, mi308x=1.36×, gb300=1.97×, h800_sxm=0.57×, rtx4090=0.17×, h200_sxm=1.00×, rtx_pro_6000=0.68×, rtx4090_48gb=0.34×, ppu_m890l=0.68×, ppu_m890p=1.02×, mi355x=2.04×, ppu_m530=0.45×, rtx_pro_5000=0.51×, rtx5090=0.23× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 1.6 TB/s | 0.9 TB/s | 5.3 TB/s | 8.0 TB/s | 3.4 TB/s | 1.0 TB/s | 4.8 TB/s | 1.6 TB/s | 1.0 TB/s | 3.4 TB/s | 3.4 TB/s | 8.0 TB/s | 2.4 TB/s | 1.3 TB/s | 1.8 TB/s | b300_sxm=1.95×, h20_96gb=1.00×, b200_sxm=1.95×, h100_sxm=0.82×, gb200=1.95×, ascend_950pr=0.39×, l20=0.21×, mi308x=1.29×, gb300=1.95×, h800_sxm=0.82×, rtx4090=0.25×, h200_sxm=1.17×, rtx_pro_6000=0.39×, rtx4090_48gb=0.25×, ppu_m890l=0.83×, ppu_m890p=0.83×, mi355x=1.95×, ppu_m530=0.59×, rtx_pro_5000=0.33×, rtx5090=0.44× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 425 TFLOPS | 239 TFLOPS | 203 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 330 TFLOPS | 989 TFLOPS | 468 TFLOPS | 330 TFLOPS | 383 TFLOPS | 415 TFLOPS | 2517 TFLOPS | 246 TFLOPS | 274 TFLOPS | 419 TFLOPS | b300_sxm=15.20×, h20_96gb=1.00×, b200_sxm=15.20×, h100_sxm=6.68×, gb200=16.89×, ascend_950pr=2.87×, l20=1.61×, mi308x=1.37×, gb300=16.89×, h800_sxm=6.68×, rtx4090=2.23×, h200_sxm=6.68×, rtx_pro_6000=3.16×, rtx4090_48gb=2.23×, ppu_m890l=2.59×, ppu_m890p=2.80×, mi355x=17.00×, ppu_m530=1.66×, rtx_pro_5000=1.85×, rtx5090=2.83× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 800 TFLOPS | 478 TFLOPS | 406 TFLOPS | 5000 TFLOPS | 1979 TFLOPS | 661 TFLOPS | 1978 TFLOPS | 1000 TFLOPS | 661 TFLOPS | 766 TFLOPS | 830 TFLOPS | 5033 TFLOPS | 491 TFLOPS | 549 TFLOPS | 838 TFLOPS | b300_sxm=15.20×, h20_96gb=1.00×, b200_sxm=15.20×, h100_sxm=6.68×, gb200=16.89×, ascend_950pr=2.70×, l20=1.61×, mi308x=1.37×, gb300=16.89×, h800_sxm=6.69×, rtx4090=2.23×, h200_sxm=6.68×, rtx_pro_6000=3.38×, rtx4090_48gb=2.23×, ppu_m890l=2.59×, ppu_m890p=2.80×, mi355x=17.00×, ppu_m530=1.66×, rtx_pro_5000=1.85×, rtx5090=2.83× |
| FP4 TFLOPS | — | 13125 TFLOPS | — | 9000 TFLOPS | — | 10000 TFLOPS | 1600 TFLOPS | — | — | 15000 TFLOPS | — | — | — | 2000 TFLOPS | — | 1532 TFLOPS | 1660 TFLOPS | 10066 TFLOPS | 982 TFLOPS | 1098 TFLOPS | 1678 TFLOPS | b300_sxm=—, h20_96gb=—, b200_sxm=—, h100_sxm=—, gb200=—, ascend_950pr=—, l20=—, mi308x=—, gb300=—, h800_sxm=—, rtx4090=—, h200_sxm=—, rtx_pro_6000=—, rtx4090_48gb=—, ppu_m890l=—, ppu_m890p=—, mi355x=—, ppu_m530=—, rtx_pro_5000=—, rtx5090=— |
| TDP | 400 W | 1400 W | 500 W | 1000 W | 700 W | 1200 W | 600 W | 275 W | 650 W | 1400 W | 700 W | 450 W | 700 W | 600 W | 450 W | 850 W | 1000 W | 750 W | 450 W | 250 W | 575 W | b300_sxm=3.50×, h20_96gb=1.25×, b200_sxm=2.50×, h100_sxm=1.75×, gb200=3.00×, ascend_950pr=1.50×, l20=0.69×, mi308x=1.62×, gb300=3.50×, h800_sxm=1.75×, rtx4090=1.12×, h200_sxm=1.75×, rtx_pro_6000=1.50×, rtx4090_48gb=1.12×, ppu_m890l=2.12×, ppu_m890p=2.50×, mi355x=1.88×, ppu_m530=1.12×, rtx_pro_5000=0.62×, rtx5090=1.44× |
| SM 架构版本 | 90 | 103 | 90 | 100 | 90 | 100 | 0 | 89 | 0 | 103 | 90 | 89 | 90 | 100 | 89 | 0 | 0 | 0 | 0 | 100 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 64 | 64 | 8 | 64 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 150 GB/s | 25 GB/s | 448 GB/s | 900 GB/s | 200 GB/s | 28 GB/s | 450 GB/s | 48 GB/s | 28 GB/s | 800 GB/s | 800 GB/s | 538 GB/s | 400 GB/s | 48 GB/s | 48 GB/s | b300_sxm=2.00×, h20_96gb=1.00×, b200_sxm=2.00×, h100_sxm=1.00×, gb200=2.00×, ascend_950pr=0.33×, l20=0.06×, mi308x=1.00×, gb300=2.00×, h800_sxm=0.44×, rtx4090=0.06×, h200_sxm=1.00×, rtx_pro_6000=0.11×, rtx4090_48gb=0.06×, ppu_m890l=1.78×, ppu_m890p=1.78×, mi355x=1.19×, ppu_m530=0.89×, rtx_pro_5000=0.11×, rtx5090=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 800 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | b300_sxm=2.00×, h20_96gb=1.00×, b200_sxm=2.00×, h100_sxm=1.00×, gb200=18.00×, ascend_950pr=1.00×, l20=1.00×, mi308x=1.00×, gb300=18.00×, h800_sxm=1.00×, rtx4090=1.00×, h200_sxm=1.00×, rtx_pro_6000=1.00×, rtx4090_48gb=1.00×, ppu_m890l=16.00×, ppu_m890p=16.00×, mi355x=1.00×, ppu_m530=8.00×, rtx_pro_5000=1.00×, rtx5090=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | pcie | fullmesh | nvswitch | nvswitch | pcie | nvswitch | pcie | pcie | icn_switch | icn_switch | fullmesh | icn_switch | pcie | pcie | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | b300_sxm=2.00×, h20_96gb=1.00×, b200_sxm=2.00×, h100_sxm=1.00×, gb200=1.00×, ascend_950pr=1.00×, l20=0.50×, mi308x=1.00×, gb300=1.00×, h800_sxm=1.00×, rtx4090=0.50×, h200_sxm=1.00×, rtx_pro_6000=1.00×, rtx4090_48gb=0.50×, ppu_m890l=2.00×, ppu_m890p=2.00×, mi355x=1.00×, ppu_m530=2.00×, rtx_pro_5000=1.00×, rtx5090=1.00× |

## 端到端对比

| 指标 | h20 | b300_sxm | h20_96gb | b200_sxm | h100_sxm | gb200 | ascend_950pr | l20 | mi308x | gb300 | h800_sxm | rtx4090 | h200_sxm | rtx_pro_6000 | rtx4090_48gb | ppu_m890l | ppu_m890p | mi355x | ppu_m530 | rtx_pro_5000 | rtx5090 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **9** | **64** | **9** | **64** | **23** | **64** | **11** | **2** | **12** | **64** | **17** | **1** | **31** | **5** | **2** | **33** | **35** | **44** | **19** | **4** | **5** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 72 | 512 | 72 | 512 | 184 | 4096 | 44 | 16 | 96 | 4096 | 136 | 8 | 248 | 40 | 16 | 2112 | 2240 | 352 | 1216 | 32 | 40 | — |
| TTFT | 4511.709 ms | 3967.806 ms | 4511.709 ms | 4185.750 ms | 3693.424 ms | 4087.510 ms | 4905.371 ms | 3980.403 ms | 4950.801 ms | 3879.472 ms | 4762.422 ms | 1737.724 ms | 4929.706 ms | 4886.534 ms | 3469.390 ms | 4946.002 ms | 4998.635 ms | 4981.040 ms | 4880.371 ms | 4146.357 ms | 4946.844 ms | b300_sxm=0.88×, h20_96gb=1.00×, b200_sxm=0.93×, h100_sxm=0.82×, gb200=0.91×, ascend_950pr=1.09×, l20=0.88×, mi308x=1.10×, gb300=0.86×, h800_sxm=1.06×, rtx4090=0.39×, h200_sxm=1.09×, rtx_pro_6000=1.08×, rtx4090_48gb=0.77×, ppu_m890l=1.10×, ppu_m890p=1.11×, mi355x=1.10×, ppu_m530=1.08×, rtx_pro_5000=0.92×, rtx5090=1.10×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | b300_sxm=—, h20_96gb=—, b200_sxm=—, h100_sxm=—, gb200=—, ascend_950pr=—, l20=—, mi308x=—, gb300=—, h800_sxm=—, rtx4090=—, h200_sxm=—, rtx_pro_6000=—, rtx4090_48gb=—, ppu_m890l=—, ppu_m890p=—, mi355x=—, ppu_m530=—, rtx_pro_5000=—, rtx5090=—  (越低越好) |
| tokens/s/gpu | 1.995 | 16.130 | 1.995 | 15.290 | 6.227 | 15.657 | 2.242 | 0.502 | 2.424 | 16.497 | 3.570 | 0.575 | 6.288 | 1.023 | 0.576 | 6.672 | 7.002 | 8.833 | 3.893 | 0.965 | 1.011 | b300_sxm=8.09×, h20_96gb=1.00×, b200_sxm=7.66×, h100_sxm=3.12×, gb200=7.85×, ascend_950pr=1.12×, l20=0.25×, mi308x=1.22×, gb300=8.27×, h800_sxm=1.79×, rtx4090=0.29×, h200_sxm=3.15×, rtx_pro_6000=0.51×, rtx4090_48gb=0.29×, ppu_m890l=3.34×, ppu_m890p=3.51×, mi355x=4.43×, ppu_m530=1.95×, rtx_pro_5000=0.48×, rtx5090=0.51×  (越高越好) |
| Σ sol_math(SDK 口径) | 2901.361 ms | 1957.107 ms | 2901.361 ms | 2131.462 ms | 2045.262 ms | 2071.409 ms | 2496.728 ms | 2062.022 ms | 3101.853 ms | 1904.979 ms | 2527.498 ms | 892.393 ms | 2756.227 ms | 2453.385 ms | 1783.545 ms | 2707.675 ms | 2722.933 ms | 2508.643 ms | 2656.927 ms | 2101.504 ms | 2493.655 ms | b300_sxm=0.67×, h20_96gb=1.00×, b200_sxm=0.73×, h100_sxm=0.70×, gb200=0.71×, ascend_950pr=0.86×, l20=0.71×, mi308x=1.07×, gb300=0.66×, h800_sxm=0.87×, rtx4090=0.31×, h200_sxm=0.95×, rtx_pro_6000=0.85×, rtx4090_48gb=0.61×, ppu_m890l=0.93×, ppu_m890p=0.94×, mi355x=0.86×, ppu_m530=0.92×, rtx_pro_5000=0.72×, rtx5090=0.86×  (越低越好) |
| Σ sol_mem(SDK 口径) | 98.849 ms | 242.513 ms | 98.849 ms | 242.513 ms | 294.816 ms | 240.785 ms | 227.305 ms | 132.068 ms | 100.014 ms | 240.785 ms | 220.315 ms | 71.934 ms | 275.084 ms | 104.972 ms | 113.201 ms | 292.643 ms | 310.314 ms | 167.408 ms | 239.334 ms | 102.380 ms | 93.133 ms | b300_sxm=2.45×, h20_96gb=1.00×, b200_sxm=2.45×, h100_sxm=2.98×, gb200=2.44×, ascend_950pr=2.30×, l20=1.34×, mi308x=1.01×, gb300=2.44×, h800_sxm=2.23×, rtx4090=0.73×, h200_sxm=2.78×, rtx_pro_6000=1.06×, rtx4090_48gb=1.15×, ppu_m890l=2.96×, ppu_m890p=3.14×, mi355x=1.69×, ppu_m530=2.42×, rtx_pro_5000=1.04×, rtx5090=0.94×  (越低越好) |
| MFU | 72.26 % | 52.41 % | 72.26 % | 53.93 % | 58.40 % | 53.43 % | 53.35 % | 52.74 % | 69.42 % | 51.92 % | 54.70 % | 52.16 % | 58.99 % | 51.08 % | 52.18 % | 63.81 % | 63.16 % | 51.87 % | 62.53 % | 52.20 % | 51.44 % | b300_sxm=0.73×, h20_96gb=1.00×, b200_sxm=0.75×, h100_sxm=0.81×, gb200=0.74×, ascend_950pr=0.74×, l20=0.73×, mi308x=0.96×, gb300=0.72×, h800_sxm=0.76×, rtx4090=0.72×, h200_sxm=0.82×, rtx_pro_6000=0.71×, rtx4090_48gb=0.72×, ppu_m890l=0.88×, ppu_m890p=0.87×, mi355x=0.72×, ppu_m530=0.87×, rtx_pro_5000=0.72×, rtx5090=0.71×  (越高越好) |
| MBU | 2.46 % | 6.49 % | 2.46 % | 6.14 % | 8.42 % | 6.21 % | 4.86 % | 3.38 % | 2.24 % | 6.56 % | 4.77 % | 4.20 % | 5.89 % | 2.19 % | 3.31 % | 6.90 % | 7.20 % | 3.46 % | 5.63 % | 2.54 % | 1.92 % | b300_sxm=2.64×, h20_96gb=1.00×, b200_sxm=2.49×, h100_sxm=3.42×, gb200=2.52×, ascend_950pr=1.97×, l20=1.37×, mi308x=0.91×, gb300=2.67×, h800_sxm=1.94×, rtx4090=1.71×, h200_sxm=2.39×, rtx_pro_6000=0.89×, rtx4090_48gb=1.35×, ppu_m890l=2.80×, ppu_m890p=2.92×, mi355x=1.41×, ppu_m530=2.29×, rtx_pro_5000=1.03×, rtx5090=0.78×  (越高越好) |
| 显存合计 / 容量 | 51.7 / 141 GiB (✅) | 146.2 / 288 GiB (✅) | 51.7 / 96 GiB (✅) | 146.2 / 180 GiB (✅) | 78.9 / 80 GiB (✅) | 133.3 / 185 GiB (✅) | 57.7 / 128 GiB (✅) | 38.0 / 48 GiB (✅) | 57.5 / 192 GiB (✅) | 133.3 / 278 GiB (✅) | 67.2 / 80 GiB (✅) | 36.1 / 24 GiB (❌ OOM) | 94.5 / 141 GiB (✅) | 31.3 / 96 GiB (✅) | 38.0 / 48 GiB (✅) | 73.0 / 96 GiB (✅) | 76.9 / 144 GiB (✅) | 107.3 / 288 GiB (✅) | 45.7 / 64 GiB (✅) | 29.4 / 72 GiB (✅) | 31.3 / 32 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | b300_sxm | h20_96gb | b200_sxm | h100_sxm | gb200 | ascend_950pr | l20 | mi308x | gb300 | h800_sxm | rtx4090 | h200_sxm | rtx_pro_6000 | rtx4090_48gb | ppu_m890l | ppu_m890p | mi355x | ppu_m530 | rtx_pro_5000 | rtx5090 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | max_bs=9  TPOT=4511.71ms  tok/s/gpu=63832.0 | — | — | max_bs=64  TPOT=3967.81ms  tok/s/gpu=516156.0 | max_bs=9  TPOT=4511.71ms  tok/s/gpu=63832.0 | max_bs=64  TPOT=4185.75ms  tok/s/gpu=489280.0 | max_bs=23  TPOT=3693.42ms  tok/s/gpu=199272.0 | max_bs=64  TPOT=4087.51ms  tok/s/gpu=4008308.0 | max_bs=11  TPOT=4905.37ms  tok/s/gpu=35880.0 | max_bs=2  TPOT=3980.40ms  tok/s/gpu=16080.0 | max_bs=12  TPOT=4950.80ms  tok/s/gpu=77564.0 | max_bs=64  TPOT=3879.47ms  tok/s/gpu=4223256.0 | max_bs=17  TPOT=4762.42ms  tok/s/gpu=114228.0 | — | max_bs=31  TPOT=4929.71ms  tok/s/gpu=201228.0 | max_bs=5  TPOT=4886.53ms  tok/s/gpu=32744.0 | max_bs=2  TPOT=3469.39ms  tok/s/gpu=18448.0 | max_bs=33  TPOT=4946.00ms  tok/s/gpu=1708048.0 | max_bs=35  TPOT=4998.64ms  tok/s/gpu=1792488.0 | max_bs=44  TPOT=4981.04ms  tok/s/gpu=282672.0 | max_bs=19  TPOT=4880.37ms  tok/s/gpu=996644.0 | max_bs=4  TPOT=4146.36ms  tok/s/gpu=30872.0 | max_bs=5  TPOT=4946.84ms  tok/s/gpu=32344.0 |

## 大类耗时对比

| 算子大类 | h20 | b300_sxm | h20_96gb | b200_sxm | h100_sxm | gb200 | ascend_950pr | l20 | mi308x | gb300 | h800_sxm | rtx4090 | h200_sxm | rtx_pro_6000 | rtx4090_48gb | ppu_m890l | ppu_m890p | mi355x | ppu_m530 | rtx_pro_5000 | rtx5090 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 862.929 ms | 3061.855 ms | 862.929 ms | 3061.855 ms | 2201.406 ms | 3061.855 ms | 3833.527 ms | 3444.277 ms | 1401.807 ms | 3061.855 ms | 3659.389 ms | 1538.996 ms | 2966.249 ms | 4483.986 ms | 3075.513 ms | 1777.156 ms | 1884.712 ms | 4278.998 ms | 2046.047 ms | 3587.685 ms | 4483.986 ms | +2198.926 ms | 3.55× |
| MoE 计算 | 2134.844 ms | 342.370 ms | 2134.844 ms | 499.290 ms | 816.426 ms | 449.361 ms | 482.712 ms | 293.777 ms | 2075.251 ms | 299.574 ms | 603.140 ms | 106.222 ms | 1100.400 ms | 175.532 ms | 212.444 ms | 1512.413 ms | 1480.387 ms | 306.910 ms | 1358.493 ms | 255.784 ms | 209.215 ms | -1792.474 ms | 0.16× |
| GEMM | 859.868 ms | 149.666 ms | 859.868 ms | 210.690 ms | 331.702 ms | 191.274 ms | 201.983 ms | 119.164 ms | 835.865 ms | 133.023 ms | 245.062 ms | 43.786 ms | 443.217 ms | 74.799 ms | 86.832 ms | 630.172 ms | 616.828 ms | 130.718 ms | 565.962 ms | 106.590 ms | 87.180 ms | -710.202 ms | 0.17× |
| Attention | 123.693 ms | 57.937 ms | 123.693 ms | 57.937 ms | 47.396 ms | 52.158 ms | 56.019 ms | 17.150 ms | 120.244 ms | 52.158 ms | 35.053 ms | 6.296 ms | 63.829 ms | 20.465 ms | 12.443 ms | 175.197 ms | 171.490 ms | 35.671 ms | 157.382 ms | 29.754 ms | 24.393 ms | -65.756 ms | 0.47× |
| Elementwise / Norm | 33.890 ms | 122.518 ms | 33.890 ms | 122.518 ms | 105.199 ms | 122.518 ms | 105.341 ms | 35.717 ms | 34.944 ms | 122.518 ms | 77.854 ms | 15.522 ms | 98.980 ms | 48.177 ms | 30.668 ms | 148.563 ms | 157.544 ms | 84.348 ms | 121.245 ms | 45.815 ms | 42.786 ms | +88.628 ms | 3.62× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **2.0**,`b300_sxm` = **16.1**,后者高 **8.09×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| MoE 计算 | 2134.844  (53.2%) | 342.370  (9.2%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 862.929  (21.5%) | 3061.855  (82.0%) |
| GEMM | 859.868  (21.4%) | 149.666  (4.0%) |
| Attention | 123.693  (3.1%) | 57.937  (1.6%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **2134.84 ms**,占 53%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 140.43 ms(省 1994.42 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **862.93 ms**,占 21%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 56.76 ms(省 806.17 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **859.87 ms**,占 21%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 56.56 ms(省 803.31 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4511.709 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **63832.0** |
| prefill tokens/s(单 prefill worker) | 63832.0 |
| seq/s(请求速率) | 15.958 |
| seq/s/gpu | 1.9950 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.995 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 4.26 |
| 激活 activations | 13.27 |
| NCCL / 其他       | 4.20 |
| **合计**          | **51.66** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=9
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
| TTFT(单请求 prefill) | 4511.709 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2901.361 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 98.849 ms |
| MFU(Σ sol_math / 每步实测) | 72.26% |
| MBU(Σ sol_mem / 每步实测)  | 2.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 4.26 |
| 激活 activations  | 13.27 |
| NCCL / 其他        | 4.20 |
| **合计**           | **51.66** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2134.844 | 53.2% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 862.929 | 21.5% | 1 |
| GEMM | 859.868 | 21.4% | 3 |
| Attention | 123.693 | 3.1% | 5 |
| Elementwise / Norm | 33.890 | 0.8% | 3 |
| **合计** | **4015.224** | 100.0% | 13 |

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


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3967.806 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **516156.0** |
| prefill tokens/s(单 prefill worker) | 516156.0 |
| seq/s(请求速率) | 129.039 |
| seq/s/gpu | 16.1300 |
| tokens/s/gpu(SDK 口径,仅首 token) | 16.130 |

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
| TTFT(单请求 prefill) | 3967.806 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 16.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1957.107 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 242.513 ms |
| MFU(Σ sol_math / 每步实测) | 52.41% |
| MBU(Σ sol_mem / 每步实测)  | 6.49% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3061.855 | 82.0% | 1 |
| MoE 计算 | 342.370 | 9.2% | 1 |
| GEMM | 149.666 | 4.0% | 3 |
| Elementwise / Norm | 122.518 | 3.3% | 3 |
| Attention | 57.937 | 1.6% | 5 |
| **合计** | **3734.346** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.790352` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797566` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797566` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4511.709 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **63832.0** |
| prefill tokens/s(单 prefill worker) | 63832.0 |
| seq/s(请求速率) | 15.958 |
| seq/s/gpu | 1.9950 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.995 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 4.26 |
| 激活 activations | 13.27 |
| NCCL / 其他       | 4.20 |
| **合计**          | **51.66** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=9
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
| TTFT(单请求 prefill) | 4511.709 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2901.361 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 98.849 ms |
| MFU(Σ sol_math / 每步实测) | 72.26% |
| MBU(Σ sol_mem / 每步实测)  | 2.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 4.26 |
| 激活 activations  | 13.27 |
| NCCL / 其他        | 4.20 |
| **合计**           | **51.66** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2134.844 | 53.2% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 862.929 | 21.5% | 1 |
| GEMM | 859.868 | 21.4% | 3 |
| Attention | 123.693 | 3.1% | 5 |
| Elementwise / Norm | 33.890 | 0.8% | 3 |
| **合计** | **4015.224** | 100.0% | 13 |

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
| 实测 TTFT | 4185.750 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **489280.0** |
| prefill tokens/s(单 prefill worker) | 489280.0 |
| seq/s(请求速率) | 122.320 |
| seq/s/gpu | 15.2900 |
| tokens/s/gpu(SDK 口径,仅首 token) | 15.290 |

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
| TTFT(单请求 prefill) | 4185.750 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 15.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2131.462 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 242.513 ms |
| MFU(Σ sol_math / 每步实测) | 53.93% |
| MBU(Σ sol_mem / 每步实测)  | 6.14% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3061.855 | 77.5% | 1 |
| MoE 计算 | 499.290 | 12.6% | 1 |
| GEMM | 210.690 | 5.3% | 3 |
| Elementwise / Norm | 122.518 | 3.1% | 3 |
| Attention | 57.937 | 1.5% | 5 |
| **合计** | **3952.290** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.790352` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797566` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797566` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**23**

### 在 max_bs=23 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3693.424 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **199272.0** |
| prefill tokens/s(单 prefill worker) | 199272.0 |
| seq/s(请求速率) | 49.818 |
| seq/s/gpu | 6.2270 |
| tokens/s/gpu(SDK 口径,仅首 token) | 6.227 |

### 在 max_bs=23 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 10.88 |
| 激活 activations | 33.90 |
| NCCL / 其他       | 4.20 |
| **合计**          | **78.92** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=23 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=23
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
| TTFT(单请求 prefill) | 3693.424 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 6.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2045.262 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 294.816 ms |
| MFU(Σ sol_math / 每步实测) | 58.40% |
| MBU(Σ sol_mem / 每步实测)  | 8.42% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 10.88 |
| 激活 activations  | 33.90 |
| NCCL / 其他        | 4.20 |
| **合计**           | **78.92** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2201.406 | 62.9% | 1 |
| MoE 计算 | 816.426 | 23.3% | 1 |
| GEMM | 331.702 | 9.5% | 3 |
| Elementwise / Norm | 105.199 | 3.0% | 3 |
| Attention | 47.396 | 1.4% | 5 |
| **合计** | **3502.128** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.788781` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797165` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797165` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4087.510 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **4008308.0** |
| prefill tokens/s(单 prefill worker) | 4008308.0 |
| seq/s(请求速率) | 1002.077 |
| seq/s/gpu | 15.6570 |
| tokens/s/gpu(SDK 口径,仅首 token) | 15.657 |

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
| TTFT(单请求 prefill) | 4087.510 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 15.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2071.409 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 240.785 ms |
| MFU(Σ sol_math / 每步实测) | 53.43% |
| MBU(Σ sol_mem / 每步实测)  | 6.21% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3061.855 | 79.0% | 1 |
| MoE 计算 | 449.361 | 11.6% | 1 |
| GEMM | 191.274 | 4.9% | 3 |
| Elementwise / Norm | 122.518 | 3.2% | 3 |
| Attention | 52.158 | 1.3% | 5 |
| **合计** | **3877.165** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.790352` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797566` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797566` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**11**

### 在 max_bs=11 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4905.371 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **35880.0** |
| prefill tokens/s(单 prefill worker) | 35880.0 |
| seq/s(请求速率) | 8.970 |
| seq/s/gpu | 2.2420 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.242 |

### 在 max_bs=11 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 32.09 |
| KV cache         | 5.20 |
| 激活 activations | 16.21 |
| NCCL / 其他       | 4.20 |
| **合计**          | **57.71** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=11 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=1, BS=11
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
| TTFT(单请求 prefill) | 4905.371 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2496.728 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 227.305 ms |
| MFU(Σ sol_math / 每步实测) | 53.35% |
| MBU(Σ sol_mem / 每步实测)  | 4.86% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 32.09 |
| KV cache          | 5.20 |
| 激活 activations  | 16.21 |
| NCCL / 其他        | 4.20 |
| **合计**           | **57.71** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3833.527 | 81.9% | 1 |
| MoE 计算 | 482.712 | 10.3% | 1 |
| GEMM | 201.983 | 4.3% | 3 |
| Elementwise / Norm | 105.341 | 2.3% | 3 |
| Attention | 56.019 | 1.2% | 5 |
| **合计** | **4679.582** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.788796` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797169` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00255183` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797169` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3980.403 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **16080.0** |
| prefill tokens/s(单 prefill worker) | 16080.0 |
| seq/s(请求速率) | 4.020 |
| seq/s/gpu | 0.5020 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.502 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 0.95 |
| 激活 activations | 2.95 |
| NCCL / 其他       | 4.20 |
| **合计**          | **38.03** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 3980.403 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2062.022 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 132.068 ms |
| MFU(Σ sol_math / 每步实测) | 52.74% |
| MBU(Σ sol_mem / 每步实测)  | 3.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 0.95 |
| 激活 activations  | 2.95 |
| NCCL / 其他        | 4.20 |
| **合计**           | **38.03** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3444.277 | 88.1% | 1 |
| MoE 计算 | 293.777 | 7.5% | 1 |
| GEMM | 119.164 | 3.0% | 3 |
| Elementwise / Norm | 35.717 | 0.9% | 3 |
| Attention | 17.150 | 0.4% | 5 |
| **合计** | **3910.085** | 100.0% | 13 |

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


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**12**

### 在 max_bs=12 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4950.801 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **77564.0** |
| prefill tokens/s(单 prefill worker) | 77564.0 |
| seq/s(请求速率) | 19.391 |
| seq/s/gpu | 2.4240 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.424 |

### 在 max_bs=12 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 5.68 |
| 激活 activations | 17.69 |
| NCCL / 其他       | 4.20 |
| **合计**          | **57.50** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=12 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=12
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
| TTFT(单请求 prefill) | 4950.801 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3101.853 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 100.014 ms |
| MFU(Σ sol_math / 每步实测) | 69.42% |
| MBU(Σ sol_mem / 每步实测)  | 2.24% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 5.68 |
| 激活 activations  | 17.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **57.50** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2075.251 | 46.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1401.807 | 31.4% | 1 |
| GEMM | 835.865 | 18.7% | 3 |
| Attention | 120.244 | 2.7% | 5 |
| Elementwise / Norm | 34.944 | 0.8% | 3 |
| **合计** | **4468.111** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.766922` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791466` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000772084` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.791466` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3879.472 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **4223256.0** |
| prefill tokens/s(单 prefill worker) | 4223256.0 |
| seq/s(请求速率) | 1055.814 |
| seq/s/gpu | 16.4970 |
| tokens/s/gpu(SDK 口径,仅首 token) | 16.497 |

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
| TTFT(单请求 prefill) | 3879.472 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 16.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1904.979 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 240.785 ms |
| MFU(Σ sol_math / 每步实测) | 51.92% |
| MBU(Σ sol_mem / 每步实测)  | 6.56% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3061.855 | 83.4% | 1 |
| MoE 计算 | 299.574 | 8.2% | 1 |
| GEMM | 133.023 | 3.6% | 3 |
| Elementwise / Norm | 122.518 | 3.3% | 3 |
| Attention | 52.158 | 1.4% | 5 |
| **合计** | **3669.128** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.790352` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797566` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797566` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**17**

### 在 max_bs=17 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4762.422 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **114228.0** |
| prefill tokens/s(单 prefill worker) | 114228.0 |
| seq/s(请求速率) | 28.557 |
| seq/s/gpu | 3.5700 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.570 |

### 在 max_bs=17 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 8.04 |
| 激活 activations | 25.06 |
| NCCL / 其他       | 4.20 |
| **合计**          | **67.24** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=17 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=17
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
| TTFT(单请求 prefill) | 4762.422 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2527.498 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 220.315 ms |
| MFU(Σ sol_math / 每步实测) | 54.70% |
| MBU(Σ sol_mem / 每步实测)  | 4.77% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 8.04 |
| 激活 activations  | 25.06 |
| NCCL / 其他        | 4.20 |
| **合计**           | **67.24** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3659.389 | 79.2% | 1 |
| MoE 计算 | 603.140 | 13.1% | 1 |
| GEMM | 245.062 | 5.3% | 3 |
| Elementwise / Norm | 77.854 | 1.7% | 3 |
| Attention | 35.053 | 0.8% | 5 |
| **合计** | **4620.498** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.784895` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79617` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.79617` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 1737.724 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 892.393 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 71.934 ms |
| MFU(Σ sol_math / 每步实测) | 52.16% |
| MBU(Σ sol_mem / 每步实测)  | 4.20% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1538.996 | 90.0% | 1 |
| MoE 计算 | 106.222 | 6.2% | 1 |
| GEMM | 43.786 | 2.6% | 3 |
| Elementwise / Norm | 15.522 | 0.9% | 3 |
| Attention | 6.296 | 0.4% | 5 |
| **合计** | **1710.823** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.728307` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.780785` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.780785` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**31**

### 在 max_bs=31 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4929.706 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **201228.0** |
| prefill tokens/s(单 prefill worker) | 201228.0 |
| seq/s(请求速率) | 50.307 |
| seq/s/gpu | 6.2880 |
| tokens/s/gpu(SDK 口径,仅首 token) | 6.288 |

### 在 max_bs=31 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 14.67 |
| 激活 activations | 45.69 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.50** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=31 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=31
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
| TTFT(单请求 prefill) | 4929.706 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 6.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2756.227 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 275.084 ms |
| MFU(Σ sol_math / 每步实测) | 58.99% |
| MBU(Σ sol_mem / 每步实测)  | 5.89% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 14.67 |
| 激活 activations  | 45.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.50** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2966.249 | 63.5% | 1 |
| MoE 计算 | 1100.400 | 23.5% | 1 |
| GEMM | 443.217 | 9.5% | 3 |
| Elementwise / Norm | 98.980 | 2.1% | 3 |
| Attention | 63.829 | 1.4% | 5 |
| **合计** | **4672.676** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.788083` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796987` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000852424` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796987` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4886.534 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **32744.0** |
| prefill tokens/s(单 prefill worker) | 32744.0 |
| seq/s(请求速率) | 8.186 |
| seq/s/gpu | 1.0230 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.023 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 2.37 |
| 激活 activations | 7.37 |
| NCCL / 其他       | 4.20 |
| **合计**          | **31.31** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=5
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
| TTFT(单请求 prefill) | 4886.534 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2453.385 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 104.972 ms |
| MFU(Σ sol_math / 每步实测) | 51.08% |
| MBU(Σ sol_mem / 每步实测)  | 2.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 2.37 |
| 激活 activations  | 7.37 |
| NCCL / 其他        | 4.20 |
| **合计**           | **31.31** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4483.986 | 93.4% | 1 |
| MoE 计算 | 175.532 | 3.7% | 1 |
| GEMM | 74.799 | 1.6% | 3 |
| Elementwise / Norm | 48.177 | 1.0% | 3 |
| Attention | 20.465 | 0.4% | 5 |
| **合计** | **4802.958** | 100.0% | 13 |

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


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3469.390 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **18448.0** |
| prefill tokens/s(单 prefill worker) | 18448.0 |
| seq/s(请求速率) | 4.612 |
| seq/s/gpu | 0.5760 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.576 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 0.95 |
| 激活 activations | 2.95 |
| NCCL / 其他       | 4.20 |
| **合计**          | **38.03** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 3469.390 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1783.545 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 113.201 ms |
| MFU(Σ sol_math / 每步实测) | 52.18% |
| MBU(Σ sol_mem / 每步实测)  | 3.31% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 0.95 |
| 激活 activations  | 2.95 |
| NCCL / 其他        | 4.20 |
| **合计**           | **38.03** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3075.513 | 90.0% | 1 |
| MoE 计算 | 212.444 | 6.2% | 1 |
| GEMM | 86.832 | 2.5% | 3 |
| Elementwise / Norm | 30.668 | 0.9% | 3 |
| Attention | 12.443 | 0.4% | 5 |
| **合计** | **3417.900** | 100.0% | 13 |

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


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**33**

### 在 max_bs=33 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4946.002 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1708048.0** |
| prefill tokens/s(单 prefill worker) | 1708048.0 |
| seq/s(请求速率) | 427.012 |
| seq/s/gpu | 6.6720 |
| tokens/s/gpu(SDK 口径,仅首 token) | 6.672 |

### 在 max_bs=33 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 15.61 |
| 激活 activations | 48.64 |
| NCCL / 其他       | 4.20 |
| **合计**          | **72.96** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=33 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=33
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
| TTFT(单请求 prefill) | 4946.002 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 6.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2707.675 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 292.643 ms |
| MFU(Σ sol_math / 每步实测) | 63.81% |
| MBU(Σ sol_mem / 每步实测)  | 6.90% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 15.61 |
| 激活 activations  | 48.64 |
| NCCL / 其他        | 4.20 |
| **合计**           | **72.96** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1777.156 | 41.9% | 1 |
| MoE 计算 | 1512.413 | 35.6% | 1 |
| GEMM | 630.172 | 14.9% | 3 |
| Attention | 175.197 | 4.1% | 5 |
| Elementwise / Norm | 148.563 | 3.5% | 3 |
| **合计** | **4243.502** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792031` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797993` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00120289` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797993` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**35**

### 在 max_bs=35 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4998.635 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1792488.0** |
| prefill tokens/s(单 prefill worker) | 1792488.0 |
| seq/s(请求速率) | 448.122 |
| seq/s/gpu | 7.0020 |
| tokens/s/gpu(SDK 口径,仅首 token) | 7.002 |

### 在 max_bs=35 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 16.56 |
| 激活 activations | 51.59 |
| NCCL / 其他       | 4.20 |
| **合计**          | **76.86** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=35 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=35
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
| TTFT(单请求 prefill) | 4998.635 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 7.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2722.933 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 310.314 ms |
| MFU(Σ sol_math / 每步实测) | 63.16% |
| MBU(Σ sol_mem / 每步实测)  | 7.20% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 16.56 |
| 激活 activations  | 51.59 |
| NCCL / 其他        | 4.20 |
| **合计**           | **76.86** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1884.712 | 43.7% | 1 |
| MoE 计算 | 1480.387 | 34.3% | 1 |
| GEMM | 616.828 | 14.3% | 3 |
| Attention | 171.490 | 4.0% | 5 |
| Elementwise / Norm | 157.544 | 3.7% | 3 |
| **合计** | **4310.962** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792482` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798107` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00120289` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798107` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**44**

### 在 max_bs=44 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4981.040 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **282672.0** |
| prefill tokens/s(单 prefill worker) | 282672.0 |
| seq/s(请求速率) | 70.668 |
| seq/s/gpu | 8.8330 |
| tokens/s/gpu(SDK 口径,仅首 token) | 8.833 |

### 在 max_bs=44 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 20.82 |
| 激活 activations | 64.86 |
| NCCL / 其他       | 4.20 |
| **合计**          | **107.25** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=44 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=44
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
| TTFT(单请求 prefill) | 4981.040 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 8.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2508.643 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 167.408 ms |
| MFU(Σ sol_math / 每步实测) | 51.87% |
| MBU(Σ sol_mem / 每步实测)  | 3.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 20.82 |
| 激活 activations  | 64.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **107.25** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4278.998 | 88.5% | 1 |
| MoE 计算 | 306.910 | 6.3% | 1 |
| GEMM | 130.718 | 2.7% | 3 |
| Elementwise / Norm | 84.348 | 1.7% | 3 |
| Attention | 35.671 | 0.7% | 5 |
| **合计** | **4836.645** | 100.0% | 13 |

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


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**19**

### 在 max_bs=19 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4880.371 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **996644.0** |
| prefill tokens/s(单 prefill worker) | 996644.0 |
| seq/s(请求速率) | 249.161 |
| seq/s/gpu | 3.8930 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.893 |

### 在 max_bs=19 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 8.99 |
| 激活 activations | 28.01 |
| NCCL / 其他       | 4.20 |
| **合计**          | **45.70** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=19 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=19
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
| TTFT(单请求 prefill) | 4880.371 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2656.927 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 239.334 ms |
| MFU(Σ sol_math / 每步实测) | 62.53% |
| MBU(Σ sol_mem / 每步实测)  | 5.63% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 8.99 |
| 激活 activations  | 28.01 |
| NCCL / 其他        | 4.20 |
| **合计**           | **45.70** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2046.047 | 48.2% | 1 |
| MoE 计算 | 1358.493 | 32.0% | 1 |
| GEMM | 565.962 | 13.3% | 3 |
| Attention | 157.382 | 3.7% | 5 |
| Elementwise / Norm | 121.245 | 2.9% | 3 |
| **合计** | **4249.129** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.790252` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79754` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00170303` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.79754` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4146.357 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **30872.0** |
| prefill tokens/s(单 prefill worker) | 30872.0 |
| seq/s(请求速率) | 7.718 |
| seq/s/gpu | 0.9650 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.965 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 1.89 |
| 激活 activations | 5.90 |
| NCCL / 其他       | 4.20 |
| **合计**          | **29.37** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=4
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
| TTFT(单请求 prefill) | 4146.357 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2101.504 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 102.380 ms |
| MFU(Σ sol_math / 每步实测) | 52.20% |
| MBU(Σ sol_mem / 每步实测)  | 2.54% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 1.89 |
| 激活 activations  | 5.90 |
| NCCL / 其他        | 4.20 |
| **合计**           | **29.37** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3587.685 | 89.1% | 1 |
| MoE 计算 | 255.784 | 6.4% | 1 |
| GEMM | 106.590 | 2.6% | 3 |
| Elementwise / Norm | 45.815 | 1.1% | 3 |
| Attention | 29.754 | 0.7% | 5 |
| **合计** | **4025.627** | 100.0% | 13 |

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

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4946.844 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **32344.0** |
| prefill tokens/s(单 prefill worker) | 32344.0 |
| seq/s(请求速率) | 8.086 |
| seq/s/gpu | 1.0110 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.011 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 2.37 |
| 激活 activations | 7.37 |
| NCCL / 其他       | 4.20 |
| **合计**          | **31.31** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=5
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
| TTFT(单请求 prefill) | 4946.844 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2493.655 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 93.133 ms |
| MFU(Σ sol_math / 每步实测) | 51.44% |
| MBU(Σ sol_mem / 每步实测)  | 1.92% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 2.37 |
| 激活 activations  | 7.37 |
| NCCL / 其他        | 4.20 |
| **合计**           | **31.31** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4483.986 | 92.5% | 1 |
| MoE 计算 | 209.215 | 4.3% | 1 |
| GEMM | 87.180 | 1.8% | 3 |
| Elementwise / Norm | 42.786 | 0.9% | 3 |
| Attention | 24.393 | 0.5% | 5 |
| **合计** | **4847.559** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.77283` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79303` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.0022691` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.79303` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | gb300 | b200_sxm | h20 | h20_96gb | h100_sxm | b300_sxm | ascend_950pr | gb200 | h200_sxm | h800_sxm | mi355x | l20 | rtx4090_48gb | mi308x | rtx5090 | rtx_pro_5000 | ppu_m890l | rtx_pro_6000 | ppu_m890p | ppu_m530 | rtx4090 | 对比(vs gb300) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 278 GiB | 180 GiB | 141 GiB | 96 GiB | 80 GiB | 288 GiB | 128 GiB | 185 GiB | 141 GiB | 80 GiB | 288 GiB | 48 GiB | 48 GiB | 192 GiB | 32 GiB | 72 GiB | 96 GiB | 96 GiB | 144 GiB | 64 GiB | 24 GiB | b200_sxm=0.65×, h20=0.51×, h20_96gb=0.35×, h100_sxm=0.29×, b300_sxm=1.04×, ascend_950pr=0.46×, gb200=0.67×, h200_sxm=0.51×, h800_sxm=0.29×, mi355x=1.04×, l20=0.17×, rtx4090_48gb=0.17×, mi308x=0.69×, rtx5090=0.12×, rtx_pro_5000=0.26×, ppu_m890l=0.35×, rtx_pro_6000=0.35×, ppu_m890p=0.52×, ppu_m530=0.23×, rtx4090=0.09× |
| HBM 带宽 | 8.0 TB/s | 8.0 TB/s | 4.1 TB/s | 4.1 TB/s | 3.4 TB/s | 8.0 TB/s | 1.6 TB/s | 8.0 TB/s | 4.8 TB/s | 3.4 TB/s | 8.0 TB/s | 0.9 TB/s | 1.0 TB/s | 5.3 TB/s | 1.8 TB/s | 1.3 TB/s | 3.4 TB/s | 1.6 TB/s | 3.4 TB/s | 2.4 TB/s | 1.0 TB/s | b200_sxm=1.00×, h20=0.51×, h20_96gb=0.51×, h100_sxm=0.42×, b300_sxm=1.00×, ascend_950pr=0.20×, gb200=1.00×, h200_sxm=0.60×, h800_sxm=0.42×, mi355x=1.00×, l20=0.11×, rtx4090_48gb=0.13×, mi308x=0.66×, rtx5090=0.23×, rtx_pro_5000=0.17×, ppu_m890l=0.42×, rtx_pro_6000=0.20×, ppu_m890p=0.42×, ppu_m530=0.30×, rtx4090=0.13× |
| BF16/FP16 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 148 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 425 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 989 TFLOPS | 2517 TFLOPS | 239 TFLOPS | 330 TFLOPS | 203 TFLOPS | 419 TFLOPS | 274 TFLOPS | 383 TFLOPS | 468 TFLOPS | 415 TFLOPS | 246 TFLOPS | 330 TFLOPS | b200_sxm=0.90×, h20=0.06×, h20_96gb=0.06×, h100_sxm=0.40×, b300_sxm=0.90×, ascend_950pr=0.17×, gb200=1.00×, h200_sxm=0.40×, h800_sxm=0.40×, mi355x=1.01×, l20=0.10×, rtx4090_48gb=0.13×, mi308x=0.08×, rtx5090=0.17×, rtx_pro_5000=0.11×, ppu_m890l=0.15×, rtx_pro_6000=0.19×, ppu_m890p=0.17×, ppu_m530=0.10×, rtx4090=0.13× |
| FP8 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 800 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 1979 TFLOPS | 5033 TFLOPS | 478 TFLOPS | 661 TFLOPS | 406 TFLOPS | 838 TFLOPS | 549 TFLOPS | 766 TFLOPS | 1000 TFLOPS | 830 TFLOPS | 491 TFLOPS | 661 TFLOPS | b200_sxm=0.90×, h20=0.06×, h20_96gb=0.06×, h100_sxm=0.40×, b300_sxm=0.90×, ascend_950pr=0.16×, gb200=1.00×, h200_sxm=0.40×, h800_sxm=0.40×, mi355x=1.01×, l20=0.10×, rtx4090_48gb=0.13×, mi308x=0.08×, rtx5090=0.17×, rtx_pro_5000=0.11×, ppu_m890l=0.15×, rtx_pro_6000=0.20×, ppu_m890p=0.17×, ppu_m530=0.10×, rtx4090=0.13× |
| FP4 TFLOPS | 15000 TFLOPS | 9000 TFLOPS | — | — | — | 13125 TFLOPS | 1600 TFLOPS | 10000 TFLOPS | — | — | 10066 TFLOPS | — | — | — | 1678 TFLOPS | 1098 TFLOPS | 1532 TFLOPS | 2000 TFLOPS | 1660 TFLOPS | 982 TFLOPS | — | b200_sxm=0.60×, h20=—, h20_96gb=—, h100_sxm=—, b300_sxm=0.88×, ascend_950pr=0.11×, gb200=0.67×, h200_sxm=—, h800_sxm=—, mi355x=0.67×, l20=—, rtx4090_48gb=—, mi308x=—, rtx5090=0.11×, rtx_pro_5000=0.07×, ppu_m890l=0.10×, rtx_pro_6000=0.13×, ppu_m890p=0.11×, ppu_m530=0.07×, rtx4090=— |
| TDP | 1400 W | 1000 W | 400 W | 500 W | 700 W | 1400 W | 600 W | 1200 W | 700 W | 700 W | 750 W | 275 W | 450 W | 650 W | 575 W | 250 W | 850 W | 600 W | 1000 W | 450 W | 450 W | b200_sxm=0.71×, h20=0.29×, h20_96gb=0.36×, h100_sxm=0.50×, b300_sxm=1.00×, ascend_950pr=0.43×, gb200=0.86×, h200_sxm=0.50×, h800_sxm=0.50×, mi355x=0.54×, l20=0.20×, rtx4090_48gb=0.32×, mi308x=0.46×, rtx5090=0.41×, rtx_pro_5000=0.18×, ppu_m890l=0.61×, rtx_pro_6000=0.43×, ppu_m890p=0.71×, ppu_m530=0.32×, rtx4090=0.32× |
| SM 架构版本 | 103 | 100 | 90 | 90 | 90 | 103 | 0 | 100 | 90 | 90 | 0 | 89 | 89 | 0 | 100 | 100 | 0 | 100 | 0 | 0 | 89 | — |
| 每节点 GPU 数 | 4 | 8 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 64 | 64 | 8 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 900 GB/s | 450 GB/s | 450 GB/s | 450 GB/s | 900 GB/s | 150 GB/s | 900 GB/s | 450 GB/s | 200 GB/s | 538 GB/s | 25 GB/s | 28 GB/s | 448 GB/s | 48 GB/s | 48 GB/s | 800 GB/s | 48 GB/s | 800 GB/s | 400 GB/s | 28 GB/s | b200_sxm=1.00×, h20=0.50×, h20_96gb=0.50×, h100_sxm=0.50×, b300_sxm=1.00×, ascend_950pr=0.17×, gb200=1.00×, h200_sxm=0.50×, h800_sxm=0.22×, mi355x=0.60×, l20=0.03×, rtx4090_48gb=0.03×, mi308x=0.50×, rtx5090=0.05×, rtx_pro_5000=0.05×, ppu_m890l=0.89×, rtx_pro_6000=0.05×, ppu_m890p=0.89×, ppu_m530=0.44×, rtx4090=0.03× |
| 节点间单 GPU 带宽 | 900 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 800 GB/s | 400 GB/s | 50 GB/s | b200_sxm=0.11×, h20=0.06×, h20_96gb=0.06×, h100_sxm=0.06×, b300_sxm=0.11×, ascend_950pr=0.06×, gb200=1.00×, h200_sxm=0.06×, h800_sxm=0.06×, mi355x=0.06×, l20=0.06×, rtx4090_48gb=0.06×, mi308x=0.06×, rtx5090=0.06×, rtx_pro_5000=0.06×, ppu_m890l=0.89×, rtx_pro_6000=0.06×, ppu_m890p=0.89×, ppu_m530=0.44×, rtx4090=0.06× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | nvswitch | fullmesh | pcie | pcie | fullmesh | pcie | pcie | icn_switch | pcie | icn_switch | icn_switch | pcie | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 32 GB/s | b200_sxm=2.00×, h20=1.00×, h20_96gb=1.00×, h100_sxm=1.00×, b300_sxm=2.00×, ascend_950pr=1.00×, gb200=1.00×, h200_sxm=1.00×, h800_sxm=1.00×, mi355x=1.00×, l20=0.50×, rtx4090_48gb=0.50×, mi308x=1.00×, rtx5090=1.00×, rtx_pro_5000=1.00×, ppu_m890l=2.00×, rtx_pro_6000=1.00×, ppu_m890p=2.00×, ppu_m530=2.00×, rtx4090=0.50× |

## 端到端对比

| 指标 | gb300 | b200_sxm | h20 | h20_96gb | h100_sxm | b300_sxm | ascend_950pr | gb200 | h200_sxm | h800_sxm | mi355x | l20 | rtx4090_48gb | mi308x | rtx5090 | rtx_pro_5000 | ppu_m890l | rtx_pro_6000 | ppu_m890p | ppu_m530 | rtx4090 | 对比(vs gb300) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **7** | **6** | **1** | **1** | **2** | **6** | **1** | **6** | **2** | **1** | **4** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 448 | 48 | 8 | 8 | 16 | 48 | 4 | 384 | 16 | 8 | 32 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 64 | 64 | 8 | — |
| TTFT | 4987.991 ms | 4657.584 ms | 7854.596 ms | 7854.596 ms | 3721.325 ms | 4494.126 ms | 4991.144 ms | 4432.210 ms | 3697.294 ms | 2818.860 ms | 4528.223 ms | 18285.369 ms | 15582.433 ms | 6104.533 ms | 9269.405 ms | 10359.720 ms | 2688.310 ms | 8952.924 ms | 2517.372 ms | 4375.087 ms | 15582.433 ms | b200_sxm=0.93×, h20=1.57×, h20_96gb=1.57×, h100_sxm=0.75×, b300_sxm=0.90×, ascend_950pr=1.00×, gb200=0.89×, h200_sxm=0.74×, h800_sxm=0.57×, mi355x=0.91×, l20=3.67×, rtx4090_48gb=3.12×, mi308x=1.22×, rtx5090=1.86×, rtx_pro_5000=2.08×, ppu_m890l=0.54×, rtx_pro_6000=1.79×, ppu_m890p=0.50×, ppu_m530=0.88×, rtx4090=3.12×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | b200_sxm=—, h20=—, h20_96gb=—, h100_sxm=—, b300_sxm=—, ascend_950pr=—, gb200=—, h200_sxm=—, h800_sxm=—, mi355x=—, l20=—, rtx4090_48gb=—, mi308x=—, rtx5090=—, rtx_pro_5000=—, ppu_m890l=—, rtx_pro_6000=—, ppu_m890p=—, ppu_m530=—, rtx4090=—  (越低越好) |
| tokens/s/gpu | 1.403 | 1.288 | 0.127 | 0.127 | 0.537 | 1.335 | 0.200 | 1.354 | 0.541 | 0.355 | 0.883 | 0.055 | 0.064 | 0.164 | 0.108 | 0.097 | 0.372 | 0.112 | 0.397 | 0.229 | 0.064 | b200_sxm=0.92×, h20=0.09×, h20_96gb=0.09×, h100_sxm=0.38×, b300_sxm=0.95×, ascend_950pr=0.14×, gb200=0.97×, h200_sxm=0.39×, h800_sxm=0.25×, mi355x=0.63×, l20=0.04×, rtx4090_48gb=0.05×, mi308x=0.12×, rtx5090=0.08×, rtx_pro_5000=0.07×, ppu_m890l=0.27×, rtx_pro_6000=0.08×, ppu_m890p=0.28×, ppu_m530=0.16×, rtx4090=0.05×  (越高越好) |
| Σ sol_math(SDK 口径) | 1858.146 ms | 1780.939 ms | 3040.357 ms | 3040.357 ms | 1561.212 ms | 1650.173 ms | 1986.796 ms | 1717.696 ms | 1561.212 ms | 1259.054 ms | 1933.310 ms | 8529.983 ms | 7337.004 ms | 2404.583 ms | 4152.022 ms | 4450.446 ms | 835.576 ms | 4061.197 ms | 787.829 ms | 1397.478 ms | 7337.004 ms | b200_sxm=0.96×, h20=1.64×, h20_96gb=1.64×, h100_sxm=0.84×, b300_sxm=0.89×, ascend_950pr=1.07×, gb200=0.92×, h200_sxm=0.84×, h800_sxm=0.68×, mi355x=1.04×, l20=4.59×, rtx4090_48gb=3.95×, mi308x=1.29×, rtx5090=2.23×, rtx_pro_5000=2.40×, ppu_m890l=0.45×, rtx_pro_6000=2.19×, ppu_m890p=0.42×, ppu_m530=0.75×, rtx4090=3.95×  (越低越好) |
| Σ sol_mem(SDK 口径) | 210.743 ms | 182.429 ms | 88.704 ms | 88.704 ms | 207.898 ms | 182.429 ms | 170.977 ms | 180.701 ms | 145.095 ms | 108.563 ms | 122.346 ms | 420.932 ms | 360.799 ms | 68.620 ms | 143.203 ms | 191.790 ms | 71.748 ms | 161.406 ms | 71.748 ms | 101.643 ms | 360.799 ms | b200_sxm=0.87×, h20=0.42×, h20_96gb=0.42×, h100_sxm=0.99×, b300_sxm=0.87×, ascend_950pr=0.81×, gb200=0.86×, h200_sxm=0.69×, h800_sxm=0.52×, mi355x=0.58×, l20=2.00×, rtx4090_48gb=1.71×, mi308x=0.33×, rtx5090=0.68×, rtx_pro_5000=0.91×, ppu_m890l=0.34×, rtx_pro_6000=0.77×, ppu_m890p=0.34×, ppu_m530=0.48×, rtx4090=1.71×  (越低越好) |
| MFU | 52.65 % | 54.49 % | 70.08 % | 70.08 % | 58.53 % | 53.15 % | 53.86 % | 53.99 % | 59.06 % | 54.96 % | 52.26 % | 52.96 % | 52.38 % | 67.92 % | 51.73 % | 52.59 % | 62.92 % | 51.34 % | 62.44 % | 61.99 % | 52.38 % | b200_sxm=1.04×, h20=1.33×, h20_96gb=1.33×, h100_sxm=1.11×, b300_sxm=1.01×, ascend_950pr=1.02×, gb200=1.03×, h200_sxm=1.12×, h800_sxm=1.04×, mi355x=0.99×, l20=1.01×, rtx4090_48gb=0.99×, mi308x=1.29×, rtx5090=0.98×, rtx_pro_5000=1.00×, ppu_m890l=1.20×, rtx_pro_6000=0.98×, ppu_m890p=1.19×, ppu_m530=1.18×, rtx4090=0.99×  (越高越好) |
| MBU | 5.97 % | 5.58 % | 2.04 % | 2.04 % | 7.79 % | 5.88 % | 4.64 % | 5.68 % | 5.49 % | 4.74 % | 3.31 % | 2.61 % | 2.58 % | 1.94 % | 1.78 % | 2.27 % | 5.40 % | 2.04 % | 5.69 % | 4.51 % | 2.58 % | b200_sxm=0.93×, h20=0.34×, h20_96gb=0.34×, h100_sxm=1.31×, b300_sxm=0.98×, ascend_950pr=0.78×, gb200=0.95×, h200_sxm=0.92×, h800_sxm=0.79×, mi355x=0.55×, l20=0.44×, rtx4090_48gb=0.43×, mi308x=0.32×, rtx5090=0.30×, rtx_pro_5000=0.38×, ppu_m890l=0.90×, rtx_pro_6000=0.34×, ppu_m890p=0.95×, ppu_m530=0.76×, rtx4090=0.43×  (越高越好) |
| 显存合计 / 容量 | 117.7 / 278 GiB (✅) | 115.0 / 180 GiB (✅) | 49.7 / 141 GiB (✅) | 49.7 / 96 GiB (✅) | 65.3 / 80 GiB (✅) | 115.0 / 288 GiB (✅) | 51.9 / 128 GiB (✅) | 102.2 / 185 GiB (✅) | 65.3 / 141 GiB (✅) | 49.7 / 80 GiB (✅) | 83.9 / 288 GiB (✅) | 49.7 / 48 GiB (❌ OOM) | 49.7 / 48 GiB (❌ OOM) | 49.7 / 192 GiB (✅) | 37.2 / 32 GiB (❌ OOM) | 37.2 / 72 GiB (✅) | 24.3 / 96 GiB (✅) | 37.2 / 96 GiB (✅) | 24.3 / 144 GiB (✅) | 24.3 / 64 GiB (✅) | 49.7 / 24 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | gb300 | b200_sxm | h20 | h20_96gb | h100_sxm | b300_sxm | ascend_950pr | gb200 | h200_sxm | h800_sxm | mi355x | l20 | rtx4090_48gb | mi308x | rtx5090 | rtx_pro_5000 | ppu_m890l | rtx_pro_6000 | ppu_m890p | ppu_m530 | rtx4090 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=7  TPOT=4987.99ms  tok/s/gpu=2874112.0 | max_bs=6  TPOT=4657.58ms  tok/s/gpu=329792.0 | — | — | — | — | — | — | max_bs=2  TPOT=3721.32ms  tok/s/gpu=137600.0 | max_bs=6  TPOT=4494.13ms  tok/s/gpu=341792.0 | max_bs=1  TPOT=4991.14ms  tok/s/gpu=25632.0 | max_bs=6  TPOT=4432.21ms  tok/s/gpu=2772416.0 | max_bs=2  TPOT=3697.29ms  tok/s/gpu=138464.0 | max_bs=1  TPOT=2818.86ms  tok/s/gpu=90816.0 | max_bs=4  TPOT=4528.22ms  tok/s/gpu=226144.0 | — | — | — | — | — | max_bs=1  TPOT=2688.31ms  tok/s/gpu=761824.0 | — | max_bs=1  TPOT=2517.37ms  tok/s/gpu=813536.0 | max_bs=1  TPOT=4375.09ms  tok/s/gpu=468096.0 | — |

## 大类耗时对比

| 算子大类 | gb300 | b200_sxm | h20 | h20_96gb | h100_sxm | b300_sxm | ascend_950pr | gb200 | h200_sxm | h800_sxm | mi355x | l20 | rtx4090_48gb | mi308x | rtx5090 | rtx_pro_5000 | ppu_m890l | rtx_pro_6000 | ppu_m890p | ppu_m530 | rtx4090 | 差值(vs gb300) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2679.433 ms | 2297.011 ms | 767.324 ms | 767.324 ms | 1532.167 ms | 2297.011 ms | 2788.696 ms | 2297.011 ms | 1532.167 ms | 1723.378 ms | 3112.675 ms | 13769.666 ms | 12294.610 ms | 935.365 ms | 7172.889 ms | 7172.889 ms | 432.705 ms | 7172.889 ms | 432.705 ms | 862.929 ms | 12294.610 ms | -382.422 ms | 0.86× |
| MoE 计算 | 262.127 ms | 374.467 ms | 1897.639 ms | 1897.639 ms | 567.949 ms | 256.778 ms | 351.063 ms | 337.021 ms | 567.949 ms | 283.831 ms | 223.207 ms | 1175.107 ms | 849.775 ms | 1383.500 ms | 334.744 ms | 511.568 ms | 366.646 ms | 280.851 ms | 338.374 ms | 571.997 ms | 849.775 ms | +112.340 ms | 1.43× |
| Attention | 364.214 ms | 346.878 ms | 878.686 ms | 878.686 ms | 263.088 ms | 346.878 ms | 325.208 ms | 312.205 ms | 263.088 ms | 131.552 ms | 206.822 ms | 544.180 ms | 393.564 ms | 640.658 ms | 310.467 ms | 473.823 ms | 339.636 ms | 260.196 ms | 313.458 ms | 529.776 ms | 393.564 ms | -17.336 ms | 0.95× |
| GEMM | 116.397 ms | 158.022 ms | 764.327 ms | 764.327 ms | 230.760 ms | 112.253 ms | 146.918 ms | 143.459 ms | 228.757 ms | 115.342 ms | 95.072 ms | 476.232 ms | 346.965 ms | 557.243 ms | 139.488 ms | 213.179 ms | 152.769 ms | 119.632 ms | 140.989 ms | 238.300 ms | 346.965 ms | +41.625 ms | 1.36× |
| Elementwise / Norm | 107.250 ms | 91.982 ms | 30.166 ms | 30.166 ms | 73.296 ms | 91.982 ms | 76.714 ms | 91.982 ms | 51.268 ms | 36.836 ms | 61.446 ms | 141.744 ms | 121.548 ms | 23.421 ms | 68.232 ms | 91.255 ms | 36.299 ms | 76.858 ms | 36.299 ms | 51.268 ms | 121.548 ms | -15.268 ms | 0.86× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`b200_sxm` 单卡吞吐(tokens/s/gpu)= **1.3**,`gb300` = **1.4**,后者高 **1.09×**。问:为什么 `b200_sxm` 吞吐更低?

### 第一步:`b200_sxm` 的 max batch 受什么限制?

- **TTFT SLO 限制**:在 bs=6 时 TTFT 已 = **4657.58 ms**,逼近 SLO,再加 batch 会超标。  此时显存只占 115.0 / 180 GiB,HBM 还有富余 → **瓶颈不在显存,而在延时**。

### 第二步:在各自 max_bs 上,哪个 stage 占了 `b200_sxm` 的 TTFT?

| 算子大类 | `b200_sxm` ms(占比) | `gb300` ms(占比) |
|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2297.011  (70.3%) | 2679.433  (75.9%) |
| MoE 计算 | 374.467  (11.5%) | 262.127  (7.4%) |
| Attention | 346.878  (10.6%) | 364.214  (10.3%) |
| GEMM | 158.022  (4.8%) | 116.397  (3.3%) |
| Elementwise / Norm | 91.982  (2.8%) | 107.250  (3.0%) |

### 第三步:根因 —— 哪个硬件轴让 `b200_sxm` 受限?

- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`b200_sxm` 耗 **2297.01 ms**,占 70%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `b200_sxm` 此轴 = 5.000e+15,`gb300` = 4.500e+15(差 **0.90×**)。  若 `b200_sxm` 拥有 `gb300` 的 tc_flops,这段延时会降到 ≈ 2552.23 ms(省 -255.22 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`b200_sxm` 耗 **374.47 ms**,占 11%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `b200_sxm` 此轴 = 5.000e+15,`gb300` = 4.500e+15(差 **0.90×**)。  若 `b200_sxm` 拥有 `gb300` 的 tc_flops,这段延时会降到 ≈ 416.07 ms(省 -41.61 ms),TTFT 放松后 max batch 才能拉大。
- **Attention**(`b200_sxm` 耗 **346.88 ms**,占 11%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `b200_sxm` 此轴 = 5.000e+15,`gb300` = 4.500e+15(差 **0.90×**)。  若 `b200_sxm` 拥有 `gb300` 的 tc_flops,这段延时会降到 ≈ 385.42 ms(省 -38.54 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**7**

### 在 max_bs=7 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4987.991 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **2874112.0** |
| prefill tokens/s(单 prefill worker) | 2874112.0 |
| seq/s(请求速率) | 89.816 |
| seq/s/gpu | 1.4030 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.403 |

### 在 max_bs=7 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 26.49 |
| 激活 activations | 82.54 |
| NCCL / 其他       | 4.20 |
| **合计**          | **117.74** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=7 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=7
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
| TTFT(单请求 prefill) | 4987.991 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1858.146 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 210.743 ms |
| MFU(Σ sol_math / 每步实测) | 52.65% |
| MBU(Σ sol_mem / 每步实测)  | 5.97% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 26.49 |
| 激活 activations  | 82.54 |
| NCCL / 其他        | 4.20 |
| **合计**           | **117.74** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2679.433 | 75.9% | 1 |
| Attention | 364.214 | 10.3% | 5 |
| MoE 计算 | 262.127 | 7.4% | 1 |
| GEMM | 116.397 | 3.3% | 3 |
| Elementwise / Norm | 107.250 | 3.0% | 3 |
| **合计** | **3529.422** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.788993` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79722` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.79722` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4657.584 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **329792.0** |
| prefill tokens/s(单 prefill worker) | 329792.0 |
| seq/s(请求速率) | 10.306 |
| seq/s/gpu | 1.2880 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.288 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 22.71 |
| 激活 activations | 70.75 |
| NCCL / 其他       | 4.20 |
| **合计**          | **115.04** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=6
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
| TTFT(单请求 prefill) | 4657.584 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1780.939 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 182.429 ms |
| MFU(Σ sol_math / 每步实测) | 54.49% |
| MBU(Σ sol_mem / 每步实测)  | 5.58% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2297.011 | 70.3% | 1 |
| MoE 计算 | 374.467 | 11.5% | 1 |
| Attention | 346.878 | 10.6% | 5 |
| GEMM | 158.022 | 4.8% | 3 |
| Elementwise / Norm | 91.982 | 2.8% | 3 |
| **合计** | **3268.360** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.787188` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796758` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796758` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 7854.596 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3040.357 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 88.704 ms |
| MFU(Σ sol_math / 每步实测) | 70.08% |
| MBU(Σ sol_mem / 每步实测)  | 2.04% |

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
| MoE 计算 | 1897.639 | 43.7% | 1 |
| Attention | 878.686 | 20.3% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 767.324 | 17.7% | 1 |
| GEMM | 764.327 | 17.6% | 3 |
| Elementwise / Norm | 30.166 | 0.7% | 3 |
| **合计** | **4338.141** | 100.0% | 13 |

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


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 7854.596 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3040.357 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 88.704 ms |
| MFU(Σ sol_math / 每步实测) | 70.08% |
| MBU(Σ sol_mem / 每步实测)  | 2.04% |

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
| MoE 计算 | 1897.639 | 43.7% | 1 |
| Attention | 878.686 | 20.3% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 767.324 | 17.7% | 1 |
| GEMM | 764.327 | 17.6% | 3 |
| Elementwise / Norm | 30.166 | 0.7% | 3 |
| **合计** | **4338.141** | 100.0% | 13 |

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


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3721.325 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **137600.0** |
| prefill tokens/s(单 prefill worker) | 137600.0 |
| seq/s(请求速率) | 4.300 |
| seq/s/gpu | 0.5370 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.537 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 7.57 |
| 激活 activations | 23.58 |
| NCCL / 其他       | 4.20 |
| **合计**          | **65.29** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 3721.325 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1561.212 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 207.898 ms |
| MFU(Σ sol_math / 每步实测) | 58.53% |
| MBU(Σ sol_mem / 每步实测)  | 7.79% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1532.167 | 57.4% | 1 |
| MoE 计算 | 567.949 | 21.3% | 1 |
| Attention | 263.088 | 9.9% | 5 |
| GEMM | 230.760 | 8.7% | 3 |
| Elementwise / Norm | 73.296 | 2.7% | 3 |
| **合计** | **2667.260** | 100.0% | 13 |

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


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4494.126 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **341792.0** |
| prefill tokens/s(单 prefill worker) | 341792.0 |
| seq/s(请求速率) | 10.681 |
| seq/s/gpu | 1.3350 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.335 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 22.71 |
| 激活 activations | 70.75 |
| NCCL / 其他       | 4.20 |
| **合计**          | **115.04** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=6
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
| TTFT(单请求 prefill) | 4494.126 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1650.173 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 182.429 ms |
| MFU(Σ sol_math / 每步实测) | 53.15% |
| MBU(Σ sol_mem / 每步实测)  | 5.88% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2297.011 | 74.0% | 1 |
| Attention | 346.878 | 11.2% | 5 |
| MoE 计算 | 256.778 | 8.3% | 1 |
| GEMM | 112.253 | 3.6% | 3 |
| Elementwise / Norm | 91.982 | 3.0% | 3 |
| **合计** | **3104.902** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.787188` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796758` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796758` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4991.144 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **25632.0** |
| prefill tokens/s(单 prefill worker) | 25632.0 |
| seq/s(请求速率) | 0.801 |
| seq/s/gpu | 0.2000 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.200 |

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
| TTFT(单请求 prefill) | 4991.144 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1986.796 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 170.977 ms |
| MFU(Σ sol_math / 每步实测) | 53.86% |
| MBU(Σ sol_mem / 每步实测)  | 4.64% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2788.696 | 75.6% | 1 |
| MoE 计算 | 351.063 | 9.5% | 1 |
| Attention | 325.208 | 8.8% | 5 |
| GEMM | 146.918 | 4.0% | 3 |
| Elementwise / Norm | 76.714 | 2.1% | 3 |
| **合计** | **3688.599** | 100.0% | 13 |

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


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4432.210 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **2772416.0** |
| prefill tokens/s(单 prefill worker) | 2772416.0 |
| seq/s(请求速率) | 86.638 |
| seq/s/gpu | 1.3540 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.354 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 22.71 |
| 激活 activations | 70.75 |
| NCCL / 其他       | 4.20 |
| **合计**          | **102.16** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=6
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
| TTFT(单请求 prefill) | 4432.210 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1717.696 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 180.701 ms |
| MFU(Σ sol_math / 每步实测) | 53.99% |
| MBU(Σ sol_mem / 每步实测)  | 5.68% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2297.011 | 72.2% | 1 |
| MoE 计算 | 337.021 | 10.6% | 1 |
| Attention | 312.205 | 9.8% | 5 |
| GEMM | 143.459 | 4.5% | 3 |
| Elementwise / Norm | 91.982 | 2.9% | 3 |
| **合计** | **3181.678** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.787188` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796758` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796758` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3697.294 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **138464.0** |
| prefill tokens/s(单 prefill worker) | 138464.0 |
| seq/s(请求速率) | 4.327 |
| seq/s/gpu | 0.5410 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.541 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 7.57 |
| 激活 activations | 23.58 |
| NCCL / 其他       | 4.20 |
| **合计**          | **65.29** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 3697.294 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1561.212 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 145.095 ms |
| MFU(Σ sol_math / 每步实测) | 59.06% |
| MBU(Σ sol_mem / 每步实测)  | 5.49% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1532.167 | 58.0% | 1 |
| MoE 计算 | 567.949 | 21.5% | 1 |
| Attention | 263.088 | 10.0% | 5 |
| GEMM | 228.757 | 8.7% | 3 |
| Elementwise / Norm | 51.268 | 1.9% | 3 |
| **合计** | **2643.229** | 100.0% | 13 |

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


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2818.860 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **90816.0** |
| prefill tokens/s(单 prefill worker) | 90816.0 |
| seq/s(请求速率) | 2.838 |
| seq/s/gpu | 0.3550 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.355 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 3.78 |
| 激活 activations | 11.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **49.71** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 2818.860 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1259.054 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 108.563 ms |
| MFU(Σ sol_math / 每步实测) | 54.96% |
| MBU(Σ sol_mem / 每步实测)  | 4.74% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **49.71** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1723.378 | 75.2% | 1 |
| MoE 计算 | 283.831 | 12.4% | 1 |
| Attention | 131.552 | 5.7% | 5 |
| GEMM | 115.342 | 5.0% | 3 |
| Elementwise / Norm | 36.836 | 1.6% | 3 |
| **合计** | **2290.939** | 100.0% | 13 |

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


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4528.223 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **226144.0** |
| prefill tokens/s(单 prefill worker) | 226144.0 |
| seq/s(请求速率) | 7.067 |
| seq/s/gpu | 0.8830 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.883 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 15.14 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **83.88** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=4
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
| TTFT(单请求 prefill) | 4528.223 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1933.310 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 122.346 ms |
| MFU(Σ sol_math / 每步实测) | 52.26% |
| MBU(Σ sol_mem / 每步实测)  | 3.31% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 15.14 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.88** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3112.675 | 84.1% | 1 |
| MoE 计算 | 223.207 | 6.0% | 1 |
| Attention | 206.822 | 5.6% | 5 |
| GEMM | 95.072 | 2.6% | 3 |
| Elementwise / Norm | 61.446 | 1.7% | 3 |
| **合计** | **3699.222** | 100.0% | 13 |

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


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 18285.369 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8529.983 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 420.932 ms |
| MFU(Σ sol_math / 每步实测) | 52.96% |
| MBU(Σ sol_mem / 每步实测)  | 2.61% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **49.71** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 13769.666 | 85.5% | 1 |
| MoE 计算 | 1175.107 | 7.3% | 1 |
| Attention | 544.180 | 3.4% | 5 |
| GEMM | 476.232 | 3.0% | 3 |
| Elementwise / Norm | 141.744 | 0.9% | 3 |
| **合计** | **16106.930** | 100.0% | 13 |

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


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 15582.433 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7337.004 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 360.799 ms |
| MFU(Σ sol_math / 每步实测) | 52.38% |
| MBU(Σ sol_mem / 每步实测)  | 2.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **49.71** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12294.610 | 87.8% | 1 |
| MoE 计算 | 849.775 | 6.1% | 1 |
| Attention | 393.564 | 2.8% | 5 |
| GEMM | 346.965 | 2.5% | 3 |
| Elementwise / Norm | 121.548 | 0.9% | 3 |
| **合计** | **14006.462** | 100.0% | 13 |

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


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 6104.533 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2404.583 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 68.620 ms |
| MFU(Σ sol_math / 每步实测) | 67.92% |
| MBU(Σ sol_mem / 每步实测)  | 1.94% |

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
| MoE 计算 | 1383.500 | 39.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 935.365 | 26.4% | 1 |
| Attention | 640.658 | 18.1% | 5 |
| GEMM | 557.243 | 15.7% | 3 |
| Elementwise / Norm | 23.421 | 0.7% | 3 |
| **合计** | **3540.188** | 100.0% | 13 |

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


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 9269.405 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4152.022 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 143.203 ms |
| MFU(Σ sol_math / 每步实测) | 51.73% |
| MBU(Σ sol_mem / 每步实测)  | 1.78% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **37.16** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7172.889 | 89.4% | 1 |
| MoE 计算 | 334.744 | 4.2% | 1 |
| Attention | 310.467 | 3.9% | 5 |
| GEMM | 139.488 | 1.7% | 3 |
| Elementwise / Norm | 68.232 | 0.9% | 3 |
| **合计** | **8025.821** | 100.0% | 13 |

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


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 10359.720 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4450.446 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 191.790 ms |
| MFU(Σ sol_math / 每步实测) | 52.59% |
| MBU(Σ sol_mem / 每步实测)  | 2.27% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7172.889 | 84.8% | 1 |
| MoE 计算 | 511.568 | 6.0% | 1 |
| Attention | 473.823 | 5.6% | 5 |
| GEMM | 213.179 | 2.5% | 3 |
| Elementwise / Norm | 91.255 | 1.1% | 3 |
| **合计** | **8462.714** | 100.0% | 13 |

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


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2688.310 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **761824.0** |
| prefill tokens/s(单 prefill worker) | 761824.0 |
| seq/s(请求速率) | 23.807 |
| seq/s/gpu | 0.3720 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.372 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 3.78 |
| 激活 activations | 11.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **24.28** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 2688.310 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 835.576 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 71.748 ms |
| MFU(Σ sol_math / 每步实测) | 62.92% |
| MBU(Σ sol_mem / 每步实测)  | 5.40% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **24.28** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 432.705 | 32.6% | 1 |
| MoE 计算 | 366.646 | 27.6% | 1 |
| Attention | 339.636 | 25.6% | 5 |
| GEMM | 152.769 | 11.5% | 3 |
| Elementwise / Norm | 36.299 | 2.7% | 3 |
| **合计** | **1328.054** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.76812` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791784` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00120289` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.791784` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 8952.924 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4061.197 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 161.406 ms |
| MFU(Σ sol_math / 每步实测) | 51.34% |
| MBU(Σ sol_mem / 每步实测)  | 2.04% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7172.889 | 90.7% | 1 |
| MoE 计算 | 280.851 | 3.6% | 1 |
| Attention | 260.196 | 3.3% | 5 |
| GEMM | 119.632 | 1.5% | 3 |
| Elementwise / Norm | 76.858 | 1.0% | 3 |
| **合计** | **7910.426** | 100.0% | 13 |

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


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2517.372 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **813536.0** |
| prefill tokens/s(单 prefill worker) | 813536.0 |
| seq/s(请求速率) | 25.423 |
| seq/s/gpu | 0.3970 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.397 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 3.78 |
| 激活 activations | 11.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **24.28** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 2517.372 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 787.829 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 71.748 ms |
| MFU(Σ sol_math / 每步实测) | 62.44% |
| MBU(Σ sol_mem / 每步实测)  | 5.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **24.28** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 432.705 | 34.3% | 1 |
| MoE 计算 | 338.374 | 26.8% | 1 |
| Attention | 313.458 | 24.8% | 5 |
| GEMM | 140.989 | 11.2% | 3 |
| Elementwise / Norm | 36.299 | 2.9% | 3 |
| **合计** | **1261.826** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.76812` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791784` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00120289` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.791784` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4375.087 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **468096.0** |
| prefill tokens/s(单 prefill worker) | 468096.0 |
| seq/s(请求速率) | 14.628 |
| seq/s/gpu | 0.2290 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.229 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 3.78 |
| 激活 activations | 11.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **24.28** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 4375.087 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1397.478 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 101.643 ms |
| MFU(Σ sol_math / 每步实测) | 61.99% |
| MBU(Σ sol_mem / 每步实测)  | 4.51% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 3.78 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **24.28** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 862.929 | 38.3% | 1 |
| MoE 计算 | 571.997 | 25.4% | 1 |
| Attention | 529.776 | 23.5% | 5 |
| GEMM | 238.300 | 10.6% | 3 |
| Elementwise / Norm | 51.268 | 2.3% | 3 |
| **合计** | **2254.270** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.77723` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.794183` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00170303` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.794183` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 15582.433 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7337.004 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 360.799 ms |
| MFU(Σ sol_math / 每步实测) | 52.38% |
| MBU(Σ sol_mem / 每步实测)  | 2.58% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12294.610 | 87.8% | 1 |
| MoE 计算 | 849.775 | 6.1% | 1 |
| Attention | 393.564 | 2.8% | 5 |
| GEMM | 346.965 | 2.5% | 3 |
| Elementwise / Norm | 121.548 | 0.9% | 3 |
| **合计** | **14006.462** | 100.0% | 13 |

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

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h20_96gb | b300_sxm | b200_sxm | ppu_m890l | gb300 | gb200 | mi308x | h800_sxm | rtx5090 | ppu_m530 | l20 | mi355x | h100_sxm | ascend_950pr | h200_sxm | ppu_m890p | rtx_pro_6000 | rtx_pro_5000 | rtx4090 | rtx4090_48gb | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 288 GiB | 180 GiB | 96 GiB | 278 GiB | 185 GiB | 192 GiB | 80 GiB | 32 GiB | 64 GiB | 48 GiB | 288 GiB | 80 GiB | 128 GiB | 141 GiB | 144 GiB | 96 GiB | 72 GiB | 24 GiB | 48 GiB | h20_96gb=0.68×, b300_sxm=2.04×, b200_sxm=1.28×, ppu_m890l=0.68×, gb300=1.97×, gb200=1.31×, mi308x=1.36×, h800_sxm=0.57×, rtx5090=0.23×, ppu_m530=0.45×, l20=0.34×, mi355x=2.04×, h100_sxm=0.57×, ascend_950pr=0.91×, h200_sxm=1.00×, ppu_m890p=1.02×, rtx_pro_6000=0.68×, rtx_pro_5000=0.51×, rtx4090=0.17×, rtx4090_48gb=0.34× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 8.0 TB/s | 5.3 TB/s | 3.4 TB/s | 1.8 TB/s | 2.4 TB/s | 0.9 TB/s | 8.0 TB/s | 3.4 TB/s | 1.6 TB/s | 4.8 TB/s | 3.4 TB/s | 1.6 TB/s | 1.3 TB/s | 1.0 TB/s | 1.0 TB/s | h20_96gb=1.00×, b300_sxm=1.95×, b200_sxm=1.95×, ppu_m890l=0.83×, gb300=1.95×, gb200=1.95×, mi308x=1.29×, h800_sxm=0.82×, rtx5090=0.44×, ppu_m530=0.59×, l20=0.21×, mi355x=1.95×, h100_sxm=0.82×, ascend_950pr=0.39×, h200_sxm=1.17×, ppu_m890p=0.83×, rtx_pro_6000=0.39×, rtx_pro_5000=0.33×, rtx4090=0.25×, rtx4090_48gb=0.25× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 383 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 203 TFLOPS | 989 TFLOPS | 419 TFLOPS | 246 TFLOPS | 239 TFLOPS | 2517 TFLOPS | 989 TFLOPS | 425 TFLOPS | 989 TFLOPS | 415 TFLOPS | 468 TFLOPS | 274 TFLOPS | 330 TFLOPS | 330 TFLOPS | h20_96gb=1.00×, b300_sxm=15.20×, b200_sxm=15.20×, ppu_m890l=2.59×, gb300=16.89×, gb200=16.89×, mi308x=1.37×, h800_sxm=6.68×, rtx5090=2.83×, ppu_m530=1.66×, l20=1.61×, mi355x=17.00×, h100_sxm=6.68×, ascend_950pr=2.87×, h200_sxm=6.68×, ppu_m890p=2.80×, rtx_pro_6000=3.16×, rtx_pro_5000=1.85×, rtx4090=2.23×, rtx4090_48gb=2.23× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 766 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 406 TFLOPS | 1979 TFLOPS | 838 TFLOPS | 491 TFLOPS | 478 TFLOPS | 5033 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 1978 TFLOPS | 830 TFLOPS | 1000 TFLOPS | 549 TFLOPS | 661 TFLOPS | 661 TFLOPS | h20_96gb=1.00×, b300_sxm=15.20×, b200_sxm=15.20×, ppu_m890l=2.59×, gb300=16.89×, gb200=16.89×, mi308x=1.37×, h800_sxm=6.69×, rtx5090=2.83×, ppu_m530=1.66×, l20=1.61×, mi355x=17.00×, h100_sxm=6.68×, ascend_950pr=2.70×, h200_sxm=6.68×, ppu_m890p=2.80×, rtx_pro_6000=3.38×, rtx_pro_5000=1.85×, rtx4090=2.23×, rtx4090_48gb=2.23× |
| FP4 TFLOPS | — | — | 13125 TFLOPS | 9000 TFLOPS | 1532 TFLOPS | 15000 TFLOPS | 10000 TFLOPS | — | — | 1678 TFLOPS | 982 TFLOPS | — | 10066 TFLOPS | — | 1600 TFLOPS | — | 1660 TFLOPS | 2000 TFLOPS | 1098 TFLOPS | — | — | h20_96gb=—, b300_sxm=—, b200_sxm=—, ppu_m890l=—, gb300=—, gb200=—, mi308x=—, h800_sxm=—, rtx5090=—, ppu_m530=—, l20=—, mi355x=—, h100_sxm=—, ascend_950pr=—, h200_sxm=—, ppu_m890p=—, rtx_pro_6000=—, rtx_pro_5000=—, rtx4090=—, rtx4090_48gb=— |
| TDP | 400 W | 500 W | 1400 W | 1000 W | 850 W | 1400 W | 1200 W | 650 W | 700 W | 575 W | 450 W | 275 W | 750 W | 700 W | 600 W | 700 W | 1000 W | 600 W | 250 W | 450 W | 450 W | h20_96gb=1.25×, b300_sxm=3.50×, b200_sxm=2.50×, ppu_m890l=2.12×, gb300=3.50×, gb200=3.00×, mi308x=1.62×, h800_sxm=1.75×, rtx5090=1.44×, ppu_m530=1.12×, l20=0.69×, mi355x=1.88×, h100_sxm=1.75×, ascend_950pr=1.50×, h200_sxm=1.75×, ppu_m890p=2.50×, rtx_pro_6000=1.50×, rtx_pro_5000=0.62×, rtx4090=1.12×, rtx4090_48gb=1.12× |
| SM 架构版本 | 90 | 90 | 103 | 100 | 0 | 103 | 100 | 0 | 90 | 100 | 0 | 89 | 0 | 90 | 0 | 90 | 0 | 100 | 100 | 89 | 89 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 64 | 4 | 4 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 4 | 8 | 64 | 8 | 8 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 800 GB/s | 900 GB/s | 900 GB/s | 448 GB/s | 200 GB/s | 48 GB/s | 400 GB/s | 25 GB/s | 538 GB/s | 450 GB/s | 150 GB/s | 450 GB/s | 800 GB/s | 48 GB/s | 48 GB/s | 28 GB/s | 28 GB/s | h20_96gb=1.00×, b300_sxm=2.00×, b200_sxm=2.00×, ppu_m890l=1.78×, gb300=2.00×, gb200=2.00×, mi308x=1.00×, h800_sxm=0.44×, rtx5090=0.11×, ppu_m530=0.89×, l20=0.06×, mi355x=1.19×, h100_sxm=1.00×, ascend_950pr=0.33×, h200_sxm=1.00×, ppu_m890p=1.78×, rtx_pro_6000=0.11×, rtx_pro_5000=0.11×, rtx4090=0.06×, rtx4090_48gb=0.06× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 100 GB/s | 100 GB/s | 800 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | h20_96gb=1.00×, b300_sxm=2.00×, b200_sxm=2.00×, ppu_m890l=16.00×, gb300=18.00×, gb200=18.00×, mi308x=1.00×, h800_sxm=1.00×, rtx5090=1.00×, ppu_m530=8.00×, l20=1.00×, mi355x=1.00×, h100_sxm=1.00×, ascend_950pr=1.00×, h200_sxm=1.00×, ppu_m890p=16.00×, rtx_pro_6000=1.00×, rtx_pro_5000=1.00×, rtx4090=1.00×, rtx4090_48gb=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | icn_switch | nvswitch | nvswitch | fullmesh | nvswitch | pcie | icn_switch | pcie | fullmesh | nvswitch | fullmesh | nvswitch | icn_switch | pcie | pcie | pcie | pcie | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | h20_96gb=1.00×, b300_sxm=2.00×, b200_sxm=2.00×, ppu_m890l=2.00×, gb300=1.00×, gb200=1.00×, mi308x=1.00×, h800_sxm=1.00×, rtx5090=1.00×, ppu_m530=2.00×, l20=0.50×, mi355x=1.00×, h100_sxm=1.00×, ascend_950pr=1.00×, h200_sxm=1.00×, ppu_m890p=2.00×, rtx_pro_6000=1.00×, rtx_pro_5000=1.00×, rtx4090=0.50×, rtx4090_48gb=0.50× |

## 端到端对比

| 指标 | h20 | h20_96gb | b300_sxm | b200_sxm | ppu_m890l | gb300 | gb200 | mi308x | h800_sxm | rtx5090 | ppu_m530 | l20 | mi355x | h100_sxm | ascend_950pr | h200_sxm | ppu_m890p | rtx_pro_6000 | rtx_pro_5000 | rtx4090 | rtx4090_48gb | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **2** | **2** | **1** | **2** | **2** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 8 | 16 | 16 | 64 | 128 | 128 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 4 | 8 | 64 | 8 | 8 | 8 | 8 | — |
| TTFT | 24489.246 ms | 24489.246 ms | 4153.623 ms | 4262.595 ms | 8766.175 ms | 3892.751 ms | 3996.770 ms | 18608.850 ms | 6946.403 ms | 21636.681 ms | 14041.131 ms | 42005.588 ms | 2783.458 ms | 5036.021 ms | 13227.482 ms | 5011.989 ms | 8162.526 ms | 20500.925 ms | 25450.861 ms | 35093.569 ms | 35093.569 ms | h20_96gb=1.00×, b300_sxm=0.17×, b200_sxm=0.17×, ppu_m890l=0.36×, gb300=0.16×, gb200=0.16×, mi308x=0.76×, h800_sxm=0.28×, rtx5090=0.88×, ppu_m530=0.57×, l20=1.72×, mi355x=0.11×, h100_sxm=0.21×, ascend_950pr=0.54×, h200_sxm=0.20×, ppu_m890p=0.33×, rtx_pro_6000=0.84×, rtx_pro_5000=1.04×, rtx4090=1.43×, rtx4090_48gb=1.43×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20_96gb=—, b300_sxm=—, b200_sxm=—, ppu_m890l=—, gb300=—, gb200=—, mi308x=—, h800_sxm=—, rtx5090=—, ppu_m530=—, l20=—, mi355x=—, h100_sxm=—, ascend_950pr=—, h200_sxm=—, ppu_m890p=—, rtx_pro_6000=—, rtx_pro_5000=—, rtx4090=—, rtx4090_48gb=—  (越低越好) |
| tokens/s/gpu | 0.041 | 0.041 | 0.482 | 0.469 | 0.114 | 0.514 | 0.500 | 0.054 | 0.144 | 0.046 | 0.071 | 0.024 | 0.359 | 0.199 | 0.076 | 0.200 | 0.123 | 0.049 | 0.039 | 0.028 | 0.028 | h20_96gb=1.00×, b300_sxm=11.76×, b200_sxm=11.44×, ppu_m890l=2.78×, gb300=12.54×, gb200=12.20×, mi308x=1.32×, h800_sxm=3.51×, rtx5090=1.12×, ppu_m530=1.73×, l20=0.59×, mi355x=8.76×, h100_sxm=4.85×, ascend_950pr=1.85×, h200_sxm=4.88×, ppu_m890p=3.00×, rtx_pro_6000=1.20×, rtx_pro_5000=0.95×, rtx4090=0.68×, rtx4090_48gb=0.68×  (越高越好) |
| Σ sol_math(SDK 口径) | 7133.717 ms | 7133.717 ms | 1239.220 ms | 1326.398 ms | 2077.296 ms | 1187.152 ms | 1270.367 ms | 5576.538 ms | 2674.552 ms | 8675.186 ms | 3429.269 ms | 17711.563 ms | 1029.277 ms | 1718.975 ms | 4362.422 ms | 1718.975 ms | 1950.389 ms | 8433.210 ms | 9468.061 ms | 15144.866 ms | 15144.866 ms | h20_96gb=1.00×, b300_sxm=0.17×, b200_sxm=0.19×, ppu_m890l=0.29×, gb300=0.17×, gb200=0.18×, mi308x=0.78×, h800_sxm=0.37×, rtx5090=1.22×, ppu_m530=0.48×, l20=2.48×, mi355x=0.14×, h100_sxm=0.24×, ascend_950pr=0.61×, h200_sxm=0.24×, ppu_m890p=0.27×, rtx_pro_6000=1.18×, rtx_pro_5000=1.33×, rtx4090=2.12×, rtx4090_48gb=2.12×  (越低越好) |
| Σ sol_mem(SDK 口径) | 169.868 ms | 169.868 ms | 122.346 ms | 122.346 ms | 142.434 ms | 120.618 ms | 120.618 ms | 131.407 ms | 207.898 ms | 276.722 ms | 201.782 ms | 806.085 ms | 62.262 ms | 207.898 ms | 321.185 ms | 145.095 ms | 142.434 ms | 311.897 ms | 370.609 ms | 690.930 ms | 690.930 ms | h20_96gb=1.00×, b300_sxm=0.72×, b200_sxm=0.72×, ppu_m890l=0.84×, gb300=0.71×, gb200=0.71×, mi308x=0.77×, h800_sxm=1.22×, rtx5090=1.63×, ppu_m530=1.19×, l20=4.75×, mi355x=0.37×, h100_sxm=1.22×, ascend_950pr=1.89×, h200_sxm=0.85×, ppu_m890p=0.84×, rtx_pro_6000=1.84×, rtx_pro_5000=2.18×, rtx4090=4.07×, rtx4090_48gb=4.07×  (越低越好) |
| MFU | 68.39 % | 68.39 % | 53.83 % | 55.01 % | 62.34 % | 53.33 % | 54.52 % | 66.72 % | 55.24 % | 52.04 % | 61.62 % | 53.19 % | 52.66 % | 58.66 % | 54.37 % | 59.15 % | 61.97 % | 51.62 % | 52.98 % | 52.59 % | 52.59 % | h20_96gb=1.00×, b300_sxm=0.79×, b200_sxm=0.80×, ppu_m890l=0.91×, gb300=0.78×, gb200=0.80×, mi308x=0.98×, h800_sxm=0.81×, rtx5090=0.76×, ppu_m530=0.90×, l20=0.78×, mi355x=0.77×, h100_sxm=0.86×, ascend_950pr=0.79×, h200_sxm=0.86×, ppu_m890p=0.91×, rtx_pro_6000=0.75×, rtx_pro_5000=0.77×, rtx4090=0.77×, rtx4090_48gb=0.77×  (越高越好) |
| MBU | 1.63 % | 1.63 % | 5.31 % | 5.07 % | 4.27 % | 5.42 % | 5.18 % | 1.57 % | 4.29 % | 1.66 % | 3.63 % | 2.42 % | 3.19 % | 7.10 % | 4.00 % | 4.99 % | 4.53 % | 1.91 % | 2.07 % | 2.40 % | 2.40 % | h20_96gb=1.00×, b300_sxm=3.26×, b200_sxm=3.12×, ppu_m890l=2.62×, gb300=3.33×, gb200=3.18×, mi308x=0.97×, h800_sxm=2.64×, rtx5090=1.02×, ppu_m530=2.23×, l20=1.49×, mi355x=1.96×, h100_sxm=4.36×, ascend_950pr=2.46×, h200_sxm=3.07×, ppu_m890p=2.78×, rtx_pro_6000=1.17×, rtx_pro_5000=1.27×, rtx4090=1.47×, rtx4090_48gb=1.47×  (越高越好) |
| 显存合计 / 容量 | 65.3 / 141 GiB (✅) | 65.3 / 96 GiB (✅) | 83.9 / 288 GiB (✅) | 83.9 / 180 GiB (✅) | 39.9 / 96 GiB (✅) | 71.0 / 278 GiB (✅) | 71.0 / 185 GiB (✅) | 65.3 / 192 GiB (✅) | 65.3 / 80 GiB (✅) | 52.7 / 32 GiB (❌ OOM) | 39.9 / 64 GiB (✅) | 65.3 / 48 GiB (❌ OOM) | 52.7 / 288 GiB (✅) | 65.3 / 80 GiB (✅) | 67.4 / 128 GiB (✅) | 65.3 / 141 GiB (✅) | 39.9 / 144 GiB (✅) | 52.7 / 96 GiB (✅) | 52.7 / 72 GiB (✅) | 65.3 / 24 GiB (❌ OOM) | 65.3 / 48 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | b300_sxm | b200_sxm | ppu_m890l | gb300 | gb200 | mi308x | h800_sxm | rtx5090 | ppu_m530 | l20 | mi355x | h100_sxm | ascend_950pr | h200_sxm | ppu_m890p | rtx_pro_6000 | rtx_pro_5000 | rtx4090 | rtx4090_48gb |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | — | — | max_bs=2  TPOT=4153.62ms  tok/s/gpu=246528.0 | max_bs=2  TPOT=4262.60ms  tok/s/gpu=240256.0 | — | max_bs=2  TPOT=3892.75ms  tok/s/gpu=2104448.0 | max_bs=2  TPOT=3996.77ms  tok/s/gpu=2049664.0 | — | — | — | — | — | max_bs=1  TPOT=2783.46ms  tok/s/gpu=183936.0 | — | — | — | — | — | — | — | — |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | b300_sxm | b200_sxm | ppu_m890l | gb300 | gb200 | mi308x | h800_sxm | rtx5090 | ppu_m530 | l20 | mi355x | h100_sxm | ascend_950pr | h200_sxm | ppu_m890p | rtx_pro_6000 | rtx_pro_5000 | rtx4090 | rtx4090_48gb | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1532.167 ms | 1532.167 ms | 1532.167 ms | 1532.167 ms | 862.929 ms | 1532.167 ms | 1532.167 ms | 1868.250 ms | 3444.277 ms | 14343.299 ms | 1723.378 ms | 27536.852 ms | 1557.577 ms | 1532.167 ms | 5574.912 ms | 1532.167 ms | 862.929 ms | 14343.299 ms | 14343.299 ms | 24586.741 ms | 24586.741 ms | 0.000 ms | 1.00× |
| MoE 计算 | 3795.278 ms | 3795.278 ms | 171.185 ms | 249.645 ms | 733.291 ms | 149.787 ms | 224.680 ms | 2767.001 ms | 567.662 ms | 669.489 ms | 1143.994 ms | 2350.214 ms | 111.604 ms | 567.949 ms | 702.126 ms | 567.949 ms | 676.748 ms | 561.701 ms | 1023.135 ms | 1699.550 ms | 1699.550 ms | 0.000 ms | 1.00× |
| Attention | 3514.296 ms | 3514.296 ms | 462.454 ms | 462.454 ms | 1358.096 ms | 416.224 ms | 416.224 ms | 2562.187 ms | 525.762 ms | 1241.423 ms | 2118.657 ms | 2176.274 ms | 206.822 ms | 526.027 ms | 1300.383 ms | 526.027 ms | 1253.387 ms | 1040.336 ms | 1894.844 ms | 1573.806 ms | 1573.806 ms | 0.000 ms | 1.00× |
| GEMM | 1528.654 ms | 1528.654 ms | 74.841 ms | 105.353 ms | 305.538 ms | 66.519 ms | 95.644 ms | 1114.486 ms | 230.649 ms | 278.976 ms | 476.600 ms | 952.324 ms | 47.543 ms | 230.760 ms | 293.759 ms | 228.757 ms | 281.979 ms | 239.188 ms | 426.358 ms | 693.809 ms | 693.809 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 59.957 ms | 59.957 ms | 61.446 ms | 61.446 ms | 72.224 ms | 61.446 ms | 61.446 ms | 46.467 ms | 73.296 ms | 136.089 ms | 102.161 ms | 283.113 ms | 30.911 ms | 73.296 ms | 153.053 ms | 51.268 ms | 72.224 ms | 153.340 ms | 182.135 ms | 242.722 ms | 242.722 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.0**,`h20_96gb` = **0.0**,后者高 **1.00×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `h20_96gb` ms(占比) |
|---|---|---|
| MoE 计算 | 3795.278  (36.4%) | 3795.278  (36.4%) |
| Attention | 3514.296  (33.7%) | 3514.296  (33.7%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1532.167  (14.7%) | 1532.167  (14.7%) |
| GEMM | 1528.654  (14.7%) | 1528.654  (14.7%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **3795.28 ms**,占 36%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 3795.28 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **3514.30 ms**,占 34%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 3514.30 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **1532.17 ms**,占 15%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 1532.17 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 24489.246 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7133.717 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 169.868 ms |
| MFU(Σ sol_math / 每步实测) | 68.39% |
| MBU(Σ sol_mem / 每步实测)  | 1.63% |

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
| MoE 计算 | 3795.278 | 36.4% | 1 |
| Attention | 3514.296 | 33.7% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1532.167 | 14.7% | 1 |
| GEMM | 1528.654 | 14.7% | 3 |
| Elementwise / Norm | 59.957 | 0.6% | 3 |
| **合计** | **10430.352** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780469` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795026` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795026` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 24489.246 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7133.717 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 169.868 ms |
| MFU(Σ sol_math / 每步实测) | 68.39% |
| MBU(Σ sol_mem / 每步实测)  | 1.63% |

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
| MoE 计算 | 3795.278 | 36.4% | 1 |
| Attention | 3514.296 | 33.7% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1532.167 | 14.7% | 1 |
| GEMM | 1528.654 | 14.7% | 3 |
| Elementwise / Norm | 59.957 | 0.6% | 3 |
| **合计** | **10430.352** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780469` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795026` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795026` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4153.623 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **246528.0** |
| prefill tokens/s(单 prefill worker) | 246528.0 |
| seq/s(请求速率) | 3.852 |
| seq/s/gpu | 0.4820 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.482 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 15.14 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **83.88** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 4153.623 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1239.220 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 122.346 ms |
| MFU(Σ sol_math / 每步实测) | 53.83% |
| MBU(Σ sol_mem / 每步实测)  | 5.31% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 15.14 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.88** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1532.167 | 66.6% | 1 |
| Attention | 462.454 | 20.1% | 5 |
| MoE 计算 | 171.185 | 7.4% | 1 |
| GEMM | 74.841 | 3.3% | 3 |
| Elementwise / Norm | 61.446 | 2.7% | 3 |
| **合计** | **2302.094** | 100.0% | 13 |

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


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4262.595 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **240256.0** |
| prefill tokens/s(单 prefill worker) | 240256.0 |
| seq/s(请求速率) | 3.754 |
| seq/s/gpu | 0.4690 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.469 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 15.14 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **83.88** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 4262.595 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1326.398 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 122.346 ms |
| MFU(Σ sol_math / 每步实测) | 55.01% |
| MBU(Σ sol_mem / 每步实测)  | 5.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 15.14 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.88** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1532.167 | 63.5% | 1 |
| Attention | 462.454 | 19.2% | 5 |
| MoE 计算 | 249.645 | 10.4% | 1 |
| GEMM | 105.353 | 4.4% | 3 |
| Elementwise / Norm | 61.446 | 2.5% | 3 |
| **合计** | **2411.066** | 100.0% | 13 |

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


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 8766.175 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2077.296 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 142.434 ms |
| MFU(Σ sol_math / 每步实测) | 62.34% |
| MBU(Σ sol_mem / 每步实测)  | 4.27% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **39.86** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1358.096 | 40.8% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 862.929 | 25.9% | 1 |
| MoE 计算 | 733.291 | 22.0% | 1 |
| GEMM | 305.538 | 9.2% | 3 |
| Elementwise / Norm | 72.224 | 2.2% | 3 |
| **合计** | **3332.078** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783736` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795871` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00120289` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795871` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3892.751 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **2104448.0** |
| prefill tokens/s(单 prefill worker) | 2104448.0 |
| seq/s(请求速率) | 32.882 |
| seq/s/gpu | 0.5140 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.514 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 15.14 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **71.01** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 3892.751 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1187.152 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 120.618 ms |
| MFU(Σ sol_math / 每步实测) | 53.33% |
| MBU(Σ sol_mem / 每步实测)  | 5.42% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 15.14 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **71.01** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1532.167 | 68.8% | 1 |
| Attention | 416.224 | 18.7% | 5 |
| MoE 计算 | 149.787 | 6.7% | 1 |
| GEMM | 66.519 | 3.0% | 3 |
| Elementwise / Norm | 61.446 | 2.8% | 3 |
| **合计** | **2226.144** | 100.0% | 13 |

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


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3996.770 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **2049664.0** |
| prefill tokens/s(单 prefill worker) | 2049664.0 |
| seq/s(请求速率) | 32.026 |
| seq/s/gpu | 0.5000 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.500 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 15.14 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **71.01** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 3996.770 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1270.367 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 120.618 ms |
| MFU(Σ sol_math / 每步实测) | 54.52% |
| MBU(Σ sol_mem / 每步实测)  | 5.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 15.14 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **71.01** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1532.167 | 65.8% | 1 |
| Attention | 416.224 | 17.9% | 5 |
| MoE 计算 | 224.680 | 9.6% | 1 |
| GEMM | 95.644 | 4.1% | 3 |
| Elementwise / Norm | 61.446 | 2.6% | 3 |
| **合计** | **2330.162** | 100.0% | 13 |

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


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 18608.850 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5576.538 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 131.407 ms |
| MFU(Σ sol_math / 每步实测) | 66.72% |
| MBU(Σ sol_mem / 每步实测)  | 1.57% |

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
| MoE 计算 | 2767.001 | 33.1% | 1 |
| Attention | 2562.187 | 30.7% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1868.250 | 22.4% | 1 |
| GEMM | 1114.486 | 13.3% | 3 |
| Elementwise / Norm | 46.467 | 0.6% | 3 |
| **合计** | **8358.391** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.774932` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.793582` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000772084` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.793582` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 6946.403 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2674.552 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 207.898 ms |
| MFU(Σ sol_math / 每步实测) | 55.24% |
| MBU(Σ sol_mem / 每步实测)  | 4.29% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3444.277 | 71.1% | 1 |
| MoE 计算 | 567.662 | 11.7% | 1 |
| Attention | 525.762 | 10.9% | 5 |
| GEMM | 230.649 | 4.8% | 3 |
| Elementwise / Norm | 73.296 | 1.5% | 3 |
| **合计** | **4841.644** | 100.0% | 13 |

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


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 21636.681 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8675.186 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 276.722 ms |
| MFU(Σ sol_math / 每步实测) | 52.04% |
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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14343.299 | 86.0% | 1 |
| Attention | 1241.423 | 7.4% | 5 |
| MoE 计算 | 669.489 | 4.0% | 1 |
| GEMM | 278.976 | 1.7% | 3 |
| Elementwise / Norm | 136.089 | 0.8% | 3 |
| **合计** | **16669.276** | 100.0% | 13 |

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


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 14041.131 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3429.269 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 201.782 ms |
| MFU(Σ sol_math / 每步实测) | 61.62% |
| MBU(Σ sol_mem / 每步实测)  | 3.63% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **39.86** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2118.657 | 38.1% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1723.378 | 31.0% | 1 |
| MoE 计算 | 1143.994 | 20.6% | 1 |
| GEMM | 476.600 | 8.6% | 3 |
| Elementwise / Norm | 102.161 | 1.8% | 3 |
| **合计** | **5564.790** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.78845` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797081` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00170303` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797081` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 42005.588 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 17711.563 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 806.085 ms |
| MFU(Σ sol_math / 每步实测) | 53.19% |
| MBU(Σ sol_mem / 每步实测)  | 2.42% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 27536.852 | 82.7% | 1 |
| MoE 计算 | 2350.214 | 7.1% | 1 |
| Attention | 2176.274 | 6.5% | 5 |
| GEMM | 952.324 | 2.9% | 3 |
| Elementwise / Norm | 283.113 | 0.9% | 3 |
| **合计** | **33298.776** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.795803` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798947` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798947` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2783.458 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **183936.0** |
| prefill tokens/s(单 prefill worker) | 183936.0 |
| seq/s(请求速率) | 2.874 |
| seq/s/gpu | 0.3590 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.359 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 7.57 |
| 激活 activations | 23.58 |
| NCCL / 其他       | 4.20 |
| **合计**          | **52.73** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 2783.458 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1029.277 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 62.262 ms |
| MFU(Σ sol_math / 每步实测) | 52.66% |
| MBU(Σ sol_mem / 每步实测)  | 3.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **52.73** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1557.577 | 79.7% | 1 |
| Attention | 206.822 | 10.6% | 5 |
| MoE 计算 | 111.604 | 5.7% | 1 |
| GEMM | 47.543 | 2.4% | 3 |
| Elementwise / Norm | 30.911 | 1.6% | 3 |
| **合计** | **1954.457** | 100.0% | 13 |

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
| `query_mem_op/context_attention/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.790352` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 5036.021 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1718.975 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 207.898 ms |
| MFU(Σ sol_math / 每步实测) | 58.66% |
| MBU(Σ sol_mem / 每步实测)  | 7.10% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1532.167 | 52.3% | 1 |
| MoE 计算 | 567.949 | 19.4% | 1 |
| Attention | 526.027 | 18.0% | 5 |
| GEMM | 230.760 | 7.9% | 3 |
| Elementwise / Norm | 73.296 | 2.5% | 3 |
| **合计** | **2930.199** | 100.0% | 13 |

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


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 13227.482 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4362.422 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 321.185 ms |
| MFU(Σ sol_math / 每步实测) | 54.37% |
| MBU(Σ sol_mem / 每步实测)  | 4.00% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5574.912 | 69.5% | 1 |
| Attention | 1300.383 | 16.2% | 5 |
| MoE 计算 | 702.126 | 8.8% | 1 |
| GEMM | 293.759 | 3.7% | 3 |
| Elementwise / Norm | 153.053 | 1.9% | 3 |
| **合计** | **8024.235** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792263` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798052` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00255183` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798052` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 5011.989 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1718.975 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 145.095 ms |
| MFU(Σ sol_math / 每步实测) | 59.15% |
| MBU(Σ sol_mem / 每步实测)  | 4.99% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1532.167 | 52.7% | 1 |
| MoE 计算 | 567.949 | 19.5% | 1 |
| Attention | 526.027 | 18.1% | 5 |
| GEMM | 228.757 | 7.9% | 3 |
| Elementwise / Norm | 51.268 | 1.8% | 3 |
| **合计** | **2906.168** | 100.0% | 13 |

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


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 8162.526 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1950.389 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 142.434 ms |
| MFU(Σ sol_math / 每步实测) | 61.97% |
| MBU(Σ sol_mem / 每步实测)  | 4.53% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 7.57 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **39.86** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1253.387 | 39.8% | 5 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 862.929 | 27.4% | 1 |
| MoE 计算 | 676.748 | 21.5% | 1 |
| GEMM | 281.979 | 9.0% | 3 |
| Elementwise / Norm | 72.224 | 2.3% | 3 |
| **合计** | **3147.266** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783736` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795871` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00120289` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795871` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 20500.925 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8433.210 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 311.897 ms |
| MFU(Σ sol_math / 每步实测) | 51.62% |
| MBU(Σ sol_mem / 每步实测)  | 1.91% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14343.299 | 87.8% | 1 |
| Attention | 1040.336 | 6.4% | 5 |
| MoE 计算 | 561.701 | 3.4% | 1 |
| GEMM | 239.188 | 1.5% | 3 |
| Elementwise / Norm | 153.340 | 0.9% | 3 |
| **合计** | **16337.865** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792277` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798055` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00255661` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798055` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 25450.861 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9468.061 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 370.609 ms |
| MFU(Σ sol_math / 每步实测) | 52.98% |
| MBU(Σ sol_mem / 每步实测)  | 2.07% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14343.299 | 80.3% | 1 |
| Attention | 1894.844 | 10.6% | 5 |
| MoE 计算 | 1023.135 | 5.7% | 1 |
| GEMM | 426.358 | 2.4% | 3 |
| Elementwise / Norm | 182.135 | 1.0% | 3 |
| **合计** | **17869.771** | 100.0% | 13 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.793491` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798363` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00303605` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798363` | `final = sol_time / scale` |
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
| TTFT(单请求 prefill) | 35093.569 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15144.866 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 690.930 ms |
| MFU(Σ sol_math / 每步实测) | 52.59% |
| MBU(Σ sol_mem / 每步实测)  | 2.40% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 24586.741 | 85.4% | 1 |
| MoE 计算 | 1699.550 | 5.9% | 1 |
| Attention | 1573.806 | 5.5% | 5 |
| GEMM | 693.809 | 2.4% | 3 |
| Elementwise / Norm | 242.722 | 0.8% | 3 |
| **合计** | **28796.627** | 100.0% | 13 |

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


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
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
| TTFT(单请求 prefill) | 35093.569 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15144.866 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 690.930 ms |
| MFU(Σ sol_math / 每步实测) | 52.59% |
| MBU(Σ sol_mem / 每步实测)  | 2.40% |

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
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 24586.741 | 85.4% | 1 |
| MoE 计算 | 1699.550 | 5.9% | 1 |
| Attention | 1573.806 | 5.5% | 5 |
| GEMM | 693.809 | 2.4% | 3 |
| Elementwise / Norm | 242.722 | 0.8% | 3 |
| **合计** | **28796.627** | 100.0% | 13 |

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

