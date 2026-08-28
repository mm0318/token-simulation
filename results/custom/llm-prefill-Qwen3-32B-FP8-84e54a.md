# Prefill 拆解分析 (KV cache hit=50%)

```bash
python -m tools.prefill_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e vera_rubin --model Qwen/Qwen3-32B-FP8 --best-parallel --quant best --db-mode sol empirical --ttft-slo 5 --isl 4000 32000 64000 --kv-cache-hit-ratio 0.5 --wordy --report results/custom/llm-prefill-Qwen3-32B-FP8-84e54a.md
```

> **KV cache hit ratio = 0.50** → prefix = floor(ISL × 0.50) tokens(每个 ISL 单独折算);prefill 实际只对 ISL−prefix 的尾部计算,decode KV 长度仍按完整序列计。

# 紧凑汇总

> **模型**:Qwen/Qwen3-32B-FP8  **量化**:`nvfp4`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k TTFT | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k TTFT | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k TTFT | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `rtx_pro_6000` | `SOL` | 1/1/1 | 53 | 4.98s | **42596** | 77.4% | 5.02x | 3 | 4.37s | **21984** | 81.3% | 4.21x | 1 | 4.52s | **14144** | 84.4% | 3.95x |
| `h20` | `SOL` | 1/1/1 | 10 | 4.72s | **8480** | 98.3% | 1.00x | 1 | 6.15s | **5216** | 98.5% | 1.00x | 1 | 17.75s | **3584** | 98.7% | 1.00x |
| `h100_sxm` | `SOL` | 1/1/1 | 44 | 3.45s | **50968** | 87.7% | 6.01x | 5 | 4.92s | **32512** | 89.0% | 6.23x | 1 | 2.78s | **22976** | 90.2% | 6.41x |
| `h20_96gb` | `SOL` | 1/1/1 | 10 | 4.72s | **8480** | 98.3% | 1.00x | 1 | 6.15s | **5216** | 98.5% | 1.00x | 1 | 17.75s | **3584** | 98.7% | 1.00x |
| `rtx4090` | `SOL` | 1/1/1 | 1 | 239ms | **16712** | 86.0% | 1.97x | 1 | 2.97s | **10784** | 87.9% | 2.07x | 1 | 8.38s | **7616** | 89.3% | 2.12x |
| `vera_rubin` | `SOL` | 1/1/1 | 64 | 294ms | **871872** | 65.8% | 102.82x | 33 | 2.54s | **415808** | 72.7% | 79.72x | 16 | 3.94s | **260224** | 77.8% | 72.61x |
| `l20` | `SOL` | 1/1/1 | 12 | 3.87s | **12404** | 88.4% | 1.46x | 1 | 4.05s | **7904** | 89.6% | 1.52x | 1 | 11.48s | **5568** | 90.8% | 1.55x |
| `mi308x` | `SOL` | 1/1/1 | 14 | 4.82s | **11624** | 98.2% | 1.37x | 1 | 4.49s | **7136** | 98.4% | 1.37x | 1 | 12.94s | **4928** | 98.6% | 1.38x |
| `rtx4090_48gb` | `SOL` | 1/1/1 | 12 | 2.86s | **16812** | 86.5% | 1.98x | 1 | 2.97s | **10784** | 87.9% | 2.07x | 1 | 8.38s | **7616** | 89.3% | 2.12x |
| `mi355x` | `SOL` | 1/1/1 | 64 | 1.20s | **214196** | 77.4% | 25.26x | 17 | 4.92s | **110592** | 81.3% | 21.20x | 5 | 4.49s | **71232** | 84.4% | 19.88x |
| `ascend_950pr` | `SOL` | 1/1/1 | 44 | 4.96s | **35516** | 81.1% | 4.19x | 2 | 3.56s | **17952** | 84.5% | 3.44x | 1 | 5.58s | **11456** | 87.2% | 3.20x |
| `h800_sxm` | `SOL` | 1/1/1 | 44 | 3.45s | **50988** | 87.7% | 6.01x | 5 | 4.92s | **32544** | 89.0% | 6.24x | 1 | 2.78s | **23040** | 90.2% | 6.43x |
| `rtx5090` | `SOL` | 1/1/1 | 8 | 850ms | **37640** | 82.1% | 4.44x | 1 | 1.69s | **18912** | 85.4% | 3.63x | 1 | 5.30s | **12096** | 87.9% | 3.38x |
| `rtx_pro_5000` | `SOL` | 1/1/1 | 31 | 4.93s | **25144** | 84.0% | 2.97x | 1 | 2.56s | **12512** | 86.9% | 2.40x | 1 | 8.05s | **7936** | 89.3% | 2.21x |
| `b300_sxm` | `SOL` | 1/1/1 | 64 | 1.03s | **248748** | 72.7% | 29.33x | 17 | 4.85s | **112192** | 78.8% | 21.51x | 5 | 4.64s | **68928** | 83.0% | 19.23x |
| `gb200` | `SOL` | 1/1/1 | 64 | 1.20s | **213076** | 77.5% | 25.13x | 17 | 4.95s | **109920** | 81.4% | 21.07x | 5 | 4.52s | **70784** | 84.5% | 19.75x |
| `gb300` | `SOL` | 1/1/1 | 64 | 935ms | **273748** | 70.0% | 32.28x | 19 | 4.90s | **124128** | 76.6% | 23.80x | 5 | 4.19s | **76416** | 81.3% | 21.32x |
| `b200_sxm` | `SOL` | 1/1/1 | 64 | 1.31s | **195700** | 79.3% | 23.08x | 15 | 4.80s | **99968** | 82.9% | 19.17x | 5 | 4.99s | **64128** | 85.8% | 17.89x |
| `h200_sxm` | `SOL` | 1/1/1 | 64 | 4.85s | **52800** | 91.1% | 6.23x | 5 | 4.81s | **33248** | 92.1% | 6.37x | 1 | 2.74s | **23360** | 93.0% | 6.52x |
| `h20_96gb` | `EMPIRICAL` | 1/1/1 | 8 | 4.86s | **6584** | 78.1% | 1.00x | 1 | 8.83s | **3616** | 75.4% | 1.00x | 1 | 26.72s | **2368** | 73.1% | 1.00x |
| `b200_sxm` | `EMPIRICAL` | 1/1/1 | 64 | 1.71s | **149460** | 62.7% | 22.70x | 10 | 4.75s | **67360** | 62.1% | 18.63x | 3 | 4.64s | **41344** | 61.7% | 17.46x |
| `h20` | `EMPIRICAL` | 1/1/1 | 8 | 4.86s | **6584** | 78.1% | 1.00x | 1 | 8.83s | **3616** | 75.4% | 1.00x | 1 | 26.72s | **2368** | 73.1% | 1.00x |
| `h100_sxm` | `EMPIRICAL` | 1/1/1 | 44 | 4.44s | **39672** | 69.8% | 6.03x | 3 | 4.20s | **22848** | 68.4% | 6.32x | 1 | 4.16s | **15360** | 67.2% | 6.49x |
| `gb200` | `EMPIRICAL` | 1/1/1 | 64 | 1.57s | **162844** | 61.3% | 24.73x | 11 | 4.74s | **74208** | 61.1% | 20.52x | 3 | 4.20s | **45696** | 60.8% | 19.30x |
| `ascend_950pr` | `EMPIRICAL` | 1/1/1 | 33 | 4.87s | **27132** | 64.2% | 4.12x | 1 | 2.65s | **12064** | 63.2% | 3.34x | 1 | 8.65s | **7424** | 62.6% | 3.14x |
| `rtx_pro_5000` | `EMPIRICAL` | 1/1/1 | 23 | 4.80s | **19180** | 66.5% | 2.91x | 1 | 3.81s | **8384** | 64.9% | 2.32x | 1 | 12.51s | **5120** | 63.9% | 2.16x |
| `rtx5090` | `EMPIRICAL` | 1/1/1 | 8 | 1.12s | **28676** | 64.9% | 4.36x | 1 | 2.52s | **12704** | 63.8% | 3.51x | 1 | 8.23s | **7744** | 63.1% | 3.27x |
| `l20` | `EMPIRICAL` | 1/1/1 | 12 | 4.97s | **9652** | 70.3% | 1.47x | 1 | 5.77s | **5536** | 68.8% | 1.53x | 1 | 17.16s | **3712** | 67.6% | 1.57x |
| `h200_sxm` | `EMPIRICAL` | 1/1/1 | 51 | 4.97s | **41064** | 72.4% | 6.24x | 3 | 4.12s | **23296** | 70.6% | 6.44x | 1 | 4.11s | **15616** | 69.1% | 6.59x |
| `b300_sxm` | `EMPIRICAL` | 1/1/1 | 64 | 1.36s | **187668** | 57.4% | 28.50x | 11 | 4.75s | **74176** | 58.1% | 20.51x | 3 | 4.38s | **43840** | 58.5% | 18.51x |
| `rtx4090` | `EMPIRICAL` | 1/1/1 | 1 | 310ms | **12892** | 68.2% | 1.96x | 1 | 4.22s | **7584** | 67.6% | 2.10x | 1 | 12.50s | **5120** | 66.6% | 2.16x |
| `gb300` | `EMPIRICAL` | 1/1/1 | 64 | 1.24s | **206588** | 55.3% | 31.38x | 12 | 4.68s | **82112** | 56.5% | 22.71x | 3 | 3.95s | **48576** | 57.3% | 20.51x |
| `mi355x` | `EMPIRICAL` | 1/1/1 | 64 | 1.56s | **163712** | 61.3% | 24.87x | 11 | 4.72s | **74656** | 61.0% | 20.65x | 3 | 4.17s | **46016** | 60.8% | 19.43x |
| `vera_rubin` | `EMPIRICAL` | 1/1/1 | 64 | 389ms | **657568** | 51.9% | 99.87x | 33 | 3.81s | **277120** | 54.0% | 76.64x | 13 | 5.00s | **166528** | 55.3% | 70.32x |
| `h800_sxm` | `EMPIRICAL` | 1/1/1 | 44 | 4.43s | **39692** | 69.8% | 6.03x | 3 | 4.20s | **22848** | 68.4% | 6.32x | 1 | 4.16s | **15360** | 67.2% | 6.49x |
| `rtx_pro_6000` | `EMPIRICAL` | 1/1/1 | 40 | 4.91s | **32600** | 61.3% | 4.95x | 2 | 4.31s | **14848** | 61.0% | 4.11x | 1 | 7.00s | **9152** | 60.8% | 3.86x |
| `mi308x` | `EMPIRICAL` | 1/1/1 | 11 | 4.88s | **9020** | 78.1% | 1.37x | 1 | 6.44s | **4960** | 75.3% | 1.37x | 1 | 19.49s | **3264** | 73.0% | 1.38x |
| `rtx4090_48gb` | `EMPIRICAL` | 1/1/1 | 12 | 3.67s | **13088** | 68.8% | 1.99x | 1 | 4.22s | **7584** | 67.6% | 2.10x | 1 | 12.50s | **5120** | 66.6% | 2.16x |
| `ppu_zw610` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | — | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |

# 执行总结 (prefill)

> **模型**:Qwen/Qwen3-32B-FP8  **并行**:TP=1 DP=1 EP=1 MoE-TP=1  **量化 baseline**:`nvfp4` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TTFT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TTFT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TTFT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `rtx_pro_6000` | `SOL` | 53 | 4976.8 ms | **42596** | 3 | 4368.1 ms | **21984** | 1 | 4523.0 ms | **14144** |
| `h20` | `SOL` | 10 | 4716.0 ms | **8480** | 1 | 6153.5 ms | **5216** | 1 | 17747.8 ms | **3584** |
| `h100_sxm` | `SOL` | 44 | 3453.2 ms | **50968** | 5 | 4920.5 ms | **32512** | 1 | 2782.8 ms | **22976** |
| `h20_96gb` | `SOL` | 10 | 4716.0 ms | **8480** | 1 | 6153.5 ms | **5216** | 1 | 17747.8 ms | **3584** |
| `rtx4090` | `SOL` | 1 | 239.4 ms | **16712** | 1 | 2970.0 ms | **10784** | 1 | 8375.1 ms | **7616** |
| `vera_rubin` | `SOL` | 64 | 293.6 ms | **871872** | 33 | 2539.7 ms | **415808** | 16 | 3935.3 ms | **260224** |
| `l20` | `SOL` | 12 | 3870.3 ms | **12404** | 1 | 4055.0 ms | **7904** | 1 | 11477.6 ms | **5568** |
| `mi308x` | `SOL` | 14 | 4818.1 ms | **11624** | 1 | 4488.9 ms | **7136** | 1 | 12944.5 ms | **4928** |
| `rtx4090_48gb` | `SOL` | 12 | 2855.2 ms | **16812** | 1 | 2970.0 ms | **10784** | 1 | 8375.1 ms | **7616** |
| `mi355x` | `SOL` | 64 | 1195.2 ms | **214196** | 17 | 4919.6 ms | **110592** | 5 | 4494.0 ms | **71232** |
| `ascend_950pr` | `SOL` | 44 | 4955.3 ms | **35516** | 2 | 3564.1 ms | **17952** | 1 | 5577.4 ms | **11456** |
| `h800_sxm` | `SOL` | 44 | 3451.7 ms | **50988** | 5 | 4918.2 ms | **32544** | 1 | 2781.4 ms | **23040** |
| `rtx5090` | `SOL` | 8 | 850.2 ms | **37640** | 1 | 1691.0 ms | **18912** | 1 | 5303.2 ms | **12096** |
| `rtx_pro_5000` | `SOL` | 31 | 4931.6 ms | **25144** | 1 | 2557.0 ms | **12512** | 1 | 8046.6 ms | **7936** |
| `b300_sxm` | `SOL` | 64 | 1029.1 ms | **248748** | 17 | 4848.7 ms | **112192** | 5 | 4641.8 ms | **68928** |
| `gb200` | `SOL` | 64 | 1201.5 ms | **213076** | 17 | 4948.7 ms | **109920** | 5 | 4521.7 ms | **70784** |
| `gb300` | `SOL` | 64 | 935.2 ms | **273748** | 19 | 4898.4 ms | **124128** | 5 | 4188.8 ms | **76416** |
| `b200_sxm` | `SOL` | 64 | 1308.1 ms | **195700** | 15 | 4801.4 ms | **99968** | 5 | 4990.5 ms | **64128** |
| `h200_sxm` | `SOL` | 64 | 4848.4 ms | **52800** | 5 | 4811.6 ms | **33248** | 1 | 2739.1 ms | **23360** |
| `h20_96gb` | `EMPIRICAL` | 8 | 4860.9 ms | **6584** | 1 | 8828.5 ms | **3616** | 1 | 26722.2 ms | **2368** |
| `b200_sxm` | `EMPIRICAL` | 64 | 1712.8 ms | **149460** | 10 | 4750.0 ms | **67360** | 3 | 4640.9 ms | **41344** |
| `h20` | `EMPIRICAL` | 8 | 4860.9 ms | **6584** | 1 | 8828.5 ms | **3616** | 1 | 26722.2 ms | **2368** |
| `h100_sxm` | `EMPIRICAL` | 44 | 4436.3 ms | **39672** | 3 | 4202.7 ms | **22848** | 1 | 4160.1 ms | **15360** |
| `gb200` | `EMPIRICAL` | 64 | 1572.0 ms | **162844** | 11 | 4744.0 ms | **74208** | 3 | 4199.8 ms | **45696** |
| `ascend_950pr` | `EMPIRICAL` | 33 | 4865.2 ms | **27132** | 1 | 2650.7 ms | **12064** | 1 | 8652.6 ms | **7424** |
| `rtx_pro_5000` | `EMPIRICAL` | 23 | 4796.8 ms | **19180** | 1 | 3810.6 ms | **8384** | 1 | 12506.2 ms | **5120** |
| `rtx5090` | `EMPIRICAL` | 8 | 1115.9 ms | **28676** | 1 | 2517.3 ms | **12704** | 1 | 8233.7 ms | **7744** |
| `l20` | `EMPIRICAL` | 12 | 4972.6 ms | **9652** | 1 | 5773.8 ms | **5536** | 1 | 17158.0 ms | **3712** |
| `h200_sxm` | `EMPIRICAL` | 51 | 4967.9 ms | **41064** | 3 | 4120.9 ms | **23296** | 1 | 4105.5 ms | **15616** |
| `b300_sxm` | `EMPIRICAL` | 64 | 1364.1 ms | **187668** | 11 | 4745.2 ms | **74176** | 3 | 4379.4 ms | **43840** |
| `rtx4090` | `EMPIRICAL` | 1 | 310.2 ms | **12892** | 1 | 4223.2 ms | **7584** | 1 | 12502.5 ms | **5120** |
| `gb300` | `EMPIRICAL` | 64 | 1239.2 ms | **206588** | 12 | 4675.7 ms | **82112** | 3 | 3950.1 ms | **48576** |
| `mi355x` | `EMPIRICAL` | 64 | 1563.7 ms | **163712** | 11 | 4715.6 ms | **74656** | 3 | 4173.7 ms | **46016** |
| `vera_rubin` | `EMPIRICAL` | 64 | 389.3 ms | **657568** | 33 | 3810.5 ms | **277120** | 13 | 4997.0 ms | **166528** |
| `h800_sxm` | `EMPIRICAL` | 44 | 4434.3 ms | **39692** | 3 | 4200.7 ms | **22848** | 1 | 4158.1 ms | **15360** |
| `rtx_pro_6000` | `EMPIRICAL` | 40 | 4908.3 ms | **32600** | 2 | 4314.7 ms | **14848** | 1 | 6999.1 ms | **9152** |
| `mi308x` | `EMPIRICAL` | 11 | 4877.3 ms | **9020** | 1 | 6440.7 ms | **4960** | 1 | 19489.6 ms | **3264** |
| `rtx4090_48gb` | `EMPIRICAL` | 12 | 3667.3 ms | **13088** | 1 | 4223.2 ms | **7584** | 1 | 12502.5 ms | **5120** |
| `ppu_zw610` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `rtx_pro_6000` | `SOL` | 77.4% | 29.7% | 0% | 81.3% | 24.8% | 0% | 84.4% | 20.9% | 0% |
| `h20` | `SOL` | 98.3% | 2.7% | 0% | 98.5% | 2.5% | 0% | 98.7% | 2.1% | 0% |
| `h100_sxm` | `SOL` | 87.7% | 19.0% | 0% | 89.0% | 17.0% | 0% | 90.2% | 15.5% | 0% |
| `h20_96gb` | `SOL` | 98.3% | 2.7% | 0% | 98.5% | 2.5% | 0% | 98.7% | 2.1% | 0% |
| `rtx4090` | `SOL` | 86.0% | 34.8% | 0% | 87.9% | 19.9% | 0% | 89.3% | 17.0% | 0% |
| `vera_rubin` | `SOL` | 65.8% | 45.0% | 0% | 72.7% | 35.8% | 0% | 77.8% | 29.1% | 0% |
| `l20` | `SOL` | 88.4% | 18.7% | 0% | 89.6% | 17.1% | 0% | 90.8% | 14.6% | 0% |
| `mi308x` | `SOL` | 98.2% | 2.9% | 0% | 98.4% | 2.6% | 0% | 98.6% | 2.2% | 0% |
| `rtx4090_48gb` | `SOL` | 86.5% | 21.7% | 0% | 87.9% | 19.9% | 0% | 89.3% | 17.0% | 0% |
| `mi355x` | `SOL` | 77.4% | 29.8% | 0% | 81.3% | 24.5% | 0% | 84.4% | 20.5% | 0% |
| `ascend_950pr` | `SOL` | 81.1% | 24.9% | 0% | 84.5% | 20.8% | 0% | 87.2% | 17.2% | 0% |
| `h800_sxm` | `SOL` | 87.7% | 19.0% | 0% | 89.0% | 17.0% | 0% | 90.2% | 15.5% | 0% |
| `rtx5090` | `SOL` | 82.1% | 24.7% | 0% | 85.4% | 20.2% | 0% | 87.9% | 16.2% | 0% |
| `rtx_pro_5000` | `SOL` | 84.0% | 21.2% | 0% | 86.9% | 18.0% | 0% | 89.3% | 14.4% | 0% |
| `b300_sxm` | `SOL` | 72.7% | 35.9% | 0% | 78.8% | 27.9% | 0% | 83.0% | 22.3% | 0% |
| `gb200` | `SOL` | 77.5% | 29.6% | 0% | 81.4% | 24.4% | 0% | 84.5% | 20.4% | 0% |
| `gb300` | `SOL` | 70.0% | 39.4% | 0% | 76.6% | 30.7% | 0% | 81.3% | 24.6% | 0% |
| `b200_sxm` | `SOL` | 79.3% | 27.3% | 0% | 82.9% | 22.4% | 0% | 85.8% | 18.7% | 0% |
| `h200_sxm` | `SOL` | 91.1% | 13.7% | 0% | 92.1% | 12.2% | 0% | 93.0% | 11.1% | 0% |
| `h20_96gb` | `EMPIRICAL` | 78.1% | 2.2% | 0% | 75.4% | 1.9% | 0% | 73.1% | 1.5% | 0% |
| `b200_sxm` | `EMPIRICAL` | 62.7% | 21.6% | 0% | 62.1% | 16.8% | 0% | 61.7% | 13.5% | 0% |
| `h20` | `EMPIRICAL` | 78.1% | 2.2% | 0% | 75.4% | 1.9% | 0% | 73.1% | 1.5% | 0% |
| `h100_sxm` | `EMPIRICAL` | 69.8% | 15.1% | 0% | 68.4% | 13.2% | 0% | 67.2% | 11.5% | 0% |
| `gb200` | `EMPIRICAL` | 61.3% | 23.5% | 0% | 61.1% | 18.3% | 0% | 60.8% | 14.8% | 0% |
| `ascend_950pr` | `EMPIRICAL` | 64.2% | 19.8% | 0% | 63.2% | 16.0% | 0% | 62.6% | 12.4% | 0% |
| `rtx_pro_5000` | `EMPIRICAL` | 66.5% | 16.8% | 0% | 64.9% | 13.4% | 0% | 63.9% | 10.3% | 0% |
| `rtx5090` | `EMPIRICAL` | 64.9% | 19.5% | 0% | 63.8% | 15.1% | 0% | 63.1% | 11.6% | 0% |
| `l20` | `EMPIRICAL` | 70.3% | 14.9% | 0% | 68.8% | 13.1% | 0% | 67.6% | 10.9% | 0% |
| `h200_sxm` | `EMPIRICAL` | 72.4% | 10.9% | 0% | 70.6% | 9.5% | 0% | 69.1% | 8.3% | 0% |
| `b300_sxm` | `EMPIRICAL` | 57.4% | 28.3% | 0% | 58.1% | 20.6% | 0% | 58.5% | 15.8% | 0% |
| `rtx4090` | `EMPIRICAL` | 68.2% | 27.6% | 0% | 67.6% | 15.3% | 0% | 66.6% | 12.7% | 0% |
| `gb300` | `EMPIRICAL` | 55.3% | 31.1% | 0% | 56.5% | 22.7% | 0% | 57.3% | 17.4% | 0% |
| `mi355x` | `EMPIRICAL` | 61.3% | 23.6% | 0% | 61.0% | 18.4% | 0% | 60.8% | 14.8% | 0% |
| `vera_rubin` | `EMPIRICAL` | 51.9% | 35.5% | 0% | 54.0% | 26.6% | 0% | 55.3% | 20.7% | 0% |
| `h800_sxm` | `EMPIRICAL` | 69.8% | 15.1% | 0% | 68.4% | 13.2% | 0% | 67.2% | 11.5% | 0% |
| `rtx_pro_6000` | `EMPIRICAL` | 61.3% | 23.6% | 0% | 61.0% | 18.8% | 0% | 60.8% | 15.1% | 0% |
| `mi308x` | `EMPIRICAL` | 78.1% | 2.3% | 0% | 75.3% | 2.0% | 0% | 73.0% | 1.6% | 0% |
| `rtx4090_48gb` | `EMPIRICAL` | 68.8% | 17.2% | 0% | 67.6% | 15.3% | 0% | 66.6% | 12.7% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `rtx_pro_6000` (SOL) BS | `rtx_pro_6000` (SOL) TTFT ms | `rtx_pro_6000` (SOL) tok/s/gpu | `h20` (SOL) BS | `h20` (SOL) TTFT ms | `h20` (SOL) tok/s/gpu | `h100_sxm` (SOL) BS | `h100_sxm` (SOL) TTFT ms | `h100_sxm` (SOL) tok/s/gpu | `h20_96gb` (SOL) BS | `h20_96gb` (SOL) TTFT ms | `h20_96gb` (SOL) tok/s/gpu | `rtx4090` (SOL) BS | `rtx4090` (SOL) TTFT ms | `rtx4090` (SOL) tok/s/gpu | `vera_rubin` (SOL) BS | `vera_rubin` (SOL) TTFT ms | `vera_rubin` (SOL) tok/s/gpu | `l20` (SOL) BS | `l20` (SOL) TTFT ms | `l20` (SOL) tok/s/gpu | `mi308x` (SOL) BS | `mi308x` (SOL) TTFT ms | `mi308x` (SOL) tok/s/gpu | `rtx4090_48gb` (SOL) BS | `rtx4090_48gb` (SOL) TTFT ms | `rtx4090_48gb` (SOL) tok/s/gpu | `mi355x` (SOL) BS | `mi355x` (SOL) TTFT ms | `mi355x` (SOL) tok/s/gpu | `ascend_950pr` (SOL) BS | `ascend_950pr` (SOL) TTFT ms | `ascend_950pr` (SOL) tok/s/gpu | `h800_sxm` (SOL) BS | `h800_sxm` (SOL) TTFT ms | `h800_sxm` (SOL) tok/s/gpu | `rtx5090` (SOL) BS | `rtx5090` (SOL) TTFT ms | `rtx5090` (SOL) tok/s/gpu | `rtx_pro_5000` (SOL) BS | `rtx_pro_5000` (SOL) TTFT ms | `rtx_pro_5000` (SOL) tok/s/gpu | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TTFT ms | `b300_sxm` (SOL) tok/s/gpu | `gb200` (SOL) BS | `gb200` (SOL) TTFT ms | `gb200` (SOL) tok/s/gpu | `gb300` (SOL) BS | `gb300` (SOL) TTFT ms | `gb300` (SOL) tok/s/gpu | `b200_sxm` (SOL) BS | `b200_sxm` (SOL) TTFT ms | `b200_sxm` (SOL) tok/s/gpu | `h200_sxm` (SOL) BS | `h200_sxm` (SOL) TTFT ms | `h200_sxm` (SOL) tok/s/gpu | `h20_96gb` (EMPIRICAL) BS | `h20_96gb` (EMPIRICAL) TTFT ms | `h20_96gb` (EMPIRICAL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TTFT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TTFT ms | `h20` (EMPIRICAL) tok/s/gpu | `h100_sxm` (EMPIRICAL) BS | `h100_sxm` (EMPIRICAL) TTFT ms | `h100_sxm` (EMPIRICAL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TTFT ms | `gb200` (EMPIRICAL) tok/s/gpu | `ascend_950pr` (EMPIRICAL) BS | `ascend_950pr` (EMPIRICAL) TTFT ms | `ascend_950pr` (EMPIRICAL) tok/s/gpu | `rtx_pro_5000` (EMPIRICAL) BS | `rtx_pro_5000` (EMPIRICAL) TTFT ms | `rtx_pro_5000` (EMPIRICAL) tok/s/gpu | `rtx5090` (EMPIRICAL) BS | `rtx5090` (EMPIRICAL) TTFT ms | `rtx5090` (EMPIRICAL) tok/s/gpu | `l20` (EMPIRICAL) BS | `l20` (EMPIRICAL) TTFT ms | `l20` (EMPIRICAL) tok/s/gpu | `h200_sxm` (EMPIRICAL) BS | `h200_sxm` (EMPIRICAL) TTFT ms | `h200_sxm` (EMPIRICAL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TTFT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `rtx4090` (EMPIRICAL) BS | `rtx4090` (EMPIRICAL) TTFT ms | `rtx4090` (EMPIRICAL) tok/s/gpu | `gb300` (EMPIRICAL) BS | `gb300` (EMPIRICAL) TTFT ms | `gb300` (EMPIRICAL) tok/s/gpu | `mi355x` (EMPIRICAL) BS | `mi355x` (EMPIRICAL) TTFT ms | `mi355x` (EMPIRICAL) tok/s/gpu | `vera_rubin` (EMPIRICAL) BS | `vera_rubin` (EMPIRICAL) TTFT ms | `vera_rubin` (EMPIRICAL) tok/s/gpu | `h800_sxm` (EMPIRICAL) BS | `h800_sxm` (EMPIRICAL) TTFT ms | `h800_sxm` (EMPIRICAL) tok/s/gpu | `rtx_pro_6000` (EMPIRICAL) BS | `rtx_pro_6000` (EMPIRICAL) TTFT ms | `rtx_pro_6000` (EMPIRICAL) tok/s/gpu | `mi308x` (EMPIRICAL) BS | `mi308x` (EMPIRICAL) TTFT ms | `mi308x` (EMPIRICAL) tok/s/gpu | `rtx4090_48gb` (EMPIRICAL) BS | `rtx4090_48gb` (EMPIRICAL) TTFT ms | `rtx4090_48gb` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 53 | 4976.8 | **42596** | 10 | 4716.0 | **8480** | 44 | 3453.2 | **50968** | 10 | 4716.0 | **8480** | 1 | 239.4 | **16712** | 64 | 293.6 | **871872** | 12 | 3870.3 | **12404** | 14 | 4818.1 | **11624** | 12 | 2855.2 | **16812** | 64 | 1195.2 | **214196** | 44 | 4955.3 | **35516** | 44 | 3451.7 | **50988** | 8 | 850.2 | **37640** | 31 | 4931.6 | **25144** | 64 | 1029.1 | **248748** | 64 | 1201.5 | **213076** | 64 | 935.2 | **273748** | 64 | 1308.1 | **195700** | 64 | 4848.4 | **52800** | 8 | 4860.9 | **6584** | 64 | 1712.8 | **149460** | 8 | 4860.9 | **6584** | 44 | 4436.3 | **39672** | 64 | 1572.0 | **162844** | 33 | 4865.2 | **27132** | 23 | 4796.8 | **19180** | 8 | 1115.9 | **28676** | 12 | 4972.6 | **9652** | 51 | 4967.9 | **41064** | 64 | 1364.1 | **187668** | 1 | 310.2 | **12892** | 64 | 1239.2 | **206588** | 64 | 1563.7 | **163712** | 64 | 389.3 | **657568** | 44 | 4434.3 | **39692** | 40 | 4908.3 | **32600** | 11 | 4877.3 | **9020** | 12 | 3667.3 | **13088** |
| 32000 | 3 | 4368.1 | **21984** | 1 | 6153.5 | **5216** | 5 | 4920.5 | **32512** | 1 | 6153.5 | **5216** | 1 | 2970.0 | **10784** | 33 | 2539.7 | **415808** | 1 | 4055.0 | **7904** | 1 | 4488.9 | **7136** | 1 | 2970.0 | **10784** | 17 | 4919.6 | **110592** | 2 | 3564.1 | **17952** | 5 | 4918.2 | **32544** | 1 | 1691.0 | **18912** | 1 | 2557.0 | **12512** | 17 | 4848.7 | **112192** | 17 | 4948.7 | **109920** | 19 | 4898.4 | **124128** | 15 | 4801.4 | **99968** | 5 | 4811.6 | **33248** | 1 | 8828.5 | **3616** | 10 | 4750.0 | **67360** | 1 | 8828.5 | **3616** | 3 | 4202.7 | **22848** | 11 | 4744.0 | **74208** | 1 | 2650.7 | **12064** | 1 | 3810.6 | **8384** | 1 | 2517.3 | **12704** | 1 | 5773.8 | **5536** | 3 | 4120.9 | **23296** | 11 | 4745.2 | **74176** | 1 | 4223.2 | **7584** | 12 | 4675.7 | **82112** | 11 | 4715.6 | **74656** | 33 | 3810.5 | **277120** | 3 | 4200.7 | **22848** | 2 | 4314.7 | **14848** | 1 | 6440.7 | **4960** | 1 | 4223.2 | **7584** |
| 64000 | 1 | 4523.0 | **14144** | 1 | 17747.8 | **3584** | 1 | 2782.8 | **22976** | 1 | 17747.8 | **3584** | 1 | 8375.1 | **7616** | 16 | 3935.3 | **260224** | 1 | 11477.6 | **5568** | 1 | 12944.5 | **4928** | 1 | 8375.1 | **7616** | 5 | 4494.0 | **71232** | 1 | 5577.4 | **11456** | 1 | 2781.4 | **23040** | 1 | 5303.2 | **12096** | 1 | 8046.6 | **7936** | 5 | 4641.8 | **68928** | 5 | 4521.7 | **70784** | 5 | 4188.8 | **76416** | 5 | 4990.5 | **64128** | 1 | 2739.1 | **23360** | 1 | 26722.2 | **2368** | 3 | 4640.9 | **41344** | 1 | 26722.2 | **2368** | 1 | 4160.1 | **15360** | 3 | 4199.8 | **45696** | 1 | 8652.6 | **7424** | 1 | 12506.2 | **5120** | 1 | 8233.7 | **7744** | 1 | 17158.0 | **3712** | 1 | 4105.5 | **15616** | 3 | 4379.4 | **43840** | 1 | 12502.5 | **5120** | 3 | 3950.1 | **48576** | 3 | 4173.7 | **46016** | 13 | 4997.0 | **166528** | 1 | 4158.1 | **15360** | 1 | 6999.1 | **9152** | 1 | 19489.6 | **3264** | 1 | 12502.5 | **5120** |
# 各 ISL 详细拆解

## ISL=4000, `rtx_pro_6000` (SOL), BS=53, TTFT=4976.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 773.598 | 17.4% | `context_qkv_gemm` (query_gemm, compute): GEMM 106000×10240×5120 (nvfp4)  → 单次 **5.5575 ms** × 64 层 = **355.677 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 106000×5120×8192 (nvfp4)  → 单次 **4.4460 ms** × 64 层 = **284.542 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **2.0840 ms** × 64 层 = **133.379 ms** |
| Logits + Other | 1.664 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 53×151936×5120 (float16)  → 单次 **0.9846 ms** × 1 层 = **0.985 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 1,085,440,000B  → 单次 **0.6797 ms** × 1 层 = **0.680 ms** |
| * Elementwise / Norm | 1000.481 | 22.5% | `context_act_gate` (query_mem_op, memory): mem-op 16,281,600,000B  → 单次 **10.1951 ms** × 64 层 = **652.487 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 4,341,760,000B  → 单次 **2.7187 ms** × 64 层 = **173.997 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 4,341,760,000B  → 单次 **2.7187 ms** × 64 层 = **173.997 ms** |
| * GEMM | 2667.577 | 60.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 106000×51200×5120 (nvfp4)  → 单次 **27.7873 ms** × 64 层 = **1778.385 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 106000×5120×25600 (nvfp4)  → 单次 **13.8936 ms** × 64 层 = **889.192 ms** |
| **总计** | **4443.320** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4443.32 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h20` (SOL), BS=10, TTFT=4716.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 901.209 | 20.6% | `context_qkv_gemm` (query_gemm, compute): GEMM 20000×10240×5120 (fp8)  → 单次 **7.0850 ms** × 64 层 = **453.438 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 20000×5120×8192 (fp8)  → 单次 **5.6680 ms** × 64 层 = **362.751 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **1.3284 ms** × 64 层 = **85.020 ms** |
| Logits + Other | 0.430 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 10×151936×5120 (float16)  → 单次 **0.3802 ms** × 1 层 = **0.380 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 204,800,000B  → 单次 **0.0500 ms** × 1 层 = **0.050 ms** |
| * Elementwise / Norm | 73.528 | 1.7% | `context_act_gate` (query_mem_op, memory): mem-op 3,072,000,000B  → 单次 **0.7493 ms** × 64 层 = **47.953 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 819,200,000B  → 单次 **0.1998 ms** × 64 层 = **12.788 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 819,200,000B  → 单次 **0.1998 ms** × 64 层 = **12.788 ms** |
| * GEMM | 3400.787 | 77.7% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 20000×51200×5120 (fp8)  → 单次 **35.4249 ms** × 64 层 = **2267.191 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 20000×5120×25600 (fp8)  → 单次 **17.7124 ms** × 64 层 = **1133.596 ms** |
| **总计** | **4375.954** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4375.95 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h100_sxm` (SOL), BS=44, TTFT=3453.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 593.394 | 18.4% | `context_qkv_gemm` (query_gemm, compute): GEMM 88000×10240×5120 (fp8)  → 单次 **4.6650 ms** × 64 层 = **298.563 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 88000×5120×8192 (fp8)  → 单次 **3.7320 ms** × 64 层 = **238.851 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.8747 ms** × 64 层 = **55.981 ms** |
| Logits + Other | 0.738 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 44×151936×5120 (float16)  → 单次 **0.4686 ms** × 1 层 = **0.469 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 901,120,000B  → 单次 **0.2690 ms** × 1 层 = **0.269 ms** |
| * Elementwise / Norm | 395.955 | 12.3% | `context_act_gate` (query_mem_op, memory): mem-op 13,516,800,000B  → 单次 **4.0349 ms** × 64 层 = **258.231 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 3,604,480,000B  → 单次 **1.0760 ms** × 64 层 = **68.862 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,604,480,000B  → 单次 **1.0760 ms** × 64 层 = **68.862 ms** |
| * GEMM | 2239.224 | 69.3% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 88000×51200×5120 (fp8)  → 单次 **23.3252 ms** × 64 层 = **1492.816 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 88000×5120×25600 (fp8)  → 单次 **11.6626 ms** × 64 层 = **746.408 ms** |
| **总计** | **3229.311** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3229.31 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h20_96gb` (SOL), BS=10, TTFT=4716.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 901.209 | 20.6% | `context_qkv_gemm` (query_gemm, compute): GEMM 20000×10240×5120 (fp8)  → 单次 **7.0850 ms** × 64 层 = **453.438 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 20000×5120×8192 (fp8)  → 单次 **5.6680 ms** × 64 层 = **362.751 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **1.3284 ms** × 64 层 = **85.020 ms** |
| Logits + Other | 0.430 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 10×151936×5120 (float16)  → 单次 **0.3802 ms** × 1 层 = **0.380 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 204,800,000B  → 单次 **0.0500 ms** × 1 层 = **0.050 ms** |
| * Elementwise / Norm | 73.528 | 1.7% | `context_act_gate` (query_mem_op, memory): mem-op 3,072,000,000B  → 单次 **0.7493 ms** × 64 层 = **47.953 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 819,200,000B  → 单次 **0.1998 ms** × 64 层 = **12.788 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 819,200,000B  → 单次 **0.1998 ms** × 64 层 = **12.788 ms** |
| * GEMM | 3400.787 | 77.7% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 20000×51200×5120 (fp8)  → 单次 **35.4249 ms** × 64 层 = **2267.191 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 20000×5120×25600 (fp8)  → 单次 **17.7124 ms** × 64 层 = **1133.596 ms** |
| **总计** | **4375.954** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4375.95 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx4090` (SOL), BS=1, TTFT=239.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 40.357 | 18.0% | `context_qkv_gemm` (query_gemm, compute): GEMM 2000×10240×5120 (fp8)  → 单次 **0.3173 ms** × 64 层 = **20.305 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 2000×5120×8192 (fp8)  → 单次 **0.2538 ms** × 64 层 = **16.244 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.0595 ms** × 64 层 = **3.808 ms** |
| Logits + Other | 1.564 | 0.7% | `context_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **1.5438 ms** × 1 层 = **1.544 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 20,480,000B  → 单次 **0.0203 ms** × 1 层 = **0.020 ms** |
| * Elementwise / Norm | 29.907 | 13.3% | `context_act_gate` (query_mem_op, memory): mem-op 307,200,000B  → 单次 **0.3048 ms** × 64 层 = **19.505 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 81,920,000B  → 单次 **0.0813 ms** × 64 层 = **5.201 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 81,920,000B  → 单次 **0.0813 ms** × 64 层 = **5.201 ms** |
| * GEMM | 152.289 | 68.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 2000×51200×5120 (fp8)  → 单次 **1.5863 ms** × 64 层 = **101.526 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 2000×5120×25600 (fp8)  → 单次 **0.7932 ms** × 64 层 = **50.763 ms** |
| **总计** | **224.118** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:224.12 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `vera_rubin` (SOL), BS=64, TTFT=293.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 40.127 | 15.6% | `context_qkv_gemm` (query_gemm, compute): GEMM 128000×10240×5120 (nvfp4)  → 单次 **0.2684 ms** × 64 层 = **17.180 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×5120×8192 (nvfp4)  → 单次 **0.2147 ms** × 64 层 = **13.744 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.1438 ms** × 64 层 = **9.204 ms** |
| Logits + Other | 0.131 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 64×151936×5120 (float16)  → 单次 **0.0716 ms** × 1 层 = **0.072 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.0596 ms** × 1 层 = **0.060 ms** |
| * Elementwise / Norm | 87.699 | 34.1% | `context_act_gate` (query_mem_op, memory): mem-op 19,660,800,000B  → 单次 **0.8937 ms** × 64 层 = **57.195 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **0.2383 ms** × 64 层 = **15.252 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **0.2383 ms** × 64 层 = **15.252 ms** |
| * GEMM | 128.849 | 50.2% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 128000×51200×5120 (nvfp4)  → 单次 **1.3422 ms** × 64 层 = **85.899 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 128000×5120×25600 (nvfp4)  → 单次 **0.6711 ms** × 64 层 = **42.950 ms** |
| **总计** | **256.807** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:256.81 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `l20` (SOL), BS=12, TTFT=3870.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 669.685 | 18.5% | `context_qkv_gemm` (query_gemm, compute): GEMM 24000×10240×5120 (fp8)  → 单次 **5.2648 ms** × 64 层 = **336.948 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 24000×5120×8192 (fp8)  → 单次 **4.2119 ms** × 64 层 = **269.559 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.9872 ms** × 64 层 = **63.178 ms** |
| Logits + Other | 2.090 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 12×151936×5120 (float16)  → 单次 **1.8051 ms** × 1 层 = **1.805 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 245,760,000B  → 单次 **0.2844 ms** × 1 层 = **0.284 ms** |
| * Elementwise / Norm | 418.702 | 11.6% | `context_act_gate` (query_mem_op, memory): mem-op 3,686,400,000B  → 单次 **4.2667 ms** × 64 层 = **273.067 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 983,040,000B  → 单次 **1.1378 ms** × 64 层 = **72.818 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 983,040,000B  → 单次 **1.1378 ms** × 64 层 = **72.818 ms** |
| * GEMM | 2527.112 | 69.9% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 24000×51200×5120 (fp8)  → 单次 **26.3241 ms** × 64 层 = **1684.741 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 24000×5120×25600 (fp8)  → 单次 **13.1620 ms** × 64 层 = **842.371 ms** |
| **总计** | **3617.589** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3617.59 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `mi308x` (SOL), BS=14, TTFT=4818.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 919.854 | 20.6% | `context_qkv_gemm` (query_gemm, compute): GEMM 28000×10240×5120 (fp8)  → 单次 **7.2316 ms** × 64 层 = **462.820 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 28000×5120×8192 (fp8)  → 单次 **5.7852 ms** × 64 层 = **370.256 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **1.3559 ms** × 64 层 = **86.779 ms** |
| Logits + Other | 0.348 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 14×151936×5120 (float16)  → 单次 **0.2944 ms** × 1 层 = **0.294 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 286,720,000B  → 单次 **0.0541 ms** × 1 层 = **0.054 ms** |
| * Elementwise / Norm | 79.632 | 1.8% | `context_act_gate` (query_mem_op, memory): mem-op 4,300,800,000B  → 单次 **0.8115 ms** × 64 层 = **51.934 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 1,146,880,000B  → 单次 **0.2164 ms** × 64 层 = **13.849 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,146,880,000B  → 单次 **0.2164 ms** × 64 层 = **13.849 ms** |
| * GEMM | 3471.148 | 77.6% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 28000×51200×5120 (fp8)  → 单次 **36.1578 ms** × 64 层 = **2314.099 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 28000×5120×25600 (fp8)  → 单次 **18.0789 ms** × 64 层 = **1157.049 ms** |
| **总计** | **4470.983** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4470.98 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx4090_48gb` (SOL), BS=12, TTFT=2855.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 484.281 | 18.1% | `context_qkv_gemm` (query_gemm, compute): GEMM 24000×10240×5120 (fp8)  → 单次 **3.8072 ms** × 64 层 = **243.663 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 24000×5120×8192 (fp8)  → 单次 **3.0458 ms** × 64 层 = **194.930 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.7139 ms** × 64 层 = **45.687 ms** |
| Logits + Other | 1.791 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 12×151936×5120 (float16)  → 单次 **1.5472 ms** × 1 层 = **1.547 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 245,760,000B  → 单次 **0.2438 ms** × 1 层 = **0.244 ms** |
| * Elementwise / Norm | 358.888 | 13.4% | `context_act_gate` (query_mem_op, memory): mem-op 3,686,400,000B  → 单次 **3.6571 ms** × 64 层 = **234.057 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 983,040,000B  → 单次 **0.9752 ms** × 64 层 = **62.415 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 983,040,000B  → 单次 **0.9752 ms** × 64 层 = **62.415 ms** |
| * GEMM | 1827.473 | 68.4% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 24000×51200×5120 (fp8)  → 单次 **19.0362 ms** × 64 层 = **1218.315 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 24000×5120×25600 (fp8)  → 单次 **9.5181 ms** × 64 层 = **609.158 ms** |
| **总计** | **2672.432** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2672.43 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `mi355x` (SOL), BS=64, TTFT=1195.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 185.606 | 17.4% | `context_qkv_gemm` (query_gemm, compute): GEMM 128000×10240×5120 (nvfp4)  → 单次 **1.3334 ms** × 64 层 = **85.336 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×5120×8192 (nvfp4)  → 单次 **1.0667 ms** × 64 层 = **68.269 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.5000 ms** × 64 层 = **32.001 ms** |
| Logits + Other | 0.361 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 64×151936×5120 (float16)  → 单次 **0.1970 ms** × 1 层 = **0.197 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.1638 ms** × 1 层 = **0.164 ms** |
| * Elementwise / Norm | 241.172 | 22.6% | `context_act_gate` (query_mem_op, memory): mem-op 19,660,800,000B  → 单次 **2.4576 ms** × 64 层 = **157.286 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **0.6554 ms** × 64 层 = **41.943 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **0.6554 ms** × 64 层 = **41.943 ms** |
| * GEMM | 640.021 | 60.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 128000×51200×5120 (nvfp4)  → 单次 **6.6669 ms** × 64 层 = **426.681 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 128000×5120×25600 (nvfp4)  → 单次 **3.3334 ms** × 64 层 = **213.340 ms** |
| **总计** | **1067.160** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1067.16 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `ascend_950pr` (SOL), BS=44, TTFT=4955.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 802.790 | 18.2% | `context_qkv_gemm` (query_gemm, compute): GEMM 88000×10240×5120 (nvfp4)  → 单次 **5.7672 ms** × 64 层 = **369.099 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 88000×5120×8192 (nvfp4)  → 单次 **4.6137 ms** × 64 层 = **295.279 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **2.1627 ms** × 64 层 = **138.412 ms** |
| Logits + Other | 1.544 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 44×151936×5120 (float16)  → 单次 **0.9810 ms** × 1 层 = **0.981 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 901,120,000B  → 单次 **0.5632 ms** × 1 层 = **0.563 ms** |
| * Elementwise / Norm | 829.030 | 18.8% | `context_act_gate` (query_mem_op, memory): mem-op 13,516,800,000B  → 单次 **8.4480 ms** × 64 层 = **540.672 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 3,604,480,000B  → 单次 **2.2528 ms** × 64 层 = **144.179 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,604,480,000B  → 单次 **2.2528 ms** × 64 层 = **144.179 ms** |
| * GEMM | 2768.241 | 62.9% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 88000×51200×5120 (nvfp4)  → 单次 **28.8358 ms** × 64 层 = **1845.494 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 88000×5120×25600 (nvfp4)  → 单次 **14.4179 ms** × 64 层 = **922.747 ms** |
| **总计** | **4401.605** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4401.61 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h800_sxm` (SOL), BS=44, TTFT=3451.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 593.095 | 18.4% | `context_qkv_gemm` (query_gemm, compute): GEMM 88000×10240×5120 (fp8)  → 单次 **4.6627 ms** × 64 层 = **298.412 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 88000×5120×8192 (fp8)  → 单次 **3.7302 ms** × 64 层 = **238.730 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.8743 ms** × 64 层 = **55.952 ms** |
| Logits + Other | 0.738 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 44×151936×5120 (float16)  → 单次 **0.4686 ms** × 1 层 = **0.469 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 901,120,000B  → 单次 **0.2690 ms** × 1 层 = **0.269 ms** |
| * Elementwise / Norm | 395.955 | 12.3% | `context_act_gate` (query_mem_op, memory): mem-op 13,516,800,000B  → 单次 **4.0349 ms** × 64 层 = **258.231 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 3,604,480,000B  → 单次 **1.0760 ms** × 64 层 = **68.862 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,604,480,000B  → 单次 **1.0760 ms** × 64 层 = **68.862 ms** |
| * GEMM | 2238.092 | 69.3% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 88000×51200×5120 (fp8)  → 单次 **23.3135 ms** × 64 层 = **1492.062 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 88000×5120×25600 (fp8)  → 单次 **11.6567 ms** × 64 层 = **746.031 ms** |
| **总计** | **3227.879** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3227.88 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx5090` (SOL), BS=8, TTFT=850.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 139.206 | 18.5% | `context_qkv_gemm` (query_gemm, compute): GEMM 16000×10240×5120 (nvfp4)  → 单次 **0.9998 ms** × 64 层 = **63.989 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×5120×8192 (nvfp4)  → 单次 **0.7999 ms** × 64 层 = **51.192 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.3754 ms** × 64 层 = **24.025 ms** |
| Logits + Other | 0.957 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 8×151936×5120 (float16)  → 单次 **0.8657 ms** × 1 层 = **0.866 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 163,840,000B  → 单次 **0.0910 ms** × 1 层 = **0.091 ms** |
| * Elementwise / Norm | 133.985 | 17.8% | `context_act_gate` (query_mem_op, memory): mem-op 2,457,600,000B  → 单次 **1.3653 ms** × 64 层 = **87.381 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 655,360,000B  → 单次 **0.3641 ms** × 64 层 = **23.302 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 655,360,000B  → 单次 **0.3641 ms** × 64 层 = **23.302 ms** |
| * GEMM | 479.920 | 63.6% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 16000×51200×5120 (nvfp4)  → 单次 **4.9992 ms** × 64 层 = **319.947 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 16000×5120×25600 (nvfp4)  → 单次 **2.4996 ms** × 64 层 = **159.973 ms** |
| **总计** | **754.068** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:754.07 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx_pro_5000` (SOL), BS=31, TTFT=4931.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 824.193 | 18.9% | `context_qkv_gemm` (query_gemm, compute): GEMM 62000×10240×5120 (nvfp4)  → 单次 **5.9209 ms** × 64 层 = **378.939 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 62000×5120×8192 (nvfp4)  → 单次 **4.7367 ms** × 64 层 = **303.151 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **2.2204 ms** × 64 层 = **142.102 ms** |
| Logits + Other | 1.637 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 31×151936×5120 (float16)  → 单次 **1.1649 ms** × 1 层 = **1.165 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 634,880,000B  → 单次 **0.4724 ms** × 1 层 = **0.472 ms** |
| * Elementwise / Norm | 695.345 | 15.9% | `context_act_gate` (query_mem_op, memory): mem-op 9,523,200,000B  → 单次 **7.0857 ms** × 64 层 = **453.486 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 2,539,520,000B  → 单次 **1.8895 ms** × 64 层 = **120.930 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,539,520,000B  → 单次 **1.8895 ms** × 64 层 = **120.930 ms** |
| * GEMM | 2842.042 | 65.1% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 62000×51200×5120 (nvfp4)  → 单次 **29.6046 ms** × 64 层 = **1894.695 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 62000×5120×25600 (nvfp4)  → 单次 **14.8023 ms** × 64 层 = **947.347 ms** |
| **总计** | **4363.217** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4363.22 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `b300_sxm` (SOL), BS=64, TTFT=1029.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 153.596 | 17.3% | `context_qkv_gemm` (query_gemm, compute): GEMM 128000×10240×5120 (nvfp4)  → 单次 **1.0226 ms** × 64 层 = **65.447 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×5120×8192 (nvfp4)  → 单次 **0.8181 ms** × 64 层 = **52.358 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.5592 ms** × 64 层 = **35.791 ms** |
| Logits + Other | 0.361 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 64×151936×5120 (float16)  → 单次 **0.1970 ms** × 1 层 = **0.197 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.1638 ms** × 1 层 = **0.164 ms** |
| * Elementwise / Norm | 241.172 | 27.2% | `context_act_gate` (query_mem_op, memory): mem-op 19,660,800,000B  → 单次 **2.4576 ms** × 64 层 = **157.286 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **0.6554 ms** × 64 层 = **41.943 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **0.6554 ms** × 64 层 = **41.943 ms** |
| * GEMM | 490.853 | 55.4% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 128000×51200×5120 (nvfp4)  → 单次 **5.1131 ms** × 64 层 = **327.236 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 128000×5120×25600 (nvfp4)  → 单次 **2.5565 ms** × 64 层 = **163.618 ms** |
| **总计** | **885.983** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:885.98 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `gb200` (SOL), BS=64, TTFT=1201.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 186.831 | 17.4% | `context_qkv_gemm` (query_gemm, compute): GEMM 128000×10240×5120 (nvfp4)  → 单次 **1.3422 ms** × 64 层 = **85.899 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×5120×8192 (nvfp4)  → 单次 **1.0737 ms** × 64 层 = **68.719 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.5033 ms** × 64 层 = **32.212 ms** |
| Logits + Other | 0.361 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 64×151936×5120 (float16)  → 单次 **0.1970 ms** × 1 层 = **0.197 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.1638 ms** × 1 层 = **0.164 ms** |
| * Elementwise / Norm | 241.172 | 22.5% | `context_act_gate` (query_mem_op, memory): mem-op 19,660,800,000B  → 单次 **2.4576 ms** × 64 层 = **157.286 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **0.6554 ms** × 64 层 = **41.943 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **0.6554 ms** × 64 层 = **41.943 ms** |
| * GEMM | 644.245 | 60.1% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 128000×51200×5120 (nvfp4)  → 单次 **6.7109 ms** × 64 层 = **429.497 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 128000×5120×25600 (nvfp4)  → 单次 **3.3554 ms** × 64 层 = **214.748 ms** |
| **总计** | **1072.610** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1072.61 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `gb300` (SOL), BS=64, TTFT=935.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 135.292 | 16.8% | `context_qkv_gemm` (query_gemm, compute): GEMM 128000×10240×5120 (nvfp4)  → 单次 **0.8948 ms** × 64 层 = **57.266 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×5120×8192 (nvfp4)  → 单次 **0.7158 ms** × 64 层 = **45.813 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.5033 ms** × 64 层 = **32.212 ms** |
| Logits + Other | 0.361 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 64×151936×5120 (float16)  → 单次 **0.1970 ms** × 1 层 = **0.197 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.1638 ms** × 1 层 = **0.164 ms** |
| * Elementwise / Norm | 241.172 | 29.9% | `context_act_gate` (query_mem_op, memory): mem-op 19,660,800,000B  → 单次 **2.4576 ms** × 64 层 = **157.286 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **0.6554 ms** × 64 层 = **41.943 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **0.6554 ms** × 64 层 = **41.943 ms** |
| * GEMM | 429.497 | 53.3% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 128000×51200×5120 (nvfp4)  → 单次 **4.4739 ms** × 64 层 = **286.331 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 128000×5120×25600 (nvfp4)  → 单次 **2.2370 ms** × 64 层 = **143.166 ms** |
| **总计** | **806.322** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:806.32 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `b200_sxm` (SOL), BS=64, TTFT=1308.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 207.590 | 17.8% | `context_qkv_gemm` (query_gemm, compute): GEMM 128000×10240×5120 (nvfp4)  → 单次 **1.4913 ms** × 64 层 = **95.444 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×5120×8192 (nvfp4)  → 单次 **1.1930 ms** × 64 层 = **76.355 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **0.5592 ms** × 64 层 = **35.791 ms** |
| Logits + Other | 0.361 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 64×151936×5120 (float16)  → 单次 **0.1970 ms** × 1 层 = **0.197 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.1638 ms** × 1 层 = **0.164 ms** |
| * Elementwise / Norm | 241.172 | 20.7% | `context_act_gate` (query_mem_op, memory): mem-op 19,660,800,000B  → 单次 **2.4576 ms** × 64 层 = **157.286 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **0.6554 ms** × 64 层 = **41.943 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **0.6554 ms** × 64 层 = **41.943 ms** |
| * GEMM | 715.828 | 61.4% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 128000×51200×5120 (nvfp4)  → 单次 **7.4565 ms** × 64 层 = **477.219 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 128000×5120×25600 (nvfp4)  → 单次 **3.7283 ms** × 64 层 = **238.609 ms** |
| **总计** | **1164.951** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1164.95 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h200_sxm` (SOL), BS=64, TTFT=4848.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 863.119 | 19.1% | `context_qkv_gemm` (query_gemm, compute): GEMM 128000×10240×5120 (fp8)  → 单次 **6.7855 ms** × 64 层 = **434.274 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×5120×8192 (fp8)  → 单次 **5.4284 ms** × 64 层 = **347.419 ms**<br>`context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **1.2723 ms** × 64 层 = **81.426 ms** |
| Logits + Other | 0.601 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 64×151936×5120 (float16)  → 单次 **0.3283 ms** × 1 层 = **0.328 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.2731 ms** × 1 层 = **0.273 ms** |
| * Elementwise / Norm | 401.954 | 8.9% | `context_act_gate` (query_mem_op, memory): mem-op 19,660,800,000B  → 单次 **4.0960 ms** × 64 层 = **262.144 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **1.0923 ms** × 64 层 = **69.905 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **1.0923 ms** × 64 层 = **69.905 ms** |
| * GEMM | 3257.053 | 72.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 128000×51200×5120 (fp8)  → 单次 **33.9276 ms** × 64 层 = **2171.369 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 128000×5120×25600 (fp8)  → 单次 **16.9638 ms** × 64 层 = **1085.684 ms** |
| **总计** | **4522.728** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4522.73 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `b200_sxm` (SOL), BS=15, TTFT=4801.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 858.994 | 32.4% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **8.3886 ms** × 64 层 = **536.871 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 240000×10240×5120 (nvfp4)  → 单次 **2.7962 ms** × 64 层 = **178.957 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 240000×5120×8192 (nvfp4)  → 单次 **2.2370 ms** × 64 层 = **143.166 ms** |
| Logits + Other | 0.502 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 2,457,600,000B  → 单次 **0.3072 ms** × 1 层 = **0.307 ms**<br>`context_logits_gemm` (query_gemm, memory): GEMM 15×151936×5120 (float16)  → 单次 **0.1951 ms** × 1 层 = **0.195 ms** |
| * Elementwise / Norm | 452.198 | 17.0% | `context_act_gate` (query_mem_op, memory): mem-op 36,864,000,000B  → 单次 **4.6080 ms** × 64 层 = **294.912 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 9,830,400,000B  → 单次 **1.2288 ms** × 64 层 = **78.643 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 9,830,400,000B  → 单次 **1.2288 ms** × 64 层 = **78.643 ms** |
| * GEMM | 1342.177 | 50.6% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 240000×51200×5120 (nvfp4)  → 单次 **13.9810 ms** × 64 层 = **894.785 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 240000×5120×25600 (nvfp4)  → 单次 **6.9905 ms** × 64 层 = **447.392 ms** |
| **总计** | **2653.871** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2653.87 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `gb200` (SOL), BS=17, TTFT=4948.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 876.173 | 31.8% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **8.5564 ms** × 64 层 = **547.608 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 272000×10240×5120 (nvfp4)  → 单次 **2.8521 ms** × 64 层 = **182.536 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 272000×5120×8192 (nvfp4)  → 单次 **2.2817 ms** × 64 层 = **146.029 ms** |
| Logits + Other | 0.543 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 2,785,280,000B  → 单次 **0.3482 ms** × 1 层 = **0.348 ms**<br>`context_logits_gemm` (query_gemm, memory): GEMM 17×151936×5120 (float16)  → 单次 **0.1951 ms** × 1 层 = **0.195 ms** |
| * Elementwise / Norm | 512.492 | 18.6% | `context_act_gate` (query_mem_op, memory): mem-op 41,779,200,000B  → 单次 **5.2224 ms** × 64 层 = **334.234 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 11,141,120,000B  → 单次 **1.3926 ms** × 64 层 = **89.129 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 11,141,120,000B  → 单次 **1.3926 ms** × 64 层 = **89.129 ms** |
| * GEMM | 1369.021 | 49.6% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 272000×51200×5120 (nvfp4)  → 单次 **14.2606 ms** × 64 层 = **912.681 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 272000×5120×25600 (nvfp4)  → 单次 **7.1303 ms** × 64 层 = **456.340 ms** |
| **总计** | **2758.229** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2758.23 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `gb300` (SOL), BS=19, TTFT=4898.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 856.846 | 35.0% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **9.5630 ms** × 64 层 = **612.033 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 304000×10240×5120 (nvfp4)  → 单次 **2.1251 ms** × 64 层 = **136.007 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 304000×5120×8192 (nvfp4)  → 单次 **1.7001 ms** × 64 层 = **108.806 ms** |
| Logits + Other | 0.584 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 3,112,960,000B  → 单次 **0.3891 ms** × 1 层 = **0.389 ms**<br>`context_logits_gemm` (query_gemm, memory): GEMM 19×151936×5120 (float16)  → 单次 **0.1952 ms** × 1 层 = **0.195 ms** |
| * Elementwise / Norm | 572.785 | 23.4% | `context_act_gate` (query_mem_op, memory): mem-op 46,694,400,000B  → 单次 **5.8368 ms** × 64 层 = **373.555 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 12,451,840,000B  → 单次 **1.5565 ms** × 64 层 = **99.615 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 12,451,840,000B  → 单次 **1.5565 ms** × 64 层 = **99.615 ms** |
| * GEMM | 1020.055 | 41.6% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 304000×51200×5120 (nvfp4)  → 单次 **10.6256 ms** × 64 层 = **680.036 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 304000×5120×25600 (nvfp4)  → 单次 **5.3128 ms** × 64 层 = **340.018 ms** |
| **总计** | **2450.270** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2450.27 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h100_sxm` (SOL), BS=5, TTFT=4920.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 895.690 | 27.2% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **6.3614 ms** × 64 层 = **407.132 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 80000×10240×5120 (fp8)  → 单次 **4.2410 ms** × 64 层 = **271.421 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 80000×5120×8192 (fp8)  → 单次 **3.3928 ms** × 64 层 = **217.137 ms** |
| Logits + Other | 0.709 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 5×151936×5120 (float16)  → 单次 **0.4649 ms** × 1 层 = **0.465 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 819,200,000B  → 单次 **0.2445 ms** × 1 层 = **0.245 ms** |
| * Elementwise / Norm | 359.959 | 10.9% | `context_act_gate` (query_mem_op, memory): mem-op 12,288,000,000B  → 单次 **3.6681 ms** × 64 层 = **234.756 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 3,276,800,000B  → 单次 **0.9781 ms** × 64 层 = **62.602 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,276,800,000B  → 单次 **0.9781 ms** × 64 层 = **62.602 ms** |
| * GEMM | 2035.658 | 61.8% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 80000×51200×5120 (fp8)  → 单次 **21.2048 ms** × 64 层 = **1357.105 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 80000×5120×25600 (fp8)  → 单次 **10.6024 ms** × 64 层 = **678.553 ms** |
| **总计** | **3292.016** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3292.02 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h200_sxm` (SOL), BS=5, TTFT=4811.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 895.690 | 28.1% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **6.3614 ms** × 64 层 = **407.132 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 80000×10240×5120 (fp8)  → 单次 **4.2410 ms** × 64 层 = **271.421 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 80000×5120×8192 (fp8)  → 单次 **3.3928 ms** × 64 层 = **217.137 ms** |
| Logits + Other | 0.495 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 5×151936×5120 (float16)  → 单次 **0.3245 ms** × 1 层 = **0.324 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 819,200,000B  → 单次 **0.1707 ms** × 1 层 = **0.171 ms** |
| * Elementwise / Norm | 251.221 | 7.9% | `context_act_gate` (query_mem_op, memory): mem-op 12,288,000,000B  → 单次 **2.5600 ms** × 64 层 = **163.840 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 3,276,800,000B  → 单次 **0.6827 ms** × 64 层 = **43.691 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,276,800,000B  → 单次 **0.6827 ms** × 64 层 = **43.691 ms** |
| * GEMM | 2035.658 | 64.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 80000×51200×5120 (fp8)  → 单次 **21.2048 ms** × 64 层 = **1357.105 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 80000×5120×25600 (fp8)  → 单次 **10.6024 ms** × 64 层 = **678.553 ms** |
| **总计** | **3183.064** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3183.06 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h800_sxm` (SOL), BS=5, TTFT=4918.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 895.237 | 27.2% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **6.3582 ms** × 64 层 = **406.926 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 80000×10240×5120 (fp8)  → 单次 **4.2388 ms** × 64 层 = **271.284 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 80000×5120×8192 (fp8)  → 单次 **3.3910 ms** × 64 层 = **217.027 ms** |
| Logits + Other | 0.709 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 5×151936×5120 (float16)  → 单次 **0.4649 ms** × 1 层 = **0.465 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 819,200,000B  → 单次 **0.2445 ms** × 1 层 = **0.245 ms** |
| * Elementwise / Norm | 359.959 | 10.9% | `context_act_gate` (query_mem_op, memory): mem-op 12,288,000,000B  → 单次 **3.6681 ms** × 64 层 = **234.756 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 3,276,800,000B  → 单次 **0.9781 ms** × 64 层 = **62.602 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,276,800,000B  → 单次 **0.9781 ms** × 64 层 = **62.602 ms** |
| * GEMM | 2034.630 | 61.8% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 80000×51200×5120 (fp8)  → 单次 **21.1941 ms** × 64 层 = **1356.420 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 80000×5120×25600 (fp8)  → 单次 **10.5970 ms** × 64 层 = **678.210 ms** |
| **总计** | **3290.535** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3290.54 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `mi308x` (SOL), BS=1, TTFT=4488.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 872.746 | 30.1% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **6.1985 ms** × 64 层 = **396.703 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×10240×5120 (fp8)  → 单次 **4.1323 ms** × 64 层 = **264.468 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×5120×8192 (fp8)  → 单次 **3.3059 ms** × 64 层 = **211.575 ms** |
| Logits + Other | 0.325 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **0.2936 ms** × 1 层 = **0.294 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 163,840,000B  → 单次 **0.0309 ms** × 1 层 = **0.031 ms** |
| * Elementwise / Norm | 45.504 | 1.6% | `context_act_gate` (query_mem_op, memory): mem-op 2,457,600,000B  → 单次 **0.4637 ms** × 64 层 = **29.677 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 655,360,000B  → 单次 **0.1237 ms** × 64 层 = **7.914 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 655,360,000B  → 单次 **0.1237 ms** × 64 层 = **7.914 ms** |
| * GEMM | 1983.513 | 68.3% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 16000×51200×5120 (fp8)  → 单次 **20.6616 ms** × 64 层 = **1322.342 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 16000×5120×25600 (fp8)  → 单次 **10.3308 ms** × 64 层 = **661.171 ms** |
| **总计** | **2902.088** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2902.09 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h20_96gb` (SOL), BS=1, TTFT=6153.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1197.077 | 30.1% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **8.5020 ms** × 64 层 = **544.126 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×10240×5120 (fp8)  → 单次 **5.6680 ms** × 64 层 = **362.751 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×5120×8192 (fp8)  → 单次 **4.5344 ms** × 64 层 = **290.200 ms** |
| Logits + Other | 0.420 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **0.3795 ms** × 1 层 = **0.380 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 163,840,000B  → 单次 **0.0400 ms** × 1 层 = **0.040 ms** |
| * Elementwise / Norm | 58.823 | 1.5% | `context_act_gate` (query_mem_op, memory): mem-op 2,457,600,000B  → 单次 **0.5994 ms** × 64 层 = **38.363 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 655,360,000B  → 单次 **0.1598 ms** × 64 层 = **10.230 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 655,360,000B  → 单次 **0.1598 ms** × 64 层 = **10.230 ms** |
| * GEMM | 2720.630 | 68.4% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 16000×51200×5120 (fp8)  → 单次 **28.3399 ms** × 64 层 = **1813.753 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 16000×5120×25600 (fp8)  → 单次 **14.1699 ms** × 64 层 = **906.877 ms** |
| **总计** | **3976.949** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3976.95 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `l20` (SOL), BS=1, TTFT=4055.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 741.287 | 27.4% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **5.2648 ms** × 64 层 = **336.949 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×10240×5120 (fp8)  → 单次 **3.5099 ms** × 64 层 = **224.632 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×5120×8192 (fp8)  → 单次 **2.8079 ms** × 64 层 = **179.706 ms** |
| Logits + Other | 1.991 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **1.8011 ms** × 1 层 = **1.801 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 163,840,000B  → 单次 **0.1896 ms** × 1 层 = **0.190 ms** |
| * Elementwise / Norm | 279.135 | 10.3% | `context_act_gate` (query_mem_op, memory): mem-op 2,457,600,000B  → 单次 **2.8444 ms** × 64 层 = **182.044 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 655,360,000B  → 单次 **0.7585 ms** × 64 层 = **48.545 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 655,360,000B  → 单次 **0.7585 ms** × 64 层 = **48.545 ms** |
| * GEMM | 1684.741 | 62.2% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 16000×51200×5120 (fp8)  → 单次 **17.5494 ms** × 64 层 = **1123.161 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 16000×5120×25600 (fp8)  → 单次 **8.7747 ms** × 64 层 = **561.580 ms** |
| **总计** | **2707.154** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2707.15 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `mi355x` (SOL), BS=17, TTFT=4919.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 870.429 | 31.7% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **8.5003 ms** × 64 层 = **544.018 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 272000×10240×5120 (nvfp4)  → 单次 **2.8334 ms** × 64 层 = **181.339 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 272000×5120×8192 (nvfp4)  → 单次 **2.2667 ms** × 64 层 = **145.071 ms** |
| Logits + Other | 0.543 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 2,785,280,000B  → 单次 **0.3482 ms** × 1 层 = **0.348 ms**<br>`context_logits_gemm` (query_gemm, memory): GEMM 17×151936×5120 (float16)  → 单次 **0.1951 ms** × 1 层 = **0.195 ms** |
| * Elementwise / Norm | 512.492 | 18.7% | `context_act_gate` (query_mem_op, memory): mem-op 41,779,200,000B  → 单次 **5.2224 ms** × 64 层 = **334.234 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 11,141,120,000B  → 单次 **1.3926 ms** × 64 层 = **89.129 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 11,141,120,000B  → 单次 **1.3926 ms** × 64 层 = **89.129 ms** |
| * GEMM | 1360.045 | 49.6% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 272000×51200×5120 (nvfp4)  → 单次 **14.1671 ms** × 64 层 = **906.696 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 272000×5120×25600 (nvfp4)  → 单次 **7.0836 ms** × 64 层 = **453.348 ms** |
| **总计** | **2743.508** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2743.51 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `b300_sxm` (SOL), BS=17, TTFT=4848.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 858.789 | 35.6% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **9.5071 ms** × 64 层 = **608.454 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 272000×10240×5120 (nvfp4)  → 单次 **2.1730 ms** × 64 层 = **139.075 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 272000×5120×8192 (nvfp4)  → 单次 **1.7384 ms** × 64 层 = **111.260 ms** |
| Logits + Other | 0.543 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 2,785,280,000B  → 单次 **0.3482 ms** × 1 层 = **0.348 ms**<br>`context_logits_gemm` (query_gemm, memory): GEMM 17×151936×5120 (float16)  → 单次 **0.1951 ms** × 1 层 = **0.195 ms** |
| * Elementwise / Norm | 512.492 | 21.2% | `context_act_gate` (query_mem_op, memory): mem-op 41,779,200,000B  → 单次 **5.2224 ms** × 64 层 = **334.234 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 11,141,120,000B  → 单次 **1.3926 ms** × 64 层 = **89.129 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 11,141,120,000B  → 单次 **1.3926 ms** × 64 层 = **89.129 ms** |
| * GEMM | 1043.063 | 43.2% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 272000×51200×5120 (nvfp4)  → 单次 **10.8652 ms** × 64 层 = **695.376 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 272000×5120×25600 (nvfp4)  → 单次 **5.4326 ms** × 64 层 = **347.688 ms** |
| **总计** | **2414.887** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2414.89 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx4090` (SOL), BS=1, TTFT=2970.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 536.059 | 26.9% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **3.8072 ms** × 64 层 = **243.664 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×10240×5120 (fp8)  → 单次 **2.5382 ms** × 64 层 = **162.442 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×5120×8192 (fp8)  → 单次 **2.0305 ms** × 64 层 = **129.954 ms** |
| Logits + Other | 1.706 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **1.5438 ms** × 1 层 = **1.544 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 163,840,000B  → 单次 **0.1625 ms** × 1 层 = **0.163 ms** |
| * Elementwise / Norm | 239.258 | 12.0% | `context_act_gate` (query_mem_op, memory): mem-op 2,457,600,000B  → 单次 **2.4381 ms** × 64 层 = **156.038 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 655,360,000B  → 单次 **0.6502 ms** × 64 层 = **41.610 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 655,360,000B  → 单次 **0.6502 ms** × 64 层 = **41.610 ms** |
| * GEMM | 1218.315 | 61.1% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 16000×51200×5120 (fp8)  → 单次 **12.6908 ms** × 64 层 = **812.210 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 16000×5120×25600 (fp8)  → 单次 **6.3454 ms** × 64 层 = **406.105 ms** |
| **总计** | **1995.339** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1995.34 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx4090_48gb` (SOL), BS=1, TTFT=2970.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 536.059 | 26.9% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **3.8072 ms** × 64 层 = **243.664 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×10240×5120 (fp8)  → 单次 **2.5382 ms** × 64 层 = **162.442 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×5120×8192 (fp8)  → 单次 **2.0305 ms** × 64 层 = **129.954 ms** |
| Logits + Other | 1.706 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **1.5438 ms** × 1 层 = **1.544 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 163,840,000B  → 单次 **0.1625 ms** × 1 层 = **0.163 ms** |
| * Elementwise / Norm | 239.258 | 12.0% | `context_act_gate` (query_mem_op, memory): mem-op 2,457,600,000B  → 单次 **2.4381 ms** × 64 层 = **156.038 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 655,360,000B  → 单次 **0.6502 ms** × 64 层 = **41.610 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 655,360,000B  → 单次 **0.6502 ms** × 64 层 = **41.610 ms** |
| * GEMM | 1218.315 | 61.1% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 16000×51200×5120 (fp8)  → 单次 **12.6908 ms** × 64 层 = **812.210 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 16000×5120×25600 (fp8)  → 单次 **6.3454 ms** × 64 层 = **406.105 ms** |
| **总计** | **1995.339** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1995.34 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx5090` (SOL), BS=1, TTFT=1691.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 307.378 | 33.3% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **3.0031 ms** × 64 层 = **192.197 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×10240×5120 (nvfp4)  → 单次 **0.9998 ms** × 64 层 = **63.989 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×5120×8192 (nvfp4)  → 单次 **0.7999 ms** × 64 层 = **51.192 ms** |
| Logits + Other | 0.956 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **0.8645 ms** × 1 层 = **0.865 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 163,840,000B  → 单次 **0.0910 ms** × 1 层 = **0.091 ms** |
| * Elementwise / Norm | 133.985 | 14.5% | `context_act_gate` (query_mem_op, memory): mem-op 2,457,600,000B  → 单次 **1.3653 ms** × 64 层 = **87.381 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 655,360,000B  → 单次 **0.3641 ms** × 64 层 = **23.302 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 655,360,000B  → 单次 **0.3641 ms** × 64 层 = **23.302 ms** |
| * GEMM | 479.920 | 52.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 16000×51200×5120 (nvfp4)  → 单次 **4.9992 ms** × 64 层 = **319.947 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 16000×5120×25600 (nvfp4)  → 单次 **2.4996 ms** × 64 层 = **159.973 ms** |
| **总计** | **922.239** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:922.24 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx_pro_6000` (SOL), BS=3, TTFT=4368.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 773.094 | 31.7% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **7.5498 ms** × 64 层 = **483.184 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 48000×10240×5120 (nvfp4)  → 单次 **2.5166 ms** × 64 层 = **161.061 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 48000×5120×8192 (nvfp4)  → 单次 **2.0133 ms** × 64 层 = **128.849 ms** |
| Logits + Other | 1.283 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 3×151936×5120 (float16)  → 单次 **0.9748 ms** × 1 层 = **0.975 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 491,520,000B  → 单次 **0.3078 ms** × 1 层 = **0.308 ms** |
| * Elementwise / Norm | 453.048 | 18.6% | `context_act_gate` (query_mem_op, memory): mem-op 7,372,800,000B  → 单次 **4.6167 ms** × 64 层 = **295.466 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 1,966,080,000B  → 单次 **1.2311 ms** × 64 层 = **78.791 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,966,080,000B  → 单次 **1.2311 ms** × 64 层 = **78.791 ms** |
| * GEMM | 1207.960 | 49.6% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 48000×51200×5120 (nvfp4)  → 单次 **12.5829 ms** × 64 层 = **805.306 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 48000×5120×25600 (nvfp4)  → 单次 **6.2915 ms** × 64 层 = **402.653 ms** |
| **总计** | **2435.384** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2435.38 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `ascend_950pr` (SOL), BS=2, TTFT=3564.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 644.245 | 33.0% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **6.2915 ms** × 64 层 = **402.653 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×10240×5120 (nvfp4)  → 单次 **2.0972 ms** × 64 层 = **134.218 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×5120×8192 (nvfp4)  → 单次 **1.6777 ms** × 64 层 = **107.374 ms** |
| Logits + Other | 1.178 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 2×151936×5120 (float16)  → 单次 **0.9728 ms** × 1 层 = **0.973 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 327,680,000B  → 单次 **0.2048 ms** × 1 层 = **0.205 ms** |
| * Elementwise / Norm | 301.466 | 15.4% | `context_act_gate` (query_mem_op, memory): mem-op 4,915,200,000B  → 单次 **3.0720 ms** × 64 层 = **196.608 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.8192 ms** × 64 层 = **52.429 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.8192 ms** × 64 层 = **52.429 ms** |
| * GEMM | 1006.633 | 51.5% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×51200×5120 (nvfp4)  → 单次 **10.4858 ms** × 64 层 = **671.089 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×5120×25600 (nvfp4)  → 单次 **5.2429 ms** × 64 层 = **335.544 ms** |
| **总计** | **1953.522** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1953.52 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx_pro_5000` (SOL), BS=1, TTFT=2557.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 469.396 | 33.9% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **4.5839 ms** × 64 层 = **293.372 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×10240×5120 (nvfp4)  → 单次 **1.5280 ms** × 64 层 = **97.791 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×5120×8192 (nvfp4)  → 单次 **1.2224 ms** × 64 层 = **78.233 ms** |
| Logits + Other | 1.280 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **1.1578 ms** × 1 层 = **1.158 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 163,840,000B  → 单次 **0.1219 ms** × 1 层 = **0.122 ms** |
| * Elementwise / Norm | 179.444 | 13.0% | `context_act_gate` (query_mem_op, memory): mem-op 2,457,600,000B  → 单次 **1.8286 ms** × 64 层 = **117.029 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 655,360,000B  → 单次 **0.4876 ms** × 64 层 = **31.208 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 655,360,000B  → 单次 **0.4876 ms** × 64 层 = **31.208 ms** |
| * GEMM | 733.430 | 53.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 16000×51200×5120 (nvfp4)  → 单次 **7.6399 ms** × 64 层 = **488.953 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 16000×5120×25600 (nvfp4)  → 单次 **3.8199 ms** × 64 层 = **244.477 ms** |
| **总计** | **1383.549** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1383.55 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h20` (SOL), BS=1, TTFT=6153.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1197.077 | 30.1% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **8.5020 ms** × 64 层 = **544.126 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 16000×10240×5120 (fp8)  → 单次 **5.6680 ms** × 64 层 = **362.751 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×5120×8192 (fp8)  → 单次 **4.5344 ms** × 64 层 = **290.200 ms** |
| Logits + Other | 0.420 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **0.3795 ms** × 1 层 = **0.380 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 163,840,000B  → 单次 **0.0400 ms** × 1 层 = **0.040 ms** |
| * Elementwise / Norm | 58.823 | 1.5% | `context_act_gate` (query_mem_op, memory): mem-op 2,457,600,000B  → 单次 **0.5994 ms** × 64 层 = **38.363 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 655,360,000B  → 单次 **0.1598 ms** × 64 层 = **10.230 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 655,360,000B  → 单次 **0.1598 ms** × 64 层 = **10.230 ms** |
| * GEMM | 2720.630 | 68.4% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 16000×51200×5120 (fp8)  → 单次 **28.3399 ms** × 64 层 = **1813.753 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 16000×5120×25600 (fp8)  → 单次 **14.1699 ms** × 64 层 = **906.877 ms** |
| **总计** | **3976.949** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3976.95 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `vera_rubin` (SOL), BS=33, TTFT=2539.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 431.276 | 32.6% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **4.7456 ms** × 64 层 = **303.716 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 528000×10240×5120 (nvfp4)  → 单次 **1.1073 ms** × 64 层 = **70.867 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 528000×5120×8192 (nvfp4)  → 单次 **0.8858 ms** × 64 层 = **56.694 ms** |
| Logits + Other | 0.317 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 5,406,720,000B  → 单次 **0.2458 ms** × 1 层 = **0.246 ms**<br>`context_logits_gemm` (query_gemm, memory): GEMM 33×151936×5120 (float16)  → 单次 **0.0712 ms** × 1 层 = **0.071 ms** |
| * Elementwise / Norm | 361.759 | 27.3% | `context_act_gate` (query_mem_op, memory): mem-op 81,100,800,000B  → 单次 **3.6864 ms** × 64 层 = **235.930 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 21,626,880,000B  → 单次 **0.9830 ms** × 64 层 = **62.915 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 21,626,880,000B  → 单次 **0.9830 ms** × 64 层 = **62.915 ms** |
| * GEMM | 531.502 | 40.1% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 528000×51200×5120 (nvfp4)  → 单次 **5.5365 ms** × 64 层 = **354.335 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 528000×5120×25600 (nvfp4)  → 单次 **2.7682 ms** × 64 层 = **177.167 ms** |
| **总计** | **1324.854** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1324.85 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h20` (SOL), BS=1, TTFT=17747.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3482.406 | 38.5% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **34.0079 ms** × 64 层 = **2176.504 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×10240×5120 (fp8)  → 单次 **11.3360 ms** × 64 层 = **725.501 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×5120×8192 (fp8)  → 单次 **9.0688 ms** × 64 层 = **580.401 ms** |
| Logits + Other | 0.459 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **0.3795 ms** × 1 层 = **0.380 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 327,680,000B  → 单次 **0.0799 ms** × 1 层 = **0.080 ms** |
| * Elementwise / Norm | 117.645 | 1.3% | `context_act_gate` (query_mem_op, memory): mem-op 4,915,200,000B  → 单次 **1.1988 ms** × 64 层 = **76.725 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.3197 ms** × 64 层 = **20.460 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.3197 ms** × 64 层 = **20.460 ms** |
| * GEMM | 5441.259 | 60.2% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×51200×5120 (fp8)  → 单次 **56.6798 ms** × 64 层 = **3627.506 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×5120×25600 (fp8)  → 单次 **28.3399 ms** × 64 层 = **1813.753 ms** |
| **总计** | **9041.770** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:9041.77 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `gb300` (SOL), BS=5, TTFT=4188.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 773.094 | 48.0% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **10.0663 ms** × 64 层 = **644.245 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 160000×10240×5120 (nvfp4)  → 单次 **1.1185 ms** × 64 层 = **71.583 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 160000×5120×8192 (nvfp4)  → 单次 **0.8948 ms** × 64 层 = **57.266 ms** |
| Logits + Other | 0.399 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,638,400,000B  → 单次 **0.2048 ms** × 1 层 = **0.205 ms**<br>`context_logits_gemm` (query_gemm, memory): GEMM 5×151936×5120 (float16)  → 单次 **0.1947 ms** × 1 层 = **0.195 ms** |
| * Elementwise / Norm | 301.466 | 18.7% | `context_act_gate` (query_mem_op, memory): mem-op 24,576,000,000B  → 单次 **3.0720 ms** × 64 层 = **196.608 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 6,553,600,000B  → 单次 **0.8192 ms** × 64 层 = **52.429 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 6,553,600,000B  → 单次 **0.8192 ms** × 64 层 = **52.429 ms** |
| * GEMM | 536.871 | 33.3% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 160000×51200×5120 (nvfp4)  → 单次 **5.5924 ms** × 64 层 = **357.914 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 160000×5120×25600 (nvfp4)  → 单次 **2.7962 ms** × 64 层 = **178.957 ms** |
| **总计** | **1611.830** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1611.83 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `b200_sxm` (SOL), BS=5, TTFT=4990.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 930.576 | 43.7% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **11.1848 ms** × 64 层 = **715.828 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 160000×10240×5120 (nvfp4)  → 单次 **1.8641 ms** × 64 层 = **119.305 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 160000×5120×8192 (nvfp4)  → 单次 **1.4913 ms** × 64 层 = **95.444 ms** |
| Logits + Other | 0.399 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,638,400,000B  → 单次 **0.2048 ms** × 1 层 = **0.205 ms**<br>`context_logits_gemm` (query_gemm, memory): GEMM 5×151936×5120 (float16)  → 单次 **0.1947 ms** × 1 层 = **0.195 ms** |
| * Elementwise / Norm | 301.466 | 14.2% | `context_act_gate` (query_mem_op, memory): mem-op 24,576,000,000B  → 单次 **3.0720 ms** × 64 层 = **196.608 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 6,553,600,000B  → 单次 **0.8192 ms** × 64 层 = **52.429 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 6,553,600,000B  → 单次 **0.8192 ms** × 64 层 = **52.429 ms** |
| * GEMM | 894.785 | 42.1% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 160000×51200×5120 (nvfp4)  → 单次 **9.3207 ms** × 64 层 = **596.523 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 160000×5120×25600 (nvfp4)  → 单次 **4.6603 ms** × 64 层 = **298.262 ms** |
| **总计** | **2127.226** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2127.23 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `b300_sxm` (SOL), BS=5, TTFT=4641.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 863.084 | 48.5% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **11.1848 ms** × 64 层 = **715.828 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 160000×10240×5120 (nvfp4)  → 单次 **1.2783 ms** × 64 层 = **81.809 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 160000×5120×8192 (nvfp4)  → 单次 **1.0226 ms** × 64 层 = **65.447 ms** |
| Logits + Other | 0.399 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,638,400,000B  → 单次 **0.2048 ms** × 1 层 = **0.205 ms**<br>`context_logits_gemm` (query_gemm, memory): GEMM 5×151936×5120 (float16)  → 单次 **0.1947 ms** × 1 层 = **0.195 ms** |
| * Elementwise / Norm | 301.466 | 17.0% | `context_act_gate` (query_mem_op, memory): mem-op 24,576,000,000B  → 单次 **3.0720 ms** × 64 层 = **196.608 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 6,553,600,000B  → 单次 **0.8192 ms** × 64 层 = **52.429 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 6,553,600,000B  → 单次 **0.8192 ms** × 64 层 = **52.429 ms** |
| * GEMM | 613.567 | 34.5% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 160000×51200×5120 (nvfp4)  → 单次 **6.3913 ms** × 64 层 = **409.045 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 160000×5120×25600 (nvfp4)  → 单次 **3.1957 ms** × 64 层 = **204.522 ms** |
| **总计** | **1778.516** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1778.52 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h20_96gb` (SOL), BS=1, TTFT=17747.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3482.406 | 38.5% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **34.0079 ms** × 64 层 = **2176.504 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×10240×5120 (fp8)  → 单次 **11.3360 ms** × 64 层 = **725.501 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×5120×8192 (fp8)  → 单次 **9.0688 ms** × 64 层 = **580.401 ms** |
| Logits + Other | 0.459 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **0.3795 ms** × 1 层 = **0.380 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 327,680,000B  → 单次 **0.0799 ms** × 1 层 = **0.080 ms** |
| * Elementwise / Norm | 117.645 | 1.3% | `context_act_gate` (query_mem_op, memory): mem-op 4,915,200,000B  → 单次 **1.1988 ms** × 64 层 = **76.725 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.3197 ms** × 64 层 = **20.460 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.3197 ms** × 64 层 = **20.460 ms** |
| * GEMM | 5441.259 | 60.2% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×51200×5120 (fp8)  → 单次 **56.6798 ms** × 64 层 = **3627.506 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×5120×25600 (fp8)  → 单次 **28.3399 ms** × 64 层 = **1813.753 ms** |
| **总计** | **9041.770** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:9041.77 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `gb200` (SOL), BS=5, TTFT=4521.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 837.519 | 43.1% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **10.0663 ms** × 64 层 = **644.245 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 160000×10240×5120 (nvfp4)  → 单次 **1.6777 ms** × 64 层 = **107.374 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 160000×5120×8192 (nvfp4)  → 单次 **1.3422 ms** × 64 层 = **85.899 ms** |
| Logits + Other | 0.399 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,638,400,000B  → 单次 **0.2048 ms** × 1 层 = **0.205 ms**<br>`context_logits_gemm` (query_gemm, memory): GEMM 5×151936×5120 (float16)  → 单次 **0.1947 ms** × 1 层 = **0.195 ms** |
| * Elementwise / Norm | 301.466 | 15.5% | `context_act_gate` (query_mem_op, memory): mem-op 24,576,000,000B  → 单次 **3.0720 ms** × 64 层 = **196.608 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 6,553,600,000B  → 单次 **0.8192 ms** × 64 层 = **52.429 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 6,553,600,000B  → 单次 **0.8192 ms** × 64 层 = **52.429 ms** |
| * GEMM | 805.306 | 41.4% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 160000×51200×5120 (nvfp4)  → 单次 **8.3886 ms** × 64 层 = **536.871 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 160000×5120×25600 (nvfp4)  → 单次 **4.1943 ms** × 64 层 = **268.435 ms** |
| **总计** | **1944.690** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1944.69 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h800_sxm` (SOL), BS=1, TTFT=2781.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 520.865 | 35.2% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **5.0866 ms** × 64 层 = **325.541 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×10240×5120 (fp8)  → 单次 **1.6955 ms** × 64 层 = **108.514 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×5120×8192 (fp8)  → 单次 **1.3564 ms** × 64 层 = **86.811 ms** |
| Logits + Other | 0.562 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **0.4645 ms** × 1 层 = **0.465 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 327,680,000B  → 单次 **0.0978 ms** × 1 层 = **0.098 ms** |
| * Elementwise / Norm | 143.984 | 9.7% | `context_act_gate` (query_mem_op, memory): mem-op 4,915,200,000B  → 单次 **1.4672 ms** × 64 层 = **93.902 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.3913 ms** × 64 层 = **25.041 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.3913 ms** × 64 层 = **25.041 ms** |
| * GEMM | 813.852 | 55.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×51200×5120 (fp8)  → 单次 **8.4776 ms** × 64 层 = **542.568 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×5120×25600 (fp8)  → 单次 **4.2388 ms** × 64 层 = **271.284 ms** |
| **总计** | **1479.263** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1479.26 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx_pro_6000` (SOL), BS=1, TTFT=4523.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 837.519 | 43.0% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **10.0663 ms** × 64 层 = **644.245 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×10240×5120 (nvfp4)  → 单次 **1.6777 ms** × 64 层 = **107.374 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×5120×8192 (nvfp4)  → 单次 **1.3422 ms** × 64 层 = **85.899 ms** |
| Logits + Other | 1.180 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **0.9744 ms** × 1 层 = **0.974 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 327,680,000B  → 单次 **0.2052 ms** × 1 层 = **0.205 ms** |
| * Elementwise / Norm | 302.032 | 15.5% | `context_act_gate` (query_mem_op, memory): mem-op 4,915,200,000B  → 单次 **3.0778 ms** × 64 层 = **196.977 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.8207 ms** × 64 层 = **52.527 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.8207 ms** × 64 层 = **52.527 ms** |
| * GEMM | 805.306 | 41.4% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×51200×5120 (nvfp4)  → 单次 **8.3886 ms** × 64 层 = **536.871 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×5120×25600 (nvfp4)  → 单次 **4.1943 ms** × 64 层 = **268.435 ms** |
| **总计** | **1946.037** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1946.04 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `l20` (SOL), BS=1, TTFT=11477.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2156.469 | 35.4% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **21.0593 ms** × 64 层 = **1347.794 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×10240×5120 (fp8)  → 单次 **7.0198 ms** × 64 层 = **449.264 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×5120×8192 (fp8)  → 单次 **5.6158 ms** × 64 层 = **359.411 ms** |
| Logits + Other | 2.180 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **1.8011 ms** × 1 层 = **1.801 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 327,680,000B  → 单次 **0.3793 ms** × 1 层 = **0.379 ms** |
| * Elementwise / Norm | 558.270 | 9.2% | `context_act_gate` (query_mem_op, memory): mem-op 4,915,200,000B  → 单次 **5.6889 ms** × 64 层 = **364.089 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **1.5170 ms** × 64 层 = **97.090 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **1.5170 ms** × 64 层 = **97.090 ms** |
| * GEMM | 3369.483 | 55.4% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×51200×5120 (fp8)  → 单次 **35.0988 ms** × 64 层 = **2246.322 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×5120×25600 (fp8)  → 单次 **17.5494 ms** × 64 层 = **1123.161 ms** |
| **总计** | **6086.402** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:6086.40 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h100_sxm` (SOL), BS=1, TTFT=2782.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 521.129 | 35.2% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **5.0891 ms** × 64 层 = **325.705 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×10240×5120 (fp8)  → 单次 **1.6964 ms** × 64 层 = **108.568 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×5120×8192 (fp8)  → 单次 **1.3571 ms** × 64 层 = **86.855 ms** |
| Logits + Other | 0.562 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **0.4645 ms** × 1 层 = **0.465 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 327,680,000B  → 单次 **0.0978 ms** × 1 层 = **0.098 ms** |
| * Elementwise / Norm | 143.984 | 9.7% | `context_act_gate` (query_mem_op, memory): mem-op 4,915,200,000B  → 单次 **1.4672 ms** × 64 层 = **93.902 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.3913 ms** × 64 层 = **25.041 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.3913 ms** × 64 层 = **25.041 ms** |
| * GEMM | 814.263 | 55.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×51200×5120 (fp8)  → 单次 **8.4819 ms** × 64 层 = **542.842 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×5120×25600 (fp8)  → 单次 **4.2410 ms** × 64 层 = **271.421 ms** |
| **总计** | **1479.938** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1479.94 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `ascend_950pr` (SOL), BS=1, TTFT=5577.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1046.899 | 44.4% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **12.5829 ms** × 64 层 = **805.307 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×10240×5120 (nvfp4)  → 单次 **2.0972 ms** × 64 层 = **134.218 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×5120×8192 (nvfp4)  → 单次 **1.6777 ms** × 64 层 = **107.374 ms** |
| Logits + Other | 1.177 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **0.9726 ms** × 1 层 = **0.973 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 327,680,000B  → 单次 **0.2048 ms** × 1 层 = **0.205 ms** |
| * Elementwise / Norm | 301.466 | 12.8% | `context_act_gate` (query_mem_op, memory): mem-op 4,915,200,000B  → 单次 **3.0720 ms** × 64 层 = **196.608 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.8192 ms** × 64 层 = **52.429 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.8192 ms** × 64 层 = **52.429 ms** |
| * GEMM | 1006.633 | 42.7% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×51200×5120 (nvfp4)  → 单次 **10.4858 ms** × 64 层 = **671.089 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×5120×25600 (nvfp4)  → 单次 **5.2429 ms** × 64 层 = **335.544 ms** |
| **总计** | **2356.175** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2356.17 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `mi355x` (SOL), BS=5, TTFT=4494.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 832.027 | 43.0% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **10.0003 ms** × 64 层 = **640.021 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 160000×10240×5120 (nvfp4)  → 单次 **1.6667 ms** × 64 层 = **106.670 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 160000×5120×8192 (nvfp4)  → 单次 **1.3334 ms** × 64 层 = **85.336 ms** |
| Logits + Other | 0.399 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,638,400,000B  → 单次 **0.2048 ms** × 1 层 = **0.205 ms**<br>`context_logits_gemm` (query_gemm, memory): GEMM 5×151936×5120 (float16)  → 单次 **0.1947 ms** × 1 层 = **0.195 ms** |
| * Elementwise / Norm | 301.466 | 15.6% | `context_act_gate` (query_mem_op, memory): mem-op 24,576,000,000B  → 单次 **3.0720 ms** × 64 层 = **196.608 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 6,553,600,000B  → 单次 **0.8192 ms** × 64 层 = **52.429 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 6,553,600,000B  → 单次 **0.8192 ms** × 64 层 = **52.429 ms** |
| * GEMM | 800.026 | 41.4% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 160000×51200×5120 (nvfp4)  → 单次 **8.3336 ms** × 64 层 = **533.351 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 160000×5120×25600 (nvfp4)  → 单次 **4.1668 ms** × 64 层 = **266.675 ms** |
| **总计** | **1933.919** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1933.92 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h200_sxm` (SOL), BS=1, TTFT=2739.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 521.129 | 36.3% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **5.0891 ms** × 64 层 = **325.705 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×10240×5120 (fp8)  → 单次 **1.6964 ms** × 64 层 = **108.568 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×5120×8192 (fp8)  → 单次 **1.3571 ms** × 64 层 = **86.855 ms** |
| Logits + Other | 0.392 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **0.3242 ms** × 1 层 = **0.324 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 327,680,000B  → 单次 **0.0683 ms** × 1 层 = **0.068 ms** |
| * Elementwise / Norm | 100.489 | 7.0% | `context_act_gate` (query_mem_op, memory): mem-op 4,915,200,000B  → 单次 **1.0240 ms** × 64 层 = **65.536 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.2731 ms** × 64 层 = **17.476 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.2731 ms** × 64 层 = **17.476 ms** |
| * GEMM | 814.263 | 56.7% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×51200×5120 (fp8)  → 单次 **8.4819 ms** × 64 层 = **542.842 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×5120×25600 (fp8)  → 单次 **4.2410 ms** × 64 层 = **271.421 ms** |
| **总计** | **1436.273** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1436.27 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `mi308x` (SOL), BS=1, TTFT=12944.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2538.897 | 38.5% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **24.7939 ms** × 64 层 = **1586.811 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×10240×5120 (fp8)  → 单次 **8.2646 ms** × 64 层 = **528.937 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×5120×8192 (fp8)  → 单次 **6.6117 ms** × 64 层 = **423.149 ms** |
| Logits + Other | 0.355 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **0.2936 ms** × 1 层 = **0.294 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 327,680,000B  → 单次 **0.0618 ms** × 1 层 = **0.062 ms** |
| * Elementwise / Norm | 91.008 | 1.4% | `context_act_gate` (query_mem_op, memory): mem-op 4,915,200,000B  → 单次 **0.9274 ms** × 64 层 = **59.353 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.2473 ms** × 64 层 = **15.828 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.2473 ms** × 64 层 = **15.828 ms** |
| * GEMM | 3967.026 | 60.1% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×51200×5120 (fp8)  → 单次 **41.3232 ms** × 64 层 = **2644.684 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×5120×25600 (fp8)  → 单次 **20.6616 ms** × 64 层 = **1322.342 ms** |
| **总计** | **6597.287** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:6597.29 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx4090` (SOL), BS=1, TTFT=8375.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1559.444 | 34.8% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **15.2289 ms** × 64 层 = **974.653 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×10240×5120 (fp8)  → 单次 **5.0763 ms** × 64 层 = **324.884 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×5120×8192 (fp8)  → 单次 **4.0611 ms** × 64 层 = **259.907 ms** |
| Logits + Other | 1.869 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **1.5438 ms** × 1 层 = **1.544 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 327,680,000B  → 单次 **0.3251 ms** × 1 层 = **0.325 ms** |
| * Elementwise / Norm | 478.517 | 10.7% | `context_act_gate` (query_mem_op, memory): mem-op 4,915,200,000B  → 单次 **4.8762 ms** × 64 层 = **312.076 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **1.3003 ms** × 64 层 = **83.220 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **1.3003 ms** × 64 层 = **83.220 ms** |
| * GEMM | 2436.630 | 54.4% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×51200×5120 (fp8)  → 单次 **25.3816 ms** × 64 层 = **1624.420 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×5120×25600 (fp8)  → 单次 **12.6908 ms** × 64 层 = **812.210 ms** |
| **总计** | **4476.460** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4476.46 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx4090_48gb` (SOL), BS=1, TTFT=8375.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1559.444 | 34.8% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **15.2289 ms** × 64 层 = **974.653 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×10240×5120 (fp8)  → 单次 **5.0763 ms** × 64 层 = **324.884 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×5120×8192 (fp8)  → 单次 **4.0611 ms** × 64 层 = **259.907 ms** |
| Logits + Other | 1.869 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **1.5438 ms** × 1 层 = **1.544 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 327,680,000B  → 单次 **0.3251 ms** × 1 层 = **0.325 ms** |
| * Elementwise / Norm | 478.517 | 10.7% | `context_act_gate` (query_mem_op, memory): mem-op 4,915,200,000B  → 单次 **4.8762 ms** × 64 层 = **312.076 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **1.3003 ms** × 64 层 = **83.220 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **1.3003 ms** × 64 层 = **83.220 ms** |
| * GEMM | 2436.630 | 54.4% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×51200×5120 (fp8)  → 单次 **25.3816 ms** × 64 层 = **1624.420 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×5120×25600 (fp8)  → 单次 **12.6908 ms** × 64 层 = **812.210 ms** |
| **总计** | **4476.460** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4476.46 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx_pro_5000` (SOL), BS=1, TTFT=8046.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1525.535 | 45.5% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **18.3358 ms** × 64 层 = **1173.489 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×10240×5120 (nvfp4)  → 单次 **3.0560 ms** × 64 层 = **195.581 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×5120×8192 (nvfp4)  → 单次 **2.4448 ms** × 64 层 = **156.465 ms** |
| Logits + Other | 1.402 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **1.1578 ms** × 1 层 = **1.158 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 327,680,000B  → 单次 **0.2438 ms** × 1 层 = **0.244 ms** |
| * Elementwise / Norm | 358.888 | 10.7% | `context_act_gate` (query_mem_op, memory): mem-op 4,915,200,000B  → 单次 **3.6571 ms** × 64 层 = **234.057 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.9752 ms** × 64 层 = **62.415 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.9752 ms** × 64 层 = **62.415 ms** |
| * GEMM | 1466.860 | 43.8% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×51200×5120 (nvfp4)  → 单次 **15.2798 ms** × 64 层 = **977.907 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×5120×25600 (nvfp4)  → 单次 **7.6399 ms** × 64 层 = **488.953 ms** |
| **总计** | **3352.685** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3352.68 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `vera_rubin` (SOL), BS=16, TTFT=3935.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 712.719 | 45.1% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **9.2035 ms** × 64 层 = **589.024 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 512000×10240×5120 (nvfp4)  → 单次 **1.0737 ms** × 64 层 = **68.719 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 512000×5120×8192 (nvfp4)  → 单次 **0.8590 ms** × 64 层 = **54.976 ms** |
| Logits + Other | 0.309 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **0.2383 ms** × 1 层 = **0.238 ms**<br>`context_logits_gemm` (query_gemm, memory): GEMM 16×151936×5120 (float16)  → 单次 **0.0709 ms** × 1 层 = **0.071 ms** |
| * Elementwise / Norm | 350.796 | 22.2% | `context_act_gate` (query_mem_op, memory): mem-op 78,643,200,000B  → 单次 **3.5747 ms** × 64 层 = **228.780 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 20,971,520,000B  → 单次 **0.9533 ms** × 64 层 = **61.008 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 20,971,520,000B  → 单次 **0.9533 ms** × 64 层 = **61.008 ms** |
| * GEMM | 515.396 | 32.6% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 512000×51200×5120 (nvfp4)  → 单次 **5.3687 ms** × 64 层 = **343.597 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 512000×5120×25600 (nvfp4)  → 单次 **2.6844 ms** × 64 层 = **171.799 ms** |
| **总计** | **1579.221** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1579.22 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx5090` (SOL), BS=1, TTFT=5303.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 999.151 | 44.8% | `context_attention` (query_mem_op, memory): mem-op 1,024B  → 单次 **12.0123 ms** × 64 层 = **768.789 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 32000×10240×5120 (nvfp4)  → 单次 **1.9997 ms** × 64 层 = **127.979 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×5120×8192 (nvfp4)  → 单次 **1.5997 ms** × 64 层 = **102.383 ms** |
| Logits + Other | 1.047 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **0.8645 ms** × 1 层 = **0.865 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 327,680,000B  → 单次 **0.1820 ms** × 1 层 = **0.182 ms** |
| * Elementwise / Norm | 267.969 | 12.0% | `context_act_gate` (query_mem_op, memory): mem-op 4,915,200,000B  → 单次 **2.7307 ms** × 64 层 = **174.763 ms**<br>`context_add_norm_1` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.7282 ms** × 64 层 = **46.603 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.7282 ms** × 64 层 = **46.603 ms** |
| * GEMM | 959.841 | 43.1% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×51200×5120 (nvfp4)  → 单次 **9.9983 ms** × 64 层 = **639.894 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×5120×25600 (nvfp4)  → 单次 **4.9992 ms** × 64 层 = **319.947 ms** |
| **总计** | **2228.008** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2228.01 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h20_96gb` (EMPIRICAL), BS=8, TTFT=4860.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 929.702 | 21.1% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×10240×5120 (fp8)  → 单次 **7.0850 ms** × 64 层 = **453.438 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×8192 (fp8)  → 单次 **5.6680 ms** × 64 层 = **362.751 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷8.3e-05): mem-op 1,024B  → 单次 **1.7736 ms** × 64 层 = **113.513 ms** |
| Logits + Other | 0.528 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×151936×5120 (float16)  → 单次 **0.4751 ms** × 1 层 = **0.475 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 163,840,000B  → 单次 **0.0530 ms** × 1 层 = **0.053 ms** |
| * Elementwise / Norm | 74.104 | 1.7% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 2,457,600,000B  → 单次 **0.7523 ms** × 64 层 = **48.145 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 655,360,000B  → 单次 **0.2028 ms** × 64 层 = **12.980 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 655,360,000B  → 单次 **0.2028 ms** × 64 层 = **12.980 ms** |
| * GEMM | 3400.787 | 77.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×51200×5120 (fp8)  → 单次 **35.4249 ms** × 64 层 = **2267.191 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×25600 (fp8)  → 单次 **17.7124 ms** × 64 层 = **1133.596 ms** |
| **总计** | **4405.121** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4405.12 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `b200_sxm` (EMPIRICAL), BS=64, TTFT=1712.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 274.554 | 18.7% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×10240×5120 (nvfp4)  → 单次 **1.8641 ms** × 64 层 = **119.305 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×5120×8192 (nvfp4)  → 单次 **1.4913 ms** × 64 层 = **95.444 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **0.9345 ms** × 64 层 = **59.806 ms** |
| Logits + Other | 0.454 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×151936×5120 (float16)  → 单次 **0.2462 ms** × 1 层 = **0.246 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,310,720,000B  → 单次 **0.2078 ms** × 1 层 = **0.208 ms** |
| * Elementwise / Norm | 302.042 | 20.5% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 19,660,800,000B  → 单次 **3.0750 ms** × 64 层 = **196.800 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 5,242,880,000B  → 单次 **0.8222 ms** × 64 层 = **52.621 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 5,242,880,000B  → 单次 **0.8222 ms** × 64 层 = **52.621 ms** |
| * GEMM | 894.785 | 60.8% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×51200×5120 (nvfp4)  → 单次 **9.3207 ms** × 64 层 = **596.523 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×5120×25600 (nvfp4)  → 单次 **4.6603 ms** × 64 层 = **298.262 ms** |
| **总计** | **1471.835** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1471.83 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h20` (EMPIRICAL), BS=8, TTFT=4860.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 929.702 | 21.1% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×10240×5120 (fp8)  → 单次 **7.0850 ms** × 64 层 = **453.438 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×8192 (fp8)  → 单次 **5.6680 ms** × 64 层 = **362.751 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷8.3e-05): mem-op 1,024B  → 单次 **1.7736 ms** × 64 层 = **113.513 ms** |
| Logits + Other | 0.528 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×151936×5120 (float16)  → 单次 **0.4751 ms** × 1 层 = **0.475 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 163,840,000B  → 单次 **0.0530 ms** × 1 层 = **0.053 ms** |
| * Elementwise / Norm | 74.104 | 1.7% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 2,457,600,000B  → 单次 **0.7523 ms** × 64 层 = **48.145 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 655,360,000B  → 单次 **0.2028 ms** × 64 层 = **12.980 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 655,360,000B  → 单次 **0.2028 ms** × 64 层 = **12.980 ms** |
| * GEMM | 3400.787 | 77.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×51200×5120 (fp8)  → 单次 **35.4249 ms** × 64 层 = **2267.191 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×25600 (fp8)  → 单次 **17.7124 ms** × 64 层 = **1133.596 ms** |
| **总计** | **4405.121** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4405.12 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h100_sxm` (EMPIRICAL), BS=44, TTFT=4436.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 765.222 | 18.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 88000×10240×5120 (fp8)  → 单次 **5.8313 ms** × 64 层 = **373.204 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 88000×5120×8192 (fp8)  → 单次 **4.6650 ms** × 64 层 = **298.563 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **1.4602 ms** × 64 层 = **93.455 ms** |
| Logits + Other | 0.925 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 44×151936×5120 (float16)  → 单次 **0.5857 ms** × 1 层 = **0.586 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 901,120,000B  → 单次 **0.3392 ms** × 1 层 = **0.339 ms** |
| * Elementwise / Norm | 495.520 | 12.2% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 13,516,800,000B  → 单次 **5.0466 ms** × 64 层 = **322.981 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,604,480,000B  → 单次 **1.3480 ms** × 64 层 = **86.269 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,604,480,000B  → 单次 **1.3480 ms** × 64 层 = **86.269 ms** |
| * GEMM | 2799.030 | 68.9% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 88000×51200×5120 (fp8)  → 单次 **29.1566 ms** × 64 层 = **1866.020 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 88000×5120×25600 (fp8)  → 单次 **14.5783 ms** × 64 层 = **933.010 ms** |
| **总计** | **4060.696** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4060.70 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `gb200` (EMPIRICAL), BS=64, TTFT=1572.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 247.114 | 18.2% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×10240×5120 (nvfp4)  → 单次 **1.6777 ms** × 64 层 = **107.374 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×5120×8192 (nvfp4)  → 单次 **1.3422 ms** × 64 层 = **85.899 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **0.8413 ms** × 64 层 = **53.841 ms** |
| Logits + Other | 0.454 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×151936×5120 (float16)  → 单次 **0.2462 ms** × 1 层 = **0.246 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,310,720,000B  → 单次 **0.2078 ms** × 1 层 = **0.208 ms** |
| * Elementwise / Norm | 302.042 | 22.3% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 19,660,800,000B  → 单次 **3.0750 ms** × 64 层 = **196.800 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 5,242,880,000B  → 单次 **0.8222 ms** × 64 层 = **52.621 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 5,242,880,000B  → 单次 **0.8222 ms** × 64 层 = **52.621 ms** |
| * GEMM | 805.306 | 59.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×51200×5120 (nvfp4)  → 单次 **8.3886 ms** × 64 层 = **536.871 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×5120×25600 (nvfp4)  → 单次 **4.1943 ms** × 64 层 = **268.435 ms** |
| **总计** | **1354.916** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1354.92 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `ascend_950pr` (EMPIRICAL), BS=33, TTFT=4865.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 796.023 | 19.1% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 66000×10240×5120 (nvfp4)  → 单次 **5.4067 ms** × 64 层 = **346.030 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 66000×5120×8192 (nvfp4)  → 单次 **4.3254 ms** × 64 层 = **276.824 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00021): mem-op 1,024B  → 单次 **2.7058 ms** × 64 层 = **173.169 ms** |
| Logits + Other | 1.755 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×151936×5120 (float16)  → 单次 **1.2236 ms** × 1 层 = **1.224 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 675,840,000B  → 单次 **0.5310 ms** × 1 层 = **0.531 ms** |
| * Elementwise / Norm | 777.792 | 18.6% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 10,137,600,000B  → 单次 **7.9230 ms** × 64 层 = **507.072 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 2,703,360,000B  → 单次 **2.1150 ms** × 64 层 = **135.360 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 2,703,360,000B  → 单次 **2.1150 ms** × 64 层 = **135.360 ms** |
| * GEMM | 2595.226 | 62.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 66000×51200×5120 (nvfp4)  → 单次 **27.0336 ms** × 64 层 = **1730.150 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 66000×5120×25600 (nvfp4)  → 单次 **13.5168 ms** × 64 层 = **865.075 ms** |
| **总计** | **4170.795** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4170.80 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx_pro_5000` (EMPIRICAL), BS=23, TTFT=4796.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 808.455 | 19.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 46000×10240×5120 (nvfp4)  → 单次 **5.4912 ms** × 64 层 = **351.435 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 46000×5120×8192 (nvfp4)  → 单次 **4.3929 ms** × 64 层 = **281.148 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00025): mem-op 1,024B  → 单次 **2.7480 ms** × 64 层 = **175.872 ms** |
| Logits + Other | 1.895 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×151936×5120 (float16)  → 单次 **1.4537 ms** × 1 层 = **1.454 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 471,040,000B  → 单次 **0.4411 ms** × 1 层 = **0.441 ms** |
| * Elementwise / Norm | 645.452 | 15.8% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 7,065,600,000B  → 单次 **6.5744 ms** × 64 层 = **420.763 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,884,160,000B  → 单次 **1.7554 ms** × 64 层 = **112.344 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,884,160,000B  → 单次 **1.7554 ms** × 64 层 = **112.344 ms** |
| * GEMM | 2635.765 | 64.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 46000×51200×5120 (nvfp4)  → 单次 **27.4559 ms** × 64 层 = **1757.177 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 46000×5120×25600 (nvfp4)  → 单次 **13.7279 ms** × 64 层 = **878.588 ms** |
| **总计** | **4091.567** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4091.57 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx5090` (EMPIRICAL), BS=8, TTFT=1115.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 184.171 | 19.3% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×10240×5120 (nvfp4)  → 单次 **1.2498 ms** × 64 层 = **79.987 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×8192 (nvfp4)  → 单次 **0.9998 ms** × 64 层 = **63.989 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00019): mem-op 1,024B  → 单次 **0.6280 ms** × 64 层 = **40.195 ms** |
| Logits + Other | 1.199 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×151936×5120 (float16)  → 单次 **1.0822 ms** × 1 层 = **1.082 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 163,840,000B  → 单次 **0.1168 ms** × 1 层 = **0.117 ms** |
| * Elementwise / Norm | 168.057 | 17.6% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 2,457,600,000B  → 单次 **1.7097 ms** × 64 层 = **109.419 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 655,360,000B  → 单次 **0.4581 ms** × 64 层 = **29.319 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 655,360,000B  → 单次 **0.4581 ms** × 64 层 = **29.319 ms** |
| * GEMM | 599.900 | 62.9% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×51200×5120 (nvfp4)  → 单次 **6.2490 ms** × 64 层 = **399.934 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×25600 (nvfp4)  → 单次 **3.1245 ms** × 64 层 = **199.967 ms** |
| **总计** | **953.327** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:953.33 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `l20` (EMPIRICAL), BS=12, TTFT=4972.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 863.584 | 19.0% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×10240×5120 (fp8)  → 单次 **6.5810 ms** × 64 层 = **421.185 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×5120×8192 (fp8)  → 单次 **5.2648 ms** × 64 层 = **336.948 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00039): mem-op 1,024B  → 单次 **1.6477 ms** × 64 层 = **105.451 ms** |
| Logits + Other | 2.615 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 12×151936×5120 (float16)  → 单次 **2.2564 ms** × 1 层 = **2.256 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 245,760,000B  → 单次 **0.3586 ms** × 1 层 = **0.359 ms** |
| * Elementwise / Norm | 523.954 | 11.5% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 3,686,400,000B  → 单次 **5.3363 ms** × 64 层 = **341.525 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 983,040,000B  → 单次 **1.4252 ms** × 64 层 = **91.214 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 983,040,000B  → 单次 **1.4252 ms** × 64 层 = **91.214 ms** |
| * GEMM | 3158.890 | 69.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×51200×5120 (fp8)  → 单次 **32.9051 ms** × 64 层 = **2105.927 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×5120×25600 (fp8)  → 单次 **16.4526 ms** × 64 层 = **1052.963 ms** |
| **总计** | **4549.043** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4549.04 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h200_sxm` (EMPIRICAL), BS=51, TTFT=4967.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 886.937 | 19.6% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 102000×10240×5120 (fp8)  → 单次 **6.7590 ms** × 64 层 = **432.577 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 102000×5120×8192 (fp8)  → 单次 **5.4072 ms** × 64 层 = **346.062 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷7.1e-05): mem-op 1,024B  → 单次 **1.6922 ms** × 64 层 = **108.298 ms** |
| Logits + Other | 0.684 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 51×151936×5120 (float16)  → 单次 **0.4093 ms** × 1 层 = **0.409 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,044,480,000B  → 单次 **0.2750 ms** × 1 层 = **0.275 ms** |
| * Elementwise / Norm | 400.960 | 8.8% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 15,667,200,000B  → 单次 **4.0830 ms** × 64 层 = **261.312 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 4,177,920,000B  → 单次 **1.0910 ms** × 64 层 = **69.824 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 4,177,920,000B  → 单次 **1.0910 ms** × 64 层 = **69.824 ms** |
| * GEMM | 3244.330 | 71.6% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 102000×51200×5120 (fp8)  → 单次 **33.7951 ms** × 64 层 = **2162.887 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 102000×5120×25600 (fp8)  → 单次 **16.8976 ms** × 64 层 = **1081.443 ms** |
| **总计** | **4532.912** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4532.91 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `b300_sxm` (EMPIRICAL), BS=64, TTFT=1364.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 207.062 | 18.4% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×10240×5120 (nvfp4)  → 单次 **1.2783 ms** × 64 层 = **81.809 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×5120×8192 (nvfp4)  → 单次 **1.0226 ms** × 64 层 = **65.447 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **0.9345 ms** × 64 层 = **59.806 ms** |
| Logits + Other | 0.454 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×151936×5120 (float16)  → 单次 **0.2462 ms** × 1 层 = **0.246 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,310,720,000B  → 单次 **0.2078 ms** × 1 层 = **0.208 ms** |
| * Elementwise / Norm | 302.042 | 26.9% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 19,660,800,000B  → 单次 **3.0750 ms** × 64 层 = **196.800 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 5,242,880,000B  → 单次 **0.8222 ms** × 64 层 = **52.621 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 5,242,880,000B  → 单次 **0.8222 ms** × 64 层 = **52.621 ms** |
| * GEMM | 613.567 | 54.6% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×51200×5120 (nvfp4)  → 单次 **6.3913 ms** × 64 层 = **409.045 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×5120×25600 (nvfp4)  → 单次 **3.1957 ms** × 64 层 = **204.522 ms** |
| **总计** | **1123.124** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1123.12 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx4090` (EMPIRICAL), BS=1, TTFT=310.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 52.186 | 18.5% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×10240×5120 (fp8)  → 单次 **0.3966 ms** × 64 层 = **25.382 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×5120×8192 (fp8)  → 单次 **0.3173 ms** × 64 层 = **20.305 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00034): mem-op 1,024B  → 单次 **0.1016 ms** × 64 层 = **6.500 ms** |
| Logits + Other | 1.958 | 0.7% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **1.9297 ms** × 1 层 = **1.930 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.72): mem-op 20,480,000B  → 单次 **0.0284 ms** × 1 层 = **0.028 ms** |
| * Elementwise / Norm | 37.960 | 13.4% | `context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 307,200,000B  → 单次 **0.3840 ms** × 64 层 = **24.573 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 81,920,000B  → 单次 **0.1046 ms** × 64 层 = **6.694 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 81,920,000B  → 单次 **0.1046 ms** × 64 层 = **6.694 ms** |
| * GEMM | 190.362 | 67.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×51200×5120 (fp8)  → 单次 **1.9829 ms** × 64 层 = **126.908 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×5120×25600 (fp8)  → 单次 **0.9915 ms** × 64 层 = **63.454 ms** |
| **总计** | **282.466** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:282.47 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `gb300` (EMPIRICAL), BS=64, TTFT=1239.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 182.690 | 17.9% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×10240×5120 (nvfp4)  → 单次 **1.1185 ms** × 64 层 = **71.583 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×5120×8192 (nvfp4)  → 单次 **0.8948 ms** × 64 层 = **57.266 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **0.8413 ms** × 64 层 = **53.841 ms** |
| Logits + Other | 0.454 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×151936×5120 (float16)  → 单次 **0.2462 ms** × 1 层 = **0.246 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,310,720,000B  → 单次 **0.2078 ms** × 1 层 = **0.208 ms** |
| * Elementwise / Norm | 302.042 | 29.6% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 19,660,800,000B  → 单次 **3.0750 ms** × 64 层 = **196.800 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 5,242,880,000B  → 单次 **0.8222 ms** × 64 层 = **52.621 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 5,242,880,000B  → 单次 **0.8222 ms** × 64 层 = **52.621 ms** |
| * GEMM | 536.871 | 52.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×51200×5120 (nvfp4)  → 单次 **5.5924 ms** × 64 层 = **357.914 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×5120×25600 (nvfp4)  → 单次 **2.7962 ms** × 64 层 = **178.957 ms** |
| **总计** | **1022.056** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1022.06 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `mi355x` (EMPIRICAL), BS=64, TTFT=1563.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 245.495 | 18.2% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×10240×5120 (nvfp4)  → 单次 **1.6667 ms** × 64 层 = **106.670 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×5120×8192 (nvfp4)  → 单次 **1.3334 ms** × 64 层 = **85.336 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **0.8358 ms** × 64 层 = **53.489 ms** |
| Logits + Other | 0.454 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×151936×5120 (float16)  → 单次 **0.2462 ms** × 1 层 = **0.246 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,310,720,000B  → 单次 **0.2078 ms** × 1 层 = **0.208 ms** |
| * Elementwise / Norm | 302.042 | 22.4% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 19,660,800,000B  → 单次 **3.0750 ms** × 64 层 = **196.800 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 5,242,880,000B  → 单次 **0.8222 ms** × 64 层 = **52.621 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 5,242,880,000B  → 单次 **0.8222 ms** × 64 层 = **52.621 ms** |
| * GEMM | 800.026 | 59.3% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×51200×5120 (nvfp4)  → 单次 **8.3336 ms** × 64 层 = **533.351 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×5120×25600 (nvfp4)  → 单次 **4.1668 ms** × 64 层 = **266.675 ms** |
| **总计** | **1348.017** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1348.02 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `vera_rubin` (EMPIRICAL), BS=64, TTFT=389.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 54.148 | 16.6% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×10240×5120 (nvfp4)  → 单次 **0.3355 ms** × 64 层 = **21.475 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×5120×8192 (nvfp4)  → 单次 **0.2684 ms** × 64 层 = **17.180 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷1.6e-05): mem-op 1,024B  → 单次 **0.2421 ms** × 64 层 = **15.493 ms** |
| Logits + Other | 0.167 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×151936×5120 (float16)  → 单次 **0.0895 ms** × 1 层 = **0.090 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 1,310,720,000B  → 单次 **0.0775 ms** × 1 层 = **0.077 ms** |
| * Elementwise / Norm | 110.200 | 33.8% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 19,660,800,000B  → 单次 **1.1201 ms** × 64 层 = **71.686 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 5,242,880,000B  → 单次 **0.3009 ms** × 64 层 = **19.257 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 5,242,880,000B  → 单次 **0.3009 ms** × 64 层 = **19.257 ms** |
| * GEMM | 161.061 | 49.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×51200×5120 (nvfp4)  → 单次 **1.6777 ms** × 64 层 = **107.374 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×5120×25600 (nvfp4)  → 单次 **0.8389 ms** × 64 层 = **53.687 ms** |
| **总计** | **325.576** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:325.58 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h800_sxm` (EMPIRICAL), BS=44, TTFT=4434.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 764.835 | 18.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 88000×10240×5120 (fp8)  → 单次 **5.8284 ms** × 64 层 = **373.015 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 88000×5120×8192 (fp8)  → 单次 **4.6627 ms** × 64 层 = **298.412 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **1.4595 ms** × 64 层 = **93.408 ms** |
| Logits + Other | 0.925 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 44×151936×5120 (float16)  → 单次 **0.5857 ms** × 1 层 = **0.586 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 901,120,000B  → 单次 **0.3392 ms** × 1 层 = **0.339 ms** |
| * Elementwise / Norm | 495.520 | 12.2% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 13,516,800,000B  → 单次 **5.0466 ms** × 64 层 = **322.981 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,604,480,000B  → 单次 **1.3480 ms** × 64 层 = **86.269 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,604,480,000B  → 单次 **1.3480 ms** × 64 层 = **86.269 ms** |
| * GEMM | 2797.616 | 68.9% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 88000×51200×5120 (fp8)  → 单次 **29.1418 ms** × 64 层 = **1865.077 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 88000×5120×25600 (fp8)  → 单次 **14.5709 ms** × 64 层 = **932.539 ms** |
| **总计** | **4058.895** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4058.90 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx_pro_6000` (EMPIRICAL), BS=40, TTFT=4908.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 771.906 | 18.2% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×10240×5120 (nvfp4)  → 单次 **5.2429 ms** × 64 层 = **335.544 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×5120×8192 (nvfp4)  → 单次 **4.1943 ms** × 64 层 = **268.435 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00021): mem-op 1,024B  → 单次 **2.6238 ms** × 64 层 = **167.926 ms** |
| Logits + Other | 1.872 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 40×151936×5120 (float16)  → 单次 **1.2276 ms** × 1 层 = **1.228 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 819,200,000B  → 单次 **0.6442 ms** × 1 层 = **0.644 ms** |
| * Elementwise / Norm | 944.426 | 22.3% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 12,288,000,000B  → 单次 **9.6210 ms** × 64 层 = **615.746 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,276,800,000B  → 单次 **2.5678 ms** × 64 层 = **164.340 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,276,800,000B  → 单次 **2.5678 ms** × 64 层 = **164.340 ms** |
| * GEMM | 2516.582 | 59.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×51200×5120 (nvfp4)  → 单次 **26.2144 ms** × 64 层 = **1677.722 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×5120×25600 (nvfp4)  → 单次 **13.1072 ms** × 64 层 = **838.861 ms** |
| **总计** | **4234.786** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4234.79 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `mi308x` (EMPIRICAL), BS=11, TTFT=4877.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 931.992 | 21.1% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 22000×10240×5120 (fp8)  → 单次 **7.1024 ms** × 64 层 = **454.555 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 22000×5120×8192 (fp8)  → 单次 **5.6819 ms** × 64 层 = **363.644 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷6.4e-05): mem-op 1,024B  → 单次 **1.7780 ms** × 64 层 = **113.792 ms** |
| Logits + Other | 0.424 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 11×151936×5120 (float16)  → 单次 **0.3678 ms** × 1 层 = **0.368 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 225,280,000B  → 单次 **0.0561 ms** × 1 层 = **0.056 ms** |
| * Elementwise / Norm | 78.786 | 1.8% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 3,379,200,000B  → 单次 **0.8000 ms** × 64 层 = **51.199 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 901,120,000B  → 单次 **0.2155 ms** × 64 层 = **13.794 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 901,120,000B  → 单次 **0.2155 ms** × 64 层 = **13.794 ms** |
| * GEMM | 3409.163 | 77.1% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 22000×51200×5120 (fp8)  → 单次 **35.5121 ms** × 64 层 = **2272.776 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 22000×5120×25600 (fp8)  → 单次 **17.7561 ms** × 64 层 = **1136.388 ms** |
| **总计** | **4420.365** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4420.37 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx4090_48gb` (EMPIRICAL), BS=12, TTFT=3667.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 624.541 | 18.6% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×10240×5120 (fp8)  → 单次 **4.7590 ms** × 64 层 = **304.579 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×5120×8192 (fp8)  → 单次 **3.8072 ms** × 64 层 = **243.663 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00034): mem-op 1,024B  → 单次 **1.1922 ms** × 64 层 = **76.299 ms** |
| Logits + Other | 2.242 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 12×151936×5120 (float16)  → 单次 **1.9340 ms** × 1 层 = **1.934 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 245,760,000B  → 单次 **0.3078 ms** × 1 层 = **0.308 ms** |
| * Elementwise / Norm | 449.186 | 13.4% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 3,686,400,000B  → 单次 **4.5744 ms** × 64 层 = **292.763 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 983,040,000B  → 单次 **1.2220 ms** × 64 层 = **78.211 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 983,040,000B  → 单次 **1.2220 ms** × 64 层 = **78.211 ms** |
| * GEMM | 2284.341 | 68.0% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×51200×5120 (fp8)  → 单次 **23.7952 ms** × 64 层 = **1522.894 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×5120×25600 (fp8)  → 单次 **11.8976 ms** × 64 层 = **761.447 ms** |
| **总计** | **3360.309** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3360.31 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h20` (EMPIRICAL), BS=1, TTFT=8828.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1723.219 | 33.1% | `context_attention` (query_mem_op, memory, empirical ÷8.3e-05): mem-op 1,024B  → 单次 **14.1723 ms** × 64 层 = **907.030 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×10240×5120 (fp8)  → 单次 **7.0850 ms** × 64 层 = **453.438 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×8192 (fp8)  → 单次 **5.6680 ms** × 64 层 = **362.751 ms** |
| Logits + Other | 0.527 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **0.4744 ms** × 1 层 = **0.474 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 163,840,000B  → 单次 **0.0530 ms** × 1 层 = **0.053 ms** |
| * Elementwise / Norm | 74.104 | 1.4% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 2,457,600,000B  → 单次 **0.7523 ms** × 64 层 = **48.145 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 655,360,000B  → 单次 **0.2028 ms** × 64 层 = **12.980 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 655,360,000B  → 单次 **0.2028 ms** × 64 层 = **12.980 ms** |
| * GEMM | 3400.787 | 65.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×51200×5120 (fp8)  → 单次 **35.4249 ms** × 64 层 = **2267.191 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×25600 (fp8)  → 单次 **17.7124 ms** × 64 层 = **1133.596 ms** |
| **总计** | **5198.638** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5198.64 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `gb200` (EMPIRICAL), BS=11, TTFT=4744.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 856.463 | 36.0% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **9.2299 ms** × 64 层 = **590.712 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 176000×10240×5120 (nvfp4)  → 单次 **2.3069 ms** × 64 层 = **147.640 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 176000×5120×8192 (nvfp4)  → 单次 **1.8455 ms** × 64 层 = **118.112 ms** |
| Logits + Other | 0.528 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,802,240,000B  → 单次 **0.2846 ms** × 1 层 = **0.285 ms**<br>`context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 11×151936×5120 (float16)  → 单次 **0.2436 ms** × 1 层 = **0.244 ms** |
| * Elementwise / Norm | 415.091 | 17.4% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 27,033,600,000B  → 单次 **4.2270 ms** × 64 层 = **270.528 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 7,208,960,000B  → 单次 **1.1294 ms** × 64 层 = **72.282 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 7,208,960,000B  → 单次 **1.1294 ms** × 64 层 = **72.282 ms** |
| * GEMM | 1107.296 | 46.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 176000×51200×5120 (nvfp4)  → 单次 **11.5343 ms** × 64 层 = **738.198 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 176000×5120×25600 (nvfp4)  → 单次 **5.7672 ms** × 64 层 = **369.099 ms** |
| **总计** | **2379.378** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2379.38 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `b200_sxm` (EMPIRICAL), BS=10, TTFT=4750.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 865.112 | 36.6% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **9.3231 ms** × 64 层 = **596.677 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 160000×10240×5120 (nvfp4)  → 单次 **2.3302 ms** × 64 层 = **149.131 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 160000×5120×8192 (nvfp4)  → 单次 **1.8641 ms** × 64 层 = **119.305 ms** |
| Logits + Other | 0.503 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,638,400,000B  → 单次 **0.2590 ms** × 1 层 = **0.259 ms**<br>`context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×151936×5120 (float16)  → 单次 **0.2436 ms** × 1 层 = **0.244 ms** |
| * Elementwise / Norm | 377.408 | 16.0% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 24,576,000,000B  → 单次 **3.8430 ms** × 64 层 = **245.952 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 6,553,600,000B  → 单次 **1.0270 ms** × 64 层 = **65.728 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 6,553,600,000B  → 单次 **1.0270 ms** × 64 层 = **65.728 ms** |
| * GEMM | 1118.481 | 47.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 160000×51200×5120 (nvfp4)  → 单次 **11.6508 ms** × 64 层 = **745.654 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 160000×5120×25600 (nvfp4)  → 单次 **5.8254 ms** × 64 层 = **372.827 ms** |
| **总计** | **2361.504** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2361.50 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=8828.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1723.219 | 33.1% | `context_attention` (query_mem_op, memory, empirical ÷8.3e-05): mem-op 1,024B  → 单次 **14.1723 ms** × 64 层 = **907.030 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×10240×5120 (fp8)  → 单次 **7.0850 ms** × 64 层 = **453.438 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×8192 (fp8)  → 单次 **5.6680 ms** × 64 层 = **362.751 ms** |
| Logits + Other | 0.527 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **0.4744 ms** × 1 层 = **0.474 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 163,840,000B  → 单次 **0.0530 ms** × 1 层 = **0.053 ms** |
| * Elementwise / Norm | 74.104 | 1.4% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 2,457,600,000B  → 单次 **0.7523 ms** × 64 层 = **48.145 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 655,360,000B  → 单次 **0.2028 ms** × 64 层 = **12.980 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 655,360,000B  → 单次 **0.2028 ms** × 64 层 = **12.980 ms** |
| * GEMM | 3400.787 | 65.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×51200×5120 (fp8)  → 单次 **35.4249 ms** × 64 层 = **2267.191 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×25600 (fp8)  → 单次 **17.7124 ms** × 64 层 = **1133.596 ms** |
| **总计** | **5198.638** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5198.64 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `gb300` (EMPIRICAL), BS=12, TTFT=4675.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 837.672 | 40.0% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **10.0687 ms** × 64 层 = **644.399 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×10240×5120 (nvfp4)  → 单次 **1.6777 ms** × 64 层 = **107.374 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×5120×8192 (nvfp4)  → 单次 **1.3422 ms** × 64 层 = **85.899 ms** |
| Logits + Other | 0.554 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,966,080,000B  → 单次 **0.3102 ms** × 1 层 = **0.310 ms**<br>`context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 12×151936×5120 (float16)  → 单次 **0.2437 ms** × 1 层 = **0.244 ms** |
| * Elementwise / Norm | 452.774 | 21.6% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 29,491,200,000B  → 单次 **4.6110 ms** × 64 层 = **295.104 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 7,864,320,000B  → 单次 **1.2318 ms** × 64 层 = **78.835 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 7,864,320,000B  → 单次 **1.2318 ms** × 64 层 = **78.835 ms** |
| * GEMM | 805.306 | 38.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×51200×5120 (nvfp4)  → 单次 **8.3886 ms** × 64 层 = **536.871 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×5120×25600 (nvfp4)  → 单次 **4.1943 ms** × 64 层 = **268.435 ms** |
| **总计** | **2096.307** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2096.31 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h800_sxm` (EMPIRICAL), BS=3, TTFT=4200.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 773.313 | 30.1% | `context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **6.3606 ms** × 64 层 = **407.080 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 48000×10240×5120 (fp8)  → 单次 **3.1791 ms** × 64 层 = **203.463 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 48000×5120×8192 (fp8)  → 单次 **2.5433 ms** × 64 层 = **162.770 ms** |
| Logits + Other | 0.767 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×151936×5120 (float16)  → 单次 **0.5809 ms** × 1 层 = **0.581 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 491,520,000B  → 单次 **0.1864 ms** × 1 层 = **0.186 ms** |
| * Elementwise / Norm | 270.545 | 10.5% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 7,372,800,000B  → 单次 **2.7540 ms** × 64 层 = **176.259 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,966,080,000B  → 单次 **0.7366 ms** × 64 层 = **47.143 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,966,080,000B  → 单次 **0.7366 ms** × 64 层 = **47.143 ms** |
| * GEMM | 1525.972 | 59.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 48000×51200×5120 (fp8)  → 单次 **15.8955 ms** × 64 层 = **1017.315 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 48000×5120×25600 (fp8)  → 单次 **7.9478 ms** × 64 层 = **508.657 ms** |
| **总计** | **2570.598** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2570.60 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h100_sxm` (EMPIRICAL), BS=3, TTFT=4202.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 773.704 | 30.1% | `context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **6.3638 ms** × 64 层 = **407.285 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 48000×10240×5120 (fp8)  → 单次 **3.1807 ms** × 64 层 = **203.566 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 48000×5120×8192 (fp8)  → 单次 **2.5446 ms** × 64 层 = **162.853 ms** |
| Logits + Other | 0.767 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×151936×5120 (float16)  → 单次 **0.5809 ms** × 1 层 = **0.581 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 491,520,000B  → 单次 **0.1864 ms** × 1 层 = **0.186 ms** |
| * Elementwise / Norm | 270.545 | 10.5% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 7,372,800,000B  → 单次 **2.7540 ms** × 64 层 = **176.259 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,966,080,000B  → 单次 **0.7366 ms** × 64 层 = **47.143 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,966,080,000B  → 单次 **0.7366 ms** × 64 层 = **47.143 ms** |
| * GEMM | 1526.744 | 59.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 48000×51200×5120 (fp8)  → 单次 **15.9036 ms** × 64 层 = **1017.829 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 48000×5120×25600 (fp8)  → 单次 **7.9518 ms** × 64 层 = **508.915 ms** |
| **总计** | **2571.760** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2571.76 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=2650.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 486.693 | 37.3% | `context_attention` (query_mem_op, memory, empirical ÷0.00021): mem-op 1,024B  → 单次 **5.2453 ms** × 64 层 = **335.698 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×10240×5120 (nvfp4)  → 单次 **1.3107 ms** × 64 层 = **83.886 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×8192 (nvfp4)  → 单次 **1.0486 ms** × 64 层 = **67.109 ms** |
| Logits + Other | 1.347 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **1.2157 ms** × 1 层 = **1.216 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 163,840,000B  → 单次 **0.1310 ms** × 1 层 = **0.131 ms** |
| * Elementwise / Norm | 188.992 | 14.5% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 2,457,600,000B  → 单次 **1.9230 ms** × 64 层 = **123.072 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 655,360,000B  → 单次 **0.5150 ms** × 64 层 = **32.960 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 655,360,000B  → 单次 **0.5150 ms** × 64 层 = **32.960 ms** |
| * GEMM | 629.146 | 48.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×51200×5120 (nvfp4)  → 单次 **6.5536 ms** × 64 层 = **419.430 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×25600 (nvfp4)  → 单次 **3.2768 ms** × 64 层 = **209.715 ms** |
| **总计** | **1306.178** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1306.18 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=4223.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 771.754 | 29.7% | `context_attention` (query_mem_op, memory, empirical ÷0.00034): mem-op 1,024B  → 单次 **6.3478 ms** × 64 层 = **406.259 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×10240×5120 (fp8)  → 单次 **3.1727 ms** × 64 层 = **203.053 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×8192 (fp8)  → 单次 **2.5382 ms** × 64 层 = **162.442 ms** |
| Logits + Other | 2.136 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **1.9297 ms** × 1 层 = **1.930 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 163,840,000B  → 单次 **0.2062 ms** × 1 层 = **0.206 ms** |
| * Elementwise / Norm | 299.649 | 11.5% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 2,457,600,000B  → 单次 **3.0506 ms** × 64 层 = **195.240 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 655,360,000B  → 单次 **0.8157 ms** × 64 层 = **52.205 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 655,360,000B  → 单次 **0.8157 ms** × 64 层 = **52.205 ms** |
| * GEMM | 1522.894 | 58.7% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×51200×5120 (fp8)  → 单次 **15.8635 ms** × 64 层 = **1015.263 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×25600 (fp8)  → 单次 **7.9317 ms** × 64 层 = **507.631 ms** |
| **总计** | **2596.433** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2596.43 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `b300_sxm` (EMPIRICAL), BS=11, TTFT=4745.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 858.806 | 40.5% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **10.2551 ms** × 64 层 = **656.329 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 176000×10240×5120 (nvfp4)  → 单次 **1.7576 ms** × 64 层 = **112.487 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 176000×5120×8192 (nvfp4)  → 单次 **1.4061 ms** × 64 层 = **89.990 ms** |
| Logits + Other | 0.528 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,802,240,000B  → 单次 **0.2846 ms** × 1 层 = **0.285 ms**<br>`context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 11×151936×5120 (float16)  → 单次 **0.2436 ms** × 1 层 = **0.244 ms** |
| * Elementwise / Norm | 415.091 | 19.6% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 27,033,600,000B  → 单次 **4.2270 ms** × 64 层 = **270.528 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 7,208,960,000B  → 单次 **1.1294 ms** × 64 层 = **72.282 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 7,208,960,000B  → 单次 **1.1294 ms** × 64 层 = **72.282 ms** |
| * GEMM | 843.654 | 39.8% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 176000×51200×5120 (nvfp4)  → 单次 **8.7881 ms** × 64 层 = **562.436 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 176000×5120×25600 (nvfp4)  → 单次 **4.3940 ms** × 64 层 = **281.218 ms** |
| **总计** | **2118.080** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2118.08 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `l20` (EMPIRICAL), BS=1, TTFT=5773.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1067.157 | 30.3% | `context_attention` (query_mem_op, memory, empirical ÷0.00039): mem-op 1,024B  → 单次 **8.7771 ms** × 64 层 = **561.735 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×10240×5120 (fp8)  → 单次 **4.3873 ms** × 64 层 = **280.790 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×8192 (fp8)  → 单次 **3.5099 ms** × 64 层 = **224.632 ms** |
| Logits + Other | 2.491 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **2.2514 ms** × 1 层 = **2.251 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 163,840,000B  → 单次 **0.2400 ms** × 1 层 = **0.240 ms** |
| * Elementwise / Norm | 349.495 | 9.9% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 2,457,600,000B  → 单次 **3.5586 ms** × 64 层 = **227.748 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 655,360,000B  → 单次 **0.9511 ms** × 64 层 = **60.873 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 655,360,000B  → 单次 **0.9511 ms** × 64 层 = **60.873 ms** |
| * GEMM | 2105.927 | 59.7% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×51200×5120 (fp8)  → 单次 **21.9367 ms** × 64 层 = **1403.951 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×25600 (fp8)  → 单次 **10.9684 ms** × 64 层 = **701.976 ms** |
| **总计** | **3525.070** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3525.07 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx4090` (EMPIRICAL), BS=1, TTFT=4223.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 771.754 | 29.7% | `context_attention` (query_mem_op, memory, empirical ÷0.00034): mem-op 1,024B  → 单次 **6.3478 ms** × 64 层 = **406.259 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×10240×5120 (fp8)  → 单次 **3.1727 ms** × 64 层 = **203.053 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×8192 (fp8)  → 单次 **2.5382 ms** × 64 层 = **162.442 ms** |
| Logits + Other | 2.136 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **1.9297 ms** × 1 层 = **1.930 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 163,840,000B  → 单次 **0.2062 ms** × 1 层 = **0.206 ms** |
| * Elementwise / Norm | 299.649 | 11.5% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 2,457,600,000B  → 单次 **3.0506 ms** × 64 层 = **195.240 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 655,360,000B  → 单次 **0.8157 ms** × 64 层 = **52.205 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 655,360,000B  → 单次 **0.8157 ms** × 64 层 = **52.205 ms** |
| * GEMM | 1522.894 | 58.7% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×51200×5120 (fp8)  → 单次 **15.8635 ms** × 64 层 = **1015.263 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×25600 (fp8)  → 单次 **7.9317 ms** × 64 层 = **507.631 ms** |
| **总计** | **2596.433** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2596.43 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h200_sxm` (EMPIRICAL), BS=3, TTFT=4120.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 773.704 | 31.1% | `context_attention` (query_mem_op, memory, empirical ÷7.1e-05): mem-op 1,024B  → 单次 **6.3638 ms** × 64 层 = **407.285 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 48000×10240×5120 (fp8)  → 单次 **3.1807 ms** × 64 层 = **203.566 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 48000×5120×8192 (fp8)  → 单次 **2.5446 ms** × 64 层 = **162.853 ms** |
| Logits + Other | 0.536 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×151936×5120 (float16)  → 单次 **0.4054 ms** × 1 层 = **0.405 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 491,520,000B  → 单次 **0.1310 ms** × 1 层 = **0.131 ms** |
| * Elementwise / Norm | 188.992 | 7.6% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 7,372,800,000B  → 单次 **1.9230 ms** × 64 层 = **123.072 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,966,080,000B  → 单次 **0.5150 ms** × 64 层 = **32.960 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,966,080,000B  → 单次 **0.5150 ms** × 64 层 = **32.960 ms** |
| * GEMM | 1526.744 | 61.3% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 48000×51200×5120 (fp8)  → 单次 **15.9036 ms** × 64 层 = **1017.829 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 48000×5120×25600 (fp8)  → 单次 **7.9518 ms** × 64 层 = **508.915 ms** |
| **总计** | **2489.976** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2489.98 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx5090` (EMPIRICAL), BS=1, TTFT=2517.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 464.459 | 37.7% | `context_attention` (query_mem_op, memory, empirical ÷0.00019): mem-op 1,024B  → 单次 **5.0075 ms** × 64 层 = **320.483 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×10240×5120 (nvfp4)  → 单次 **1.2498 ms** × 64 层 = **79.987 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×8192 (nvfp4)  → 单次 **0.9998 ms** × 64 层 = **63.989 ms** |
| Logits + Other | 1.197 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **1.0807 ms** × 1 层 = **1.081 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 163,840,000B  → 单次 **0.1168 ms** × 1 层 = **0.117 ms** |
| * Elementwise / Norm | 168.057 | 13.6% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 2,457,600,000B  → 单次 **1.7097 ms** × 64 层 = **109.419 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 655,360,000B  → 单次 **0.4581 ms** × 64 层 = **29.319 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 655,360,000B  → 单次 **0.4581 ms** × 64 层 = **29.319 ms** |
| * GEMM | 599.900 | 48.6% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×51200×5120 (nvfp4)  → 单次 **6.2490 ms** × 64 层 = **399.934 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×25600 (nvfp4)  → 单次 **3.1245 ms** × 64 层 = **199.967 ms** |
| **总计** | **1233.614** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1233.61 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=3810.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 709.137 | 38.3% | `context_attention` (query_mem_op, memory, empirical ÷0.00025): mem-op 1,024B  → 单次 **7.6423 ms** × 64 层 = **489.108 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×10240×5120 (nvfp4)  → 单次 **1.9100 ms** × 64 层 = **122.238 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×8192 (nvfp4)  → 单次 **1.5280 ms** × 64 层 = **97.791 ms** |
| Logits + Other | 1.603 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **1.4473 ms** × 1 层 = **1.447 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 163,840,000B  → 单次 **0.1554 ms** × 1 层 = **0.155 ms** |
| * Elementwise / Norm | 224.881 | 12.1% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 2,457,600,000B  → 单次 **2.2887 ms** × 64 层 = **146.478 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 655,360,000B  → 单次 **0.6125 ms** × 64 层 = **39.202 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 655,360,000B  → 单次 **0.6125 ms** × 64 层 = **39.202 ms** |
| * GEMM | 916.788 | 49.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×51200×5120 (nvfp4)  → 单次 **9.5499 ms** × 64 层 = **611.192 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×25600 (nvfp4)  → 单次 **4.7749 ms** × 64 层 = **305.596 ms** |
| **总计** | **1852.408** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1852.41 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx_pro_6000` (EMPIRICAL), BS=2, TTFT=4314.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 778.617 | 36.0% | `context_attention` (query_mem_op, memory, empirical ÷0.00021): mem-op 1,024B  → 单次 **8.3910 ms** × 64 层 = **537.025 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×10240×5120 (nvfp4)  → 单次 **2.0972 ms** × 64 层 = **134.218 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×8192 (nvfp4)  → 单次 **1.6777 ms** × 64 层 = **107.374 ms** |
| Logits + Other | 1.478 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×151936×5120 (float16)  → 单次 **1.2183 ms** × 1 层 = **1.218 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 327,680,000B  → 单次 **0.2595 ms** × 1 层 = **0.259 ms** |
| * Elementwise / Norm | 378.116 | 17.5% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 4,915,200,000B  → 单次 **3.8502 ms** × 64 层 = **246.414 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,310,720,000B  → 单次 **1.0289 ms** × 64 层 = **65.851 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,310,720,000B  → 单次 **1.0289 ms** × 64 层 = **65.851 ms** |
| * GEMM | 1006.633 | 46.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×51200×5120 (nvfp4)  → 单次 **10.4858 ms** × 64 层 = **671.089 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×25600 (nvfp4)  → 单次 **5.2429 ms** × 64 层 = **335.544 ms** |
| **总计** | **2164.843** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2164.84 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `vera_rubin` (EMPIRICAL), BS=33, TTFT=3810.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 665.797 | 37.3% | `context_attention` (query_mem_op, memory, empirical ÷1.6e-05): mem-op 1,024B  → 单次 **7.9117 ms** × 64 层 = **506.346 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 528000×10240×5120 (nvfp4)  → 单次 **1.3841 ms** × 64 层 = **88.584 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 528000×5120×8192 (nvfp4)  → 单次 **1.1073 ms** × 64 层 = **70.867 ms** |
| Logits + Other | 0.399 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 5,406,720,000B  → 单次 **0.3102 ms** × 1 层 = **0.310 ms**<br>`context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×151936×5120 (float16)  → 单次 **0.0890 ms** × 1 层 = **0.089 ms** |
| * Elementwise / Norm | 452.774 | 25.4% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 81,100,800,000B  → 单次 **4.6110 ms** × 64 层 = **295.104 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 21,626,880,000B  → 单次 **1.2318 ms** × 64 层 = **78.835 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 21,626,880,000B  → 单次 **1.2318 ms** × 64 层 = **78.835 ms** |
| * GEMM | 664.378 | 37.3% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 528000×51200×5120 (nvfp4)  → 单次 **6.9206 ms** × 64 层 = **442.919 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 528000×5120×25600 (nvfp4)  → 单次 **3.4603 ms** × 64 层 = **221.459 ms** |
| **总计** | **1783.348** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1783.35 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `mi355x` (EMPIRICAL), BS=11, TTFT=4715.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 850.848 | 36.0% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **9.1694 ms** × 64 层 = **586.840 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 176000×10240×5120 (nvfp4)  → 单次 **2.2917 ms** × 64 层 = **146.671 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 176000×5120×8192 (nvfp4)  → 单次 **1.8334 ms** × 64 层 = **117.337 ms** |
| Logits + Other | 0.528 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,802,240,000B  → 单次 **0.2846 ms** × 1 层 = **0.285 ms**<br>`context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 11×151936×5120 (float16)  → 单次 **0.2436 ms** × 1 层 = **0.244 ms** |
| * Elementwise / Norm | 415.091 | 17.5% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 27,033,600,000B  → 单次 **4.2270 ms** × 64 层 = **270.528 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 7,208,960,000B  → 单次 **1.1294 ms** × 64 层 = **72.282 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 7,208,960,000B  → 单次 **1.1294 ms** × 64 层 = **72.282 ms** |
| * GEMM | 1100.036 | 46.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 176000×51200×5120 (nvfp4)  → 单次 **11.4587 ms** × 64 层 = **733.357 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 176000×5120×25600 (nvfp4)  → 单次 **5.7294 ms** × 64 层 = **366.679 ms** |
| **总计** | **2366.504** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2366.50 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `mi308x` (EMPIRICAL), BS=1, TTFT=6440.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1256.379 | 33.1% | `context_attention` (query_mem_op, memory, empirical ÷6.4e-05): mem-op 1,024B  → 单次 **10.3332 ms** × 64 层 = **661.325 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×10240×5120 (fp8)  → 单次 **5.1654 ms** × 64 层 = **330.586 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×8192 (fp8)  → 单次 **4.1323 ms** × 64 层 = **264.468 ms** |
| Logits + Other | 0.409 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **0.3670 ms** × 1 层 = **0.367 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 163,840,000B  → 单次 **0.0416 ms** × 1 层 = **0.042 ms** |
| * Elementwise / Norm | 57.456 | 1.5% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 2,457,600,000B  → 单次 **0.5826 ms** × 64 层 = **37.288 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 655,360,000B  → 单次 **0.1576 ms** × 64 层 = **10.084 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 655,360,000B  → 单次 **0.1576 ms** × 64 层 = **10.084 ms** |
| * GEMM | 2479.392 | 65.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×51200×5120 (fp8)  → 单次 **25.8270 ms** × 64 层 = **1652.928 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×5120×25600 (fp8)  → 单次 **12.9135 ms** × 64 层 = **826.464 ms** |
| **总计** | **3793.635** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3793.64 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h20` (EMPIRICAL), BS=1, TTFT=26722.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5260.038 | 43.1% | `context_attention` (query_mem_op, memory, empirical ÷8.3e-05): mem-op 1,024B  → 单次 **56.6822 ms** × 64 层 = **3627.660 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×10240×5120 (fp8)  → 单次 **14.1699 ms** × 64 层 = **906.877 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×8192 (fp8)  → 单次 **11.3360 ms** × 64 层 = **725.501 ms** |
| Logits + Other | 0.577 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **0.4744 ms** × 1 层 = **0.474 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 327,680,000B  → 单次 **0.1029 ms** × 1 层 = **0.103 ms** |
| * Elementwise / Norm | 147.632 | 1.2% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 4,915,200,000B  → 单次 **1.5015 ms** × 64 层 = **96.098 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,310,720,000B  → 单次 **0.4026 ms** × 64 层 = **25.767 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,310,720,000B  → 单次 **0.4026 ms** × 64 层 = **25.767 ms** |
| * GEMM | 6801.574 | 55.7% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×51200×5120 (fp8)  → 单次 **70.8497 ms** × 64 层 = **4534.383 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×25600 (fp8)  → 单次 **35.4249 ms** × 64 层 = **2267.191 ms** |
| **总计** | **12209.821** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:12209.82 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=4158.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 786.877 | 39.6% | `context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **8.4800 ms** × 64 层 = **542.722 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×10240×5120 (fp8)  → 单次 **2.1194 ms** × 64 层 = **135.642 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×8192 (fp8)  → 单次 **1.6955 ms** × 64 层 = **108.514 ms** |
| Logits + Other | 0.706 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **0.5806 ms** × 1 层 = **0.581 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 327,680,000B  → 单次 **0.1253 ms** × 1 层 = **0.125 ms** |
| * Elementwise / Norm | 180.555 | 9.1% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 4,915,200,000B  → 单次 **1.8370 ms** × 64 层 = **117.570 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,310,720,000B  → 单次 **0.4921 ms** × 64 层 = **31.493 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,310,720,000B  → 单次 **0.4921 ms** × 64 层 = **31.493 ms** |
| * GEMM | 1017.315 | 51.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×51200×5120 (fp8)  → 单次 **10.5970 ms** × 64 层 = **678.210 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×25600 (fp8)  → 单次 **5.2985 ms** × 64 层 = **339.105 ms** |
| **总计** | **1985.453** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1985.45 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `mi355x` (EMPIRICAL), BS=3, TTFT=4173.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 784.179 | 48.7% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **10.0027 ms** × 64 层 = **640.175 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×10240×5120 (nvfp4)  → 单次 **1.2500 ms** × 64 层 = **80.003 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×5120×8192 (nvfp4)  → 单次 **1.0000 ms** × 64 层 = **64.002 ms** |
| Logits + Other | 0.400 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×151936×5120 (float16)  → 单次 **0.2432 ms** × 1 层 = **0.243 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 983,040,000B  → 单次 **0.1566 ms** × 1 层 = **0.157 ms** |
| * Elementwise / Norm | 226.675 | 14.1% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 14,745,600,000B  → 单次 **2.3070 ms** × 64 层 = **147.648 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,932,160,000B  → 单次 **0.6174 ms** × 64 层 = **39.514 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,932,160,000B  → 单次 **0.6174 ms** × 64 层 = **39.514 ms** |
| * GEMM | 600.020 | 37.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×51200×5120 (nvfp4)  → 单次 **6.2502 ms** × 64 层 = **400.013 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×5120×25600 (nvfp4)  → 单次 **3.1251 ms** × 64 层 = **200.007 ms** |
| **总计** | **1611.274** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1611.27 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `gb200` (EMPIRICAL), BS=3, TTFT=4199.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 789.354 | 48.7% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **10.0687 ms** × 64 层 = **644.399 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×10240×5120 (nvfp4)  → 单次 **1.2583 ms** × 64 层 = **80.531 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×5120×8192 (nvfp4)  → 单次 **1.0066 ms** × 64 层 = **64.425 ms** |
| Logits + Other | 0.400 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×151936×5120 (float16)  → 单次 **0.2432 ms** × 1 层 = **0.243 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 983,040,000B  → 单次 **0.1566 ms** × 1 层 = **0.157 ms** |
| * Elementwise / Norm | 226.675 | 14.0% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 14,745,600,000B  → 单次 **2.3070 ms** × 64 层 = **147.648 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,932,160,000B  → 单次 **0.6174 ms** × 64 层 = **39.514 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,932,160,000B  → 单次 **0.6174 ms** × 64 层 = **39.514 ms** |
| * GEMM | 603.980 | 37.3% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×51200×5120 (nvfp4)  → 单次 **6.2915 ms** × 64 层 = **402.653 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×5120×25600 (nvfp4)  → 单次 **3.1457 ms** × 64 层 = **201.327 ms** |
| **总计** | **1620.409** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1620.41 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `gb300` (EMPIRICAL), BS=3, TTFT=3950.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 741.036 | 54.1% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **10.0687 ms** × 64 层 = **644.399 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×10240×5120 (nvfp4)  → 单次 **0.8389 ms** × 64 层 = **53.687 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×5120×8192 (nvfp4)  → 单次 **0.6711 ms** × 64 层 = **42.950 ms** |
| Logits + Other | 0.400 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×151936×5120 (float16)  → 单次 **0.2432 ms** × 1 层 = **0.243 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 983,040,000B  → 单次 **0.1566 ms** × 1 层 = **0.157 ms** |
| * Elementwise / Norm | 226.675 | 16.5% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 14,745,600,000B  → 单次 **2.3070 ms** × 64 层 = **147.648 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,932,160,000B  → 单次 **0.6174 ms** × 64 层 = **39.514 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,932,160,000B  → 单次 **0.6174 ms** × 64 层 = **39.514 ms** |
| * GEMM | 402.653 | 29.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×51200×5120 (nvfp4)  → 单次 **4.1943 ms** × 64 层 = **268.435 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×5120×25600 (nvfp4)  → 单次 **2.0972 ms** × 64 层 = **134.218 ms** |
| **总计** | **1370.764** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1370.76 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h200_sxm` (EMPIRICAL), BS=1, TTFT=4105.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 787.275 | 40.8% | `context_attention` (query_mem_op, memory, empirical ÷7.1e-05): mem-op 1,024B  → 单次 **8.4843 ms** × 64 层 = **542.996 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×10240×5120 (fp8)  → 单次 **2.1205 ms** × 64 层 = **135.711 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×8192 (fp8)  → 单次 **1.6964 ms** × 64 层 = **108.568 ms** |
| Logits + Other | 0.494 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **0.4052 ms** × 1 层 = **0.405 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 327,680,000B  → 单次 **0.0883 ms** × 1 层 = **0.088 ms** |
| * Elementwise / Norm | 126.187 | 6.5% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 4,915,200,000B  → 单次 **1.2830 ms** × 64 层 = **82.112 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,310,720,000B  → 单次 **0.3443 ms** × 64 层 = **22.037 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,310,720,000B  → 单次 **0.3443 ms** × 64 层 = **22.037 ms** |
| * GEMM | 1017.829 | 52.7% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×51200×5120 (fp8)  → 单次 **10.6024 ms** × 64 层 = **678.553 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×25600 (fp8)  → 单次 **5.3012 ms** × 64 层 = **339.276 ms** |
| **总计** | **1931.784** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1931.78 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `b200_sxm` (EMPIRICAL), BS=3, TTFT=4640.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 877.043 | 49.4% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **11.1872 ms** × 64 层 = **715.982 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×10240×5120 (nvfp4)  → 单次 **1.3981 ms** × 64 层 = **89.478 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×5120×8192 (nvfp4)  → 单次 **1.1185 ms** × 64 层 = **71.583 ms** |
| Logits + Other | 0.400 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×151936×5120 (float16)  → 单次 **0.2432 ms** × 1 层 = **0.243 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 983,040,000B  → 单次 **0.1566 ms** × 1 层 = **0.157 ms** |
| * Elementwise / Norm | 226.675 | 12.8% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 14,745,600,000B  → 单次 **2.3070 ms** × 64 层 = **147.648 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,932,160,000B  → 单次 **0.6174 ms** × 64 层 = **39.514 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,932,160,000B  → 单次 **0.6174 ms** × 64 层 = **39.514 ms** |
| * GEMM | 671.089 | 37.8% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×51200×5120 (nvfp4)  → 单次 **6.9905 ms** × 64 层 = **447.392 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×5120×25600 (nvfp4)  → 单次 **3.4953 ms** × 64 层 = **223.696 ms** |
| **总计** | **1775.207** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1775.21 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=6999.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1315.488 | 48.7% | `context_attention` (query_mem_op, memory, empirical ÷0.00021): mem-op 1,024B  → 单次 **16.7796 ms** × 64 层 = **1073.896 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×10240×5120 (nvfp4)  → 单次 **2.0972 ms** × 64 层 = **134.218 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×8192 (nvfp4)  → 单次 **1.6777 ms** × 64 层 = **107.374 ms** |
| Logits + Other | 1.477 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **1.2180 ms** × 1 层 = **1.218 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 327,680,000B  → 单次 **0.2595 ms** × 1 层 = **0.259 ms** |
| * Elementwise / Norm | 378.116 | 14.0% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 4,915,200,000B  → 单次 **3.8502 ms** × 64 层 = **246.414 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,310,720,000B  → 单次 **1.0289 ms** × 64 层 = **65.851 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,310,720,000B  → 单次 **1.0289 ms** × 64 层 = **65.851 ms** |
| * GEMM | 1006.633 | 37.3% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×51200×5120 (nvfp4)  → 单次 **10.4858 ms** × 64 层 = **671.089 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×25600 (nvfp4)  → 单次 **5.2429 ms** × 64 层 = **335.544 ms** |
| **总计** | **2701.714** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2701.71 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `b300_sxm` (EMPIRICAL), BS=3, TTFT=4379.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 826.424 | 54.6% | `context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **11.1872 ms** × 64 层 = **715.982 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×10240×5120 (nvfp4)  → 单次 **0.9587 ms** × 64 层 = **61.357 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×5120×8192 (nvfp4)  → 单次 **0.7670 ms** × 64 层 = **49.085 ms** |
| Logits + Other | 0.400 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×151936×5120 (float16)  → 单次 **0.2432 ms** × 1 层 = **0.243 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 983,040,000B  → 单次 **0.1566 ms** × 1 层 = **0.157 ms** |
| * Elementwise / Norm | 226.675 | 15.0% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 14,745,600,000B  → 单次 **2.3070 ms** × 64 层 = **147.648 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,932,160,000B  → 单次 **0.6174 ms** × 64 层 = **39.514 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,932,160,000B  → 单次 **0.6174 ms** × 64 层 = **39.514 ms** |
| * GEMM | 460.175 | 30.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×51200×5120 (nvfp4)  → 单次 **4.7935 ms** × 64 层 = **306.783 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×5120×25600 (nvfp4)  → 单次 **2.3967 ms** × 64 层 = **153.392 ms** |
| **总计** | **1513.674** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1513.67 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=4160.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 787.275 | 39.6% | `context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **8.4843 ms** × 64 层 = **542.996 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×10240×5120 (fp8)  → 单次 **2.1205 ms** × 64 层 = **135.711 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×8192 (fp8)  → 单次 **1.6964 ms** × 64 层 = **108.568 ms** |
| Logits + Other | 0.706 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **0.5806 ms** × 1 层 = **0.581 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 327,680,000B  → 单次 **0.1253 ms** × 1 层 = **0.125 ms** |
| * Elementwise / Norm | 180.555 | 9.1% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 4,915,200,000B  → 单次 **1.8370 ms** × 64 层 = **117.570 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,310,720,000B  → 单次 **0.4921 ms** × 64 层 = **31.493 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,310,720,000B  → 单次 **0.4921 ms** × 64 层 = **31.493 ms** |
| * GEMM | 1017.829 | 51.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×51200×5120 (fp8)  → 单次 **10.6024 ms** × 64 层 = **678.553 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×25600 (fp8)  → 单次 **5.3012 ms** × 64 层 = **339.276 ms** |
| **总计** | **1986.365** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1986.37 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=12502.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2355.564 | 39.2% | `context_attention` (query_mem_op, memory, empirical ÷0.00034): mem-op 1,024B  → 单次 **25.3840 ms** × 64 层 = **1624.575 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×10240×5120 (fp8)  → 单次 **6.3454 ms** × 64 层 = **406.105 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×8192 (fp8)  → 单次 **5.0763 ms** × 64 层 = **324.884 ms** |
| Logits + Other | 2.339 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **1.9297 ms** × 1 层 = **1.930 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 327,680,000B  → 单次 **0.4093 ms** × 1 层 = **0.409 ms** |
| * Elementwise / Norm | 598.722 | 10.0% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 4,915,200,000B  → 单次 **6.0982 ms** × 64 层 = **390.287 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,310,720,000B  → 单次 **1.6284 ms** × 64 层 = **104.217 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,310,720,000B  → 单次 **1.6284 ms** × 64 层 = **104.217 ms** |
| * GEMM | 3045.788 | 50.7% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×51200×5120 (fp8)  → 单次 **31.7270 ms** × 64 层 = **2030.525 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×25600 (fp8)  → 单次 **15.8635 ms** × 64 层 = **1015.263 ms** |
| **总计** | **6002.413** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:6002.41 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx4090` (EMPIRICAL), BS=1, TTFT=12502.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2355.564 | 39.2% | `context_attention` (query_mem_op, memory, empirical ÷0.00034): mem-op 1,024B  → 单次 **25.3840 ms** × 64 层 = **1624.575 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×10240×5120 (fp8)  → 单次 **6.3454 ms** × 64 层 = **406.105 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×8192 (fp8)  → 单次 **5.0763 ms** × 64 层 = **324.884 ms** |
| Logits + Other | 2.339 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **1.9297 ms** × 1 层 = **1.930 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 327,680,000B  → 单次 **0.4093 ms** × 1 层 = **0.409 ms** |
| * Elementwise / Norm | 598.722 | 10.0% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 4,915,200,000B  → 单次 **6.0982 ms** × 64 层 = **390.287 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,310,720,000B  → 单次 **1.6284 ms** × 64 层 = **104.217 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,310,720,000B  → 单次 **1.6284 ms** × 64 层 = **104.217 ms** |
| * GEMM | 3045.788 | 50.7% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×51200×5120 (fp8)  → 单次 **31.7270 ms** × 64 层 = **2030.525 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×25600 (fp8)  → 单次 **15.8635 ms** × 64 层 = **1015.263 ms** |
| **总计** | **6002.413** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:6002.41 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `mi308x` (EMPIRICAL), BS=1, TTFT=19489.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3834.946 | 43.0% | `context_attention` (query_mem_op, memory, empirical ÷6.4e-05): mem-op 1,024B  → 单次 **41.3256 ms** × 64 层 = **2644.838 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×10240×5120 (fp8)  → 单次 **10.3308 ms** × 64 层 = **661.171 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×8192 (fp8)  → 单次 **8.2646 ms** × 64 层 = **528.937 ms** |
| Logits + Other | 0.447 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **0.3670 ms** × 1 层 = **0.367 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 327,680,000B  → 单次 **0.0803 ms** × 1 层 = **0.080 ms** |
| * Elementwise / Norm | 114.337 | 1.3% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 4,915,200,000B  → 单次 **1.1622 ms** × 64 层 = **74.384 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,310,720,000B  → 单次 **0.3121 ms** × 64 层 = **19.976 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,310,720,000B  → 单次 **0.3121 ms** × 64 层 = **19.976 ms** |
| * GEMM | 4958.783 | 55.7% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×51200×5120 (fp8)  → 单次 **51.6540 ms** × 64 层 = **3305.855 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×25600 (fp8)  → 单次 **25.8270 ms** × 64 层 = **1652.928 ms** |
| **总计** | **8908.513** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:8908.51 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `vera_rubin` (EMPIRICAL), BS=13, TTFT=4997.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 923.418 | 51.2% | `context_attention` (query_mem_op, memory, empirical ÷1.6e-05): mem-op 1,024B  → 单次 **12.4655 ms** × 64 层 = **797.790 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 416000×10240×5120 (nvfp4)  → 单次 **1.0905 ms** × 64 层 = **69.793 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 416000×5120×8192 (nvfp4)  → 单次 **0.8724 ms** × 64 层 = **55.835 ms** |
| Logits + Other | 0.334 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 4,259,840,000B  → 单次 **0.2450 ms** × 1 层 = **0.245 ms**<br>`context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×151936×5120 (float16)  → 单次 **0.0886 ms** × 1 层 = **0.089 ms** |
| * Elementwise / Norm | 356.854 | 19.8% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 63,897,600,000B  → 单次 **3.6335 ms** × 64 层 = **232.547 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 17,039,360,000B  → 单次 **0.9711 ms** × 64 层 = **62.153 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 17,039,360,000B  → 单次 **0.9711 ms** × 64 层 = **62.153 ms** |
| * GEMM | 523.449 | 29.0% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 416000×51200×5120 (nvfp4)  → 单次 **5.4526 ms** × 64 层 = **348.966 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 416000×5120×25600 (nvfp4)  → 单次 **2.7263 ms** × 64 层 = **174.483 ms** |
| **总计** | **1804.055** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1804.05 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=12506.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2396.026 | 51.2% | `context_attention` (query_mem_op, memory, empirical ÷0.00025): mem-op 1,024B  → 单次 **30.5620 ms** × 64 层 = **1955.968 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×10240×5120 (nvfp4)  → 单次 **3.8199 ms** × 64 层 = **244.477 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×8192 (nvfp4)  → 单次 **3.0560 ms** × 64 层 = **195.581 ms** |
| Logits + Other | 1.755 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **1.4473 ms** × 1 层 = **1.447 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 327,680,000B  → 单次 **0.3078 ms** × 1 层 = **0.308 ms** |
| * Elementwise / Norm | 449.186 | 9.6% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 4,915,200,000B  → 单次 **4.5744 ms** × 64 层 = **292.763 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,310,720,000B  → 单次 **1.2220 ms** × 64 层 = **78.211 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,310,720,000B  → 单次 **1.2220 ms** × 64 层 = **78.211 ms** |
| * GEMM | 1833.576 | 39.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×51200×5120 (nvfp4)  → 单次 **19.0997 ms** × 64 层 = **1222.384 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×25600 (nvfp4)  → 单次 **9.5499 ms** × 64 层 = **611.192 ms** |
| **总计** | **4680.542** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:4680.54 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx5090` (EMPIRICAL), BS=1, TTFT=8233.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1569.421 | 50.5% | `context_attention` (query_mem_op, memory, empirical ÷0.00019): mem-op 1,024B  → 单次 **20.0229 ms** × 64 层 = **1281.469 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×10240×5120 (nvfp4)  → 单次 **2.4996 ms** × 64 层 = **159.973 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×8192 (nvfp4)  → 单次 **1.9997 ms** × 64 层 = **127.979 ms** |
| Logits + Other | 1.311 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **1.0807 ms** × 1 层 = **1.081 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 327,680,000B  → 单次 **0.2306 ms** × 1 层 = **0.231 ms** |
| * Elementwise / Norm | 335.538 | 10.8% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 4,915,200,000B  → 单次 **3.4163 ms** × 64 层 = **218.645 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,310,720,000B  → 单次 **0.9132 ms** × 64 层 = **58.446 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,310,720,000B  → 单次 **0.9132 ms** × 64 层 = **58.446 ms** |
| * GEMM | 1199.801 | 38.6% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×51200×5120 (nvfp4)  → 单次 **12.4979 ms** × 64 层 = **799.867 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×25600 (nvfp4)  → 单次 **6.2490 ms** × 64 层 = **399.934 ms** |
| **总计** | **3106.071** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3106.07 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `l20` (EMPIRICAL), BS=1, TTFT=17158.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3257.321 | 39.9% | `context_attention` (query_mem_op, memory, empirical ÷0.00039): mem-op 1,024B  → 单次 **35.1012 ms** × 64 层 = **2246.476 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×10240×5120 (fp8)  → 单次 **8.7747 ms** × 64 层 = **561.580 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×8192 (fp8)  → 单次 **7.0198 ms** × 64 层 = **449.264 ms** |
| Logits + Other | 2.728 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **2.2514 ms** × 1 层 = **2.251 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 327,680,000B  → 单次 **0.4771 ms** × 1 层 = **0.477 ms** |
| * Elementwise / Norm | 698.413 | 8.5% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 4,915,200,000B  → 单次 **7.1141 ms** × 64 层 = **455.303 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,310,720,000B  → 单次 **1.8993 ms** × 64 层 = **121.555 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,310,720,000B  → 单次 **1.8993 ms** × 64 层 = **121.555 ms** |
| * GEMM | 4211.853 | 51.6% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×51200×5120 (fp8)  → 单次 **43.8735 ms** × 64 层 = **2807.902 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×25600 (fp8)  → 单次 **21.9367 ms** × 64 层 = **1403.951 ms** |
| **总计** | **8170.316** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:8170.32 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=8652.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1644.321 | 50.1% | `context_attention` (query_mem_op, memory, empirical ÷0.00021): mem-op 1,024B  → 单次 **20.9739 ms** × 64 层 = **1342.331 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×10240×5120 (nvfp4)  → 单次 **2.6214 ms** × 64 层 = **167.772 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×8192 (nvfp4)  → 单次 **2.0972 ms** × 64 层 = **134.218 ms** |
| Logits + Other | 1.475 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **1.2157 ms** × 1 层 = **1.216 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 327,680,000B  → 单次 **0.2590 ms** × 1 层 = **0.259 ms** |
| * Elementwise / Norm | 377.408 | 11.5% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 4,915,200,000B  → 单次 **3.8430 ms** × 64 层 = **245.952 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,310,720,000B  → 单次 **1.0270 ms** × 64 层 = **65.728 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,310,720,000B  → 单次 **1.0270 ms** × 64 层 = **65.728 ms** |
| * GEMM | 1258.291 | 38.3% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×51200×5120 (nvfp4)  → 单次 **13.1072 ms** × 64 层 = **838.861 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×25600 (nvfp4)  → 单次 **6.5536 ms** × 64 层 = **419.430 ms** |
| **总计** | **3281.495** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3281.50 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=26722.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5260.038 | 43.1% | `context_attention` (query_mem_op, memory, empirical ÷8.3e-05): mem-op 1,024B  → 单次 **56.6822 ms** × 64 层 = **3627.660 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×10240×5120 (fp8)  → 单次 **14.1699 ms** × 64 层 = **906.877 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×8192 (fp8)  → 单次 **11.3360 ms** × 64 层 = **725.501 ms** |
| Logits + Other | 0.577 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **0.4744 ms** × 1 层 = **0.474 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 327,680,000B  → 单次 **0.1029 ms** × 1 层 = **0.103 ms** |
| * Elementwise / Norm | 147.632 | 1.2% | `context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 4,915,200,000B  → 单次 **1.5015 ms** × 64 层 = **96.098 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,310,720,000B  → 单次 **0.4026 ms** × 64 层 = **25.767 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,310,720,000B  → 单次 **0.4026 ms** × 64 层 = **25.767 ms** |
| * GEMM | 6801.574 | 55.7% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×51200×5120 (fp8)  → 单次 **70.8497 ms** × 64 层 = **4534.383 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×5120×25600 (fp8)  → 单次 **35.4249 ms** × 64 层 = **2267.191 ms** |
| **总计** | **12209.821** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:12209.82 ms(100.0%)  — 通信/计算 = 0.00×

## 通信 vs 计算汇总


**`rtx_pro_6000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 4443.32 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2435.38 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1946.04 | 100.0% | 0.00× |

**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 4375.95 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 3976.95 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 9041.77 | 100.0% | 0.00× |

**`h100_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 3229.31 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 3292.02 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1479.94 | 100.0% | 0.00× |

**`h20_96gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 4375.95 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 3976.95 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 9041.77 | 100.0% | 0.00× |

**`rtx4090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 224.12 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 1995.34 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 4476.46 | 100.0% | 0.00× |

**`vera_rubin` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 256.81 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 1324.85 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1579.22 | 100.0% | 0.00× |

**`l20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 3617.59 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2707.15 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 6086.40 | 100.0% | 0.00× |

**`mi308x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 4470.98 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2902.09 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 6597.29 | 100.0% | 0.00× |

**`rtx4090_48gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 2672.43 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 1995.34 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 4476.46 | 100.0% | 0.00× |

**`mi355x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 1067.16 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2743.51 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1933.92 | 100.0% | 0.00× |

**`ascend_950pr` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 4401.61 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 1953.52 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 2356.17 | 100.0% | 0.00× |

**`h800_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 3227.88 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 3290.54 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1479.26 | 100.0% | 0.00× |

**`rtx5090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 754.07 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 922.24 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 2228.01 | 100.0% | 0.00× |

**`rtx_pro_5000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 4363.22 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 1383.55 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 3352.68 | 100.0% | 0.00× |

**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 885.98 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2414.89 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1778.52 | 100.0% | 0.00× |

**`gb200` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 1072.61 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2758.23 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1944.69 | 100.0% | 0.00× |

**`gb300` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 806.32 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2450.27 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1611.83 | 100.0% | 0.00× |

**`b200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 1164.95 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2653.87 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 2127.23 | 100.0% | 0.00× |

**`h200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 4522.73 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 3183.06 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1436.27 | 100.0% | 0.00× |

**`h20_96gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 4405.12 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 5198.64 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 12209.82 | 100.0% | 0.00× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 1471.83 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2361.50 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1775.21 | 100.0% | 0.00× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 4405.12 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 5198.64 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 12209.82 | 100.0% | 0.00× |

**`h100_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 4060.70 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2571.76 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1986.37 | 100.0% | 0.00× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 1354.92 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2379.38 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1620.41 | 100.0% | 0.00× |

**`ascend_950pr` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 4170.80 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 1306.18 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 3281.50 | 100.0% | 0.00× |

**`rtx_pro_5000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 4091.57 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 1852.41 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 4680.54 | 100.0% | 0.00× |

**`rtx5090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 953.33 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 1233.61 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 3106.07 | 100.0% | 0.00× |

**`l20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 4549.04 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 3525.07 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 8170.32 | 100.0% | 0.00× |

**`h200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 4532.91 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2489.98 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1931.78 | 100.0% | 0.00× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 1123.12 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2118.08 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1513.67 | 100.0% | 0.00× |

**`rtx4090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 282.47 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2596.43 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 6002.41 | 100.0% | 0.00× |

**`gb300` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 1022.06 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2096.31 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1370.76 | 100.0% | 0.00× |

**`mi355x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 1348.02 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2366.50 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1611.27 | 100.0% | 0.00× |

**`vera_rubin` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 325.58 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 1783.35 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1804.05 | 100.0% | 0.00× |

**`h800_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 4058.90 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2570.60 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1985.45 | 100.0% | 0.00× |

**`rtx_pro_6000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 4234.79 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2164.84 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 2701.71 | 100.0% | 0.00× |

**`mi308x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 4420.37 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 3793.64 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 8908.51 | 100.0% | 0.00× |

**`rtx4090_48gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 3360.31 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2596.43 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 6002.41 | 100.0% | 0.00× |

# 系统对比总览

## 硬件规格对比

| 指标 | rtx_pro_6000 | h20 | h100_sxm | h20_96gb | rtx4090 | vera_rubin | l20 | mi308x | rtx4090_48gb | mi355x | ascend_950pr | h800_sxm | rtx5090 | rtx_pro_5000 | b300_sxm | gb200 | gb300 | b200_sxm | h200_sxm | 对比(vs rtx_pro_6000) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 96 GiB | 141 GiB | 80 GiB | 96 GiB | 24 GiB | 288 GiB | 48 GiB | 192 GiB | 48 GiB | 288 GiB | 128 GiB | 80 GiB | 32 GiB | 72 GiB | 288 GiB | 185 GiB | 278 GiB | 180 GiB | 141 GiB | h20=1.47×, h100_sxm=0.83×, h20_96gb=1.00×, rtx4090=0.25×, vera_rubin=3.00×, l20=0.50×, mi308x=2.00×, rtx4090_48gb=0.50×, mi355x=3.00×, ascend_950pr=1.33×, h800_sxm=0.83×, rtx5090=0.33×, rtx_pro_5000=0.75×, b300_sxm=3.00×, gb200=1.93×, gb300=2.89×, b200_sxm=1.88×, h200_sxm=1.47× |
| HBM 带宽 | 1.6 TB/s | 4.1 TB/s | 3.4 TB/s | 4.1 TB/s | 1.0 TB/s | 22.0 TB/s | 0.9 TB/s | 5.3 TB/s | 1.0 TB/s | 8.0 TB/s | 1.6 TB/s | 3.4 TB/s | 1.8 TB/s | 1.3 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 4.8 TB/s | h20=2.57×, h100_sxm=2.10×, h20_96gb=2.57×, rtx4090=0.63×, vera_rubin=13.78×, l20=0.54×, mi308x=3.32×, rtx4090_48gb=0.63×, mi355x=5.01×, ascend_950pr=1.00×, h800_sxm=2.10×, rtx5090=1.13×, rtx_pro_5000=0.84×, b300_sxm=5.01×, gb200=5.01×, gb300=5.01×, b200_sxm=5.01×, h200_sxm=3.01× |
| BF16/FP16 TFLOPS | 468 TFLOPS | 148 TFLOPS | 989 TFLOPS | 148 TFLOPS | 330 TFLOPS | 8750 TFLOPS | 239 TFLOPS | 203 TFLOPS | 330 TFLOPS | 2517 TFLOPS | 425 TFLOPS | 989 TFLOPS | 419 TFLOPS | 274 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 989 TFLOPS | h20=0.32×, h100_sxm=2.11×, h20_96gb=0.32×, rtx4090=0.71×, vera_rubin=18.70×, l20=0.51×, mi308x=0.43×, rtx4090_48gb=0.71×, mi355x=5.38×, ascend_950pr=0.91×, h800_sxm=2.11×, rtx5090=0.90×, rtx_pro_5000=0.59×, b300_sxm=4.81×, gb200=5.34×, gb300=5.34×, b200_sxm=4.81×, h200_sxm=2.11× |
| FP8 TFLOPS | 1000 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 296 TFLOPS | 661 TFLOPS | 17500 TFLOPS | 478 TFLOPS | 406 TFLOPS | 661 TFLOPS | 5033 TFLOPS | 800 TFLOPS | 1979 TFLOPS | 838 TFLOPS | 549 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | h20=0.30×, h100_sxm=1.98×, h20_96gb=0.30×, rtx4090=0.66×, vera_rubin=17.50×, l20=0.48×, mi308x=0.41×, rtx4090_48gb=0.66×, mi355x=5.03×, ascend_950pr=0.80×, h800_sxm=1.98×, rtx5090=0.84×, rtx_pro_5000=0.55×, b300_sxm=4.50×, gb200=5.00×, gb300=5.00×, b200_sxm=4.50×, h200_sxm=1.98× |
| FP4 TFLOPS | 2000 TFLOPS | — | — | — | — | 50000 TFLOPS | — | — | — | 10066 TFLOPS | 1600 TFLOPS | — | 1678 TFLOPS | 1098 TFLOPS | 13125 TFLOPS | 10000 TFLOPS | 15000 TFLOPS | 9000 TFLOPS | — | h20=—, h100_sxm=—, h20_96gb=—, rtx4090=—, vera_rubin=25.00×, l20=—, mi308x=—, rtx4090_48gb=—, mi355x=5.03×, ascend_950pr=0.80×, h800_sxm=—, rtx5090=0.84×, rtx_pro_5000=0.55×, b300_sxm=6.56×, gb200=5.00×, gb300=7.50×, b200_sxm=4.50×, h200_sxm=— |
| TDP | 600 W | 400 W | 700 W | 500 W | 450 W | 1600 W | 275 W | 650 W | 450 W | 750 W | 600 W | 700 W | 575 W | 250 W | 1400 W | 1200 W | 1400 W | 1000 W | 700 W | h20=0.67×, h100_sxm=1.17×, h20_96gb=0.83×, rtx4090=0.75×, vera_rubin=2.67×, l20=0.46×, mi308x=1.08×, rtx4090_48gb=0.75×, mi355x=1.25×, ascend_950pr=1.00×, h800_sxm=1.17×, rtx5090=0.96×, rtx_pro_5000=0.42×, b300_sxm=2.33×, gb200=2.00×, gb300=2.33×, b200_sxm=1.67×, h200_sxm=1.17× |
| SM 架构版本 | 100 | 90 | 90 | 90 | 89 | 110 | 89 | 0 | 89 | 0 | 0 | 90 | 100 | 100 | 103 | 100 | 103 | 100 | 90 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 48 GB/s | 450 GB/s | 450 GB/s | 450 GB/s | 28 GB/s | 1800 GB/s | 25 GB/s | 448 GB/s | 28 GB/s | 538 GB/s | 150 GB/s | 200 GB/s | 48 GB/s | 48 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | h20=9.38×, h100_sxm=9.38×, h20_96gb=9.38×, rtx4090=0.58×, vera_rubin=37.50×, l20=0.52×, mi308x=9.33×, rtx4090_48gb=0.58×, mi355x=11.20×, ascend_950pr=3.12×, h800_sxm=4.17×, rtx5090=1.00×, rtx_pro_5000=1.00×, b300_sxm=18.75×, gb200=18.75×, gb300=18.75×, b200_sxm=18.75×, h200_sxm=9.38× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 900 GB/s | 100 GB/s | 50 GB/s | h20=1.00×, h100_sxm=1.00×, h20_96gb=1.00×, rtx4090=1.00×, vera_rubin=36.00×, l20=1.00×, mi308x=1.00×, rtx4090_48gb=1.00×, mi355x=1.00×, ascend_950pr=1.00×, h800_sxm=1.00×, rtx5090=1.00×, rtx_pro_5000=1.00×, b300_sxm=2.00×, gb200=18.00×, gb300=18.00×, b200_sxm=2.00×, h200_sxm=1.00× |
| 互联拓扑 | pcie | nvswitch | nvswitch | nvswitch | pcie | nvswitch | pcie | fullmesh | pcie | fullmesh | fullmesh | nvswitch | pcie | pcie | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | h20=1.00×, h100_sxm=1.00×, h20_96gb=1.00×, rtx4090=0.50×, vera_rubin=2.00×, l20=0.50×, mi308x=1.00×, rtx4090_48gb=0.50×, mi355x=1.00×, ascend_950pr=1.00×, h800_sxm=1.00×, rtx5090=1.00×, rtx_pro_5000=1.00×, b300_sxm=2.00×, gb200=1.00×, gb300=1.00×, b200_sxm=2.00×, h200_sxm=1.00× |

## 端到端对比

| 指标 | rtx_pro_6000 | h20 | h100_sxm | h20_96gb | rtx4090 | vera_rubin | l20 | mi308x | rtx4090_48gb | mi355x | ascend_950pr | h800_sxm | rtx5090 | rtx_pro_5000 | b300_sxm | gb200 | gb300 | b200_sxm | h200_sxm | 对比(vs rtx_pro_6000) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **53** | **10** | **44** | **10** | **1** | **64** | **12** | **14** | **12** | **64** | **44** | **44** | **8** | **31** | **64** | **64** | **64** | **64** | **64** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 53 | 10 | 44 | 10 | 1 | 64 | 12 | 14 | 12 | 64 | 44 | 44 | 8 | 31 | 64 | 64 | 64 | 64 | 64 | — |
| TTFT | 4976.840 ms | 4716.035 ms | 3453.235 ms | 4716.035 ms | 239.354 ms | 293.621 ms | 3870.309 ms | 4818.100 ms | 2855.187 ms | 1195.166 ms | 4955.258 ms | 3451.691 ms | 850.170 ms | 4931.631 ms | 1029.149 ms | 1201.459 ms | 935.172 ms | 1308.118 ms | 4848.435 ms | h20=0.95×, h100_sxm=0.69×, h20_96gb=0.95×, rtx4090=0.05×, vera_rubin=0.06×, l20=0.78×, mi308x=0.97×, rtx4090_48gb=0.57×, mi355x=0.24×, ascend_950pr=1.00×, h800_sxm=0.69×, rtx5090=0.17×, rtx_pro_5000=0.99×, b300_sxm=0.21×, gb200=0.24×, gb300=0.19×, b200_sxm=0.26×, h200_sxm=0.97×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20=—, h100_sxm=—, h20_96gb=—, rtx4090=—, vera_rubin=—, l20=—, mi308x=—, rtx4090_48gb=—, mi355x=—, ascend_950pr=—, h800_sxm=—, rtx5090=—, rtx_pro_5000=—, b300_sxm=—, gb200=—, gb300=—, b200_sxm=—, h200_sxm=—  (越低越好) |
| tokens/s/gpu | 10.649 | 2.120 | 12.742 | 2.120 | 4.178 | 217.968 | 3.101 | 2.906 | 4.203 | 53.549 | 8.879 | 12.747 | 9.410 | 6.286 | 62.187 | 53.269 | 68.437 | 48.925 | 13.200 | h20=0.20×, h100_sxm=1.20×, h20_96gb=0.20×, rtx4090=0.39×, vera_rubin=20.47×, l20=0.29×, mi308x=0.27×, rtx4090_48gb=0.39×, mi355x=5.03×, ascend_950pr=0.83×, h800_sxm=1.20×, rtx5090=0.88×, rtx_pro_5000=0.59×, b300_sxm=5.84×, gb200=5.00×, gb300=6.43×, b200_sxm=4.59×, h200_sxm=1.24×  (越高越好) |
| Σ sol_math(SDK 口径) | 3441.351 ms | 4302.101 ms | 2832.688 ms | 4302.101 ms | 192.651 ms | 168.988 ms | 3196.875 ms | 4391.110 ms | 2311.810 ms | 825.667 ms | 3571.191 ms | 2831.256 ms | 619.156 ms | 3666.410 ms | 644.494 ms | 831.116 ms | 564.828 ms | 923.462 ms | 4120.273 ms | h20=1.25×, h100_sxm=0.82×, h20_96gb=1.25×, rtx4090=0.06×, vera_rubin=0.05×, l20=0.93×, mi308x=1.28×, rtx4090_48gb=0.67×, mi355x=0.24×, ascend_950pr=1.04×, h800_sxm=0.82×, rtx5090=0.18×, rtx_pro_5000=1.07×, b300_sxm=0.19×, gb200=0.24×, gb300=0.16×, b200_sxm=0.27×, h200_sxm=1.20×  (越低越好) |
| Σ sol_mem(SDK 口径) | 1320.948 ms | 119.996 ms | 612.937 ms | 119.996 ms | 78.060 ms | 115.610 ms | 675.727 ms | 127.485 ms | 579.195 ms | 317.927 ms | 1096.608 ms | 612.937 ms | 185.916 ms | 923.975 ms | 317.927 ms | 317.927 ms | 317.927 ms | 317.927 ms | 619.122 ms | h20=0.09×, h100_sxm=0.46×, h20_96gb=0.09×, rtx4090=0.06×, vera_rubin=0.09×, l20=0.51×, mi308x=0.10×, rtx4090_48gb=0.44×, mi355x=0.24×, ascend_950pr=0.83×, h800_sxm=0.46×, rtx5090=0.14×, rtx_pro_5000=0.70×, b300_sxm=0.24×, gb200=0.24×, gb300=0.24×, b200_sxm=0.24×, h200_sxm=0.47×  (越低越好) |
| MFU | 77.45 % | 98.31 % | 87.72 % | 98.31 % | 85.96 % | 65.80 % | 88.37 % | 98.21 % | 86.51 % | 77.37 % | 81.13 % | 87.71 % | 82.11 % | 84.03 % | 72.74 % | 77.49 % | 70.05 % | 79.27 % | 91.10 % | h20=1.27×, h100_sxm=1.13×, h20_96gb=1.27×, rtx4090=1.11×, vera_rubin=0.85×, l20=1.14×, mi308x=1.27×, rtx4090_48gb=1.12×, mi355x=1.00×, ascend_950pr=1.05×, h800_sxm=1.13×, rtx5090=1.06×, rtx_pro_5000=1.08×, b300_sxm=0.94×, gb200=1.00×, gb300=0.90×, b200_sxm=1.02×, h200_sxm=1.18×  (越高越好) |
| MBU | 29.73 % | 2.74 % | 18.98 % | 2.74 % | 34.83 % | 45.02 % | 18.68 % | 2.85 % | 21.67 % | 29.79 % | 24.91 % | 18.99 % | 24.66 % | 21.18 % | 35.88 % | 29.64 % | 39.43 % | 27.29 % | 13.69 % | h20=0.09×, h100_sxm=0.64×, h20_96gb=0.09×, rtx4090=1.17×, vera_rubin=1.51×, l20=0.63×, mi308x=0.10×, rtx4090_48gb=0.73×, mi355x=1.00×, ascend_950pr=0.84×, h800_sxm=0.64×, rtx5090=0.83×, rtx_pro_5000=0.71×, b300_sxm=1.21×, gb200=1.00×, gb300=1.33×, b200_sxm=0.92×, h200_sxm=0.46×  (越高越好) |
| 显存合计 / 容量 | 101.4 / 96 GiB (✅) | 50.9 / 141 GiB (✅) | 100.9 / 80 GiB (✅) | 50.9 / 96 GiB (✅) | 37.6 / 24 GiB (❌ OOM) | 117.6 / 288 GiB (✅) | 53.8 / 48 GiB (✅) | 56.8 / 192 GiB (✅) | 53.8 / 48 GiB (✅) | 117.6 / 288 GiB (✅) | 88.2 / 128 GiB (✅) | 100.9 / 80 GiB (✅) | 35.2 / 32 GiB (✅) | 69.0 / 72 GiB (✅) | 117.6 / 288 GiB (✅) | 117.6 / 185 GiB (✅) | 117.6 / 278 GiB (✅) | 117.6 / 180 GiB (✅) | 130.3 / 141 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | rtx_pro_6000 | h20 | h100_sxm | h20_96gb | rtx4090 | vera_rubin | l20 | mi308x | rtx4090_48gb | mi355x | ascend_950pr | h800_sxm | rtx5090 | rtx_pro_5000 | b300_sxm | gb200 | gb300 | b200_sxm | h200_sxm |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | max_bs=53  TPOT=4976.84ms  tok/s/gpu=42596.0 | max_bs=10  TPOT=4716.03ms  tok/s/gpu=8480.0 | max_bs=44  TPOT=3453.24ms  tok/s/gpu=50968.0 | max_bs=10  TPOT=4716.03ms  tok/s/gpu=8480.0 | — | max_bs=64  TPOT=293.62ms  tok/s/gpu=871872.0 | — | max_bs=12  TPOT=3870.31ms  tok/s/gpu=12404.0 | max_bs=14  TPOT=4818.10ms  tok/s/gpu=11624.0 | max_bs=12  TPOT=2855.19ms  tok/s/gpu=16812.0 | — | max_bs=64  TPOT=1195.17ms  tok/s/gpu=214196.0 | max_bs=44  TPOT=4955.26ms  tok/s/gpu=35516.0 | max_bs=44  TPOT=3451.69ms  tok/s/gpu=50988.0 | max_bs=8  TPOT=850.17ms  tok/s/gpu=37640.0 | max_bs=31  TPOT=4931.63ms  tok/s/gpu=25144.0 | max_bs=64  TPOT=1029.15ms  tok/s/gpu=248748.0 | — | max_bs=64  TPOT=1201.46ms  tok/s/gpu=213076.0 | max_bs=64  TPOT=935.17ms  tok/s/gpu=273748.0 | max_bs=64  TPOT=1308.12ms  tok/s/gpu=195700.0 | max_bs=64  TPOT=4848.44ms  tok/s/gpu=52800.0 |

## 大类耗时对比

| 算子大类 | rtx_pro_6000 | h20 | h100_sxm | h20_96gb | rtx4090 | vera_rubin | l20 | mi308x | rtx4090_48gb | mi355x | ascend_950pr | h800_sxm | rtx5090 | rtx_pro_5000 | b300_sxm | gb200 | gb300 | b200_sxm | h200_sxm | 差值(vs rtx_pro_6000) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GEMM | 3308.781 ms | 4217.356 ms | 2777.106 ms | 4217.356 ms | 190.383 ms | 159.844 ms | 3135.424 ms | 4304.518 ms | 2267.614 ms | 793.823 ms | 3433.599 ms | 2775.703 ms | 595.967 ms | 3525.297 ms | 608.855 ms | 799.061 ms | 532.773 ms | 887.824 ms | 4039.074 ms | +908.576 ms | 1.27× |
| Elementwise / Norm | 1001.160 ms | 73.578 ms | 396.224 ms | 73.578 ms | 29.928 ms | 87.759 ms | 418.987 ms | 79.687 ms | 359.131 ms | 241.336 ms | 829.594 ms | 396.224 ms | 134.076 ms | 695.817 ms | 241.336 ms | 241.336 ms | 241.336 ms | 241.336 ms | 402.227 ms | -927.582 ms | 0.07× |
| Attention | 133.379 ms | 85.020 ms | 55.981 ms | 85.020 ms | 3.808 ms | 9.204 ms | 63.178 ms | 86.779 ms | 45.687 ms | 32.001 ms | 138.412 ms | 55.952 ms | 24.025 ms | 142.102 ms | 35.791 ms | 32.212 ms | 32.212 ms | 35.791 ms | 81.426 ms | -48.359 ms | 0.64× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **2.1**,`rtx_pro_6000` = **10.6**,后者高 **5.02×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- **TTFT SLO 限制**:在 bs=10 时 TTFT 已 = **4716.03 ms**,逼近 SLO,再加 batch 会超标。  此时显存只占 50.9 / 141 GiB,HBM 还有富余 → **瓶颈不在显存,而在延时**。

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `rtx_pro_6000` ms(占比) |
|---|---|---|
| GEMM | 4217.356  (96.4%) | 3308.781  (74.5%) |
| Attention | 85.020  (1.9%) | 133.379  (3.0%) |
| Elementwise / Norm | 73.578  (1.7%) | 1001.160  (22.5%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **GEMM**(`h20` 耗 **4217.36 ms**,占 96%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 1.000e+15,`rtx_pro_6000` = 2.960e+14(差 **0.30×**)。  若 `h20` 拥有 `rtx_pro_6000` 的 tc_flops,这段延时会降到 ≈ 14247.82 ms(省 -10030.47 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**53**

### 在 max_bs=53 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4976.840 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **42596.0** |
| prefill tokens/s(单 prefill worker) | 42596.0 |
| seq/s(请求速率) | 10.649 |
| seq/s/gpu | 10.6490 |
| tokens/s/gpu(SDK 口径,仅首 token) | 10.649 |

### 在 max_bs=53 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 25.89 |
| 激活 activations | 52.08 |
| NCCL / 其他       | 4.20 |
| **合计**          | **101.41** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=53 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=53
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
| TTFT(单请求 prefill) | 4976.840 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 10.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3441.351 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1320.948 ms |
| MFU(Σ sol_math / 每步实测) | 77.45% |
| MBU(Σ sol_mem / 每步实测)  | 29.73% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 25.89 |
| 激活 activations  | 52.08 |
| NCCL / 其他        | 4.20 |
| **合计**           | **101.41** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 3308.781 | 74.5% | 5 |
| Elementwise / Norm | 1001.160 | 22.5% | 4 |
| Attention | 133.379 | 3.0% | 5 |
| **合计** | **4443.320** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**10**

### 在 max_bs=10 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4716.035 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **8480.0** |
| prefill tokens/s(单 prefill worker) | 8480.0 |
| seq/s(请求速率) | 2.120 |
| seq/s/gpu | 2.1200 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.120 |

### 在 max_bs=10 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 4.88 |
| 激活 activations | 9.83 |
| NCCL / 其他       | 4.20 |
| **合计**          | **50.87** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=10 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=10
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
| TTFT(单请求 prefill) | 4716.035 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4302.101 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 119.996 ms |
| MFU(Σ sol_math / 每步实测) | 98.31% |
| MBU(Σ sol_mem / 每步实测)  | 2.74% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 4.88 |
| 激活 activations  | 9.83 |
| NCCL / 其他        | 4.20 |
| **合计**           | **50.87** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 4217.356 | 96.4% | 5 |
| Attention | 85.020 | 1.9% | 5 |
| Elementwise / Norm | 73.578 | 1.7% | 4 |
| **合计** | **4375.954** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**44**

### 在 max_bs=44 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3453.235 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **50968.0** |
| prefill tokens/s(单 prefill worker) | 50968.0 |
| seq/s(请求速率) | 12.742 |
| seq/s/gpu | 12.7420 |
| tokens/s/gpu(SDK 口径,仅首 token) | 12.742 |

### 在 max_bs=44 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 21.49 |
| 激活 activations | 43.24 |
| NCCL / 其他       | 4.20 |
| **合计**          | **100.89** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=44 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=44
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
| TTFT(单请求 prefill) | 3453.235 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 12.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2832.688 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 612.937 ms |
| MFU(Σ sol_math / 每步实测) | 87.72% |
| MBU(Σ sol_mem / 每步实测)  | 18.98% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 21.49 |
| 激活 activations  | 43.24 |
| NCCL / 其他        | 4.20 |
| **合计**           | **100.89** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 2777.106 | 86.0% | 5 |
| Elementwise / Norm | 396.224 | 12.3% | 4 |
| Attention | 55.981 | 1.7% | 5 |
| **合计** | **3229.311** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**10**

### 在 max_bs=10 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4716.035 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **8480.0** |
| prefill tokens/s(单 prefill worker) | 8480.0 |
| seq/s(请求速率) | 2.120 |
| seq/s/gpu | 2.1200 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.120 |

### 在 max_bs=10 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 4.88 |
| 激活 activations | 9.83 |
| NCCL / 其他       | 4.20 |
| **合计**          | **50.87** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=10 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=10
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
| TTFT(单请求 prefill) | 4716.035 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4302.101 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 119.996 ms |
| MFU(Σ sol_math / 每步实测) | 98.31% |
| MBU(Σ sol_mem / 每步实测)  | 2.74% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 4.88 |
| 激活 activations  | 9.83 |
| NCCL / 其他        | 4.20 |
| **合计**           | **50.87** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 4217.356 | 96.4% | 5 |
| Attention | 85.020 | 1.9% | 5 |
| Elementwise / Norm | 73.578 | 1.7% | 4 |
| **合计** | **4375.954** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 239.354 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 4.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 192.651 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 78.060 ms |
| MFU(Σ sol_math / 每步实测) | 85.96% |
| MBU(Σ sol_mem / 每步实测)  | 34.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 0.49 |
| 激活 activations  | 0.98 |
| NCCL / 其他        | 4.20 |
| **合计**           | **37.63** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 190.383 | 84.9% | 5 |
| Elementwise / Norm | 29.928 | 13.4% | 4 |
| Attention | 3.808 | 1.7% | 5 |
| **合计** | **224.118** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 293.621 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **871872.0** |
| prefill tokens/s(单 prefill worker) | 871872.0 |
| seq/s(请求速率) | 217.968 |
| seq/s/gpu | 217.9680 |
| tokens/s/gpu(SDK 口径,仅首 token) | 217.968 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 31.26 |
| 激活 activations | 62.89 |
| NCCL / 其他       | 4.20 |
| **合计**          | **117.59** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 293.621 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 218.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 168.988 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 115.610 ms |
| MFU(Σ sol_math / 每步实测) | 65.80% |
| MBU(Σ sol_mem / 每步实测)  | 45.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 31.26 |
| 激活 activations  | 62.89 |
| NCCL / 其他        | 4.20 |
| **合计**           | **117.59** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 159.844 | 62.2% | 5 |
| Elementwise / Norm | 87.759 | 34.2% | 4 |
| Attention | 9.204 | 3.6% | 5 |
| **合计** | **256.807** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**12**

### 在 max_bs=12 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3870.309 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **12404.0** |
| prefill tokens/s(单 prefill worker) | 12404.0 |
| seq/s(请求速率) | 3.101 |
| seq/s/gpu | 3.1010 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.101 |

### 在 max_bs=12 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 5.86 |
| 激活 activations | 11.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **53.81** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=12 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=12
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
| TTFT(单请求 prefill) | 3870.309 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3196.875 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 675.727 ms |
| MFU(Σ sol_math / 每步实测) | 88.37% |
| MBU(Σ sol_mem / 每步实测)  | 18.68% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 5.86 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **53.81** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 3135.424 | 86.7% | 5 |
| Elementwise / Norm | 418.987 | 11.6% | 4 |
| Attention | 63.178 | 1.7% | 5 |
| **合计** | **3617.589** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**14**

### 在 max_bs=14 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4818.100 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **11624.0** |
| prefill tokens/s(单 prefill worker) | 11624.0 |
| seq/s(请求速率) | 2.906 |
| seq/s/gpu | 2.9060 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.906 |

### 在 max_bs=14 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 6.84 |
| 激活 activations | 13.76 |
| NCCL / 其他       | 4.20 |
| **合计**          | **56.76** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=14 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=14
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
| TTFT(单请求 prefill) | 4818.100 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4391.110 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 127.485 ms |
| MFU(Σ sol_math / 每步实测) | 98.21% |
| MBU(Σ sol_mem / 每步实测)  | 2.85% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 6.84 |
| 激活 activations  | 13.76 |
| NCCL / 其他        | 4.20 |
| **合计**           | **56.76** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 4304.518 | 96.3% | 5 |
| Attention | 86.779 | 1.9% | 5 |
| Elementwise / Norm | 79.687 | 1.8% | 4 |
| **合计** | **4470.983** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**12**

### 在 max_bs=12 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2855.187 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **16812.0** |
| prefill tokens/s(单 prefill worker) | 16812.0 |
| seq/s(请求速率) | 4.203 |
| seq/s/gpu | 4.2030 |
| tokens/s/gpu(SDK 口径,仅首 token) | 4.203 |

### 在 max_bs=12 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 5.86 |
| 激活 activations | 11.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **53.81** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=12 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=12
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
| TTFT(单请求 prefill) | 2855.187 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 4.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2311.810 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 579.195 ms |
| MFU(Σ sol_math / 每步实测) | 86.51% |
| MBU(Σ sol_mem / 每步实测)  | 21.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 5.86 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **53.81** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 2267.614 | 84.9% | 5 |
| Elementwise / Norm | 359.131 | 13.4% | 4 |
| Attention | 45.687 | 1.7% | 5 |
| **合计** | **2672.432** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 1195.166 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **214196.0** |
| prefill tokens/s(单 prefill worker) | 214196.0 |
| seq/s(请求速率) | 53.549 |
| seq/s/gpu | 53.5490 |
| tokens/s/gpu(SDK 口径,仅首 token) | 53.549 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 31.26 |
| 激活 activations | 62.89 |
| NCCL / 其他       | 4.20 |
| **合计**          | **117.59** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 1195.166 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 53.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 825.667 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 317.927 ms |
| MFU(Σ sol_math / 每步实测) | 77.37% |
| MBU(Σ sol_mem / 每步实测)  | 29.79% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 31.26 |
| 激活 activations  | 62.89 |
| NCCL / 其他        | 4.20 |
| **合计**           | **117.59** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 793.823 | 74.4% | 5 |
| Elementwise / Norm | 241.336 | 22.6% | 4 |
| Attention | 32.001 | 3.0% | 5 |
| **合计** | **1067.160** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**44**

### 在 max_bs=44 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4955.258 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **35516.0** |
| prefill tokens/s(单 prefill worker) | 35516.0 |
| seq/s(请求速率) | 8.879 |
| seq/s/gpu | 8.8790 |
| tokens/s/gpu(SDK 口径,仅首 token) | 8.879 |

### 在 max_bs=44 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 21.49 |
| 激活 activations | 43.24 |
| NCCL / 其他       | 4.20 |
| **合计**          | **88.17** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=44 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=44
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
| TTFT(单请求 prefill) | 4955.258 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 8.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3571.191 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1096.608 ms |
| MFU(Σ sol_math / 每步实测) | 81.13% |
| MBU(Σ sol_mem / 每步实测)  | 24.91% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 21.49 |
| 激活 activations  | 43.24 |
| NCCL / 其他        | 4.20 |
| **合计**           | **88.17** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 3433.599 | 78.0% | 5 |
| Elementwise / Norm | 829.594 | 18.8% | 4 |
| Attention | 138.412 | 3.1% | 5 |
| **合计** | **4401.605** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**44**

### 在 max_bs=44 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3451.691 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **50988.0** |
| prefill tokens/s(单 prefill worker) | 50988.0 |
| seq/s(请求速率) | 12.747 |
| seq/s/gpu | 12.7470 |
| tokens/s/gpu(SDK 口径,仅首 token) | 12.747 |

### 在 max_bs=44 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 21.49 |
| 激活 activations | 43.24 |
| NCCL / 其他       | 4.20 |
| **合计**          | **100.89** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=44 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=44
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
| TTFT(单请求 prefill) | 3451.691 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 12.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2831.256 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 612.937 ms |
| MFU(Σ sol_math / 每步实测) | 87.71% |
| MBU(Σ sol_mem / 每步实测)  | 18.99% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 21.49 |
| 激活 activations  | 43.24 |
| NCCL / 其他        | 4.20 |
| **合计**           | **100.89** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 2775.703 | 86.0% | 5 |
| Elementwise / Norm | 396.224 | 12.3% | 4 |
| Attention | 55.952 | 1.7% | 5 |
| **合计** | **3227.879** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**8**

### 在 max_bs=8 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 850.170 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **37640.0** |
| prefill tokens/s(单 prefill worker) | 37640.0 |
| seq/s(请求速率) | 9.410 |
| seq/s/gpu | 9.4100 |
| tokens/s/gpu(SDK 口径,仅首 token) | 9.410 |

### 在 max_bs=8 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 3.91 |
| 激活 activations | 7.86 |
| NCCL / 其他       | 4.20 |
| **合计**          | **35.21** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=8 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 850.170 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 9.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 619.156 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 185.916 ms |
| MFU(Σ sol_math / 每步实测) | 82.11% |
| MBU(Σ sol_mem / 每步实测)  | 24.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 3.91 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **35.21** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 595.967 | 79.0% | 5 |
| Elementwise / Norm | 134.076 | 17.8% | 4 |
| Attention | 24.025 | 3.2% | 5 |
| **合计** | **754.068** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**31**

### 在 max_bs=31 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4931.631 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **25144.0** |
| prefill tokens/s(单 prefill worker) | 25144.0 |
| seq/s(请求速率) | 6.286 |
| seq/s/gpu | 6.2860 |
| tokens/s/gpu(SDK 口径,仅首 token) | 6.286 |

### 在 max_bs=31 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 15.14 |
| 激活 activations | 30.46 |
| NCCL / 其他       | 4.20 |
| **合计**          | **69.05** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=31 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=31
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
| TTFT(单请求 prefill) | 4931.631 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 6.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3666.410 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 923.975 ms |
| MFU(Σ sol_math / 每步实测) | 84.03% |
| MBU(Σ sol_mem / 每步实测)  | 21.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 15.14 |
| 激活 activations  | 30.46 |
| NCCL / 其他        | 4.20 |
| **合计**           | **69.05** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 3525.297 | 80.8% | 5 |
| Elementwise / Norm | 695.817 | 15.9% | 4 |
| Attention | 142.102 | 3.3% | 5 |
| **合计** | **4363.217** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 1029.149 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **248748.0** |
| prefill tokens/s(单 prefill worker) | 248748.0 |
| seq/s(请求速率) | 62.187 |
| seq/s/gpu | 62.1870 |
| tokens/s/gpu(SDK 口径,仅首 token) | 62.187 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 31.26 |
| 激活 activations | 62.89 |
| NCCL / 其他       | 4.20 |
| **合计**          | **117.59** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 1029.149 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 62.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 644.494 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 317.927 ms |
| MFU(Σ sol_math / 每步实测) | 72.74% |
| MBU(Σ sol_mem / 每步实测)  | 35.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 31.26 |
| 激活 activations  | 62.89 |
| NCCL / 其他        | 4.20 |
| **合计**           | **117.59** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 608.855 | 68.7% | 5 |
| Elementwise / Norm | 241.336 | 27.2% | 4 |
| Attention | 35.791 | 4.0% | 5 |
| **合计** | **885.983** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 1201.459 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **213076.0** |
| prefill tokens/s(单 prefill worker) | 213076.0 |
| seq/s(请求速率) | 53.269 |
| seq/s/gpu | 53.2690 |
| tokens/s/gpu(SDK 口径,仅首 token) | 53.269 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 31.26 |
| 激活 activations | 62.89 |
| NCCL / 其他       | 4.20 |
| **合计**          | **117.59** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 1201.459 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 53.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 831.116 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 317.927 ms |
| MFU(Σ sol_math / 每步实测) | 77.49% |
| MBU(Σ sol_mem / 每步实测)  | 29.64% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 31.26 |
| 激活 activations  | 62.89 |
| NCCL / 其他        | 4.20 |
| **合计**           | **117.59** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 799.061 | 74.5% | 5 |
| Elementwise / Norm | 241.336 | 22.5% | 4 |
| Attention | 32.212 | 3.0% | 5 |
| **合计** | **1072.610** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 935.172 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **273748.0** |
| prefill tokens/s(单 prefill worker) | 273748.0 |
| seq/s(请求速率) | 68.437 |
| seq/s/gpu | 68.4370 |
| tokens/s/gpu(SDK 口径,仅首 token) | 68.437 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 31.26 |
| 激活 activations | 62.89 |
| NCCL / 其他       | 4.20 |
| **合计**          | **117.59** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 935.172 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 68.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 564.828 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 317.927 ms |
| MFU(Σ sol_math / 每步实测) | 70.05% |
| MBU(Σ sol_mem / 每步实测)  | 39.43% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 31.26 |
| 激活 activations  | 62.89 |
| NCCL / 其他        | 4.20 |
| **合计**           | **117.59** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 532.773 | 66.1% | 5 |
| Elementwise / Norm | 241.336 | 29.9% | 4 |
| Attention | 32.212 | 4.0% | 5 |
| **合计** | **806.322** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 1308.118 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **195700.0** |
| prefill tokens/s(单 prefill worker) | 195700.0 |
| seq/s(请求速率) | 48.925 |
| seq/s/gpu | 48.9250 |
| tokens/s/gpu(SDK 口径,仅首 token) | 48.925 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 31.26 |
| 激活 activations | 62.89 |
| NCCL / 其他       | 4.20 |
| **合计**          | **117.59** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 1308.118 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 48.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 923.462 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 317.927 ms |
| MFU(Σ sol_math / 每步实测) | 79.27% |
| MBU(Σ sol_mem / 每步实测)  | 27.29% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 31.26 |
| 激活 activations  | 62.89 |
| NCCL / 其他        | 4.20 |
| **合计**           | **117.59** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 887.824 | 76.2% | 5 |
| Elementwise / Norm | 241.336 | 20.7% | 4 |
| Attention | 35.791 | 3.1% | 5 |
| **合计** | **1164.951** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4848.435 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **52800.0** |
| prefill tokens/s(单 prefill worker) | 52800.0 |
| seq/s(请求速率) | 13.200 |
| seq/s/gpu | 13.2000 |
| tokens/s/gpu(SDK 口径,仅首 token) | 13.200 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 31.26 |
| 激活 activations | 62.89 |
| NCCL / 其他       | 4.20 |
| **合计**          | **130.31** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 4848.435 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 13.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4120.273 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 619.122 ms |
| MFU(Σ sol_math / 每步实测) | 91.10% |
| MBU(Σ sol_mem / 每步实测)  | 13.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 31.26 |
| 激活 activations  | 62.89 |
| NCCL / 其他        | 4.20 |
| **合计**           | **130.31** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 4039.074 | 89.3% | 5 |
| Elementwise / Norm | 402.227 | 8.9% | 4 |
| Attention | 81.426 | 1.8% | 5 |
| **合计** | **4522.728** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | b200_sxm | gb200 | gb300 | h100_sxm | h200_sxm | h800_sxm | mi308x | h20_96gb | l20 | mi355x | b300_sxm | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_6000 | ascend_950pr | rtx_pro_5000 | h20 | vera_rubin | 对比(vs b200_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 180 GiB | 185 GiB | 278 GiB | 80 GiB | 141 GiB | 80 GiB | 192 GiB | 96 GiB | 48 GiB | 288 GiB | 288 GiB | 24 GiB | 48 GiB | 32 GiB | 96 GiB | 128 GiB | 72 GiB | 141 GiB | 288 GiB | gb200=1.03×, gb300=1.54×, h100_sxm=0.44×, h200_sxm=0.78×, h800_sxm=0.44×, mi308x=1.07×, h20_96gb=0.53×, l20=0.27×, mi355x=1.60×, b300_sxm=1.60×, rtx4090=0.13×, rtx4090_48gb=0.27×, rtx5090=0.18×, rtx_pro_6000=0.53×, ascend_950pr=0.71×, rtx_pro_5000=0.40×, h20=0.78×, vera_rubin=1.60× |
| HBM 带宽 | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 4.8 TB/s | 3.4 TB/s | 5.3 TB/s | 4.1 TB/s | 0.9 TB/s | 8.0 TB/s | 8.0 TB/s | 1.0 TB/s | 1.0 TB/s | 1.8 TB/s | 1.6 TB/s | 1.6 TB/s | 1.3 TB/s | 4.1 TB/s | 22.0 TB/s | gb200=1.00×, gb300=1.00×, h100_sxm=0.42×, h200_sxm=0.60×, h800_sxm=0.42×, mi308x=0.66×, h20_96gb=0.51×, l20=0.11×, mi355x=1.00×, b300_sxm=1.00×, rtx4090=0.13×, rtx4090_48gb=0.13×, rtx5090=0.23×, rtx_pro_6000=0.20×, ascend_950pr=0.20×, rtx_pro_5000=0.17×, h20=0.51×, vera_rubin=2.75× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 989 TFLOPS | 989 TFLOPS | 203 TFLOPS | 148 TFLOPS | 239 TFLOPS | 2517 TFLOPS | 2250 TFLOPS | 330 TFLOPS | 330 TFLOPS | 419 TFLOPS | 468 TFLOPS | 425 TFLOPS | 274 TFLOPS | 148 TFLOPS | 8750 TFLOPS | gb200=1.11×, gb300=1.11×, h100_sxm=0.44×, h200_sxm=0.44×, h800_sxm=0.44×, mi308x=0.09×, h20_96gb=0.07×, l20=0.11×, mi355x=1.12×, b300_sxm=1.00×, rtx4090=0.15×, rtx4090_48gb=0.15×, rtx5090=0.19×, rtx_pro_6000=0.21×, ascend_950pr=0.19×, rtx_pro_5000=0.12×, h20=0.07×, vera_rubin=3.89× |
| FP8 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 1978 TFLOPS | 1979 TFLOPS | 406 TFLOPS | 296 TFLOPS | 478 TFLOPS | 5033 TFLOPS | 4500 TFLOPS | 661 TFLOPS | 661 TFLOPS | 838 TFLOPS | 1000 TFLOPS | 800 TFLOPS | 549 TFLOPS | 296 TFLOPS | 17500 TFLOPS | gb200=1.11×, gb300=1.11×, h100_sxm=0.44×, h200_sxm=0.44×, h800_sxm=0.44×, mi308x=0.09×, h20_96gb=0.07×, l20=0.11×, mi355x=1.12×, b300_sxm=1.00×, rtx4090=0.15×, rtx4090_48gb=0.15×, rtx5090=0.19×, rtx_pro_6000=0.22×, ascend_950pr=0.18×, rtx_pro_5000=0.12×, h20=0.07×, vera_rubin=3.89× |
| FP4 TFLOPS | 9000 TFLOPS | 10000 TFLOPS | 15000 TFLOPS | — | — | — | — | — | — | 10066 TFLOPS | 13125 TFLOPS | — | — | 1678 TFLOPS | 2000 TFLOPS | 1600 TFLOPS | 1098 TFLOPS | — | 50000 TFLOPS | gb200=1.11×, gb300=1.67×, h100_sxm=—, h200_sxm=—, h800_sxm=—, mi308x=—, h20_96gb=—, l20=—, mi355x=1.12×, b300_sxm=1.46×, rtx4090=—, rtx4090_48gb=—, rtx5090=0.19×, rtx_pro_6000=0.22×, ascend_950pr=0.18×, rtx_pro_5000=0.12×, h20=—, vera_rubin=5.56× |
| TDP | 1000 W | 1200 W | 1400 W | 700 W | 700 W | 700 W | 650 W | 500 W | 275 W | 750 W | 1400 W | 450 W | 450 W | 575 W | 600 W | 600 W | 250 W | 400 W | 1600 W | gb200=1.20×, gb300=1.40×, h100_sxm=0.70×, h200_sxm=0.70×, h800_sxm=0.70×, mi308x=0.65×, h20_96gb=0.50×, l20=0.28×, mi355x=0.75×, b300_sxm=1.40×, rtx4090=0.45×, rtx4090_48gb=0.45×, rtx5090=0.57×, rtx_pro_6000=0.60×, ascend_950pr=0.60×, rtx_pro_5000=0.25×, h20=0.40×, vera_rubin=1.60× |
| SM 架构版本 | 100 | 100 | 103 | 90 | 90 | 90 | 0 | 90 | 89 | 0 | 103 | 89 | 89 | 100 | 100 | 0 | 100 | 90 | 110 | — |
| 每节点 GPU 数 | 8 | 4 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 450 GB/s | 200 GB/s | 448 GB/s | 450 GB/s | 25 GB/s | 538 GB/s | 900 GB/s | 28 GB/s | 28 GB/s | 48 GB/s | 48 GB/s | 150 GB/s | 48 GB/s | 450 GB/s | 1800 GB/s | gb200=1.00×, gb300=1.00×, h100_sxm=0.50×, h200_sxm=0.50×, h800_sxm=0.22×, mi308x=0.50×, h20_96gb=0.50×, l20=0.03×, mi355x=0.60×, b300_sxm=1.00×, rtx4090=0.03×, rtx4090_48gb=0.03×, rtx5090=0.05×, rtx_pro_6000=0.05×, ascend_950pr=0.17×, rtx_pro_5000=0.05×, h20=0.50×, vera_rubin=2.00× |
| 节点间单 GPU 带宽 | 100 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | gb200=9.00×, gb300=9.00×, h100_sxm=0.50×, h200_sxm=0.50×, h800_sxm=0.50×, mi308x=0.50×, h20_96gb=0.50×, l20=0.50×, mi355x=0.50×, b300_sxm=1.00×, rtx4090=0.50×, rtx4090_48gb=0.50×, rtx5090=0.50×, rtx_pro_6000=0.50×, ascend_950pr=0.50×, rtx_pro_5000=0.50×, h20=0.50×, vera_rubin=18.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | pcie | fullmesh | nvswitch | pcie | pcie | pcie | pcie | fullmesh | pcie | nvswitch | nvswitch | — |
| PCIe 带宽 | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | gb200=0.50×, gb300=0.50×, h100_sxm=0.50×, h200_sxm=0.50×, h800_sxm=0.50×, mi308x=0.50×, h20_96gb=0.50×, l20=0.25×, mi355x=0.50×, b300_sxm=1.00×, rtx4090=0.25×, rtx4090_48gb=0.25×, rtx5090=0.50×, rtx_pro_6000=0.50×, ascend_950pr=0.50×, rtx_pro_5000=0.50×, h20=0.50×, vera_rubin=1.00× |

## 端到端对比

| 指标 | b200_sxm | gb200 | gb300 | h100_sxm | h200_sxm | h800_sxm | mi308x | h20_96gb | l20 | mi355x | b300_sxm | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_6000 | ascend_950pr | rtx_pro_5000 | h20 | vera_rubin | 对比(vs b200_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **15** | **17** | **19** | **5** | **5** | **5** | **1** | **1** | **1** | **17** | **17** | **1** | **1** | **1** | **3** | **2** | **1** | **1** | **33** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 15 | 17 | 19 | 5 | 5 | 5 | 1 | 1 | 1 | 17 | 17 | 1 | 1 | 1 | 3 | 2 | 1 | 1 | 33 | — |
| TTFT | 4801.356 ms | 4948.663 ms | 4898.402 ms | 4920.545 ms | 4811.592 ms | 4918.241 ms | 4488.900 ms | 6153.454 ms | 4054.955 ms | 4919.580 ms | 4848.703 ms | 2969.999 ms | 2969.999 ms | 1691.032 ms | 4368.124 ms | 3564.139 ms | 2557.043 ms | 6153.454 ms | 2539.716 ms | gb200=1.03×, gb300=1.02×, h100_sxm=1.02×, h200_sxm=1.00×, h800_sxm=1.02×, mi308x=0.93×, h20_96gb=1.28×, l20=0.84×, mi355x=1.02×, b300_sxm=1.01×, rtx4090=0.62×, rtx4090_48gb=0.62×, rtx5090=0.35×, rtx_pro_6000=0.91×, ascend_950pr=0.74×, rtx_pro_5000=0.53×, h20=1.28×, vera_rubin=0.53×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | gb200=—, gb300=—, h100_sxm=—, h200_sxm=—, h800_sxm=—, mi308x=—, h20_96gb=—, l20=—, mi355x=—, b300_sxm=—, rtx4090=—, rtx4090_48gb=—, rtx5090=—, rtx_pro_6000=—, ascend_950pr=—, rtx_pro_5000=—, h20=—, vera_rubin=—  (越低越好) |
| tokens/s/gpu | 3.124 | 3.435 | 3.879 | 1.016 | 1.039 | 1.017 | 0.223 | 0.163 | 0.247 | 3.456 | 3.506 | 0.337 | 0.337 | 0.591 | 0.687 | 0.561 | 0.391 | 0.163 | 12.994 | gb200=1.10×, gb300=1.24×, h100_sxm=0.33×, h200_sxm=0.33×, h800_sxm=0.33×, mi308x=0.07×, h20_96gb=0.05×, l20=0.08×, mi355x=1.11×, b300_sxm=1.12×, rtx4090=0.11×, rtx4090_48gb=0.11×, rtx5090=0.19×, rtx_pro_6000=0.22×, ascend_950pr=0.18×, rtx_pro_5000=0.13×, h20=0.05×, vera_rubin=4.16×  (越高越好) |
| Σ sol_math(SDK 口径) | 2201.181 ms | 2245.205 ms | 1876.913 ms | 2931.356 ms | 2931.356 ms | 2929.874 ms | 2856.267 ms | 3917.717 ms | 2426.034 ms | 2230.484 ms | 1901.864 ms | 1754.379 ms | 1754.379 ms | 787.302 ms | 1981.064 ms | 1650.885 ms | 1202.831 ms | 3917.717 ms | 962.784 ms | gb200=1.02×, gb300=0.85×, h100_sxm=1.33×, h200_sxm=1.33×, h800_sxm=1.33×, mi308x=1.30×, h20_96gb=1.78×, l20=1.10×, mi355x=1.01×, b300_sxm=0.86×, rtx4090=0.80×, rtx4090_48gb=0.80×, rtx5090=0.36×, rtx_pro_6000=0.90×, ascend_950pr=0.75×, rtx_pro_5000=0.55×, h20=1.78×, vera_rubin=0.44×  (越低越好) |
| Σ sol_mem(SDK 口径) | 594.020 ms | 672.904 ms | 751.788 ms | 558.101 ms | 389.508 ms | 558.101 ms | 75.498 ms | 97.594 ms | 463.122 ms | 672.904 ms | 672.904 ms | 396.962 ms | 396.962 ms | 185.914 ms | 604.708 ms | 406.364 ms | 248.993 ms | 97.594 ms | 474.173 ms | gb200=1.13×, gb300=1.27×, h100_sxm=0.94×, h200_sxm=0.66×, h800_sxm=0.94×, mi308x=0.13×, h20_96gb=0.16×, l20=0.78×, mi355x=1.13×, b300_sxm=1.13×, rtx4090=0.67×, rtx4090_48gb=0.67×, rtx5090=0.31×, rtx_pro_6000=1.02×, ascend_950pr=0.68×, rtx_pro_5000=0.42×, h20=0.16×, vera_rubin=0.80×  (越低越好) |
| MFU | 82.94 % | 81.40 % | 76.60 % | 89.04 % | 92.09 % | 89.04 % | 98.42 % | 98.51 % | 89.62 % | 81.30 % | 78.76 % | 87.92 % | 87.92 % | 85.37 % | 81.35 % | 84.51 % | 86.94 % | 98.51 % | 72.67 % | gb200=0.98×, gb300=0.92×, h100_sxm=1.07×, h200_sxm=1.11×, h800_sxm=1.07×, mi308x=1.19×, h20_96gb=1.19×, l20=1.08×, mi355x=0.98×, b300_sxm=0.95×, rtx4090=1.06×, rtx4090_48gb=1.06×, rtx5090=1.03×, rtx_pro_6000=0.98×, ascend_950pr=1.02×, rtx_pro_5000=1.05×, h20=1.19×, vera_rubin=0.88×  (越高越好) |
| MBU | 22.38 % | 24.40 % | 30.68 % | 16.95 % | 12.24 % | 16.96 % | 2.60 % | 2.45 % | 17.11 % | 24.53 % | 27.86 % | 19.89 % | 19.89 % | 20.16 % | 24.83 % | 20.80 % | 18.00 % | 2.45 % | 35.79 % | gb200=1.09×, gb300=1.37×, h100_sxm=0.76×, h200_sxm=0.55×, h800_sxm=0.76×, mi308x=0.12×, h20_96gb=0.11×, l20=0.76×, mi355x=1.10×, b300_sxm=1.24×, rtx4090=0.89×, rtx4090_48gb=0.89×, rtx5090=0.90×, rtx_pro_6000=1.11×, ascend_950pr=0.93×, rtx_pro_5000=0.80×, h20=0.11×, vera_rubin=1.60×  (越高越好) |
| 显存合计 / 容量 | 200.0 / 180 GiB (✅) | 223.5 / 185 GiB (✅) | 247.0 / 278 GiB (✅) | 95.0 / 80 GiB (✅) | 95.0 / 141 GiB (✅) | 95.0 / 80 GiB (✅) | 47.9 / 192 GiB (✅) | 47.9 / 96 GiB (✅) | 47.9 / 48 GiB (✅) | 223.5 / 288 GiB (✅) | 223.5 / 288 GiB (✅) | 47.9 / 24 GiB (❌ OOM) | 47.9 / 48 GiB (✅) | 35.2 / 32 GiB (✅) | 58.7 / 96 GiB (✅) | 47.0 / 128 GiB (✅) | 35.2 / 72 GiB (✅) | 47.9 / 141 GiB (✅) | 411.8 / 288 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | b200_sxm | gb200 | gb300 | h100_sxm | h200_sxm | h800_sxm | mi308x | h20_96gb | l20 | mi355x | b300_sxm | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_6000 | ascend_950pr | rtx_pro_5000 | h20 | vera_rubin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | max_bs=15  TPOT=4801.36ms  tok/s/gpu=99968.0 | max_bs=17  TPOT=4948.66ms  tok/s/gpu=109920.0 | — | — | max_bs=19  TPOT=4898.40ms  tok/s/gpu=124128.0 | — | max_bs=5  TPOT=4920.55ms  tok/s/gpu=32512.0 | max_bs=5  TPOT=4811.59ms  tok/s/gpu=33248.0 | max_bs=5  TPOT=4918.24ms  tok/s/gpu=32544.0 | max_bs=1  TPOT=4488.90ms  tok/s/gpu=7136.0 | — | max_bs=1  TPOT=4054.95ms  tok/s/gpu=7904.0 | max_bs=17  TPOT=4919.58ms  tok/s/gpu=110592.0 | max_bs=17  TPOT=4848.70ms  tok/s/gpu=112192.0 | — | max_bs=1  TPOT=2970.00ms  tok/s/gpu=10784.0 | max_bs=1  TPOT=1691.03ms  tok/s/gpu=18912.0 | max_bs=3  TPOT=4368.12ms  tok/s/gpu=21984.0 | max_bs=2  TPOT=3564.14ms  tok/s/gpu=17952.0 | max_bs=1  TPOT=2557.04ms  tok/s/gpu=12512.0 | — | max_bs=33  TPOT=2539.72ms  tok/s/gpu=415808.0 |

## 大类耗时对比

| 算子大类 | b200_sxm | gb200 | gb300 | h100_sxm | h200_sxm | h800_sxm | mi308x | h20_96gb | l20 | mi355x | b300_sxm | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_6000 | ascend_950pr | rtx_pro_5000 | h20 | vera_rubin | 差值(vs b200_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GEMM | 1664.495 ms | 1697.781 ms | 1265.063 ms | 2524.681 ms | 2524.541 ms | 2523.406 ms | 2459.850 ms | 3373.960 ms | 2090.880 ms | 1686.650 ms | 1293.594 ms | 1512.255 ms | 1512.255 ms | 595.966 ms | 1498.845 ms | 1249.198 ms | 910.611 ms | 3373.960 ms | 659.134 ms | +33.286 ms | 1.02× |
| Attention | 536.871 ms | 547.608 ms | 612.033 ms | 407.132 ms | 407.132 ms | 406.926 ms | 396.703 ms | 544.126 ms | 336.949 ms | 544.018 ms | 608.454 ms | 243.664 ms | 243.664 ms | 192.197 ms | 483.184 ms | 402.653 ms | 293.372 ms | 544.126 ms | 303.716 ms | +10.737 ms | 1.02× |
| Elementwise / Norm | 452.506 ms | 512.840 ms | 573.174 ms | 360.203 ms | 251.392 ms | 360.203 ms | 45.535 ms | 58.863 ms | 279.324 ms | 512.840 ms | 512.840 ms | 239.421 ms | 239.421 ms | 134.076 ms | 453.356 ms | 301.670 ms | 179.566 ms | 58.863 ms | 362.004 ms | +60.334 ms | 1.13× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`b200_sxm` 单卡吞吐(tokens/s/gpu)= **3.1**,`gb200` = **3.4**,后者高 **1.10×**。问:为什么 `b200_sxm` 吞吐更低?

### 第一步:`b200_sxm` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `b200_sxm` 的 TTFT?

| 算子大类 | `b200_sxm` ms(占比) | `gb200` ms(占比) |
|---|---|---|
| GEMM | 1664.495  (62.7%) | 1697.781  (61.6%) |
| Attention | 536.871  (20.2%) | 547.608  (19.9%) |
| Elementwise / Norm | 452.506  (17.1%) | 512.840  (18.6%) |

### 第三步:根因 —— 哪个硬件轴让 `b200_sxm` 受限?

- **GEMM**(`b200_sxm` 耗 **1664.49 ms**,占 63%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `b200_sxm` 此轴 = 4.500e+15,`gb200` = 5.000e+15(差 **1.11×**)。  若 `b200_sxm` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 1498.05 ms(省 166.45 ms),TTFT 放松后 max batch 才能拉大。
- **Attention**(`b200_sxm` 耗 **536.87 ms**,占 20%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `b200_sxm` 此轴 = 4.500e+15,`gb200` = 5.000e+15(差 **1.11×**)。  若 `b200_sxm` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 483.18 ms(省 53.69 ms),TTFT 放松后 max batch 才能拉大。
- **Elementwise / Norm**(`b200_sxm` 耗 **452.51 ms**,占 17%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `b200_sxm` 此轴 = 8.000e+12,`gb200` = 8.000e+12(差 **1.00×**)。  若 `b200_sxm` 拥有 `gb200` 的 mem_bw,这段延时会降到 ≈ 452.51 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**15**

### 在 max_bs=15 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4801.356 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **99968.0** |
| prefill tokens/s(单 prefill worker) | 99968.0 |
| seq/s(请求速率) | 3.124 |
| seq/s/gpu | 3.1240 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.124 |

### 在 max_bs=15 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 58.60 |
| 激活 activations | 117.92 |
| NCCL / 其他       | 4.20 |
| **合计**          | **199.96** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=15 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=15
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
| TTFT(单请求 prefill) | 4801.356 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2201.181 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 594.020 ms |
| MFU(Σ sol_math / 每步实测) | 82.94% |
| MBU(Σ sol_mem / 每步实测)  | 22.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 58.60 |
| 激活 activations  | 117.92 |
| NCCL / 其他        | 4.20 |
| **合计**           | **199.96** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1664.495 | 62.7% | 5 |
| Attention | 536.871 | 20.2% | 5 |
| Elementwise / Norm | 452.506 | 17.1% | 4 |
| **合计** | **2653.871** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**17**

### 在 max_bs=17 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4948.663 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **109920.0** |
| prefill tokens/s(单 prefill worker) | 109920.0 |
| seq/s(请求速率) | 3.435 |
| seq/s/gpu | 3.4350 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.435 |

### 在 max_bs=17 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 66.41 |
| 激活 activations | 133.64 |
| NCCL / 其他       | 4.20 |
| **合计**          | **223.50** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=17 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=17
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
| TTFT(单请求 prefill) | 4948.663 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2245.205 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 672.904 ms |
| MFU(Σ sol_math / 每步实测) | 81.40% |
| MBU(Σ sol_mem / 每步实测)  | 24.40% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 66.41 |
| 激活 activations  | 133.64 |
| NCCL / 其他        | 4.20 |
| **合计**           | **223.50** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1697.781 | 61.6% | 5 |
| Attention | 547.608 | 19.9% | 5 |
| Elementwise / Norm | 512.840 | 18.6% | 4 |
| **合计** | **2758.229** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**19**

### 在 max_bs=19 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4898.402 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **124128.0** |
| prefill tokens/s(单 prefill worker) | 124128.0 |
| seq/s(请求速率) | 3.879 |
| seq/s/gpu | 3.8790 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.879 |

### 在 max_bs=19 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 74.22 |
| 激活 activations | 149.37 |
| NCCL / 其他       | 4.20 |
| **合计**          | **247.03** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=19 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=19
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
| TTFT(单请求 prefill) | 4898.402 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1876.913 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 751.788 ms |
| MFU(Σ sol_math / 每步实测) | 76.60% |
| MBU(Σ sol_mem / 每步实测)  | 30.68% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 74.22 |
| 激活 activations  | 149.37 |
| NCCL / 其他        | 4.20 |
| **合计**           | **247.03** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1265.063 | 51.6% | 5 |
| Attention | 612.033 | 25.0% | 5 |
| Elementwise / Norm | 573.174 | 23.4% | 4 |
| **合计** | **2450.270** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4920.545 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **32512.0** |
| prefill tokens/s(单 prefill worker) | 32512.0 |
| seq/s(请求速率) | 1.016 |
| seq/s/gpu | 1.0160 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.016 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 19.53 |
| 激活 activations | 39.31 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.00** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=5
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
| TTFT(单请求 prefill) | 4920.545 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2931.356 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 558.101 ms |
| MFU(Σ sol_math / 每步实测) | 89.04% |
| MBU(Σ sol_mem / 每步实测)  | 16.95% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 19.53 |
| 激活 activations  | 39.31 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.00** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 2524.681 | 76.7% | 5 |
| Attention | 407.132 | 12.4% | 5 |
| Elementwise / Norm | 360.203 | 10.9% | 4 |
| **合计** | **3292.016** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4811.592 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **33248.0** |
| prefill tokens/s(单 prefill worker) | 33248.0 |
| seq/s(请求速率) | 1.039 |
| seq/s/gpu | 1.0390 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.039 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 19.53 |
| 激活 activations | 39.31 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.00** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=5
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
| TTFT(单请求 prefill) | 4811.592 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2931.356 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 389.508 ms |
| MFU(Σ sol_math / 每步实测) | 92.09% |
| MBU(Σ sol_mem / 每步实测)  | 12.24% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 19.53 |
| 激活 activations  | 39.31 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.00** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 2524.541 | 79.3% | 5 |
| Attention | 407.132 | 12.8% | 5 |
| Elementwise / Norm | 251.392 | 7.9% | 4 |
| **合计** | **3183.064** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4918.241 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **32544.0** |
| prefill tokens/s(单 prefill worker) | 32544.0 |
| seq/s(请求速率) | 1.017 |
| seq/s/gpu | 1.0170 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.017 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 19.53 |
| 激活 activations | 39.31 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.00** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=5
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
| TTFT(单请求 prefill) | 4918.241 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2929.874 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 558.101 ms |
| MFU(Σ sol_math / 每步实测) | 89.04% |
| MBU(Σ sol_mem / 每步实测)  | 16.96% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 19.53 |
| 激活 activations  | 39.31 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.00** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 2523.406 | 76.7% | 5 |
| Attention | 406.926 | 12.4% | 5 |
| Elementwise / Norm | 360.203 | 10.9% | 4 |
| **合计** | **3290.535** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4488.900 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **7136.0** |
| prefill tokens/s(单 prefill worker) | 7136.0 |
| seq/s(请求速率) | 0.223 |
| seq/s/gpu | 0.2230 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.223 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 3.91 |
| 激活 activations | 7.86 |
| NCCL / 其他       | 4.20 |
| **合计**          | **47.93** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 4488.900 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2856.267 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 75.498 ms |
| MFU(Σ sol_math / 每步实测) | 98.42% |
| MBU(Σ sol_mem / 每步实测)  | 2.60% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 3.91 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.93** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 2459.850 | 84.8% | 5 |
| Attention | 396.703 | 13.7% | 5 |
| Elementwise / Norm | 45.535 | 1.6% | 4 |
| **合计** | **2902.088** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 6153.454 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3917.717 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 97.594 ms |
| MFU(Σ sol_math / 每步实测) | 98.51% |
| MBU(Σ sol_mem / 每步实测)  | 2.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 3.91 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.93** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 3373.960 | 84.8% | 5 |
| Attention | 544.126 | 13.7% | 5 |
| Elementwise / Norm | 58.863 | 1.5% | 4 |
| **合计** | **3976.949** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4054.955 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **7904.0** |
| prefill tokens/s(单 prefill worker) | 7904.0 |
| seq/s(请求速率) | 0.247 |
| seq/s/gpu | 0.2470 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.247 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 3.91 |
| 激活 activations | 7.86 |
| NCCL / 其他       | 4.20 |
| **合计**          | **47.93** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 4054.955 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2426.034 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 463.122 ms |
| MFU(Σ sol_math / 每步实测) | 89.62% |
| MBU(Σ sol_mem / 每步实测)  | 17.11% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 3.91 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.93** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 2090.880 | 77.2% | 5 |
| Attention | 336.949 | 12.4% | 5 |
| Elementwise / Norm | 279.324 | 10.3% | 4 |
| **合计** | **2707.154** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**17**

### 在 max_bs=17 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4919.580 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **110592.0** |
| prefill tokens/s(单 prefill worker) | 110592.0 |
| seq/s(请求速率) | 3.456 |
| seq/s/gpu | 3.4560 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.456 |

### 在 max_bs=17 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 66.41 |
| 激活 activations | 133.64 |
| NCCL / 其他       | 4.20 |
| **合计**          | **223.50** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=17 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=17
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
| TTFT(单请求 prefill) | 4919.580 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2230.484 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 672.904 ms |
| MFU(Σ sol_math / 每步实测) | 81.30% |
| MBU(Σ sol_mem / 每步实测)  | 24.53% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 66.41 |
| 激活 activations  | 133.64 |
| NCCL / 其他        | 4.20 |
| **合计**           | **223.50** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1686.650 | 61.5% | 5 |
| Attention | 544.018 | 19.8% | 5 |
| Elementwise / Norm | 512.840 | 18.7% | 4 |
| **合计** | **2743.508** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**17**

### 在 max_bs=17 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4848.703 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **112192.0** |
| prefill tokens/s(单 prefill worker) | 112192.0 |
| seq/s(请求速率) | 3.506 |
| seq/s/gpu | 3.5060 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.506 |

### 在 max_bs=17 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 66.41 |
| 激活 activations | 133.64 |
| NCCL / 其他       | 4.20 |
| **合计**          | **223.50** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=17 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=17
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
| TTFT(单请求 prefill) | 4848.703 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1901.864 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 672.904 ms |
| MFU(Σ sol_math / 每步实测) | 78.76% |
| MBU(Σ sol_mem / 每步实测)  | 27.86% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 66.41 |
| 激活 activations  | 133.64 |
| NCCL / 其他        | 4.20 |
| **合计**           | **223.50** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1293.594 | 53.6% | 5 |
| Attention | 608.454 | 25.2% | 5 |
| Elementwise / Norm | 512.840 | 21.2% | 4 |
| **合计** | **2414.887** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 2969.999 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1754.379 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 396.962 ms |
| MFU(Σ sol_math / 每步实测) | 87.92% |
| MBU(Σ sol_mem / 每步实测)  | 19.89% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 3.91 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.93** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1512.255 | 75.8% | 5 |
| Attention | 243.664 | 12.2% | 5 |
| Elementwise / Norm | 239.421 | 12.0% | 4 |
| **合计** | **1995.339** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2969.999 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **10784.0** |
| prefill tokens/s(单 prefill worker) | 10784.0 |
| seq/s(请求速率) | 0.337 |
| seq/s/gpu | 0.3370 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.337 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 3.91 |
| 激活 activations | 7.86 |
| NCCL / 其他       | 4.20 |
| **合计**          | **47.93** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 2969.999 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1754.379 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 396.962 ms |
| MFU(Σ sol_math / 每步实测) | 87.92% |
| MBU(Σ sol_mem / 每步实测)  | 19.89% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 3.91 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.93** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1512.255 | 75.8% | 5 |
| Attention | 243.664 | 12.2% | 5 |
| Elementwise / Norm | 239.421 | 12.0% | 4 |
| **合计** | **1995.339** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 1691.032 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **18912.0** |
| prefill tokens/s(单 prefill worker) | 18912.0 |
| seq/s(请求速率) | 0.591 |
| seq/s/gpu | 0.5910 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.591 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 3.91 |
| 激活 activations | 7.86 |
| NCCL / 其他       | 4.20 |
| **合计**          | **35.21** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 1691.032 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 787.302 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 185.914 ms |
| MFU(Σ sol_math / 每步实测) | 85.37% |
| MBU(Σ sol_mem / 每步实测)  | 20.16% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 3.91 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **35.21** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 595.966 | 64.6% | 5 |
| Attention | 192.197 | 20.8% | 5 |
| Elementwise / Norm | 134.076 | 14.5% | 4 |
| **合计** | **922.239** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4368.124 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **21984.0** |
| prefill tokens/s(单 prefill worker) | 21984.0 |
| seq/s(请求速率) | 0.687 |
| seq/s/gpu | 0.6870 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.687 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 11.72 |
| 激活 activations | 23.58 |
| NCCL / 其他       | 4.20 |
| **合计**          | **58.75** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4368.124 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1981.064 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 604.708 ms |
| MFU(Σ sol_math / 每步实测) | 81.35% |
| MBU(Σ sol_mem / 每步实测)  | 24.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 11.72 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **58.75** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1498.845 | 61.5% | 5 |
| Attention | 483.184 | 19.8% | 5 |
| Elementwise / Norm | 453.356 | 18.6% | 4 |
| **合计** | **2435.384** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3564.139 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **17952.0** |
| prefill tokens/s(单 prefill worker) | 17952.0 |
| seq/s(请求速率) | 0.561 |
| seq/s/gpu | 0.5610 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.561 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 7.81 |
| 激活 activations | 15.72 |
| NCCL / 其他       | 4.20 |
| **合计**          | **46.98** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 3564.139 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1650.885 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 406.364 ms |
| MFU(Σ sol_math / 每步实测) | 84.51% |
| MBU(Σ sol_mem / 每步实测)  | 20.80% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **46.98** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1249.198 | 63.9% | 5 |
| Attention | 402.653 | 20.6% | 5 |
| Elementwise / Norm | 301.670 | 15.4% | 4 |
| **合计** | **1953.522** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2557.043 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **12512.0** |
| prefill tokens/s(单 prefill worker) | 12512.0 |
| seq/s(请求速率) | 0.391 |
| seq/s/gpu | 0.3910 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.391 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 3.91 |
| 激活 activations | 7.86 |
| NCCL / 其他       | 4.20 |
| **合计**          | **35.21** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 2557.043 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1202.831 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 248.993 ms |
| MFU(Σ sol_math / 每步实测) | 86.94% |
| MBU(Σ sol_mem / 每步实测)  | 18.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 3.91 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **35.21** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 910.611 | 65.8% | 5 |
| Attention | 293.372 | 21.2% | 5 |
| Elementwise / Norm | 179.566 | 13.0% | 4 |
| **合计** | **1383.549** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 6153.454 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3917.717 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 97.594 ms |
| MFU(Σ sol_math / 每步实测) | 98.51% |
| MBU(Σ sol_mem / 每步实测)  | 2.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 3.91 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.93** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 3373.960 | 84.8% | 5 |
| Attention | 544.126 | 13.7% | 5 |
| Elementwise / Norm | 58.863 | 1.5% | 4 |
| **合计** | **3976.949** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**33**

### 在 max_bs=33 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2539.716 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **415808.0** |
| prefill tokens/s(单 prefill worker) | 415808.0 |
| seq/s(请求速率) | 12.994 |
| seq/s/gpu | 12.9940 |
| tokens/s/gpu(SDK 口径,仅首 token) | 12.994 |

### 在 max_bs=33 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 128.91 |
| 激活 activations | 259.42 |
| NCCL / 其他       | 4.20 |
| **合计**          | **411.78** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=33 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=33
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
| TTFT(单请求 prefill) | 2539.716 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 13.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 962.784 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 474.173 ms |
| MFU(Σ sol_math / 每步实测) | 72.67% |
| MBU(Σ sol_mem / 每步实测)  | 35.79% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 128.91 |
| 激活 activations  | 259.42 |
| NCCL / 其他        | 4.20 |
| **合计**           | **411.78** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 659.134 | 49.8% | 5 |
| Elementwise / Norm | 362.004 | 27.3% | 4 |
| Attention | 303.716 | 22.9% | 5 |
| **合计** | **1324.854** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | gb300 | b200_sxm | b300_sxm | h20_96gb | gb200 | h800_sxm | rtx_pro_6000 | l20 | h100_sxm | ascend_950pr | mi355x | h200_sxm | mi308x | rtx4090 | rtx4090_48gb | rtx_pro_5000 | vera_rubin | rtx5090 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 278 GiB | 180 GiB | 288 GiB | 96 GiB | 185 GiB | 80 GiB | 96 GiB | 48 GiB | 80 GiB | 128 GiB | 288 GiB | 141 GiB | 192 GiB | 24 GiB | 48 GiB | 72 GiB | 288 GiB | 32 GiB | gb300=1.97×, b200_sxm=1.28×, b300_sxm=2.04×, h20_96gb=0.68×, gb200=1.31×, h800_sxm=0.57×, rtx_pro_6000=0.68×, l20=0.34×, h100_sxm=0.57×, ascend_950pr=0.91×, mi355x=2.04×, h200_sxm=1.00×, mi308x=1.36×, rtx4090=0.17×, rtx4090_48gb=0.34×, rtx_pro_5000=0.51×, vera_rubin=2.04×, rtx5090=0.23× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 3.4 TB/s | 1.6 TB/s | 0.9 TB/s | 3.4 TB/s | 1.6 TB/s | 8.0 TB/s | 4.8 TB/s | 5.3 TB/s | 1.0 TB/s | 1.0 TB/s | 1.3 TB/s | 22.0 TB/s | 1.8 TB/s | gb300=1.95×, b200_sxm=1.95×, b300_sxm=1.95×, h20_96gb=1.00×, gb200=1.95×, h800_sxm=0.82×, rtx_pro_6000=0.39×, l20=0.21×, h100_sxm=0.82×, ascend_950pr=0.39×, mi355x=1.95×, h200_sxm=1.17×, mi308x=1.29×, rtx4090=0.25×, rtx4090_48gb=0.25×, rtx_pro_5000=0.33×, vera_rubin=5.37×, rtx5090=0.44× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 468 TFLOPS | 239 TFLOPS | 989 TFLOPS | 425 TFLOPS | 2517 TFLOPS | 989 TFLOPS | 203 TFLOPS | 330 TFLOPS | 330 TFLOPS | 274 TFLOPS | 8750 TFLOPS | 419 TFLOPS | gb300=16.89×, b200_sxm=15.20×, b300_sxm=15.20×, h20_96gb=1.00×, gb200=16.89×, h800_sxm=6.68×, rtx_pro_6000=3.16×, l20=1.61×, h100_sxm=6.68×, ascend_950pr=2.87×, mi355x=17.00×, h200_sxm=6.68×, mi308x=1.37×, rtx4090=2.23×, rtx4090_48gb=2.23×, rtx_pro_5000=1.85×, vera_rubin=59.12×, rtx5090=2.83× |
| FP8 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 1979 TFLOPS | 1000 TFLOPS | 478 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 5033 TFLOPS | 1978 TFLOPS | 406 TFLOPS | 661 TFLOPS | 661 TFLOPS | 549 TFLOPS | 17500 TFLOPS | 838 TFLOPS | gb300=16.89×, b200_sxm=15.20×, b300_sxm=15.20×, h20_96gb=1.00×, gb200=16.89×, h800_sxm=6.69×, rtx_pro_6000=3.38×, l20=1.61×, h100_sxm=6.68×, ascend_950pr=2.70×, mi355x=17.00×, h200_sxm=6.68×, mi308x=1.37×, rtx4090=2.23×, rtx4090_48gb=2.23×, rtx_pro_5000=1.85×, vera_rubin=59.12×, rtx5090=2.83× |
| FP4 TFLOPS | — | 15000 TFLOPS | 9000 TFLOPS | 13125 TFLOPS | — | 10000 TFLOPS | — | 2000 TFLOPS | — | — | 1600 TFLOPS | 10066 TFLOPS | — | — | — | — | 1098 TFLOPS | 50000 TFLOPS | 1678 TFLOPS | gb300=—, b200_sxm=—, b300_sxm=—, h20_96gb=—, gb200=—, h800_sxm=—, rtx_pro_6000=—, l20=—, h100_sxm=—, ascend_950pr=—, mi355x=—, h200_sxm=—, mi308x=—, rtx4090=—, rtx4090_48gb=—, rtx_pro_5000=—, vera_rubin=—, rtx5090=— |
| TDP | 400 W | 1400 W | 1000 W | 1400 W | 500 W | 1200 W | 700 W | 600 W | 275 W | 700 W | 600 W | 750 W | 700 W | 650 W | 450 W | 450 W | 250 W | 1600 W | 575 W | gb300=3.50×, b200_sxm=2.50×, b300_sxm=3.50×, h20_96gb=1.25×, gb200=3.00×, h800_sxm=1.75×, rtx_pro_6000=1.50×, l20=0.69×, h100_sxm=1.75×, ascend_950pr=1.50×, mi355x=1.88×, h200_sxm=1.75×, mi308x=1.62×, rtx4090=1.12×, rtx4090_48gb=1.12×, rtx_pro_5000=0.62×, vera_rubin=4.00×, rtx5090=1.44× |
| SM 架构版本 | 90 | 103 | 100 | 103 | 90 | 100 | 90 | 100 | 89 | 90 | 0 | 0 | 90 | 0 | 89 | 89 | 100 | 110 | 100 | — |
| 每节点 GPU 数 | 8 | 4 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 200 GB/s | 48 GB/s | 25 GB/s | 450 GB/s | 150 GB/s | 538 GB/s | 450 GB/s | 448 GB/s | 28 GB/s | 28 GB/s | 48 GB/s | 1800 GB/s | 48 GB/s | gb300=2.00×, b200_sxm=2.00×, b300_sxm=2.00×, h20_96gb=1.00×, gb200=2.00×, h800_sxm=0.44×, rtx_pro_6000=0.11×, l20=0.06×, h100_sxm=1.00×, ascend_950pr=0.33×, mi355x=1.19×, h200_sxm=1.00×, mi308x=1.00×, rtx4090=0.06×, rtx4090_48gb=0.06×, rtx_pro_5000=0.11×, vera_rubin=4.00×, rtx5090=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 900 GB/s | 100 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 50 GB/s | gb300=18.00×, b200_sxm=2.00×, b300_sxm=2.00×, h20_96gb=1.00×, gb200=18.00×, h800_sxm=1.00×, rtx_pro_6000=1.00×, l20=1.00×, h100_sxm=1.00×, ascend_950pr=1.00×, mi355x=1.00×, h200_sxm=1.00×, mi308x=1.00×, rtx4090=1.00×, rtx4090_48gb=1.00×, rtx_pro_5000=1.00×, vera_rubin=36.00×, rtx5090=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | pcie | nvswitch | fullmesh | fullmesh | nvswitch | fullmesh | pcie | pcie | pcie | nvswitch | pcie | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | gb300=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, h20_96gb=1.00×, gb200=1.00×, h800_sxm=1.00×, rtx_pro_6000=1.00×, l20=0.50×, h100_sxm=1.00×, ascend_950pr=1.00×, mi355x=1.00×, h200_sxm=1.00×, mi308x=1.00×, rtx4090=0.50×, rtx4090_48gb=0.50×, rtx_pro_5000=1.00×, vera_rubin=2.00×, rtx5090=1.00× |

## 端到端对比

| 指标 | h20 | gb300 | b200_sxm | b300_sxm | h20_96gb | gb200 | h800_sxm | rtx_pro_6000 | l20 | h100_sxm | ascend_950pr | mi355x | h200_sxm | mi308x | rtx4090 | rtx4090_48gb | rtx_pro_5000 | vera_rubin | rtx5090 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **5** | **5** | **5** | **1** | **5** | **1** | **1** | **1** | **1** | **1** | **5** | **1** | **1** | **1** | **1** | **1** | **16** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 1 | 5 | 5 | 5 | 1 | 5 | 1 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 1 | 1 | 1 | 16 | 1 | — |
| TTFT | 17747.786 ms | 4188.811 ms | 4990.539 ms | 4641.828 ms | 17747.786 ms | 4521.671 ms | 2781.428 ms | 4523.022 ms | 11477.583 ms | 2782.761 ms | 5577.405 ms | 4494.003 ms | 2739.096 ms | 12944.531 ms | 8375.076 ms | 8375.076 ms | 8046.644 ms | 3935.318 ms | 5303.167 ms | gb300=0.24×, b200_sxm=0.28×, b300_sxm=0.26×, h20_96gb=1.00×, gb200=0.25×, h800_sxm=0.16×, rtx_pro_6000=0.25×, l20=0.65×, h100_sxm=0.16×, ascend_950pr=0.31×, mi355x=0.25×, h200_sxm=0.15×, mi308x=0.73×, rtx4090=0.47×, rtx4090_48gb=0.47×, rtx_pro_5000=0.45×, vera_rubin=0.22×, rtx5090=0.30×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | gb300=—, b200_sxm=—, b300_sxm=—, h20_96gb=—, gb200=—, h800_sxm=—, rtx_pro_6000=—, l20=—, h100_sxm=—, ascend_950pr=—, mi355x=—, h200_sxm=—, mi308x=—, rtx4090=—, rtx4090_48gb=—, rtx_pro_5000=—, vera_rubin=—, rtx5090=—  (越低越好) |
| tokens/s/gpu | 0.056 | 1.194 | 1.002 | 1.077 | 0.056 | 1.106 | 0.360 | 0.221 | 0.087 | 0.359 | 0.179 | 1.113 | 0.365 | 0.077 | 0.119 | 0.119 | 0.124 | 4.066 | 0.189 | gb300=21.32×, b200_sxm=17.89×, b300_sxm=19.23×, h20_96gb=1.00×, gb200=19.75×, h800_sxm=6.43×, rtx_pro_6000=3.95×, l20=1.55×, h100_sxm=6.41×, ascend_950pr=3.20×, mi355x=19.88×, h200_sxm=6.52×, mi308x=1.38×, rtx4090=2.12×, rtx4090_48gb=2.12×, rtx_pro_5000=2.21×, vera_rubin=72.61×, rtx5090=3.38×  (越高越好) |
| Σ sol_math(SDK 口径) | 8923.676 ms | 1309.968 ms | 1825.365 ms | 1476.654 ms | 8923.676 ms | 1642.828 ms | 1334.719 ms | 1642.828 ms | 5525.958 ms | 1335.393 ms | 2053.535 ms | 1632.057 ms | 1335.393 ms | 6505.931 ms | 3996.079 ms | 3996.079 ms | 2992.401 ms | 1228.118 ms | 1958.995 ms | gb300=0.15×, b200_sxm=0.20×, b300_sxm=0.17×, h20_96gb=1.00×, gb200=0.18×, h800_sxm=0.15×, rtx_pro_6000=0.18×, l20=0.62×, h100_sxm=0.15×, ascend_950pr=0.23×, mi355x=0.18×, h200_sxm=0.15×, mi308x=0.73×, rtx4090=0.45×, rtx4090_48gb=0.45×, rtx_pro_5000=0.34×, vera_rubin=0.14×, rtx5090=0.22×  (越低越好) |
| Σ sol_mem(SDK 口径) | 187.198 ms | 396.809 ms | 396.809 ms | 396.809 ms | 187.198 ms | 396.809 ms | 229.108 ms | 407.127 ms | 888.325 ms | 229.108 ms | 406.364 ms | 396.809 ms | 159.898 ms | 144.814 ms | 761.421 ms | 761.421 ms | 483.766 ms | 459.831 ms | 361.212 ms | gb300=2.12×, b200_sxm=2.12×, b300_sxm=2.12×, h20_96gb=1.00×, gb200=2.12×, h800_sxm=1.22×, rtx_pro_6000=2.17×, l20=4.75×, h100_sxm=1.22×, ascend_950pr=2.17×, mi355x=2.12×, h200_sxm=0.85×, mi308x=0.77×, rtx4090=4.07×, rtx4090_48gb=4.07×, rtx_pro_5000=2.58×, vera_rubin=2.46×, rtx5090=1.93×  (越低越好) |
| MFU | 98.69 % | 81.27 % | 85.81 % | 83.03 % | 98.69 % | 84.48 % | 90.23 % | 84.42 % | 90.79 % | 90.23 % | 87.16 % | 84.39 % | 92.98 % | 98.62 % | 89.27 % | 89.27 % | 89.25 % | 77.77 % | 87.93 % | gb300=0.82×, b200_sxm=0.87×, b300_sxm=0.84×, h20_96gb=1.00×, gb200=0.86×, h800_sxm=0.91×, rtx_pro_6000=0.86×, l20=0.92×, h100_sxm=0.91×, ascend_950pr=0.88×, mi355x=0.86×, h200_sxm=0.94×, mi308x=1.00×, rtx4090=0.90×, rtx4090_48gb=0.90×, rtx_pro_5000=0.90×, vera_rubin=0.79×, rtx5090=0.89×  (越高越好) |
| MBU | 2.07 % | 24.62 % | 18.65 % | 22.31 % | 2.07 % | 20.40 % | 15.49 % | 20.92 % | 14.60 % | 15.48 % | 17.25 % | 20.52 % | 11.13 % | 2.20 % | 17.01 % | 17.01 % | 14.43 % | 29.12 % | 16.21 % | gb300=11.89×, b200_sxm=9.01×, b300_sxm=10.78×, h20_96gb=1.00×, gb200=9.86×, h800_sxm=7.48×, rtx_pro_6000=10.10×, l20=7.05×, h100_sxm=7.48×, ascend_950pr=8.33×, mi355x=9.91×, h200_sxm=5.38×, mi308x=1.06×, rtx4090=8.22×, rtx4090_48gb=8.22×, rtx_pro_5000=6.97×, vera_rubin=14.06×, rtx5090=7.83×  (越高越好) |
| 显存合计 / 容量 | 59.7 / 141 GiB (✅) | 141.1 / 278 GiB (✅) | 141.1 / 180 GiB (✅) | 141.1 / 288 GiB (✅) | 59.7 / 96 GiB (✅) | 141.1 / 185 GiB (✅) | 59.7 / 80 GiB (✅) | 47.0 / 96 GiB (✅) | 59.7 / 48 GiB (❌ OOM) | 59.7 / 80 GiB (✅) | 47.0 / 128 GiB (✅) | 141.1 / 288 GiB (✅) | 59.7 / 141 GiB (✅) | 59.7 / 192 GiB (✅) | 59.7 / 24 GiB (❌ OOM) | 59.7 / 48 GiB (❌ OOM) | 47.0 / 72 GiB (✅) | 400.0 / 288 GiB (✅) | 47.0 / 32 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | h20 | gb300 | b200_sxm | b300_sxm | h20_96gb | gb200 | h800_sxm | rtx_pro_6000 | l20 | h100_sxm | ascend_950pr | mi355x | h200_sxm | mi308x | rtx4090 | rtx4090_48gb | rtx_pro_5000 | vera_rubin | rtx5090 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | max_bs=5  TPOT=4188.81ms  tok/s/gpu=76416.0 | max_bs=5  TPOT=4990.54ms  tok/s/gpu=64128.0 | max_bs=5  TPOT=4641.83ms  tok/s/gpu=68928.0 | — | — | — | max_bs=5  TPOT=4521.67ms  tok/s/gpu=70784.0 | max_bs=1  TPOT=2781.43ms  tok/s/gpu=23040.0 | max_bs=1  TPOT=4523.02ms  tok/s/gpu=14144.0 | — | max_bs=1  TPOT=2782.76ms  tok/s/gpu=22976.0 | — | max_bs=5  TPOT=4494.00ms  tok/s/gpu=71232.0 | max_bs=1  TPOT=2739.10ms  tok/s/gpu=23360.0 | — | — | — | — | max_bs=16  TPOT=3935.32ms  tok/s/gpu=260224.0 | — |

## 大类耗时对比

| 算子大类 | h20 | gb300 | b200_sxm | b300_sxm | h20_96gb | gb200 | h800_sxm | rtx_pro_6000 | l20 | h100_sxm | ascend_950pr | mi355x | h200_sxm | mi308x | rtx4090 | rtx4090_48gb | rtx_pro_5000 | vera_rubin | rtx5090 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GEMM | 6747.541 ms | 665.915 ms | 1109.728 ms | 761.017 ms | 6747.541 ms | 998.775 ms | 1009.641 ms | 999.554 ms | 4179.960 ms | 1010.151 ms | 1249.197 ms | 992.227 ms | 1010.011 ms | 4919.406 ms | 3022.966 ms | 3022.966 ms | 1820.065 ms | 639.162 ms | 1191.067 ms | -6081.626 ms | 0.10× |
| Attention | 2176.504 ms | 644.245 ms | 715.828 ms | 715.828 ms | 2176.504 ms | 644.245 ms | 325.541 ms | 644.245 ms | 1347.794 ms | 325.705 ms | 805.307 ms | 640.021 ms | 325.705 ms | 1586.811 ms | 974.653 ms | 974.653 ms | 1173.489 ms | 589.024 ms | 768.789 ms | -1532.259 ms | 0.30× |
| Elementwise / Norm | 117.725 ms | 301.670 ms | 301.670 ms | 301.670 ms | 117.725 ms | 301.670 ms | 144.081 ms | 302.237 ms | 558.649 ms | 144.081 ms | 301.670 ms | 301.670 ms | 100.557 ms | 91.070 ms | 478.842 ms | 478.842 ms | 359.131 ms | 351.035 ms | 268.151 ms | +183.945 ms | 2.56× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.1**,`gb300` = **1.2**,后者高 **21.32×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `gb300` ms(占比) |
|---|---|---|
| GEMM | 6747.541  (74.6%) | 665.915  (41.3%) |
| Attention | 2176.504  (24.1%) | 644.245  (40.0%) |
| Elementwise / Norm | 117.725  (1.3%) | 301.670  (18.7%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **GEMM**(`h20` 耗 **6747.54 ms**,占 75%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`gb300` = 5.000e+15(差 **16.89×**)。  若 `h20` 拥有 `gb300` 的 tc_flops,这段延时会降到 ≈ 399.45 ms(省 6348.09 ms),TTFT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **2176.50 ms**,占 24%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`gb300` = 5.000e+15(差 **16.89×**)。  若 `h20` 拥有 `gb300` 的 tc_flops,这段延时会降到 ≈ 128.85 ms(省 2047.65 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 17747.786 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8923.676 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 187.198 ms |
| MFU(Σ sol_math / 每步实测) | 98.69% |
| MBU(Σ sol_mem / 每步实测)  | 2.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.70** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 6747.541 | 74.6% | 5 |
| Attention | 2176.504 | 24.1% | 5 |
| Elementwise / Norm | 117.725 | 1.3% | 4 |
| **合计** | **9041.770** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4188.811 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **76416.0** |
| prefill tokens/s(单 prefill worker) | 76416.0 |
| seq/s(请求速率) | 1.194 |
| seq/s/gpu | 1.1940 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.194 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 39.06 |
| 激活 activations | 78.61 |
| NCCL / 其他       | 4.20 |
| **合计**          | **141.12** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=5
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
| TTFT(单请求 prefill) | 4188.811 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1309.968 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 396.809 ms |
| MFU(Σ sol_math / 每步实测) | 81.27% |
| MBU(Σ sol_mem / 每步实测)  | 24.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 39.06 |
| 激活 activations  | 78.61 |
| NCCL / 其他        | 4.20 |
| **合计**           | **141.12** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 665.915 | 41.3% | 5 |
| Attention | 644.245 | 40.0% | 5 |
| Elementwise / Norm | 301.670 | 18.7% | 4 |
| **合计** | **1611.830** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4990.539 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **64128.0** |
| prefill tokens/s(单 prefill worker) | 64128.0 |
| seq/s(请求速率) | 1.002 |
| seq/s/gpu | 1.0020 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.002 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 39.06 |
| 激活 activations | 78.61 |
| NCCL / 其他       | 4.20 |
| **合计**          | **141.12** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=5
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
| TTFT(单请求 prefill) | 4990.539 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1825.365 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 396.809 ms |
| MFU(Σ sol_math / 每步实测) | 85.81% |
| MBU(Σ sol_mem / 每步实测)  | 18.65% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 39.06 |
| 激活 activations  | 78.61 |
| NCCL / 其他        | 4.20 |
| **合计**           | **141.12** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1109.728 | 52.2% | 5 |
| Attention | 715.828 | 33.7% | 5 |
| Elementwise / Norm | 301.670 | 14.2% | 4 |
| **合计** | **2127.226** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4641.828 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **68928.0** |
| prefill tokens/s(单 prefill worker) | 68928.0 |
| seq/s(请求速率) | 1.077 |
| seq/s/gpu | 1.0770 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.077 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 39.06 |
| 激活 activations | 78.61 |
| NCCL / 其他       | 4.20 |
| **合计**          | **141.12** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=5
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
| TTFT(单请求 prefill) | 4641.828 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1476.654 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 396.809 ms |
| MFU(Σ sol_math / 每步实测) | 83.03% |
| MBU(Σ sol_mem / 每步实测)  | 22.31% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 39.06 |
| 激活 activations  | 78.61 |
| NCCL / 其他        | 4.20 |
| **合计**           | **141.12** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 761.017 | 42.8% | 5 |
| Attention | 715.828 | 40.2% | 5 |
| Elementwise / Norm | 301.670 | 17.0% | 4 |
| **合计** | **1778.516** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 17747.786 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8923.676 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 187.198 ms |
| MFU(Σ sol_math / 每步实测) | 98.69% |
| MBU(Σ sol_mem / 每步实测)  | 2.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.70** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 6747.541 | 74.6% | 5 |
| Attention | 2176.504 | 24.1% | 5 |
| Elementwise / Norm | 117.725 | 1.3% | 4 |
| **合计** | **9041.770** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4521.671 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **70784.0** |
| prefill tokens/s(单 prefill worker) | 70784.0 |
| seq/s(请求速率) | 1.106 |
| seq/s/gpu | 1.1060 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.106 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 39.06 |
| 激活 activations | 78.61 |
| NCCL / 其他       | 4.20 |
| **合计**          | **141.12** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=5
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
| TTFT(单请求 prefill) | 4521.671 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1642.828 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 396.809 ms |
| MFU(Σ sol_math / 每步实测) | 84.48% |
| MBU(Σ sol_mem / 每步实测)  | 20.40% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 39.06 |
| 激活 activations  | 78.61 |
| NCCL / 其他        | 4.20 |
| **合计**           | **141.12** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 998.775 | 51.4% | 5 |
| Attention | 644.245 | 33.1% | 5 |
| Elementwise / Norm | 301.670 | 15.5% | 4 |
| **合计** | **1944.690** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2781.428 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **23040.0** |
| prefill tokens/s(单 prefill worker) | 23040.0 |
| seq/s(请求速率) | 0.360 |
| seq/s/gpu | 0.3600 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.360 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 7.81 |
| 激活 activations | 15.72 |
| NCCL / 其他       | 4.20 |
| **合计**          | **59.70** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 2781.428 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1334.719 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 229.108 ms |
| MFU(Σ sol_math / 每步实测) | 90.23% |
| MBU(Σ sol_mem / 每步实测)  | 15.49% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.70** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1009.641 | 68.3% | 5 |
| Attention | 325.541 | 22.0% | 5 |
| Elementwise / Norm | 144.081 | 9.7% | 4 |
| **合计** | **1479.263** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4523.022 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **14144.0** |
| prefill tokens/s(单 prefill worker) | 14144.0 |
| seq/s(请求速率) | 0.221 |
| seq/s/gpu | 0.2210 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.221 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 7.81 |
| 激活 activations | 15.72 |
| NCCL / 其他       | 4.20 |
| **合计**          | **46.98** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 4523.022 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1642.828 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 407.127 ms |
| MFU(Σ sol_math / 每步实测) | 84.42% |
| MBU(Σ sol_mem / 每步实测)  | 20.92% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **46.98** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 999.554 | 51.4% | 5 |
| Attention | 644.245 | 33.1% | 5 |
| Elementwise / Norm | 302.237 | 15.5% | 4 |
| **合计** | **1946.037** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 11477.583 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5525.958 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 888.325 ms |
| MFU(Σ sol_math / 每步实测) | 90.79% |
| MBU(Σ sol_mem / 每步实测)  | 14.60% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.70** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 4179.960 | 68.7% | 5 |
| Attention | 1347.794 | 22.1% | 5 |
| Elementwise / Norm | 558.649 | 9.2% | 4 |
| **合计** | **6086.402** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2782.761 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **22976.0** |
| prefill tokens/s(单 prefill worker) | 22976.0 |
| seq/s(请求速率) | 0.359 |
| seq/s/gpu | 0.3590 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.359 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 7.81 |
| 激活 activations | 15.72 |
| NCCL / 其他       | 4.20 |
| **合计**          | **59.70** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 2782.761 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1335.393 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 229.108 ms |
| MFU(Σ sol_math / 每步实测) | 90.23% |
| MBU(Σ sol_mem / 每步实测)  | 15.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.70** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1010.151 | 68.3% | 5 |
| Attention | 325.705 | 22.0% | 5 |
| Elementwise / Norm | 144.081 | 9.7% | 4 |
| **合计** | **1479.938** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 5577.405 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2053.535 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 406.364 ms |
| MFU(Σ sol_math / 每步实测) | 87.16% |
| MBU(Σ sol_mem / 每步实测)  | 17.25% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **46.98** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1249.197 | 53.0% | 5 |
| Attention | 805.307 | 34.2% | 5 |
| Elementwise / Norm | 301.670 | 12.8% | 4 |
| **合计** | **2356.175** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4494.003 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **71232.0** |
| prefill tokens/s(单 prefill worker) | 71232.0 |
| seq/s(请求速率) | 1.113 |
| seq/s/gpu | 1.1130 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.113 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 39.06 |
| 激活 activations | 78.61 |
| NCCL / 其他       | 4.20 |
| **合计**          | **141.12** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 4494.003 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1632.057 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 396.809 ms |
| MFU(Σ sol_math / 每步实测) | 84.39% |
| MBU(Σ sol_mem / 每步实测)  | 20.52% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 39.06 |
| 激活 activations  | 78.61 |
| NCCL / 其他        | 4.20 |
| **合计**           | **141.12** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 992.227 | 51.3% | 5 |
| Attention | 640.021 | 33.1% | 5 |
| Elementwise / Norm | 301.670 | 15.6% | 4 |
| **合计** | **1933.919** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2739.096 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **23360.0** |
| prefill tokens/s(单 prefill worker) | 23360.0 |
| seq/s(请求速率) | 0.365 |
| seq/s/gpu | 0.3650 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.365 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 7.81 |
| 激活 activations | 15.72 |
| NCCL / 其他       | 4.20 |
| **合计**          | **59.70** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 2739.096 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1335.393 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 159.898 ms |
| MFU(Σ sol_math / 每步实测) | 92.98% |
| MBU(Σ sol_mem / 每步实测)  | 11.13% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.70** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1010.011 | 70.3% | 5 |
| Attention | 325.705 | 22.7% | 5 |
| Elementwise / Norm | 100.557 | 7.0% | 4 |
| **合计** | **1436.273** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 12944.531 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6505.931 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 144.814 ms |
| MFU(Σ sol_math / 每步实测) | 98.62% |
| MBU(Σ sol_mem / 每步实测)  | 2.20% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.70** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 4919.406 | 74.6% | 5 |
| Attention | 1586.811 | 24.1% | 5 |
| Elementwise / Norm | 91.070 | 1.4% | 4 |
| **合计** | **6597.287** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 8375.076 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3996.079 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 761.421 ms |
| MFU(Σ sol_math / 每步实测) | 89.27% |
| MBU(Σ sol_mem / 每步实测)  | 17.01% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.70** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 3022.966 | 67.5% | 5 |
| Attention | 974.653 | 21.8% | 5 |
| Elementwise / Norm | 478.842 | 10.7% | 4 |
| **合计** | **4476.460** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 8375.076 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3996.079 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 761.421 ms |
| MFU(Σ sol_math / 每步实测) | 89.27% |
| MBU(Σ sol_mem / 每步实测)  | 17.01% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.70** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 3022.966 | 67.5% | 5 |
| Attention | 974.653 | 21.8% | 5 |
| Elementwise / Norm | 478.842 | 10.7% | 4 |
| **合计** | **4476.460** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 8046.644 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2992.401 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 483.766 ms |
| MFU(Σ sol_math / 每步实测) | 89.25% |
| MBU(Σ sol_mem / 每步实测)  | 14.43% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **46.98** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1820.065 | 54.3% | 5 |
| Attention | 1173.489 | 35.0% | 5 |
| Elementwise / Norm | 359.131 | 10.7% | 4 |
| **合计** | **3352.685** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**16**

### 在 max_bs=16 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3935.318 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **260224.0** |
| prefill tokens/s(单 prefill worker) | 260224.0 |
| seq/s(请求速率) | 4.066 |
| seq/s/gpu | 4.0660 |
| tokens/s/gpu(SDK 口径,仅首 token) | 4.066 |

### 在 max_bs=16 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 125.00 |
| 激活 activations | 251.56 |
| NCCL / 其他       | 4.20 |
| **合计**          | **400.01** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=16 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=16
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
| TTFT(单请求 prefill) | 3935.318 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 4.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1228.118 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 459.831 ms |
| MFU(Σ sol_math / 每步实测) | 77.77% |
| MBU(Σ sol_mem / 每步实测)  | 29.12% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 125.00 |
| 激活 activations  | 251.56 |
| NCCL / 其他        | 4.20 |
| **合计**           | **400.01** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 639.162 | 40.5% | 5 |
| Attention | 589.024 | 37.3% | 5 |
| Elementwise / Norm | 351.035 | 22.2% | 4 |
| **合计** | **1579.221** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 5303.167 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1958.995 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 361.212 ms |
| MFU(Σ sol_math / 每步实测) | 87.93% |
| MBU(Σ sol_mem / 每步实测)  | 16.21% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **46.98** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1191.067 | 53.5% | 5 |
| Attention | 768.789 | 34.5% | 5 |
| Elementwise / Norm | 268.151 | 12.0% | 4 |
| **合计** | **2228.008** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20_96gb | b200_sxm | h20 | h100_sxm | gb200 | ascend_950pr | rtx_pro_5000 | rtx5090 | l20 | h200_sxm | b300_sxm | rtx4090 | gb300 | mi355x | vera_rubin | h800_sxm | rtx_pro_6000 | mi308x | rtx4090_48gb | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 96 GiB | 180 GiB | 141 GiB | 80 GiB | 185 GiB | 128 GiB | 72 GiB | 32 GiB | 48 GiB | 141 GiB | 288 GiB | 24 GiB | 278 GiB | 288 GiB | 288 GiB | 80 GiB | 96 GiB | 192 GiB | 48 GiB | b200_sxm=1.88×, h20=1.47×, h100_sxm=0.83×, gb200=1.93×, ascend_950pr=1.33×, rtx_pro_5000=0.75×, rtx5090=0.33×, l20=0.50×, h200_sxm=1.47×, b300_sxm=3.00×, rtx4090=0.25×, gb300=2.89×, mi355x=3.00×, vera_rubin=3.00×, h800_sxm=0.83×, rtx_pro_6000=1.00×, mi308x=2.00×, rtx4090_48gb=0.50× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 4.1 TB/s | 3.4 TB/s | 8.0 TB/s | 1.6 TB/s | 1.3 TB/s | 1.8 TB/s | 0.9 TB/s | 4.8 TB/s | 8.0 TB/s | 1.0 TB/s | 8.0 TB/s | 8.0 TB/s | 22.0 TB/s | 3.4 TB/s | 1.6 TB/s | 5.3 TB/s | 1.0 TB/s | b200_sxm=1.95×, h20=1.00×, h100_sxm=0.82×, gb200=1.95×, ascend_950pr=0.39×, rtx_pro_5000=0.33×, rtx5090=0.44×, l20=0.21×, h200_sxm=1.17×, b300_sxm=1.95×, rtx4090=0.25×, gb300=1.95×, mi355x=1.95×, vera_rubin=5.37×, h800_sxm=0.82×, rtx_pro_6000=0.39×, mi308x=1.29×, rtx4090_48gb=0.25× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 425 TFLOPS | 274 TFLOPS | 419 TFLOPS | 239 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 330 TFLOPS | 2500 TFLOPS | 2517 TFLOPS | 8750 TFLOPS | 989 TFLOPS | 468 TFLOPS | 203 TFLOPS | 330 TFLOPS | b200_sxm=15.20×, h20=1.00×, h100_sxm=6.68×, gb200=16.89×, ascend_950pr=2.87×, rtx_pro_5000=1.85×, rtx5090=2.83×, l20=1.61×, h200_sxm=6.68×, b300_sxm=15.20×, rtx4090=2.23×, gb300=16.89×, mi355x=17.00×, vera_rubin=59.12×, h800_sxm=6.68×, rtx_pro_6000=3.16×, mi308x=1.37×, rtx4090_48gb=2.23× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 800 TFLOPS | 549 TFLOPS | 838 TFLOPS | 478 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 661 TFLOPS | 5000 TFLOPS | 5033 TFLOPS | 17500 TFLOPS | 1979 TFLOPS | 1000 TFLOPS | 406 TFLOPS | 661 TFLOPS | b200_sxm=15.20×, h20=1.00×, h100_sxm=6.68×, gb200=16.89×, ascend_950pr=2.70×, rtx_pro_5000=1.85×, rtx5090=2.83×, l20=1.61×, h200_sxm=6.68×, b300_sxm=15.20×, rtx4090=2.23×, gb300=16.89×, mi355x=17.00×, vera_rubin=59.12×, h800_sxm=6.69×, rtx_pro_6000=3.38×, mi308x=1.37×, rtx4090_48gb=2.23× |
| FP4 TFLOPS | — | 9000 TFLOPS | — | — | 10000 TFLOPS | 1600 TFLOPS | 1098 TFLOPS | 1678 TFLOPS | — | — | 13125 TFLOPS | — | 15000 TFLOPS | 10066 TFLOPS | 50000 TFLOPS | — | 2000 TFLOPS | — | — | b200_sxm=—, h20=—, h100_sxm=—, gb200=—, ascend_950pr=—, rtx_pro_5000=—, rtx5090=—, l20=—, h200_sxm=—, b300_sxm=—, rtx4090=—, gb300=—, mi355x=—, vera_rubin=—, h800_sxm=—, rtx_pro_6000=—, mi308x=—, rtx4090_48gb=— |
| TDP | 500 W | 1000 W | 400 W | 700 W | 1200 W | 600 W | 250 W | 575 W | 275 W | 700 W | 1400 W | 450 W | 1400 W | 750 W | 1600 W | 700 W | 600 W | 650 W | 450 W | b200_sxm=2.00×, h20=0.80×, h100_sxm=1.40×, gb200=2.40×, ascend_950pr=1.20×, rtx_pro_5000=0.50×, rtx5090=1.15×, l20=0.55×, h200_sxm=1.40×, b300_sxm=2.80×, rtx4090=0.90×, gb300=2.80×, mi355x=1.50×, vera_rubin=3.20×, h800_sxm=1.40×, rtx_pro_6000=1.20×, mi308x=1.30×, rtx4090_48gb=0.90× |
| SM 架构版本 | 90 | 100 | 90 | 90 | 100 | 0 | 100 | 100 | 89 | 90 | 103 | 89 | 103 | 0 | 110 | 90 | 100 | 0 | 89 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | 8 | 8 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 450 GB/s | 450 GB/s | 900 GB/s | 150 GB/s | 48 GB/s | 48 GB/s | 25 GB/s | 450 GB/s | 900 GB/s | 28 GB/s | 900 GB/s | 538 GB/s | 1800 GB/s | 200 GB/s | 48 GB/s | 448 GB/s | 28 GB/s | b200_sxm=2.00×, h20=1.00×, h100_sxm=1.00×, gb200=2.00×, ascend_950pr=0.33×, rtx_pro_5000=0.11×, rtx5090=0.11×, l20=0.06×, h200_sxm=1.00×, b300_sxm=2.00×, rtx4090=0.06×, gb300=2.00×, mi355x=1.19×, vera_rubin=4.00×, h800_sxm=0.44×, rtx_pro_6000=0.11×, mi308x=1.00×, rtx4090_48gb=0.06× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 1800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | b200_sxm=2.00×, h20=1.00×, h100_sxm=1.00×, gb200=18.00×, ascend_950pr=1.00×, rtx_pro_5000=1.00×, rtx5090=1.00×, l20=1.00×, h200_sxm=1.00×, b300_sxm=2.00×, rtx4090=1.00×, gb300=18.00×, mi355x=1.00×, vera_rubin=36.00×, h800_sxm=1.00×, rtx_pro_6000=1.00×, mi308x=1.00×, rtx4090_48gb=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | pcie | pcie | pcie | nvswitch | nvswitch | pcie | nvswitch | fullmesh | nvswitch | nvswitch | pcie | fullmesh | pcie | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | b200_sxm=2.00×, h20=1.00×, h100_sxm=1.00×, gb200=1.00×, ascend_950pr=1.00×, rtx_pro_5000=1.00×, rtx5090=1.00×, l20=0.50×, h200_sxm=1.00×, b300_sxm=2.00×, rtx4090=0.50×, gb300=1.00×, mi355x=1.00×, vera_rubin=2.00×, h800_sxm=1.00×, rtx_pro_6000=1.00×, mi308x=1.00×, rtx4090_48gb=0.50× |

## 端到端对比

| 指标 | h20_96gb | b200_sxm | h20 | h100_sxm | gb200 | ascend_950pr | rtx_pro_5000 | rtx5090 | l20 | h200_sxm | b300_sxm | rtx4090 | gb300 | mi355x | vera_rubin | h800_sxm | rtx_pro_6000 | mi308x | rtx4090_48gb | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **8** | **64** | **8** | **44** | **64** | **33** | **23** | **8** | **12** | **51** | **64** | **1** | **64** | **64** | **64** | **44** | **40** | **11** | **12** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 64 | 8 | 44 | 64 | 33 | 23 | 8 | 12 | 51 | 64 | 1 | 64 | 64 | 64 | 44 | 40 | 11 | 12 | — |
| TTFT | 4860.943 ms | 1712.826 ms | 4860.943 ms | 4436.284 ms | 1572.047 ms | 4865.242 ms | 4796.825 ms | 1115.878 ms | 4972.620 ms | 4967.872 ms | 1364.116 ms | 310.238 ms | 1239.187 ms | 1563.739 ms | 389.314 ms | 4434.294 ms | 4908.261 ms | 4877.303 ms | 3667.278 ms | b200_sxm=0.35×, h20=1.00×, h100_sxm=0.91×, gb200=0.32×, ascend_950pr=1.00×, rtx_pro_5000=0.99×, rtx5090=0.23×, l20=1.02×, h200_sxm=1.02×, b300_sxm=0.28×, rtx4090=0.06×, gb300=0.25×, mi355x=0.32×, vera_rubin=0.08×, h800_sxm=0.91×, rtx_pro_6000=1.01×, mi308x=1.00×, rtx4090_48gb=0.75×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | b200_sxm=—, h20=—, h100_sxm=—, gb200=—, ascend_950pr=—, rtx_pro_5000=—, rtx5090=—, l20=—, h200_sxm=—, b300_sxm=—, rtx4090=—, gb300=—, mi355x=—, vera_rubin=—, h800_sxm=—, rtx_pro_6000=—, mi308x=—, rtx4090_48gb=—  (越低越好) |
| tokens/s/gpu | 1.646 | 37.365 | 1.646 | 9.918 | 40.711 | 6.783 | 4.795 | 7.169 | 2.413 | 10.266 | 46.917 | 3.223 | 51.647 | 40.928 | 164.392 | 9.923 | 8.150 | 2.255 | 3.272 | b200_sxm=22.70×, h20=1.00×, h100_sxm=6.03×, gb200=24.73×, ascend_950pr=4.12×, rtx_pro_5000=2.91×, rtx5090=4.36×, l20=1.47×, h200_sxm=6.24×, b300_sxm=28.50×, rtx4090=1.96×, gb300=31.38×, mi355x=24.87×, vera_rubin=99.87×, h800_sxm=6.03×, rtx_pro_6000=4.95×, mi308x=1.37×, rtx4090_48gb=1.99×  (越高越好) |
| Σ sol_math(SDK 口径) | 3441.681 ms | 923.462 ms | 3441.681 ms | 2832.688 ms | 831.116 ms | 2678.394 ms | 2720.240 ms | 619.156 ms | 3196.875 ms | 3283.342 ms | 644.494 ms | 192.651 ms | 564.828 ms | 825.667 ms | 168.988 ms | 2831.256 ms | 2597.246 ms | 3450.158 ms | 2311.810 ms | b200_sxm=0.27×, h20=1.00×, h100_sxm=0.82×, gb200=0.24×, ascend_950pr=0.78×, rtx_pro_5000=0.79×, rtx5090=0.18×, l20=0.93×, h200_sxm=0.95×, b300_sxm=0.19×, rtx4090=0.06×, gb300=0.16×, mi355x=0.24×, vera_rubin=0.05×, h800_sxm=0.82×, rtx_pro_6000=0.75×, mi308x=1.00×, rtx4090_48gb=0.67×  (越低越好) |
| Σ sol_mem(SDK 口径) | 97.595 ms | 317.927 ms | 97.595 ms | 612.937 ms | 317.927 ms | 825.442 ms | 689.199 ms | 185.916 ms | 675.727 ms | 494.749 ms | 317.927 ms | 78.060 ms | 317.927 ms | 317.927 ms | 115.610 ms | 612.937 ms | 999.877 ms | 101.492 ms | 579.195 ms | b200_sxm=3.26×, h20=1.00×, h100_sxm=6.28×, gb200=3.26×, ascend_950pr=8.46×, rtx_pro_5000=7.06×, rtx5090=1.90×, l20=6.92×, h200_sxm=5.07×, b300_sxm=3.26×, rtx4090=0.80×, gb300=3.26×, mi355x=3.26×, vera_rubin=1.18×, h800_sxm=6.28×, rtx_pro_6000=10.25×, mi308x=1.04×, rtx4090_48gb=5.93×  (越低越好) |
| MFU | 78.13 % | 62.74 % | 78.13 % | 69.76 % | 61.34 % | 64.22 % | 66.48 % | 64.95 % | 70.28 % | 72.43 % | 57.38 % | 68.20 % | 55.26 % | 61.25 % | 51.90 % | 69.75 % | 61.33 % | 78.05 % | 68.80 % | b200_sxm=0.80×, h20=1.00×, h100_sxm=0.89×, gb200=0.79×, ascend_950pr=0.82×, rtx_pro_5000=0.85×, rtx5090=0.83×, l20=0.90×, h200_sxm=0.93×, b300_sxm=0.73×, rtx4090=0.87×, gb300=0.71×, mi355x=0.78×, vera_rubin=0.66×, h800_sxm=0.89×, rtx_pro_6000=0.78×, mi308x=1.00×, rtx4090_48gb=0.88×  (越高越好) |
| MBU | 2.22 % | 21.60 % | 2.22 % | 15.09 % | 23.46 % | 19.79 % | 16.84 % | 19.50 % | 14.85 % | 10.91 % | 28.31 % | 27.64 % | 31.11 % | 23.58 % | 35.51 % | 15.10 % | 23.61 % | 2.30 % | 17.24 % | b200_sxm=9.75×, h20=1.00×, h100_sxm=6.81×, gb200=10.59×, ascend_950pr=8.93×, rtx_pro_5000=7.60×, rtx5090=8.80×, l20=6.70×, h200_sxm=4.93×, b300_sxm=12.78×, rtx4090=12.47×, gb300=14.04×, mi355x=10.65×, vera_rubin=16.03×, h800_sxm=6.82×, rtx_pro_6000=10.66×, mi308x=1.04×, rtx4090_48gb=7.78×  (越高越好) |
| 显存合计 / 容量 | 47.9 / 96 GiB (✅) | 117.6 / 180 GiB (✅) | 47.9 / 141 GiB (✅) | 100.9 / 80 GiB (✅) | 117.6 / 185 GiB (✅) | 72.0 / 128 GiB (✅) | 57.3 / 72 GiB (✅) | 35.2 / 32 GiB (✅) | 53.8 / 48 GiB (✅) | 111.2 / 141 GiB (✅) | 117.6 / 288 GiB (✅) | 37.6 / 24 GiB (❌ OOM) | 117.6 / 278 GiB (✅) | 117.6 / 288 GiB (✅) | 117.6 / 288 GiB (✅) | 100.9 / 80 GiB (✅) | 82.3 / 96 GiB (✅) | 52.3 / 192 GiB (✅) | 53.8 / 48 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20_96gb | b200_sxm | h20 | h100_sxm | gb200 | ascend_950pr | rtx_pro_5000 | rtx5090 | l20 | h200_sxm | b300_sxm | rtx4090 | gb300 | mi355x | vera_rubin | h800_sxm | rtx_pro_6000 | mi308x | rtx4090_48gb |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | max_bs=8  TPOT=4860.94ms  tok/s/gpu=6584.0 | max_bs=64  TPOT=1712.83ms  tok/s/gpu=149460.0 | max_bs=8  TPOT=4860.94ms  tok/s/gpu=6584.0 | max_bs=44  TPOT=4436.28ms  tok/s/gpu=39672.0 | — | — | max_bs=64  TPOT=1572.05ms  tok/s/gpu=162844.0 | max_bs=33  TPOT=4865.24ms  tok/s/gpu=27132.0 | max_bs=23  TPOT=4796.82ms  tok/s/gpu=19180.0 | max_bs=8  TPOT=1115.88ms  tok/s/gpu=28676.0 | max_bs=12  TPOT=4972.62ms  tok/s/gpu=9652.0 | max_bs=51  TPOT=4967.87ms  tok/s/gpu=41064.0 | max_bs=64  TPOT=1364.12ms  tok/s/gpu=187668.0 | — | max_bs=64  TPOT=1239.19ms  tok/s/gpu=206588.0 | max_bs=64  TPOT=1563.74ms  tok/s/gpu=163712.0 | max_bs=64  TPOT=389.31ms  tok/s/gpu=657568.0 | max_bs=44  TPOT=4434.29ms  tok/s/gpu=39692.0 | max_bs=40  TPOT=4908.26ms  tok/s/gpu=32600.0 | max_bs=11  TPOT=4877.30ms  tok/s/gpu=9020.0 | max_bs=12  TPOT=3667.28ms  tok/s/gpu=13088.0 |

## 大类耗时对比

| 算子大类 | h20_96gb | b200_sxm | h20 | h100_sxm | gb200 | ascend_950pr | rtx_pro_5000 | rtx5090 | l20 | h200_sxm | b300_sxm | rtx4090 | gb300 | mi355x | vera_rubin | h800_sxm | rtx_pro_6000 | mi308x | rtx4090_48gb | 差值(vs h20_96gb) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GEMM | 4217.451 ms | 1109.779 ms | 4217.451 ms | 3471.383 ms | 998.826 ms | 3219.303 ms | 3269.802 ms | 744.959 ms | 3919.280 ms | 4023.379 ms | 761.069 ms | 237.978 ms | 665.966 ms | 992.279 ms | 199.806 ms | 3469.629 ms | 3121.790 ms | 4227.730 ms | 2834.517 ms | -3107.672 ms | 0.26× |
| Elementwise / Norm | 74.157 ms | 302.249 ms | 74.157 ms | 495.859 ms | 302.249 ms | 778.323 ms | 645.893 ms | 168.174 ms | 524.312 ms | 401.235 ms | 302.249 ms | 37.989 ms | 302.249 ms | 302.249 ms | 110.277 ms | 495.859 ms | 945.070 ms | 78.843 ms | 449.493 ms | +228.092 ms | 4.08× |
| Attention | 113.513 ms | 59.806 ms | 113.513 ms | 93.455 ms | 53.841 ms | 173.169 ms | 175.872 ms | 40.195 ms | 105.451 ms | 108.298 ms | 59.806 ms | 6.500 ms | 53.841 ms | 53.489 ms | 15.493 ms | 93.408 ms | 167.926 ms | 113.792 ms | 76.299 ms | -53.707 ms | 0.53× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **1.6**,`b200_sxm` = **37.4**,后者高 **22.70×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TTFT?

| 算子大类 | `h20_96gb` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| GEMM | 4217.451  (95.7%) | 1109.779  (75.4%) |
| Attention | 113.513  (2.6%) | 59.806  (4.1%) |
| Elementwise / Norm | 74.157  (1.7%) | 302.249  (20.5%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **GEMM**(`h20_96gb` 耗 **4217.45 ms**,占 96%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20_96gb` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 277.41 ms(省 3940.04 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**8**

### 在 max_bs=8 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4860.943 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **6584.0** |
| prefill tokens/s(单 prefill worker) | 6584.0 |
| seq/s(请求速率) | 1.646 |
| seq/s/gpu | 1.6460 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.646 |

### 在 max_bs=8 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 3.91 |
| 激活 activations | 7.86 |
| NCCL / 其他       | 4.20 |
| **合计**          | **47.93** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=8 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 4860.943 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3441.681 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 97.595 ms |
| MFU(Σ sol_math / 每步实测) | 78.13% |
| MBU(Σ sol_mem / 每步实测)  | 2.22% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 3.91 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.93** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 4217.451 | 95.7% | 5 |
| Attention | 113.513 | 2.6% | 5 |
| Elementwise / Norm | 74.157 | 1.7% | 4 |
| **合计** | **4405.121** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.754675` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.788166` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00132982` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.788166` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.79681` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 1712.826 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **149460.0** |
| prefill tokens/s(单 prefill worker) | 149460.0 |
| seq/s(请求速率) | 37.365 |
| seq/s/gpu | 37.3650 |
| tokens/s/gpu(SDK 口径,仅首 token) | 37.365 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 31.26 |
| 激活 activations | 62.89 |
| NCCL / 其他       | 4.20 |
| **合计**          | **117.59** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 1712.826 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 37.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 923.462 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 317.927 ms |
| MFU(Σ sol_math / 每步实测) | 62.74% |
| MBU(Σ sol_mem / 每步实测)  | 21.60% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 31.26 |
| 激活 activations  | 62.89 |
| NCCL / 其他        | 4.20 |
| **合计**           | **117.59** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1109.779 | 75.4% | 5 |
| Elementwise / Norm | 302.249 | 20.5% | 4 |
| Attention | 59.806 | 4.1% | 5 |
| **合计** | **1471.835** | 100.0% | 14 |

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
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.79922` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**8**

### 在 max_bs=8 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4860.943 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **6584.0** |
| prefill tokens/s(单 prefill worker) | 6584.0 |
| seq/s(请求速率) | 1.646 |
| seq/s/gpu | 1.6460 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.646 |

### 在 max_bs=8 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 3.91 |
| 激活 activations | 7.86 |
| NCCL / 其他       | 4.20 |
| **合计**          | **47.93** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=8 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 4860.943 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3441.681 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 97.595 ms |
| MFU(Σ sol_math / 每步实测) | 78.13% |
| MBU(Σ sol_mem / 每步实测)  | 2.22% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 3.91 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.93** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 4217.451 | 95.7% | 5 |
| Attention | 113.513 | 2.6% | 5 |
| Elementwise / Norm | 74.157 | 1.7% | 4 |
| **合计** | **4405.121** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.754675` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.788166` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00132982` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.788166` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.79681` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**44**

### 在 max_bs=44 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4436.284 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **39672.0** |
| prefill tokens/s(单 prefill worker) | 39672.0 |
| seq/s(请求速率) | 9.918 |
| seq/s/gpu | 9.9180 |
| tokens/s/gpu(SDK 口径,仅首 token) | 9.918 |

### 在 max_bs=44 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 21.49 |
| 激活 activations | 43.24 |
| NCCL / 其他       | 4.20 |
| **合计**          | **100.89** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=44 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=44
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
| TTFT(单请求 prefill) | 4436.284 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 9.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2832.688 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 612.937 ms |
| MFU(Σ sol_math / 每步实测) | 69.76% |
| MBU(Σ sol_mem / 每步实测)  | 15.09% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 21.49 |
| 激活 activations  | 43.24 |
| NCCL / 其他        | 4.20 |
| **合计**           | **100.89** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 3471.383 | 85.5% | 5 |
| Elementwise / Norm | 495.859 | 12.2% | 4 |
| Attention | 93.455 | 2.3% | 5 |
| **合计** | **4060.696** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792925` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79822` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00162693` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.79822` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799524` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 1572.047 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **162844.0** |
| prefill tokens/s(单 prefill worker) | 162844.0 |
| seq/s(请求速率) | 40.711 |
| seq/s/gpu | 40.7110 |
| tokens/s/gpu(SDK 口径,仅首 token) | 40.711 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 31.26 |
| 激活 activations | 62.89 |
| NCCL / 其他       | 4.20 |
| **合计**          | **117.59** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 1572.047 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 40.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 831.116 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 317.927 ms |
| MFU(Σ sol_math / 每步实测) | 61.34% |
| MBU(Σ sol_mem / 每步实测)  | 23.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 31.26 |
| 激活 activations  | 62.89 |
| NCCL / 其他        | 4.20 |
| **合计**           | **117.59** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 998.826 | 73.7% | 5 |
| Elementwise / Norm | 302.249 | 22.3% | 4 |
| Attention | 53.841 | 4.0% | 5 |
| **合计** | **1354.916** | 100.0% | 14 |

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
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.79922` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**33**

### 在 max_bs=33 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4865.242 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **27132.0** |
| prefill tokens/s(单 prefill worker) | 27132.0 |
| seq/s(请求速率) | 6.783 |
| seq/s/gpu | 6.7830 |
| tokens/s/gpu(SDK 口径,仅首 token) | 6.783 |

### 在 max_bs=33 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 16.12 |
| 激活 activations | 32.43 |
| NCCL / 其他       | 4.20 |
| **合计**          | **71.99** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=33 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=33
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
| TTFT(单请求 prefill) | 4865.242 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 6.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2678.394 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 825.442 ms |
| MFU(Σ sol_math / 每步实测) | 64.22% |
| MBU(Σ sol_mem / 每步实测)  | 19.79% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 16.12 |
| 激活 activations  | 32.43 |
| NCCL / 其他        | 4.20 |
| **合计**           | **71.99** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 3219.303 | 77.2% | 5 |
| Elementwise / Norm | 778.323 | 18.7% | 4 |
| Attention | 173.169 | 4.2% | 5 |
| **合计** | **4170.795** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.79548` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798865` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00339883` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798865` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799697` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**23**

### 在 max_bs=23 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4796.825 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **19180.0** |
| prefill tokens/s(单 prefill worker) | 19180.0 |
| seq/s(请求速率) | 4.795 |
| seq/s/gpu | 4.7950 |
| tokens/s/gpu(SDK 口径,仅首 token) | 4.795 |

### 在 max_bs=23 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 11.23 |
| 激活 activations | 22.60 |
| NCCL / 其他       | 4.20 |
| **合计**          | **57.28** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=23 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=23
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
| TTFT(单请求 prefill) | 4796.825 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 4.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2720.240 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 689.199 ms |
| MFU(Σ sol_math / 每步实测) | 66.48% |
| MBU(Σ sol_mem / 每步实测)  | 16.84% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 11.23 |
| 激活 activations  | 22.60 |
| NCCL / 其他        | 4.20 |
| **合计**           | **57.28** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 3269.802 | 79.9% | 5 |
| Elementwise / Norm | 645.893 | 15.8% | 4 |
| Attention | 175.872 | 4.3% | 5 |
| **合计** | **4091.567** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.794559` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798633` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798633` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799635` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**8**

### 在 max_bs=8 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 1115.878 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **28676.0** |
| prefill tokens/s(单 prefill worker) | 28676.0 |
| seq/s(请求速率) | 7.169 |
| seq/s/gpu | 7.1690 |
| tokens/s/gpu(SDK 口径,仅首 token) | 7.169 |

### 在 max_bs=8 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 3.91 |
| 激活 activations | 7.86 |
| NCCL / 其他       | 4.20 |
| **合计**          | **35.21** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=8 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 1115.878 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 7.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 619.156 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 185.916 ms |
| MFU(Σ sol_math / 每步实测) | 64.95% |
| MBU(Σ sol_mem / 每步实测)  | 19.50% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 3.91 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **35.21** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 744.959 | 78.1% | 5 |
| Elementwise / Norm | 168.174 | 17.6% | 4 |
| Attention | 40.195 | 4.2% | 5 |
| **合计** | **953.327** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.779448` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.794761` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00302261` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.794761` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.798596` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**12**

### 在 max_bs=12 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4972.620 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **9652.0** |
| prefill tokens/s(单 prefill worker) | 9652.0 |
| seq/s(请求速率) | 2.413 |
| seq/s/gpu | 2.4130 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.413 |

### 在 max_bs=12 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 5.86 |
| 激活 activations | 11.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **53.81** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=12 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=12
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
| TTFT(单请求 prefill) | 4972.620 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3196.875 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 675.727 ms |
| MFU(Σ sol_math / 每步实测) | 70.28% |
| MBU(Σ sol_mem / 每步实测)  | 14.85% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 5.86 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **53.81** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 3919.280 | 86.2% | 5 |
| Elementwise / Norm | 524.312 | 11.5% | 4 |
| Attention | 105.451 | 2.3% | 5 |
| **合计** | **4549.043** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.793306` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798316` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00627144` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798316` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.79955` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**51**

### 在 max_bs=51 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4967.872 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **41064.0** |
| prefill tokens/s(单 prefill worker) | 41064.0 |
| seq/s(请求速率) | 10.266 |
| seq/s/gpu | 10.2660 |
| tokens/s/gpu(SDK 口径,仅首 token) | 10.266 |

### 在 max_bs=51 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 24.91 |
| 激活 activations | 50.12 |
| NCCL / 其他       | 4.20 |
| **合计**          | **111.18** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=51 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=51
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
| TTFT(单请求 prefill) | 4967.872 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 10.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3283.342 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 494.749 ms |
| MFU(Σ sol_math / 每步实测) | 72.43% |
| MBU(Σ sol_mem / 每步实测)  | 10.91% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 24.91 |
| 激活 activations  | 50.12 |
| NCCL / 其他        | 4.20 |
| **合计**           | **111.18** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 4023.379 | 88.8% | 5 |
| Elementwise / Norm | 401.235 | 8.9% | 4 |
| Attention | 108.298 | 2.4% | 5 |
| **合计** | **4532.912** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.791273` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.7978` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00113616` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.7978` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799412` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 1364.116 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **187668.0** |
| prefill tokens/s(单 prefill worker) | 187668.0 |
| seq/s(请求速率) | 46.917 |
| seq/s/gpu | 46.9170 |
| tokens/s/gpu(SDK 口径,仅首 token) | 46.917 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 31.26 |
| 激活 activations | 62.89 |
| NCCL / 其他       | 4.20 |
| **合计**          | **117.59** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 1364.116 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 46.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 644.494 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 317.927 ms |
| MFU(Σ sol_math / 每步实测) | 57.38% |
| MBU(Σ sol_mem / 每步实测)  | 28.31% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 31.26 |
| 激活 activations  | 62.89 |
| NCCL / 其他        | 4.20 |
| **合计**           | **117.59** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 761.069 | 67.8% | 5 |
| Elementwise / Norm | 302.249 | 26.9% | 4 |
| Attention | 59.806 | 5.3% | 5 |
| **合计** | **1123.124** | 100.0% | 14 |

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
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.79922` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 310.238 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 192.651 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 78.060 ms |
| MFU(Σ sol_math / 每步实测) | 68.20% |
| MBU(Σ sol_mem / 每步实测)  | 27.64% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 0.49 |
| 激活 activations  | 0.98 |
| NCCL / 其他        | 4.20 |
| **合计**           | **37.63** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 237.978 | 84.3% | 5 |
| Elementwise / Norm | 37.989 | 13.4% | 4 |
| Attention | 6.500 | 2.3% | 5 |
| **合计** | **282.466** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.715484` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.777053` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00538154` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.777053` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.793749` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 1239.187 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **206588.0** |
| prefill tokens/s(单 prefill worker) | 206588.0 |
| seq/s(请求速率) | 51.647 |
| seq/s/gpu | 51.6470 |
| tokens/s/gpu(SDK 口径,仅首 token) | 51.647 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 31.26 |
| 激活 activations | 62.89 |
| NCCL / 其他       | 4.20 |
| **合计**          | **117.59** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 1239.187 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 51.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 564.828 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 317.927 ms |
| MFU(Σ sol_math / 每步实测) | 55.26% |
| MBU(Σ sol_mem / 每步实测)  | 31.11% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 31.26 |
| 激活 activations  | 62.89 |
| NCCL / 其他        | 4.20 |
| **合计**           | **117.59** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 665.966 | 65.2% | 5 |
| Elementwise / Norm | 302.249 | 29.6% | 4 |
| Attention | 53.841 | 5.3% | 5 |
| **合计** | **1022.056** | 100.0% | 14 |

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
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.79922` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 1563.739 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **163712.0** |
| prefill tokens/s(单 prefill worker) | 163712.0 |
| seq/s(请求速率) | 40.928 |
| seq/s/gpu | 40.9280 |
| tokens/s/gpu(SDK 口径,仅首 token) | 40.928 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 31.26 |
| 激活 activations | 62.89 |
| NCCL / 其他       | 4.20 |
| **合计**          | **117.59** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 1563.739 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 40.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 825.667 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 317.927 ms |
| MFU(Σ sol_math / 每步实测) | 61.25% |
| MBU(Σ sol_mem / 每步实测)  | 23.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 31.26 |
| 激活 activations  | 62.89 |
| NCCL / 其他        | 4.20 |
| **合计**           | **117.59** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 992.279 | 73.6% | 5 |
| Elementwise / Norm | 302.249 | 22.4% | 4 |
| Attention | 53.489 | 4.0% | 5 |
| **合计** | **1348.017** | 100.0% | 14 |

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
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.79922` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 389.314 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **657568.0** |
| prefill tokens/s(单 prefill worker) | 657568.0 |
| seq/s(请求速率) | 164.392 |
| seq/s/gpu | 164.3920 |
| tokens/s/gpu(SDK 口径,仅首 token) | 164.392 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 31.26 |
| 激活 activations | 62.89 |
| NCCL / 其他       | 4.20 |
| **合计**          | **117.59** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 389.314 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 164.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 168.988 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 115.610 ms |
| MFU(Σ sol_math / 每步实测) | 51.90% |
| MBU(Σ sol_mem / 每步实测)  | 35.51% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 31.26 |
| 激活 activations  | 62.89 |
| NCCL / 其他        | 4.20 |
| **合计**           | **117.59** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 199.806 | 61.4% | 5 |
| Elementwise / Norm | 110.277 | 33.9% | 4 |
| Attention | 15.493 | 4.8% | 5 |
| **合计** | **325.576** | 100.0% | 14 |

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
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.797857` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**44**

### 在 max_bs=44 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4434.294 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **39692.0** |
| prefill tokens/s(单 prefill worker) | 39692.0 |
| seq/s(请求速率) | 9.923 |
| seq/s/gpu | 9.9230 |
| tokens/s/gpu(SDK 口径,仅首 token) | 9.923 |

### 在 max_bs=44 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 21.49 |
| 激活 activations | 43.24 |
| NCCL / 其他       | 4.20 |
| **合计**          | **100.89** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=44 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=44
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
| TTFT(单请求 prefill) | 4434.294 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 9.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2831.256 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 612.937 ms |
| MFU(Σ sol_math / 每步实测) | 69.75% |
| MBU(Σ sol_mem / 每步实测)  | 15.10% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 21.49 |
| 激活 activations  | 43.24 |
| NCCL / 其他        | 4.20 |
| **合计**           | **100.89** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 3469.629 | 85.5% | 5 |
| Elementwise / Norm | 495.859 | 12.2% | 4 |
| Attention | 93.408 | 2.3% | 5 |
| **合计** | **4058.895** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792925` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79822` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00162693` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.79822` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799524` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**40**

### 在 max_bs=40 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4908.261 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **32600.0** |
| prefill tokens/s(单 prefill worker) | 32600.0 |
| seq/s(请求速率) | 8.150 |
| seq/s/gpu | 8.1500 |
| tokens/s/gpu(SDK 口径,仅首 token) | 8.150 |

### 在 max_bs=40 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 19.54 |
| 激活 activations | 39.31 |
| NCCL / 其他       | 4.20 |
| **合计**          | **82.29** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=40 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=40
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
| TTFT(单请求 prefill) | 4908.261 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 8.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2597.246 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 999.877 ms |
| MFU(Σ sol_math / 每步实测) | 61.33% |
| MBU(Σ sol_mem / 每步实测)  | 23.61% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 19.54 |
| 激活 activations  | 39.31 |
| NCCL / 其他        | 4.20 |
| **合计**           | **82.29** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 3121.790 | 73.7% | 5 |
| Elementwise / Norm | 945.070 | 22.3% | 4 |
| Attention | 167.926 | 4.0% | 5 |
| **合计** | **4234.786** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.796274` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799065` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00340519` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.799065` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799751` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**11**

### 在 max_bs=11 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4877.303 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **9020.0** |
| prefill tokens/s(单 prefill worker) | 9020.0 |
| seq/s(请求速率) | 2.255 |
| seq/s/gpu | 2.2550 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.255 |

### 在 max_bs=11 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 5.37 |
| 激活 activations | 10.81 |
| NCCL / 其他       | 4.20 |
| **合计**          | **52.34** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=11 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=11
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
| TTFT(单请求 prefill) | 4877.303 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3450.158 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 101.492 ms |
| MFU(Σ sol_math / 每步实测) | 78.05% |
| MBU(Σ sol_mem / 每步实测)  | 2.30% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 5.37 |
| 激活 activations  | 10.81 |
| NCCL / 其他        | 4.20 |
| **合计**           | **52.34** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 4227.730 | 95.6% | 5 |
| Attention | 113.792 | 2.6% | 5 |
| Elementwise / Norm | 78.843 | 1.8% | 4 |
| **合计** | **4420.365** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.757244` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.788865` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00102911` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.788865` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.797` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**12**

### 在 max_bs=12 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3667.278 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **13088.0** |
| prefill tokens/s(单 prefill worker) | 13088.0 |
| seq/s(请求速率) | 3.272 |
| seq/s/gpu | 3.2720 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.272 |

### 在 max_bs=12 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 5.86 |
| 激活 activations | 11.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **53.81** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=12 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=1, BS=12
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
| TTFT(单请求 prefill) | 3667.278 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2311.810 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 579.195 ms |
| MFU(Σ sol_math / 每步实测) | 68.80% |
| MBU(Σ sol_mem / 每步实测)  | 17.24% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 5.86 |
| 激活 activations  | 11.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **53.81** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 2834.517 | 84.4% | 5 |
| Elementwise / Norm | 449.493 | 13.4% | 4 |
| Attention | 76.299 | 2.3% | 5 |
| **合计** | **3360.309** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792202` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798036` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00538154` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798036` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799475` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | gb200 | b200_sxm | h20_96gb | gb300 | h800_sxm | h100_sxm | ascend_950pr | rtx4090_48gb | b300_sxm | l20 | rtx4090 | h200_sxm | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | mi355x | mi308x | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 185 GiB | 180 GiB | 96 GiB | 278 GiB | 80 GiB | 80 GiB | 128 GiB | 48 GiB | 288 GiB | 48 GiB | 24 GiB | 141 GiB | 32 GiB | 72 GiB | 96 GiB | 288 GiB | 288 GiB | 192 GiB | gb200=1.31×, b200_sxm=1.28×, h20_96gb=0.68×, gb300=1.97×, h800_sxm=0.57×, h100_sxm=0.57×, ascend_950pr=0.91×, rtx4090_48gb=0.34×, b300_sxm=2.04×, l20=0.34×, rtx4090=0.17×, h200_sxm=1.00×, rtx5090=0.23×, rtx_pro_5000=0.51×, rtx_pro_6000=0.68×, vera_rubin=2.04×, mi355x=2.04×, mi308x=1.36× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 3.4 TB/s | 3.4 TB/s | 1.6 TB/s | 1.0 TB/s | 8.0 TB/s | 0.9 TB/s | 1.0 TB/s | 4.8 TB/s | 1.8 TB/s | 1.3 TB/s | 1.6 TB/s | 22.0 TB/s | 8.0 TB/s | 5.3 TB/s | gb200=1.95×, b200_sxm=1.95×, h20_96gb=1.00×, gb300=1.95×, h800_sxm=0.82×, h100_sxm=0.82×, ascend_950pr=0.39×, rtx4090_48gb=0.25×, b300_sxm=1.95×, l20=0.21×, rtx4090=0.25×, h200_sxm=1.17×, rtx5090=0.44×, rtx_pro_5000=0.33×, rtx_pro_6000=0.39×, vera_rubin=5.37×, mi355x=1.95×, mi308x=1.29× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 989 TFLOPS | 425 TFLOPS | 330 TFLOPS | 2250 TFLOPS | 239 TFLOPS | 330 TFLOPS | 989 TFLOPS | 419 TFLOPS | 274 TFLOPS | 468 TFLOPS | 8750 TFLOPS | 2517 TFLOPS | 203 TFLOPS | gb200=16.89×, b200_sxm=15.20×, h20_96gb=1.00×, gb300=16.89×, h800_sxm=6.68×, h100_sxm=6.68×, ascend_950pr=2.87×, rtx4090_48gb=2.23×, b300_sxm=15.20×, l20=1.61×, rtx4090=2.23×, h200_sxm=6.68×, rtx5090=2.83×, rtx_pro_5000=1.85×, rtx_pro_6000=3.16×, vera_rubin=59.12×, mi355x=17.00×, mi308x=1.37× |
| FP8 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 1979 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 661 TFLOPS | 4500 TFLOPS | 478 TFLOPS | 661 TFLOPS | 1978 TFLOPS | 838 TFLOPS | 549 TFLOPS | 1000 TFLOPS | 17500 TFLOPS | 5033 TFLOPS | 406 TFLOPS | gb200=16.89×, b200_sxm=15.20×, h20_96gb=1.00×, gb300=16.89×, h800_sxm=6.69×, h100_sxm=6.68×, ascend_950pr=2.70×, rtx4090_48gb=2.23×, b300_sxm=15.20×, l20=1.61×, rtx4090=2.23×, h200_sxm=6.68×, rtx5090=2.83×, rtx_pro_5000=1.85×, rtx_pro_6000=3.38×, vera_rubin=59.12×, mi355x=17.00×, mi308x=1.37× |
| FP4 TFLOPS | — | 10000 TFLOPS | 9000 TFLOPS | — | 15000 TFLOPS | — | — | 1600 TFLOPS | — | 13125 TFLOPS | — | — | — | 1678 TFLOPS | 1098 TFLOPS | 2000 TFLOPS | 50000 TFLOPS | 10066 TFLOPS | — | gb200=—, b200_sxm=—, h20_96gb=—, gb300=—, h800_sxm=—, h100_sxm=—, ascend_950pr=—, rtx4090_48gb=—, b300_sxm=—, l20=—, rtx4090=—, h200_sxm=—, rtx5090=—, rtx_pro_5000=—, rtx_pro_6000=—, vera_rubin=—, mi355x=—, mi308x=— |
| TDP | 400 W | 1200 W | 1000 W | 500 W | 1400 W | 700 W | 700 W | 600 W | 450 W | 1400 W | 275 W | 450 W | 700 W | 575 W | 250 W | 600 W | 1600 W | 750 W | 650 W | gb200=3.00×, b200_sxm=2.50×, h20_96gb=1.25×, gb300=3.50×, h800_sxm=1.75×, h100_sxm=1.75×, ascend_950pr=1.50×, rtx4090_48gb=1.12×, b300_sxm=3.50×, l20=0.69×, rtx4090=1.12×, h200_sxm=1.75×, rtx5090=1.44×, rtx_pro_5000=0.62×, rtx_pro_6000=1.50×, vera_rubin=4.00×, mi355x=1.88×, mi308x=1.62× |
| SM 架构版本 | 90 | 100 | 100 | 90 | 103 | 90 | 90 | 0 | 89 | 103 | 89 | 89 | 90 | 100 | 100 | 100 | 110 | 0 | 0 | — |
| 每节点 GPU 数 | 8 | 4 | 8 | 8 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 200 GB/s | 450 GB/s | 150 GB/s | 28 GB/s | 900 GB/s | 25 GB/s | 28 GB/s | 450 GB/s | 48 GB/s | 48 GB/s | 48 GB/s | 1800 GB/s | 538 GB/s | 448 GB/s | gb200=2.00×, b200_sxm=2.00×, h20_96gb=1.00×, gb300=2.00×, h800_sxm=0.44×, h100_sxm=1.00×, ascend_950pr=0.33×, rtx4090_48gb=0.06×, b300_sxm=2.00×, l20=0.06×, rtx4090=0.06×, h200_sxm=1.00×, rtx5090=0.11×, rtx_pro_5000=0.11×, rtx_pro_6000=0.11×, vera_rubin=4.00×, mi355x=1.19×, mi308x=1.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 900 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 50 GB/s | 50 GB/s | gb200=18.00×, b200_sxm=2.00×, h20_96gb=1.00×, gb300=18.00×, h800_sxm=1.00×, h100_sxm=1.00×, ascend_950pr=1.00×, rtx4090_48gb=1.00×, b300_sxm=2.00×, l20=1.00×, rtx4090=1.00×, h200_sxm=1.00×, rtx5090=1.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, vera_rubin=36.00×, mi355x=1.00×, mi308x=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | pcie | nvswitch | pcie | pcie | nvswitch | pcie | pcie | pcie | nvswitch | fullmesh | fullmesh | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | gb200=1.00×, b200_sxm=2.00×, h20_96gb=1.00×, gb300=1.00×, h800_sxm=1.00×, h100_sxm=1.00×, ascend_950pr=1.00×, rtx4090_48gb=0.50×, b300_sxm=2.00×, l20=0.50×, rtx4090=0.50×, h200_sxm=1.00×, rtx5090=1.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, vera_rubin=2.00×, mi355x=1.00×, mi308x=1.00× |

## 端到端对比

| 指标 | h20 | gb200 | b200_sxm | h20_96gb | gb300 | h800_sxm | h100_sxm | ascend_950pr | rtx4090_48gb | b300_sxm | l20 | rtx4090 | h200_sxm | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | mi355x | mi308x | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **11** | **10** | **1** | **12** | **3** | **3** | **1** | **1** | **11** | **1** | **1** | **3** | **1** | **1** | **2** | **33** | **11** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 1 | 11 | 10 | 1 | 12 | 3 | 3 | 1 | 1 | 11 | 1 | 1 | 3 | 1 | 1 | 2 | 33 | 11 | 1 | — |
| TTFT | 8828.527 ms | 4743.992 ms | 4749.979 ms | 8828.527 ms | 4675.669 ms | 4200.685 ms | 4202.670 ms | 2650.741 ms | 4223.243 ms | 4745.164 ms | 5773.783 ms | 4223.243 ms | 4120.885 ms | 2517.314 ms | 3810.609 ms | 4314.714 ms | 3810.500 ms | 4715.629 ms | 6440.702 ms | gb200=0.54×, b200_sxm=0.54×, h20_96gb=1.00×, gb300=0.53×, h800_sxm=0.48×, h100_sxm=0.48×, ascend_950pr=0.30×, rtx4090_48gb=0.48×, b300_sxm=0.54×, l20=0.65×, rtx4090=0.48×, h200_sxm=0.47×, rtx5090=0.29×, rtx_pro_5000=0.43×, rtx_pro_6000=0.49×, vera_rubin=0.43×, mi355x=0.53×, mi308x=0.73×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | gb200=—, b200_sxm=—, h20_96gb=—, gb300=—, h800_sxm=—, h100_sxm=—, ascend_950pr=—, rtx4090_48gb=—, b300_sxm=—, l20=—, rtx4090=—, h200_sxm=—, rtx5090=—, rtx_pro_5000=—, rtx_pro_6000=—, vera_rubin=—, mi355x=—, mi308x=—  (越低越好) |
| tokens/s/gpu | 0.113 | 2.319 | 2.105 | 0.113 | 2.566 | 0.714 | 0.714 | 0.377 | 0.237 | 2.318 | 0.173 | 0.237 | 0.728 | 0.397 | 0.262 | 0.464 | 8.660 | 2.333 | 0.155 | gb200=20.52×, b200_sxm=18.63×, h20_96gb=1.00×, gb300=22.71×, h800_sxm=6.32×, h100_sxm=6.32×, ascend_950pr=3.34×, rtx4090_48gb=2.10×, b300_sxm=20.51×, l20=1.53×, rtx4090=2.10×, h200_sxm=6.44×, rtx5090=3.51×, rtx_pro_5000=2.32×, rtx_pro_6000=4.11×, vera_rubin=76.64×, mi355x=20.65×, mi308x=1.37×  (越高越好) |
| Σ sol_math(SDK 口径) | 3917.717 ms | 1452.780 ms | 1467.454 ms | 3917.717 ms | 1185.418 ms | 1757.925 ms | 1758.813 ms | 825.443 ms | 1754.379 ms | 1230.618 ms | 2426.034 ms | 1754.379 ms | 1758.813 ms | 787.302 ms | 1202.831 ms | 1320.709 ms | 962.784 ms | 1443.254 ms | 2856.267 ms | gb200=0.37×, b200_sxm=0.37×, h20_96gb=1.00×, gb300=0.30×, h800_sxm=0.45×, h100_sxm=0.45×, ascend_950pr=0.21×, rtx4090_48gb=0.45×, b300_sxm=0.31×, l20=0.62×, rtx4090=0.45×, h200_sxm=0.45×, rtx5090=0.20×, rtx_pro_5000=0.31×, rtx_pro_6000=0.34×, vera_rubin=0.25×, mi355x=0.37×, mi308x=0.73×  (越低越好) |
| Σ sol_mem(SDK 口径) | 97.594 ms | 436.251 ms | 396.809 ms | 97.594 ms | 475.693 ms | 338.773 ms | 338.773 ms | 209.154 ms | 396.962 ms | 436.251 ms | 463.122 ms | 396.962 ms | 236.435 ms | 185.914 ms | 248.993 ms | 407.127 ms | 474.173 ms | 436.251 ms | 75.498 ms | gb200=4.47×, b200_sxm=4.07×, h20_96gb=1.00×, gb300=4.87×, h800_sxm=3.47×, h100_sxm=3.47×, ascend_950pr=2.14×, rtx4090_48gb=4.07×, b300_sxm=4.47×, l20=4.75×, rtx4090=4.07×, h200_sxm=2.42×, rtx5090=1.90×, rtx_pro_5000=2.55×, rtx_pro_6000=4.17×, vera_rubin=4.86×, mi355x=4.47×, mi308x=0.77×  (越低越好) |
| MFU | 75.36 % | 61.06 % | 62.14 % | 75.36 % | 56.55 % | 68.39 % | 68.39 % | 63.20 % | 67.57 % | 58.10 % | 68.82 % | 67.57 % | 70.64 % | 63.82 % | 64.93 % | 61.01 % | 53.99 % | 60.99 % | 75.29 % | gb200=0.81×, b200_sxm=0.82×, h20_96gb=1.00×, gb300=0.75×, h800_sxm=0.91×, h100_sxm=0.91×, ascend_950pr=0.84×, rtx4090_48gb=0.90×, b300_sxm=0.77×, l20=0.91×, rtx4090=0.90×, h200_sxm=0.94×, rtx5090=0.85×, rtx_pro_5000=0.86×, rtx_pro_6000=0.81×, vera_rubin=0.72×, mi355x=0.81×, mi308x=1.00×  (越高越好) |
| MBU | 1.88 % | 18.33 % | 16.80 % | 1.88 % | 22.69 % | 13.18 % | 13.17 % | 16.01 % | 15.29 % | 20.60 % | 13.14 % | 15.29 % | 9.50 % | 15.07 % | 13.44 % | 18.81 % | 26.59 % | 18.43 % | 1.99 % | gb200=9.77×, b200_sxm=8.95×, h20_96gb=1.00×, gb300=12.09×, h800_sxm=7.02×, h100_sxm=7.02×, ascend_950pr=8.53×, rtx4090_48gb=8.14×, b300_sxm=10.97×, l20=7.00×, rtx4090=8.14×, h200_sxm=5.06×, rtx5090=8.03×, rtx_pro_5000=7.16×, rtx_pro_6000=10.02×, vera_rubin=14.16×, mi355x=9.82×, mi308x=1.06×  (越高越好) |
| 显存合计 / 容量 | 47.9 / 141 GiB (✅) | 152.9 / 185 GiB (✅) | 141.1 / 180 GiB (✅) | 47.9 / 96 GiB (✅) | 164.7 / 278 GiB (✅) | 71.5 / 80 GiB (✅) | 71.5 / 80 GiB (✅) | 35.2 / 128 GiB (✅) | 47.9 / 48 GiB (✅) | 152.9 / 288 GiB (✅) | 47.9 / 48 GiB (✅) | 47.9 / 24 GiB (❌ OOM) | 71.5 / 141 GiB (✅) | 35.2 / 32 GiB (✅) | 35.2 / 72 GiB (✅) | 47.0 / 96 GiB (✅) | 411.8 / 288 GiB (✅) | 152.9 / 288 GiB (✅) | 47.9 / 192 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | gb200 | b200_sxm | h20_96gb | gb300 | h800_sxm | h100_sxm | ascend_950pr | rtx4090_48gb | b300_sxm | l20 | rtx4090 | h200_sxm | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | mi355x | mi308x |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | max_bs=11  TPOT=4743.99ms  tok/s/gpu=74208.0 | — | max_bs=10  TPOT=4749.98ms  tok/s/gpu=67360.0 | — | max_bs=12  TPOT=4675.67ms  tok/s/gpu=82112.0 | — | — | max_bs=3  TPOT=4200.69ms  tok/s/gpu=22848.0 | max_bs=3  TPOT=4202.67ms  tok/s/gpu=22848.0 | — | max_bs=1  TPOT=2650.74ms  tok/s/gpu=12064.0 | max_bs=1  TPOT=4223.24ms  tok/s/gpu=7584.0 | max_bs=11  TPOT=4745.16ms  tok/s/gpu=74176.0 | — | — | max_bs=3  TPOT=4120.89ms  tok/s/gpu=23296.0 | max_bs=1  TPOT=2517.31ms  tok/s/gpu=12704.0 | max_bs=1  TPOT=3810.61ms  tok/s/gpu=8384.0 | max_bs=2  TPOT=4314.71ms  tok/s/gpu=14848.0 | max_bs=33  TPOT=3810.50ms  tok/s/gpu=277120.0 | max_bs=11  TPOT=4715.63ms  tok/s/gpu=74656.0 | — |

## 大类耗时对比

| 算子大类 | h20 | gb200 | b200_sxm | h20_96gb | gb300 | h800_sxm | h100_sxm | ascend_950pr | rtx4090_48gb | b300_sxm | l20 | rtx4090 | h200_sxm | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | mi355x | mi308x | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GEMM | 4217.450 ms | 1373.291 ms | 1387.160 ms | 4217.450 ms | 998.824 ms | 1892.786 ms | 1893.743 ms | 781.356 ms | 1890.318 ms | 1046.375 ms | 2613.600 ms | 1890.318 ms | 1893.567 ms | 744.957 ms | 1138.264 ms | 1249.443 ms | 823.917 ms | 1364.288 ms | 3074.813 ms | -2844.159 ms | 0.33× |
| Attention | 907.030 ms | 590.712 ms | 596.677 ms | 907.030 ms | 644.399 ms | 407.080 ms | 407.285 ms | 335.698 ms | 406.259 ms | 656.329 ms | 561.735 ms | 406.259 ms | 407.285 ms | 320.483 ms | 489.108 ms | 537.025 ms | 506.346 ms | 586.840 ms | 661.325 ms | -316.319 ms | 0.65× |
| Elementwise / Norm | 74.157 ms | 415.376 ms | 377.667 ms | 74.157 ms | 453.085 ms | 270.732 ms | 270.732 ms | 189.123 ms | 299.855 ms | 415.376 ms | 349.735 ms | 299.855 ms | 189.123 ms | 168.174 ms | 225.036 ms | 378.375 ms | 453.085 ms | 415.376 ms | 57.498 ms | +341.219 ms | 5.60× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.1**,`gb200` = **2.3**,后者高 **20.52×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `gb200` ms(占比) |
|---|---|---|
| GEMM | 4217.450  (81.1%) | 1373.291  (57.7%) |
| Attention | 907.030  (17.4%) | 590.712  (24.8%) |
| Elementwise / Norm | 74.157  (1.4%) | 415.376  (17.5%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **GEMM**(`h20` 耗 **4217.45 ms**,占 81%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`gb200` = 5.000e+15(差 **16.89×**)。  若 `h20` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 249.67 ms(省 3967.78 ms),TTFT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **907.03 ms**,占 17%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`gb200` = 5.000e+15(差 **16.89×**)。  若 `h20` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 53.70 ms(省 853.33 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 8828.527 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3917.717 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 97.594 ms |
| MFU(Σ sol_math / 每步实测) | 75.36% |
| MBU(Σ sol_mem / 每步实测)  | 1.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 3.91 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.93** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 4217.450 | 81.1% | 5 |
| Attention | 907.030 | 17.4% | 5 |
| Elementwise / Norm | 74.157 | 1.4% | 4 |
| **合计** | **5198.638** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.754675` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.788166` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00132982` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.788166` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.79681` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**11**

### 在 max_bs=11 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4743.992 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **74208.0** |
| prefill tokens/s(单 prefill worker) | 74208.0 |
| seq/s(请求速率) | 2.319 |
| seq/s/gpu | 2.3190 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.319 |

### 在 max_bs=11 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 42.97 |
| 激活 activations | 86.47 |
| NCCL / 其他       | 4.20 |
| **合计**          | **152.89** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=11 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 4743.992 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1452.780 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 436.251 ms |
| MFU(Σ sol_math / 每步实测) | 61.06% |
| MBU(Σ sol_mem / 每步实测)  | 18.33% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 42.97 |
| 激活 activations  | 86.47 |
| NCCL / 其他        | 4.20 |
| **合计**           | **152.89** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1373.291 | 57.7% | 5 |
| Attention | 590.712 | 24.8% | 5 |
| Elementwise / Norm | 415.376 | 17.5% | 4 |
| **合计** | **2379.378** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.791567` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797875` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797875` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799432` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**10**

### 在 max_bs=10 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4749.979 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **67360.0** |
| prefill tokens/s(单 prefill worker) | 67360.0 |
| seq/s(请求速率) | 2.105 |
| seq/s/gpu | 2.1050 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.105 |

### 在 max_bs=10 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 39.06 |
| 激活 activations | 78.61 |
| NCCL / 其他       | 4.20 |
| **合计**          | **141.12** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=10 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 4749.979 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1467.454 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 396.809 ms |
| MFU(Σ sol_math / 每步实测) | 62.14% |
| MBU(Σ sol_mem / 每步实测)  | 16.80% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 39.06 |
| 激活 activations  | 78.61 |
| NCCL / 其他        | 4.20 |
| **合计**           | **141.12** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1387.160 | 58.7% | 5 |
| Attention | 596.677 | 25.3% | 5 |
| Elementwise / Norm | 377.667 | 16.0% | 4 |
| **合计** | **2361.504** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.790734` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797663` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797663` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799375` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 8828.527 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3917.717 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 97.594 ms |
| MFU(Σ sol_math / 每步实测) | 75.36% |
| MBU(Σ sol_mem / 每步实测)  | 1.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 3.91 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.93** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 4217.450 | 81.1% | 5 |
| Attention | 907.030 | 17.4% | 5 |
| Elementwise / Norm | 74.157 | 1.4% | 4 |
| **合计** | **5198.638** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.754675` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.788166` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00132982` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.788166` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.79681` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**12**

### 在 max_bs=12 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4675.669 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **82112.0** |
| prefill tokens/s(单 prefill worker) | 82112.0 |
| seq/s(请求速率) | 2.566 |
| seq/s/gpu | 2.5660 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.566 |

### 在 max_bs=12 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 46.88 |
| 激活 activations | 94.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **164.66** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=12 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=12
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
| TTFT(单请求 prefill) | 4675.669 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1185.418 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 475.693 ms |
| MFU(Σ sol_math / 每步实测) | 56.55% |
| MBU(Σ sol_mem / 每步实测)  | 22.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 46.88 |
| 激活 activations  | 94.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **164.66** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 998.824 | 47.6% | 5 |
| Attention | 644.399 | 30.7% | 5 |
| Elementwise / Norm | 453.085 | 21.6% | 4 |
| **合计** | **2096.307** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792263` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798052` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798052` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.79948` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4200.685 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **22848.0** |
| prefill tokens/s(单 prefill worker) | 22848.0 |
| seq/s(请求速率) | 0.714 |
| seq/s/gpu | 0.7140 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.714 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 11.72 |
| 激活 activations | 23.58 |
| NCCL / 其他       | 4.20 |
| **合计**          | **71.46** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 4200.685 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1757.925 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 338.773 ms |
| MFU(Σ sol_math / 每步实测) | 68.39% |
| MBU(Σ sol_mem / 每步实测)  | 13.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 11.72 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **71.46** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1892.786 | 73.6% | 5 |
| Attention | 407.080 | 15.8% | 5 |
| Elementwise / Norm | 270.732 | 10.5% | 4 |
| **合计** | **2570.598** | 100.0% | 14 |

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
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799129` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4202.670 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **22848.0** |
| prefill tokens/s(单 prefill worker) | 22848.0 |
| seq/s(请求速率) | 0.714 |
| seq/s/gpu | 0.7140 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.714 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 11.72 |
| 激活 activations | 23.58 |
| NCCL / 其他       | 4.20 |
| **合计**          | **71.46** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 4202.670 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1758.813 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 338.773 ms |
| MFU(Σ sol_math / 每步实测) | 68.39% |
| MBU(Σ sol_mem / 每步实测)  | 13.17% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 11.72 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **71.46** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1893.743 | 73.6% | 5 |
| Attention | 407.285 | 15.8% | 5 |
| Elementwise / Norm | 270.732 | 10.5% | 4 |
| **合计** | **2571.760** | 100.0% | 14 |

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
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799129` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2650.741 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **12064.0** |
| prefill tokens/s(单 prefill worker) | 12064.0 |
| seq/s(请求速率) | 0.377 |
| seq/s/gpu | 0.3770 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.377 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 3.91 |
| 激活 activations | 7.86 |
| NCCL / 其他       | 4.20 |
| **合计**          | **35.21** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 2650.741 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 825.443 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 209.154 ms |
| MFU(Σ sol_math / 每步实测) | 63.20% |
| MBU(Σ sol_mem / 每步实测)  | 16.01% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 3.91 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **35.21** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 781.356 | 59.8% | 5 |
| Attention | 335.698 | 25.7% | 5 |
| Elementwise / Norm | 189.123 | 14.5% | 4 |
| **合计** | **1306.178** | 100.0% | 14 |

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
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.798752` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4223.243 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **7584.0** |
| prefill tokens/s(单 prefill worker) | 7584.0 |
| seq/s(请求速率) | 0.237 |
| seq/s/gpu | 0.2370 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.237 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 3.91 |
| 激活 activations | 7.86 |
| NCCL / 其他       | 4.20 |
| **合计**          | **47.93** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 4223.243 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1754.379 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 396.962 ms |
| MFU(Σ sol_math / 每步实测) | 67.57% |
| MBU(Σ sol_mem / 每步实测)  | 15.29% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 3.91 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.93** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1890.318 | 72.8% | 5 |
| Attention | 406.259 | 15.6% | 5 |
| Elementwise / Norm | 299.855 | 11.5% | 4 |
| **合计** | **2596.433** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.788359` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797058` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00538154` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797058` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799213` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**11**

### 在 max_bs=11 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4745.164 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **74176.0** |
| prefill tokens/s(单 prefill worker) | 74176.0 |
| seq/s(请求速率) | 2.318 |
| seq/s/gpu | 2.3180 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.318 |

### 在 max_bs=11 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 42.97 |
| 激活 activations | 86.47 |
| NCCL / 其他       | 4.20 |
| **合计**          | **152.89** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=11 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 4745.164 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1230.618 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 436.251 ms |
| MFU(Σ sol_math / 每步实测) | 58.10% |
| MBU(Σ sol_mem / 每步实测)  | 20.60% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 42.97 |
| 激活 activations  | 86.47 |
| NCCL / 其他        | 4.20 |
| **合计**           | **152.89** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1046.375 | 49.4% | 5 |
| Attention | 656.329 | 31.0% | 5 |
| Elementwise / Norm | 415.376 | 19.6% | 4 |
| **合计** | **2118.080** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.791567` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797875` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797875` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799432` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 5773.783 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2426.034 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 463.122 ms |
| MFU(Σ sol_math / 每步实测) | 68.82% |
| MBU(Σ sol_mem / 每步实测)  | 13.14% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 3.91 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.93** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 2613.600 | 74.1% | 5 |
| Attention | 561.735 | 15.9% | 5 |
| Elementwise / Norm | 349.735 | 9.9% | 4 |
| **合计** | **3525.070** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.790002` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797477` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00627144` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797477` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799326` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 4223.243 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1754.379 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 396.962 ms |
| MFU(Σ sol_math / 每步实测) | 67.57% |
| MBU(Σ sol_mem / 每步实测)  | 15.29% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 3.91 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.93** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1890.318 | 72.8% | 5 |
| Attention | 406.259 | 15.6% | 5 |
| Elementwise / Norm | 299.855 | 11.5% | 4 |
| **合计** | **2596.433** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.788359` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797058` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00538154` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797058` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799213` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4120.885 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **23296.0** |
| prefill tokens/s(单 prefill worker) | 23296.0 |
| seq/s(请求速率) | 0.728 |
| seq/s/gpu | 0.7280 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.728 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 11.72 |
| 激活 activations | 23.58 |
| NCCL / 其他       | 4.20 |
| **合计**          | **71.46** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4120.885 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1758.813 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 236.435 ms |
| MFU(Σ sol_math / 每步实测) | 70.64% |
| MBU(Σ sol_mem / 每步实测)  | 9.50% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 11.72 |
| 激活 activations  | 23.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **71.46** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1893.567 | 76.0% | 5 |
| Attention | 407.285 | 16.4% | 5 |
| Elementwise / Norm | 189.123 | 7.6% | 4 |
| **合计** | **2489.976** | 100.0% | 14 |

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
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.798752` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2517.314 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **12704.0** |
| prefill tokens/s(单 prefill worker) | 12704.0 |
| seq/s(请求速率) | 0.397 |
| seq/s/gpu | 0.3970 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.397 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 3.91 |
| 激活 activations | 7.86 |
| NCCL / 其他       | 4.20 |
| **合计**          | **35.21** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 2517.314 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 787.302 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 185.914 ms |
| MFU(Σ sol_math / 每步实测) | 63.82% |
| MBU(Σ sol_mem / 每步实测)  | 15.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 3.91 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **35.21** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 744.957 | 60.4% | 5 |
| Attention | 320.483 | 26.0% | 5 |
| Elementwise / Norm | 168.174 | 13.6% | 4 |
| **合计** | **1233.614** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.779448` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.794761` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00302261` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.794761` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.798596` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3810.609 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **8384.0** |
| prefill tokens/s(单 prefill worker) | 8384.0 |
| seq/s(请求速率) | 0.262 |
| seq/s/gpu | 0.2620 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.262 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 3.91 |
| 激活 activations | 7.86 |
| NCCL / 其他       | 4.20 |
| **合计**          | **35.21** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 3810.609 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1202.831 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 248.993 ms |
| MFU(Σ sol_math / 每步实测) | 64.93% |
| MBU(Σ sol_mem / 每步实测)  | 13.44% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 3.91 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **35.21** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1138.264 | 61.4% | 5 |
| Attention | 489.108 | 26.4% | 5 |
| Elementwise / Norm | 225.036 | 12.1% | 4 |
| **合计** | **1852.408** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.784554` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796082` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796082` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.798951` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4314.714 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **14848.0** |
| prefill tokens/s(单 prefill worker) | 14848.0 |
| seq/s(请求速率) | 0.464 |
| seq/s/gpu | 0.4640 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.464 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 7.81 |
| 激活 activations | 15.72 |
| NCCL / 其他       | 4.20 |
| **合计**          | **46.98** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 4314.714 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1320.709 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 407.127 ms |
| MFU(Σ sol_math / 每步实测) | 61.01% |
| MBU(Σ sol_mem / 每步实测)  | 18.81% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **46.98** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1249.443 | 57.7% | 5 |
| Attention | 537.025 | 24.8% | 5 |
| Elementwise / Norm | 378.375 | 17.5% | 4 |
| **合计** | **2164.843** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.790751` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797667` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00340519` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797667` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799377` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**33**

### 在 max_bs=33 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3810.500 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **277120.0** |
| prefill tokens/s(单 prefill worker) | 277120.0 |
| seq/s(请求速率) | 8.660 |
| seq/s/gpu | 8.6600 |
| tokens/s/gpu(SDK 口径,仅首 token) | 8.660 |

### 在 max_bs=33 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 128.91 |
| 激活 activations | 259.42 |
| NCCL / 其他       | 4.20 |
| **合计**          | **411.78** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=33 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=33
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
| TTFT(单请求 prefill) | 3810.500 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 8.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 962.784 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 474.173 ms |
| MFU(Σ sol_math / 每步实测) | 53.99% |
| MBU(Σ sol_mem / 每步实测)  | 26.59% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 128.91 |
| 激活 activations  | 259.42 |
| NCCL / 其他        | 4.20 |
| **合计**           | **411.78** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 823.917 | 46.2% | 5 |
| Attention | 506.346 | 28.4% | 5 |
| Elementwise / Norm | 453.085 | 25.4% | 4 |
| **合计** | **1783.348** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792263` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798052` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000248165` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798052` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.79948` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**11**

### 在 max_bs=11 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4715.629 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **74656.0** |
| prefill tokens/s(单 prefill worker) | 74656.0 |
| seq/s(请求速率) | 2.333 |
| seq/s/gpu | 2.3330 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.333 |

### 在 max_bs=11 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 42.97 |
| 激活 activations | 86.47 |
| NCCL / 其他       | 4.20 |
| **合计**          | **152.89** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=11 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=1, BS=11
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
| TTFT(单请求 prefill) | 4715.629 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1443.254 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 436.251 ms |
| MFU(Σ sol_math / 每步实测) | 60.99% |
| MBU(Σ sol_mem / 每步实测)  | 18.43% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 42.97 |
| 激活 activations  | 86.47 |
| NCCL / 其他        | 4.20 |
| **合计**           | **152.89** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1364.288 | 57.6% | 5 |
| Attention | 586.840 | 24.8% | 5 |
| Elementwise / Norm | 415.376 | 17.6% | 4 |
| **合计** | **2366.504** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.791567` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797875` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797875` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799432` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 6440.702 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2856.267 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 75.498 ms |
| MFU(Σ sol_math / 每步实测) | 75.29% |
| MBU(Σ sol_mem / 每步实测)  | 1.99% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 3.91 |
| 激活 activations  | 7.86 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.93** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 3074.813 | 81.1% | 5 |
| Attention | 661.325 | 17.4% | 5 |
| Elementwise / Norm | 57.498 | 1.5% | 4 |
| **合计** | **3793.635** | 100.0% | 14 |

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
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.795881` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h800_sxm | mi355x | gb200 | gb300 | h200_sxm | b200_sxm | rtx_pro_6000 | b300_sxm | h100_sxm | rtx4090_48gb | rtx4090 | mi308x | vera_rubin | rtx_pro_5000 | rtx5090 | l20 | ascend_950pr | h20_96gb | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 80 GiB | 288 GiB | 185 GiB | 278 GiB | 141 GiB | 180 GiB | 96 GiB | 288 GiB | 80 GiB | 48 GiB | 24 GiB | 192 GiB | 288 GiB | 72 GiB | 32 GiB | 48 GiB | 128 GiB | 96 GiB | h800_sxm=0.57×, mi355x=2.04×, gb200=1.31×, gb300=1.97×, h200_sxm=1.00×, b200_sxm=1.28×, rtx_pro_6000=0.68×, b300_sxm=2.04×, h100_sxm=0.57×, rtx4090_48gb=0.34×, rtx4090=0.17×, mi308x=1.36×, vera_rubin=2.04×, rtx_pro_5000=0.51×, rtx5090=0.23×, l20=0.34×, ascend_950pr=0.91×, h20_96gb=0.68× |
| HBM 带宽 | 4.1 TB/s | 3.4 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 4.8 TB/s | 8.0 TB/s | 1.6 TB/s | 8.0 TB/s | 3.4 TB/s | 1.0 TB/s | 1.0 TB/s | 5.3 TB/s | 22.0 TB/s | 1.3 TB/s | 1.8 TB/s | 0.9 TB/s | 1.6 TB/s | 4.1 TB/s | h800_sxm=0.82×, mi355x=1.95×, gb200=1.95×, gb300=1.95×, h200_sxm=1.17×, b200_sxm=1.95×, rtx_pro_6000=0.39×, b300_sxm=1.95×, h100_sxm=0.82×, rtx4090_48gb=0.25×, rtx4090=0.25×, mi308x=1.29×, vera_rubin=5.37×, rtx_pro_5000=0.33×, rtx5090=0.44×, l20=0.21×, ascend_950pr=0.39×, h20_96gb=1.00× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 989 TFLOPS | 2517 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 468 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 330 TFLOPS | 330 TFLOPS | 203 TFLOPS | 8750 TFLOPS | 274 TFLOPS | 419 TFLOPS | 239 TFLOPS | 425 TFLOPS | 148 TFLOPS | h800_sxm=6.68×, mi355x=17.00×, gb200=16.89×, gb300=16.89×, h200_sxm=6.68×, b200_sxm=15.20×, rtx_pro_6000=3.16×, b300_sxm=15.20×, h100_sxm=6.68×, rtx4090_48gb=2.23×, rtx4090=2.23×, mi308x=1.37×, vera_rubin=59.12×, rtx_pro_5000=1.85×, rtx5090=2.83×, l20=1.61×, ascend_950pr=2.87×, h20_96gb=1.00× |
| FP8 TFLOPS | 296 TFLOPS | 1979 TFLOPS | 5033 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 1000 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 661 TFLOPS | 661 TFLOPS | 406 TFLOPS | 17500 TFLOPS | 549 TFLOPS | 838 TFLOPS | 478 TFLOPS | 800 TFLOPS | 296 TFLOPS | h800_sxm=6.69×, mi355x=17.00×, gb200=16.89×, gb300=16.89×, h200_sxm=6.68×, b200_sxm=15.20×, rtx_pro_6000=3.38×, b300_sxm=15.20×, h100_sxm=6.68×, rtx4090_48gb=2.23×, rtx4090=2.23×, mi308x=1.37×, vera_rubin=59.12×, rtx_pro_5000=1.85×, rtx5090=2.83×, l20=1.61×, ascend_950pr=2.70×, h20_96gb=1.00× |
| FP4 TFLOPS | — | — | 10066 TFLOPS | 10000 TFLOPS | 15000 TFLOPS | — | 9000 TFLOPS | 2000 TFLOPS | 13125 TFLOPS | — | — | — | — | 50000 TFLOPS | 1098 TFLOPS | 1678 TFLOPS | — | 1600 TFLOPS | — | h800_sxm=—, mi355x=—, gb200=—, gb300=—, h200_sxm=—, b200_sxm=—, rtx_pro_6000=—, b300_sxm=—, h100_sxm=—, rtx4090_48gb=—, rtx4090=—, mi308x=—, vera_rubin=—, rtx_pro_5000=—, rtx5090=—, l20=—, ascend_950pr=—, h20_96gb=— |
| TDP | 400 W | 700 W | 750 W | 1200 W | 1400 W | 700 W | 1000 W | 600 W | 1400 W | 700 W | 450 W | 450 W | 650 W | 1600 W | 250 W | 575 W | 275 W | 600 W | 500 W | h800_sxm=1.75×, mi355x=1.88×, gb200=3.00×, gb300=3.50×, h200_sxm=1.75×, b200_sxm=2.50×, rtx_pro_6000=1.50×, b300_sxm=3.50×, h100_sxm=1.75×, rtx4090_48gb=1.12×, rtx4090=1.12×, mi308x=1.62×, vera_rubin=4.00×, rtx_pro_5000=0.62×, rtx5090=1.44×, l20=0.69×, ascend_950pr=1.50×, h20_96gb=1.25× |
| SM 架构版本 | 90 | 90 | 0 | 100 | 103 | 90 | 100 | 100 | 103 | 90 | 89 | 89 | 0 | 110 | 100 | 100 | 89 | 0 | 90 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 4 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 200 GB/s | 538 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 48 GB/s | 900 GB/s | 450 GB/s | 28 GB/s | 28 GB/s | 448 GB/s | 1800 GB/s | 48 GB/s | 48 GB/s | 25 GB/s | 150 GB/s | 450 GB/s | h800_sxm=0.44×, mi355x=1.19×, gb200=2.00×, gb300=2.00×, h200_sxm=1.00×, b200_sxm=2.00×, rtx_pro_6000=0.11×, b300_sxm=2.00×, h100_sxm=1.00×, rtx4090_48gb=0.06×, rtx4090=0.06×, mi308x=1.00×, vera_rubin=4.00×, rtx_pro_5000=0.11×, rtx5090=0.11×, l20=0.06×, ascend_950pr=0.33×, h20_96gb=1.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | h800_sxm=1.00×, mi355x=1.00×, gb200=18.00×, gb300=18.00×, h200_sxm=1.00×, b200_sxm=2.00×, rtx_pro_6000=1.00×, b300_sxm=2.00×, h100_sxm=1.00×, rtx4090_48gb=1.00×, rtx4090=1.00×, mi308x=1.00×, vera_rubin=36.00×, rtx_pro_5000=1.00×, rtx5090=1.00×, l20=1.00×, ascend_950pr=1.00×, h20_96gb=1.00× |
| 互联拓扑 | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | nvswitch | nvswitch | pcie | nvswitch | nvswitch | pcie | pcie | fullmesh | nvswitch | pcie | pcie | pcie | fullmesh | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | h800_sxm=1.00×, mi355x=1.00×, gb200=1.00×, gb300=1.00×, h200_sxm=1.00×, b200_sxm=2.00×, rtx_pro_6000=1.00×, b300_sxm=2.00×, h100_sxm=1.00×, rtx4090_48gb=0.50×, rtx4090=0.50×, mi308x=1.00×, vera_rubin=2.00×, rtx_pro_5000=1.00×, rtx5090=1.00×, l20=0.50×, ascend_950pr=1.00×, h20_96gb=1.00× |

## 端到端对比

| 指标 | h20 | h800_sxm | mi355x | gb200 | gb300 | h200_sxm | b200_sxm | rtx_pro_6000 | b300_sxm | h100_sxm | rtx4090_48gb | rtx4090 | mi308x | vera_rubin | rtx_pro_5000 | rtx5090 | l20 | ascend_950pr | h20_96gb | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **3** | **3** | **3** | **1** | **3** | **1** | **3** | **1** | **1** | **1** | **1** | **13** | **1** | **1** | **1** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 1 | 1 | 3 | 3 | 3 | 1 | 3 | 1 | 3 | 1 | 1 | 1 | 1 | 13 | 1 | 1 | 1 | 1 | 1 | — |
| TTFT | 26722.229 ms | 4158.108 ms | 4173.740 ms | 4199.771 ms | 3950.126 ms | 4105.536 ms | 4640.900 ms | 6999.068 ms | 4379.367 ms | 4160.118 ms | 12502.484 ms | 12502.484 ms | 19489.633 ms | 4996.983 ms | 12506.185 ms | 8233.716 ms | 17157.995 ms | 8652.591 ms | 26722.229 ms | h800_sxm=0.16×, mi355x=0.16×, gb200=0.16×, gb300=0.15×, h200_sxm=0.15×, b200_sxm=0.17×, rtx_pro_6000=0.26×, b300_sxm=0.16×, h100_sxm=0.16×, rtx4090_48gb=0.47×, rtx4090=0.47×, mi308x=0.73×, vera_rubin=0.19×, rtx_pro_5000=0.47×, rtx5090=0.31×, l20=0.64×, ascend_950pr=0.32×, h20_96gb=1.00×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h800_sxm=—, mi355x=—, gb200=—, gb300=—, h200_sxm=—, b200_sxm=—, rtx_pro_6000=—, b300_sxm=—, h100_sxm=—, rtx4090_48gb=—, rtx4090=—, mi308x=—, vera_rubin=—, rtx_pro_5000=—, rtx5090=—, l20=—, ascend_950pr=—, h20_96gb=—  (越低越好) |
| tokens/s/gpu | 0.037 | 0.240 | 0.719 | 0.714 | 0.759 | 0.244 | 0.646 | 0.143 | 0.685 | 0.240 | 0.080 | 0.080 | 0.051 | 2.602 | 0.080 | 0.121 | 0.058 | 0.116 | 0.037 | h800_sxm=6.49×, mi355x=19.43×, gb200=19.30×, gb300=20.51×, h200_sxm=6.59×, b200_sxm=17.46×, rtx_pro_6000=3.86×, b300_sxm=18.51×, h100_sxm=6.49×, rtx4090_48gb=2.16×, rtx4090=2.16×, mi308x=1.38×, vera_rubin=70.32×, rtx_pro_5000=2.16×, rtx5090=3.27×, l20=1.57×, ascend_950pr=3.14×, h20_96gb=1.00×  (越高越好) |
| Σ sol_math(SDK 口径) | 8923.676 ms | 1334.719 ms | 979.234 ms | 985.697 ms | 785.981 ms | 1335.393 ms | 1095.219 ms | 1642.828 ms | 885.992 ms | 1335.393 ms | 3996.079 ms | 3996.079 ms | 6505.931 ms | 997.846 ms | 2992.401 ms | 1958.995 ms | 5525.958 ms | 2053.535 ms | 8923.676 ms | h800_sxm=0.15×, mi355x=0.11×, gb200=0.11×, gb300=0.09×, h200_sxm=0.15×, b200_sxm=0.12×, rtx_pro_6000=0.18×, b300_sxm=0.10×, h100_sxm=0.15×, rtx4090_48gb=0.45×, rtx4090=0.45×, mi308x=0.73×, vera_rubin=0.11×, rtx_pro_5000=0.34×, rtx5090=0.22×, l20=0.62×, ascend_950pr=0.23×, h20_96gb=1.00×  (越低越好) |
| Σ sol_mem(SDK 口径) | 187.198 ms | 229.108 ms | 239.041 ms | 239.041 ms | 239.041 ms | 159.898 ms | 239.041 ms | 407.127 ms | 239.041 ms | 229.108 ms | 761.421 ms | 761.421 ms | 144.814 ms | 373.775 ms | 483.766 ms | 361.212 ms | 888.325 ms | 406.364 ms | 187.198 ms | h800_sxm=1.22×, mi355x=1.28×, gb200=1.28×, gb300=1.28×, h200_sxm=0.85×, b200_sxm=1.28×, rtx_pro_6000=2.17×, b300_sxm=1.28×, h100_sxm=1.22×, rtx4090_48gb=4.07×, rtx4090=4.07×, mi308x=0.77×, vera_rubin=2.00×, rtx_pro_5000=2.58×, rtx5090=1.93×, l20=4.75×, ascend_950pr=2.17×, h20_96gb=1.00×  (越低越好) |
| MFU | 73.09 % | 67.22 % | 60.77 % | 60.83 % | 57.34 % | 69.13 % | 61.70 % | 60.81 % | 58.53 % | 67.23 % | 66.57 % | 66.57 % | 73.03 % | 55.31 % | 63.93 % | 63.07 % | 67.63 % | 62.58 % | 73.09 % | h800_sxm=0.92×, mi355x=0.83×, gb200=0.83×, gb300=0.78×, h200_sxm=0.95×, b200_sxm=0.84×, rtx_pro_6000=0.83×, b300_sxm=0.80×, h100_sxm=0.92×, rtx4090_48gb=0.91×, rtx4090=0.91×, mi308x=1.00×, vera_rubin=0.76×, rtx_pro_5000=0.87×, rtx5090=0.86×, l20=0.93×, ascend_950pr=0.86×, h20_96gb=1.00×  (越高越好) |
| MBU | 1.53 % | 11.54 % | 14.84 % | 14.75 % | 17.44 % | 8.28 % | 13.47 % | 15.07 % | 15.79 % | 11.53 % | 12.69 % | 12.69 % | 1.63 % | 20.72 % | 10.34 % | 11.63 % | 10.87 % | 12.38 % | 1.53 % | h800_sxm=7.53×, mi355x=9.68×, gb200=9.62×, gb300=11.37×, h200_sxm=5.40×, b200_sxm=8.78×, rtx_pro_6000=9.83×, b300_sxm=10.30×, h100_sxm=7.52×, rtx4090_48gb=8.27×, rtx4090=8.27×, mi308x=1.06×, vera_rubin=13.51×, rtx_pro_5000=6.74×, rtx5090=7.59×, l20=7.09×, ascend_950pr=8.08×, h20_96gb=1.00×  (越高越好) |
| 显存合计 / 容量 | 59.7 / 141 GiB (✅) | 59.7 / 80 GiB (✅) | 94.1 / 288 GiB (✅) | 94.1 / 185 GiB (✅) | 94.1 / 278 GiB (✅) | 59.7 / 141 GiB (✅) | 94.1 / 180 GiB (✅) | 47.0 / 96 GiB (✅) | 94.1 / 288 GiB (✅) | 59.7 / 80 GiB (✅) | 59.7 / 48 GiB (❌ OOM) | 59.7 / 24 GiB (❌ OOM) | 59.7 / 192 GiB (✅) | 329.4 / 288 GiB (✅) | 47.0 / 72 GiB (✅) | 47.0 / 32 GiB (❌ OOM) | 59.7 / 48 GiB (❌ OOM) | 47.0 / 128 GiB (✅) | 59.7 / 96 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h800_sxm | mi355x | gb200 | gb300 | h200_sxm | b200_sxm | rtx_pro_6000 | b300_sxm | h100_sxm | rtx4090_48gb | rtx4090 | mi308x | vera_rubin | rtx_pro_5000 | rtx5090 | l20 | ascend_950pr | h20_96gb |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | — | max_bs=1  TPOT=4158.11ms  tok/s/gpu=15360.0 | max_bs=3  TPOT=4173.74ms  tok/s/gpu=46016.0 | max_bs=3  TPOT=4199.77ms  tok/s/gpu=45696.0 | max_bs=3  TPOT=3950.13ms  tok/s/gpu=48576.0 | max_bs=1  TPOT=4105.54ms  tok/s/gpu=15616.0 | max_bs=3  TPOT=4640.90ms  tok/s/gpu=41344.0 | — | max_bs=3  TPOT=4379.37ms  tok/s/gpu=43840.0 | max_bs=1  TPOT=4160.12ms  tok/s/gpu=15360.0 | — | — | — | max_bs=13  TPOT=4996.98ms  tok/s/gpu=166528.0 | — | — | — | — | — |

## 大类耗时对比

| 算子大类 | h20 | h800_sxm | mi355x | gb200 | gb300 | h200_sxm | b200_sxm | rtx_pro_6000 | b300_sxm | h100_sxm | rtx4090_48gb | rtx4090 | mi308x | vera_rubin | rtx_pro_5000 | rtx5090 | l20 | ascend_950pr | h20_96gb | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GEMM | 8434.426 ms | 1262.051 ms | 744.268 ms | 749.178 ms | 499.533 ms | 1262.513 ms | 832.393 ms | 1249.443 ms | 570.860 ms | 1262.689 ms | 3778.707 ms | 3778.707 ms | 6149.258 ms | 649.166 ms | 2275.081 ms | 1488.834 ms | 5224.950 ms | 1561.497 ms | 8434.426 ms | -7172.375 ms | 0.15× |
| Attention | 3627.660 ms | 542.722 ms | 640.175 ms | 644.399 ms | 644.399 ms | 542.996 ms | 715.982 ms | 1073.896 ms | 715.982 ms | 542.996 ms | 1624.575 ms | 1624.575 ms | 2644.838 ms | 797.790 ms | 1955.968 ms | 1281.469 ms | 2246.476 ms | 1342.331 ms | 3627.660 ms | -3084.938 ms | 0.15× |
| Elementwise / Norm | 147.735 ms | 180.681 ms | 226.832 ms | 226.832 ms | 226.832 ms | 126.275 ms | 226.832 ms | 378.375 ms | 226.832 ms | 180.681 ms | 599.131 ms | 599.131 ms | 114.417 ms | 357.099 ms | 449.493 ms | 335.768 ms | 698.890 ms | 377.667 ms | 147.735 ms | +32.945 ms | 1.22× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.0**,`h800_sxm` = **0.2**,后者高 **6.49×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `h800_sxm` ms(占比) |
|---|---|---|
| GEMM | 8434.426  (69.1%) | 1262.051  (63.6%) |
| Attention | 3627.660  (29.7%) | 542.722  (27.3%) |
| Elementwise / Norm | 147.735  (1.2%) | 180.681  (9.1%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **GEMM**(`h20` 耗 **8434.43 ms**,占 69%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h800_sxm` = 1.979e+15(差 **6.69×**)。  若 `h20` 拥有 `h800_sxm` 的 tc_flops,这段延时会降到 ≈ 1261.54 ms(省 7172.88 ms),TTFT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **3627.66 ms**,占 30%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h800_sxm` = 1.979e+15(差 **6.69×**)。  若 `h20` 拥有 `h800_sxm` 的 tc_flops,这段延时会降到 ≈ 542.59 ms(省 3085.07 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 26722.229 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8923.676 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 187.198 ms |
| MFU(Σ sol_math / 每步实测) | 73.09% |
| MBU(Σ sol_mem / 每步实测)  | 1.53% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.70** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 8434.426 | 69.1% | 5 |
| Attention | 3627.660 | 29.7% | 5 |
| Elementwise / Norm | 147.735 | 1.2% | 4 |
| **合计** | **12209.821** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.776677` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.794039` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00132982` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.794039` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.798402` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4158.108 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **15360.0** |
| prefill tokens/s(单 prefill worker) | 15360.0 |
| seq/s(请求速率) | 0.240 |
| seq/s/gpu | 0.2400 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.240 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 7.81 |
| 激活 activations | 15.72 |
| NCCL / 其他       | 4.20 |
| **合计**          | **59.70** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 4158.108 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1334.719 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 229.108 ms |
| MFU(Σ sol_math / 每步实测) | 67.22% |
| MBU(Σ sol_mem / 每步实测)  | 11.54% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.70** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1262.051 | 63.6% | 5 |
| Attention | 542.722 | 27.3% | 5 |
| Elementwise / Norm | 180.681 | 9.1% | 4 |
| **合计** | **1985.453** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780841` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795123` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00162693` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795123` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.798694` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4173.740 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **46016.0** |
| prefill tokens/s(单 prefill worker) | 46016.0 |
| seq/s(请求速率) | 0.719 |
| seq/s/gpu | 0.7190 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.719 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 23.44 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.05** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 4173.740 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 979.234 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 239.041 ms |
| MFU(Σ sol_math / 每步实测) | 60.77% |
| MBU(Σ sol_mem / 每步实测)  | 14.84% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 23.44 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.05** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 744.268 | 46.2% | 5 |
| Attention | 640.175 | 39.7% | 5 |
| Elementwise / Norm | 226.832 | 14.1% | 4 |
| **合计** | **1611.274** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.784674` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796113` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796113` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.79896` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4199.771 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **45696.0** |
| prefill tokens/s(单 prefill worker) | 45696.0 |
| seq/s(请求速率) | 0.714 |
| seq/s/gpu | 0.7140 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.714 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 23.44 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.05** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 4199.771 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 985.697 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 239.041 ms |
| MFU(Σ sol_math / 每步实测) | 60.83% |
| MBU(Σ sol_mem / 每步实测)  | 14.75% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 23.44 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.05** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 749.178 | 46.2% | 5 |
| Attention | 644.399 | 39.8% | 5 |
| Elementwise / Norm | 226.832 | 14.0% | 4 |
| **合计** | **1620.409** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.784674` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796113` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796113` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.79896` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3950.126 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **48576.0** |
| prefill tokens/s(单 prefill worker) | 48576.0 |
| seq/s(请求速率) | 0.759 |
| seq/s/gpu | 0.7590 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.759 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 23.44 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.05** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 3950.126 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 785.981 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 239.041 ms |
| MFU(Σ sol_math / 每步实测) | 57.34% |
| MBU(Σ sol_mem / 每步实测)  | 17.44% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 23.44 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.05** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 644.399 | 47.0% | 5 |
| GEMM | 499.533 | 36.4% | 5 |
| Elementwise / Norm | 226.832 | 16.5% | 4 |
| **合计** | **1370.764** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.784674` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796113` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796113` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.79896` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4105.536 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **15616.0** |
| prefill tokens/s(单 prefill worker) | 15616.0 |
| seq/s(请求速率) | 0.244 |
| seq/s/gpu | 0.2440 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.244 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 7.81 |
| 激活 activations | 15.72 |
| NCCL / 其他       | 4.20 |
| **合计**          | **59.70** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 4105.536 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1335.393 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 159.898 ms |
| MFU(Σ sol_math / 每步实测) | 69.13% |
| MBU(Σ sol_mem / 每步实测)  | 8.28% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.70** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1262.513 | 65.4% | 5 |
| Attention | 542.996 | 28.1% | 5 |
| Elementwise / Norm | 126.275 | 6.5% | 4 |
| **合计** | **1931.784** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.77283` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79303` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00113616` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.79303` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.798129` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4640.900 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **41344.0** |
| prefill tokens/s(单 prefill worker) | 41344.0 |
| seq/s(请求速率) | 0.646 |
| seq/s/gpu | 0.6460 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.646 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 23.44 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.05** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 4640.900 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1095.219 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 239.041 ms |
| MFU(Σ sol_math / 每步实测) | 61.70% |
| MBU(Σ sol_mem / 每步实测)  | 13.47% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 23.44 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.05** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 832.393 | 46.9% | 5 |
| Attention | 715.982 | 40.3% | 5 |
| Elementwise / Norm | 226.832 | 12.8% | 4 |
| **合计** | **1775.207** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.784674` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796113` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796113` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.79896` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 6999.068 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1642.828 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 407.127 ms |
| MFU(Σ sol_math / 每步实测) | 60.81% |
| MBU(Σ sol_mem / 每步实测)  | 15.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **46.98** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1249.443 | 46.2% | 5 |
| Attention | 1073.896 | 39.7% | 5 |
| Elementwise / Norm | 378.375 | 14.0% | 4 |
| **合计** | **2701.714** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.790751` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797667` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00340519` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797667` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799377` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4379.367 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **43840.0** |
| prefill tokens/s(单 prefill worker) | 43840.0 |
| seq/s(请求速率) | 0.685 |
| seq/s/gpu | 0.6850 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.685 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 23.44 |
| 激活 activations | 47.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.05** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| TTFT(单请求 prefill) | 4379.367 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 885.992 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 239.041 ms |
| MFU(Σ sol_math / 每步实测) | 58.53% |
| MBU(Σ sol_mem / 每步实测)  | 15.79% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 23.44 |
| 激活 activations  | 47.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.05** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 715.982 | 47.3% | 5 |
| GEMM | 570.860 | 37.7% | 5 |
| Elementwise / Norm | 226.832 | 15.0% | 4 |
| **合计** | **1513.674** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.784674` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796113` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000682085` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796113` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.79896` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4160.118 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **15360.0** |
| prefill tokens/s(单 prefill worker) | 15360.0 |
| seq/s(请求速率) | 0.240 |
| seq/s/gpu | 0.2400 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.240 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 7.81 |
| 激活 activations | 15.72 |
| NCCL / 其他       | 4.20 |
| **合计**          | **59.70** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 4160.118 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1335.393 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 229.108 ms |
| MFU(Σ sol_math / 每步实测) | 67.23% |
| MBU(Σ sol_mem / 每步实测)  | 11.53% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.70** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1262.689 | 63.6% | 5 |
| Attention | 542.996 | 27.3% | 5 |
| Elementwise / Norm | 180.681 | 9.1% | 4 |
| **合计** | **1986.365** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780841` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795123` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00162693` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795123` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.798694` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 12502.484 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3996.079 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 761.421 ms |
| MFU(Σ sol_math / 每步实测) | 66.57% |
| MBU(Σ sol_mem / 每步实测)  | 12.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.70** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 3778.707 | 63.0% | 5 |
| Attention | 1624.575 | 27.1% | 5 |
| Elementwise / Norm | 599.131 | 10.0% | 4 |
| **合计** | **6002.413** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.794137` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798526` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00538154` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798526` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799606` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 12502.484 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3996.079 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 761.421 ms |
| MFU(Σ sol_math / 每步实测) | 66.57% |
| MBU(Σ sol_mem / 每步实测)  | 12.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.70** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 3778.707 | 63.0% | 5 |
| Attention | 1624.575 | 27.1% | 5 |
| Elementwise / Norm | 599.131 | 10.0% | 4 |
| **合计** | **6002.413** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.794137` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798526` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00538154` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798526` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799606` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 19489.633 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6505.931 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 144.814 ms |
| MFU(Σ sol_math / 每步实测) | 73.03% |
| MBU(Σ sol_mem / 每步实测)  | 1.63% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.70** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 6149.258 | 69.0% | 5 |
| Attention | 2644.838 | 29.7% | 5 |
| Elementwise / Norm | 114.417 | 1.3% | 4 |
| **合计** | **8908.513** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.770106` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.792311` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00102911` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.792311` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.797935` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**13**

### 在 max_bs=13 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4996.983 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **166528.0** |
| prefill tokens/s(单 prefill worker) | 166528.0 |
| seq/s(请求速率) | 2.602 |
| seq/s/gpu | 2.6020 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.602 |

### 在 max_bs=13 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 101.56 |
| 激活 activations | 204.39 |
| NCCL / 其他       | 4.20 |
| **合计**          | **329.40** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=13 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=1, BS=13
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
| TTFT(单请求 prefill) | 4996.983 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 997.846 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 373.775 ms |
| MFU(Σ sol_math / 每步实测) | 55.31% |
| MBU(Σ sol_mem / 每步实测)  | 20.72% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 101.56 |
| 激活 activations  | 204.39 |
| NCCL / 其他        | 4.20 |
| **合计**           | **329.40** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 797.790 | 44.2% | 5 |
| GEMM | 649.166 | 36.0% | 5 |
| Elementwise / Norm | 357.099 | 19.8% | 4 |
| **合计** | **1804.055** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.790206` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797529` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000248165` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797529` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799339` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 12506.185 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2992.401 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 483.766 ms |
| MFU(Σ sol_math / 每步实测) | 63.93% |
| MBU(Σ sol_mem / 每步实测)  | 10.34% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **46.98** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 2275.081 | 48.6% | 5 |
| Attention | 1955.968 | 41.8% | 5 |
| Elementwise / Norm | 449.493 | 9.6% | 4 |
| **合计** | **4680.542** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792202` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798036` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798036` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799475` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 8233.716 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1958.995 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 361.212 ms |
| MFU(Σ sol_math / 每步实测) | 63.07% |
| MBU(Σ sol_mem / 每步实测)  | 11.63% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **46.98** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1488.834 | 47.9% | 5 |
| Attention | 1281.469 | 41.3% | 5 |
| Elementwise / Norm | 335.768 | 10.8% | 4 |
| **合计** | **3106.071** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.78959` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797372` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00302261` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797372` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799297` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 17157.995 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5525.958 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 888.325 ms |
| MFU(Σ sol_math / 每步实测) | 67.63% |
| MBU(Σ sol_mem / 每步实测)  | 10.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.70** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 5224.950 | 64.0% | 5 |
| Attention | 2246.476 | 27.5% | 5 |
| Elementwise / Norm | 698.890 | 8.6% | 4 |
| **合计** | **8170.316** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.794969` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798736` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00627144` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798736` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799663` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 8652.591 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2053.535 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 406.364 ms |
| MFU(Σ sol_math / 每步实测) | 62.58% |
| MBU(Σ sol_mem / 每步实测)  | 12.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **46.98** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1561.497 | 47.6% | 5 |
| Attention | 1342.331 | 40.9% | 5 |
| Elementwise / Norm | 377.667 | 11.5% | 4 |
| **合计** | **3281.495** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.790734` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797663` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00339883` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797663` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.799375` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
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
| TTFT(单请求 prefill) | 26722.229 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8923.676 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 187.198 ms |
| MFU(Σ sol_math / 每步实测) | 73.09% |
| MBU(Σ sol_mem / 每步实测)  | 1.53% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.81 |
| 激活 activations  | 15.72 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.70** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 8434.426 | 69.1% | 5 |
| Attention | 3627.660 | 29.7% | 5 |
| Elementwise / Norm | 147.735 | 1.2% | 4 |
| **合计** | **12209.821** | 100.0% | 14 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.776677` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.794039` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00132982` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.794039` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.798402` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

