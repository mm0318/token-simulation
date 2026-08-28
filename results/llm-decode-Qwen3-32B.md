# Decode 拆解分析

```bash
python -m tools.decode_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e ppu_m890p ppu_m890l ppu_m530 --model Qwen/Qwen3-32B-FP8 --best-parallel --wordy --quant best --db-mode sol empirical --tpot-slo 50 --isl 4000 32000 64000 --osl 200 --report results/llm-decode-Qwen3-32B.md
```
# 紧凑汇总

> **模型**:Qwen/Qwen3-32B-FP8  **量化**:`nvfp4`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `rtx_pro_6000` | `SOL` | 1/1/1 | 108 | **2175** | 9.4% | 0.77x | 14 | **286** | 2.9% | 0.38x | 7 | **143** | 2.4% | 0.38x |
| `rtx4090` | `SOL` | 1/1/1 | 1 | **30** | 0.3% | 0.01x | 1 | **27** | 0.5% | 0.04x | 1 | **24** | 0.7% | 0.07x |
| `rtx4090_48gb` | `SOL` | 1/1/1 | 22 | **492** | 5.5% | 0.18x | 2 | **49** | 1.0% | 0.07x | 1 | **24** | 0.7% | 0.07x |
| `l20` | `SOL` | 1/1/1 | 18 | **363** | 5.6% | 0.13x | 2 | **42** | 1.2% | 0.06x | 1 | **21** | 0.9% | 0.06x |
| `ppu_m890l` | `SOL` | 1/1/1 | 141 | **4821** | 27.0% | 1.72x | 18 | **643** | 8.5% | 0.86x | 9 | **322** | 7.1% | 0.86x |
| `rtx5090` | `SOL` | 1/1/1 | 16 | **1028** | 5.3% | 0.37x | 2 | **131** | 1.6% | 0.17x | 1 | **65** | 1.3% | 0.17x |
| `ppu_m890p` | `SOL` | 1/1/1 | 234 | **4903** | 25.3% | 1.75x | 30 | **699** | 8.6% | 0.94x | 15 | **351** | 7.1% | 0.94x |
| `h20_96gb` | `SOL` | 1/1/1 | 116 | **2807** | 70.3% | 1.00x | 15 | **639** | 28.7% | 0.86x | 7 | **313** | 21.1% | 0.84x |
| `rtx_pro_5000` | `SOL` | 1/1/1 | 86 | **1724** | 13.5% | 0.61x | 11 | **225** | 4.2% | 0.30x | 5 | **110** | 3.4% | 0.29x |
| `h800_sxm` | `SOL` | 1/1/1 | 85 | **3541** | 13.3% | 1.26x | 11 | **465** | 3.1% | 0.62x | 5 | **224** | 2.3% | 0.60x |
| `ascend_950pr` | `SOL` | 1/1/1 | 109 | **2184** | 11.7% | 0.78x | 14 | **286** | 3.6% | 0.38x | 7 | **143** | 3.0% | 0.38x |
| `mi355x` | `SOL` | 1/1/1 | 515 | **13170** | 11.2% | 4.69x | 67 | **1773** | 3.6% | 2.37x | 33 | **889** | 3.0% | 2.37x |
| `ppu_m530` | `SOL` | 1/1/1 | 78 | **2991** | 26.1% | 1.07x | 10 | **391** | 8.1% | 0.52x | 5 | **196** | 6.7% | 0.52x |
| `mi308x` | `SOL` | 1/1/1 | 188 | **3764** | 68.7% | 1.34x | 39 | **1044** | 34.1% | 1.40x | 19 | **522** | 25.7% | 1.39x |
| `h20` | `SOL` | 1/1/1 | 140 | **2807** | 70.3% | 1.00x | 26 | **747** | 33.5% | 1.00x | 13 | **375** | 25.3% | 1.00x |
| `b300_sxm` | `SOL` | 1/1/1 | 515 | **13406** | 9.9% | 4.78x | 67 | **1773** | 3.6% | 2.37x | 33 | **889** | 3.1% | 2.37x |
| `h100_sxm` | `SOL` | 1/1/1 | 85 | **3541** | 13.3% | 1.26x | 11 | **465** | 3.1% | 0.62x | 5 | **224** | 2.3% | 0.60x |
| `b200_sxm` | `SOL` | 1/1/1 | 305 | **12901** | 12.3% | 4.60x | 39 | **1696** | 3.8% | 2.27x | 19 | **849** | 3.2% | 2.27x |
| `h200_sxm` | `SOL` | 1/1/1 | 204 | **6656** | 24.9% | 2.37x | 26 | **874** | 5.9% | 1.17x | 13 | **439** | 4.4% | 1.17x |
| `gb200` | `SOL` | 1/1/1 | 314 | **12940** | 11.1% | 4.61x | 41 | **1705** | 3.5% | 2.28x | 20 | **853** | 2.9% | 2.28x |
| `gb300` | `SOL` | 1/1/1 | 495 | **13389** | 8.7% | 4.77x | 64 | **1768** | 3.2% | 2.37x | 32 | **887** | 2.8% | 2.37x |
| `b200_sxm` | `EMPIRICAL` | 1/1/1 | 305 | **9710** | 9.3% | 4.43x | 39 | **1274** | 2.9% | 2.21x | 19 | **637** | 2.4% | 2.20x |
| `h20` | `EMPIRICAL` | 1/1/1 | 109 | **2191** | 54.8% | 1.00x | 26 | **577** | 25.9% | 1.00x | 13 | **289** | 19.5% | 1.00x |
| `ascend_950pr` | `EMPIRICAL` | 1/1/1 | 77 | **1550** | 8.3% | 0.71x | 10 | **203** | 2.6% | 0.35x | 5 | **102** | 2.1% | 0.35x |
| `gb300` | `EMPIRICAL` | 1/1/1 | 495 | **10297** | 6.7% | 4.70x | 64 | **1358** | 2.5% | 2.35x | 32 | **682** | 2.2% | 2.35x |
| `h100_sxm` | `EMPIRICAL` | 1/1/1 | 85 | **2695** | 10.1% | 1.23x | 11 | **353** | 2.4% | 0.61x | 5 | **170** | 1.7% | 0.59x |
| `rtx_pro_6000` | `EMPIRICAL` | 1/1/1 | 77 | **1547** | 6.7% | 0.71x | 10 | **203** | 2.1% | 0.35x | 5 | **102** | 1.7% | 0.35x |
| `b300_sxm` | `EMPIRICAL` | 1/1/1 | 515 | **10325** | 7.6% | 4.71x | 67 | **1365** | 2.8% | 2.37x | 33 | **684** | 2.4% | 2.36x |
| `h200_sxm` | `EMPIRICAL` | 1/1/1 | 204 | **5119** | 19.2% | 2.34x | 26 | **672** | 4.5% | 1.16x | 13 | **337** | 3.4% | 1.16x |
| `l20` | `EMPIRICAL` | 1/1/1 | 2 | **40** | 0.6% | 0.02x | 1 | **18** | 0.5% | 0.03x | 1 | **17** | 0.7% | 0.06x |
| `h20_96gb` | `EMPIRICAL` | 1/1/1 | 109 | **2191** | 54.8% | 1.00x | 15 | **486** | 21.8% | 0.84x | 7 | **237** | 16.0% | 0.82x |
| `rtx5090` | `EMPIRICAL` | 1/1/1 | 16 | **774** | 4.0% | 0.35x | 2 | **98** | 1.2% | 0.17x | 1 | **49** | 1.0% | 0.17x |
| `mi308x` | `EMPIRICAL` | 1/1/1 | 146 | **2937** | 53.6% | 1.34x | 39 | **808** | 26.4% | 1.40x | 19 | **404** | 19.9% | 1.40x |
| `gb200` | `EMPIRICAL` | 1/1/1 | 314 | **9755** | 8.4% | 4.45x | 41 | **1284** | 2.6% | 2.23x | 20 | **642** | 2.2% | 2.22x |
| `mi355x` | `EMPIRICAL` | 1/1/1 | 507 | **10144** | 8.6% | 4.63x | 67 | **1365** | 2.8% | 2.37x | 33 | **684** | 2.3% | 2.36x |
| `h800_sxm` | `EMPIRICAL` | 1/1/1 | 85 | **2695** | 10.1% | 1.23x | 11 | **353** | 2.4% | 0.61x | 5 | **170** | 1.7% | 0.59x |
| `rtx_pro_5000` | `EMPIRICAL` | 1/1/1 | 59 | **1190** | 9.3% | 0.54x | 7 | **150** | 2.8% | 0.26x | 3 | **71** | 2.2% | 0.24x |
| `ppu_m530` | `EMPIRICAL` | 1/1/1 | 78 | **2285** | 20.0% | 1.04x | 10 | **298** | 6.2% | 0.52x | 5 | **150** | 5.1% | 0.52x |
| `rtx4090_48gb` | `EMPIRICAL` | 1/1/1 | 12 | **242** | 2.7% | 0.11x | 1 | **22** | 0.4% | 0.04x | 1 | **19** | 0.6% | 0.07x |
| `rtx4090` | `EMPIRICAL` | 1/1/1 | 1 | **24** | 0.3% | 0.01x | 1 | **22** | 0.4% | 0.04x | 1 | **19** | 0.6% | 0.07x |
| `ppu_m890l` | `EMPIRICAL` | 1/1/1 | 141 | **3701** | 20.7% | 1.69x | 18 | **493** | 6.5% | 0.85x | 9 | **247** | 5.4% | 0.85x |
| `ppu_m890p` | `EMPIRICAL` | 1/1/1 | 190 | **3802** | 19.6% | 1.74x | 26 | **531** | 6.5% | 0.92x | 13 | **266** | 5.4% | 0.92x |
| `ppu_zw610` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | — | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — | — | — | — |

# 执行总结 (decode)

> **模型**:Qwen/Qwen3-32B-FP8  **并行**:TP=1 DP=1 EP=1 MoE-TP=1  **量化 baseline**:`nvfp4` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TPOT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TPOT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TPOT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `rtx_pro_6000` | `SOL` | 108 | 49.7 ms | **2175** | 14 | 49.0 ms | **286** | 7 | 48.9 ms | **143** |
| `rtx4090` | `SOL` | 1 | 33.1 ms | **30** | 1 | 36.7 ms | **27** | 1 | 40.9 ms | **24** |
| `rtx4090_48gb` | `SOL` | 22 | 44.7 ms | **492** | 2 | 40.9 ms | **49** | 1 | 40.9 ms | **24** |
| `l20` | `SOL` | 18 | 49.6 ms | **363** | 2 | 47.7 ms | **42** | 1 | 47.7 ms | **21** |
| `ppu_m890l` | `SOL` | 141 | 29.2 ms | **4821** | 18 | 28.0 ms | **643** | 9 | 27.9 ms | **322** |
| `rtx5090` | `SOL` | 16 | 15.6 ms | **1028** | 2 | 15.3 ms | **131** | 1 | 15.3 ms | **65** |
| `ppu_m890p` | `SOL` | 234 | 47.7 ms | **4903** | 30 | 42.9 ms | **699** | 15 | 42.8 ms | **351** |
| `h20_96gb` | `SOL` | 116 | 41.3 ms | **2807** | 15 | 23.5 ms | **639** | 7 | 22.4 ms | **313** |
| `rtx_pro_5000` | `SOL` | 86 | 49.9 ms | **1724** | 11 | 48.8 ms | **225** | 5 | 45.5 ms | **110** |
| `h800_sxm` | `SOL` | 85 | 24.0 ms | **3541** | 11 | 23.7 ms | **465** | 5 | 22.4 ms | **224** |
| `ascend_950pr` | `SOL` | 109 | 49.9 ms | **2184** | 14 | 48.9 ms | **286** | 7 | 48.8 ms | **143** |
| `mi355x` | `SOL` | 515 | 39.1 ms | **13170** | 67 | 37.8 ms | **1773** | 33 | 37.1 ms | **889** |
| `ppu_m530` | `SOL` | 78 | 26.1 ms | **2991** | 10 | 25.6 ms | **391** | 5 | 25.5 ms | **196** |
| `mi308x` | `SOL` | 188 | 50.0 ms | **3764** | 39 | 37.4 ms | **1044** | 19 | 36.4 ms | **522** |
| `h20` | `SOL` | 140 | 49.9 ms | **2807** | 26 | 34.8 ms | **747** | 13 | 34.7 ms | **375** |
| `b300_sxm` | `SOL` | 515 | 38.4 ms | **13406** | 67 | 37.8 ms | **1773** | 33 | 37.1 ms | **889** |
| `h100_sxm` | `SOL` | 85 | 24.0 ms | **3541** | 11 | 23.7 ms | **465** | 5 | 22.4 ms | **224** |
| `b200_sxm` | `SOL` | 305 | 23.6 ms | **12901** | 39 | 23.0 ms | **1696** | 19 | 22.4 ms | **849** |
| `h200_sxm` | `SOL` | 204 | 30.7 ms | **6656** | 26 | 29.7 ms | **874** | 13 | 29.6 ms | **439** |
| `gb200` | `SOL` | 314 | 24.3 ms | **12940** | 41 | 24.1 ms | **1705** | 20 | 23.4 ms | **853** |
| `gb300` | `SOL` | 495 | 37.0 ms | **13389** | 64 | 36.2 ms | **1768** | 32 | 36.1 ms | **887** |
| `b200_sxm` | `EMPIRICAL` | 305 | 31.4 ms | **9710** | 39 | 30.6 ms | **1274** | 19 | 29.8 ms | **637** |
| `h20` | `EMPIRICAL` | 109 | 49.8 ms | **2191** | 26 | 45.1 ms | **577** | 13 | 44.9 ms | **289** |
| `ascend_950pr` | `EMPIRICAL` | 77 | 49.7 ms | **1550** | 10 | 49.2 ms | **203** | 5 | 49.0 ms | **102** |
| `gb300` | `EMPIRICAL` | 495 | 48.1 ms | **10297** | 64 | 47.1 ms | **1358** | 32 | 47.0 ms | **682** |
| `h100_sxm` | `EMPIRICAL` | 85 | 31.5 ms | **2695** | 11 | 31.1 ms | **353** | 5 | 29.5 ms | **170** |
| `rtx_pro_6000` | `EMPIRICAL` | 77 | 49.8 ms | **1547** | 10 | 49.3 ms | **203** | 5 | 49.1 ms | **102** |
| `b300_sxm` | `EMPIRICAL` | 515 | 49.9 ms | **10325** | 67 | 49.1 ms | **1365** | 33 | 48.3 ms | **684** |
| `h200_sxm` | `EMPIRICAL` | 204 | 39.9 ms | **5119** | 26 | 38.7 ms | **672** | 13 | 38.6 ms | **337** |
| `l20` | `EMPIRICAL` | 2 | 49.9 ms | **40** | 1 | 54.1 ms | **18** | 1 | 60.2 ms | **17** |
| `h20_96gb` | `EMPIRICAL` | 109 | 49.8 ms | **2191** | 15 | 30.9 ms | **486** | 7 | 29.5 ms | **237** |
| `rtx5090` | `EMPIRICAL` | 16 | 20.7 ms | **774** | 2 | 20.4 ms | **98** | 1 | 20.3 ms | **49** |
| `mi308x` | `EMPIRICAL` | 146 | 49.7 ms | **2937** | 39 | 48.2 ms | **808** | 19 | 47.0 ms | **404** |
| `gb200` | `EMPIRICAL` | 314 | 32.2 ms | **9755** | 41 | 31.9 ms | **1284** | 20 | 31.2 ms | **642** |
| `mi355x` | `EMPIRICAL` | 507 | 50.0 ms | **10144** | 67 | 49.1 ms | **1365** | 33 | 48.3 ms | **684** |
| `h800_sxm` | `EMPIRICAL` | 85 | 31.5 ms | **2695** | 11 | 31.1 ms | **353** | 5 | 29.5 ms | **170** |
| `rtx_pro_5000` | `EMPIRICAL` | 59 | 49.6 ms | **1190** | 7 | 46.5 ms | **150** | 3 | 42.5 ms | **71** |
| `ppu_m530` | `EMPIRICAL` | 78 | 34.1 ms | **2285** | 10 | 33.5 ms | **298** | 5 | 33.4 ms | **150** |
| `rtx4090_48gb` | `EMPIRICAL` | 12 | 49.5 ms | **242** | 1 | 46.5 ms | **22** | 1 | 51.7 ms | **19** |
| `rtx4090` | `EMPIRICAL` | 1 | 42.2 ms | **24** | 1 | 46.5 ms | **22** | 1 | 51.7 ms | **19** |
| `ppu_m890l` | `EMPIRICAL` | 141 | 38.1 ms | **3701** | 18 | 36.5 ms | **493** | 9 | 36.4 ms | **247** |
| `ppu_m890p` | `EMPIRICAL` | 190 | 50.0 ms | **3802** | 26 | 49.0 ms | **531** | 13 | 48.8 ms | **266** |
| `ppu_zw610` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `rtx_pro_6000` | `SOL` | 9.4% | 100.0% | 0% | 2.9% | 100.0% | 0% | 2.4% | 100.0% | 0% |
| `rtx4090` | `SOL` | 0.3% | 100.0% | 0% | 0.5% | 100.0% | 0% | 0.7% | 100.0% | 0% |
| `rtx4090_48gb` | `SOL` | 5.5% | 100.0% | 0% | 1.0% | 100.0% | 0% | 0.7% | 100.0% | 0% |
| `l20` | `SOL` | 5.6% | 100.0% | 0% | 1.2% | 100.0% | 0% | 0.9% | 100.0% | 0% |
| `ppu_m890l` | `SOL` | 27.0% | 98.3% | 0% | 8.5% | 100.0% | 0% | 7.1% | 100.0% | 0% |
| `rtx5090` | `SOL` | 5.3% | 100.0% | 0% | 1.6% | 100.0% | 0% | 1.3% | 100.0% | 0% |
| `ppu_m890p` | `SOL` | 25.3% | 92.2% | 0% | 8.6% | 100.0% | 0% | 7.1% | 100.0% | 0% |
| `h20_96gb` | `SOL` | 70.3% | 57.7% | 0% | 28.7% | 100.0% | 0% | 21.1% | 100.0% | 0% |
| `rtx_pro_5000` | `SOL` | 13.5% | 100.0% | 0% | 4.2% | 100.0% | 0% | 3.4% | 100.0% | 0% |
| `h800_sxm` | `SOL` | 13.3% | 100.0% | 0% | 3.1% | 100.0% | 0% | 2.3% | 100.0% | 0% |
| `ascend_950pr` | `SOL` | 11.7% | 100.0% | 0% | 3.6% | 100.0% | 0% | 3.0% | 100.0% | 0% |
| `mi355x` | `SOL` | 11.2% | 97.9% | 0% | 3.6% | 100.0% | 0% | 3.0% | 100.0% | 0% |
| `ppu_m530` | `SOL` | 26.1% | 100.0% | 0% | 8.1% | 100.0% | 0% | 6.7% | 100.0% | 0% |
| `mi308x` | `SOL` | 68.7% | 52.2% | 0% | 34.1% | 99.9% | 0% | 25.7% | 100.0% | 0% |
| `h20` | `SOL` | 70.3% | 54.4% | 0% | 33.5% | 100.0% | 0% | 25.3% | 100.0% | 0% |
| `b300_sxm` | `SOL` | 9.9% | 99.6% | 0% | 3.6% | 100.0% | 0% | 3.1% | 100.0% | 0% |
| `h100_sxm` | `SOL` | 13.3% | 100.0% | 0% | 3.1% | 100.0% | 0% | 2.3% | 100.0% | 0% |
| `b200_sxm` | `SOL` | 12.3% | 100.0% | 0% | 3.8% | 100.0% | 0% | 3.2% | 100.0% | 0% |
| `h200_sxm` | `SOL` | 24.9% | 100.0% | 0% | 5.9% | 100.0% | 0% | 4.4% | 100.0% | 0% |
| `gb200` | `SOL` | 11.1% | 100.0% | 0% | 3.5% | 100.0% | 0% | 2.9% | 100.0% | 0% |
| `gb300` | `SOL` | 8.7% | 99.7% | 0% | 3.2% | 100.0% | 0% | 2.8% | 100.0% | 0% |
| `b200_sxm` | `EMPIRICAL` | 9.3% | 75.3% | 0% | 2.9% | 75.1% | 0% | 2.4% | 75.0% | 0% |
| `h20` | `EMPIRICAL` | 54.8% | 46.0% | 0% | 25.9% | 77.3% | 0% | 19.5% | 77.3% | 0% |
| `ascend_950pr` | `EMPIRICAL` | 8.3% | 78.0% | 0% | 2.6% | 78.0% | 0% | 2.1% | 78.0% | 0% |
| `gb300` | `EMPIRICAL` | 6.7% | 76.7% | 0% | 2.5% | 76.8% | 0% | 2.2% | 76.8% | 0% |
| `h100_sxm` | `EMPIRICAL` | 10.1% | 76.1% | 0% | 2.4% | 76.0% | 0% | 1.7% | 75.8% | 0% |
| `rtx_pro_6000` | `EMPIRICAL` | 6.7% | 78.0% | 0% | 2.1% | 78.0% | 0% | 1.7% | 78.0% | 0% |
| `b300_sxm` | `EMPIRICAL` | 7.6% | 76.7% | 0% | 2.8% | 77.0% | 0% | 2.4% | 76.9% | 0% |
| `h200_sxm` | `EMPIRICAL` | 19.2% | 76.9% | 0% | 4.5% | 76.8% | 0% | 3.4% | 76.8% | 0% |
| `l20` | `EMPIRICAL` | 0.6% | 78.6% | 0% | 0.5% | 79.1% | 0% | 0.7% | 79.2% | 0% |
| `h20_96gb` | `EMPIRICAL` | 54.8% | 46.0% | 0% | 21.8% | 76.0% | 0% | 16.0% | 75.8% | 0% |
| `rtx5090` | `EMPIRICAL` | 4.0% | 75.3% | 0% | 1.2% | 75.2% | 0% | 1.0% | 75.2% | 0% |
| `mi308x` | `EMPIRICAL` | 53.6% | 43.5% | 0% | 26.4% | 77.3% | 0% | 19.9% | 77.4% | 0% |
| `gb200` | `EMPIRICAL` | 8.4% | 75.4% | 0% | 2.6% | 75.3% | 0% | 2.2% | 75.2% | 0% |
| `mi355x` | `EMPIRICAL` | 8.6% | 75.5% | 0% | 2.8% | 77.0% | 0% | 2.3% | 76.9% | 0% |
| `h800_sxm` | `EMPIRICAL` | 10.1% | 76.1% | 0% | 2.4% | 76.0% | 0% | 1.7% | 75.8% | 0% |
| `rtx_pro_5000` | `EMPIRICAL` | 9.3% | 78.0% | 0% | 2.8% | 77.9% | 0% | 2.2% | 77.7% | 0% |
| `ppu_m530` | `EMPIRICAL` | 20.0% | 76.4% | 0% | 6.2% | 76.3% | 0% | 5.1% | 76.3% | 0% |
| `rtx4090_48gb` | `EMPIRICAL` | 2.7% | 79.1% | 0% | 0.4% | 79.0% | 0% | 0.6% | 79.1% | 0% |
| `rtx4090` | `EMPIRICAL` | 0.3% | 78.3% | 0% | 0.4% | 79.0% | 0% | 0.6% | 79.1% | 0% |
| `ppu_m890l` | `EMPIRICAL` | 20.7% | 75.4% | 0% | 6.5% | 76.6% | 0% | 5.4% | 76.6% | 0% |
| `ppu_m890p` | `EMPIRICAL` | 19.6% | 73.6% | 0% | 6.5% | 77.5% | 0% | 5.4% | 77.5% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `rtx_pro_6000` (SOL) BS | `rtx_pro_6000` (SOL) TPOT ms | `rtx_pro_6000` (SOL) tok/s/gpu | `rtx4090` (SOL) BS | `rtx4090` (SOL) TPOT ms | `rtx4090` (SOL) tok/s/gpu | `rtx4090_48gb` (SOL) BS | `rtx4090_48gb` (SOL) TPOT ms | `rtx4090_48gb` (SOL) tok/s/gpu | `l20` (SOL) BS | `l20` (SOL) TPOT ms | `l20` (SOL) tok/s/gpu | `ppu_m890l` (SOL) BS | `ppu_m890l` (SOL) TPOT ms | `ppu_m890l` (SOL) tok/s/gpu | `rtx5090` (SOL) BS | `rtx5090` (SOL) TPOT ms | `rtx5090` (SOL) tok/s/gpu | `ppu_m890p` (SOL) BS | `ppu_m890p` (SOL) TPOT ms | `ppu_m890p` (SOL) tok/s/gpu | `h20_96gb` (SOL) BS | `h20_96gb` (SOL) TPOT ms | `h20_96gb` (SOL) tok/s/gpu | `rtx_pro_5000` (SOL) BS | `rtx_pro_5000` (SOL) TPOT ms | `rtx_pro_5000` (SOL) tok/s/gpu | `h800_sxm` (SOL) BS | `h800_sxm` (SOL) TPOT ms | `h800_sxm` (SOL) tok/s/gpu | `ascend_950pr` (SOL) BS | `ascend_950pr` (SOL) TPOT ms | `ascend_950pr` (SOL) tok/s/gpu | `mi355x` (SOL) BS | `mi355x` (SOL) TPOT ms | `mi355x` (SOL) tok/s/gpu | `ppu_m530` (SOL) BS | `ppu_m530` (SOL) TPOT ms | `ppu_m530` (SOL) tok/s/gpu | `mi308x` (SOL) BS | `mi308x` (SOL) TPOT ms | `mi308x` (SOL) tok/s/gpu | `h20` (SOL) BS | `h20` (SOL) TPOT ms | `h20` (SOL) tok/s/gpu | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TPOT ms | `b300_sxm` (SOL) tok/s/gpu | `h100_sxm` (SOL) BS | `h100_sxm` (SOL) TPOT ms | `h100_sxm` (SOL) tok/s/gpu | `b200_sxm` (SOL) BS | `b200_sxm` (SOL) TPOT ms | `b200_sxm` (SOL) tok/s/gpu | `h200_sxm` (SOL) BS | `h200_sxm` (SOL) TPOT ms | `h200_sxm` (SOL) tok/s/gpu | `gb200` (SOL) BS | `gb200` (SOL) TPOT ms | `gb200` (SOL) tok/s/gpu | `gb300` (SOL) BS | `gb300` (SOL) TPOT ms | `gb300` (SOL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TPOT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TPOT ms | `h20` (EMPIRICAL) tok/s/gpu | `ascend_950pr` (EMPIRICAL) BS | `ascend_950pr` (EMPIRICAL) TPOT ms | `ascend_950pr` (EMPIRICAL) tok/s/gpu | `gb300` (EMPIRICAL) BS | `gb300` (EMPIRICAL) TPOT ms | `gb300` (EMPIRICAL) tok/s/gpu | `h100_sxm` (EMPIRICAL) BS | `h100_sxm` (EMPIRICAL) TPOT ms | `h100_sxm` (EMPIRICAL) tok/s/gpu | `rtx_pro_6000` (EMPIRICAL) BS | `rtx_pro_6000` (EMPIRICAL) TPOT ms | `rtx_pro_6000` (EMPIRICAL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TPOT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `h200_sxm` (EMPIRICAL) BS | `h200_sxm` (EMPIRICAL) TPOT ms | `h200_sxm` (EMPIRICAL) tok/s/gpu | `l20` (EMPIRICAL) BS | `l20` (EMPIRICAL) TPOT ms | `l20` (EMPIRICAL) tok/s/gpu | `h20_96gb` (EMPIRICAL) BS | `h20_96gb` (EMPIRICAL) TPOT ms | `h20_96gb` (EMPIRICAL) tok/s/gpu | `rtx5090` (EMPIRICAL) BS | `rtx5090` (EMPIRICAL) TPOT ms | `rtx5090` (EMPIRICAL) tok/s/gpu | `mi308x` (EMPIRICAL) BS | `mi308x` (EMPIRICAL) TPOT ms | `mi308x` (EMPIRICAL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TPOT ms | `gb200` (EMPIRICAL) tok/s/gpu | `mi355x` (EMPIRICAL) BS | `mi355x` (EMPIRICAL) TPOT ms | `mi355x` (EMPIRICAL) tok/s/gpu | `h800_sxm` (EMPIRICAL) BS | `h800_sxm` (EMPIRICAL) TPOT ms | `h800_sxm` (EMPIRICAL) tok/s/gpu | `rtx_pro_5000` (EMPIRICAL) BS | `rtx_pro_5000` (EMPIRICAL) TPOT ms | `rtx_pro_5000` (EMPIRICAL) tok/s/gpu | `ppu_m530` (EMPIRICAL) BS | `ppu_m530` (EMPIRICAL) TPOT ms | `ppu_m530` (EMPIRICAL) tok/s/gpu | `rtx4090_48gb` (EMPIRICAL) BS | `rtx4090_48gb` (EMPIRICAL) TPOT ms | `rtx4090_48gb` (EMPIRICAL) tok/s/gpu | `rtx4090` (EMPIRICAL) BS | `rtx4090` (EMPIRICAL) TPOT ms | `rtx4090` (EMPIRICAL) tok/s/gpu | `ppu_m890l` (EMPIRICAL) BS | `ppu_m890l` (EMPIRICAL) TPOT ms | `ppu_m890l` (EMPIRICAL) tok/s/gpu | `ppu_m890p` (EMPIRICAL) BS | `ppu_m890p` (EMPIRICAL) TPOT ms | `ppu_m890p` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 108 | 49.7 | **2175** | 1 | 33.1 | **30** | 22 | 44.7 | **492** | 18 | 49.6 | **363** | 141 | 29.2 | **4821** | 16 | 15.6 | **1028** | 234 | 47.7 | **4903** | 116 | 41.3 | **2807** | 86 | 49.9 | **1724** | 85 | 24.0 | **3541** | 109 | 49.9 | **2184** | 515 | 39.1 | **13170** | 78 | 26.1 | **2991** | 188 | 50.0 | **3764** | 140 | 49.9 | **2807** | 515 | 38.4 | **13406** | 85 | 24.0 | **3541** | 305 | 23.6 | **12901** | 204 | 30.7 | **6656** | 314 | 24.3 | **12940** | 495 | 37.0 | **13389** | 305 | 31.4 | **9710** | 109 | 49.8 | **2191** | 77 | 49.7 | **1550** | 495 | 48.1 | **10297** | 85 | 31.5 | **2695** | 77 | 49.8 | **1547** | 515 | 49.9 | **10325** | 204 | 39.9 | **5119** | 2 | 49.9 | **40** | 109 | 49.8 | **2191** | 16 | 20.7 | **774** | 146 | 49.7 | **2937** | 314 | 32.2 | **9755** | 507 | 50.0 | **10144** | 85 | 31.5 | **2695** | 59 | 49.6 | **1190** | 78 | 34.1 | **2285** | 12 | 49.5 | **242** | 1 | 42.2 | **24** | 141 | 38.1 | **3701** | 190 | 50.0 | **3802** |
| 32000 | 14 | 49.0 | **286** | 1 | 36.7 | **27** | 2 | 40.9 | **49** | 2 | 47.7 | **42** | 18 | 28.0 | **643** | 2 | 15.3 | **131** | 30 | 42.9 | **699** | 15 | 23.5 | **639** | 11 | 48.8 | **225** | 11 | 23.7 | **465** | 14 | 48.9 | **286** | 67 | 37.8 | **1773** | 10 | 25.6 | **391** | 39 | 37.4 | **1044** | 26 | 34.8 | **747** | 67 | 37.8 | **1773** | 11 | 23.7 | **465** | 39 | 23.0 | **1696** | 26 | 29.7 | **874** | 41 | 24.1 | **1705** | 64 | 36.2 | **1768** | 39 | 30.6 | **1274** | 26 | 45.1 | **577** | 10 | 49.2 | **203** | 64 | 47.1 | **1358** | 11 | 31.1 | **353** | 10 | 49.3 | **203** | 67 | 49.1 | **1365** | 26 | 38.7 | **672** | 1 | 54.1 | **18** | 15 | 30.9 | **486** | 2 | 20.4 | **98** | 39 | 48.2 | **808** | 41 | 31.9 | **1284** | 67 | 49.1 | **1365** | 11 | 31.1 | **353** | 7 | 46.5 | **150** | 10 | 33.5 | **298** | 1 | 46.5 | **22** | 1 | 46.5 | **22** | 18 | 36.5 | **493** | 26 | 49.0 | **531** |
| 64000 | 7 | 48.9 | **143** | 1 | 40.9 | **24** | 1 | 40.9 | **24** | 1 | 47.7 | **21** | 9 | 27.9 | **322** | 1 | 15.3 | **65** | 15 | 42.8 | **351** | 7 | 22.4 | **313** | 5 | 45.5 | **110** | 5 | 22.4 | **224** | 7 | 48.8 | **143** | 33 | 37.1 | **889** | 5 | 25.5 | **196** | 19 | 36.4 | **522** | 13 | 34.7 | **375** | 33 | 37.1 | **889** | 5 | 22.4 | **224** | 19 | 22.4 | **849** | 13 | 29.6 | **439** | 20 | 23.4 | **853** | 32 | 36.1 | **887** | 19 | 29.8 | **637** | 13 | 44.9 | **289** | 5 | 49.0 | **102** | 32 | 47.0 | **682** | 5 | 29.5 | **170** | 5 | 49.1 | **102** | 33 | 48.3 | **684** | 13 | 38.6 | **337** | 1 | 60.2 | **17** | 7 | 29.5 | **237** | 1 | 20.3 | **49** | 19 | 47.0 | **404** | 20 | 31.2 | **642** | 33 | 48.3 | **684** | 5 | 29.5 | **170** | 3 | 42.5 | **71** | 5 | 33.4 | **150** | 1 | 51.7 | **19** | 1 | 51.7 | **19** | 9 | 36.4 | **247** | 13 | 48.8 | **266** |
# 各 ISL 详细拆解

## ISL=4000, `rtx_pro_6000` (SOL), BS=108, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 38.571 | 77.7% | `generation_attention` (query_generation_attention, memory): attn b=108 s=4176 n=64/n_kv=8 h=128  → 单次 **0.5683 ms** × 64 层 = **36.373 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 108×10240×5120 (nvfp4)  → 单次 **0.0191 ms** × 64 层 = **1.219 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 108×5120×8192 (nvfp4)  → 单次 **0.0153 ms** × 64 层 = **0.978 ms** |
| Logits + Other | 0.996 | 2.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 108×151936×5120 (float16)  → 单次 **0.9955 ms** × 1 层 = **0.995 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,105,920B  → 单次 **0.0007 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 1.019 | 2.1% | `generation_act_gate` (query_mem_op, memory): mem-op 16,588,800B  → 单次 **0.0104 ms** × 64 层 = **0.665 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 4,423,680B  → 单次 **0.0028 ms** × 64 层 = **0.177 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 4,423,680B  → 单次 **0.0028 ms** × 64 层 = **0.177 ms** |
| * GEMM | 9.076 | 18.3% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 108×51200×5120 (nvfp4)  → 单次 **0.0945 ms** × 64 层 = **6.046 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 108×5120×25600 (nvfp4)  → 单次 **0.0473 ms** × 64 层 = **3.029 ms** |
| **总计** | **49.662** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.66 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx4090` (SOL), BS=1, TPOT=33.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.528 | 19.7% | `generation_qkv_gemm` (query_gemm, memory): GEMM 1×10240×5120 (fp8)  → 单次 **0.0520 ms** × 64 层 = **3.330 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×5120×8192 (fp8)  → 单次 **0.0416 ms** × 64 层 = **2.664 ms**<br>`generation_attention` (query_generation_attention, memory): attn b=1 s=4193 n=64/n_kv=8 h=128  → 单次 **0.0084 ms** × 64 层 = **0.535 ms** |
| Logits + Other | 1.544 | 4.7% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **1.5438 ms** × 1 层 = **1.544 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 10,240B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.015 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 153,600B  → 单次 **0.0002 ms** × 64 层 = **0.010 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 40,960B  → 单次 **0.0000 ms** × 64 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 40,960B  → 单次 **0.0000 ms** × 64 层 = **0.003 ms** |
| * GEMM | 24.972 | 75.5% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×51200×5120 (fp8)  → 单次 **0.2601 ms** × 64 层 = **16.648 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×5120×25600 (fp8)  → 单次 **0.1301 ms** × 64 层 = **8.324 ms** |
| **总计** | **33.059** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:33.06 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx4090_48gb` (SOL), BS=22, TPOT=44.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.771 | 39.7% | `generation_attention` (query_generation_attention, memory): attn b=22 s=4176 n=64/n_kv=8 h=128  → 单次 **0.1834 ms** × 64 层 = **11.739 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 22×10240×5120 (fp8)  → 单次 **0.0523 ms** × 64 层 = **3.350 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 22×5120×8192 (fp8)  → 单次 **0.0419 ms** × 64 层 = **2.682 ms** |
| Logits + Other | 1.551 | 3.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 22×151936×5120 (float16)  → 单次 **1.5503 ms** × 1 层 = **1.550 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 225,280B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.329 | 0.7% | `generation_act_gate` (query_mem_op, memory): mem-op 3,379,200B  → 单次 **0.0034 ms** × 64 层 = **0.215 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 901,120B  → 单次 **0.0009 ms** × 64 层 = **0.057 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 901,120B  → 单次 **0.0009 ms** × 64 层 = **0.057 ms** |
| * GEMM | 25.088 | 56.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 22×51200×5120 (fp8)  → 单次 **0.2613 ms** × 64 层 = **16.723 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 22×5120×25600 (fp8)  → 单次 **0.1307 ms** × 64 层 = **8.365 ms** |
| **总计** | **44.738** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:44.74 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `l20` (SOL), BS=18, TPOT=49.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 18.234 | 36.8% | `generation_attention` (query_generation_attention, memory): attn b=18 s=4176 n=64/n_kv=8 h=128  → 单次 **0.1751 ms** × 64 层 = **11.205 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 18×10240×5120 (fp8)  → 单次 **0.0610 ms** × 64 层 = **3.904 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 18×5120×8192 (fp8)  → 单次 **0.0488 ms** × 64 层 = **3.125 ms** |
| Logits + Other | 1.807 | 3.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 18×151936×5120 (float16)  → 单次 **1.8073 ms** × 1 层 = **1.807 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 184,320B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.314 | 0.6% | `generation_act_gate` (query_mem_op, memory): mem-op 2,764,800B  → 单次 **0.0032 ms** × 64 层 = **0.205 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 737,280B  → 单次 **0.0009 ms** × 64 层 = **0.055 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 737,280B  → 单次 **0.0009 ms** × 64 层 = **0.055 ms** |
| * GEMM | 29.243 | 59.0% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 18×51200×5120 (fp8)  → 单次 **0.3046 ms** × 64 层 = **19.493 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 18×5120×25600 (fp8)  → 单次 **0.1523 ms** × 64 层 = **9.750 ms** |
| **总计** | **49.599** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.60 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `ppu_m890l` (SOL), BS=141, TPOT=29.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.417 | 80.1% | `generation_attention` (query_generation_attention, memory): attn b=141 s=4176 n=64/n_kv=8 h=128  → 单次 **0.3485 ms** × 64 层 = **22.305 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 141×10240×5120 (nvfp4)  → 单次 **0.0097 ms** × 64 层 = **0.618 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 141×5120×8192 (nvfp4)  → 单次 **0.0077 ms** × 64 层 = **0.494 ms** |
| Logits + Other | 0.573 | 2.0% | `generation_logits_gemm` (query_gemm, compute): GEMM 141×151936×5120 (float16)  → 单次 **0.5728 ms** × 1 层 = **0.573 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,443,840B  → 单次 **0.0004 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.625 | 2.1% | `generation_act_gate` (query_mem_op, memory): mem-op 21,657,600B  → 单次 **0.0064 ms** × 64 层 = **0.408 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 5,775,360B  → 单次 **0.0017 ms** × 64 层 = **0.109 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 5,775,360B  → 单次 **0.0017 ms** × 64 层 = **0.109 ms** |
| * GEMM | 4.632 | 15.8% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 141×51200×5120 (nvfp4)  → 单次 **0.0483 ms** × 64 层 = **3.088 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 141×5120×25600 (nvfp4)  → 单次 **0.0241 ms** × 64 层 = **1.544 ms** |
| **总计** | **29.248** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:29.25 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx5090` (SOL), BS=16, TPOT=15.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.678 | 42.9% | `generation_attention` (query_generation_attention, memory): attn b=16 s=4176 n=64/n_kv=8 h=128  → 单次 **0.0747 ms** × 64 层 = **4.781 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 16×10240×5120 (nvfp4)  → 单次 **0.0165 ms** × 64 层 = **1.053 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 16×5120×8192 (nvfp4)  → 单次 **0.0132 ms** × 64 层 = **0.843 ms** |
| Logits + Other | 0.867 | 5.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 16×151936×5120 (float16)  → 单次 **0.8671 ms** × 1 层 = **0.867 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 163,840B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.134 | 0.9% | `generation_act_gate` (query_mem_op, memory): mem-op 2,457,600B  → 单次 **0.0014 ms** × 64 层 = **0.087 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 655,360B  → 单次 **0.0004 ms** × 64 层 = **0.023 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 655,360B  → 单次 **0.0004 ms** × 64 层 = **0.023 ms** |
| * GEMM | 7.892 | 50.7% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 16×51200×5120 (nvfp4)  → 单次 **0.0822 ms** × 64 层 = **5.261 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 16×5120×25600 (nvfp4)  → 单次 **0.0411 ms** × 64 层 = **2.631 ms** |
| **总计** | **15.571** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:15.57 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `ppu_m890p` (SOL), BS=234, TPOT=47.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 38.720 | 81.1% | `generation_attention` (query_generation_attention, memory): attn b=234 s=4176 n=64/n_kv=8 h=128  → 单次 **0.5784 ms** × 64 层 = **37.017 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 234×10240×5120 (nvfp4)  → 单次 **0.0148 ms** × 64 层 = **0.946 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 234×5120×8192 (nvfp4)  → 单次 **0.0118 ms** × 64 层 = **0.757 ms** |
| Logits + Other | 0.878 | 1.8% | `generation_logits_gemm` (query_gemm, compute): GEMM 234×151936×5120 (float16)  → 单次 **0.8773 ms** × 1 层 = **0.877 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 2,396,160B  → 单次 **0.0007 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 1.037 | 2.2% | `generation_act_gate` (query_mem_op, memory): mem-op 35,942,400B  → 单次 **0.0106 ms** × 64 层 = **0.677 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 9,584,640B  → 单次 **0.0028 ms** × 64 层 = **0.180 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 9,584,640B  → 单次 **0.0028 ms** × 64 层 = **0.180 ms** |
| * GEMM | 7.095 | 14.9% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 234×51200×5120 (nvfp4)  → 单次 **0.0739 ms** × 64 层 = **4.730 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 234×5120×25600 (nvfp4)  → 单次 **0.0370 ms** × 64 层 = **2.365 ms** |
| **总计** | **47.730** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:47.73 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h20_96gb` (SOL), BS=116, TPOT=41.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.951 | 48.3% | `generation_attention` (query_generation_attention, memory): attn b=116 s=4176 n=64/n_kv=8 h=128  → 单次 **0.2378 ms** × 64 层 = **15.217 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 116×10240×5120 (fp8)  → 单次 **0.0411 ms** × 64 层 = **2.630 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 116×5120×8192 (fp8)  → 单次 **0.0329 ms** × 64 层 = **2.104 ms** |
| Logits + Other | 1.220 | 3.0% | `generation_logits_gemm` (query_gemm, compute): GEMM 116×151936×5120 (float16)  → 单次 **1.2194 ms** × 1 层 = **1.219 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,187,840B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.426 | 1.0% | `generation_act_gate` (query_mem_op, memory): mem-op 17,817,600B  → 单次 **0.0043 ms** × 64 层 = **0.278 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 4,751,360B  → 单次 **0.0012 ms** × 64 层 = **0.074 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 4,751,360B  → 单次 **0.0012 ms** × 64 层 = **0.074 ms** |
| * GEMM | 19.725 | 47.7% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 116×51200×5120 (fp8)  → 单次 **0.2055 ms** × 64 层 = **13.150 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 116×5120×25600 (fp8)  → 单次 **0.1027 ms** × 64 层 = **6.575 ms** |
| **总计** | **41.322** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:41.32 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx_pro_5000` (SOL), BS=86, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 37.010 | 74.2% | `generation_attention` (query_generation_attention, memory): attn b=86 s=4176 n=64/n_kv=8 h=128  → 单次 **0.5378 ms** × 64 层 = **34.416 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 86×10240×5120 (nvfp4)  → 单次 **0.0225 ms** × 64 层 = **1.440 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 86×5120×8192 (nvfp4)  → 单次 **0.0180 ms** × 64 层 = **1.154 ms** |
| Logits + Other | 1.178 | 2.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 86×151936×5120 (float16)  → 单次 **1.1777 ms** × 1 层 = **1.178 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 880,640B  → 单次 **0.0007 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 0.965 | 1.9% | `generation_act_gate` (query_mem_op, memory): mem-op 13,209,600B  → 单次 **0.0098 ms** × 64 层 = **0.629 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 3,522,560B  → 单次 **0.0026 ms** × 64 层 = **0.168 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 3,522,560B  → 单次 **0.0026 ms** × 64 层 = **0.168 ms** |
| * GEMM | 10.733 | 21.5% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 86×51200×5120 (nvfp4)  → 单次 **0.1117 ms** × 64 层 = **7.151 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 86×5120×25600 (nvfp4)  → 单次 **0.0560 ms** × 64 层 = **3.582 ms** |
| **总计** | **49.886** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.89 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h800_sxm` (SOL), BS=85, TPOT=24.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.497 | 64.6% | `generation_attention` (query_generation_attention, memory): attn b=85 s=4176 n=64/n_kv=8 h=128  → 单次 **0.2132 ms** × 64 层 = **13.647 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 85×10240×5120 (fp8)  → 单次 **0.0160 ms** × 64 层 = **1.027 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 85×5120×8192 (fp8)  → 单次 **0.0129 ms** × 64 层 = **0.823 ms** |
| Logits + Other | 0.473 | 2.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 85×151936×5120 (float16)  → 单次 **0.4724 ms** × 1 层 = **0.472 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 870,400B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.382 | 1.6% | `generation_act_gate` (query_mem_op, memory): mem-op 13,056,000B  → 单次 **0.0039 ms** × 64 层 = **0.249 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 3,481,600B  → 单次 **0.0010 ms** × 64 层 = **0.067 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 3,481,600B  → 单次 **0.0010 ms** × 64 层 = **0.067 ms** |
| * GEMM | 7.654 | 31.9% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 85×51200×5120 (fp8)  → 单次 **0.0797 ms** × 64 层 = **5.100 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 85×5120×25600 (fp8)  → 单次 **0.0399 ms** × 64 层 = **2.554 ms** |
| **总计** | **24.005** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:24.01 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `ascend_950pr` (SOL), BS=109, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 38.835 | 77.8% | `generation_attention` (query_generation_attention, memory): attn b=109 s=4176 n=64/n_kv=8 h=128  → 单次 **0.5725 ms** × 64 层 = **36.641 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 109×10240×5120 (nvfp4)  → 单次 **0.0190 ms** × 64 层 = **1.217 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 109×5120×8192 (nvfp4)  → 单次 **0.0153 ms** × 64 层 = **0.976 ms** |
| Logits + Other | 0.994 | 2.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 109×151936×5120 (float16)  → 单次 **0.9938 ms** × 1 层 = **0.994 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,116,160B  → 单次 **0.0007 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 1.027 | 2.1% | `generation_act_gate` (query_mem_op, memory): mem-op 16,742,400B  → 单次 **0.0105 ms** × 64 层 = **0.670 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 4,464,640B  → 单次 **0.0028 ms** × 64 层 = **0.179 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 4,464,640B  → 单次 **0.0028 ms** × 64 层 = **0.179 ms** |
| * GEMM | 9.061 | 18.2% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 109×51200×5120 (nvfp4)  → 单次 **0.0943 ms** × 64 层 = **6.036 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 109×5120×25600 (nvfp4)  → 单次 **0.0473 ms** × 64 层 = **3.024 ms** |
| **总计** | **49.917** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.92 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `mi355x` (SOL), BS=515, TPOT=39.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.242 | 90.1% | `generation_attention` (query_generation_attention, memory): attn b=515 s=4176 n=64/n_kv=8 h=128  → 单次 **0.5410 ms** × 64 层 = **34.624 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 515×10240×5120 (nvfp4)  → 单次 **0.0054 ms** × 64 层 = **0.343 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 515×5120×8192 (nvfp4)  → 单次 **0.0043 ms** × 64 层 = **0.275 ms** |
| Logits + Other | 0.319 | 0.8% | `generation_logits_gemm` (query_gemm, compute): GEMM 515×151936×5120 (float16)  → 单次 **0.3184 ms** × 1 层 = **0.318 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 5,273,600B  → 单次 **0.0007 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 0.970 | 2.5% | `generation_act_gate` (query_mem_op, memory): mem-op 79,104,000B  → 单次 **0.0099 ms** × 64 层 = **0.633 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 21,094,400B  → 单次 **0.0026 ms** × 64 层 = **0.169 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 21,094,400B  → 单次 **0.0026 ms** × 64 层 = **0.169 ms** |
| * GEMM | 2.575 | 6.6% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 515×51200×5120 (nvfp4)  → 单次 **0.0268 ms** × 64 层 = **1.717 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 515×5120×25600 (nvfp4)  → 单次 **0.0134 ms** × 64 层 = **0.858 ms** |
| **总计** | **39.107** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:39.11 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `ppu_m530` (SOL), BS=78, TPOT=26.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 18.929 | 72.6% | `generation_attention` (query_generation_attention, memory): attn b=78 s=4176 n=64/n_kv=8 h=128  → 单次 **0.2731 ms** × 64 层 = **17.480 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 78×10240×5120 (nvfp4)  → 单次 **0.0126 ms** × 64 层 = **0.804 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 78×5120×8192 (nvfp4)  → 单次 **0.0101 ms** × 64 层 = **0.645 ms** |
| Logits + Other | 0.659 | 2.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 78×151936×5120 (float16)  → 单次 **0.6585 ms** × 1 层 = **0.658 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 798,720B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.490 | 1.9% | `generation_act_gate` (query_mem_op, memory): mem-op 11,980,800B  → 单次 **0.0050 ms** × 64 层 = **0.319 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 3,194,880B  → 单次 **0.0013 ms** × 64 层 = **0.085 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 3,194,880B  → 单次 **0.0013 ms** × 64 层 = **0.085 ms** |
| * GEMM | 6.000 | 23.0% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 78×51200×5120 (nvfp4)  → 单次 **0.0625 ms** × 64 层 = **3.998 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 78×5120×25600 (nvfp4)  → 单次 **0.0313 ms** × 64 层 = **2.002 ms** |
| **总计** | **26.078** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:26.08 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `mi308x` (SOL), BS=188, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.672 | 49.4% | `generation_attention` (query_generation_attention, memory): attn b=188 s=4176 n=64/n_kv=8 h=128  → 单次 **0.2981 ms** × 64 层 = **19.079 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 188×10240×5120 (fp8)  → 单次 **0.0486 ms** × 64 层 = **3.108 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 188×5120×8192 (fp8)  → 单次 **0.0388 ms** × 64 层 = **2.486 ms** |
| Logits + Other | 1.441 | 2.9% | `generation_logits_gemm` (query_gemm, compute): GEMM 188×151936×5120 (float16)  → 单次 **1.4409 ms** × 1 层 = **1.441 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,925,120B  → 单次 **0.0004 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.535 | 1.1% | `generation_act_gate` (query_mem_op, memory): mem-op 28,876,800B  → 单次 **0.0054 ms** × 64 层 = **0.349 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 7,700,480B  → 单次 **0.0015 ms** × 64 层 = **0.093 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 7,700,480B  → 单次 **0.0015 ms** × 64 层 = **0.093 ms** |
| * GEMM | 23.306 | 46.7% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 188×51200×5120 (fp8)  → 单次 **0.2428 ms** × 64 层 = **15.538 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 188×5120×25600 (fp8)  → 单次 **0.1214 ms** × 64 层 = **7.769 ms** |
| **总计** | **49.954** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.95 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h20` (SOL), BS=140, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.079 | 48.3% | `generation_attention` (query_generation_attention, memory): attn b=140 s=4176 n=64/n_kv=8 h=128  → 单次 **0.2870 ms** × 64 层 = **18.366 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 140×10240×5120 (fp8)  → 单次 **0.0496 ms** × 64 层 = **3.174 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 140×5120×8192 (fp8)  → 单次 **0.0397 ms** × 64 层 = **2.539 ms** |
| Logits + Other | 1.472 | 3.0% | `generation_logits_gemm` (query_gemm, compute): GEMM 140×151936×5120 (float16)  → 单次 **1.4717 ms** × 1 层 = **1.472 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,433,600B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.515 | 1.0% | `generation_act_gate` (query_mem_op, memory): mem-op 21,504,000B  → 单次 **0.0052 ms** × 64 层 = **0.336 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 5,734,400B  → 单次 **0.0014 ms** × 64 层 = **0.090 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 5,734,400B  → 单次 **0.0014 ms** × 64 层 = **0.090 ms** |
| * GEMM | 23.806 | 47.7% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 140×51200×5120 (fp8)  → 单次 **0.2480 ms** × 64 层 = **15.870 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 140×5120×25600 (fp8)  → 单次 **0.1240 ms** × 64 层 = **7.935 ms** |
| **总计** | **49.871** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.87 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `b300_sxm` (SOL), BS=515, TPOT=38.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.115 | 91.4% | `generation_attention` (query_generation_attention, memory): attn b=515 s=4176 n=64/n_kv=8 h=128  → 单次 **0.5410 ms** × 64 层 = **34.624 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 515×10240×5120 (nvfp4)  → 单次 **0.0042 ms** × 64 层 = **0.272 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 515×5120×8192 (nvfp4)  → 单次 **0.0034 ms** × 64 层 = **0.220 ms** |
| Logits + Other | 0.357 | 0.9% | `generation_logits_gemm` (query_gemm, compute): GEMM 515×151936×5120 (float16)  → 单次 **0.3561 ms** × 1 层 = **0.356 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 5,273,600B  → 单次 **0.0007 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 0.970 | 2.5% | `generation_act_gate` (query_mem_op, memory): mem-op 79,104,000B  → 单次 **0.0099 ms** × 64 层 = **0.633 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 21,094,400B  → 单次 **0.0026 ms** × 64 层 = **0.169 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 21,094,400B  → 单次 **0.0026 ms** × 64 层 = **0.169 ms** |
| * GEMM | 1.978 | 5.1% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 515×51200×5120 (nvfp4)  → 单次 **0.0206 ms** × 64 层 = **1.317 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 515×5120×25600 (nvfp4)  → 单次 **0.0103 ms** × 64 层 = **0.661 ms** |
| **总计** | **38.420** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:38.42 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h100_sxm` (SOL), BS=85, TPOT=24.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.497 | 64.6% | `generation_attention` (query_generation_attention, memory): attn b=85 s=4176 n=64/n_kv=8 h=128  → 单次 **0.2132 ms** × 64 层 = **13.647 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 85×10240×5120 (fp8)  → 单次 **0.0160 ms** × 64 层 = **1.027 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 85×5120×8192 (fp8)  → 单次 **0.0129 ms** × 64 层 = **0.823 ms** |
| Logits + Other | 0.473 | 2.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 85×151936×5120 (float16)  → 单次 **0.4724 ms** × 1 层 = **0.472 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 870,400B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.382 | 1.6% | `generation_act_gate` (query_mem_op, memory): mem-op 13,056,000B  → 单次 **0.0039 ms** × 64 层 = **0.249 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 3,481,600B  → 单次 **0.0010 ms** × 64 层 = **0.067 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 3,481,600B  → 单次 **0.0010 ms** × 64 层 = **0.067 ms** |
| * GEMM | 7.654 | 31.9% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 85×51200×5120 (fp8)  → 单次 **0.0797 ms** × 64 层 = **5.100 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 85×5120×25600 (fp8)  → 单次 **0.0399 ms** × 64 层 = **2.554 ms** |
| **总计** | **24.005** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:24.01 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `b200_sxm` (SOL), BS=305, TPOT=23.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.970 | 88.7% | `generation_attention` (query_generation_attention, memory): attn b=305 s=4176 n=64/n_kv=8 h=128  → 单次 **0.3204 ms** × 64 层 = **20.506 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 305×10240×5120 (nvfp4)  → 单次 **0.0040 ms** × 64 层 = **0.257 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 305×5120×8192 (nvfp4)  → 单次 **0.0032 ms** × 64 层 = **0.207 ms** |
| Logits + Other | 0.211 | 0.9% | `generation_logits_gemm` (query_gemm, compute): GEMM 305×151936×5120 (float16)  → 单次 **0.2109 ms** × 1 层 = **0.211 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 3,123,200B  → 单次 **0.0004 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.575 | 2.4% | `generation_act_gate` (query_mem_op, memory): mem-op 46,848,000B  → 单次 **0.0059 ms** × 64 层 = **0.375 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 12,492,800B  → 单次 **0.0016 ms** × 64 层 = **0.100 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 12,492,800B  → 单次 **0.0016 ms** × 64 层 = **0.100 ms** |
| * GEMM | 1.889 | 8.0% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 305×51200×5120 (nvfp4)  → 单次 **0.0196 ms** × 64 层 = **1.257 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 305×5120×25600 (nvfp4)  → 单次 **0.0099 ms** × 64 层 = **0.632 ms** |
| **总计** | **23.645** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:23.64 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h200_sxm` (SOL), BS=204, TPOT=30.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.195 | 78.9% | `generation_attention` (query_generation_attention, memory): attn b=204 s=4176 n=64/n_kv=8 h=128  → 单次 **0.3572 ms** × 64 层 = **22.859 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 204×10240×5120 (fp8)  → 单次 **0.0116 ms** × 64 层 = **0.741 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 204×5120×8192 (fp8)  → 单次 **0.0093 ms** × 64 层 = **0.595 ms** |
| Logits + Other | 0.338 | 1.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 204×151936×5120 (float16)  → 单次 **0.3375 ms** × 1 层 = **0.337 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 2,088,960B  → 单次 **0.0004 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.641 | 2.1% | `generation_act_gate` (query_mem_op, memory): mem-op 31,334,400B  → 单次 **0.0065 ms** × 64 层 = **0.418 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 8,355,840B  → 单次 **0.0017 ms** × 64 层 = **0.111 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 8,355,840B  → 单次 **0.0017 ms** × 64 层 = **0.111 ms** |
| * GEMM | 5.480 | 17.9% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 204×51200×5120 (fp8)  → 单次 **0.0570 ms** × 64 层 = **3.648 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 204×5120×25600 (fp8)  → 单次 **0.0286 ms** × 64 层 = **1.831 ms** |
| **总计** | **30.653** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:30.65 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `gb200` (SOL), BS=314, TPOT=24.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21.576 | 88.9% | `generation_attention` (query_generation_attention, memory): attn b=314 s=4176 n=64/n_kv=8 h=128  → 单次 **0.3299 ms** × 64 层 = **21.111 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 314×10240×5120 (nvfp4)  → 单次 **0.0040 ms** × 64 层 = **0.258 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 314×5120×8192 (nvfp4)  → 单次 **0.0032 ms** × 64 层 = **0.208 ms** |
| Logits + Other | 0.207 | 0.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 314×151936×5120 (float16)  → 单次 **0.2068 ms** × 1 层 = **0.207 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 3,215,360B  → 单次 **0.0004 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.592 | 2.4% | `generation_act_gate` (query_mem_op, memory): mem-op 48,230,400B  → 单次 **0.0060 ms** × 64 层 = **0.386 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 12,861,440B  → 单次 **0.0016 ms** × 64 层 = **0.103 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 12,861,440B  → 单次 **0.0016 ms** × 64 层 = **0.103 ms** |
| * GEMM | 1.892 | 7.8% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 314×51200×5120 (nvfp4)  → 单次 **0.0197 ms** × 64 层 = **1.259 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 314×5120×25600 (nvfp4)  → 单次 **0.0099 ms** × 64 层 = **0.633 ms** |
| **总计** | **24.267** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:24.27 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `gb300` (SOL), BS=495, TPOT=37.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 33.768 | 91.3% | `generation_attention` (query_generation_attention, memory): attn b=495 s=4176 n=64/n_kv=8 h=128  → 单次 **0.5200 ms** × 64 层 = **33.280 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 495×10240×5120 (nvfp4)  → 单次 **0.0042 ms** × 64 层 = **0.270 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 495×5120×8192 (nvfp4)  → 单次 **0.0034 ms** × 64 层 = **0.218 ms** |
| Logits + Other | 0.309 | 0.8% | `generation_logits_gemm` (query_gemm, compute): GEMM 495×151936×5120 (float16)  → 单次 **0.3081 ms** × 1 层 = **0.308 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 5,068,800B  → 单次 **0.0006 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 0.933 | 2.5% | `generation_act_gate` (query_mem_op, memory): mem-op 76,032,000B  → 单次 **0.0095 ms** × 64 层 = **0.608 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 20,275,200B  → 单次 **0.0025 ms** × 64 层 = **0.162 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 20,275,200B  → 单次 **0.0025 ms** × 64 层 = **0.162 ms** |
| * GEMM | 1.963 | 5.3% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 495×51200×5120 (nvfp4)  → 单次 **0.0204 ms** × 64 层 = **1.305 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 495×5120×25600 (nvfp4)  → 单次 **0.0103 ms** × 64 层 = **0.658 ms** |
| **总计** | **36.973** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:36.97 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h20` (SOL), BS=26, TPOT=34.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 28.169 | 80.9% | `generation_attention` (query_generation_attention, memory): attn b=26 s=32176 n=64/n_kv=8 h=128  → 单次 **0.4169 ms** × 64 层 = **26.684 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 26×10240×5120 (fp8)  → 单次 **0.0129 ms** × 64 层 = **0.825 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 26×5120×8192 (fp8)  → 单次 **0.0103 ms** × 64 层 = **0.660 ms** |
| Logits + Other | 0.382 | 1.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 26×151936×5120 (float16)  → 单次 **0.3815 ms** × 1 层 = **0.381 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 266,240B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.096 | 0.3% | `generation_act_gate` (query_mem_op, memory): mem-op 3,993,600B  → 单次 **0.0010 ms** × 64 层 = **0.062 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 1,064,960B  → 单次 **0.0003 ms** × 64 层 = **0.017 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,064,960B  → 单次 **0.0003 ms** × 64 层 = **0.017 ms** |
| * GEMM | 6.173 | 17.7% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 26×51200×5120 (fp8)  → 单次 **0.0643 ms** × 64 层 = **4.115 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 26×5120×25600 (fp8)  → 单次 **0.0322 ms** × 64 层 = **2.058 ms** |
| **总计** | **34.819** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:34.82 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h20_96gb` (SOL), BS=15, TPOT=23.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16.874 | 71.9% | `generation_attention` (query_generation_attention, memory): attn b=15 s=32176 n=64/n_kv=8 h=128  → 单次 **0.2405 ms** × 64 层 = **15.395 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 15×10240×5120 (fp8)  → 单次 **0.0128 ms** × 64 层 = **0.822 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 15×5120×8192 (fp8)  → 单次 **0.0103 ms** × 64 层 = **0.658 ms** |
| Logits + Other | 0.381 | 1.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 15×151936×5120 (float16)  → 单次 **0.3806 ms** × 1 层 = **0.381 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 153,600B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.055 | 0.2% | `generation_act_gate` (query_mem_op, memory): mem-op 2,304,000B  → 单次 **0.0006 ms** × 64 层 = **0.036 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 614,400B  → 单次 **0.0001 ms** × 64 层 = **0.010 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 614,400B  → 单次 **0.0001 ms** × 64 层 = **0.010 ms** |
| * GEMM | 6.158 | 26.2% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 15×51200×5120 (fp8)  → 单次 **0.0641 ms** × 64 层 = **4.105 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 15×5120×25600 (fp8)  → 单次 **0.0321 ms** × 64 层 = **2.053 ms** |
| **总计** | **23.469** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:23.47 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `gb300` (SOL), BS=64, TPOT=36.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 34.096 | 94.2% | `generation_attention` (query_generation_attention, memory): attn b=64 s=32176 n=64/n_kv=8 h=128  → 单次 **0.5260 ms** × 64 层 = **33.663 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 64×10240×5120 (nvfp4)  → 单次 **0.0038 ms** × 64 层 = **0.240 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 64×5120×8192 (nvfp4)  → 单次 **0.0030 ms** × 64 层 = **0.193 ms** |
| Logits + Other | 0.197 | 0.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 64×151936×5120 (float16)  → 单次 **0.1970 ms** × 1 层 = **0.197 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 655,360B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.121 | 0.3% | `generation_act_gate` (query_mem_op, memory): mem-op 9,830,400B  → 单次 **0.0012 ms** × 64 层 = **0.079 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 2,621,440B  → 单次 **0.0003 ms** × 64 层 = **0.021 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 2,621,440B  → 单次 **0.0003 ms** × 64 层 = **0.021 ms** |
| * GEMM | 1.795 | 5.0% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 64×51200×5120 (nvfp4)  → 单次 **0.0187 ms** × 64 层 = **1.196 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 64×5120×25600 (nvfp4)  → 单次 **0.0094 ms** × 64 层 = **0.599 ms** |
| **总计** | **36.208** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:36.21 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `b200_sxm` (SOL), BS=39, TPOT=23.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.943 | 91.1% | `generation_attention` (query_generation_attention, memory): attn b=39 s=32176 n=64/n_kv=8 h=128  → 单次 **0.3205 ms** × 64 层 = **20.513 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 39×10240×5120 (nvfp4)  → 单次 **0.0037 ms** × 64 层 = **0.239 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 39×5120×8192 (nvfp4)  → 单次 **0.0030 ms** × 64 层 = **0.191 ms** |
| Logits + Other | 0.196 | 0.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 39×151936×5120 (float16)  → 单次 **0.1960 ms** × 1 层 = **0.196 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 399,360B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.073 | 0.3% | `generation_act_gate` (query_mem_op, memory): mem-op 5,990,400B  → 单次 **0.0007 ms** × 64 层 = **0.048 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 1,597,440B  → 单次 **0.0002 ms** × 64 层 = **0.013 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,597,440B  → 单次 **0.0002 ms** × 64 层 = **0.013 ms** |
| * GEMM | 1.785 | 7.8% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 39×51200×5120 (nvfp4)  → 单次 **0.0186 ms** × 64 层 = **1.190 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 39×5120×25600 (nvfp4)  → 单次 **0.0093 ms** × 64 层 = **0.595 ms** |
| **总计** | **22.997** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:23.00 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `mi308x` (SOL), BS=39, TPOT=37.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 32.124 | 86.0% | `generation_attention` (query_generation_attention, memory): attn b=39 s=32176 n=64/n_kv=8 h=128  → 单次 **0.4838 ms** × 64 层 = **30.964 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 39×10240×5120 (fp8)  → 单次 **0.0101 ms** × 64 层 = **0.645 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 39×5120×8192 (fp8)  → 单次 **0.0081 ms** × 64 层 = **0.516 ms** |
| Logits + Other | 0.299 | 0.8% | `generation_logits_gemm` (query_gemm, compute): GEMM 39×151936×5120 (float16)  → 单次 **0.2989 ms** × 1 层 = **0.299 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 399,360B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.111 | 0.3% | `generation_act_gate` (query_mem_op, memory): mem-op 5,990,400B  → 单次 **0.0011 ms** × 64 层 = **0.072 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 1,597,440B  → 单次 **0.0003 ms** × 64 层 = **0.019 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,597,440B  → 单次 **0.0003 ms** × 64 层 = **0.019 ms** |
| * GEMM | 4.835 | 12.9% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 39×51200×5120 (fp8)  → 单次 **0.0504 ms** × 64 层 = **3.223 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 39×5120×25600 (fp8)  → 单次 **0.0252 ms** × 64 层 = **1.612 ms** |
| **总计** | **37.369** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:37.37 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h100_sxm` (SOL), BS=11, TPOT=23.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.626 | 66.0% | `generation_attention` (query_generation_attention, memory): attn b=11 s=32176 n=64/n_kv=8 h=128  → 单次 **0.2159 ms** × 64 层 = **13.817 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 11×10240×5120 (fp8)  → 单次 **0.0157 ms** × 64 层 = **1.005 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 11×5120×8192 (fp8)  → 单次 **0.0126 ms** × 64 层 = **0.804 ms** |
| Logits + Other | 0.465 | 2.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 11×151936×5120 (float16)  → 单次 **0.4655 ms** × 1 层 = **0.465 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 112,640B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.049 | 0.2% | `generation_act_gate` (query_mem_op, memory): mem-op 1,689,600B  → 单次 **0.0005 ms** × 64 层 = **0.032 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 450,560B  → 单次 **0.0001 ms** × 64 层 = **0.009 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 450,560B  → 单次 **0.0001 ms** × 64 层 = **0.009 ms** |
| * GEMM | 7.530 | 31.8% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 11×51200×5120 (fp8)  → 单次 **0.0784 ms** × 64 层 = **5.020 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 11×5120×25600 (fp8)  → 单次 **0.0392 ms** × 64 层 = **2.511 ms** |
| **总计** | **23.671** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:23.67 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `gb200` (SOL), BS=41, TPOT=24.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21.995 | 91.4% | `generation_attention` (query_generation_attention, memory): attn b=41 s=32176 n=64/n_kv=8 h=128  → 单次 **0.3370 ms** × 64 层 = **21.565 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 41×10240×5120 (nvfp4)  → 单次 **0.0037 ms** × 64 层 = **0.239 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 41×5120×8192 (nvfp4)  → 单次 **0.0030 ms** × 64 层 = **0.191 ms** |
| Logits + Other | 0.196 | 0.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 41×151936×5120 (float16)  → 单次 **0.1961 ms** × 1 层 = **0.196 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 419,840B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.077 | 0.3% | `generation_act_gate` (query_mem_op, memory): mem-op 6,297,600B  → 单次 **0.0008 ms** × 64 层 = **0.050 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 1,679,360B  → 单次 **0.0002 ms** × 64 层 = **0.013 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,679,360B  → 单次 **0.0002 ms** × 64 层 = **0.013 ms** |
| * GEMM | 1.786 | 7.4% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 41×51200×5120 (nvfp4)  → 单次 **0.0186 ms** × 64 层 = **1.190 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 41×5120×25600 (nvfp4)  → 单次 **0.0093 ms** × 64 层 = **0.595 ms** |
| **总计** | **24.054** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:24.05 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h800_sxm` (SOL), BS=11, TPOT=23.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.626 | 66.0% | `generation_attention` (query_generation_attention, memory): attn b=11 s=32176 n=64/n_kv=8 h=128  → 单次 **0.2159 ms** × 64 层 = **13.817 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 11×10240×5120 (fp8)  → 单次 **0.0157 ms** × 64 层 = **1.005 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 11×5120×8192 (fp8)  → 单次 **0.0126 ms** × 64 层 = **0.804 ms** |
| Logits + Other | 0.465 | 2.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 11×151936×5120 (float16)  → 单次 **0.4655 ms** × 1 层 = **0.465 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 112,640B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.049 | 0.2% | `generation_act_gate` (query_mem_op, memory): mem-op 1,689,600B  → 单次 **0.0005 ms** × 64 层 = **0.032 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 450,560B  → 单次 **0.0001 ms** × 64 层 = **0.009 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 450,560B  → 单次 **0.0001 ms** × 64 层 = **0.009 ms** |
| * GEMM | 7.530 | 31.8% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 11×51200×5120 (fp8)  → 单次 **0.0784 ms** × 64 层 = **5.020 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 11×5120×25600 (fp8)  → 单次 **0.0392 ms** × 64 层 = **2.511 ms** |
| **总计** | **23.671** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:23.67 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `mi355x` (SOL), BS=67, TPOT=37.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.674 | 94.4% | `generation_attention` (query_generation_attention, memory): attn b=67 s=32176 n=64/n_kv=8 h=128  → 单次 **0.5506 ms** × 64 层 = **35.241 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 67×10240×5120 (nvfp4)  → 单次 **0.0038 ms** × 64 层 = **0.241 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 67×5120×8192 (nvfp4)  → 单次 **0.0030 ms** × 64 层 = **0.193 ms** |
| Logits + Other | 0.197 | 0.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 67×151936×5120 (float16)  → 单次 **0.1971 ms** × 1 层 = **0.197 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 686,080B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.126 | 0.3% | `generation_act_gate` (query_mem_op, memory): mem-op 10,291,200B  → 单次 **0.0013 ms** × 64 层 = **0.082 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 2,744,320B  → 单次 **0.0003 ms** × 64 层 = **0.022 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 2,744,320B  → 单次 **0.0003 ms** × 64 层 = **0.022 ms** |
| * GEMM | 1.796 | 4.8% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 67×51200×5120 (nvfp4)  → 单次 **0.0187 ms** × 64 层 = **1.197 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 67×5120×25600 (nvfp4)  → 单次 **0.0094 ms** × 64 层 = **0.599 ms** |
| **总计** | **37.793** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:37.79 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `ascend_950pr` (SOL), BS=14, TPOT=48.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 38.951 | 79.6% | `generation_attention` (query_generation_attention, memory): attn b=14 s=32176 n=64/n_kv=8 h=128  → 单次 **0.5753 ms** × 64 层 = **36.819 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 14×10240×5120 (nvfp4)  → 单次 **0.0185 ms** × 64 层 = **1.184 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 14×5120×8192 (nvfp4)  → 单次 **0.0148 ms** × 64 层 = **0.948 ms** |
| Logits + Other | 0.975 | 2.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 14×151936×5120 (float16)  → 单次 **0.9751 ms** × 1 层 = **0.975 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 143,360B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.132 | 0.3% | `generation_act_gate` (query_mem_op, memory): mem-op 2,150,400B  → 单次 **0.0013 ms** × 64 层 = **0.086 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 573,440B  → 单次 **0.0004 ms** × 64 层 = **0.023 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 573,440B  → 单次 **0.0004 ms** × 64 层 = **0.023 ms** |
| * GEMM | 8.875 | 18.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 14×51200×5120 (nvfp4)  → 单次 **0.0924 ms** × 64 层 = **5.916 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 14×5120×25600 (nvfp4)  → 单次 **0.0462 ms** × 64 层 = **2.959 ms** |
| **总计** | **48.933** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.93 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `b300_sxm` (SOL), BS=67, TPOT=37.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.674 | 94.4% | `generation_attention` (query_generation_attention, memory): attn b=67 s=32176 n=64/n_kv=8 h=128  → 单次 **0.5506 ms** × 64 层 = **35.241 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 67×10240×5120 (nvfp4)  → 单次 **0.0038 ms** × 64 层 = **0.241 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 67×5120×8192 (nvfp4)  → 单次 **0.0030 ms** × 64 层 = **0.193 ms** |
| Logits + Other | 0.197 | 0.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 67×151936×5120 (float16)  → 单次 **0.1971 ms** × 1 层 = **0.197 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 686,080B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.126 | 0.3% | `generation_act_gate` (query_mem_op, memory): mem-op 10,291,200B  → 单次 **0.0013 ms** × 64 层 = **0.082 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 2,744,320B  → 单次 **0.0003 ms** × 64 层 = **0.022 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 2,744,320B  → 单次 **0.0003 ms** × 64 层 = **0.022 ms** |
| * GEMM | 1.796 | 4.8% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 67×51200×5120 (nvfp4)  → 单次 **0.0187 ms** × 64 层 = **1.197 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 67×5120×25600 (nvfp4)  → 单次 **0.0094 ms** × 64 层 = **0.599 ms** |
| **总计** | **37.793** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:37.79 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h200_sxm` (SOL), BS=26, TPOT=29.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.061 | 80.9% | `generation_attention` (query_generation_attention, memory): attn b=26 s=32176 n=64/n_kv=8 h=128  → 单次 **0.3561 ms** × 64 层 = **22.793 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 26×10240×5120 (fp8)  → 单次 **0.0110 ms** × 64 层 = **0.704 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 26×5120×8192 (fp8)  → 单次 **0.0088 ms** × 64 层 = **0.564 ms** |
| Logits + Other | 0.326 | 1.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 26×151936×5120 (float16)  → 单次 **0.3258 ms** × 1 层 = **0.326 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 266,240B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.082 | 0.3% | `generation_act_gate` (query_mem_op, memory): mem-op 3,993,600B  → 单次 **0.0008 ms** × 64 层 = **0.053 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 1,064,960B  → 单次 **0.0002 ms** × 64 层 = **0.014 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,064,960B  → 单次 **0.0002 ms** × 64 层 = **0.014 ms** |
| * GEMM | 5.273 | 17.7% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 26×51200×5120 (fp8)  → 单次 **0.0549 ms** × 64 层 = **3.515 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 26×5120×25600 (fp8)  → 单次 **0.0275 ms** × 64 层 = **1.758 ms** |
| **总计** | **29.741** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:29.74 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `ppu_m890p` (SOL), BS=30, TPOT=42.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 38.137 | 88.9% | `generation_attention` (query_generation_attention, memory): attn b=30 s=32176 n=64/n_kv=8 h=128  → 单次 **0.5801 ms** × 64 层 = **37.128 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 30×10240×5120 (nvfp4)  → 单次 **0.0088 ms** × 64 层 = **0.560 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 30×5120×8192 (nvfp4)  → 单次 **0.0070 ms** × 64 层 = **0.448 ms** |
| Logits + Other | 0.460 | 1.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 30×151936×5120 (float16)  → 单次 **0.4604 ms** × 1 层 = **0.460 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 307,200B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.133 | 0.3% | `generation_act_gate` (query_mem_op, memory): mem-op 4,608,000B  → 单次 **0.0014 ms** × 64 层 = **0.087 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 1,228,800B  → 单次 **0.0004 ms** × 64 层 = **0.023 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,228,800B  → 单次 **0.0004 ms** × 64 层 = **0.023 ms** |
| * GEMM | 4.191 | 9.8% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 30×51200×5120 (nvfp4)  → 单次 **0.0436 ms** × 64 层 = **2.794 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 30×5120×25600 (nvfp4)  → 单次 **0.0218 ms** × 64 层 = **1.398 ms** |
| **总计** | **42.921** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:42.92 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx_pro_6000` (SOL), BS=14, TPOT=49.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 39.024 | 79.6% | `generation_attention` (query_generation_attention, memory): attn b=14 s=32176 n=64/n_kv=8 h=128  → 单次 **0.5764 ms** × 64 层 = **36.888 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 14×10240×5120 (nvfp4)  → 单次 **0.0185 ms** × 64 层 = **1.187 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 14×5120×8192 (nvfp4)  → 单次 **0.0148 ms** × 64 层 = **0.950 ms** |
| Logits + Other | 0.977 | 2.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 14×151936×5120 (float16)  → 单次 **0.9770 ms** × 1 层 = **0.977 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 143,360B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.132 | 0.3% | `generation_act_gate` (query_mem_op, memory): mem-op 2,150,400B  → 单次 **0.0013 ms** × 64 层 = **0.086 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 573,440B  → 单次 **0.0004 ms** × 64 层 = **0.023 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 573,440B  → 单次 **0.0004 ms** × 64 层 = **0.023 ms** |
| * GEMM | 8.891 | 18.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 14×51200×5120 (nvfp4)  → 单次 **0.0926 ms** × 64 层 = **5.927 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 14×5120×25600 (nvfp4)  → 单次 **0.0463 ms** × 64 层 = **2.964 ms** |
| **总计** | **49.025** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.03 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `l20` (SOL), BS=2, TPOT=47.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16.735 | 35.1% | `generation_attention` (query_generation_attention, memory): attn b=2 s=32176 n=64/n_kv=8 h=128  → 单次 **0.1522 ms** × 64 层 = **9.740 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 2×10240×5120 (fp8)  → 单次 **0.0607 ms** × 64 层 = **3.886 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 2×5120×8192 (fp8)  → 单次 **0.0486 ms** × 64 层 = **3.109 ms** |
| Logits + Other | 1.801 | 3.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 2×151936×5120 (float16)  → 单次 **1.8015 ms** × 1 层 = **1.801 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 20,480B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.035 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 307,200B  → 单次 **0.0004 ms** × 64 层 = **0.023 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 81,920B  → 单次 **0.0001 ms** × 64 层 = **0.006 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 81,920B  → 单次 **0.0001 ms** × 64 层 = **0.006 ms** |
| * GEMM | 29.140 | 61.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 2×51200×5120 (fp8)  → 单次 **0.3035 ms** × 64 层 = **19.426 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 2×5120×25600 (fp8)  → 单次 **0.1518 ms** × 64 层 = **9.714 ms** |
| **总计** | **47.712** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:47.71 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `ppu_m530` (SOL), BS=10, TPOT=25.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 18.953 | 74.1% | `generation_attention` (query_generation_attention, memory): attn b=10 s=32176 n=64/n_kv=8 h=128  → 单次 **0.2739 ms** × 64 层 = **17.533 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 10×10240×5120 (nvfp4)  → 单次 **0.0123 ms** × 64 层 = **0.789 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 10×5120×8192 (nvfp4)  → 单次 **0.0099 ms** × 64 层 = **0.631 ms** |
| Logits + Other | 0.650 | 2.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 10×151936×5120 (float16)  → 单次 **0.6496 ms** × 1 层 = **0.650 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 102,400B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.063 | 0.2% | `generation_act_gate` (query_mem_op, memory): mem-op 1,536,000B  → 单次 **0.0006 ms** × 64 层 = **0.041 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 409,600B  → 单次 **0.0002 ms** × 64 层 = **0.011 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 409,600B  → 单次 **0.0002 ms** × 64 层 = **0.011 ms** |
| * GEMM | 5.911 | 23.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 10×51200×5120 (nvfp4)  → 单次 **0.0616 ms** × 64 层 = **3.941 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 10×5120×25600 (nvfp4)  → 单次 **0.0308 ms** × 64 层 = **1.971 ms** |
| **总计** | **25.576** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:25.58 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx4090` (SOL), BS=1, TPOT=36.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 10.169 | 27.7% | `generation_attention` (query_generation_attention, memory): attn b=1 s=32193 n=64/n_kv=8 h=128  → 单次 **0.0652 ms** × 64 层 = **4.176 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 1×10240×5120 (fp8)  → 单次 **0.0520 ms** × 64 层 = **3.330 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×5120×8192 (fp8)  → 单次 **0.0416 ms** × 64 层 = **2.664 ms** |
| Logits + Other | 1.544 | 4.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **1.5438 ms** × 1 层 = **1.544 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 10,240B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.015 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 153,600B  → 单次 **0.0002 ms** × 64 层 = **0.010 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 40,960B  → 单次 **0.0000 ms** × 64 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 40,960B  → 单次 **0.0000 ms** × 64 层 = **0.003 ms** |
| * GEMM | 24.972 | 68.0% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×51200×5120 (fp8)  → 单次 **0.2601 ms** × 64 层 = **16.648 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×5120×25600 (fp8)  → 单次 **0.1301 ms** × 64 层 = **8.324 ms** |
| **总计** | **36.700** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:36.70 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx4090_48gb` (SOL), BS=2, TPOT=40.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14.344 | 35.1% | `generation_attention` (query_generation_attention, memory): attn b=2 s=32176 n=64/n_kv=8 h=128  → 单次 **0.1305 ms** × 64 层 = **8.349 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 2×10240×5120 (fp8)  → 单次 **0.0520 ms** × 64 层 = **3.331 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 2×5120×8192 (fp8)  → 单次 **0.0416 ms** × 64 层 = **2.665 ms** |
| Logits + Other | 1.544 | 3.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 2×151936×5120 (float16)  → 单次 **1.5441 ms** × 1 层 = **1.544 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 20,480B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.030 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 307,200B  → 单次 **0.0003 ms** × 64 层 = **0.020 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 81,920B  → 单次 **0.0001 ms** × 64 层 = **0.005 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 81,920B  → 单次 **0.0001 ms** × 64 层 = **0.005 ms** |
| * GEMM | 24.977 | 61.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 2×51200×5120 (fp8)  → 单次 **0.2602 ms** × 64 层 = **16.651 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 2×5120×25600 (fp8)  → 单次 **0.1301 ms** × 64 层 = **8.326 ms** |
| **总计** | **40.896** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:40.90 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `ppu_m890l` (SOL), BS=18, TPOT=28.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.282 | 83.1% | `generation_attention` (query_generation_attention, memory): attn b=18 s=32176 n=64/n_kv=8 h=128  → 单次 **0.3481 ms** × 64 层 = **22.277 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 18×10240×5120 (nvfp4)  → 单次 **0.0087 ms** × 64 层 = **0.558 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 18×5120×8192 (nvfp4)  → 单次 **0.0070 ms** × 64 层 = **0.447 ms** |
| Logits + Other | 0.459 | 1.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 18×151936×5120 (float16)  → 单次 **0.4593 ms** × 1 层 = **0.459 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 184,320B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.080 | 0.3% | `generation_act_gate` (query_mem_op, memory): mem-op 2,764,800B  → 单次 **0.0008 ms** × 64 层 = **0.052 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 737,280B  → 单次 **0.0002 ms** × 64 层 = **0.014 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 737,280B  → 单次 **0.0002 ms** × 64 层 = **0.014 ms** |
| * GEMM | 4.180 | 14.9% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 18×51200×5120 (nvfp4)  → 单次 **0.0435 ms** × 64 层 = **2.786 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 18×5120×25600 (nvfp4)  → 单次 **0.0218 ms** × 64 层 = **1.394 ms** |
| **总计** | **28.001** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:28.00 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx5090` (SOL), BS=2, TPOT=15.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.564 | 42.9% | `generation_attention` (query_generation_attention, memory): attn b=2 s=32176 n=64/n_kv=8 h=128  → 单次 **0.0731 ms** × 64 层 = **4.675 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 2×10240×5120 (nvfp4)  → 单次 **0.0164 ms** × 64 层 = **1.049 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 2×5120×8192 (nvfp4)  → 单次 **0.0131 ms** × 64 层 = **0.839 ms** |
| Logits + Other | 0.865 | 5.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 2×151936×5120 (float16)  → 单次 **0.8647 ms** × 1 层 = **0.865 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 20,480B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.017 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 307,200B  → 单次 **0.0002 ms** × 64 层 = **0.011 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 81,920B  → 单次 **0.0000 ms** × 64 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 81,920B  → 单次 **0.0000 ms** × 64 层 = **0.003 ms** |
| * GEMM | 7.868 | 51.4% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 2×51200×5120 (nvfp4)  → 单次 **0.0820 ms** × 64 层 = **5.245 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 2×5120×25600 (nvfp4)  → 单次 **0.0410 ms** × 64 层 = **2.623 ms** |
| **总计** | **15.313** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:15.31 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx_pro_5000` (SOL), BS=11, TPOT=48.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 36.976 | 75.7% | `generation_attention` (query_generation_attention, memory): attn b=11 s=32176 n=64/n_kv=8 h=128  → 单次 **0.5381 ms** × 64 层 = **34.439 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 11×10240×5120 (nvfp4)  → 单次 **0.0220 ms** × 64 层 = **1.409 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 11×5120×8192 (nvfp4)  → 单次 **0.0176 ms** × 64 层 = **1.127 ms** |
| Logits + Other | 1.160 | 2.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 11×151936×5120 (float16)  → 单次 **1.1602 ms** × 1 层 = **1.160 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 112,640B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.123 | 0.3% | `generation_act_gate` (query_mem_op, memory): mem-op 1,689,600B  → 单次 **0.0013 ms** × 64 层 = **0.080 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 450,560B  → 单次 **0.0003 ms** × 64 层 = **0.021 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 450,560B  → 单次 **0.0003 ms** × 64 层 = **0.021 ms** |
| * GEMM | 10.558 | 21.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 11×51200×5120 (nvfp4)  → 单次 **0.1100 ms** × 64 层 = **7.038 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 11×5120×25600 (nvfp4)  → 单次 **0.0550 ms** × 64 层 = **3.520 ms** |
| **总计** | **48.818** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.82 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h20` (SOL), BS=13, TPOT=34.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 28.120 | 81.0% | `generation_attention` (query_generation_attention, memory): attn b=13 s=64176 n=64/n_kv=8 h=128  → 单次 **0.4163 ms** × 64 层 = **26.641 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 13×10240×5120 (fp8)  → 单次 **0.0128 ms** × 64 层 = **0.822 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 13×5120×8192 (fp8)  → 单次 **0.0103 ms** × 64 层 = **0.657 ms** |
| Logits + Other | 0.380 | 1.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 13×151936×5120 (float16)  → 单次 **0.3805 ms** × 1 层 = **0.380 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 133,120B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.048 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 1,996,800B  → 单次 **0.0005 ms** × 64 层 = **0.031 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 532,480B  → 单次 **0.0001 ms** × 64 层 = **0.008 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 532,480B  → 单次 **0.0001 ms** × 64 层 = **0.008 ms** |
| * GEMM | 6.156 | 17.7% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 13×51200×5120 (fp8)  → 单次 **0.0641 ms** × 64 层 = **4.103 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 13×5120×25600 (fp8)  → 单次 **0.0321 ms** × 64 层 = **2.052 ms** |
| **总计** | **34.704** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:34.70 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h100_sxm` (SOL), BS=5, TPOT=22.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14.346 | 64.2% | `generation_attention` (query_generation_attention, memory): attn b=5 s=64176 n=64/n_kv=8 h=128  → 单次 **0.1959 ms** × 64 层 = **12.541 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 5×10240×5120 (fp8)  → 单次 **0.0157 ms** × 64 层 = **1.003 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 5×5120×8192 (fp8)  → 单次 **0.0125 ms** × 64 层 = **0.803 ms** |
| Logits + Other | 0.465 | 2.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 5×151936×5120 (float16)  → 单次 **0.4649 ms** × 1 层 = **0.465 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 51,200B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.022 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 768,000B  → 单次 **0.0002 ms** × 64 层 = **0.015 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 204,800B  → 单次 **0.0001 ms** × 64 层 = **0.004 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 204,800B  → 单次 **0.0001 ms** × 64 层 = **0.004 ms** |
| * GEMM | 7.521 | 33.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 5×51200×5120 (fp8)  → 单次 **0.0783 ms** × 64 层 = **5.014 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 5×5120×25600 (fp8)  → 单次 **0.0392 ms** × 64 层 = **2.507 ms** |
| **总计** | **22.354** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:22.35 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `gb200` (SOL), BS=20, TPOT=23.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21.433 | 91.4% | `generation_attention` (query_generation_attention, memory): attn b=20 s=64176 n=64/n_kv=8 h=128  → 单次 **0.3282 ms** × 64 层 = **21.005 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 20×10240×5120 (nvfp4)  → 单次 **0.0037 ms** × 64 层 = **0.237 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 20×5120×8192 (nvfp4)  → 单次 **0.0030 ms** × 64 层 = **0.190 ms** |
| Logits + Other | 0.195 | 0.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 20×151936×5120 (float16)  → 单次 **0.1953 ms** × 1 层 = **0.195 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 204,800B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.038 | 0.2% | `generation_act_gate` (query_mem_op, memory): mem-op 3,072,000B  → 单次 **0.0004 ms** × 64 层 = **0.025 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 819,200B  → 单次 **0.0001 ms** × 64 层 = **0.007 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 819,200B  → 单次 **0.0001 ms** × 64 层 = **0.007 ms** |
| * GEMM | 1.777 | 7.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 20×51200×5120 (nvfp4)  → 单次 **0.0185 ms** × 64 层 = **1.185 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 20×5120×25600 (nvfp4)  → 单次 **0.0093 ms** × 64 层 = **0.593 ms** |
| **总计** | **23.443** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:23.44 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `gb300` (SOL), BS=32, TPOT=36.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 34.037 | 94.4% | `generation_attention` (query_generation_attention, memory): attn b=32 s=64176 n=64/n_kv=8 h=128  → 单次 **0.5251 ms** × 64 层 = **33.609 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 32×10240×5120 (nvfp4)  → 单次 **0.0037 ms** × 64 层 = **0.238 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 32×5120×8192 (nvfp4)  → 单次 **0.0030 ms** × 64 层 = **0.191 ms** |
| Logits + Other | 0.196 | 0.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 32×151936×5120 (float16)  → 单次 **0.1957 ms** × 1 层 = **0.196 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 327,680B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.060 | 0.2% | `generation_act_gate` (query_mem_op, memory): mem-op 4,915,200B  → 单次 **0.0006 ms** × 64 层 = **0.039 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 1,310,720B  → 单次 **0.0002 ms** × 64 层 = **0.010 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,310,720B  → 单次 **0.0002 ms** × 64 层 = **0.010 ms** |
| * GEMM | 1.782 | 4.9% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 32×51200×5120 (nvfp4)  → 单次 **0.0186 ms** × 64 层 = **1.188 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 32×5120×25600 (nvfp4)  → 单次 **0.0093 ms** × 64 层 = **0.594 ms** |
| **总计** | **36.076** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:36.08 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `b300_sxm` (SOL), BS=33, TPOT=37.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.088 | 94.5% | `generation_attention` (query_generation_attention, memory): attn b=33 s=64176 n=64/n_kv=8 h=128  → 单次 **0.5415 ms** × 64 层 = **34.659 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 33×10240×5120 (nvfp4)  → 单次 **0.0037 ms** × 64 层 = **0.238 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 33×5120×8192 (nvfp4)  → 单次 **0.0030 ms** × 64 层 = **0.191 ms** |
| Logits + Other | 0.196 | 0.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 33×151936×5120 (float16)  → 单次 **0.1958 ms** × 1 层 = **0.196 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 337,920B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.062 | 0.2% | `generation_act_gate` (query_mem_op, memory): mem-op 5,068,800B  → 单次 **0.0006 ms** × 64 层 = **0.041 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 1,351,680B  → 单次 **0.0002 ms** × 64 层 = **0.011 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,351,680B  → 单次 **0.0002 ms** × 64 层 = **0.011 ms** |
| * GEMM | 1.782 | 4.8% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 33×51200×5120 (nvfp4)  → 单次 **0.0186 ms** × 64 层 = **1.188 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 33×5120×25600 (nvfp4)  → 单次 **0.0093 ms** × 64 层 = **0.594 ms** |
| **总计** | **37.128** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:37.13 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `b200_sxm` (SOL), BS=19, TPOT=22.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.382 | 91.0% | `generation_attention` (query_generation_attention, memory): attn b=19 s=64176 n=64/n_kv=8 h=128  → 单次 **0.3118 ms** × 64 层 = **19.955 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 19×10240×5120 (nvfp4)  → 单次 **0.0037 ms** × 64 层 = **0.237 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 19×5120×8192 (nvfp4)  → 单次 **0.0030 ms** × 64 层 = **0.190 ms** |
| Logits + Other | 0.195 | 0.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 19×151936×5120 (float16)  → 单次 **0.1952 ms** × 1 层 = **0.195 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 194,560B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.036 | 0.2% | `generation_act_gate` (query_mem_op, memory): mem-op 2,918,400B  → 单次 **0.0004 ms** × 64 层 = **0.023 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 778,240B  → 单次 **0.0001 ms** × 64 层 = **0.006 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 778,240B  → 单次 **0.0001 ms** × 64 层 = **0.006 ms** |
| * GEMM | 1.777 | 7.9% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 19×51200×5120 (nvfp4)  → 单次 **0.0185 ms** × 64 层 = **1.184 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 19×5120×25600 (nvfp4)  → 单次 **0.0093 ms** × 64 层 = **0.592 ms** |
| **总计** | **22.390** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:22.39 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h200_sxm` (SOL), BS=13, TPOT=29.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.019 | 81.0% | `generation_attention` (query_generation_attention, memory): attn b=13 s=64176 n=64/n_kv=8 h=128  → 单次 **0.3556 ms** × 64 层 = **22.756 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 13×10240×5120 (fp8)  → 单次 **0.0110 ms** × 64 层 = **0.702 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 13×5120×8192 (fp8)  → 单次 **0.0088 ms** × 64 层 = **0.562 ms** |
| Logits + Other | 0.325 | 1.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 13×151936×5120 (float16)  → 单次 **0.3250 ms** × 1 层 = **0.325 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 133,120B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.041 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 1,996,800B  → 单次 **0.0004 ms** × 64 层 = **0.027 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 532,480B  → 单次 **0.0001 ms** × 64 层 = **0.007 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 532,480B  → 单次 **0.0001 ms** × 64 层 = **0.007 ms** |
| * GEMM | 5.258 | 17.7% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 13×51200×5120 (fp8)  → 单次 **0.0548 ms** × 64 层 = **3.505 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 13×5120×25600 (fp8)  → 单次 **0.0274 ms** × 64 层 = **1.753 ms** |
| **总计** | **29.643** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:29.64 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx_pro_5000` (SOL), BS=5, TPOT=45.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 33.790 | 74.2% | `generation_attention` (query_generation_attention, memory): attn b=5 s=64176 n=64/n_kv=8 h=128  → 单次 **0.4884 ms** × 64 层 = **31.258 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 5×10240×5120 (nvfp4)  → 单次 **0.0220 ms** × 64 层 = **1.406 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 5×5120×8192 (nvfp4)  → 单次 **0.0176 ms** × 64 层 = **1.125 ms** |
| Logits + Other | 1.159 | 2.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 5×151936×5120 (float16)  → 单次 **1.1588 ms** × 1 层 = **1.159 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 51,200B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.056 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 768,000B  → 单次 **0.0006 ms** × 64 层 = **0.037 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 204,800B  → 单次 **0.0002 ms** × 64 层 = **0.010 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 204,800B  → 单次 **0.0002 ms** × 64 层 = **0.010 ms** |
| * GEMM | 10.544 | 23.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 5×51200×5120 (nvfp4)  → 单次 **0.1098 ms** × 64 层 = **7.029 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 5×5120×25600 (nvfp4)  → 单次 **0.0549 ms** × 64 层 = **3.515 ms** |
| **总计** | **45.549** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:45.55 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h20_96gb` (SOL), BS=7, TPOT=22.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.821 | 70.7% | `generation_attention` (query_generation_attention, memory): attn b=7 s=64176 n=64/n_kv=8 h=128  → 单次 **0.2241 ms** × 64 层 = **14.345 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 7×10240×5120 (fp8)  → 单次 **0.0128 ms** × 64 层 = **0.820 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 7×5120×8192 (fp8)  → 单次 **0.0103 ms** × 64 层 = **0.656 ms** |
| Logits + Other | 0.380 | 1.7% | `generation_logits_gemm` (query_gemm, memory): GEMM 7×151936×5120 (float16)  → 单次 **0.3800 ms** × 1 层 = **0.380 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 71,680B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.026 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 1,075,200B  → 单次 **0.0003 ms** × 64 层 = **0.017 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 286,720B  → 单次 **0.0001 ms** × 64 层 = **0.004 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 286,720B  → 单次 **0.0001 ms** × 64 层 = **0.004 ms** |
| * GEMM | 6.148 | 27.5% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 7×51200×5120 (fp8)  → 单次 **0.0640 ms** × 64 层 = **4.098 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 7×5120×25600 (fp8)  → 单次 **0.0320 ms** × 64 层 = **2.049 ms** |
| **总计** | **22.375** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:22.37 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h800_sxm` (SOL), BS=5, TPOT=22.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14.346 | 64.2% | `generation_attention` (query_generation_attention, memory): attn b=5 s=64176 n=64/n_kv=8 h=128  → 单次 **0.1959 ms** × 64 层 = **12.541 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 5×10240×5120 (fp8)  → 单次 **0.0157 ms** × 64 层 = **1.003 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 5×5120×8192 (fp8)  → 单次 **0.0125 ms** × 64 层 = **0.803 ms** |
| Logits + Other | 0.465 | 2.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 5×151936×5120 (float16)  → 单次 **0.4649 ms** × 1 层 = **0.465 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 51,200B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.022 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 768,000B  → 单次 **0.0002 ms** × 64 层 = **0.015 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 204,800B  → 单次 **0.0001 ms** × 64 层 = **0.004 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 204,800B  → 单次 **0.0001 ms** × 64 层 = **0.004 ms** |
| * GEMM | 7.521 | 33.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 5×51200×5120 (fp8)  → 单次 **0.0783 ms** × 64 层 = **5.014 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 5×5120×25600 (fp8)  → 单次 **0.0392 ms** × 64 层 = **2.507 ms** |
| **总计** | **22.354** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:22.35 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx5090` (SOL), BS=1, TPOT=15.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.556 | 42.9% | `generation_attention` (query_generation_attention, memory): attn b=1 s=64176 n=64/n_kv=8 h=128  → 单次 **0.0729 ms** × 64 层 = **4.668 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 1×10240×5120 (nvfp4)  → 单次 **0.0164 ms** × 64 层 = **1.049 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×5120×8192 (nvfp4)  → 单次 **0.0131 ms** × 64 层 = **0.839 ms** |
| Logits + Other | 0.865 | 5.7% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **0.8645 ms** × 1 层 = **0.865 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 10,240B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.008 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 153,600B  → 单次 **0.0001 ms** × 64 层 = **0.005 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 40,960B  → 单次 **0.0000 ms** × 64 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 40,960B  → 单次 **0.0000 ms** × 64 层 = **0.001 ms** |
| * GEMM | 7.866 | 51.4% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×51200×5120 (nvfp4)  → 单次 **0.0819 ms** × 64 层 = **5.244 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×5120×25600 (nvfp4)  → 单次 **0.0410 ms** × 64 层 = **2.622 ms** |
| **总计** | **15.295** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:15.29 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx4090` (SOL), BS=1, TPOT=40.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14.330 | 35.1% | `generation_attention` (query_generation_attention, memory): attn b=1 s=64193 n=64/n_kv=8 h=128  → 单次 **0.1303 ms** × 64 层 = **8.337 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 1×10240×5120 (fp8)  → 单次 **0.0520 ms** × 64 层 = **3.330 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×5120×8192 (fp8)  → 单次 **0.0416 ms** × 64 层 = **2.664 ms** |
| Logits + Other | 1.544 | 3.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **1.5438 ms** × 1 层 = **1.544 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 10,240B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.015 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 153,600B  → 单次 **0.0002 ms** × 64 层 = **0.010 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 40,960B  → 单次 **0.0000 ms** × 64 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 40,960B  → 单次 **0.0000 ms** × 64 层 = **0.003 ms** |
| * GEMM | 24.972 | 61.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×51200×5120 (fp8)  → 单次 **0.2601 ms** × 64 层 = **16.648 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×5120×25600 (fp8)  → 单次 **0.1301 ms** × 64 层 = **8.324 ms** |
| **总计** | **40.861** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:40.86 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `mi308x` (SOL), BS=19, TPOT=36.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.267 | 85.9% | `generation_attention` (query_generation_attention, memory): attn b=19 s=64176 n=64/n_kv=8 h=128  → 单次 **0.4706 ms** × 64 层 = **30.121 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 19×10240×5120 (fp8)  → 单次 **0.0099 ms** × 64 层 = **0.637 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 19×5120×8192 (fp8)  → 单次 **0.0080 ms** × 64 层 = **0.510 ms** |
| Logits + Other | 0.295 | 0.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 19×151936×5120 (float16)  → 单次 **0.2947 ms** × 1 层 = **0.295 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 194,560B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.054 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 2,918,400B  → 单次 **0.0006 ms** × 64 层 = **0.035 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 778,240B  → 单次 **0.0001 ms** × 64 层 = **0.009 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 778,240B  → 单次 **0.0001 ms** × 64 层 = **0.009 ms** |
| * GEMM | 4.768 | 13.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 19×51200×5120 (fp8)  → 单次 **0.0497 ms** × 64 层 = **3.178 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 19×5120×25600 (fp8)  → 单次 **0.0248 ms** × 64 层 = **1.590 ms** |
| **总计** | **36.384** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:36.38 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `ascend_950pr` (SOL), BS=7, TPOT=48.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 38.887 | 79.7% | `generation_attention` (query_generation_attention, memory): attn b=7 s=64176 n=64/n_kv=8 h=128  → 单次 **0.5744 ms** × 64 层 = **36.760 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 7×10240×5120 (nvfp4)  → 单次 **0.0185 ms** × 64 层 = **1.182 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 7×5120×8192 (nvfp4)  → 单次 **0.0148 ms** × 64 层 = **0.946 ms** |
| Logits + Other | 0.974 | 2.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 7×151936×5120 (float16)  → 单次 **0.9738 ms** × 1 层 = **0.974 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 71,680B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.066 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 1,075,200B  → 单次 **0.0007 ms** × 64 层 = **0.043 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 286,720B  → 单次 **0.0002 ms** × 64 层 = **0.011 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 286,720B  → 单次 **0.0002 ms** × 64 层 = **0.011 ms** |
| * GEMM | 8.861 | 18.2% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 7×51200×5120 (nvfp4)  → 单次 **0.0923 ms** × 64 层 = **5.907 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 7×5120×25600 (nvfp4)  → 单次 **0.0462 ms** × 64 层 = **2.954 ms** |
| **总计** | **48.788** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.79 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `ppu_m890l` (SOL), BS=9, TPOT=27.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.243 | 83.3% | `generation_attention` (query_generation_attention, memory): attn b=9 s=64176 n=64/n_kv=8 h=128  → 单次 **0.3475 ms** × 64 层 = **22.241 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 9×10240×5120 (nvfp4)  → 单次 **0.0087 ms** × 64 层 = **0.557 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 9×5120×8192 (nvfp4)  → 单次 **0.0070 ms** × 64 层 = **0.445 ms** |
| Logits + Other | 0.458 | 1.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 9×151936×5120 (float16)  → 单次 **0.4584 ms** × 1 层 = **0.458 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 92,160B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.040 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 1,382,400B  → 单次 **0.0004 ms** × 64 层 = **0.026 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 368,640B  → 单次 **0.0001 ms** × 64 层 = **0.007 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 368,640B  → 单次 **0.0001 ms** × 64 层 = **0.007 ms** |
| * GEMM | 4.172 | 14.9% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 9×51200×5120 (nvfp4)  → 单次 **0.0435 ms** × 64 层 = **2.781 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 9×5120×25600 (nvfp4)  → 单次 **0.0217 ms** × 64 层 = **1.391 ms** |
| **总计** | **27.913** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:27.91 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `l20` (SOL), BS=1, TPOT=47.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16.717 | 35.1% | `generation_attention` (query_generation_attention, memory): attn b=1 s=64176 n=64/n_kv=8 h=128  → 单次 **0.1519 ms** × 64 层 = **9.725 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 1×10240×5120 (fp8)  → 单次 **0.0607 ms** × 64 层 = **3.885 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×5120×8192 (fp8)  → 单次 **0.0486 ms** × 64 层 = **3.108 ms** |
| Logits + Other | 1.801 | 3.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **1.8011 ms** × 1 层 = **1.801 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 10,240B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.017 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 153,600B  → 单次 **0.0002 ms** × 64 层 = **0.011 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 40,960B  → 单次 **0.0000 ms** × 64 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 40,960B  → 单次 **0.0000 ms** × 64 层 = **0.003 ms** |
| * GEMM | 29.134 | 61.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×51200×5120 (fp8)  → 单次 **0.3035 ms** × 64 层 = **19.422 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×5120×25600 (fp8)  → 单次 **0.1517 ms** × 64 层 = **9.711 ms** |
| **总计** | **47.669** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:47.67 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx4090_48gb` (SOL), BS=1, TPOT=40.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14.329 | 35.1% | `generation_attention` (query_generation_attention, memory): attn b=1 s=64176 n=64/n_kv=8 h=128  → 单次 **0.1302 ms** × 64 层 = **8.335 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 1×10240×5120 (fp8)  → 单次 **0.0520 ms** × 64 层 = **3.330 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×5120×8192 (fp8)  → 单次 **0.0416 ms** × 64 层 = **2.664 ms** |
| Logits + Other | 1.544 | 3.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×151936×5120 (float16)  → 单次 **1.5438 ms** × 1 层 = **1.544 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 10,240B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.015 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 153,600B  → 单次 **0.0002 ms** × 64 层 = **0.010 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 40,960B  → 单次 **0.0000 ms** × 64 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 40,960B  → 单次 **0.0000 ms** × 64 层 = **0.003 ms** |
| * GEMM | 24.972 | 61.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×51200×5120 (fp8)  → 单次 **0.2601 ms** × 64 层 = **16.648 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×5120×25600 (fp8)  → 单次 **0.1301 ms** × 64 层 = **8.324 ms** |
| **总计** | **40.860** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:40.86 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `ppu_m530` (SOL), BS=5, TPOT=25.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 18.922 | 74.2% | `generation_attention` (query_generation_attention, memory): attn b=5 s=64176 n=64/n_kv=8 h=128  → 单次 **0.2735 ms** × 64 层 = **17.505 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 5×10240×5120 (nvfp4)  → 单次 **0.0123 ms** × 64 层 = **0.788 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 5×5120×8192 (nvfp4)  → 单次 **0.0098 ms** × 64 层 = **0.630 ms** |
| Logits + Other | 0.649 | 2.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 5×151936×5120 (float16)  → 单次 **0.6489 ms** × 1 层 = **0.649 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 51,200B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.031 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 768,000B  → 单次 **0.0003 ms** × 64 层 = **0.020 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 204,800B  → 单次 **0.0001 ms** × 64 层 = **0.005 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 204,800B  → 单次 **0.0001 ms** × 64 层 = **0.005 ms** |
| * GEMM | 5.905 | 23.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 5×51200×5120 (nvfp4)  → 单次 **0.0615 ms** × 64 层 = **3.936 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 5×5120×25600 (nvfp4)  → 单次 **0.0308 ms** × 64 层 = **1.968 ms** |
| **总计** | **25.507** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:25.51 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `ppu_m890p` (SOL), BS=15, TPOT=42.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 38.072 | 89.0% | `generation_attention` (query_generation_attention, memory): attn b=15 s=64176 n=64/n_kv=8 h=128  → 单次 **0.5792 ms** × 64 层 = **37.068 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 15×10240×5120 (nvfp4)  → 单次 **0.0087 ms** × 64 层 = **0.558 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 15×5120×8192 (nvfp4)  → 单次 **0.0070 ms** × 64 层 = **0.446 ms** |
| Logits + Other | 0.459 | 1.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 15×151936×5120 (float16)  → 单次 **0.4590 ms** × 1 层 = **0.459 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 153,600B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.066 | 0.2% | `generation_act_gate` (query_mem_op, memory): mem-op 2,304,000B  → 单次 **0.0007 ms** × 64 层 = **0.043 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 614,400B  → 单次 **0.0002 ms** × 64 层 = **0.012 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 614,400B  → 单次 **0.0002 ms** × 64 层 = **0.012 ms** |
| * GEMM | 4.177 | 9.8% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 15×51200×5120 (nvfp4)  → 单次 **0.0435 ms** × 64 层 = **2.785 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 15×5120×25600 (nvfp4)  → 单次 **0.0218 ms** × 64 层 = **1.393 ms** |
| **总计** | **42.775** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:42.78 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `mi355x` (SOL), BS=33, TPOT=37.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.088 | 94.5% | `generation_attention` (query_generation_attention, memory): attn b=33 s=64176 n=64/n_kv=8 h=128  → 单次 **0.5415 ms** × 64 层 = **34.659 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 33×10240×5120 (nvfp4)  → 单次 **0.0037 ms** × 64 层 = **0.238 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 33×5120×8192 (nvfp4)  → 单次 **0.0030 ms** × 64 层 = **0.191 ms** |
| Logits + Other | 0.196 | 0.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 33×151936×5120 (float16)  → 单次 **0.1958 ms** × 1 层 = **0.196 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 337,920B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.062 | 0.2% | `generation_act_gate` (query_mem_op, memory): mem-op 5,068,800B  → 单次 **0.0006 ms** × 64 层 = **0.041 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 1,351,680B  → 单次 **0.0002 ms** × 64 层 = **0.011 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,351,680B  → 单次 **0.0002 ms** × 64 层 = **0.011 ms** |
| * GEMM | 1.782 | 4.8% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 33×51200×5120 (nvfp4)  → 单次 **0.0186 ms** × 64 层 = **1.188 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 33×5120×25600 (nvfp4)  → 单次 **0.0093 ms** × 64 层 = **0.594 ms** |
| **总计** | **37.128** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:37.13 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx_pro_6000` (SOL), BS=7, TPOT=48.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 38.960 | 79.7% | `generation_attention` (query_generation_attention, memory): attn b=7 s=64176 n=64/n_kv=8 h=128  → 单次 **0.5754 ms** × 64 层 = **36.829 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 7×10240×5120 (nvfp4)  → 单次 **0.0185 ms** × 64 层 = **1.184 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 7×5120×8192 (nvfp4)  → 单次 **0.0148 ms** × 64 层 = **0.948 ms** |
| Logits + Other | 0.976 | 2.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 7×151936×5120 (float16)  → 单次 **0.9756 ms** × 1 层 = **0.976 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 71,680B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.066 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 1,075,200B  → 单次 **0.0007 ms** × 64 层 = **0.043 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 286,720B  → 单次 **0.0002 ms** × 64 层 = **0.011 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 286,720B  → 单次 **0.0002 ms** × 64 层 = **0.011 ms** |
| * GEMM | 8.878 | 18.2% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 7×51200×5120 (nvfp4)  → 单次 **0.0925 ms** × 64 层 = **5.918 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 7×5120×25600 (nvfp4)  → 单次 **0.0462 ms** × 64 层 = **2.960 ms** |
| **总计** | **48.880** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.88 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `b200_sxm` (EMPIRICAL), BS=305, TPOT=31.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 26.852 | 85.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=305 s=4176 n=64/n_kv=8 h=128  → 单次 **0.4005 ms** × 64 层 = **25.632 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 305×10240×5120 (nvfp4)  → 单次 **0.0100 ms** × 64 层 = **0.641 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 305×5120×8192 (nvfp4)  → 单次 **0.0090 ms** × 64 层 = **0.579 ms** |
| Logits + Other | 0.267 | 0.9% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 305×151936×5120 (float16)  → 单次 **0.2636 ms** × 1 层 = **0.264 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.11): mem-op 3,123,200B  → 单次 **0.0035 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 1.294 | 4.1% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.57): mem-op 46,848,000B  → 单次 **0.0103 ms** × 64 层 = **0.660 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.32): mem-op 12,492,800B  → 单次 **0.0050 ms** × 64 层 = **0.317 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.32): mem-op 12,492,800B  → 单次 **0.0050 ms** × 64 层 = **0.317 ms** |
| * GEMM | 3.001 | 9.6% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 305×51200×5120 (nvfp4)  → 单次 **0.0295 ms** × 64 层 = **1.891 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 305×5120×25600 (nvfp4)  → 单次 **0.0173 ms** × 64 层 = **1.110 ms** |
| **总计** | **31.415** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:31.41 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h20` (EMPIRICAL), BS=109, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.074 | 48.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=109 s=4176 n=64/n_kv=8 h=128  → 单次 **0.2793 ms** × 64 层 = **17.874 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 109×10240×5120 (fp8)  → 单次 **0.0533 ms** × 64 层 = **3.409 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 109×5120×8192 (fp8)  → 单次 **0.0436 ms** × 64 层 = **2.791 ms** |
| Logits + Other | 1.436 | 2.9% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 109×151936×5120 (float16)  → 单次 **1.4323 ms** × 1 层 = **1.432 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.082): mem-op 1,116,160B  → 单次 **0.0033 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 1.077 | 2.2% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.5): mem-op 16,742,400B  → 单次 **0.0081 ms** × 64 层 = **0.519 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.25): mem-op 4,464,640B  → 单次 **0.0044 ms** × 64 层 = **0.279 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.25): mem-op 4,464,640B  → 单次 **0.0044 ms** × 64 层 = **0.279 ms** |
| * GEMM | 23.168 | 46.6% | `generation_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 109×51200×5120 (fp8)  → 单次 **0.2413 ms** × 64 层 = **15.445 ms**<br>`generation_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 109×5120×25600 (fp8)  → 单次 **0.1207 ms** × 64 层 = **7.723 ms** |
| **总计** | **49.755** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.75 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `ascend_950pr` (EMPIRICAL), BS=77, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.712 | 71.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=77 s=4176 n=64/n_kv=8 h=128  → 单次 **0.5056 ms** × 64 层 = **32.355 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 77×10240×5120 (nvfp4)  → 单次 **0.0286 ms** × 64 层 = **1.828 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 77×5120×8192 (nvfp4)  → 单次 **0.0239 ms** × 64 层 = **1.528 ms** |
| Logits + Other | 1.238 | 2.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 77×151936×5120 (float16)  → 单次 **1.2344 ms** × 1 层 = **1.234 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.14): mem-op 788,480B  → 单次 **0.0036 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 1.483 | 3.0% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.6): mem-op 11,827,200B  → 单次 **0.0122 ms** × 64 层 = **0.783 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.36): mem-op 3,153,920B  → 单次 **0.0055 ms** × 64 层 = **0.350 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.36): mem-op 3,153,920B  → 单次 **0.0055 ms** × 64 层 = **0.350 ms** |
| * GEMM | 11.248 | 22.6% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 77×51200×5120 (nvfp4)  → 单次 **0.1171 ms** × 64 层 = **7.495 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 77×5120×25600 (nvfp4)  → 单次 **0.0586 ms** × 64 层 = **3.753 ms** |
| **总计** | **49.680** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.68 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `gb300` (EMPIRICAL), BS=495, TPOT=48.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 42.850 | 89.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=495 s=4176 n=64/n_kv=8 h=128  → 单次 **0.6500 ms** × 64 层 = **41.600 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 495×10240×5120 (nvfp4)  → 单次 **0.0103 ms** × 64 层 = **0.658 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 495×5120×8192 (nvfp4)  → 单次 **0.0093 ms** × 64 层 = **0.593 ms** |
| Logits + Other | 0.389 | 0.8% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 495×151936×5120 (float16)  → 单次 **0.3851 ms** × 1 层 = **0.385 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.17): mem-op 5,068,800B  → 单次 **0.0038 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 1.742 | 3.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.64): mem-op 76,032,000B  → 单次 **0.0149 ms** × 64 层 = **0.952 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.41): mem-op 20,275,200B  → 单次 **0.0062 ms** × 64 层 = **0.395 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.41): mem-op 20,275,200B  → 单次 **0.0062 ms** × 64 层 = **0.395 ms** |
| * GEMM | 3.094 | 6.4% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 495×51200×5120 (nvfp4)  → 单次 **0.0305 ms** × 64 层 = **1.951 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 495×5120×25600 (nvfp4)  → 单次 **0.0179 ms** × 64 层 = **1.143 ms** |
| **总计** | **48.075** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.08 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h100_sxm` (EMPIRICAL), BS=85, TPOT=31.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.011 | 63.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=85 s=4176 n=64/n_kv=8 h=128  → 单次 **0.2665 ms** × 64 层 = **17.059 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 85×10240×5120 (fp8)  → 单次 **0.0251 ms** × 64 层 = **1.603 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 85×5120×8192 (fp8)  → 单次 **0.0211 ms** × 64 层 = **1.349 ms** |
| Logits + Other | 0.594 | 1.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 85×151936×5120 (float16)  → 单次 **0.5905 ms** × 1 层 = **0.590 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.078): mem-op 870,400B  → 单次 **0.0033 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 1.054 | 3.3% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.5): mem-op 13,056,000B  → 单次 **0.0079 ms** × 64 层 = **0.504 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.24): mem-op 3,481,600B  → 单次 **0.0043 ms** × 64 层 = **0.275 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.24): mem-op 3,481,600B  → 单次 **0.0043 ms** × 64 层 = **0.275 ms** |
| * GEMM | 9.887 | 31.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 85×51200×5120 (fp8)  → 单次 **0.0996 ms** × 64 层 = **6.374 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 85×5120×25600 (fp8)  → 单次 **0.0549 ms** × 64 层 = **3.512 ms** |
| **总计** | **31.545** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:31.55 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx_pro_6000` (EMPIRICAL), BS=77, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.777 | 71.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=77 s=4176 n=64/n_kv=8 h=128  → 单次 **0.5065 ms** × 64 层 = **32.416 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 77×10240×5120 (nvfp4)  → 单次 **0.0286 ms** × 64 层 = **1.831 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 77×5120×8192 (nvfp4)  → 单次 **0.0239 ms** × 64 层 = **1.531 ms** |
| Logits + Other | 1.240 | 2.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 77×151936×5120 (float16)  → 单次 **1.2367 ms** × 1 层 = **1.237 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.14): mem-op 788,480B  → 单次 **0.0036 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 1.484 | 3.0% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.6): mem-op 11,827,200B  → 单次 **0.0123 ms** × 64 层 = **0.784 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.36): mem-op 3,153,920B  → 单次 **0.0055 ms** × 64 层 = **0.350 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.36): mem-op 3,153,920B  → 单次 **0.0055 ms** × 64 层 = **0.350 ms** |
| * GEMM | 11.269 | 22.6% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 77×51200×5120 (nvfp4)  → 单次 **0.1173 ms** × 64 层 = **7.509 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 77×5120×25600 (nvfp4)  → 单次 **0.0587 ms** × 64 层 = **3.760 ms** |
| **总计** | **49.771** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.77 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `b300_sxm` (EMPIRICAL), BS=515, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 44.534 | 89.3% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=515 s=4176 n=64/n_kv=8 h=128  → 单次 **0.6763 ms** × 64 层 = **43.280 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 515×10240×5120 (nvfp4)  → 单次 **0.0103 ms** × 64 层 = **0.659 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 515×5120×8192 (nvfp4)  → 单次 **0.0093 ms** × 64 层 = **0.594 ms** |
| Logits + Other | 0.449 | 0.9% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 515×151936×5120 (float16)  → 单次 **0.4451 ms** × 1 层 = **0.445 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.17): mem-op 5,273,600B  → 单次 **0.0038 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 1.789 | 3.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.64): mem-op 79,104,000B  → 单次 **0.0154 ms** × 64 层 = **0.983 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.42): mem-op 21,094,400B  → 单次 **0.0063 ms** × 64 层 = **0.403 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.42): mem-op 21,094,400B  → 单次 **0.0063 ms** × 64 层 = **0.403 ms** |
| * GEMM | 3.112 | 6.2% | `generation_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 515×51200×5120 (nvfp4)  → 单次 **0.0307 ms** × 64 层 = **1.966 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 515×5120×25600 (nvfp4)  → 单次 **0.0179 ms** × 64 层 = **1.146 ms** |
| **总计** | **49.884** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.88 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h200_sxm` (EMPIRICAL), BS=204, TPOT=39.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.884 | 77.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=204 s=4176 n=64/n_kv=8 h=128  → 单次 **0.4465 ms** × 64 层 = **28.573 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 204×10240×5120 (fp8)  → 单次 **0.0195 ms** × 64 层 = **1.246 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 204×5120×8192 (fp8)  → 单次 **0.0166 ms** × 64 层 = **1.064 ms** |
| Logits + Other | 0.425 | 1.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 204×151936×5120 (float16)  → 单次 **0.4218 ms** × 1 层 = **0.422 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.12): mem-op 2,088,960B  → 单次 **0.0035 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 1.377 | 3.5% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.58): mem-op 31,334,400B  → 单次 **0.0112 ms** × 64 层 = **0.714 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.34): mem-op 8,355,840B  → 单次 **0.0052 ms** × 64 层 = **0.331 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.34): mem-op 8,355,840B  → 单次 **0.0052 ms** × 64 层 = **0.331 ms** |
| * GEMM | 7.170 | 18.0% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 204×51200×5120 (fp8)  → 单次 **0.0713 ms** × 64 层 = **4.561 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 204×5120×25600 (fp8)  → 单次 **0.0408 ms** × 64 层 = **2.609 ms** |
| **总计** | **39.856** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:39.86 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `l20` (EMPIRICAL), BS=2, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 10.620 | 21.3% | `generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×10240×5120 (fp8)  → 单次 **0.0759 ms** × 64 层 = **4.857 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×5120×8192 (fp8)  → 单次 **0.0607 ms** × 64 层 = **3.886 ms**<br>`generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=2 s=4176 n=64/n_kv=8 h=128  → 单次 **0.0293 ms** × 64 层 = **1.876 ms** |
| Logits + Other | 2.255 | 4.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×151936×5120 (float16)  → 单次 **2.2518 ms** × 1 层 = **2.252 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0078): mem-op 20,480B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.620 | 1.2% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.1): mem-op 307,200B  → 单次 **0.0034 ms** × 64 层 = **0.220 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.03): mem-op 81,920B  → 单次 **0.0031 ms** × 64 层 = **0.200 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.03): mem-op 81,920B  → 单次 **0.0031 ms** × 64 层 = **0.200 ms** |
| * GEMM | 36.425 | 73.0% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×51200×5120 (fp8)  → 单次 **0.3794 ms** × 64 层 = **24.283 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×5120×25600 (fp8)  → 单次 **0.1897 ms** × 64 层 = **12.142 ms** |
| **总计** | **49.919** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.92 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h20_96gb` (EMPIRICAL), BS=109, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.074 | 48.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=109 s=4176 n=64/n_kv=8 h=128  → 单次 **0.2793 ms** × 64 层 = **17.874 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 109×10240×5120 (fp8)  → 单次 **0.0533 ms** × 64 层 = **3.409 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 109×5120×8192 (fp8)  → 单次 **0.0436 ms** × 64 层 = **2.791 ms** |
| Logits + Other | 1.436 | 2.9% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 109×151936×5120 (float16)  → 单次 **1.4323 ms** × 1 层 = **1.432 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.082): mem-op 1,116,160B  → 单次 **0.0033 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 1.077 | 2.2% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.5): mem-op 16,742,400B  → 单次 **0.0081 ms** × 64 层 = **0.519 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.25): mem-op 4,464,640B  → 单次 **0.0044 ms** × 64 层 = **0.279 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.25): mem-op 4,464,640B  → 单次 **0.0044 ms** × 64 层 = **0.279 ms** |
| * GEMM | 23.168 | 46.6% | `generation_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 109×51200×5120 (fp8)  → 单次 **0.2413 ms** × 64 层 = **15.445 ms**<br>`generation_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 109×5120×25600 (fp8)  → 单次 **0.1207 ms** × 64 层 = **7.723 ms** |
| **总计** | **49.755** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.75 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx5090` (EMPIRICAL), BS=16, TPOT=20.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.987 | 43.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=16 s=4176 n=64/n_kv=8 h=128  → 单次 **0.0934 ms** × 64 层 = **5.976 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16×10240×5120 (nvfp4)  → 单次 **0.0256 ms** × 64 层 = **1.637 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16×5120×8192 (nvfp4)  → 单次 **0.0215 ms** × 64 层 = **1.374 ms** |
| Logits + Other | 1.087 | 5.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16×151936×5120 (float16)  → 单次 **1.0839 ms** × 1 层 = **1.084 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.029): mem-op 163,840B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.743 | 3.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.29): mem-op 2,457,600B  → 单次 **0.0047 ms** × 64 层 = **0.301 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.11): mem-op 655,360B  → 单次 **0.0035 ms** × 64 层 = **0.221 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.11): mem-op 655,360B  → 单次 **0.0035 ms** × 64 层 = **0.221 ms** |
| * GEMM | 9.865 | 47.7% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16×51200×5120 (nvfp4)  → 单次 **0.1028 ms** × 64 层 = **6.576 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16×5120×25600 (nvfp4)  → 单次 **0.0514 ms** × 64 层 = **3.289 ms** |
| **总计** | **20.683** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:20.68 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `mi308x` (EMPIRICAL), BS=146, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.590 | 49.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=146 s=4176 n=64/n_kv=8 h=128  → 单次 **0.2894 ms** × 64 层 = **18.520 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 146×10240×5120 (fp8)  → 单次 **0.0521 ms** × 64 层 = **3.337 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 146×5120×8192 (fp8)  → 单次 **0.0427 ms** × 64 层 = **2.733 ms** |
| Logits + Other | 1.402 | 2.8% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 146×151936×5120 (float16)  → 单次 **1.3987 ms** × 1 层 = **1.399 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.084): mem-op 1,495,040B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 1.095 | 2.2% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.51): mem-op 22,425,600B  → 单次 **0.0083 ms** × 64 层 = **0.530 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.26): mem-op 5,980,160B  → 单次 **0.0044 ms** × 64 层 = **0.282 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.26): mem-op 5,980,160B  → 单次 **0.0044 ms** × 64 层 = **0.282 ms** |
| * GEMM | 22.624 | 45.5% | `generation_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 146×51200×5120 (fp8)  → 单次 **0.2357 ms** × 64 层 = **15.083 ms**<br>`generation_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 146×5120×25600 (fp8)  → 单次 **0.1178 ms** × 64 层 = **7.541 ms** |
| **总计** | **49.712** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.71 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `gb200` (EMPIRICAL), BS=314, TPOT=32.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.610 | 85.8% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=314 s=4176 n=64/n_kv=8 h=128  → 单次 **0.4123 ms** × 64 层 = **26.388 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 314×10240×5120 (nvfp4)  → 单次 **0.0100 ms** × 64 层 = **0.642 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 314×5120×8192 (nvfp4)  → 单次 **0.0091 ms** × 64 层 = **0.579 ms** |
| Logits + Other | 0.262 | 0.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 314×151936×5120 (float16)  → 单次 **0.2585 ms** × 1 层 = **0.259 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.11): mem-op 3,215,360B  → 单次 **0.0035 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 1.316 | 4.1% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.57): mem-op 48,230,400B  → 单次 **0.0105 ms** × 64 层 = **0.674 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.32): mem-op 12,861,440B  → 单次 **0.0050 ms** × 64 层 = **0.321 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.32): mem-op 12,861,440B  → 单次 **0.0050 ms** × 64 层 = **0.321 ms** |
| * GEMM | 3.006 | 9.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 314×51200×5120 (nvfp4)  → 单次 **0.0296 ms** × 64 层 = **1.894 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 314×5120×25600 (nvfp4)  → 单次 **0.0174 ms** × 64 层 = **1.112 ms** |
| **总计** | **32.193** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:32.19 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `mi355x` (EMPIRICAL), BS=507, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 44.009 | 88.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=507 s=4176 n=64/n_kv=8 h=128  → 单次 **0.6658 ms** × 64 层 = **42.608 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 507×10240×5120 (nvfp4)  → 单次 **0.0116 ms** × 64 层 = **0.743 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 507×5120×8192 (nvfp4)  → 单次 **0.0103 ms** × 64 层 = **0.658 ms** |
| Logits + Other | 0.396 | 0.8% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 507×151936×5120 (float16)  → 单次 **0.3918 ms** × 1 层 = **0.392 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.17): mem-op 5,191,680B  → 单次 **0.0038 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 1.770 | 3.5% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.64): mem-op 77,875,200B  → 单次 **0.0152 ms** × 64 层 = **0.971 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.42): mem-op 20,766,720B  → 单次 **0.0062 ms** × 64 层 = **0.400 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.42): mem-op 20,766,720B  → 单次 **0.0062 ms** × 64 层 = **0.400 ms** |
| * GEMM | 3.809 | 7.6% | `generation_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 507×51200×5120 (nvfp4)  → 单次 **0.0380 ms** × 64 层 = **2.433 ms**<br>`generation_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 507×5120×25600 (nvfp4)  → 单次 **0.0215 ms** × 64 层 = **1.376 ms** |
| **总计** | **49.983** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.98 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h800_sxm` (EMPIRICAL), BS=85, TPOT=31.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.011 | 63.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=85 s=4176 n=64/n_kv=8 h=128  → 单次 **0.2665 ms** × 64 层 = **17.059 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 85×10240×5120 (fp8)  → 单次 **0.0251 ms** × 64 层 = **1.603 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 85×5120×8192 (fp8)  → 单次 **0.0211 ms** × 64 层 = **1.349 ms** |
| Logits + Other | 0.594 | 1.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 85×151936×5120 (float16)  → 单次 **0.5905 ms** × 1 层 = **0.590 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.078): mem-op 870,400B  → 单次 **0.0033 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 1.054 | 3.3% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.5): mem-op 13,056,000B  → 单次 **0.0079 ms** × 64 层 = **0.504 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.24): mem-op 3,481,600B  → 单次 **0.0043 ms** × 64 层 = **0.275 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.24): mem-op 3,481,600B  → 单次 **0.0043 ms** × 64 层 = **0.275 ms** |
| * GEMM | 9.887 | 31.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 85×51200×5120 (fp8)  → 单次 **0.0996 ms** × 64 层 = **6.374 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 85×5120×25600 (fp8)  → 单次 **0.0549 ms** × 64 层 = **3.512 ms** |
| **总计** | **31.545** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:31.55 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx_pro_5000` (EMPIRICAL), BS=59, TPOT=49.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 33.370 | 67.3% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=59 s=4176 n=64/n_kv=8 h=128  → 单次 **0.4612 ms** × 64 层 = **29.514 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 59×10240×5120 (nvfp4)  → 单次 **0.0329 ms** × 64 层 = **2.106 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 59×5120×8192 (nvfp4)  → 单次 **0.0274 ms** × 64 层 = **1.751 ms** |
| Logits + Other | 1.468 | 3.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 59×151936×5120 (float16)  → 单次 **1.4642 ms** × 1 层 = **1.464 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.13): mem-op 604,160B  → 单次 **0.0036 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 1.403 | 2.8% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.59): mem-op 9,062,400B  → 单次 **0.0114 ms** × 64 层 = **0.731 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.34): mem-op 2,416,640B  → 单次 **0.0052 ms** × 64 层 = **0.336 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.34): mem-op 2,416,640B  → 单次 **0.0052 ms** × 64 层 = **0.336 ms** |
| * GEMM | 13.338 | 26.9% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 59×51200×5120 (nvfp4)  → 单次 **0.1389 ms** × 64 层 = **8.888 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 59×5120×25600 (nvfp4)  → 单次 **0.0695 ms** × 64 层 = **4.449 ms** |
| **总计** | **49.579** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.58 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `ppu_m530` (EMPIRICAL), BS=78, TPOT=34.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.302 | 71.2% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=78 s=4176 n=64/n_kv=8 h=128  → 单次 **0.3414 ms** × 64 层 = **21.850 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 78×10240×5120 (nvfp4)  → 单次 **0.0207 ms** × 64 层 = **1.326 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 78×5120×8192 (nvfp4)  → 单次 **0.0176 ms** × 64 层 = **1.126 ms** |
| Logits + Other | 0.827 | 2.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 78×151936×5120 (float16)  → 单次 **0.8231 ms** × 1 层 = **0.823 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.097): mem-op 798,720B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 1.188 | 3.5% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.54): mem-op 11,980,800B  → 单次 **0.0092 ms** × 64 层 = **0.591 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.29): mem-op 3,194,880B  → 单次 **0.0047 ms** × 64 层 = **0.298 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.29): mem-op 3,194,880B  → 单次 **0.0047 ms** × 64 层 = **0.298 ms** |
| * GEMM | 7.820 | 22.9% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 78×51200×5120 (nvfp4)  → 单次 **0.0781 ms** × 64 层 = **4.998 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 78×5120×25600 (nvfp4)  → 单次 **0.0441 ms** × 64 层 = **2.823 ms** |
| **总计** | **34.137** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:34.14 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx4090_48gb` (EMPIRICAL), BS=12, TPOT=49.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.521 | 31.3% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=12 s=4176 n=64/n_kv=8 h=128  → 单次 **0.1251 ms** × 64 层 = **8.004 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 12×10240×5120 (fp8)  → 单次 **0.0652 ms** × 64 层 = **4.176 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 12×5120×8192 (fp8)  → 单次 **0.0522 ms** × 64 层 = **3.341 ms** |
| Logits + Other | 1.937 | 3.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 12×151936×5120 (float16)  → 单次 **1.9340 ms** × 1 层 = **1.934 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.039): mem-op 122,880B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.800 | 1.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.35): mem-op 1,843,200B  → 单次 **0.0053 ms** × 64 层 = **0.338 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.14): mem-op 491,520B  → 单次 **0.0036 ms** × 64 层 = **0.231 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.14): mem-op 491,520B  → 单次 **0.0036 ms** × 64 层 = **0.231 ms** |
| * GEMM | 31.291 | 63.2% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 12×51200×5120 (fp8)  → 单次 **0.3259 ms** × 64 层 = **20.859 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 12×5120×25600 (fp8)  → 单次 **0.1630 ms** × 64 层 = **10.432 ms** |
| **总计** | **49.549** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.55 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx4090` (EMPIRICAL), BS=1, TPOT=42.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.480 | 20.1% | `generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×10240×5120 (fp8)  → 单次 **0.0650 ms** × 64 层 = **4.162 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×5120×8192 (fp8)  → 单次 **0.0520 ms** × 64 层 = **3.330 ms**<br>`generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=4193 n=64/n_kv=8 h=128  → 单次 **0.0154 ms** × 64 层 = **0.988 ms** |
| Logits + Other | 1.933 | 4.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **1.9297 ms** × 1 层 = **1.930 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0034): mem-op 10,240B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.595 | 1.4% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.048): mem-op 153,600B  → 单次 **0.0032 ms** × 64 层 = **0.204 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.013): mem-op 40,960B  → 单次 **0.0031 ms** × 64 层 = **0.195 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.013): mem-op 40,960B  → 单次 **0.0031 ms** × 64 层 = **0.195 ms** |
| * GEMM | 31.215 | 73.9% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×51200×5120 (fp8)  → 单次 **0.3251 ms** × 64 层 = **20.810 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×5120×25600 (fp8)  → 单次 **0.1626 ms** × 64 层 = **10.405 ms** |
| **总计** | **42.222** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:42.22 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `ppu_m890l` (EMPIRICAL), BS=141, TPOT=38.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.911 | 78.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=141 s=4176 n=64/n_kv=8 h=128  → 单次 **0.4356 ms** × 64 层 = **27.881 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 141×10240×5120 (nvfp4)  → 单次 **0.0171 ms** × 64 层 = **1.092 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 141×5120×8192 (nvfp4)  → 单次 **0.0147 ms** × 64 层 = **0.938 ms** |
| Logits + Other | 0.719 | 1.9% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 141×151936×5120 (float16)  → 单次 **0.7160 ms** × 1 层 = **0.716 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.12): mem-op 1,443,840B  → 单次 **0.0035 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 1.357 | 3.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.58): mem-op 21,657,600B  → 单次 **0.0110 ms** × 64 层 = **0.702 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.33): mem-op 5,775,360B  → 单次 **0.0051 ms** × 64 层 = **0.328 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.33): mem-op 5,775,360B  → 单次 **0.0051 ms** × 64 层 = **0.328 ms** |
| * GEMM | 6.110 | 16.0% | `generation_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 141×51200×5120 (nvfp4)  → 单次 **0.0603 ms** × 64 层 = **3.860 ms**<br>`generation_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 141×5120×25600 (nvfp4)  → 单次 **0.0352 ms** × 64 层 = **2.250 ms** |
| **总计** | **38.098** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:38.10 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `ppu_m890p` (EMPIRICAL), BS=190, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 39.939 | 79.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=190 s=4176 n=64/n_kv=8 h=128  → 单次 **0.5870 ms** × 64 层 = **37.571 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 190×10240×5120 (nvfp4)  → 单次 **0.0200 ms** × 64 层 = **1.280 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 190×5120×8192 (nvfp4)  → 单次 **0.0170 ms** × 64 层 = **1.088 ms** |
| Logits + Other | 0.894 | 1.8% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 190×151936×5120 (float16)  → 单次 **0.8904 ms** × 1 层 = **0.890 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.15): mem-op 1,945,600B  → 单次 **0.0037 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 1.629 | 3.3% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.63): mem-op 29,184,000B  → 单次 **0.0137 ms** × 64 层 = **0.879 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.39): mem-op 7,782,400B  → 单次 **0.0059 ms** × 64 层 = **0.375 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.39): mem-op 7,782,400B  → 单次 **0.0059 ms** × 64 层 = **0.375 ms** |
| * GEMM | 7.521 | 15.0% | `generation_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 190×51200×5120 (nvfp4)  → 单次 **0.0750 ms** × 64 层 = **4.801 ms**<br>`generation_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 190×5120×25600 (nvfp4)  → 单次 **0.0425 ms** × 64 层 = **2.720 ms** |
| **总计** | **49.983** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.98 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h20_96gb` (EMPIRICAL), BS=15, TPOT=30.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21.733 | 70.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=15 s=32176 n=64/n_kv=8 h=128  → 单次 **0.3007 ms** × 64 层 = **19.243 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×10240×5120 (fp8)  → 单次 **0.0211 ms** × 64 层 = **1.347 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×5120×8192 (fp8)  → 单次 **0.0178 ms** × 64 层 = **1.142 ms** |
| Logits + Other | 0.479 | 1.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×151936×5120 (float16)  → 单次 **0.4758 ms** × 1 层 = **0.476 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.012): mem-op 153,600B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.645 | 2.1% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.15): mem-op 2,304,000B  → 单次 **0.0037 ms** × 64 层 = **0.237 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.047): mem-op 614,400B  → 单次 **0.0032 ms** × 64 层 = **0.204 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.047): mem-op 614,400B  → 单次 **0.0032 ms** × 64 层 = **0.204 ms** |
| * GEMM | 8.018 | 26.0% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×51200×5120 (fp8)  → 单次 **0.0802 ms** × 64 层 = **5.131 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×5120×25600 (fp8)  → 单次 **0.0451 ms** × 64 层 = **2.886 ms** |
| **总计** | **30.875** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:30.87 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h20` (EMPIRICAL), BS=26, TPOT=45.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.851 | 79.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=26 s=32176 n=64/n_kv=8 h=128  → 单次 **0.5212 ms** × 64 层 = **33.355 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×10240×5120 (fp8)  → 单次 **0.0211 ms** × 64 层 = **1.351 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×5120×8192 (fp8)  → 单次 **0.0179 ms** × 64 层 = **1.145 ms** |
| Logits + Other | 0.480 | 1.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×151936×5120 (float16)  → 单次 **0.4768 ms** × 1 层 = **0.477 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.021): mem-op 266,240B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.695 | 1.5% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.23): mem-op 3,993,600B  → 单次 **0.0042 ms** × 64 层 = **0.270 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.078): mem-op 1,064,960B  → 单次 **0.0033 ms** × 64 层 = **0.213 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.078): mem-op 1,064,960B  → 单次 **0.0033 ms** × 64 层 = **0.213 ms** |
| * GEMM | 8.037 | 17.8% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×51200×5120 (fp8)  → 单次 **0.0804 ms** × 64 层 = **5.144 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×5120×25600 (fp8)  → 单次 **0.0452 ms** × 64 层 = **2.893 ms** |
| **总计** | **45.063** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:45.06 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `b300_sxm` (EMPIRICAL), BS=67, TPOT=49.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 45.233 | 92.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=67 s=32176 n=64/n_kv=8 h=128  → 单次 **0.6883 ms** × 64 层 = **44.051 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 67×10240×5120 (nvfp4)  → 单次 **0.0097 ms** × 64 层 = **0.621 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 67×5120×8192 (nvfp4)  → 单次 **0.0088 ms** × 64 层 = **0.561 ms** |
| Logits + Other | 0.249 | 0.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 67×151936×5120 (float16)  → 单次 **0.2464 ms** × 1 层 = **0.246 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.028): mem-op 686,080B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.734 | 1.5% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.28): mem-op 10,291,200B  → 单次 **0.0046 ms** × 64 层 = **0.295 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.1): mem-op 2,744,320B  → 单次 **0.0034 ms** × 64 层 = **0.219 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.1): mem-op 2,744,320B  → 单次 **0.0034 ms** × 64 层 = **0.219 ms** |
| * GEMM | 2.885 | 5.9% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 67×51200×5120 (nvfp4)  → 单次 **0.0284 ms** × 64 层 = **1.816 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 67×5120×25600 (nvfp4)  → 单次 **0.0167 ms** × 64 层 = **1.069 ms** |
| **总计** | **49.101** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.10 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `mi355x` (EMPIRICAL), BS=67, TPOT=49.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 45.233 | 92.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=67 s=32176 n=64/n_kv=8 h=128  → 单次 **0.6883 ms** × 64 层 = **44.051 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 67×10240×5120 (nvfp4)  → 单次 **0.0097 ms** × 64 层 = **0.621 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 67×5120×8192 (nvfp4)  → 单次 **0.0088 ms** × 64 层 = **0.561 ms** |
| Logits + Other | 0.249 | 0.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 67×151936×5120 (float16)  → 单次 **0.2464 ms** × 1 层 = **0.246 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.028): mem-op 686,080B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.734 | 1.5% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.28): mem-op 10,291,200B  → 单次 **0.0046 ms** × 64 层 = **0.295 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.1): mem-op 2,744,320B  → 单次 **0.0034 ms** × 64 层 = **0.219 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.1): mem-op 2,744,320B  → 单次 **0.0034 ms** × 64 层 = **0.219 ms** |
| * GEMM | 2.885 | 5.9% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 67×51200×5120 (nvfp4)  → 单次 **0.0284 ms** × 64 层 = **1.816 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 67×5120×25600 (nvfp4)  → 单次 **0.0167 ms** × 64 层 = **1.069 ms** |
| **总计** | **49.101** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.10 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `mi308x` (EMPIRICAL), BS=39, TPOT=48.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 40.795 | 84.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=39 s=32176 n=64/n_kv=8 h=128  → 单次 **0.6048 ms** × 64 层 = **38.704 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 39×10240×5120 (fp8)  → 单次 **0.0176 ms** × 64 层 = **1.126 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 39×5120×8192 (fp8)  → 单次 **0.0151 ms** × 64 层 = **0.965 ms** |
| Logits + Other | 0.377 | 0.8% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 39×151936×5120 (float16)  → 单次 **0.3736 ms** × 1 层 = **0.374 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.024): mem-op 399,360B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.715 | 1.5% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.26): mem-op 5,990,400B  → 单次 **0.0044 ms** × 64 层 = **0.282 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.089): mem-op 1,597,440B  → 单次 **0.0034 ms** × 64 层 = **0.216 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.089): mem-op 1,597,440B  → 单次 **0.0034 ms** × 64 层 = **0.216 ms** |
| * GEMM | 6.364 | 13.2% | `generation_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 39×51200×5120 (fp8)  → 单次 **0.0630 ms** × 64 层 = **4.029 ms**<br>`generation_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 39×5120×25600 (fp8)  → 单次 **0.0365 ms** × 64 层 = **2.335 ms** |
| **总计** | **48.250** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.25 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `gb300` (EMPIRICAL), BS=64, TPOT=47.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 43.260 | 91.8% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=64 s=32176 n=64/n_kv=8 h=128  → 单次 **0.6575 ms** × 64 层 = **42.079 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×10240×5120 (nvfp4)  → 单次 **0.0097 ms** × 64 层 = **0.620 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×5120×8192 (nvfp4)  → 单次 **0.0088 ms** × 64 层 = **0.561 ms** |
| Logits + Other | 0.249 | 0.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×151936×5120 (float16)  → 单次 **0.2462 ms** × 1 层 = **0.246 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.026): mem-op 655,360B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.727 | 1.5% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.27): mem-op 9,830,400B  → 单次 **0.0045 ms** × 64 层 = **0.290 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.096): mem-op 2,621,440B  → 单次 **0.0034 ms** × 64 层 = **0.218 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.096): mem-op 2,621,440B  → 单次 **0.0034 ms** × 64 层 = **0.218 ms** |
| * GEMM | 2.883 | 6.1% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×51200×5120 (nvfp4)  → 单次 **0.0284 ms** × 64 层 = **1.815 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×5120×25600 (nvfp4)  → 单次 **0.0167 ms** × 64 层 = **1.068 ms** |
| **总计** | **47.119** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:47.12 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `gb200` (EMPIRICAL), BS=41, TPOT=31.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 28.134 | 88.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=41 s=32176 n=64/n_kv=8 h=128  → 单次 **0.4212 ms** × 64 层 = **26.957 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 41×10240×5120 (nvfp4)  → 单次 **0.0097 ms** × 64 层 = **0.618 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 41×5120×8192 (nvfp4)  → 单次 **0.0087 ms** × 64 层 = **0.559 ms** |
| Logits + Other | 0.248 | 0.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 41×151936×5120 (float16)  → 单次 **0.2451 ms** × 1 层 = **0.245 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.017): mem-op 419,840B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.673 | 2.1% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.2): mem-op 6,297,600B  → 单次 **0.0040 ms** × 64 层 = **0.255 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.064): mem-op 1,679,360B  → 单次 **0.0033 ms** × 64 层 = **0.209 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.064): mem-op 1,679,360B  → 单次 **0.0033 ms** × 64 层 = **0.209 ms** |
| * GEMM | 2.872 | 9.0% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 41×51200×5120 (nvfp4)  → 单次 **0.0282 ms** × 64 层 = **1.808 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 41×5120×25600 (nvfp4)  → 单次 **0.0166 ms** × 64 层 = **1.064 ms** |
| **总计** | **31.927** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:31.93 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h200_sxm` (EMPIRICAL), BS=26, TPOT=38.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.716 | 79.3% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=26 s=32176 n=64/n_kv=8 h=128  → 单次 **0.4452 ms** × 64 层 = **28.491 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×10240×5120 (fp8)  → 单次 **0.0188 ms** × 64 层 = **1.200 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×5120×8192 (fp8)  → 单次 **0.0160 ms** × 64 层 = **1.025 ms** |
| Logits + Other | 0.410 | 1.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×151936×5120 (float16)  → 单次 **0.4073 ms** × 1 层 = **0.407 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.018): mem-op 266,240B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.678 | 1.8% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.21): mem-op 3,993,600B  → 单次 **0.0040 ms** × 64 层 = **0.259 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.068): mem-op 1,064,960B  → 单次 **0.0033 ms** × 64 层 = **0.210 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.068): mem-op 1,064,960B  → 单次 **0.0033 ms** × 64 层 = **0.210 ms** |
| * GEMM | 6.911 | 17.9% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×51200×5120 (fp8)  → 单次 **0.0686 ms** × 64 层 = **4.393 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×5120×25600 (fp8)  → 单次 **0.0393 ms** × 64 层 = **2.518 ms** |
| **总计** | **38.716** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:38.72 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h100_sxm` (EMPIRICAL), BS=11, TPOT=31.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.172 | 64.8% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=11 s=32176 n=64/n_kv=8 h=128  → 单次 **0.2699 ms** × 64 层 = **17.271 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 11×10240×5120 (fp8)  → 单次 **0.0246 ms** × 64 层 = **1.576 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 11×5120×8192 (fp8)  → 单次 **0.0207 ms** × 64 层 = **1.325 ms** |
| Logits + Other | 0.585 | 1.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 11×151936×5120 (float16)  → 单次 **0.5818 ms** × 1 层 = **0.582 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.011): mem-op 112,640B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.638 | 2.0% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.14): mem-op 1,689,600B  → 单次 **0.0036 ms** × 64 层 = **0.232 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.042): mem-op 450,560B  → 单次 **0.0032 ms** × 64 层 = **0.203 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.042): mem-op 450,560B  → 单次 **0.0032 ms** × 64 层 = **0.203 ms** |
| * GEMM | 9.733 | 31.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 11×51200×5120 (fp8)  → 单次 **0.0980 ms** × 64 层 = **6.275 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 11×5120×25600 (fp8)  → 单次 **0.0540 ms** × 64 层 = **3.458 ms** |
| **总计** | **31.128** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:31.13 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `b200_sxm` (EMPIRICAL), BS=39, TPOT=30.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 26.819 | 87.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=39 s=32176 n=64/n_kv=8 h=128  → 单次 **0.4007 ms** × 64 层 = **25.642 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 39×10240×5120 (nvfp4)  → 单次 **0.0097 ms** × 64 层 = **0.618 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 39×5120×8192 (nvfp4)  → 单次 **0.0087 ms** × 64 层 = **0.559 ms** |
| Logits + Other | 0.248 | 0.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 39×151936×5120 (float16)  → 单次 **0.2450 ms** × 1 层 = **0.245 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.016): mem-op 399,360B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.668 | 2.2% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.19): mem-op 5,990,400B  → 单次 **0.0039 ms** × 64 层 = **0.252 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.061): mem-op 1,597,440B  → 单次 **0.0032 ms** × 64 层 = **0.208 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.061): mem-op 1,597,440B  → 单次 **0.0032 ms** × 64 层 = **0.208 ms** |
| * GEMM | 2.871 | 9.4% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 39×51200×5120 (nvfp4)  → 单次 **0.0282 ms** × 64 层 = **1.807 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 39×5120×25600 (nvfp4)  → 单次 **0.0166 ms** × 64 层 = **1.064 ms** |
| **总计** | **30.606** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:30.61 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `ascend_950pr` (EMPIRICAL), BS=10, TPOT=49.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 36.176 | 73.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=10 s=32176 n=64/n_kv=8 h=128  → 单次 **0.5137 ms** × 64 层 = **32.874 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×10240×5120 (nvfp4)  → 单次 **0.0281 ms** × 64 层 = **1.799 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×5120×8192 (nvfp4)  → 单次 **0.0235 ms** × 64 层 = **1.503 ms** |
| Logits + Other | 1.221 | 2.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×151936×5120 (float16)  → 单次 **1.2179 ms** × 1 层 = **1.218 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.021): mem-op 102,400B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.694 | 1.4% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.23): mem-op 1,536,000B  → 单次 **0.0042 ms** × 64 层 = **0.269 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.077): mem-op 409,600B  → 单次 **0.0033 ms** × 64 层 = **0.212 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.077): mem-op 409,600B  → 单次 **0.0033 ms** × 64 层 = **0.212 ms** |
| * GEMM | 11.084 | 22.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×51200×5120 (nvfp4)  → 单次 **0.1154 ms** × 64 层 = **7.389 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×5120×25600 (nvfp4)  → 单次 **0.0577 ms** × 64 层 = **3.695 ms** |
| **总计** | **49.175** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.17 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx5090` (EMPIRICAL), BS=2, TPOT=20.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.845 | 43.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=2 s=32176 n=64/n_kv=8 h=128  → 单次 **0.0913 ms** × 64 层 = **5.844 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×10240×5120 (nvfp4)  → 单次 **0.0255 ms** × 64 层 = **1.631 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×5120×8192 (nvfp4)  → 单次 **0.0214 ms** × 64 层 = **1.369 ms** |
| Logits + Other | 1.084 | 5.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×151936×5120 (float16)  → 单次 **1.0809 ms** × 1 层 = **1.081 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0038): mem-op 20,480B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.597 | 2.9% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.053): mem-op 307,200B  → 单次 **0.0032 ms** × 64 层 = **0.206 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.015): mem-op 81,920B  → 单次 **0.0031 ms** × 64 层 = **0.196 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.015): mem-op 81,920B  → 单次 **0.0031 ms** × 64 层 = **0.196 ms** |
| * GEMM | 9.835 | 48.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×51200×5120 (nvfp4)  → 单次 **0.1024 ms** × 64 层 = **6.556 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×5120×25600 (nvfp4)  → 单次 **0.0512 ms** × 64 层 = **3.278 ms** |
| **总计** | **20.361** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:20.36 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h800_sxm` (EMPIRICAL), BS=11, TPOT=31.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.172 | 64.8% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=11 s=32176 n=64/n_kv=8 h=128  → 单次 **0.2699 ms** × 64 层 = **17.271 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 11×10240×5120 (fp8)  → 单次 **0.0246 ms** × 64 层 = **1.576 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 11×5120×8192 (fp8)  → 单次 **0.0207 ms** × 64 层 = **1.325 ms** |
| Logits + Other | 0.585 | 1.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 11×151936×5120 (float16)  → 单次 **0.5818 ms** × 1 层 = **0.582 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.011): mem-op 112,640B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.638 | 2.0% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.14): mem-op 1,689,600B  → 单次 **0.0036 ms** × 64 层 = **0.232 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.042): mem-op 450,560B  → 单次 **0.0032 ms** × 64 层 = **0.203 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.042): mem-op 450,560B  → 单次 **0.0032 ms** × 64 层 = **0.203 ms** |
| * GEMM | 9.733 | 31.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 11×51200×5120 (fp8)  → 单次 **0.0980 ms** × 64 层 = **6.275 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 11×5120×25600 (fp8)  → 单次 **0.0540 ms** × 64 层 = **3.458 ms** |
| **总计** | **31.128** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:31.13 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx_pro_5000` (EMPIRICAL), BS=7, TPOT=46.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.201 | 67.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=7 s=32176 n=64/n_kv=8 h=128  → 单次 **0.4280 ms** × 64 层 = **27.395 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×10240×5120 (nvfp4)  → 单次 **0.0325 ms** × 64 层 = **2.079 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×5120×8192 (nvfp4)  → 单次 **0.0270 ms** × 64 层 = **1.727 ms** |
| Logits + Other | 1.452 | 3.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×151936×5120 (float16)  → 单次 **1.4491 ms** × 1 层 = **1.449 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.017): mem-op 71,680B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.674 | 1.4% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.2): mem-op 1,075,200B  → 单次 **0.0040 ms** × 64 层 = **0.256 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.065): mem-op 286,720B  → 单次 **0.0033 ms** × 64 层 = **0.209 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.065): mem-op 286,720B  → 单次 **0.0033 ms** × 64 层 = **0.209 ms** |
| * GEMM | 13.186 | 28.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×51200×5120 (nvfp4)  → 单次 **0.1373 ms** × 64 层 = **8.790 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×5120×25600 (nvfp4)  → 单次 **0.0687 ms** × 64 层 = **4.396 ms** |
| **总计** | **46.514** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:46.51 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `l20` (EMPIRICAL), BS=1, TPOT=54.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14.830 | 27.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=32193 n=64/n_kv=8 h=128  → 单次 **0.0951 ms** × 64 层 = **6.089 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×10240×5120 (fp8)  → 单次 **0.0759 ms** × 64 层 = **4.856 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×5120×8192 (fp8)  → 单次 **0.0607 ms** × 64 层 = **3.885 ms** |
| Logits + Other | 2.254 | 4.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **2.2514 ms** × 1 层 = **2.251 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0039): mem-op 10,240B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.598 | 1.1% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.055): mem-op 153,600B  → 单次 **0.0032 ms** × 64 层 = **0.206 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.015): mem-op 40,960B  → 单次 **0.0031 ms** × 64 层 = **0.196 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.015): mem-op 40,960B  → 单次 **0.0031 ms** × 64 层 = **0.196 ms** |
| * GEMM | 36.417 | 67.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×51200×5120 (fp8)  → 单次 **0.3793 ms** × 64 层 = **24.278 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×5120×25600 (fp8)  → 单次 **0.1897 ms** × 64 层 = **12.139 ms** |
| **总计** | **54.099** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:54.10 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `ppu_m530` (EMPIRICAL), BS=10, TPOT=33.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.331 | 72.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=10 s=32176 n=64/n_kv=8 h=128  → 单次 **0.3424 ms** × 64 层 = **21.916 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×10240×5120 (nvfp4)  → 单次 **0.0204 ms** × 64 层 = **1.306 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×5120×8192 (nvfp4)  → 单次 **0.0173 ms** × 64 层 = **1.109 ms** |
| Logits + Other | 0.815 | 2.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×151936×5120 (float16)  → 单次 **0.8120 ms** × 1 层 = **0.812 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.014): mem-op 102,400B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.655 | 2.0% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.17): mem-op 1,536,000B  → 单次 **0.0038 ms** × 64 层 = **0.243 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.053): mem-op 409,600B  → 单次 **0.0032 ms** × 64 层 = **0.206 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.053): mem-op 409,600B  → 单次 **0.0032 ms** × 64 层 = **0.206 ms** |
| * GEMM | 7.709 | 23.0% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×51200×5120 (nvfp4)  → 单次 **0.0770 ms** × 64 层 = **4.926 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×5120×25600 (nvfp4)  → 单次 **0.0435 ms** × 64 层 = **2.783 ms** |
| **总计** | **33.509** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:33.51 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `ppu_m890l` (EMPIRICAL), BS=18, TPOT=36.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.742 | 81.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=18 s=32176 n=64/n_kv=8 h=128  → 单次 **0.4351 ms** × 64 层 = **27.846 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 18×10240×5120 (nvfp4)  → 单次 **0.0159 ms** × 64 层 = **1.018 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 18×5120×8192 (nvfp4)  → 单次 **0.0137 ms** × 64 层 = **0.878 ms** |
| Logits + Other | 0.577 | 1.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 18×151936×5120 (float16)  → 单次 **0.5741 ms** × 1 层 = **0.574 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.018): mem-op 184,320B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.676 | 1.8% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.2): mem-op 2,764,800B  → 单次 **0.0040 ms** × 64 层 = **0.257 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.066): mem-op 737,280B  → 单次 **0.0033 ms** × 64 层 = **0.209 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.066): mem-op 737,280B  → 单次 **0.0033 ms** × 64 层 = **0.209 ms** |
| * GEMM | 5.545 | 15.2% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 18×51200×5120 (nvfp4)  → 单次 **0.0544 ms** × 64 层 = **3.483 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 18×5120×25600 (nvfp4)  → 单次 **0.0322 ms** × 64 层 = **2.062 ms** |
| **总计** | **36.540** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:36.54 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx_pro_6000` (EMPIRICAL), BS=10, TPOT=49.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 36.243 | 73.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=10 s=32176 n=64/n_kv=8 h=128  → 单次 **0.5146 ms** × 64 层 = **32.936 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×10240×5120 (nvfp4)  → 单次 **0.0282 ms** × 64 层 = **1.802 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×5120×8192 (nvfp4)  → 单次 **0.0235 ms** × 64 层 = **1.506 ms** |
| Logits + Other | 1.223 | 2.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×151936×5120 (float16)  → 单次 **1.2202 ms** × 1 层 = **1.220 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.021): mem-op 102,400B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.694 | 1.4% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.23): mem-op 1,536,000B  → 单次 **0.0042 ms** × 64 层 = **0.269 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.077): mem-op 409,600B  → 单次 **0.0033 ms** × 64 层 = **0.213 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.077): mem-op 409,600B  → 单次 **0.0033 ms** × 64 层 = **0.213 ms** |
| * GEMM | 11.105 | 22.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×51200×5120 (nvfp4)  → 单次 **0.1157 ms** × 64 层 = **7.403 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×5120×25600 (nvfp4)  → 单次 **0.0578 ms** × 64 层 = **3.702 ms** |
| **总计** | **49.265** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.26 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `ppu_m890p` (EMPIRICAL), BS=26, TPOT=49.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 42.121 | 86.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=26 s=32176 n=64/n_kv=8 h=128  → 单次 **0.6285 ms** × 64 层 = **40.222 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×10240×5120 (nvfp4)  → 单次 **0.0159 ms** × 64 层 = **1.019 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×5120×8192 (nvfp4)  → 单次 **0.0137 ms** × 64 层 = **0.880 ms** |
| Logits + Other | 0.578 | 1.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×151936×5120 (float16)  → 单次 **0.5750 ms** × 1 层 = **0.575 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.025): mem-op 266,240B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.720 | 1.5% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.26): mem-op 3,993,600B  → 单次 **0.0045 ms** × 64 层 = **0.286 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.092): mem-op 1,064,960B  → 单次 **0.0034 ms** × 64 层 = **0.217 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.092): mem-op 1,064,960B  → 单次 **0.0034 ms** × 64 层 = **0.217 ms** |
| * GEMM | 5.554 | 11.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×51200×5120 (nvfp4)  → 单次 **0.0545 ms** × 64 层 = **3.489 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×5120×25600 (nvfp4)  → 单次 **0.0323 ms** × 64 层 = **2.065 ms** |
| **总计** | **48.974** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.97 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx4090` (EMPIRICAL), BS=1, TPOT=46.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 12.712 | 27.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=32193 n=64/n_kv=8 h=128  → 单次 **0.0816 ms** × 64 层 = **5.219 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×10240×5120 (fp8)  → 单次 **0.0650 ms** × 64 层 = **4.162 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×5120×8192 (fp8)  → 单次 **0.0520 ms** × 64 层 = **3.330 ms** |
| Logits + Other | 1.933 | 4.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **1.9297 ms** × 1 层 = **1.930 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0034): mem-op 10,240B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.595 | 1.3% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.048): mem-op 153,600B  → 单次 **0.0032 ms** × 64 层 = **0.204 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.013): mem-op 40,960B  → 单次 **0.0031 ms** × 64 层 = **0.195 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.013): mem-op 40,960B  → 单次 **0.0031 ms** × 64 层 = **0.195 ms** |
| * GEMM | 31.215 | 67.2% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×51200×5120 (fp8)  → 单次 **0.3251 ms** × 64 层 = **20.810 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×5120×25600 (fp8)  → 单次 **0.1626 ms** × 64 层 = **10.405 ms** |
| **总计** | **46.454** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:46.45 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx4090_48gb` (EMPIRICAL), BS=1, TPOT=46.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 12.710 | 27.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=32176 n=64/n_kv=8 h=128  → 单次 **0.0815 ms** × 64 层 = **5.218 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×10240×5120 (fp8)  → 单次 **0.0650 ms** × 64 层 = **4.162 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×5120×8192 (fp8)  → 单次 **0.0520 ms** × 64 层 = **3.330 ms** |
| Logits + Other | 1.933 | 4.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **1.9297 ms** × 1 层 = **1.930 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0034): mem-op 10,240B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.595 | 1.3% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.048): mem-op 153,600B  → 单次 **0.0032 ms** × 64 层 = **0.204 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.013): mem-op 40,960B  → 单次 **0.0031 ms** × 64 层 = **0.195 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.013): mem-op 40,960B  → 单次 **0.0031 ms** × 64 层 = **0.195 ms** |
| * GEMM | 31.215 | 67.2% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×51200×5120 (fp8)  → 单次 **0.3251 ms** × 64 层 = **20.810 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×5120×25600 (fp8)  → 单次 **0.1626 ms** × 64 层 = **10.405 ms** |
| **总计** | **46.452** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:46.45 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `b200_sxm` (EMPIRICAL), BS=19, TPOT=29.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 26.118 | 87.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=19 s=64176 n=64/n_kv=8 h=128  → 单次 **0.3897 ms** × 64 层 = **24.944 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 19×10240×5120 (nvfp4)  → 单次 **0.0096 ms** × 64 层 = **0.617 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 19×5120×8192 (nvfp4)  → 单次 **0.0087 ms** × 64 层 = **0.557 ms** |
| Logits + Other | 0.247 | 0.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 19×151936×5120 (float16)  → 单次 **0.2440 ms** × 1 层 = **0.244 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.008): mem-op 194,560B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.621 | 2.1% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.11): mem-op 2,918,400B  → 单次 **0.0035 ms** × 64 层 = **0.221 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.031): mem-op 778,240B  → 单次 **0.0031 ms** × 64 层 = **0.200 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.031): mem-op 778,240B  → 单次 **0.0031 ms** × 64 层 = **0.200 ms** |
| * GEMM | 2.861 | 9.6% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 19×51200×5120 (nvfp4)  → 单次 **0.0281 ms** × 64 层 = **1.801 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 19×5120×25600 (nvfp4)  → 单次 **0.0166 ms** × 64 层 = **1.061 ms** |
| **总计** | **29.847** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:29.85 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h20` (EMPIRICAL), BS=13, TPOT=44.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.790 | 79.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=13 s=64176 n=64/n_kv=8 h=128  → 单次 **0.5203 ms** × 64 层 = **33.301 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×10240×5120 (fp8)  → 单次 **0.0210 ms** × 64 层 = **1.347 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×5120×8192 (fp8)  → 单次 **0.0178 ms** × 64 层 = **1.142 ms** |
| Logits + Other | 0.479 | 1.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×151936×5120 (float16)  → 单次 **0.4756 ms** × 1 层 = **0.476 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.011): mem-op 133,120B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.636 | 1.4% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.13): mem-op 1,996,800B  → 单次 **0.0036 ms** × 64 层 = **0.231 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.041): mem-op 532,480B  → 单次 **0.0032 ms** × 64 层 = **0.202 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.041): mem-op 532,480B  → 单次 **0.0032 ms** × 64 层 = **0.202 ms** |
| * GEMM | 8.015 | 17.8% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×51200×5120 (fp8)  → 单次 **0.0801 ms** × 64 层 = **5.129 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×5120×25600 (fp8)  → 单次 **0.0451 ms** × 64 层 = **2.885 ms** |
| **总计** | **44.919** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:44.92 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `gb300` (EMPIRICAL), BS=32, TPOT=47.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 43.187 | 92.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=32 s=64176 n=64/n_kv=8 h=128  → 单次 **0.6564 ms** × 64 层 = **42.011 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32×10240×5120 (nvfp4)  → 单次 **0.0097 ms** × 64 层 = **0.618 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32×5120×8192 (nvfp4)  → 单次 **0.0087 ms** × 64 层 = **0.558 ms** |
| Logits + Other | 0.248 | 0.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32×151936×5120 (float16)  → 单次 **0.2447 ms** × 1 层 = **0.245 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.013): mem-op 327,680B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.651 | 1.4% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.16): mem-op 4,915,200B  → 单次 **0.0038 ms** × 64 层 = **0.241 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.051): mem-op 1,310,720B  → 单次 **0.0032 ms** × 64 层 = **0.205 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.051): mem-op 1,310,720B  → 单次 **0.0032 ms** × 64 层 = **0.205 ms** |
| * GEMM | 2.868 | 6.1% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32×51200×5120 (nvfp4)  → 单次 **0.0282 ms** × 64 层 = **1.805 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32×5120×25600 (nvfp4)  → 单次 **0.0166 ms** × 64 层 = **1.063 ms** |
| **总计** | **46.953** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:46.95 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `b300_sxm` (EMPIRICAL), BS=33, TPOT=48.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 44.500 | 92.2% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=33 s=64176 n=64/n_kv=8 h=128  → 单次 **0.6769 ms** × 64 层 = **43.324 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×10240×5120 (nvfp4)  → 单次 **0.0097 ms** × 64 层 = **0.618 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×5120×8192 (nvfp4)  → 单次 **0.0087 ms** × 64 层 = **0.558 ms** |
| Logits + Other | 0.248 | 0.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×151936×5120 (float16)  → 单次 **0.2447 ms** × 1 层 = **0.245 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.014): mem-op 337,920B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.654 | 1.4% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.17): mem-op 5,068,800B  → 单次 **0.0038 ms** × 64 层 = **0.243 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.053): mem-op 1,351,680B  → 单次 **0.0032 ms** × 64 层 = **0.206 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.053): mem-op 1,351,680B  → 单次 **0.0032 ms** × 64 层 = **0.206 ms** |
| * GEMM | 2.868 | 5.9% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×51200×5120 (nvfp4)  → 单次 **0.0282 ms** × 64 层 = **1.805 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×5120×25600 (nvfp4)  → 单次 **0.0166 ms** × 64 层 = **1.063 ms** |
| **总计** | **48.269** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.27 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h20_96gb` (EMPIRICAL), BS=7, TPOT=29.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.417 | 69.2% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=7 s=64176 n=64/n_kv=8 h=128  → 单次 **0.2802 ms** × 64 层 = **17.931 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×10240×5120 (fp8)  → 单次 **0.0210 ms** × 64 层 = **1.345 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×5120×8192 (fp8)  → 单次 **0.0178 ms** × 64 层 = **1.140 ms** |
| Logits + Other | 0.478 | 1.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×151936×5120 (float16)  → 单次 **0.4750 ms** × 1 层 = **0.475 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0058): mem-op 71,680B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.608 | 2.1% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.079): mem-op 1,075,200B  → 单次 **0.0033 ms** × 64 层 = **0.213 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.023): mem-op 286,720B  → 单次 **0.0031 ms** × 64 层 = **0.198 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.023): mem-op 286,720B  → 单次 **0.0031 ms** × 64 层 = **0.198 ms** |
| * GEMM | 8.004 | 27.1% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×51200×5120 (fp8)  → 单次 **0.0800 ms** × 64 层 = **5.123 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×5120×25600 (fp8)  → 单次 **0.0450 ms** × 64 层 = **2.882 ms** |
| **总计** | **29.507** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:29.51 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `gb200` (EMPIRICAL), BS=20, TPOT=31.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.431 | 88.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=20 s=64176 n=64/n_kv=8 h=128  → 单次 **0.4103 ms** × 64 层 = **26.257 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 20×10240×5120 (nvfp4)  → 单次 **0.0096 ms** × 64 层 = **0.617 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 20×5120×8192 (nvfp4)  → 单次 **0.0087 ms** × 64 层 = **0.557 ms** |
| Logits + Other | 0.247 | 0.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 20×151936×5120 (float16)  → 单次 **0.2441 ms** × 1 层 = **0.244 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0084): mem-op 204,800B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.623 | 2.0% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.11): mem-op 3,072,000B  → 单次 **0.0035 ms** × 64 层 = **0.223 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.033): mem-op 819,200B  → 单次 **0.0031 ms** × 64 层 = **0.200 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.033): mem-op 819,200B  → 单次 **0.0031 ms** × 64 层 = **0.200 ms** |
| * GEMM | 2.862 | 9.2% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 20×51200×5120 (nvfp4)  → 单次 **0.0281 ms** × 64 层 = **1.801 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 20×5120×25600 (nvfp4)  → 单次 **0.0166 ms** × 64 层 = **1.061 ms** |
| **总计** | **31.163** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:31.16 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h200_sxm` (EMPIRICAL), BS=13, TPOT=38.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.664 | 79.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=13 s=64176 n=64/n_kv=8 h=128  → 单次 **0.4445 ms** × 64 层 = **28.445 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×10240×5120 (fp8)  → 单次 **0.0187 ms** × 64 层 = **1.197 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×5120×8192 (fp8)  → 单次 **0.0160 ms** × 64 层 = **1.022 ms** |
| Logits + Other | 0.409 | 1.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×151936×5120 (float16)  → 单次 **0.4062 ms** × 1 层 = **0.406 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0091): mem-op 133,120B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.627 | 1.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.12): mem-op 1,996,800B  → 单次 **0.0035 ms** × 64 层 = **0.225 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.035): mem-op 532,480B  → 单次 **0.0031 ms** × 64 层 = **0.201 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.035): mem-op 532,480B  → 单次 **0.0031 ms** × 64 层 = **0.201 ms** |
| * GEMM | 6.892 | 17.9% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×51200×5120 (fp8)  → 单次 **0.0685 ms** × 64 层 = **4.381 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×5120×25600 (fp8)  → 单次 **0.0392 ms** × 64 层 = **2.511 ms** |
| **总计** | **38.593** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:38.59 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `mi308x` (EMPIRICAL), BS=19, TPOT=47.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 39.724 | 84.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=19 s=64176 n=64/n_kv=8 h=128  → 单次 **0.5883 ms** × 64 层 = **37.651 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 19×10240×5120 (fp8)  → 单次 **0.0174 ms** × 64 层 = **1.116 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 19×5120×8192 (fp8)  → 单次 **0.0150 ms** × 64 层 = **0.957 ms** |
| Logits + Other | 0.371 | 0.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 19×151936×5120 (float16)  → 单次 **0.3683 ms** × 1 层 = **0.368 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.012): mem-op 194,560B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.644 | 1.4% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.15): mem-op 2,918,400B  → 单次 **0.0037 ms** × 64 层 = **0.236 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.046): mem-op 778,240B  → 单次 **0.0032 ms** × 64 层 = **0.204 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.046): mem-op 778,240B  → 单次 **0.0032 ms** × 64 层 = **0.204 ms** |
| * GEMM | 6.280 | 13.4% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 19×51200×5120 (fp8)  → 单次 **0.0621 ms** × 64 层 = **3.973 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 19×5120×25600 (fp8)  → 单次 **0.0361 ms** × 64 层 = **2.307 ms** |
| **总计** | **47.019** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:47.02 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h800_sxm` (EMPIRICAL), BS=5, TPOT=29.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 18.573 | 63.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=5 s=64176 n=64/n_kv=8 h=128  → 单次 **0.2449 ms** × 64 层 = **15.676 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×10240×5120 (fp8)  → 单次 **0.0246 ms** × 64 层 = **1.574 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×5120×8192 (fp8)  → 单次 **0.0207 ms** × 64 层 = **1.323 ms** |
| Logits + Other | 0.584 | 2.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×151936×5120 (float16)  → 单次 **0.5811 ms** × 1 层 = **0.581 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0051): mem-op 51,200B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.604 | 2.0% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.07): mem-op 768,000B  → 单次 **0.0033 ms** × 64 层 = **0.210 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.02): mem-op 204,800B  → 单次 **0.0031 ms** × 64 层 = **0.197 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.02): mem-op 204,800B  → 单次 **0.0031 ms** × 64 层 = **0.197 ms** |
| * GEMM | 9.721 | 33.0% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×51200×5120 (fp8)  → 单次 **0.0979 ms** × 64 层 = **6.267 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×5120×25600 (fp8)  → 单次 **0.0540 ms** × 64 层 = **3.454 ms** |
| **总计** | **29.482** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:29.48 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h100_sxm` (EMPIRICAL), BS=5, TPOT=29.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 18.573 | 63.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=5 s=64176 n=64/n_kv=8 h=128  → 单次 **0.2449 ms** × 64 层 = **15.676 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×10240×5120 (fp8)  → 单次 **0.0246 ms** × 64 层 = **1.574 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×5120×8192 (fp8)  → 单次 **0.0207 ms** × 64 层 = **1.323 ms** |
| Logits + Other | 0.584 | 2.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×151936×5120 (float16)  → 单次 **0.5811 ms** × 1 层 = **0.581 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0051): mem-op 51,200B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.604 | 2.0% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.07): mem-op 768,000B  → 单次 **0.0033 ms** × 64 层 = **0.210 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.02): mem-op 204,800B  → 单次 **0.0031 ms** × 64 层 = **0.197 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.02): mem-op 204,800B  → 单次 **0.0031 ms** × 64 层 = **0.197 ms** |
| * GEMM | 9.721 | 33.0% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×51200×5120 (fp8)  → 单次 **0.0979 ms** × 64 层 = **6.267 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×5120×25600 (fp8)  → 单次 **0.0540 ms** × 64 层 = **3.454 ms** |
| **总计** | **29.482** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:29.48 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx5090` (EMPIRICAL), BS=1, TPOT=20.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.835 | 43.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=64176 n=64/n_kv=8 h=128  → 单次 **0.0912 ms** × 64 层 = **5.835 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×10240×5120 (nvfp4)  → 单次 **0.0255 ms** × 64 层 = **1.631 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×5120×8192 (nvfp4)  → 单次 **0.0214 ms** × 64 层 = **1.369 ms** |
| Logits + Other | 1.084 | 5.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **1.0807 ms** × 1 层 = **1.081 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0019): mem-op 10,240B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.586 | 2.9% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.027): mem-op 153,600B  → 单次 **0.0031 ms** × 64 层 = **0.199 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0075): mem-op 40,960B  → 单次 **0.0030 ms** × 64 层 = **0.194 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0075): mem-op 40,960B  → 单次 **0.0030 ms** × 64 层 = **0.194 ms** |
| * GEMM | 9.833 | 48.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×51200×5120 (nvfp4)  → 单次 **0.1024 ms** × 64 层 = **6.555 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×5120×25600 (nvfp4)  → 单次 **0.0512 ms** × 64 层 = **3.278 ms** |
| **总计** | **20.338** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:20.34 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `mi355x` (EMPIRICAL), BS=33, TPOT=48.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 44.500 | 92.2% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=33 s=64176 n=64/n_kv=8 h=128  → 单次 **0.6769 ms** × 64 层 = **43.324 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×10240×5120 (nvfp4)  → 单次 **0.0097 ms** × 64 层 = **0.618 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×5120×8192 (nvfp4)  → 单次 **0.0087 ms** × 64 层 = **0.558 ms** |
| Logits + Other | 0.248 | 0.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×151936×5120 (float16)  → 单次 **0.2447 ms** × 1 层 = **0.245 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.014): mem-op 337,920B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.654 | 1.4% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.17): mem-op 5,068,800B  → 单次 **0.0038 ms** × 64 层 = **0.243 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.053): mem-op 1,351,680B  → 单次 **0.0032 ms** × 64 层 = **0.206 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.053): mem-op 1,351,680B  → 单次 **0.0032 ms** × 64 层 = **0.206 ms** |
| * GEMM | 2.868 | 5.9% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×51200×5120 (nvfp4)  → 单次 **0.0282 ms** × 64 层 = **1.805 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×5120×25600 (nvfp4)  → 单次 **0.0166 ms** × 64 层 = **1.063 ms** |
| **总计** | **48.269** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.27 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `ppu_m890l` (EMPIRICAL), BS=9, TPOT=36.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.694 | 81.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=9 s=64176 n=64/n_kv=8 h=128  → 单次 **0.4344 ms** × 64 层 = **27.801 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×10240×5120 (nvfp4)  → 单次 **0.0159 ms** × 64 层 = **1.016 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×5120×8192 (nvfp4)  → 单次 **0.0137 ms** × 64 层 = **0.877 ms** |
| Logits + Other | 0.576 | 1.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×151936×5120 (float16)  → 单次 **0.5730 ms** × 1 层 = **0.573 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0089): mem-op 92,160B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.626 | 1.7% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.12): mem-op 1,382,400B  → 单次 **0.0035 ms** × 64 层 = **0.225 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.035): mem-op 368,640B  → 单次 **0.0031 ms** × 64 层 = **0.201 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.035): mem-op 368,640B  → 单次 **0.0031 ms** × 64 层 = **0.201 ms** |
| * GEMM | 5.535 | 15.2% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×51200×5120 (nvfp4)  → 单次 **0.0543 ms** × 64 层 = **3.476 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×5120×25600 (nvfp4)  → 单次 **0.0322 ms** × 64 层 = **2.058 ms** |
| **总计** | **36.430** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:36.43 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx4090` (EMPIRICAL), BS=1, TPOT=51.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.913 | 34.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=64193 n=64/n_kv=8 h=128  → 单次 **0.1628 ms** × 64 层 = **10.421 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×10240×5120 (fp8)  → 单次 **0.0650 ms** × 64 层 = **4.162 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×5120×8192 (fp8)  → 单次 **0.0520 ms** × 64 层 = **3.330 ms** |
| Logits + Other | 1.933 | 3.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **1.9297 ms** × 1 层 = **1.930 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0034): mem-op 10,240B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.595 | 1.2% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.048): mem-op 153,600B  → 单次 **0.0032 ms** × 64 层 = **0.204 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.013): mem-op 40,960B  → 单次 **0.0031 ms** × 64 层 = **0.195 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.013): mem-op 40,960B  → 单次 **0.0031 ms** × 64 层 = **0.195 ms** |
| * GEMM | 31.215 | 60.4% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×51200×5120 (fp8)  → 单次 **0.3251 ms** × 64 层 = **20.810 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×5120×25600 (fp8)  → 单次 **0.1626 ms** × 64 层 = **10.405 ms** |
| **总计** | **51.655** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:51.65 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `ppu_m530` (EMPIRICAL), BS=5, TPOT=33.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.293 | 72.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=5 s=64176 n=64/n_kv=8 h=128  → 单次 **0.3419 ms** × 64 层 = **21.881 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×10240×5120 (nvfp4)  → 单次 **0.0204 ms** × 64 层 = **1.304 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×5120×8192 (nvfp4)  → 单次 **0.0173 ms** × 64 层 = **1.108 ms** |
| Logits + Other | 0.814 | 2.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×151936×5120 (float16)  → 单次 **0.8111 ms** × 1 层 = **0.811 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.007): mem-op 51,200B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.615 | 1.8% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.094): mem-op 768,000B  → 单次 **0.0034 ms** × 64 层 = **0.218 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.027): mem-op 204,800B  → 单次 **0.0031 ms** × 64 层 = **0.199 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.027): mem-op 204,800B  → 单次 **0.0031 ms** × 64 层 = **0.199 ms** |
| * GEMM | 7.701 | 23.0% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×51200×5120 (nvfp4)  → 单次 **0.0769 ms** × 64 层 = **4.920 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×5120×25600 (nvfp4)  → 单次 **0.0434 ms** × 64 层 = **2.780 ms** |
| **总计** | **33.423** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:33.42 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `l20` (EMPIRICAL), BS=1, TPOT=60.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.898 | 34.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=64193 n=64/n_kv=8 h=128  → 单次 **0.1900 ms** × 64 层 = **12.158 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×10240×5120 (fp8)  → 单次 **0.0759 ms** × 64 层 = **4.856 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×5120×8192 (fp8)  → 单次 **0.0607 ms** × 64 层 = **3.885 ms** |
| Logits + Other | 2.254 | 3.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **2.2514 ms** × 1 层 = **2.251 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0039): mem-op 10,240B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.598 | 1.0% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.055): mem-op 153,600B  → 单次 **0.0032 ms** × 64 层 = **0.206 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.015): mem-op 40,960B  → 单次 **0.0031 ms** × 64 层 = **0.196 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.015): mem-op 40,960B  → 单次 **0.0031 ms** × 64 层 = **0.196 ms** |
| * GEMM | 36.417 | 60.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×51200×5120 (fp8)  → 单次 **0.3793 ms** × 64 层 = **24.278 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×5120×25600 (fp8)  → 单次 **0.1897 ms** × 64 层 = **12.139 ms** |
| **总计** | **60.167** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:60.17 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx_pro_6000` (EMPIRICAL), BS=5, TPOT=49.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 36.186 | 73.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=5 s=64176 n=64/n_kv=8 h=128  → 单次 **0.5138 ms** × 64 层 = **32.883 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×10240×5120 (nvfp4)  → 单次 **0.0281 ms** × 64 层 = **1.799 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×5120×8192 (nvfp4)  → 单次 **0.0235 ms** × 64 层 = **1.504 ms** |
| Logits + Other | 1.222 | 2.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×151936×5120 (float16)  → 单次 **1.2190 ms** × 1 层 = **1.219 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.011): mem-op 51,200B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.635 | 1.3% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.13): mem-op 768,000B  → 单次 **0.0036 ms** × 64 层 = **0.230 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.041): mem-op 204,800B  → 单次 **0.0032 ms** × 64 层 = **0.202 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.041): mem-op 204,800B  → 单次 **0.0032 ms** × 64 层 = **0.202 ms** |
| * GEMM | 11.092 | 22.6% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×51200×5120 (nvfp4)  → 单次 **0.1155 ms** × 64 层 = **7.395 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×5120×25600 (nvfp4)  → 单次 **0.0578 ms** × 64 层 = **3.698 ms** |
| **总计** | **49.135** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.14 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx_pro_5000` (EMPIRICAL), BS=3, TPOT=42.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.246 | 64.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=3 s=64176 n=64/n_kv=8 h=128  → 单次 **0.3663 ms** × 64 层 = **23.444 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×10240×5120 (nvfp4)  → 单次 **0.0325 ms** × 64 层 = **2.077 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×5120×8192 (nvfp4)  → 单次 **0.0270 ms** × 64 层 = **1.726 ms** |
| Logits + Other | 1.451 | 3.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×151936×5120 (float16)  → 单次 **1.4479 ms** × 1 层 = **1.448 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0075): mem-op 30,720B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.618 | 1.5% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.1): mem-op 460,800B  → 单次 **0.0034 ms** × 64 层 = **0.219 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.029): mem-op 122,880B  → 单次 **0.0031 ms** × 64 层 = **0.199 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.029): mem-op 122,880B  → 单次 **0.0031 ms** × 64 层 = **0.199 ms** |
| * GEMM | 13.174 | 31.0% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×51200×5120 (nvfp4)  → 单次 **0.1372 ms** × 64 层 = **8.783 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×5120×25600 (nvfp4)  → 单次 **0.0686 ms** × 64 层 = **4.392 ms** |
| **总计** | **42.490** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:42.49 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `ascend_950pr` (EMPIRICAL), BS=5, TPOT=49.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 36.119 | 73.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=5 s=64176 n=64/n_kv=8 h=128  → 单次 **0.5128 ms** × 64 层 = **32.821 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×10240×5120 (nvfp4)  → 单次 **0.0281 ms** × 64 层 = **1.797 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×5120×8192 (nvfp4)  → 单次 **0.0235 ms** × 64 层 = **1.502 ms** |
| Logits + Other | 1.220 | 2.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×151936×5120 (float16)  → 单次 **1.2167 ms** × 1 层 = **1.217 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.011): mem-op 51,200B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.635 | 1.3% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.13): mem-op 768,000B  → 单次 **0.0036 ms** × 64 层 = **0.230 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.041): mem-op 204,800B  → 单次 **0.0032 ms** × 64 层 = **0.202 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.041): mem-op 204,800B  → 单次 **0.0032 ms** × 64 层 = **0.202 ms** |
| * GEMM | 11.071 | 22.6% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×51200×5120 (nvfp4)  → 单次 **0.1153 ms** × 64 层 = **7.381 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×5120×25600 (nvfp4)  → 单次 **0.0577 ms** × 64 层 = **3.691 ms** |
| **总计** | **49.045** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.05 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `ppu_m890p` (EMPIRICAL), BS=13, TPOT=48.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 42.051 | 86.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=13 s=64176 n=64/n_kv=8 h=128  → 单次 **0.6275 ms** × 64 层 = **40.157 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×10240×5120 (nvfp4)  → 单次 **0.0159 ms** × 64 层 = **1.017 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×5120×8192 (nvfp4)  → 单次 **0.0137 ms** × 64 层 = **0.877 ms** |
| Logits + Other | 0.577 | 1.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×151936×5120 (float16)  → 单次 **0.5735 ms** × 1 层 = **0.573 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.013): mem-op 133,120B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.648 | 1.3% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.16): mem-op 1,996,800B  → 单次 **0.0037 ms** × 64 层 = **0.239 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.049): mem-op 532,480B  → 单次 **0.0032 ms** × 64 层 = **0.205 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.049): mem-op 532,480B  → 单次 **0.0032 ms** × 64 层 = **0.205 ms** |
| * GEMM | 5.539 | 11.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×51200×5120 (nvfp4)  → 单次 **0.0544 ms** × 64 层 = **3.479 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×5120×25600 (nvfp4)  → 单次 **0.0322 ms** × 64 层 = **2.060 ms** |
| **总计** | **48.815** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.82 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx4090_48gb` (EMPIRICAL), BS=1, TPOT=51.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.913 | 34.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=64193 n=64/n_kv=8 h=128  → 单次 **0.1628 ms** × 64 层 = **10.421 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×10240×5120 (fp8)  → 单次 **0.0650 ms** × 64 层 = **4.162 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×5120×8192 (fp8)  → 单次 **0.0520 ms** × 64 层 = **3.330 ms** |
| Logits + Other | 1.933 | 3.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×5120 (float16)  → 单次 **1.9297 ms** × 1 层 = **1.930 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0034): mem-op 10,240B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.595 | 1.2% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.048): mem-op 153,600B  → 单次 **0.0032 ms** × 64 层 = **0.204 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.013): mem-op 40,960B  → 单次 **0.0031 ms** × 64 层 = **0.195 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.013): mem-op 40,960B  → 单次 **0.0031 ms** × 64 层 = **0.195 ms** |
| * GEMM | 31.215 | 60.4% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×51200×5120 (fp8)  → 单次 **0.3251 ms** × 64 层 = **20.810 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×5120×25600 (fp8)  → 单次 **0.1626 ms** × 64 层 = **10.405 ms** |
| **总计** | **51.655** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:51.65 ms(100.0%)  — 通信/计算 = 0.00×

## 通信 vs 计算汇总


**`rtx_pro_6000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.66 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 49.03 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 48.88 | 100.0% | 0.00× |

**`rtx4090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 33.06 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 36.70 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 40.86 | 100.0% | 0.00× |

**`rtx4090_48gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 44.74 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 40.90 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 40.86 | 100.0% | 0.00× |

**`l20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.60 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 47.71 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 47.67 | 100.0% | 0.00× |

**`ppu_m890l` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 29.25 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 28.00 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 27.91 | 100.0% | 0.00× |

**`rtx5090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 15.57 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 15.31 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 15.29 | 100.0% | 0.00× |

**`ppu_m890p` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 47.73 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 42.92 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 42.78 | 100.0% | 0.00× |

**`h20_96gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 41.32 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 23.47 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 22.37 | 100.0% | 0.00× |

**`rtx_pro_5000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.89 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 48.82 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 45.55 | 100.0% | 0.00× |

**`h800_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 24.01 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 23.67 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 22.35 | 100.0% | 0.00× |

**`ascend_950pr` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.92 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 48.93 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 48.79 | 100.0% | 0.00× |

**`mi355x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 39.11 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 37.79 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 37.13 | 100.0% | 0.00× |

**`ppu_m530` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 26.08 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 25.58 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 25.51 | 100.0% | 0.00× |

**`mi308x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.95 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 37.37 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 36.38 | 100.0% | 0.00× |

**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.87 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 34.82 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 34.70 | 100.0% | 0.00× |

**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 38.42 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 37.79 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 37.13 | 100.0% | 0.00× |

**`h100_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 24.01 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 23.67 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 22.35 | 100.0% | 0.00× |

**`b200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 23.64 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 23.00 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 22.39 | 100.0% | 0.00× |

**`h200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 30.65 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 29.74 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 29.64 | 100.0% | 0.00× |

**`gb200` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 24.27 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 24.05 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 23.44 | 100.0% | 0.00× |

**`gb300` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 36.97 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 36.21 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 36.08 | 100.0% | 0.00× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 31.41 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 30.61 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 29.85 | 100.0% | 0.00× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.75 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 45.06 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 44.92 | 100.0% | 0.00× |

**`ascend_950pr` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.68 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 49.17 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 49.05 | 100.0% | 0.00× |

**`gb300` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 48.08 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 47.12 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 46.95 | 100.0% | 0.00× |

**`h100_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 31.55 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 31.13 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 29.48 | 100.0% | 0.00× |

**`rtx_pro_6000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.77 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 49.26 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 49.14 | 100.0% | 0.00× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.88 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 49.10 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 48.27 | 100.0% | 0.00× |

**`h200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 39.86 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 38.72 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 38.59 | 100.0% | 0.00× |

**`l20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.92 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 54.10 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 60.17 | 100.0% | 0.00× |

**`h20_96gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.75 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 30.87 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 29.51 | 100.0% | 0.00× |

**`rtx5090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 20.68 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 20.36 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 20.34 | 100.0% | 0.00× |

**`mi308x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.71 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 48.25 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 47.02 | 100.0% | 0.00× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 32.19 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 31.93 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 31.16 | 100.0% | 0.00× |

**`mi355x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.98 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 49.10 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 48.27 | 100.0% | 0.00× |

**`h800_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 31.55 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 31.13 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 29.48 | 100.0% | 0.00× |

**`rtx_pro_5000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.58 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 46.51 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 42.49 | 100.0% | 0.00× |

**`ppu_m530` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 34.14 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 33.51 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 33.42 | 100.0% | 0.00× |

**`rtx4090_48gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.55 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 46.45 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 51.65 | 100.0% | 0.00× |

**`rtx4090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 42.22 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 46.45 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 51.65 | 100.0% | 0.00× |

**`ppu_m890l` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 38.10 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 36.54 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 36.43 | 100.0% | 0.00× |

**`ppu_m890p` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.98 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 48.97 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 48.82 | 100.0% | 0.00× |

# 系统对比总览

## 硬件规格对比

| 指标 | rtx_pro_6000 | rtx4090 | rtx4090_48gb | l20 | ppu_m890l | rtx5090 | ppu_m890p | h20_96gb | rtx_pro_5000 | h800_sxm | ascend_950pr | mi355x | ppu_m530 | mi308x | h20 | b300_sxm | h100_sxm | b200_sxm | h200_sxm | gb200 | gb300 | 对比(vs rtx_pro_6000) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 96 GiB | 24 GiB | 48 GiB | 48 GiB | 96 GiB | 32 GiB | 144 GiB | 96 GiB | 72 GiB | 80 GiB | 128 GiB | 288 GiB | 64 GiB | 192 GiB | 141 GiB | 288 GiB | 80 GiB | 180 GiB | 141 GiB | 185 GiB | 278 GiB | rtx4090=0.25×, rtx4090_48gb=0.50×, l20=0.50×, ppu_m890l=1.00×, rtx5090=0.33×, ppu_m890p=1.50×, h20_96gb=1.00×, rtx_pro_5000=0.75×, h800_sxm=0.83×, ascend_950pr=1.33×, mi355x=3.00×, ppu_m530=0.67×, mi308x=2.00×, h20=1.47×, b300_sxm=3.00×, h100_sxm=0.83×, b200_sxm=1.88×, h200_sxm=1.47×, gb200=1.93×, gb300=2.89× |
| HBM 带宽 | 1.6 TB/s | 1.0 TB/s | 1.0 TB/s | 0.9 TB/s | 3.4 TB/s | 1.8 TB/s | 3.4 TB/s | 4.1 TB/s | 1.3 TB/s | 3.4 TB/s | 1.6 TB/s | 8.0 TB/s | 2.4 TB/s | 5.3 TB/s | 4.1 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 4.8 TB/s | 8.0 TB/s | 8.0 TB/s | rtx4090=0.63×, rtx4090_48gb=0.63×, l20=0.54×, ppu_m890l=2.13×, rtx5090=1.13×, ppu_m890p=2.13×, h20_96gb=2.57×, rtx_pro_5000=0.84×, h800_sxm=2.10×, ascend_950pr=1.00×, mi355x=5.01×, ppu_m530=1.50×, mi308x=3.32×, h20=2.57×, b300_sxm=5.01×, h100_sxm=2.10×, b200_sxm=5.01×, h200_sxm=3.01×, gb200=5.01×, gb300=5.01× |
| BF16/FP16 TFLOPS | 468 TFLOPS | 330 TFLOPS | 330 TFLOPS | 239 TFLOPS | 383 TFLOPS | 419 TFLOPS | 415 TFLOPS | 148 TFLOPS | 274 TFLOPS | 989 TFLOPS | 425 TFLOPS | 2517 TFLOPS | 246 TFLOPS | 203 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | rtx4090=0.71×, rtx4090_48gb=0.71×, l20=0.51×, ppu_m890l=0.82×, rtx5090=0.90×, ppu_m890p=0.89×, h20_96gb=0.32×, rtx_pro_5000=0.59×, h800_sxm=2.11×, ascend_950pr=0.91×, mi355x=5.38×, ppu_m530=0.53×, mi308x=0.43×, h20=0.32×, b300_sxm=4.81×, h100_sxm=2.11×, b200_sxm=4.81×, h200_sxm=2.11×, gb200=5.34×, gb300=5.34× |
| FP8 TFLOPS | 1000 TFLOPS | 661 TFLOPS | 661 TFLOPS | 478 TFLOPS | 766 TFLOPS | 838 TFLOPS | 830 TFLOPS | 296 TFLOPS | 549 TFLOPS | 1979 TFLOPS | 800 TFLOPS | 5033 TFLOPS | 491 TFLOPS | 406 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | rtx4090=0.66×, rtx4090_48gb=0.66×, l20=0.48×, ppu_m890l=0.77×, rtx5090=0.84×, ppu_m890p=0.83×, h20_96gb=0.30×, rtx_pro_5000=0.55×, h800_sxm=1.98×, ascend_950pr=0.80×, mi355x=5.03×, ppu_m530=0.49×, mi308x=0.41×, h20=0.30×, b300_sxm=4.50×, h100_sxm=1.98×, b200_sxm=4.50×, h200_sxm=1.98×, gb200=5.00×, gb300=5.00× |
| FP4 TFLOPS | 2000 TFLOPS | — | — | — | 1532 TFLOPS | 1678 TFLOPS | 1660 TFLOPS | — | 1098 TFLOPS | — | 1600 TFLOPS | 10066 TFLOPS | 982 TFLOPS | — | — | 13125 TFLOPS | — | 9000 TFLOPS | — | 10000 TFLOPS | 15000 TFLOPS | rtx4090=—, rtx4090_48gb=—, l20=—, ppu_m890l=0.77×, rtx5090=0.84×, ppu_m890p=0.83×, h20_96gb=—, rtx_pro_5000=0.55×, h800_sxm=—, ascend_950pr=0.80×, mi355x=5.03×, ppu_m530=0.49×, mi308x=—, h20=—, b300_sxm=6.56×, h100_sxm=—, b200_sxm=4.50×, h200_sxm=—, gb200=5.00×, gb300=7.50× |
| TDP | 600 W | 450 W | 450 W | 275 W | 850 W | 575 W | 1000 W | 500 W | 250 W | 700 W | 600 W | 750 W | 450 W | 650 W | 400 W | 1400 W | 700 W | 1000 W | 700 W | 1200 W | 1400 W | rtx4090=0.75×, rtx4090_48gb=0.75×, l20=0.46×, ppu_m890l=1.42×, rtx5090=0.96×, ppu_m890p=1.67×, h20_96gb=0.83×, rtx_pro_5000=0.42×, h800_sxm=1.17×, ascend_950pr=1.00×, mi355x=1.25×, ppu_m530=0.75×, mi308x=1.08×, h20=0.67×, b300_sxm=2.33×, h100_sxm=1.17×, b200_sxm=1.67×, h200_sxm=1.17×, gb200=2.00×, gb300=2.33× |
| SM 架构版本 | 100 | 89 | 89 | 89 | 0 | 100 | 0 | 90 | 100 | 90 | 0 | 0 | 0 | 0 | 90 | 103 | 90 | 100 | 90 | 100 | 103 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 64 | 8 | 64 | 8 | 8 | 8 | 4 | 8 | 64 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 4 | — |
| 节点内单 GPU 带宽 | 48 GB/s | 28 GB/s | 28 GB/s | 25 GB/s | 800 GB/s | 48 GB/s | 800 GB/s | 450 GB/s | 48 GB/s | 200 GB/s | 150 GB/s | 538 GB/s | 400 GB/s | 448 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | rtx4090=0.58×, rtx4090_48gb=0.58×, l20=0.52×, ppu_m890l=16.67×, rtx5090=1.00×, ppu_m890p=16.67×, h20_96gb=9.38×, rtx_pro_5000=1.00×, h800_sxm=4.17×, ascend_950pr=3.12×, mi355x=11.20×, ppu_m530=8.33×, mi308x=9.33×, h20=9.38×, b300_sxm=18.75×, h100_sxm=9.38×, b200_sxm=18.75×, h200_sxm=9.38×, gb200=18.75×, gb300=18.75× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 900 GB/s | rtx4090=1.00×, rtx4090_48gb=1.00×, l20=1.00×, ppu_m890l=16.00×, rtx5090=1.00×, ppu_m890p=16.00×, h20_96gb=1.00×, rtx_pro_5000=1.00×, h800_sxm=1.00×, ascend_950pr=1.00×, mi355x=1.00×, ppu_m530=8.00×, mi308x=1.00×, h20=1.00×, b300_sxm=2.00×, h100_sxm=1.00×, b200_sxm=2.00×, h200_sxm=1.00×, gb200=18.00×, gb300=18.00× |
| 互联拓扑 | pcie | pcie | pcie | pcie | icn_switch | pcie | icn_switch | nvswitch | pcie | nvswitch | fullmesh | fullmesh | icn_switch | fullmesh | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 32 GB/s | 32 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | rtx4090=0.50×, rtx4090_48gb=0.50×, l20=0.50×, ppu_m890l=2.00×, rtx5090=1.00×, ppu_m890p=2.00×, h20_96gb=1.00×, rtx_pro_5000=1.00×, h800_sxm=1.00×, ascend_950pr=1.00×, mi355x=1.00×, ppu_m530=2.00×, mi308x=1.00×, h20=1.00×, b300_sxm=2.00×, h100_sxm=1.00×, b200_sxm=2.00×, h200_sxm=1.00×, gb200=1.00×, gb300=1.00× |

## 端到端对比

| 指标 | rtx_pro_6000 | rtx4090 | rtx4090_48gb | l20 | ppu_m890l | rtx5090 | ppu_m890p | h20_96gb | rtx_pro_5000 | h800_sxm | ascend_950pr | mi355x | ppu_m530 | mi308x | h20 | b300_sxm | h100_sxm | b200_sxm | h200_sxm | gb200 | gb300 | 对比(vs rtx_pro_6000) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **108** | **1** | **22** | **18** | **141** | **16** | **234** | **116** | **86** | **85** | **109** | **515** | **78** | **188** | **140** | **515** | **85** | **305** | **204** | **314** | **495** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 108 | 1 | 22 | 18 | 141 | 16 | 234 | 116 | 86 | 85 | 109 | 515 | 78 | 188 | 140 | 515 | 85 | 305 | 204 | 314 | 495 | — |
| 单 decode step 延时(= TPOT) | 49.658 ms | 33.057 ms | 44.737 ms | 49.597 ms | 29.245 ms | 15.570 ms | 47.726 ms | 41.320 ms | 49.882 ms | 24.004 ms | 49.913 ms | 39.103 ms | 26.076 ms | 49.952 ms | 49.869 ms | 38.417 ms | 24.004 ms | 23.642 ms | 30.651 ms | 24.265 ms | 36.969 ms | rtx4090=0.67×, rtx4090_48gb=0.90×, l20=1.00×, ppu_m890l=0.59×, rtx5090=0.31×, ppu_m890p=0.96×, h20_96gb=0.83×, rtx_pro_5000=1.00×, h800_sxm=0.48×, ascend_950pr=1.01×, mi355x=0.79×, ppu_m530=0.53×, mi308x=1.01×, h20=1.00×, b300_sxm=0.77×, h100_sxm=0.48×, b200_sxm=0.48×, h200_sxm=0.62×, gb200=0.49×, gb300=0.74×  (越低越好) |
| tokens/s/gpu | 2174.876 | 30.251 | 491.766 | 362.922 | 4821.314 | 1027.590 | 4902.974 | 2807.334 | 1724.056 | 3541.120 | 2183.789 | 13170.301 | 2991.226 | 3763.595 | 2807.334 | 13405.698 | 3541.120 | 12900.549 | 6655.622 | 12940.456 | 13389.456 | rtx4090=0.01×, rtx4090_48gb=0.23×, l20=0.17×, ppu_m890l=2.22×, rtx5090=0.47×, ppu_m890p=2.25×, h20_96gb=1.29×, rtx_pro_5000=0.79×, h800_sxm=1.63×, ascend_950pr=1.00×, mi355x=6.06×, ppu_m530=1.38×, mi308x=1.73×, h20=1.29×, b300_sxm=6.16×, h100_sxm=1.63×, b200_sxm=5.93×, h200_sxm=3.06×, gb200=5.95×, gb300=6.16×  (越高越好) |
| Σ sol_math(SDK 口径) | 4.655 ms | 0.112 ms | 2.466 ms | 2.790 ms | 7.895 ms | 0.818 ms | 12.092 ms | 29.037 ms | 6.719 ms | 3.183 ms | 5.819 ms | 4.389 ms | 6.812 ms | 34.310 ms | 35.045 ms | 3.786 ms | 3.184 ms | 2.907 ms | 7.642 ms | 2.693 ms | 3.216 ms | rtx4090=0.02×, rtx4090_48gb=0.53×, l20=0.60×, ppu_m890l=1.70×, rtx5090=0.18×, ppu_m890p=2.60×, h20_96gb=6.24×, rtx_pro_5000=1.44×, h800_sxm=0.68×, ascend_950pr=1.25×, mi355x=0.94×, ppu_m530=1.46×, mi308x=7.37×, h20=7.53×, b300_sxm=0.81×, h100_sxm=0.68×, b200_sxm=0.62×, h200_sxm=1.64×, gb200=0.58×, gb300=0.69×  (越低越好) |
| Σ sol_mem(SDK 口径) | 49.662 ms | 33.059 ms | 44.738 ms | 49.599 ms | 28.737 ms | 15.571 ms | 43.984 ms | 23.853 ms | 49.886 ms | 24.005 ms | 49.917 ms | 38.272 ms | 26.078 ms | 26.069 ms | 27.135 ms | 38.272 ms | 24.005 ms | 23.640 ms | 30.653 ms | 24.267 ms | 36.879 ms | rtx4090=0.67×, rtx4090_48gb=0.90×, l20=1.00×, ppu_m890l=0.58×, rtx5090=0.31×, ppu_m890p=0.89×, h20_96gb=0.48×, rtx_pro_5000=1.00×, h800_sxm=0.48×, ascend_950pr=1.01×, mi355x=0.77×, ppu_m530=0.53×, mi308x=0.52×, h20=0.55×, b300_sxm=0.77×, h100_sxm=0.48×, b200_sxm=0.48×, h200_sxm=0.62×, gb200=0.49×, gb300=0.74×  (越低越好) |
| MFU | 9.37 % | 0.34 % | 5.51 % | 5.63 % | 26.99 % | 5.25 % | 25.33 % | 70.27 % | 13.47 % | 13.26 % | 11.66 % | 11.22 % | 26.12 % | 68.68 % | 70.27 % | 9.85 % | 13.26 % | 12.29 % | 24.93 % | 11.10 % | 8.70 % | rtx4090=0.04×, rtx4090_48gb=0.59×, l20=0.60×, ppu_m890l=2.88×, rtx5090=0.56×, ppu_m890p=2.70×, h20_96gb=7.50×, rtx_pro_5000=1.44×, h800_sxm=1.41×, ascend_950pr=1.24×, mi355x=1.20×, ppu_m530=2.79×, mi308x=7.33×, h20=7.50×, b300_sxm=1.05×, h100_sxm=1.42×, b200_sxm=1.31×, h200_sxm=2.66×, gb200=1.18×, gb300=0.93×  (越高越好) |
| MBU | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 98.25 % | 100.00 % | 92.15 % | 57.72 % | 100.00 % | 100.00 % | 100.00 % | 97.87 % | 100.00 % | 52.19 % | 54.41 % | 99.62 % | 100.00 % | 99.98 % | 100.00 % | 100.00 % | 99.75 % | rtx4090=1.00×, rtx4090_48gb=1.00×, l20=1.00×, ppu_m890l=0.98×, rtx5090=1.00×, ppu_m890p=0.92×, h20_96gb=0.58×, rtx_pro_5000=1.00×, h800_sxm=1.00×, ascend_950pr=1.00×, mi355x=0.98×, ppu_m530=1.00×, mi308x=0.52×, h20=0.54×, b300_sxm=1.00×, h100_sxm=1.00×, b200_sxm=1.00×, h200_sxm=1.00×, gb200=1.00×, gb300=1.00×  (越高越好) |
| 显存合计 / 容量 | 78.9 / 96 GiB (✅) | 36.8 / 24 GiB (❌ OOM) | 47.5 / 48 GiB (✅) | 45.5 / 48 GiB (✅) | 95.8 / 96 GiB (✅) | 31.7 / 32 GiB (✅) | 143.5 / 144 GiB (✅) | 95.7 / 96 GiB (✅) | 67.6 / 72 GiB (✅) | 79.8 / 80 GiB (✅) | 79.4 / 128 GiB (✅) | 287.6 / 288 GiB (✅) | 63.5 / 64 GiB (✅) | 132.6 / 192 GiB (✅) | 108.0 / 141 GiB (✅) | 287.6 / 288 GiB (✅) | 79.8 / 80 GiB (✅) | 179.9 / 180 GiB (✅) | 140.9 / 141 GiB (✅) | 184.5 / 185 GiB (✅) | 277.4 / 278 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | rtx_pro_6000 | rtx4090 | rtx4090_48gb | l20 | ppu_m890l | rtx5090 | ppu_m890p | h20_96gb | rtx_pro_5000 | h800_sxm | ascend_950pr | mi355x | ppu_m530 | mi308x | h20 | b300_sxm | h100_sxm | b200_sxm | h200_sxm | gb200 | gb300 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | max_bs=108  TPOT=49.66ms  tok/s/gpu=2174.9 | — | max_bs=22  TPOT=44.74ms  tok/s/gpu=491.8 | max_bs=18  TPOT=49.60ms  tok/s/gpu=362.9 | max_bs=141  TPOT=29.25ms  tok/s/gpu=4821.3 | max_bs=16  TPOT=15.57ms  tok/s/gpu=1027.6 | max_bs=234  TPOT=47.73ms  tok/s/gpu=4903.0 | max_bs=116  TPOT=41.32ms  tok/s/gpu=2807.3 | max_bs=86  TPOT=49.88ms  tok/s/gpu=1724.1 | max_bs=85  TPOT=24.00ms  tok/s/gpu=3541.1 | max_bs=109  TPOT=49.91ms  tok/s/gpu=2183.8 | — | max_bs=515  TPOT=39.10ms  tok/s/gpu=13170.3 | max_bs=78  TPOT=26.08ms  tok/s/gpu=2991.2 | — | — | max_bs=188  TPOT=49.95ms  tok/s/gpu=3763.6 | max_bs=140  TPOT=49.87ms  tok/s/gpu=2807.3 | max_bs=515  TPOT=38.42ms  tok/s/gpu=13405.7 | max_bs=85  TPOT=24.00ms  tok/s/gpu=3541.1 | max_bs=305  TPOT=23.64ms  tok/s/gpu=12900.5 | max_bs=204  TPOT=30.65ms  tok/s/gpu=6655.6 | max_bs=314  TPOT=24.27ms  tok/s/gpu=12940.5 | max_bs=495  TPOT=36.97ms  tok/s/gpu=13389.5 |

## 大类耗时对比

| 算子大类 | rtx_pro_6000 | rtx4090 | rtx4090_48gb | l20 | ppu_m890l | rtx5090 | ppu_m890p | h20_96gb | rtx_pro_5000 | h800_sxm | ascend_950pr | mi355x | ppu_m530 | mi308x | h20 | b300_sxm | h100_sxm | b200_sxm | h200_sxm | gb200 | gb300 | 差值(vs rtx_pro_6000) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GEMM | 12.269 ms | 32.509 ms | 32.670 ms | 38.079 ms | 6.317 ms | 10.656 ms | 9.675 ms | 25.678 ms | 14.505 ms | 9.975 ms | 12.248 ms | 3.511 ms | 8.108 ms | 30.341 ms | 30.991 ms | 2.825 ms | 9.975 ms | 2.564 ms | 7.153 ms | 2.564 ms | 2.760 ms | +20.241 ms | 2.65× |
| Attention | 36.373 ms | 0.535 ms | 11.739 ms | 11.205 ms | 22.305 ms | 4.781 ms | 37.017 ms | 15.217 ms | 34.416 ms | 13.647 ms | 36.641 ms | 34.624 ms | 17.480 ms | 19.079 ms | 18.366 ms | 34.624 ms | 13.647 ms | 20.506 ms | 22.859 ms | 21.111 ms | 33.280 ms | -35.839 ms | 0.01× |
| Elementwise / Norm | 1.020 ms | 0.015 ms | 0.329 ms | 0.314 ms | 0.626 ms | 0.134 ms | 1.038 ms | 0.427 ms | 0.965 ms | 0.383 ms | 1.028 ms | 0.971 ms | 0.490 ms | 0.535 ms | 0.515 ms | 0.971 ms | 0.383 ms | 0.575 ms | 0.641 ms | 0.592 ms | 0.933 ms | -1.005 ms | 0.01× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`rtx4090` 单卡吞吐(tokens/s/gpu)= **30.3**,`rtx_pro_6000` = **2174.9**,后者高 **71.89×**。问:为什么 `rtx4090` 吞吐更低?

### 第一步:`rtx4090` 的 max batch 受什么限制?

- **TPOT SLO 限制**:在 bs=1 时 TPOT 已 = **33.06 ms**,逼近 SLO,再加 batch 会超标。  此时显存只占 36.8 / 24 GiB,HBM 还有富余 → **瓶颈不在显存,而在延时**。

### 第二步:在各自 max_bs 上,哪个 stage 占了 `rtx4090` 的 TPOT?

| 算子大类 | `rtx4090` ms(占比) | `rtx_pro_6000` ms(占比) |
|---|---|---|
| GEMM | 32.509  (98.3%) | 12.269  (24.7%) |
| Attention | 0.535  (1.6%) | 36.373  (73.2%) |

### 第三步:根因 —— 哪个硬件轴让 `rtx4090` 受限?

- **GEMM**(`rtx4090` 耗 **32.51 ms**,占 98%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `rtx4090` 此轴 = 1.597e+12,`rtx_pro_6000` = 1.008e+12(差 **0.63×**)。  若 `rtx4090` 拥有 `rtx_pro_6000` 的 mem_bw,这段延时会降到 ≈ 51.50 ms(省 -19.00 ms),TPOT 放松后 max batch 才能拉大。

> ⚠️ **`rtx4090` 上 OOM**,另一个系统装得下 —— 通常源于 HBM 容量差异,对比表的 HBM 容量 行直接解释。


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**108**
- **全局 batch**(DP=1 × per-DP):**108**

### 在 max_bs=108 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.658 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.14 |
| **tokens/s/gpu(单卡吞吐)** | **2174.9** |
| tokens/s(整集群 / 单 decode worker) | 2174.9 |
| seq/s(请求速率) | 10.929 |
| seq/s/gpu | 10.9290 |

### 在 max_bs=108 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 55.37 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **78.92** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=108 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=108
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.658 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.662 ms |
| TPOT(decode 平均每 token) | 49.658 ms |
| tokens/s/gpu | 2174.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.655 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 49.662 ms |
| MFU(Σ sol_math / 每步实测) | 9.37% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 55.37 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **78.92** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36.373 | 73.2% | 8 |
| GEMM | 12.269 | 24.7% | 40 |
| Elementwise / Norm | 1.020 | 2.1% | 32 |
| **合计** | **49.662** | 100.0% | 80 |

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


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **33.057 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 33.059 ms |
| TPOT(decode 平均每 token) | 33.057 ms |
| tokens/s/gpu | 30.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.112 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.059 ms |
| MFU(Σ sol_math / 每步实测) | 0.34% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 0.51 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **36.77** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 32.509 | 98.3% | 35 |
| Attention | 0.535 | 1.6% | 7 |
| Elementwise / Norm | 0.015 | 0.0% | 28 |
| **合计** | **33.059** | 100.0% | 70 |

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

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**22**
- **全局 batch**(DP=1 × per-DP):**22**

### 在 max_bs=22 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 44.737 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.35 |
| **tokens/s/gpu(单卡吞吐)** | **491.8** |
| tokens/s(整集群 / 单 decode worker) | 491.8 |
| seq/s(请求速率) | 2.471 |
| seq/s/gpu | 2.4710 |

### 在 max_bs=22 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 11.28 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **47.54** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=22 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=22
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **44.737 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 44.738 ms |
| TPOT(decode 平均每 token) | 44.737 ms |
| tokens/s/gpu | 491.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.466 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 44.738 ms |
| MFU(Σ sol_math / 每步实测) | 5.51% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 11.28 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.54** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 32.670 | 73.0% | 40 |
| Attention | 11.739 | 26.2% | 8 |
| Elementwise / Norm | 0.329 | 0.7% | 32 |
| **合计** | **44.738** | 100.0% | 80 |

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


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**18**
- **全局 batch**(DP=1 × per-DP):**18**

### 在 max_bs=18 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.597 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.16 |
| **tokens/s/gpu(单卡吞吐)** | **362.9** |
| tokens/s(整集群 / 单 decode worker) | 362.9 |
| seq/s(请求速率) | 1.824 |
| seq/s/gpu | 1.8240 |

### 在 max_bs=18 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 9.23 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **45.49** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=18 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=18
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.597 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.599 ms |
| TPOT(decode 平均每 token) | 49.597 ms |
| tokens/s/gpu | 362.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.790 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 49.599 ms |
| MFU(Σ sol_math / 每步实测) | 5.63% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 9.23 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **45.49** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 38.079 | 76.8% | 40 |
| Attention | 11.205 | 22.6% | 8 |
| Elementwise / Norm | 0.314 | 0.6% | 32 |
| **合计** | **49.599** | 100.0% | 80 |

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


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**141**
- **全局 batch**(DP=1 × per-DP):**141**

### 在 max_bs=141 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 29.245 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 34.19 |
| **tokens/s/gpu(单卡吞吐)** | **4821.3** |
| tokens/s(整集群 / 单 decode worker) | 4821.3 |
| seq/s(请求速率) | 24.228 |
| seq/s/gpu | 24.2280 |

### 在 max_bs=141 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 72.29 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.84** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=141 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=141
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **29.245 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 29.248 ms |
| TPOT(decode 平均每 token) | 29.245 ms |
| tokens/s/gpu | 4821.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.895 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.737 ms |
| MFU(Σ sol_math / 每步实测) | 26.99% |
| MBU(Σ sol_mem / 每步实测)  | 98.25% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 72.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.84** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 22.305 | 76.3% | 8 |
| GEMM | 6.317 | 21.6% | 40 |
| Elementwise / Norm | 0.626 | 2.1% | 32 |
| **合计** | **29.248** | 100.0% | 80 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**16**
- **全局 batch**(DP=1 × per-DP):**16**

### 在 max_bs=16 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 15.570 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 64.22 |
| **tokens/s/gpu(单卡吞吐)** | **1027.6** |
| tokens/s(整集群 / 单 decode worker) | 1027.6 |
| seq/s(请求速率) | 5.164 |
| seq/s/gpu | 5.1640 |

### 在 max_bs=16 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 8.20 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **31.75** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=16 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=16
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **15.570 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.571 ms |
| TPOT(decode 平均每 token) | 15.570 ms |
| tokens/s/gpu | 1027.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.818 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.571 ms |
| MFU(Σ sol_math / 每步实测) | 5.25% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 8.20 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **31.75** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 10.656 | 68.4% | 40 |
| Attention | 4.781 | 30.7% | 8 |
| Elementwise / Norm | 0.134 | 0.9% | 32 |
| **合计** | **15.571** | 100.0% | 80 |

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


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**234**
- **全局 batch**(DP=1 × per-DP):**234**

### 在 max_bs=234 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.726 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.95 |
| **tokens/s/gpu(单卡吞吐)** | **4903.0** |
| tokens/s(整集群 / 单 decode worker) | 4903.0 |
| seq/s(请求速率) | 24.638 |
| seq/s/gpu | 24.6380 |

### 在 max_bs=234 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 119.97 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **143.52** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=234 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=234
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **47.726 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.730 ms |
| TPOT(decode 平均每 token) | 47.726 ms |
| tokens/s/gpu | 4903.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12.092 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 43.984 ms |
| MFU(Σ sol_math / 每步实测) | 25.33% |
| MBU(Σ sol_mem / 每步实测)  | 92.15% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 119.97 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.52** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 37.017 | 77.6% | 8 |
| GEMM | 9.675 | 20.3% | 40 |
| Elementwise / Norm | 1.038 | 2.2% | 32 |
| **合计** | **47.730** | 100.0% | 80 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**116**
- **全局 batch**(DP=1 × per-DP):**116**

### 在 max_bs=116 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 41.320 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.20 |
| **tokens/s/gpu(单卡吞吐)** | **2807.3** |
| tokens/s(整集群 / 单 decode worker) | 2807.3 |
| seq/s(请求速率) | 14.107 |
| seq/s/gpu | 14.1070 |

### 在 max_bs=116 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 59.47 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.73** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=116 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=116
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **41.320 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 41.322 ms |
| TPOT(decode 平均每 token) | 41.320 ms |
| tokens/s/gpu | 2807.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 29.037 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.853 ms |
| MFU(Σ sol_math / 每步实测) | 70.27% |
| MBU(Σ sol_mem / 每步实测)  | 57.72% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 59.47 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.73** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 25.678 | 62.1% | 40 |
| Attention | 15.217 | 36.8% | 8 |
| Elementwise / Norm | 0.427 | 1.0% | 32 |
| **合计** | **41.322** | 100.0% | 80 |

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


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**86**
- **全局 batch**(DP=1 × per-DP):**86**

### 在 max_bs=86 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.882 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.05 |
| **tokens/s/gpu(单卡吞吐)** | **1724.1** |
| tokens/s(整集群 / 单 decode worker) | 1724.1 |
| seq/s(请求速率) | 8.664 |
| seq/s/gpu | 8.6640 |

### 在 max_bs=86 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 44.09 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **67.64** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=86 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=86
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.882 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.886 ms |
| TPOT(decode 平均每 token) | 49.882 ms |
| tokens/s/gpu | 1724.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.719 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 49.886 ms |
| MFU(Σ sol_math / 每步实测) | 13.47% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 44.09 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **67.64** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.416 | 69.0% | 8 |
| GEMM | 14.505 | 29.1% | 40 |
| Elementwise / Norm | 0.965 | 1.9% | 32 |
| **合计** | **49.886** | 100.0% | 80 |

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


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**85**
- **全局 batch**(DP=1 × per-DP):**85**

### 在 max_bs=85 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 24.004 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 41.66 |
| **tokens/s/gpu(单卡吞吐)** | **3541.1** |
| tokens/s(整集群 / 单 decode worker) | 3541.1 |
| seq/s(请求速率) | 17.795 |
| seq/s/gpu | 17.7950 |

### 在 max_bs=85 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 43.58 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.84** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=85 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=85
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **24.004 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 24.005 ms |
| TPOT(decode 平均每 token) | 24.004 ms |
| tokens/s/gpu | 3541.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.183 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.005 ms |
| MFU(Σ sol_math / 每步实测) | 13.26% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 43.58 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.84** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 13.647 | 56.9% | 8 |
| GEMM | 9.975 | 41.6% | 40 |
| Elementwise / Norm | 0.383 | 1.6% | 32 |
| **合计** | **24.005** | 100.0% | 80 |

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


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**109**
- **全局 batch**(DP=1 × per-DP):**109**

### 在 max_bs=109 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.913 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.04 |
| **tokens/s/gpu(单卡吞吐)** | **2183.8** |
| tokens/s(整集群 / 单 decode worker) | 2183.8 |
| seq/s(请求速率) | 10.974 |
| seq/s/gpu | 10.9740 |

### 在 max_bs=109 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 55.88 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.43** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=109 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=109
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.913 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.917 ms |
| TPOT(decode 平均每 token) | 49.913 ms |
| tokens/s/gpu | 2183.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.819 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 49.917 ms |
| MFU(Σ sol_math / 每步实测) | 11.66% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 55.88 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.43** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36.641 | 73.4% | 8 |
| GEMM | 12.248 | 24.5% | 40 |
| Elementwise / Norm | 1.028 | 2.1% | 32 |
| **合计** | **49.917** | 100.0% | 80 |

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


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**515**
- **全局 batch**(DP=1 × per-DP):**515**

### 在 max_bs=515 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 39.103 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 25.57 |
| **tokens/s/gpu(单卡吞吐)** | **13170.3** |
| tokens/s(整集群 / 单 decode worker) | 13170.3 |
| seq/s(请求速率) | 66.182 |
| seq/s/gpu | 66.1820 |

### 在 max_bs=515 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 264.04 |
| 激活 activations | 0.13 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.61** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=515 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=515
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **39.103 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 39.107 ms |
| TPOT(decode 平均每 token) | 39.103 ms |
| tokens/s/gpu | 13170.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.389 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.272 ms |
| MFU(Σ sol_math / 每步实测) | 11.22% |
| MBU(Σ sol_mem / 每步实测)  | 97.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 264.04 |
| 激活 activations  | 0.13 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.61** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.624 | 88.5% | 8 |
| GEMM | 3.511 | 9.0% | 40 |
| Elementwise / Norm | 0.971 | 2.5% | 32 |
| **合计** | **39.107** | 100.0% | 80 |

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


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**78**
- **全局 batch**(DP=1 × per-DP):**78**

### 在 max_bs=78 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 26.076 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 38.35 |
| **tokens/s/gpu(单卡吞吐)** | **2991.2** |
| tokens/s(整集群 / 单 decode worker) | 2991.2 |
| seq/s(请求速率) | 15.031 |
| seq/s/gpu | 15.0310 |

### 在 max_bs=78 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 39.99 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **63.54** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=78 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=78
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **26.076 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 26.078 ms |
| TPOT(decode 平均每 token) | 26.076 ms |
| tokens/s/gpu | 2991.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.812 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.078 ms |
| MFU(Σ sol_math / 每步实测) | 26.12% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 39.99 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.54** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17.480 | 67.0% | 8 |
| GEMM | 8.108 | 31.1% | 40 |
| Elementwise / Norm | 0.490 | 1.9% | 32 |
| **合计** | **26.078** | 100.0% | 80 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**188**
- **全局 batch**(DP=1 × per-DP):**188**

### 在 max_bs=188 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.952 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.02 |
| **tokens/s/gpu(单卡吞吐)** | **3763.6** |
| tokens/s(整集群 / 单 decode worker) | 3763.6 |
| seq/s(请求速率) | 18.913 |
| seq/s/gpu | 18.9130 |

### 在 max_bs=188 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 96.39 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **132.65** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=188 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=188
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.952 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.954 ms |
| TPOT(decode 平均每 token) | 49.952 ms |
| tokens/s/gpu | 3763.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 34.310 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.069 ms |
| MFU(Σ sol_math / 每步实测) | 68.68% |
| MBU(Σ sol_mem / 每步实测)  | 52.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 96.39 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **132.65** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 30.341 | 60.7% | 40 |
| Attention | 19.079 | 38.2% | 8 |
| Elementwise / Norm | 0.535 | 1.1% | 32 |
| **合计** | **49.954** | 100.0% | 80 |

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


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**140**
- **全局 batch**(DP=1 × per-DP):**140**

### 在 max_bs=140 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.869 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.05 |
| **tokens/s/gpu(单卡吞吐)** | **2807.3** |
| tokens/s(整集群 / 单 decode worker) | 2807.3 |
| seq/s(请求速率) | 14.107 |
| seq/s/gpu | 14.1070 |

### 在 max_bs=140 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 71.78 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **108.04** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=140 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=140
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.869 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.871 ms |
| TPOT(decode 平均每 token) | 49.869 ms |
| tokens/s/gpu | 2807.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 35.045 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 27.135 ms |
| MFU(Σ sol_math / 每步实测) | 70.27% |
| MBU(Σ sol_mem / 每步实测)  | 54.41% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 71.78 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **108.04** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 30.991 | 62.1% | 40 |
| Attention | 18.366 | 36.8% | 8 |
| Elementwise / Norm | 0.515 | 1.0% | 32 |
| **合计** | **49.871** | 100.0% | 80 |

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


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**515**
- **全局 batch**(DP=1 × per-DP):**515**

### 在 max_bs=515 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 38.417 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 26.03 |
| **tokens/s/gpu(单卡吞吐)** | **13405.7** |
| tokens/s(整集群 / 单 decode worker) | 13405.7 |
| seq/s(请求速率) | 67.365 |
| seq/s/gpu | 67.3650 |

### 在 max_bs=515 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 264.04 |
| 激活 activations | 0.13 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.61** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=515 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=515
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **38.417 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 38.420 ms |
| TPOT(decode 平均每 token) | 38.417 ms |
| tokens/s/gpu | 13405.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.786 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.272 ms |
| MFU(Σ sol_math / 每步实测) | 9.85% |
| MBU(Σ sol_mem / 每步实测)  | 99.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 264.04 |
| 激活 activations  | 0.13 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.61** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.624 | 90.1% | 8 |
| GEMM | 2.825 | 7.4% | 40 |
| Elementwise / Norm | 0.971 | 2.5% | 32 |
| **合计** | **38.420** | 100.0% | 80 |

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


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**85**
- **全局 batch**(DP=1 × per-DP):**85**

### 在 max_bs=85 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 24.004 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 41.66 |
| **tokens/s/gpu(单卡吞吐)** | **3541.1** |
| tokens/s(整集群 / 单 decode worker) | 3541.1 |
| seq/s(请求速率) | 17.795 |
| seq/s/gpu | 17.7950 |

### 在 max_bs=85 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 43.58 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.84** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=85 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=85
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **24.004 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 24.005 ms |
| TPOT(decode 平均每 token) | 24.004 ms |
| tokens/s/gpu | 3541.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.184 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.005 ms |
| MFU(Σ sol_math / 每步实测) | 13.26% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 43.58 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.84** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 13.647 | 56.9% | 8 |
| GEMM | 9.975 | 41.6% | 40 |
| Elementwise / Norm | 0.383 | 1.6% | 32 |
| **合计** | **24.005** | 100.0% | 80 |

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


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**305**
- **全局 batch**(DP=1 × per-DP):**305**

### 在 max_bs=305 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 23.642 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 42.30 |
| **tokens/s/gpu(单卡吞吐)** | **12900.5** |
| tokens/s(整集群 / 单 decode worker) | 12900.5 |
| seq/s(请求速率) | 64.827 |
| seq/s/gpu | 64.8270 |

### 在 max_bs=305 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 156.37 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **179.92** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=305 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=305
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **23.642 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.645 ms |
| TPOT(decode 平均每 token) | 23.642 ms |
| tokens/s/gpu | 12900.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.907 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.640 ms |
| MFU(Σ sol_math / 每步实测) | 12.29% |
| MBU(Σ sol_mem / 每步实测)  | 99.98% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 156.37 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **179.92** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 20.506 | 86.7% | 8 |
| GEMM | 2.564 | 10.8% | 40 |
| Elementwise / Norm | 0.575 | 2.4% | 32 |
| **合计** | **23.645** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**204**
- **全局 batch**(DP=1 × per-DP):**204**

### 在 max_bs=204 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 30.651 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 32.63 |
| **tokens/s/gpu(单卡吞吐)** | **6655.6** |
| tokens/s(整集群 / 单 decode worker) | 6655.6 |
| seq/s(请求速率) | 33.445 |
| seq/s/gpu | 33.4450 |

### 在 max_bs=204 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 104.59 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **140.85** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=204 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=204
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **30.651 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.653 ms |
| TPOT(decode 平均每 token) | 30.651 ms |
| tokens/s/gpu | 6655.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.642 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.653 ms |
| MFU(Σ sol_math / 每步实测) | 24.93% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 104.59 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **140.85** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 22.859 | 74.6% | 8 |
| GEMM | 7.153 | 23.3% | 40 |
| Elementwise / Norm | 0.641 | 2.1% | 32 |
| **合计** | **30.653** | 100.0% | 80 |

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


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**314**
- **全局 batch**(DP=1 × per-DP):**314**

### 在 max_bs=314 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 24.265 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 41.21 |
| **tokens/s/gpu(单卡吞吐)** | **12940.5** |
| tokens/s(整集群 / 单 decode worker) | 12940.5 |
| seq/s(请求速率) | 65.027 |
| seq/s/gpu | 65.0270 |

### 在 max_bs=314 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 160.99 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **184.53** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=314 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=314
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **24.265 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 24.267 ms |
| TPOT(decode 平均每 token) | 24.265 ms |
| tokens/s/gpu | 12940.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.693 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.267 ms |
| MFU(Σ sol_math / 每步实测) | 11.10% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 160.99 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **184.53** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 21.111 | 87.0% | 8 |
| GEMM | 2.564 | 10.6% | 40 |
| Elementwise / Norm | 0.592 | 2.4% | 32 |
| **合计** | **24.267** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**495**
- **全局 batch**(DP=1 × per-DP):**495**

### 在 max_bs=495 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 36.969 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 27.05 |
| **tokens/s/gpu(单卡吞吐)** | **13389.5** |
| tokens/s(整集群 / 单 decode worker) | 13389.5 |
| seq/s(请求速率) | 67.284 |
| seq/s/gpu | 67.2840 |

### 在 max_bs=495 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 253.78 |
| 激活 activations | 0.12 |
| NCCL / 其他       | 4.20 |
| **合计**          | **277.35** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=495 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=495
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **36.969 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 36.973 ms |
| TPOT(decode 平均每 token) | 36.969 ms |
| tokens/s/gpu | 13389.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.216 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.879 ms |
| MFU(Σ sol_math / 每步实测) | 8.70% |
| MBU(Σ sol_mem / 每步实测)  | 99.75% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 253.78 |
| 激活 activations  | 0.12 |
| NCCL / 其他        | 4.20 |
| **合计**           | **277.35** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 33.280 | 90.0% | 8 |
| GEMM | 2.760 | 7.5% | 40 |
| Elementwise / Norm | 0.933 | 2.5% | 32 |
| **合计** | **36.973** | 100.0% | 80 |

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

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h20_96gb | gb300 | b200_sxm | mi308x | h100_sxm | gb200 | h800_sxm | mi355x | ascend_950pr | b300_sxm | h200_sxm | ppu_m890p | rtx_pro_6000 | l20 | ppu_m530 | rtx4090 | rtx4090_48gb | ppu_m890l | rtx5090 | rtx_pro_5000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 278 GiB | 180 GiB | 192 GiB | 80 GiB | 185 GiB | 80 GiB | 288 GiB | 128 GiB | 288 GiB | 141 GiB | 144 GiB | 96 GiB | 48 GiB | 64 GiB | 24 GiB | 48 GiB | 96 GiB | 32 GiB | 72 GiB | h20_96gb=0.68×, gb300=1.97×, b200_sxm=1.28×, mi308x=1.36×, h100_sxm=0.57×, gb200=1.31×, h800_sxm=0.57×, mi355x=2.04×, ascend_950pr=0.91×, b300_sxm=2.04×, h200_sxm=1.00×, ppu_m890p=1.02×, rtx_pro_6000=0.68×, l20=0.34×, ppu_m530=0.45×, rtx4090=0.17×, rtx4090_48gb=0.34×, ppu_m890l=0.68×, rtx5090=0.23×, rtx_pro_5000=0.51× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 5.3 TB/s | 3.4 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 1.6 TB/s | 8.0 TB/s | 4.8 TB/s | 3.4 TB/s | 1.6 TB/s | 0.9 TB/s | 2.4 TB/s | 1.0 TB/s | 1.0 TB/s | 3.4 TB/s | 1.8 TB/s | 1.3 TB/s | h20_96gb=1.00×, gb300=1.95×, b200_sxm=1.95×, mi308x=1.29×, h100_sxm=0.82×, gb200=1.95×, h800_sxm=0.82×, mi355x=1.95×, ascend_950pr=0.39×, b300_sxm=1.95×, h200_sxm=1.17×, ppu_m890p=0.83×, rtx_pro_6000=0.39×, l20=0.21×, ppu_m530=0.59×, rtx4090=0.25×, rtx4090_48gb=0.25×, ppu_m890l=0.83×, rtx5090=0.44×, rtx_pro_5000=0.33× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 203 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 2517 TFLOPS | 425 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 415 TFLOPS | 468 TFLOPS | 239 TFLOPS | 246 TFLOPS | 330 TFLOPS | 330 TFLOPS | 383 TFLOPS | 419 TFLOPS | 274 TFLOPS | h20_96gb=1.00×, gb300=16.89×, b200_sxm=15.20×, mi308x=1.37×, h100_sxm=6.68×, gb200=16.89×, h800_sxm=6.68×, mi355x=17.00×, ascend_950pr=2.87×, b300_sxm=15.20×, h200_sxm=6.68×, ppu_m890p=2.80×, rtx_pro_6000=3.16×, l20=1.61×, ppu_m530=1.66×, rtx4090=2.23×, rtx4090_48gb=2.23×, ppu_m890l=2.59×, rtx5090=2.83×, rtx_pro_5000=1.85× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 406 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 1979 TFLOPS | 5033 TFLOPS | 800 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 830 TFLOPS | 1000 TFLOPS | 478 TFLOPS | 491 TFLOPS | 661 TFLOPS | 661 TFLOPS | 766 TFLOPS | 838 TFLOPS | 549 TFLOPS | h20_96gb=1.00×, gb300=16.89×, b200_sxm=15.20×, mi308x=1.37×, h100_sxm=6.68×, gb200=16.89×, h800_sxm=6.69×, mi355x=17.00×, ascend_950pr=2.70×, b300_sxm=15.20×, h200_sxm=6.68×, ppu_m890p=2.80×, rtx_pro_6000=3.38×, l20=1.61×, ppu_m530=1.66×, rtx4090=2.23×, rtx4090_48gb=2.23×, ppu_m890l=2.59×, rtx5090=2.83×, rtx_pro_5000=1.85× |
| FP4 TFLOPS | — | — | 15000 TFLOPS | 9000 TFLOPS | — | — | 10000 TFLOPS | — | 10066 TFLOPS | 1600 TFLOPS | 13125 TFLOPS | — | 1660 TFLOPS | 2000 TFLOPS | — | 982 TFLOPS | — | — | 1532 TFLOPS | 1678 TFLOPS | 1098 TFLOPS | h20_96gb=—, gb300=—, b200_sxm=—, mi308x=—, h100_sxm=—, gb200=—, h800_sxm=—, mi355x=—, ascend_950pr=—, b300_sxm=—, h200_sxm=—, ppu_m890p=—, rtx_pro_6000=—, l20=—, ppu_m530=—, rtx4090=—, rtx4090_48gb=—, ppu_m890l=—, rtx5090=—, rtx_pro_5000=— |
| TDP | 400 W | 500 W | 1400 W | 1000 W | 650 W | 700 W | 1200 W | 700 W | 750 W | 600 W | 1400 W | 700 W | 1000 W | 600 W | 275 W | 450 W | 450 W | 450 W | 850 W | 575 W | 250 W | h20_96gb=1.25×, gb300=3.50×, b200_sxm=2.50×, mi308x=1.62×, h100_sxm=1.75×, gb200=3.00×, h800_sxm=1.75×, mi355x=1.88×, ascend_950pr=1.50×, b300_sxm=3.50×, h200_sxm=1.75×, ppu_m890p=2.50×, rtx_pro_6000=1.50×, l20=0.69×, ppu_m530=1.12×, rtx4090=1.12×, rtx4090_48gb=1.12×, ppu_m890l=2.12×, rtx5090=1.44×, rtx_pro_5000=0.62× |
| SM 架构版本 | 90 | 90 | 103 | 100 | 0 | 90 | 100 | 90 | 0 | 0 | 103 | 90 | 0 | 100 | 89 | 0 | 89 | 89 | 0 | 100 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 8 | 8 | 8 | 4 | 8 | 8 | 4 | 8 | 8 | 64 | 8 | 8 | 64 | 8 | 8 | 64 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 448 GB/s | 450 GB/s | 900 GB/s | 200 GB/s | 538 GB/s | 150 GB/s | 900 GB/s | 450 GB/s | 800 GB/s | 48 GB/s | 25 GB/s | 400 GB/s | 28 GB/s | 28 GB/s | 800 GB/s | 48 GB/s | 48 GB/s | h20_96gb=1.00×, gb300=2.00×, b200_sxm=2.00×, mi308x=1.00×, h100_sxm=1.00×, gb200=2.00×, h800_sxm=0.44×, mi355x=1.19×, ascend_950pr=0.33×, b300_sxm=2.00×, h200_sxm=1.00×, ppu_m890p=1.78×, rtx_pro_6000=0.11×, l20=0.06×, ppu_m530=0.89×, rtx4090=0.06×, rtx4090_48gb=0.06×, ppu_m890l=1.78×, rtx5090=0.11×, rtx_pro_5000=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 900 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | h20_96gb=1.00×, gb300=18.00×, b200_sxm=2.00×, mi308x=1.00×, h100_sxm=1.00×, gb200=18.00×, h800_sxm=1.00×, mi355x=1.00×, ascend_950pr=1.00×, b300_sxm=2.00×, h200_sxm=1.00×, ppu_m890p=16.00×, rtx_pro_6000=1.00×, l20=1.00×, ppu_m530=8.00×, rtx4090=1.00×, rtx4090_48gb=1.00×, ppu_m890l=16.00×, rtx5090=1.00×, rtx_pro_5000=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | nvswitch | fullmesh | fullmesh | nvswitch | nvswitch | icn_switch | pcie | pcie | icn_switch | pcie | pcie | icn_switch | pcie | pcie | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 32 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | h20_96gb=1.00×, gb300=1.00×, b200_sxm=2.00×, mi308x=1.00×, h100_sxm=1.00×, gb200=1.00×, h800_sxm=1.00×, mi355x=1.00×, ascend_950pr=1.00×, b300_sxm=2.00×, h200_sxm=1.00×, ppu_m890p=2.00×, rtx_pro_6000=1.00×, l20=0.50×, ppu_m530=2.00×, rtx4090=0.50×, rtx4090_48gb=0.50×, ppu_m890l=2.00×, rtx5090=1.00×, rtx_pro_5000=1.00× |

## 端到端对比

| 指标 | h20 | h20_96gb | gb300 | b200_sxm | mi308x | h100_sxm | gb200 | h800_sxm | mi355x | ascend_950pr | b300_sxm | h200_sxm | ppu_m890p | rtx_pro_6000 | l20 | ppu_m530 | rtx4090 | rtx4090_48gb | ppu_m890l | rtx5090 | rtx_pro_5000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **26** | **15** | **64** | **39** | **39** | **11** | **41** | **11** | **67** | **14** | **67** | **26** | **30** | **14** | **2** | **10** | **1** | **2** | **18** | **2** | **11** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 26 | 15 | 64 | 39 | 39 | 11 | 41 | 11 | 67 | 14 | 67 | 26 | 30 | 14 | 2 | 10 | 1 | 2 | 18 | 2 | 11 | — |
| 单 decode step 延时(= TPOT) | 34.819 ms | 23.468 ms | 36.208 ms | 22.997 ms | 37.368 ms | 23.671 ms | 24.054 ms | 23.671 ms | 37.793 ms | 48.933 ms | 37.793 ms | 29.741 ms | 42.921 ms | 49.025 ms | 47.711 ms | 25.576 ms | 36.698 ms | 40.896 ms | 28.001 ms | 15.313 ms | 48.817 ms | h20_96gb=0.67×, gb300=1.04×, b200_sxm=0.66×, mi308x=1.07×, h100_sxm=0.68×, gb200=0.69×, h800_sxm=0.68×, mi355x=1.09×, ascend_950pr=1.41×, b300_sxm=1.09×, h200_sxm=0.85×, ppu_m890p=1.23×, rtx_pro_6000=1.41×, l20=1.37×, ppu_m530=0.73×, rtx4090=1.05×, rtx4090_48gb=1.17×, ppu_m890l=0.80×, rtx5090=0.44×, rtx_pro_5000=1.40×  (越低越好) |
| tokens/s/gpu | 746.721 | 639.156 | 1767.583 | 1695.868 | 1043.668 | 464.701 | 1704.504 | 464.701 | 1772.820 | 286.108 | 1772.820 | 874.210 | 698.964 | 285.571 | 41.919 | 390.989 | 27.249 | 48.905 | 642.845 | 130.606 | 225.331 | h20_96gb=0.86×, gb300=2.37×, b200_sxm=2.27×, mi308x=1.40×, h100_sxm=0.62×, gb200=2.28×, h800_sxm=0.62×, mi355x=2.37×, ascend_950pr=0.38×, b300_sxm=2.37×, h200_sxm=1.17×, ppu_m890p=0.94×, rtx_pro_6000=0.38×, l20=0.06×, ppu_m530=0.52×, rtx4090=0.04×, rtx4090_48gb=0.07×, ppu_m890l=0.86×, rtx5090=0.17×, rtx_pro_5000=0.30×  (越高越好) |
| Σ sol_math(SDK 口径) | 11.666 ms | 6.731 ms | 1.167 ms | 0.881 ms | 12.758 ms | 0.739 ms | 0.833 ms | 0.738 ms | 1.353 ms | 1.775 ms | 1.367 ms | 1.746 ms | 3.673 ms | 1.426 ms | 0.556 ms | 2.069 ms | 0.201 ms | 0.402 ms | 2.388 ms | 0.242 ms | 2.036 ms | h20_96gb=0.58×, gb300=0.10×, b200_sxm=0.08×, mi308x=1.09×, h100_sxm=0.06×, gb200=0.07×, h800_sxm=0.06×, mi355x=0.12×, ascend_950pr=0.15×, b300_sxm=0.12×, h200_sxm=0.15×, ppu_m890p=0.31×, rtx_pro_6000=0.12×, l20=0.05×, ppu_m530=0.18×, rtx4090=0.02×, rtx4090_48gb=0.03×, ppu_m890l=0.20×, rtx5090=0.02×, rtx_pro_5000=0.17×  (越低越好) |
| Σ sol_mem(SDK 口径) | 34.819 ms | 23.469 ms | 36.208 ms | 22.997 ms | 37.313 ms | 23.671 ms | 24.054 ms | 23.671 ms | 37.793 ms | 48.933 ms | 37.793 ms | 29.741 ms | 42.921 ms | 49.025 ms | 47.712 ms | 25.576 ms | 36.700 ms | 40.896 ms | 28.001 ms | 15.313 ms | 48.818 ms | h20_96gb=0.67×, gb300=1.04×, b200_sxm=0.66×, mi308x=1.07×, h100_sxm=0.68×, gb200=0.69×, h800_sxm=0.68×, mi355x=1.09×, ascend_950pr=1.41×, b300_sxm=1.09×, h200_sxm=0.85×, ppu_m890p=1.23×, rtx_pro_6000=1.41×, l20=1.37×, ppu_m530=0.73×, rtx4090=1.05×, rtx4090_48gb=1.17×, ppu_m890l=0.80×, rtx5090=0.44×, rtx_pro_5000=1.40×  (越低越好) |
| MFU | 33.51 % | 28.68 % | 3.22 % | 3.83 % | 34.14 % | 3.12 % | 3.46 % | 3.12 % | 3.58 % | 3.63 % | 3.62 % | 5.87 % | 8.56 % | 2.91 % | 1.16 % | 8.09 % | 0.55 % | 0.98 % | 8.53 % | 1.58 % | 4.17 % | h20_96gb=0.86×, gb300=0.10×, b200_sxm=0.11×, mi308x=1.02×, h100_sxm=0.09×, gb200=0.10×, h800_sxm=0.09×, mi355x=0.11×, ascend_950pr=0.11×, b300_sxm=0.11×, h200_sxm=0.18×, ppu_m890p=0.26×, rtx_pro_6000=0.09×, l20=0.03×, ppu_m530=0.24×, rtx4090=0.02×, rtx4090_48gb=0.03×, ppu_m890l=0.25×, rtx5090=0.05×, rtx_pro_5000=0.12×  (越高越好) |
| MBU | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 99.85 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | h20_96gb=1.00×, gb300=1.00×, b200_sxm=1.00×, mi308x=1.00×, h100_sxm=1.00×, gb200=1.00×, h800_sxm=1.00×, mi355x=1.00×, ascend_950pr=1.00×, b300_sxm=1.00×, h200_sxm=1.00×, ppu_m890p=1.00×, rtx_pro_6000=1.00×, l20=1.00×, ppu_m530=1.00×, rtx4090=1.00×, rtx4090_48gb=1.00×, ppu_m890l=1.00×, rtx5090=1.00×, rtx_pro_5000=1.00×  (越高越好) |
| 显存合计 / 容量 | 138.5 / 141 GiB (✅) | 95.2 / 96 GiB (✅) | 275.1 / 278 GiB (✅) | 176.8 / 180 GiB (✅) | 189.6 / 192 GiB (✅) | 79.5 / 80 GiB (✅) | 184.7 / 185 GiB (✅) | 79.5 / 80 GiB (✅) | 286.9 / 288 GiB (✅) | 78.6 / 128 GiB (✅) | 286.9 / 288 GiB (✅) | 138.5 / 141 GiB (✅) | 141.5 / 144 GiB (✅) | 78.6 / 96 GiB (✅) | 44.1 / 48 GiB (✅) | 62.9 / 64 GiB (✅) | 40.2 / 24 GiB (❌ OOM) | 44.1 / 48 GiB (✅) | 94.3 / 96 GiB (✅) | 31.4 / 32 GiB (✅) | 66.8 / 72 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | gb300 | b200_sxm | mi308x | h100_sxm | gb200 | h800_sxm | mi355x | ascend_950pr | b300_sxm | h200_sxm | ppu_m890p | rtx_pro_6000 | l20 | ppu_m530 | rtx4090 | rtx4090_48gb | ppu_m890l | rtx5090 | rtx_pro_5000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=26  TPOT=34.82ms  tok/s/gpu=746.7 | max_bs=15  TPOT=23.47ms  tok/s/gpu=639.2 | max_bs=64  TPOT=36.21ms  tok/s/gpu=1767.6 | max_bs=39  TPOT=23.00ms  tok/s/gpu=1695.9 | max_bs=39  TPOT=37.37ms  tok/s/gpu=1043.7 | max_bs=11  TPOT=23.67ms  tok/s/gpu=464.7 | max_bs=41  TPOT=24.05ms  tok/s/gpu=1704.5 | max_bs=11  TPOT=23.67ms  tok/s/gpu=464.7 | max_bs=67  TPOT=37.79ms  tok/s/gpu=1772.8 | max_bs=14  TPOT=48.93ms  tok/s/gpu=286.1 | max_bs=67  TPOT=37.79ms  tok/s/gpu=1772.8 | max_bs=26  TPOT=29.74ms  tok/s/gpu=874.2 | max_bs=30  TPOT=42.92ms  tok/s/gpu=699.0 | max_bs=14  TPOT=49.02ms  tok/s/gpu=285.6 | max_bs=2  TPOT=47.71ms  tok/s/gpu=41.9 | max_bs=10  TPOT=25.58ms  tok/s/gpu=391.0 | — | max_bs=2  TPOT=40.90ms  tok/s/gpu=48.9 | max_bs=18  TPOT=28.00ms  tok/s/gpu=642.8 | max_bs=2  TPOT=15.31ms  tok/s/gpu=130.6 | max_bs=11  TPOT=48.82ms  tok/s/gpu=225.3 |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | gb300 | b200_sxm | mi308x | h100_sxm | gb200 | h800_sxm | mi355x | ascend_950pr | b300_sxm | h200_sxm | ppu_m890p | rtx_pro_6000 | l20 | ppu_m530 | rtx4090 | rtx4090_48gb | ppu_m890l | rtx5090 | rtx_pro_5000 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GEMM | 8.040 ms | 8.019 ms | 2.424 ms | 2.410 ms | 6.294 ms | 9.805 ms | 2.412 ms | 9.805 ms | 2.426 ms | 11.982 ms | 2.426 ms | 6.867 ms | 5.660 ms | 12.005 ms | 37.936 ms | 7.981 ms | 32.509 ms | 32.517 ms | 5.644 ms | 10.621 ms | 14.255 ms | -0.021 ms | 1.00× |
| Attention | 26.684 ms | 15.395 ms | 33.663 ms | 20.513 ms | 30.964 ms | 13.817 ms | 21.565 ms | 13.817 ms | 35.241 ms | 36.819 ms | 35.241 ms | 22.793 ms | 37.128 ms | 36.888 ms | 9.740 ms | 17.533 ms | 4.176 ms | 8.349 ms | 22.277 ms | 4.675 ms | 34.439 ms | -11.289 ms | 0.58× |
| Elementwise / Norm | 0.096 ms | 0.055 ms | 0.121 ms | 0.074 ms | 0.111 ms | 0.050 ms | 0.077 ms | 0.050 ms | 0.126 ms | 0.132 ms | 0.126 ms | 0.082 ms | 0.133 ms | 0.132 ms | 0.035 ms | 0.063 ms | 0.015 ms | 0.030 ms | 0.080 ms | 0.017 ms | 0.123 ms | -0.040 ms | 0.58× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **639.2**,`h20` = **746.7**,后者高 **1.17×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TPOT?

| 算子大类 | `h20_96gb` ms(占比) | `h20` ms(占比) |
|---|---|---|
| Attention | 15.395  (65.6%) | 26.684  (76.6%) |
| GEMM | 8.019  (34.2%) | 8.040  (23.1%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **15.39 ms**,占 66%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 15.39 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`h20_96gb` 耗 **8.02 ms**,占 34%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 8.02 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**26**
- **全局 batch**(DP=1 × per-DP):**26**

### 在 max_bs=26 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 34.819 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 28.72 |
| **tokens/s/gpu(单卡吞吐)** | **746.7** |
| tokens/s(整集群 / 单 decode worker) | 746.7 |
| seq/s(请求速率) | 3.752 |
| seq/s/gpu | 3.7520 |

### 在 max_bs=26 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 102.20 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **138.46** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=26 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=26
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **34.819 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 34.819 ms |
| TPOT(decode 平均每 token) | 34.819 ms |
| tokens/s/gpu | 746.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11.666 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 34.819 ms |
| MFU(Σ sol_math / 每步实测) | 33.51% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 102.20 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **138.46** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 26.684 | 76.6% | 8 |
| GEMM | 8.040 | 23.1% | 40 |
| Elementwise / Norm | 0.096 | 0.3% | 32 |
| **合计** | **34.819** | 100.0% | 80 |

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


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**15**
- **全局 batch**(DP=1 × per-DP):**15**

### 在 max_bs=15 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 23.468 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 42.61 |
| **tokens/s/gpu(单卡吞吐)** | **639.2** |
| tokens/s(整集群 / 单 decode worker) | 639.2 |
| seq/s(请求速率) | 3.212 |
| seq/s/gpu | 3.2120 |

### 在 max_bs=15 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 58.96 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.22** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=15 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=15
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **23.468 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.469 ms |
| TPOT(decode 平均每 token) | 23.468 ms |
| tokens/s/gpu | 639.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.731 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.469 ms |
| MFU(Σ sol_math / 每步实测) | 28.68% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 58.96 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.22** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 15.395 | 65.6% | 8 |
| GEMM | 8.019 | 34.2% | 40 |
| Elementwise / Norm | 0.055 | 0.2% | 32 |
| **合计** | **23.469** | 100.0% | 80 |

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


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**64**
- **全局 batch**(DP=1 × per-DP):**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 36.208 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 27.62 |
| **tokens/s/gpu(单卡吞吐)** | **1767.6** |
| tokens/s(整集群 / 单 decode worker) | 1767.6 |
| seq/s(请求速率) | 8.882 |
| seq/s/gpu | 8.8820 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 251.56 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **275.11** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=64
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **36.208 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 36.208 ms |
| TPOT(decode 平均每 token) | 36.208 ms |
| tokens/s/gpu | 1767.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.167 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.208 ms |
| MFU(Σ sol_math / 每步实测) | 3.22% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 251.56 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **275.11** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 33.663 | 93.0% | 8 |
| GEMM | 2.424 | 6.7% | 40 |
| Elementwise / Norm | 0.121 | 0.3% | 32 |
| **合计** | **36.208** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**39**
- **全局 batch**(DP=1 × per-DP):**39**

### 在 max_bs=39 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 22.997 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 43.48 |
| **tokens/s/gpu(单卡吞吐)** | **1695.9** |
| tokens/s(整集群 / 单 decode worker) | 1695.9 |
| seq/s(请求速率) | 8.522 |
| seq/s/gpu | 8.5220 |

### 在 max_bs=39 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 153.30 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **176.84** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=39 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=39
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **22.997 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 22.997 ms |
| TPOT(decode 平均每 token) | 22.997 ms |
| tokens/s/gpu | 1695.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.881 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.997 ms |
| MFU(Σ sol_math / 每步实测) | 3.83% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 153.30 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **176.84** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 20.513 | 89.2% | 8 |
| GEMM | 2.410 | 10.5% | 40 |
| Elementwise / Norm | 0.074 | 0.3% | 32 |
| **合计** | **22.997** | 100.0% | 80 |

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


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**39**
- **全局 batch**(DP=1 × per-DP):**39**

### 在 max_bs=39 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 37.368 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 26.76 |
| **tokens/s/gpu(单卡吞吐)** | **1043.7** |
| tokens/s(整集群 / 单 decode worker) | 1043.7 |
| seq/s(请求速率) | 5.245 |
| seq/s/gpu | 5.2450 |

### 在 max_bs=39 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 153.30 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **189.56** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=39 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=39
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **37.368 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 37.369 ms |
| TPOT(decode 平均每 token) | 37.368 ms |
| tokens/s/gpu | 1043.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12.758 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.313 ms |
| MFU(Σ sol_math / 每步实测) | 34.14% |
| MBU(Σ sol_mem / 每步实测)  | 99.85% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 153.30 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **189.56** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 30.964 | 82.9% | 8 |
| GEMM | 6.294 | 16.8% | 40 |
| Elementwise / Norm | 0.111 | 0.3% | 32 |
| **合计** | **37.369** | 100.0% | 80 |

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


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**11**
- **全局 batch**(DP=1 × per-DP):**11**

### 在 max_bs=11 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 23.671 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 42.25 |
| **tokens/s/gpu(单卡吞吐)** | **464.7** |
| tokens/s(整集群 / 单 decode worker) | 464.7 |
| seq/s(请求速率) | 2.335 |
| seq/s/gpu | 2.3350 |

### 在 max_bs=11 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 43.24 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.50** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=11 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=11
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **23.671 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.671 ms |
| TPOT(decode 平均每 token) | 23.671 ms |
| tokens/s/gpu | 464.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.739 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.671 ms |
| MFU(Σ sol_math / 每步实测) | 3.12% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 43.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.50** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 13.817 | 58.4% | 8 |
| GEMM | 9.805 | 41.4% | 40 |
| Elementwise / Norm | 0.050 | 0.2% | 32 |
| **合计** | **23.671** | 100.0% | 80 |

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


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**41**
- **全局 batch**(DP=1 × per-DP):**41**

### 在 max_bs=41 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 24.054 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 41.57 |
| **tokens/s/gpu(单卡吞吐)** | **1704.5** |
| tokens/s(整集群 / 单 decode worker) | 1704.5 |
| seq/s(请求速率) | 8.565 |
| seq/s/gpu | 8.5650 |

### 在 max_bs=41 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 161.16 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **184.70** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=41 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=41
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **24.054 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 24.054 ms |
| TPOT(decode 平均每 token) | 24.054 ms |
| tokens/s/gpu | 1704.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.833 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.054 ms |
| MFU(Σ sol_math / 每步实测) | 3.46% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 161.16 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **184.70** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 21.565 | 89.7% | 8 |
| GEMM | 2.412 | 10.0% | 40 |
| Elementwise / Norm | 0.077 | 0.3% | 32 |
| **合计** | **24.054** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**11**
- **全局 batch**(DP=1 × per-DP):**11**

### 在 max_bs=11 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 23.671 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 42.25 |
| **tokens/s/gpu(单卡吞吐)** | **464.7** |
| tokens/s(整集群 / 单 decode worker) | 464.7 |
| seq/s(请求速率) | 2.335 |
| seq/s/gpu | 2.3350 |

### 在 max_bs=11 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 43.24 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.50** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=11 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=11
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **23.671 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.671 ms |
| TPOT(decode 平均每 token) | 23.671 ms |
| tokens/s/gpu | 464.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.738 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.671 ms |
| MFU(Σ sol_math / 每步实测) | 3.12% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 43.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.50** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 13.817 | 58.4% | 8 |
| GEMM | 9.805 | 41.4% | 40 |
| Elementwise / Norm | 0.050 | 0.2% | 32 |
| **合计** | **23.671** | 100.0% | 80 |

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


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**67**
- **全局 batch**(DP=1 × per-DP):**67**

### 在 max_bs=67 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 37.793 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 26.46 |
| **tokens/s/gpu(单卡吞吐)** | **1772.8** |
| tokens/s(整集群 / 单 decode worker) | 1772.8 |
| seq/s(请求速率) | 8.909 |
| seq/s/gpu | 8.9090 |

### 在 max_bs=67 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 263.35 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **286.90** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=67 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=67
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **37.793 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 37.793 ms |
| TPOT(decode 平均每 token) | 37.793 ms |
| tokens/s/gpu | 1772.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.353 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.793 ms |
| MFU(Σ sol_math / 每步实测) | 3.58% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 263.35 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **286.90** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 35.241 | 93.2% | 8 |
| GEMM | 2.426 | 6.4% | 40 |
| Elementwise / Norm | 0.126 | 0.3% | 32 |
| **合计** | **37.793** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**14**
- **全局 batch**(DP=1 × per-DP):**14**

### 在 max_bs=14 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.933 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.44 |
| **tokens/s/gpu(单卡吞吐)** | **286.1** |
| tokens/s(整集群 / 单 decode worker) | 286.1 |
| seq/s(请求速率) | 1.438 |
| seq/s/gpu | 1.4380 |

### 在 max_bs=14 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 55.03 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **78.58** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=14 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=14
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **48.933 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.933 ms |
| TPOT(decode 平均每 token) | 48.933 ms |
| tokens/s/gpu | 286.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.775 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 48.933 ms |
| MFU(Σ sol_math / 每步实测) | 3.63% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 55.03 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **78.58** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36.819 | 75.2% | 8 |
| GEMM | 11.982 | 24.5% | 40 |
| Elementwise / Norm | 0.132 | 0.3% | 32 |
| **合计** | **48.933** | 100.0% | 80 |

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


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**67**
- **全局 batch**(DP=1 × per-DP):**67**

### 在 max_bs=67 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 37.793 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 26.46 |
| **tokens/s/gpu(单卡吞吐)** | **1772.8** |
| tokens/s(整集群 / 单 decode worker) | 1772.8 |
| seq/s(请求速率) | 8.909 |
| seq/s/gpu | 8.9090 |

### 在 max_bs=67 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 263.35 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **286.90** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=67 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=67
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **37.793 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 37.793 ms |
| TPOT(decode 平均每 token) | 37.793 ms |
| tokens/s/gpu | 1772.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.367 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.793 ms |
| MFU(Σ sol_math / 每步实测) | 3.62% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 263.35 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **286.90** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 35.241 | 93.2% | 8 |
| GEMM | 2.426 | 6.4% | 40 |
| Elementwise / Norm | 0.126 | 0.3% | 32 |
| **合计** | **37.793** | 100.0% | 80 |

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


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**26**
- **全局 batch**(DP=1 × per-DP):**26**

### 在 max_bs=26 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 29.741 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 33.62 |
| **tokens/s/gpu(单卡吞吐)** | **874.2** |
| tokens/s(整集群 / 单 decode worker) | 874.2 |
| seq/s(请求速率) | 4.393 |
| seq/s/gpu | 4.3930 |

### 在 max_bs=26 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 102.20 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **138.46** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=26 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=26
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **29.741 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 29.741 ms |
| TPOT(decode 平均每 token) | 29.741 ms |
| tokens/s/gpu | 874.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.746 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.741 ms |
| MFU(Σ sol_math / 每步实测) | 5.87% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 102.20 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **138.46** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 22.793 | 76.6% | 8 |
| GEMM | 6.867 | 23.1% | 40 |
| Elementwise / Norm | 0.082 | 0.3% | 32 |
| **合计** | **29.741** | 100.0% | 80 |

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


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**30**
- **全局 batch**(DP=1 × per-DP):**30**

### 在 max_bs=30 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 42.921 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.30 |
| **tokens/s/gpu(单卡吞吐)** | **699.0** |
| tokens/s(整集群 / 单 decode worker) | 699.0 |
| seq/s(请求速率) | 3.512 |
| seq/s/gpu | 3.5120 |

### 在 max_bs=30 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 117.92 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **141.47** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=30 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=30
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **42.921 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 42.921 ms |
| TPOT(decode 平均每 token) | 42.921 ms |
| tokens/s/gpu | 699.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.673 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 42.921 ms |
| MFU(Σ sol_math / 每步实测) | 8.56% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 117.92 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **141.47** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 37.128 | 86.5% | 8 |
| GEMM | 5.660 | 13.2% | 40 |
| Elementwise / Norm | 0.133 | 0.3% | 32 |
| **合计** | **42.921** | 100.0% | 80 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**14**
- **全局 batch**(DP=1 × per-DP):**14**

### 在 max_bs=14 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.025 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.40 |
| **tokens/s/gpu(单卡吞吐)** | **285.6** |
| tokens/s(整集群 / 单 decode worker) | 285.6 |
| seq/s(请求速率) | 1.435 |
| seq/s/gpu | 1.4350 |

### 在 max_bs=14 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 55.03 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **78.58** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=14 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=14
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.025 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.025 ms |
| TPOT(decode 平均每 token) | 49.025 ms |
| tokens/s/gpu | 285.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.426 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 49.025 ms |
| MFU(Σ sol_math / 每步实测) | 2.91% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 55.03 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **78.58** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36.888 | 75.2% | 8 |
| GEMM | 12.005 | 24.5% | 40 |
| Elementwise / Norm | 0.132 | 0.3% | 32 |
| **合计** | **49.025** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`l20` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**2**
- **全局 batch**(DP=1 × per-DP):**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.711 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.96 |
| **tokens/s/gpu(单卡吞吐)** | **41.9** |
| tokens/s(整集群 / 单 decode worker) | 41.9 |
| seq/s(请求速率) | 0.211 |
| seq/s/gpu | 0.2110 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 7.86 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **44.12** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=2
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **47.711 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.712 ms |
| TPOT(decode 平均每 token) | 47.711 ms |
| tokens/s/gpu | 41.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.556 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 47.712 ms |
| MFU(Σ sol_math / 每步实测) | 1.16% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.86 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **44.12** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 37.936 | 79.5% | 40 |
| Attention | 9.740 | 20.4% | 8 |
| Elementwise / Norm | 0.035 | 0.1% | 32 |
| **合计** | **47.712** | 100.0% | 80 |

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


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**10**
- **全局 batch**(DP=1 × per-DP):**10**

### 在 max_bs=10 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 25.576 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 39.10 |
| **tokens/s/gpu(单卡吞吐)** | **391.0** |
| tokens/s(整集群 / 单 decode worker) | 391.0 |
| seq/s(请求速率) | 1.965 |
| seq/s/gpu | 1.9650 |

### 在 max_bs=10 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 39.31 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **62.85** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=10 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=10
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **25.576 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 25.576 ms |
| TPOT(decode 平均每 token) | 25.576 ms |
| tokens/s/gpu | 391.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.069 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 25.576 ms |
| MFU(Σ sol_math / 每步实测) | 8.09% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 39.31 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **62.85** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17.533 | 68.6% | 8 |
| GEMM | 7.981 | 31.2% | 40 |
| Elementwise / Norm | 0.063 | 0.2% | 32 |
| **合计** | **25.576** | 100.0% | 80 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **36.698 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 36.700 ms |
| TPOT(decode 平均每 token) | 36.698 ms |
| tokens/s/gpu | 27.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.201 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.700 ms |
| MFU(Σ sol_math / 每步实测) | 0.55% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 3.93 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **40.19** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 32.509 | 88.6% | 35 |
| Attention | 4.176 | 11.4% | 7 |
| Elementwise / Norm | 0.015 | 0.0% | 28 |
| **合计** | **36.700** | 100.0% | 70 |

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

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**2**
- **全局 batch**(DP=1 × per-DP):**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 40.896 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.45 |
| **tokens/s/gpu(单卡吞吐)** | **48.9** |
| tokens/s(整集群 / 单 decode worker) | 48.9 |
| seq/s(请求速率) | 0.246 |
| seq/s/gpu | 0.2460 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 7.86 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **44.12** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=2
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **40.896 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.896 ms |
| TPOT(decode 平均每 token) | 40.896 ms |
| tokens/s/gpu | 48.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.402 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 40.896 ms |
| MFU(Σ sol_math / 每步实测) | 0.98% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.86 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **44.12** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 32.517 | 79.5% | 40 |
| Attention | 8.349 | 20.4% | 8 |
| Elementwise / Norm | 0.030 | 0.1% | 32 |
| **合计** | **40.896** | 100.0% | 80 |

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


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**18**
- **全局 batch**(DP=1 × per-DP):**18**

### 在 max_bs=18 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 28.001 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 35.71 |
| **tokens/s/gpu(单卡吞吐)** | **642.8** |
| tokens/s(整集群 / 单 decode worker) | 642.8 |
| seq/s(请求速率) | 3.230 |
| seq/s/gpu | 3.2300 |

### 在 max_bs=18 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 70.75 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.30** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=18 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=18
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **28.001 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 28.001 ms |
| TPOT(decode 平均每 token) | 28.001 ms |
| tokens/s/gpu | 642.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.388 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.001 ms |
| MFU(Σ sol_math / 每步实测) | 8.53% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 70.75 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.30** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 22.277 | 79.6% | 8 |
| GEMM | 5.644 | 20.2% | 40 |
| Elementwise / Norm | 0.080 | 0.3% | 32 |
| **合计** | **28.001** | 100.0% | 80 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**2**
- **全局 batch**(DP=1 × per-DP):**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 15.313 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 65.30 |
| **tokens/s/gpu(单卡吞吐)** | **130.6** |
| tokens/s(整集群 / 单 decode worker) | 130.6 |
| seq/s(请求速率) | 0.656 |
| seq/s/gpu | 0.6560 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 7.86 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **31.41** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=2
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **15.313 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.313 ms |
| TPOT(decode 平均每 token) | 15.313 ms |
| tokens/s/gpu | 130.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.242 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.313 ms |
| MFU(Σ sol_math / 每步实测) | 1.58% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 7.86 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **31.41** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 10.621 | 69.4% | 40 |
| Attention | 4.675 | 30.5% | 8 |
| Elementwise / Norm | 0.017 | 0.1% | 32 |
| **合计** | **15.313** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**11**
- **全局 batch**(DP=1 × per-DP):**11**

### 在 max_bs=11 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.817 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.48 |
| **tokens/s/gpu(单卡吞吐)** | **225.3** |
| tokens/s(整集群 / 单 decode worker) | 225.3 |
| seq/s(请求速率) | 1.132 |
| seq/s/gpu | 1.1320 |

### 在 max_bs=11 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 43.24 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **66.78** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=11 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=11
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **48.817 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.818 ms |
| TPOT(decode 平均每 token) | 48.817 ms |
| tokens/s/gpu | 225.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.036 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 48.818 ms |
| MFU(Σ sol_math / 每步实测) | 4.17% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 43.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **66.78** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.439 | 70.5% | 8 |
| GEMM | 14.255 | 29.2% | 40 |
| Elementwise / Norm | 0.123 | 0.3% | 32 |
| **合计** | **48.818** | 100.0% | 80 |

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

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h100_sxm | gb200 | gb300 | b300_sxm | b200_sxm | h200_sxm | rtx_pro_5000 | h20_96gb | h800_sxm | rtx5090 | rtx4090 | mi308x | ascend_950pr | ppu_m890l | l20 | rtx4090_48gb | ppu_m530 | ppu_m890p | mi355x | rtx_pro_6000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 80 GiB | 185 GiB | 278 GiB | 288 GiB | 180 GiB | 141 GiB | 72 GiB | 96 GiB | 80 GiB | 32 GiB | 24 GiB | 192 GiB | 128 GiB | 96 GiB | 48 GiB | 48 GiB | 64 GiB | 144 GiB | 288 GiB | 96 GiB | h100_sxm=0.57×, gb200=1.31×, gb300=1.97×, b300_sxm=2.04×, b200_sxm=1.28×, h200_sxm=1.00×, rtx_pro_5000=0.51×, h20_96gb=0.68×, h800_sxm=0.57×, rtx5090=0.23×, rtx4090=0.17×, mi308x=1.36×, ascend_950pr=0.91×, ppu_m890l=0.68×, l20=0.34×, rtx4090_48gb=0.34×, ppu_m530=0.45×, ppu_m890p=1.02×, mi355x=2.04×, rtx_pro_6000=0.68× |
| HBM 带宽 | 4.1 TB/s | 3.4 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 4.8 TB/s | 1.3 TB/s | 4.1 TB/s | 3.4 TB/s | 1.8 TB/s | 1.0 TB/s | 5.3 TB/s | 1.6 TB/s | 3.4 TB/s | 0.9 TB/s | 1.0 TB/s | 2.4 TB/s | 3.4 TB/s | 8.0 TB/s | 1.6 TB/s | h100_sxm=0.82×, gb200=1.95×, gb300=1.95×, b300_sxm=1.95×, b200_sxm=1.95×, h200_sxm=1.17×, rtx_pro_5000=0.33×, h20_96gb=1.00×, h800_sxm=0.82×, rtx5090=0.44×, rtx4090=0.25×, mi308x=1.29×, ascend_950pr=0.39×, ppu_m890l=0.83×, l20=0.21×, rtx4090_48gb=0.25×, ppu_m530=0.59×, ppu_m890p=0.83×, mi355x=1.95×, rtx_pro_6000=0.39× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 274 TFLOPS | 148 TFLOPS | 989 TFLOPS | 419 TFLOPS | 330 TFLOPS | 203 TFLOPS | 425 TFLOPS | 383 TFLOPS | 239 TFLOPS | 330 TFLOPS | 246 TFLOPS | 415 TFLOPS | 2517 TFLOPS | 468 TFLOPS | h100_sxm=6.68×, gb200=16.89×, gb300=16.89×, b300_sxm=15.20×, b200_sxm=15.20×, h200_sxm=6.68×, rtx_pro_5000=1.85×, h20_96gb=1.00×, h800_sxm=6.68×, rtx5090=2.83×, rtx4090=2.23×, mi308x=1.37×, ascend_950pr=2.87×, ppu_m890l=2.59×, l20=1.61×, rtx4090_48gb=2.23×, ppu_m530=1.66×, ppu_m890p=2.80×, mi355x=17.00×, rtx_pro_6000=3.16× |
| FP8 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 549 TFLOPS | 296 TFLOPS | 1979 TFLOPS | 838 TFLOPS | 661 TFLOPS | 406 TFLOPS | 800 TFLOPS | 766 TFLOPS | 478 TFLOPS | 661 TFLOPS | 491 TFLOPS | 830 TFLOPS | 5033 TFLOPS | 1000 TFLOPS | h100_sxm=6.68×, gb200=16.89×, gb300=16.89×, b300_sxm=15.20×, b200_sxm=15.20×, h200_sxm=6.68×, rtx_pro_5000=1.85×, h20_96gb=1.00×, h800_sxm=6.69×, rtx5090=2.83×, rtx4090=2.23×, mi308x=1.37×, ascend_950pr=2.70×, ppu_m890l=2.59×, l20=1.61×, rtx4090_48gb=2.23×, ppu_m530=1.66×, ppu_m890p=2.80×, mi355x=17.00×, rtx_pro_6000=3.38× |
| FP4 TFLOPS | — | — | 10000 TFLOPS | 15000 TFLOPS | 13125 TFLOPS | 9000 TFLOPS | — | 1098 TFLOPS | — | — | 1678 TFLOPS | — | — | 1600 TFLOPS | 1532 TFLOPS | — | — | 982 TFLOPS | 1660 TFLOPS | 10066 TFLOPS | 2000 TFLOPS | h100_sxm=—, gb200=—, gb300=—, b300_sxm=—, b200_sxm=—, h200_sxm=—, rtx_pro_5000=—, h20_96gb=—, h800_sxm=—, rtx5090=—, rtx4090=—, mi308x=—, ascend_950pr=—, ppu_m890l=—, l20=—, rtx4090_48gb=—, ppu_m530=—, ppu_m890p=—, mi355x=—, rtx_pro_6000=— |
| TDP | 400 W | 700 W | 1200 W | 1400 W | 1400 W | 1000 W | 700 W | 250 W | 500 W | 700 W | 575 W | 450 W | 650 W | 600 W | 850 W | 275 W | 450 W | 450 W | 1000 W | 750 W | 600 W | h100_sxm=1.75×, gb200=3.00×, gb300=3.50×, b300_sxm=3.50×, b200_sxm=2.50×, h200_sxm=1.75×, rtx_pro_5000=0.62×, h20_96gb=1.25×, h800_sxm=1.75×, rtx5090=1.44×, rtx4090=1.12×, mi308x=1.62×, ascend_950pr=1.50×, ppu_m890l=2.12×, l20=0.69×, rtx4090_48gb=1.12×, ppu_m530=1.12×, ppu_m890p=2.50×, mi355x=1.88×, rtx_pro_6000=1.50× |
| SM 架构版本 | 90 | 90 | 100 | 103 | 103 | 100 | 90 | 100 | 90 | 90 | 100 | 89 | 0 | 0 | 0 | 89 | 89 | 0 | 0 | 0 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 64 | 8 | 8 | 64 | 64 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 48 GB/s | 450 GB/s | 200 GB/s | 48 GB/s | 28 GB/s | 448 GB/s | 150 GB/s | 800 GB/s | 25 GB/s | 28 GB/s | 400 GB/s | 800 GB/s | 538 GB/s | 48 GB/s | h100_sxm=1.00×, gb200=2.00×, gb300=2.00×, b300_sxm=2.00×, b200_sxm=2.00×, h200_sxm=1.00×, rtx_pro_5000=0.11×, h20_96gb=1.00×, h800_sxm=0.44×, rtx5090=0.11×, rtx4090=0.06×, mi308x=1.00×, ascend_950pr=0.33×, ppu_m890l=1.78×, l20=0.06×, rtx4090_48gb=0.06×, ppu_m530=0.89×, ppu_m890p=1.78×, mi355x=1.19×, rtx_pro_6000=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 900 GB/s | 900 GB/s | 100 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | h100_sxm=1.00×, gb200=18.00×, gb300=18.00×, b300_sxm=2.00×, b200_sxm=2.00×, h200_sxm=1.00×, rtx_pro_5000=1.00×, h20_96gb=1.00×, h800_sxm=1.00×, rtx5090=1.00×, rtx4090=1.00×, mi308x=1.00×, ascend_950pr=1.00×, ppu_m890l=16.00×, l20=1.00×, rtx4090_48gb=1.00×, ppu_m530=8.00×, ppu_m890p=16.00×, mi355x=1.00×, rtx_pro_6000=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | nvswitch | nvswitch | pcie | pcie | fullmesh | fullmesh | icn_switch | pcie | pcie | icn_switch | icn_switch | fullmesh | pcie | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 32 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | h100_sxm=1.00×, gb200=1.00×, gb300=1.00×, b300_sxm=2.00×, b200_sxm=2.00×, h200_sxm=1.00×, rtx_pro_5000=1.00×, h20_96gb=1.00×, h800_sxm=1.00×, rtx5090=1.00×, rtx4090=0.50×, mi308x=1.00×, ascend_950pr=1.00×, ppu_m890l=2.00×, l20=0.50×, rtx4090_48gb=0.50×, ppu_m530=2.00×, ppu_m890p=2.00×, mi355x=1.00×, rtx_pro_6000=1.00× |

## 端到端对比

| 指标 | h20 | h100_sxm | gb200 | gb300 | b300_sxm | b200_sxm | h200_sxm | rtx_pro_5000 | h20_96gb | h800_sxm | rtx5090 | rtx4090 | mi308x | ascend_950pr | ppu_m890l | l20 | rtx4090_48gb | ppu_m530 | ppu_m890p | mi355x | rtx_pro_6000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **13** | **5** | **20** | **32** | **33** | **19** | **13** | **5** | **7** | **5** | **1** | **1** | **19** | **7** | **9** | **1** | **1** | **5** | **15** | **33** | **7** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 13 | 5 | 20 | 32 | 33 | 19 | 13 | 5 | 7 | 5 | 1 | 1 | 19 | 7 | 9 | 1 | 1 | 5 | 15 | 33 | 7 | — |
| 单 decode step 延时(= TPOT) | 34.704 ms | 22.354 ms | 23.443 ms | 36.075 ms | 37.128 ms | 22.390 ms | 29.643 ms | 45.549 ms | 22.375 ms | 22.354 ms | 15.295 ms | 40.859 ms | 36.384 ms | 48.788 ms | 27.913 ms | 47.669 ms | 40.859 ms | 25.507 ms | 42.775 ms | 37.128 ms | 48.880 ms | h100_sxm=0.64×, gb200=0.68×, gb300=1.04×, b300_sxm=1.07×, b200_sxm=0.65×, h200_sxm=0.85×, rtx_pro_5000=1.31×, h20_96gb=0.64×, h800_sxm=0.64×, rtx5090=0.44×, rtx4090=1.18×, mi308x=1.05×, ascend_950pr=1.41×, ppu_m890l=0.80×, l20=1.37×, rtx4090_48gb=1.18×, ppu_m530=0.73×, ppu_m890p=1.23×, mi355x=1.07×, rtx_pro_6000=1.41×  (越低越好) |
| tokens/s/gpu | 374.599 | 223.673 | 853.140 | 887.032 | 888.816 | 848.589 | 438.555 | 109.773 | 312.855 | 223.673 | 65.382 | 24.474 | 522.208 | 143.478 | 322.431 | 20.978 | 24.474 | 196.023 | 350.674 | 888.816 | 143.209 | h100_sxm=0.60×, gb200=2.28×, gb300=2.37×, b300_sxm=2.37×, b200_sxm=2.27×, h200_sxm=1.17×, rtx_pro_5000=0.29×, h20_96gb=0.84×, h800_sxm=0.60×, rtx5090=0.17×, rtx4090=0.07×, mi308x=1.39×, ascend_950pr=0.38×, ppu_m890l=0.86×, l20=0.06×, rtx4090_48gb=0.07×, ppu_m530=0.52×, ppu_m890p=0.94×, mi355x=2.37×, rtx_pro_6000=0.38×  (越高越好) |
| Σ sol_math(SDK 口径) | 8.780 ms | 0.505 ms | 0.675 ms | 1.013 ms | 1.165 ms | 0.712 ms | 1.314 ms | 1.537 ms | 4.728 ms | 0.505 ms | 0.201 ms | 0.302 ms | 9.356 ms | 1.475 ms | 1.982 ms | 0.418 ms | 0.302 ms | 1.718 ms | 3.049 ms | 1.106 ms | 1.183 ms | h100_sxm=0.06×, gb200=0.08×, gb300=0.12×, b300_sxm=0.13×, b200_sxm=0.08×, h200_sxm=0.15×, rtx_pro_5000=0.18×, h20_96gb=0.54×, h800_sxm=0.06×, rtx5090=0.02×, rtx4090=0.03×, mi308x=1.07×, ascend_950pr=0.17×, ppu_m890l=0.23×, l20=0.05×, rtx4090_48gb=0.03×, ppu_m530=0.20×, ppu_m890p=0.35×, mi355x=0.13×, rtx_pro_6000=0.13×  (越低越好) |
| Σ sol_mem(SDK 口径) | 34.704 ms | 22.354 ms | 23.443 ms | 36.076 ms | 37.128 ms | 22.390 ms | 29.643 ms | 45.549 ms | 22.375 ms | 22.354 ms | 15.295 ms | 40.861 ms | 36.384 ms | 48.788 ms | 27.913 ms | 47.669 ms | 40.860 ms | 25.507 ms | 42.775 ms | 37.128 ms | 48.880 ms | h100_sxm=0.64×, gb200=0.68×, gb300=1.04×, b300_sxm=1.07×, b200_sxm=0.65×, h200_sxm=0.85×, rtx_pro_5000=1.31×, h20_96gb=0.64×, h800_sxm=0.64×, rtx5090=0.44×, rtx4090=1.18×, mi308x=1.05×, ascend_950pr=1.41×, ppu_m890l=0.80×, l20=1.37×, rtx4090_48gb=1.18×, ppu_m530=0.73×, ppu_m890p=1.23×, mi355x=1.07×, rtx_pro_6000=1.41×  (越低越好) |
| MFU | 25.30 % | 2.26 % | 2.88 % | 2.81 % | 3.14 % | 3.18 % | 4.43 % | 3.37 % | 21.13 % | 2.26 % | 1.32 % | 0.74 % | 25.71 % | 3.02 % | 7.10 % | 0.88 % | 0.74 % | 6.74 % | 7.13 % | 2.98 % | 2.42 % | h100_sxm=0.09×, gb200=0.11×, gb300=0.11×, b300_sxm=0.12×, b200_sxm=0.13×, h200_sxm=0.18×, rtx_pro_5000=0.13×, h20_96gb=0.84×, h800_sxm=0.09×, rtx5090=0.05×, rtx4090=0.03×, mi308x=1.02×, ascend_950pr=0.12×, ppu_m890l=0.28×, l20=0.03×, rtx4090_48gb=0.03×, ppu_m530=0.27×, ppu_m890p=0.28×, mi355x=0.12×, rtx_pro_6000=0.10×  (越高越好) |
| MBU | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | h100_sxm=1.00×, gb200=1.00×, gb300=1.00×, b300_sxm=1.00×, b200_sxm=1.00×, h200_sxm=1.00×, rtx_pro_5000=1.00×, h20_96gb=1.00×, h800_sxm=1.00×, rtx5090=1.00×, rtx4090=1.00×, mi308x=1.00×, ascend_950pr=1.00×, ppu_m890l=1.00×, l20=1.00×, rtx4090_48gb=1.00×, ppu_m530=1.00×, ppu_m890p=1.00×, mi355x=1.00×, rtx_pro_6000=1.00×  (越高越好) |
| 显存合计 / 容量 | 138.1 / 141 GiB (✅) | 75.4 / 80 GiB (✅) | 180.3 / 185 GiB (✅) | 274.3 / 278 GiB (✅) | 282.2 / 288 GiB (✅) | 172.4 / 180 GiB (✅) | 138.1 / 141 GiB (✅) | 62.7 / 72 GiB (✅) | 91.1 / 96 GiB (✅) | 75.4 / 80 GiB (✅) | 31.4 / 32 GiB (✅) | 44.1 / 24 GiB (❌ OOM) | 185.2 / 192 GiB (✅) | 78.4 / 128 GiB (✅) | 94.1 / 96 GiB (✅) | 44.1 / 48 GiB (✅) | 44.1 / 48 GiB (✅) | 62.7 / 64 GiB (✅) | 141.1 / 144 GiB (✅) | 282.2 / 288 GiB (✅) | 78.4 / 96 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h100_sxm | gb200 | gb300 | b300_sxm | b200_sxm | h200_sxm | rtx_pro_5000 | h20_96gb | h800_sxm | rtx5090 | rtx4090 | mi308x | ascend_950pr | ppu_m890l | l20 | rtx4090_48gb | ppu_m530 | ppu_m890p | mi355x | rtx_pro_6000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=13  TPOT=34.70ms  tok/s/gpu=374.6 | max_bs=5  TPOT=22.35ms  tok/s/gpu=223.7 | max_bs=20  TPOT=23.44ms  tok/s/gpu=853.1 | max_bs=32  TPOT=36.08ms  tok/s/gpu=887.0 | max_bs=33  TPOT=37.13ms  tok/s/gpu=888.8 | max_bs=19  TPOT=22.39ms  tok/s/gpu=848.6 | max_bs=13  TPOT=29.64ms  tok/s/gpu=438.6 | max_bs=5  TPOT=45.55ms  tok/s/gpu=109.8 | max_bs=7  TPOT=22.38ms  tok/s/gpu=312.9 | max_bs=5  TPOT=22.35ms  tok/s/gpu=223.7 | max_bs=1  TPOT=15.29ms  tok/s/gpu=65.4 | — | max_bs=19  TPOT=36.38ms  tok/s/gpu=522.2 | max_bs=7  TPOT=48.79ms  tok/s/gpu=143.5 | max_bs=9  TPOT=27.91ms  tok/s/gpu=322.4 | max_bs=1  TPOT=47.67ms  tok/s/gpu=21.0 | max_bs=1  TPOT=40.86ms  tok/s/gpu=24.5 | max_bs=5  TPOT=25.51ms  tok/s/gpu=196.0 | max_bs=15  TPOT=42.77ms  tok/s/gpu=350.7 | max_bs=33  TPOT=37.13ms  tok/s/gpu=888.8 | max_bs=7  TPOT=48.88ms  tok/s/gpu=143.2 |

## 大类耗时对比

| 算子大类 | h20 | h100_sxm | gb200 | gb300 | b300_sxm | b200_sxm | h200_sxm | rtx_pro_5000 | h20_96gb | h800_sxm | rtx5090 | rtx4090 | mi308x | ascend_950pr | ppu_m890l | l20 | rtx4090_48gb | ppu_m530 | ppu_m890p | mi355x | rtx_pro_6000 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GEMM | 8.015 ms | 9.791 ms | 2.400 ms | 2.407 ms | 2.407 ms | 2.399 ms | 6.846 ms | 14.235 ms | 8.004 ms | 9.791 ms | 10.619 ms | 32.509 ms | 6.209 ms | 11.963 ms | 5.632 ms | 37.927 ms | 32.509 ms | 7.971 ms | 5.640 ms | 2.407 ms | 11.985 ms | +1.776 ms | 1.22× |
| Attention | 26.641 ms | 12.541 ms | 21.005 ms | 33.609 ms | 34.659 ms | 19.955 ms | 22.756 ms | 31.258 ms | 14.345 ms | 12.541 ms | 4.668 ms | 8.337 ms | 30.121 ms | 36.760 ms | 22.241 ms | 9.725 ms | 8.335 ms | 17.505 ms | 37.068 ms | 34.659 ms | 36.829 ms | -14.100 ms | 0.47× |
| Elementwise / Norm | 0.048 ms | 0.023 ms | 0.038 ms | 0.060 ms | 0.062 ms | 0.036 ms | 0.041 ms | 0.056 ms | 0.026 ms | 0.023 ms | 0.008 ms | 0.015 ms | 0.054 ms | 0.066 ms | 0.040 ms | 0.017 ms | 0.015 ms | 0.031 ms | 0.067 ms | 0.062 ms | 0.066 ms | -0.025 ms | 0.47× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h100_sxm` 单卡吞吐(tokens/s/gpu)= **223.7**,`h20` = **374.6**,后者高 **1.67×**。问:为什么 `h100_sxm` 吞吐更低?

### 第一步:`h100_sxm` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h100_sxm` 的 TPOT?

| 算子大类 | `h100_sxm` ms(占比) | `h20` ms(占比) |
|---|---|---|
| Attention | 12.541  (56.1%) | 26.641  (76.8%) |
| GEMM | 9.791  (43.8%) | 8.015  (23.1%) |

### 第三步:根因 —— 哪个硬件轴让 `h100_sxm` 受限?

- **Attention**(`h100_sxm` 耗 **12.54 ms**,占 56%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h100_sxm` 此轴 = 4.100e+12,`h20` = 3.350e+12(差 **0.82×**)。  若 `h100_sxm` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 15.35 ms(省 -2.81 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`h100_sxm` 耗 **9.79 ms**,占 44%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h100_sxm` 此轴 = 4.100e+12,`h20` = 3.350e+12(差 **0.82×**)。  若 `h100_sxm` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 11.98 ms(省 -2.19 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**13**
- **全局 batch**(DP=1 × per-DP):**13**

### 在 max_bs=13 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 34.704 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 28.82 |
| **tokens/s/gpu(单卡吞吐)** | **374.6** |
| tokens/s(整集群 / 单 decode worker) | 374.6 |
| seq/s(请求速率) | 1.882 |
| seq/s/gpu | 1.8820 |

### 在 max_bs=13 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 101.88 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **138.14** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=13 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=13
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **34.704 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 34.704 ms |
| TPOT(decode 平均每 token) | 34.704 ms |
| tokens/s/gpu | 374.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8.780 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 34.704 ms |
| MFU(Σ sol_math / 每步实测) | 25.30% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 101.88 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **138.14** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 26.641 | 76.8% | 8 |
| GEMM | 8.015 | 23.1% | 40 |
| Elementwise / Norm | 0.048 | 0.1% | 32 |
| **合计** | **34.704** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**5**
- **全局 batch**(DP=1 × per-DP):**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 22.354 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 44.73 |
| **tokens/s/gpu(单卡吞吐)** | **223.7** |
| tokens/s(整集群 / 单 decode worker) | 223.7 |
| seq/s(请求速率) | 1.124 |
| seq/s/gpu | 1.1240 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 39.18 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **75.45** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=5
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **22.354 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 22.354 ms |
| TPOT(decode 平均每 token) | 22.354 ms |
| tokens/s/gpu | 223.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.505 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.354 ms |
| MFU(Σ sol_math / 每步实测) | 2.26% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 39.18 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.45** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 12.541 | 56.1% | 8 |
| GEMM | 9.791 | 43.8% | 40 |
| Elementwise / Norm | 0.023 | 0.1% | 32 |
| **合计** | **22.354** | 100.0% | 80 |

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


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**20**
- **全局 batch**(DP=1 × per-DP):**20**

### 在 max_bs=20 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 23.443 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 42.66 |
| **tokens/s/gpu(单卡吞吐)** | **853.1** |
| tokens/s(整集群 / 单 decode worker) | 853.1 |
| seq/s(请求速率) | 4.287 |
| seq/s/gpu | 4.2870 |

### 在 max_bs=20 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 156.74 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **180.28** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=20 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=20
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **23.443 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.443 ms |
| TPOT(decode 平均每 token) | 23.443 ms |
| tokens/s/gpu | 853.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.675 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.443 ms |
| MFU(Σ sol_math / 每步实测) | 2.88% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 156.74 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.28** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 21.005 | 89.6% | 8 |
| GEMM | 2.400 | 10.2% | 40 |
| Elementwise / Norm | 0.038 | 0.2% | 32 |
| **合计** | **23.443** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**32**
- **全局 batch**(DP=1 × per-DP):**32**

### 在 max_bs=32 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 36.075 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 27.72 |
| **tokens/s/gpu(单卡吞吐)** | **887.0** |
| tokens/s(整集群 / 单 decode worker) | 887.0 |
| seq/s(请求速率) | 4.457 |
| seq/s/gpu | 4.4570 |

### 在 max_bs=32 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 250.78 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **274.33** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=32 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=32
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **36.075 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 36.076 ms |
| TPOT(decode 平均每 token) | 36.075 ms |
| tokens/s/gpu | 887.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.013 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.076 ms |
| MFU(Σ sol_math / 每步实测) | 2.81% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 250.78 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **274.33** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 33.609 | 93.2% | 8 |
| GEMM | 2.407 | 6.7% | 40 |
| Elementwise / Norm | 0.060 | 0.2% | 32 |
| **合计** | **36.076** | 100.0% | 80 |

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


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**33**
- **全局 batch**(DP=1 × per-DP):**33**

### 在 max_bs=33 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 37.128 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 26.93 |
| **tokens/s/gpu(单卡吞吐)** | **888.8** |
| tokens/s(整集群 / 单 decode worker) | 888.8 |
| seq/s(请求速率) | 4.466 |
| seq/s/gpu | 4.4660 |

### 在 max_bs=33 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 258.62 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **282.16** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=33 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=33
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **37.128 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 37.128 ms |
| TPOT(decode 平均每 token) | 37.128 ms |
| tokens/s/gpu | 888.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.165 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.128 ms |
| MFU(Σ sol_math / 每步实测) | 3.14% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 258.62 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **282.16** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.659 | 93.3% | 8 |
| GEMM | 2.407 | 6.5% | 40 |
| Elementwise / Norm | 0.062 | 0.2% | 32 |
| **合计** | **37.128** | 100.0% | 80 |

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


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**19**
- **全局 batch**(DP=1 × per-DP):**19**

### 在 max_bs=19 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 22.390 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 44.66 |
| **tokens/s/gpu(单卡吞吐)** | **848.6** |
| tokens/s(整集群 / 单 decode worker) | 848.6 |
| seq/s(请求速率) | 4.264 |
| seq/s/gpu | 4.2640 |

### 在 max_bs=19 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 148.90 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **172.45** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=19 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=19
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **22.390 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 22.390 ms |
| TPOT(decode 平均每 token) | 22.390 ms |
| tokens/s/gpu | 848.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.712 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.390 ms |
| MFU(Σ sol_math / 每步实测) | 3.18% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 148.90 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **172.45** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19.955 | 89.1% | 8 |
| GEMM | 2.399 | 10.7% | 40 |
| Elementwise / Norm | 0.036 | 0.2% | 32 |
| **合计** | **22.390** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**13**
- **全局 batch**(DP=1 × per-DP):**13**

### 在 max_bs=13 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 29.643 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 33.73 |
| **tokens/s/gpu(单卡吞吐)** | **438.6** |
| tokens/s(整集群 / 单 decode worker) | 438.6 |
| seq/s(请求速率) | 2.204 |
| seq/s/gpu | 2.2040 |

### 在 max_bs=13 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 101.88 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **138.14** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=13 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=13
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **29.643 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 29.643 ms |
| TPOT(decode 平均每 token) | 29.643 ms |
| tokens/s/gpu | 438.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.314 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.643 ms |
| MFU(Σ sol_math / 每步实测) | 4.43% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 101.88 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **138.14** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 22.756 | 76.8% | 8 |
| GEMM | 6.846 | 23.1% | 40 |
| Elementwise / Norm | 0.041 | 0.1% | 32 |
| **合计** | **29.643** | 100.0% | 80 |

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


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**5**
- **全局 batch**(DP=1 × per-DP):**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 45.549 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.95 |
| **tokens/s/gpu(单卡吞吐)** | **109.8** |
| tokens/s(整集群 / 单 decode worker) | 109.8 |
| seq/s(请求速率) | 0.552 |
| seq/s/gpu | 0.5520 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 39.18 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **62.73** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=5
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **45.549 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 45.549 ms |
| TPOT(decode 平均每 token) | 45.549 ms |
| tokens/s/gpu | 109.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.537 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 45.549 ms |
| MFU(Σ sol_math / 每步实测) | 3.37% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 39.18 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **62.73** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 31.258 | 68.6% | 8 |
| GEMM | 14.235 | 31.3% | 40 |
| Elementwise / Norm | 0.056 | 0.1% | 32 |
| **合计** | **45.549** | 100.0% | 80 |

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


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**7**
- **全局 batch**(DP=1 × per-DP):**7**

### 在 max_bs=7 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 22.375 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 44.69 |
| **tokens/s/gpu(单卡吞吐)** | **312.9** |
| tokens/s(整集群 / 单 decode worker) | 312.9 |
| seq/s(请求速率) | 1.572 |
| seq/s/gpu | 1.5720 |

### 在 max_bs=7 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 54.86 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **91.12** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=7 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=7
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **22.375 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 22.375 ms |
| TPOT(decode 平均每 token) | 22.375 ms |
| tokens/s/gpu | 312.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.728 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.375 ms |
| MFU(Σ sol_math / 每步实测) | 21.13% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 54.86 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **91.12** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 14.345 | 64.1% | 8 |
| GEMM | 8.004 | 35.8% | 40 |
| Elementwise / Norm | 0.026 | 0.1% | 32 |
| **合计** | **22.375** | 100.0% | 80 |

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


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**5**
- **全局 batch**(DP=1 × per-DP):**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 22.354 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 44.73 |
| **tokens/s/gpu(单卡吞吐)** | **223.7** |
| tokens/s(整集群 / 单 decode worker) | 223.7 |
| seq/s(请求速率) | 1.124 |
| seq/s/gpu | 1.1240 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 39.18 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **75.45** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=5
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **22.354 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 22.354 ms |
| TPOT(decode 平均每 token) | 22.354 ms |
| tokens/s/gpu | 223.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.505 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.354 ms |
| MFU(Σ sol_math / 每步实测) | 2.26% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 39.18 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.45** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 12.541 | 56.1% | 8 |
| GEMM | 9.791 | 43.8% | 40 |
| Elementwise / Norm | 0.023 | 0.1% | 32 |
| **合计** | **22.354** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 15.295 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 65.38 |
| **tokens/s/gpu(单卡吞吐)** | **65.4** |
| tokens/s(整集群 / 单 decode worker) | 65.4 |
| seq/s(请求速率) | 0.329 |
| seq/s/gpu | 0.3290 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 7.84 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **31.38** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **15.295 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.295 ms |
| TPOT(decode 平均每 token) | 15.295 ms |
| tokens/s/gpu | 65.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.201 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.295 ms |
| MFU(Σ sol_math / 每步实测) | 1.32% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 7.84 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **31.38** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 10.619 | 69.4% | 40 |
| Attention | 4.668 | 30.5% | 8 |
| Elementwise / Norm | 0.008 | 0.1% | 32 |
| **合计** | **15.295** | 100.0% | 80 |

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


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **40.859 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.861 ms |
| TPOT(decode 平均每 token) | 40.859 ms |
| tokens/s/gpu | 24.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.302 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 40.861 ms |
| MFU(Σ sol_math / 每步实测) | 0.74% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.84 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **44.10** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 32.509 | 79.6% | 35 |
| Attention | 8.337 | 20.4% | 7 |
| Elementwise / Norm | 0.015 | 0.0% | 28 |
| **合计** | **40.861** | 100.0% | 70 |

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


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**19**
- **全局 batch**(DP=1 × per-DP):**19**

### 在 max_bs=19 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 36.384 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 27.48 |
| **tokens/s/gpu(单卡吞吐)** | **522.2** |
| tokens/s(整集群 / 单 decode worker) | 522.2 |
| seq/s(请求速率) | 2.624 |
| seq/s/gpu | 2.6240 |

### 在 max_bs=19 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 148.90 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **185.16** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=19 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=19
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **36.384 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 36.384 ms |
| TPOT(decode 平均每 token) | 36.384 ms |
| tokens/s/gpu | 522.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9.356 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.384 ms |
| MFU(Σ sol_math / 每步实测) | 25.71% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 148.90 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **185.16** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 30.121 | 82.8% | 8 |
| GEMM | 6.209 | 17.1% | 40 |
| Elementwise / Norm | 0.054 | 0.1% | 32 |
| **合计** | **36.384** | 100.0% | 80 |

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


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**7**
- **全局 batch**(DP=1 × per-DP):**7**

### 在 max_bs=7 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.788 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.50 |
| **tokens/s/gpu(单卡吞吐)** | **143.5** |
| tokens/s(整集群 / 单 decode worker) | 143.5 |
| seq/s(请求速率) | 0.721 |
| seq/s/gpu | 0.7210 |

### 在 max_bs=7 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 54.86 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **78.41** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=7 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=7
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **48.788 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.788 ms |
| TPOT(decode 平均每 token) | 48.788 ms |
| tokens/s/gpu | 143.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.475 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 48.788 ms |
| MFU(Σ sol_math / 每步实测) | 3.02% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 54.86 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **78.41** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36.760 | 75.3% | 8 |
| GEMM | 11.963 | 24.5% | 40 |
| Elementwise / Norm | 0.066 | 0.1% | 32 |
| **合计** | **48.788** | 100.0% | 80 |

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


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**9**
- **全局 batch**(DP=1 × per-DP):**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 27.913 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 35.83 |
| **tokens/s/gpu(单卡吞吐)** | **322.4** |
| tokens/s(整集群 / 单 decode worker) | 322.4 |
| seq/s(请求速率) | 1.620 |
| seq/s/gpu | 1.6200 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 70.53 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.08** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=9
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **27.913 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 27.913 ms |
| TPOT(decode 平均每 token) | 27.913 ms |
| tokens/s/gpu | 322.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.982 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 27.913 ms |
| MFU(Σ sol_math / 每步实测) | 7.10% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 70.53 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.08** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 22.241 | 79.7% | 8 |
| GEMM | 5.632 | 20.2% | 40 |
| Elementwise / Norm | 0.040 | 0.1% | 32 |
| **合计** | **27.913** | 100.0% | 80 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.669 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.98 |
| **tokens/s/gpu(单卡吞吐)** | **21.0** |
| tokens/s(整集群 / 单 decode worker) | 21.0 |
| seq/s(请求速率) | 0.105 |
| seq/s/gpu | 0.1050 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 7.84 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **44.10** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **47.669 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.669 ms |
| TPOT(decode 平均每 token) | 47.669 ms |
| tokens/s/gpu | 21.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.418 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 47.669 ms |
| MFU(Σ sol_math / 每步实测) | 0.88% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.84 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **44.10** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 37.927 | 79.6% | 40 |
| Attention | 9.725 | 20.4% | 8 |
| Elementwise / Norm | 0.017 | 0.0% | 32 |
| **合计** | **47.669** | 100.0% | 80 |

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


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 40.859 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.47 |
| **tokens/s/gpu(单卡吞吐)** | **24.5** |
| tokens/s(整集群 / 单 decode worker) | 24.5 |
| seq/s(请求速率) | 0.123 |
| seq/s/gpu | 0.1230 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 7.84 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **44.10** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **40.859 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.860 ms |
| TPOT(decode 平均每 token) | 40.859 ms |
| tokens/s/gpu | 24.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.302 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 40.860 ms |
| MFU(Σ sol_math / 每步实测) | 0.74% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.84 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **44.10** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 32.509 | 79.6% | 40 |
| Attention | 8.335 | 20.4% | 8 |
| Elementwise / Norm | 0.015 | 0.0% | 32 |
| **合计** | **40.860** | 100.0% | 80 |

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


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**5**
- **全局 batch**(DP=1 × per-DP):**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 25.507 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 39.20 |
| **tokens/s/gpu(单卡吞吐)** | **196.0** |
| tokens/s(整集群 / 单 decode worker) | 196.0 |
| seq/s(请求速率) | 0.985 |
| seq/s/gpu | 0.9850 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 39.18 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **62.73** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=5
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **25.507 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 25.507 ms |
| TPOT(decode 平均每 token) | 25.507 ms |
| tokens/s/gpu | 196.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.718 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 25.507 ms |
| MFU(Σ sol_math / 每步实测) | 6.74% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 39.18 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **62.73** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17.505 | 68.6% | 8 |
| GEMM | 7.971 | 31.3% | 40 |
| Elementwise / Norm | 0.031 | 0.1% | 32 |
| **合计** | **25.507** | 100.0% | 80 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**15**
- **全局 batch**(DP=1 × per-DP):**15**

### 在 max_bs=15 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 42.775 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.38 |
| **tokens/s/gpu(单卡吞吐)** | **350.7** |
| tokens/s(整集群 / 单 decode worker) | 350.7 |
| seq/s(请求速率) | 1.762 |
| seq/s/gpu | 1.7620 |

### 在 max_bs=15 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 117.55 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **141.10** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=15 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=15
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **42.775 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 42.775 ms |
| TPOT(decode 平均每 token) | 42.775 ms |
| tokens/s/gpu | 350.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.049 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 42.775 ms |
| MFU(Σ sol_math / 每步实测) | 7.13% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 117.55 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **141.10** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 37.068 | 86.7% | 8 |
| GEMM | 5.640 | 13.2% | 40 |
| Elementwise / Norm | 0.067 | 0.2% | 32 |
| **合计** | **42.775** | 100.0% | 80 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**33**
- **全局 batch**(DP=1 × per-DP):**33**

### 在 max_bs=33 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 37.128 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 26.93 |
| **tokens/s/gpu(单卡吞吐)** | **888.8** |
| tokens/s(整集群 / 单 decode worker) | 888.8 |
| seq/s(请求速率) | 4.466 |
| seq/s/gpu | 4.4660 |

### 在 max_bs=33 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 258.62 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **282.16** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=33 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=33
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **37.128 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 37.128 ms |
| TPOT(decode 平均每 token) | 37.128 ms |
| tokens/s/gpu | 888.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.106 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.128 ms |
| MFU(Σ sol_math / 每步实测) | 2.98% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 258.62 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **282.16** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.659 | 93.3% | 8 |
| GEMM | 2.407 | 6.5% | 40 |
| Elementwise / Norm | 0.062 | 0.2% | 32 |
| **合计** | **37.128** | 100.0% | 80 |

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


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**7**
- **全局 batch**(DP=1 × per-DP):**7**

### 在 max_bs=7 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.880 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.46 |
| **tokens/s/gpu(单卡吞吐)** | **143.2** |
| tokens/s(整集群 / 单 decode worker) | 143.2 |
| seq/s(请求速率) | 0.720 |
| seq/s/gpu | 0.7200 |

### 在 max_bs=7 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 54.86 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **78.41** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=7 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=7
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **48.880 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.880 ms |
| TPOT(decode 平均每 token) | 48.880 ms |
| tokens/s/gpu | 143.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.183 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 48.880 ms |
| MFU(Σ sol_math / 每步实测) | 2.42% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 54.86 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **78.41** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36.829 | 75.3% | 8 |
| GEMM | 11.985 | 24.5% | 40 |
| Elementwise / Norm | 0.066 | 0.1% | 32 |
| **合计** | **48.880** | 100.0% | 80 |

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

# 系统对比总览

## 硬件规格对比

| 指标 | b200_sxm | h20 | ascend_950pr | gb300 | h100_sxm | rtx_pro_6000 | b300_sxm | h200_sxm | l20 | h20_96gb | rtx5090 | mi308x | gb200 | mi355x | h800_sxm | rtx_pro_5000 | ppu_m530 | rtx4090_48gb | rtx4090 | ppu_m890l | ppu_m890p | 对比(vs b200_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 180 GiB | 141 GiB | 128 GiB | 278 GiB | 80 GiB | 96 GiB | 288 GiB | 141 GiB | 48 GiB | 96 GiB | 32 GiB | 192 GiB | 185 GiB | 288 GiB | 80 GiB | 72 GiB | 64 GiB | 48 GiB | 24 GiB | 96 GiB | 144 GiB | h20=0.78×, ascend_950pr=0.71×, gb300=1.54×, h100_sxm=0.44×, rtx_pro_6000=0.53×, b300_sxm=1.60×, h200_sxm=0.78×, l20=0.27×, h20_96gb=0.53×, rtx5090=0.18×, mi308x=1.07×, gb200=1.03×, mi355x=1.60×, h800_sxm=0.44×, rtx_pro_5000=0.40×, ppu_m530=0.36×, rtx4090_48gb=0.27×, rtx4090=0.13×, ppu_m890l=0.53×, ppu_m890p=0.80× |
| HBM 带宽 | 8.0 TB/s | 4.1 TB/s | 1.6 TB/s | 8.0 TB/s | 3.4 TB/s | 1.6 TB/s | 8.0 TB/s | 4.8 TB/s | 0.9 TB/s | 4.1 TB/s | 1.8 TB/s | 5.3 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 1.3 TB/s | 2.4 TB/s | 1.0 TB/s | 1.0 TB/s | 3.4 TB/s | 3.4 TB/s | h20=0.51×, ascend_950pr=0.20×, gb300=1.00×, h100_sxm=0.42×, rtx_pro_6000=0.20×, b300_sxm=1.00×, h200_sxm=0.60×, l20=0.11×, h20_96gb=0.51×, rtx5090=0.23×, mi308x=0.66×, gb200=1.00×, mi355x=1.00×, h800_sxm=0.42×, rtx_pro_5000=0.17×, ppu_m530=0.30×, rtx4090_48gb=0.13×, rtx4090=0.13×, ppu_m890l=0.42×, ppu_m890p=0.42× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 425 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 468 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 239 TFLOPS | 148 TFLOPS | 419 TFLOPS | 203 TFLOPS | 2500 TFLOPS | 2517 TFLOPS | 989 TFLOPS | 274 TFLOPS | 246 TFLOPS | 330 TFLOPS | 330 TFLOPS | 383 TFLOPS | 415 TFLOPS | h20=0.07×, ascend_950pr=0.19×, gb300=1.11×, h100_sxm=0.44×, rtx_pro_6000=0.21×, b300_sxm=1.00×, h200_sxm=0.44×, l20=0.11×, h20_96gb=0.07×, rtx5090=0.19×, mi308x=0.09×, gb200=1.11×, mi355x=1.12×, h800_sxm=0.44×, rtx_pro_5000=0.12×, ppu_m530=0.11×, rtx4090_48gb=0.15×, rtx4090=0.15×, ppu_m890l=0.17×, ppu_m890p=0.18× |
| FP8 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 800 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 1000 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 478 TFLOPS | 296 TFLOPS | 838 TFLOPS | 406 TFLOPS | 5000 TFLOPS | 5033 TFLOPS | 1979 TFLOPS | 549 TFLOPS | 491 TFLOPS | 661 TFLOPS | 661 TFLOPS | 766 TFLOPS | 830 TFLOPS | h20=0.07×, ascend_950pr=0.18×, gb300=1.11×, h100_sxm=0.44×, rtx_pro_6000=0.22×, b300_sxm=1.00×, h200_sxm=0.44×, l20=0.11×, h20_96gb=0.07×, rtx5090=0.19×, mi308x=0.09×, gb200=1.11×, mi355x=1.12×, h800_sxm=0.44×, rtx_pro_5000=0.12×, ppu_m530=0.11×, rtx4090_48gb=0.15×, rtx4090=0.15×, ppu_m890l=0.17×, ppu_m890p=0.18× |
| FP4 TFLOPS | 9000 TFLOPS | — | 1600 TFLOPS | 15000 TFLOPS | — | 2000 TFLOPS | 13125 TFLOPS | — | — | — | 1678 TFLOPS | — | 10000 TFLOPS | 10066 TFLOPS | — | 1098 TFLOPS | 982 TFLOPS | — | — | 1532 TFLOPS | 1660 TFLOPS | h20=—, ascend_950pr=0.18×, gb300=1.67×, h100_sxm=—, rtx_pro_6000=0.22×, b300_sxm=1.46×, h200_sxm=—, l20=—, h20_96gb=—, rtx5090=0.19×, mi308x=—, gb200=1.11×, mi355x=1.12×, h800_sxm=—, rtx_pro_5000=0.12×, ppu_m530=0.11×, rtx4090_48gb=—, rtx4090=—, ppu_m890l=0.17×, ppu_m890p=0.18× |
| TDP | 1000 W | 400 W | 600 W | 1400 W | 700 W | 600 W | 1400 W | 700 W | 275 W | 500 W | 575 W | 650 W | 1200 W | 750 W | 700 W | 250 W | 450 W | 450 W | 450 W | 850 W | 1000 W | h20=0.40×, ascend_950pr=0.60×, gb300=1.40×, h100_sxm=0.70×, rtx_pro_6000=0.60×, b300_sxm=1.40×, h200_sxm=0.70×, l20=0.28×, h20_96gb=0.50×, rtx5090=0.57×, mi308x=0.65×, gb200=1.20×, mi355x=0.75×, h800_sxm=0.70×, rtx_pro_5000=0.25×, ppu_m530=0.45×, rtx4090_48gb=0.45×, rtx4090=0.45×, ppu_m890l=0.85×, ppu_m890p=1.00× |
| SM 架构版本 | 100 | 90 | 0 | 103 | 90 | 100 | 103 | 90 | 89 | 90 | 100 | 0 | 100 | 0 | 90 | 100 | 0 | 89 | 89 | 0 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 64 | 8 | 8 | 64 | 64 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 450 GB/s | 150 GB/s | 900 GB/s | 450 GB/s | 48 GB/s | 900 GB/s | 450 GB/s | 25 GB/s | 450 GB/s | 48 GB/s | 448 GB/s | 900 GB/s | 538 GB/s | 200 GB/s | 48 GB/s | 400 GB/s | 28 GB/s | 28 GB/s | 800 GB/s | 800 GB/s | h20=0.50×, ascend_950pr=0.17×, gb300=1.00×, h100_sxm=0.50×, rtx_pro_6000=0.05×, b300_sxm=1.00×, h200_sxm=0.50×, l20=0.03×, h20_96gb=0.50×, rtx5090=0.05×, mi308x=0.50×, gb200=1.00×, mi355x=0.60×, h800_sxm=0.22×, rtx_pro_5000=0.05×, ppu_m530=0.44×, rtx4090_48gb=0.03×, rtx4090=0.03×, ppu_m890l=0.89×, ppu_m890p=0.89× |
| 节点间单 GPU 带宽 | 100 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 800 GB/s | h20=0.50×, ascend_950pr=0.50×, gb300=9.00×, h100_sxm=0.50×, rtx_pro_6000=0.50×, b300_sxm=1.00×, h200_sxm=0.50×, l20=0.50×, h20_96gb=0.50×, rtx5090=0.50×, mi308x=0.50×, gb200=9.00×, mi355x=0.50×, h800_sxm=0.50×, rtx_pro_5000=0.50×, ppu_m530=4.00×, rtx4090_48gb=0.50×, rtx4090=0.50×, ppu_m890l=8.00×, ppu_m890p=8.00× |
| 互联拓扑 | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | pcie | nvswitch | nvswitch | pcie | nvswitch | pcie | fullmesh | nvswitch | fullmesh | nvswitch | pcie | icn_switch | pcie | pcie | icn_switch | icn_switch | — |
| PCIe 带宽 | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 32 GB/s | 128 GB/s | 128 GB/s | h20=0.50×, ascend_950pr=0.50×, gb300=0.50×, h100_sxm=0.50×, rtx_pro_6000=0.50×, b300_sxm=1.00×, h200_sxm=0.50×, l20=0.25×, h20_96gb=0.50×, rtx5090=0.50×, mi308x=0.50×, gb200=0.50×, mi355x=0.50×, h800_sxm=0.50×, rtx_pro_5000=0.50×, ppu_m530=1.00×, rtx4090_48gb=0.25×, rtx4090=0.25×, ppu_m890l=1.00×, ppu_m890p=1.00× |

## 端到端对比

| 指标 | b200_sxm | h20 | ascend_950pr | gb300 | h100_sxm | rtx_pro_6000 | b300_sxm | h200_sxm | l20 | h20_96gb | rtx5090 | mi308x | gb200 | mi355x | h800_sxm | rtx_pro_5000 | ppu_m530 | rtx4090_48gb | rtx4090 | ppu_m890l | ppu_m890p | 对比(vs b200_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **305** | **109** | **77** | **495** | **85** | **77** | **515** | **204** | **2** | **109** | **16** | **146** | **314** | **507** | **85** | **59** | **78** | **12** | **1** | **141** | **190** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 305 | 109 | 77 | 495 | 85 | 77 | 515 | 204 | 2 | 109 | 16 | 146 | 314 | 507 | 85 | 59 | 78 | 12 | 1 | 141 | 190 | — |
| 单 decode step 延时(= TPOT) | 31.412 ms | 49.753 ms | 49.677 ms | 48.071 ms | 31.544 ms | 49.768 ms | 49.880 ms | 39.852 ms | 49.919 ms | 49.753 ms | 20.682 ms | 49.710 ms | 32.190 ms | 49.979 ms | 31.544 ms | 49.576 ms | 34.134 ms | 49.548 ms | 42.220 ms | 38.095 ms | 49.979 ms | h20=1.58×, ascend_950pr=1.58×, gb300=1.53×, h100_sxm=1.00×, rtx_pro_6000=1.58×, b300_sxm=1.59×, h200_sxm=1.27×, l20=1.59×, h20_96gb=1.58×, rtx5090=0.66×, mi308x=1.58×, gb200=1.02×, mi355x=1.59×, h800_sxm=1.00×, rtx_pro_5000=1.58×, ppu_m530=1.09×, rtx4090_48gb=1.58×, rtx4090=1.34×, ppu_m890l=1.21×, ppu_m890p=1.59×  (越低越好) |
| tokens/s/gpu | 9709.663 | 2190.841 | 1550.027 | 10297.326 | 2694.680 | 1547.192 | 10324.857 | 5118.879 | 40.065 | 2190.841 | 773.619 | 2937.043 | 9754.511 | 10144.336 | 2694.680 | 1190.097 | 2285.089 | 242.189 | 23.685 | 3701.232 | 3801.598 | h20=0.23×, ascend_950pr=0.16×, gb300=1.06×, h100_sxm=0.28×, rtx_pro_6000=0.16×, b300_sxm=1.06×, h200_sxm=0.53×, l20=0.00×, h20_96gb=0.23×, rtx5090=0.08×, mi308x=0.30×, gb200=1.00×, mi355x=1.04×, h800_sxm=0.28×, rtx_pro_5000=0.12×, ppu_m530=0.24×, rtx4090_48gb=0.02×, rtx4090=0.00×, ppu_m890l=0.38×, ppu_m890p=0.39×  (越高越好) |
| Σ sol_math(SDK 口径) | 2.907 ms | 27.285 ms | 4.110 ms | 3.216 ms | 3.184 ms | 3.319 ms | 3.786 ms | 7.642 ms | 0.310 ms | 27.285 ms | 0.818 ms | 26.645 ms | 2.693 ms | 4.320 ms | 3.183 ms | 4.610 ms | 6.812 ms | 1.345 ms | 0.112 ms | 7.895 ms | 9.818 ms | h20=9.39×, ascend_950pr=1.41×, gb300=1.11×, h100_sxm=1.10×, rtx_pro_6000=1.14×, b300_sxm=1.30×, h200_sxm=2.63×, l20=0.11×, h20_96gb=9.39×, rtx5090=0.28×, mi308x=9.17×, gb200=0.93×, mi355x=1.49×, h800_sxm=1.09×, rtx_pro_5000=1.59×, ppu_m530=2.34×, rtx4090_48gb=0.46×, rtx4090=0.04×, ppu_m890l=2.72×, ppu_m890p=3.38×  (越低越好) |
| Σ sol_mem(SDK 口径) | 23.640 ms | 22.896 ms | 38.769 ms | 36.879 ms | 24.005 ms | 38.842 ms | 38.272 ms | 30.653 ms | 39.216 ms | 22.896 ms | 15.571 ms | 21.626 ms | 24.267 ms | 37.715 ms | 24.005 ms | 38.688 ms | 26.078 ms | 39.176 ms | 33.059 ms | 28.737 ms | 36.770 ms | h20=0.97×, ascend_950pr=1.64×, gb300=1.56×, h100_sxm=1.02×, rtx_pro_6000=1.64×, b300_sxm=1.62×, h200_sxm=1.30×, l20=1.66×, h20_96gb=0.97×, rtx5090=0.66×, mi308x=0.91×, gb200=1.03×, mi355x=1.60×, h800_sxm=1.02×, rtx_pro_5000=1.64×, ppu_m530=1.10×, rtx4090_48gb=1.66×, rtx4090=1.40×, ppu_m890l=1.22×, ppu_m890p=1.56×  (越低越好) |
| MFU | 9.25 % | 54.84 % | 8.27 % | 6.69 % | 10.09 % | 6.67 % | 7.59 % | 19.17 % | 0.62 % | 54.84 % | 3.96 % | 53.60 % | 8.37 % | 8.64 % | 10.09 % | 9.30 % | 19.96 % | 2.71 % | 0.27 % | 20.72 % | 19.64 % | h20=5.93×, ascend_950pr=0.89×, gb300=0.72×, h100_sxm=1.09×, rtx_pro_6000=0.72×, b300_sxm=0.82×, h200_sxm=2.07×, l20=0.07×, h20_96gb=5.93×, rtx5090=0.43×, mi308x=5.79×, gb200=0.90×, mi355x=0.93×, h800_sxm=1.09×, rtx_pro_5000=1.00×, ppu_m530=2.16×, rtx4090_48gb=0.29×, rtx4090=0.03×, ppu_m890l=2.24×, ppu_m890p=2.12×  (越高越好) |
| MBU | 75.25 % | 46.02 % | 78.04 % | 76.71 % | 76.10 % | 78.04 % | 76.72 % | 76.91 % | 78.56 % | 46.02 % | 75.28 % | 43.50 % | 75.38 % | 75.46 % | 76.10 % | 78.03 % | 76.39 % | 79.07 % | 78.30 % | 75.43 % | 73.57 % | h20=0.61×, ascend_950pr=1.04×, gb300=1.02×, h100_sxm=1.01×, rtx_pro_6000=1.04×, b300_sxm=1.02×, h200_sxm=1.02×, l20=1.04×, h20_96gb=0.61×, rtx5090=1.00×, mi308x=0.58×, gb200=1.00×, mi355x=1.00×, h800_sxm=1.01×, rtx_pro_5000=1.04×, ppu_m530=1.02×, rtx4090_48gb=1.05×, rtx4090=1.04×, ppu_m890l=1.00×, ppu_m890p=0.98×  (越高越好) |
| 显存合计 / 容量 | 179.9 / 180 GiB (✅) | 92.1 / 141 GiB (✅) | 63.0 / 128 GiB (✅) | 277.4 / 278 GiB (✅) | 79.8 / 80 GiB (✅) | 63.0 / 96 GiB (✅) | 287.6 / 288 GiB (✅) | 140.9 / 141 GiB (✅) | 37.3 / 48 GiB (✅) | 92.1 / 96 GiB (✅) | 31.7 / 32 GiB (✅) | 111.1 / 192 GiB (✅) | 184.5 / 185 GiB (✅) | 283.5 / 288 GiB (✅) | 79.8 / 80 GiB (✅) | 53.8 / 72 GiB (✅) | 63.5 / 64 GiB (✅) | 42.4 / 48 GiB (✅) | 36.8 / 24 GiB (❌ OOM) | 95.8 / 96 GiB (✅) | 121.0 / 144 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | b200_sxm | h20 | ascend_950pr | gb300 | h100_sxm | rtx_pro_6000 | b300_sxm | h200_sxm | l20 | h20_96gb | rtx5090 | mi308x | gb200 | mi355x | h800_sxm | rtx_pro_5000 | ppu_m530 | rtx4090_48gb | rtx4090 | ppu_m890l | ppu_m890p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=305  TPOT=31.41ms  tok/s/gpu=9709.7 | max_bs=109  TPOT=49.75ms  tok/s/gpu=2190.8 | max_bs=77  TPOT=49.68ms  tok/s/gpu=1550.0 | max_bs=495  TPOT=48.07ms  tok/s/gpu=10297.3 | max_bs=85  TPOT=31.54ms  tok/s/gpu=2694.7 | max_bs=77  TPOT=49.77ms  tok/s/gpu=1547.2 | max_bs=515  TPOT=49.88ms  tok/s/gpu=10324.9 | max_bs=204  TPOT=39.85ms  tok/s/gpu=5118.9 | max_bs=2  TPOT=49.92ms  tok/s/gpu=40.1 | max_bs=109  TPOT=49.75ms  tok/s/gpu=2190.8 | max_bs=16  TPOT=20.68ms  tok/s/gpu=773.6 | max_bs=146  TPOT=49.71ms  tok/s/gpu=2937.0 | max_bs=314  TPOT=32.19ms  tok/s/gpu=9754.5 | max_bs=507  TPOT=49.98ms  tok/s/gpu=10144.3 | max_bs=85  TPOT=31.54ms  tok/s/gpu=2694.7 | max_bs=59  TPOT=49.58ms  tok/s/gpu=1190.1 | max_bs=78  TPOT=34.13ms  tok/s/gpu=2285.1 | max_bs=12  TPOT=49.55ms  tok/s/gpu=242.2 | — | max_bs=141  TPOT=38.09ms  tok/s/gpu=3701.2 | max_bs=190  TPOT=49.98ms  tok/s/gpu=3801.6 |

## 大类耗时对比

| 算子大类 | b200_sxm | h20 | ascend_950pr | gb300 | h100_sxm | rtx_pro_6000 | b300_sxm | h200_sxm | l20 | h20_96gb | rtx5090 | mi308x | gb200 | mi355x | h800_sxm | rtx_pro_5000 | ppu_m530 | rtx4090_48gb | rtx4090 | ppu_m890l | ppu_m890p | 差值(vs b200_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GEMM | 4.485 ms | 30.800 ms | 15.838 ms | 4.730 ms | 13.429 ms | 15.867 ms | 4.811 ms | 9.902 ms | 47.420 ms | 30.800 ms | 13.960 ms | 30.093 ms | 4.486 ms | 5.601 ms | 13.429 ms | 18.658 ms | 11.095 ms | 40.742 ms | 40.636 ms | 8.856 ms | 10.780 ms | +26.316 ms | 6.87× |
| Attention | 25.632 ms | 17.874 ms | 32.355 ms | 41.600 ms | 17.059 ms | 32.416 ms | 43.280 ms | 28.573 ms | 1.876 ms | 17.874 ms | 5.976 ms | 18.520 ms | 26.388 ms | 42.608 ms | 17.059 ms | 29.514 ms | 21.850 ms | 8.004 ms | 0.988 ms | 27.881 ms | 37.571 ms | -7.758 ms | 0.70× |
| Elementwise / Norm | 1.298 ms | 1.080 ms | 1.486 ms | 1.746 ms | 1.057 ms | 1.488 ms | 1.793 ms | 1.380 ms | 0.623 ms | 1.080 ms | 0.747 ms | 1.098 ms | 1.319 ms | 1.774 ms | 1.057 ms | 1.407 ms | 1.192 ms | 0.803 ms | 0.598 ms | 1.361 ms | 1.633 ms | -0.218 ms | 0.83× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **2190.8**,`b200_sxm` = **9709.7**,后者高 **4.43×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| GEMM | 30.800  (61.9%) | 4.485  (14.3%) |
| Attention | 17.874  (35.9%) | 25.632  (81.6%) |
| Elementwise / Norm | 1.080  (2.2%) | 1.298  (4.1%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **GEMM**(`h20` 耗 **30.80 ms**,占 62%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b200_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 468.25 ms(省 -437.45 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **17.87 ms**,占 36%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 8.000e+12,`b200_sxm` = 4.100e+12(差 **0.51×**)。  若 `h20` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 34.88 ms(省 -17.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**305**
- **全局 batch**(DP=1 × per-DP):**305**

### 在 max_bs=305 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 31.412 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 31.84 |
| **tokens/s/gpu(单卡吞吐)** | **9709.7** |
| tokens/s(整集群 / 单 decode worker) | 9709.7 |
| seq/s(请求速率) | 48.792 |
| seq/s/gpu | 48.7920 |

### 在 max_bs=305 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 156.37 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **179.92** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=305 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=305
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **31.412 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 31.415 ms |
| TPOT(decode 平均每 token) | 31.412 ms |
| tokens/s/gpu | 9709.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.907 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.640 ms |
| MFU(Σ sol_math / 每步实测) | 9.25% |
| MBU(Σ sol_mem / 每步实测)  | 75.25% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 156.37 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **179.92** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 25.632 | 81.6% | 8 |
| GEMM | 4.485 | 14.3% | 40 |
| Elementwise / Norm | 1.298 | 4.1% | 32 |
| **合计** | **31.415** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.111927` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.315347` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.315347` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.567442` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**109**
- **全局 batch**(DP=1 × per-DP):**109**

### 在 max_bs=109 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.753 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.10 |
| **tokens/s/gpu(单卡吞吐)** | **2190.8** |
| tokens/s(整集群 / 单 decode worker) | 2190.8 |
| seq/s(请求速率) | 11.009 |
| seq/s/gpu | 11.0090 |

### 在 max_bs=109 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 55.88 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **92.15** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=109 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=109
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.753 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.755 ms |
| TPOT(decode 平均每 token) | 49.753 ms |
| tokens/s/gpu | 2190.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 27.285 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.896 ms |
| MFU(Σ sol_math / 每步实测) | 54.84% |
| MBU(Σ sol_mem / 每步实测)  | 46.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 55.88 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **92.15** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 30.800 | 61.9% | 40 |
| Attention | 17.874 | 35.9% | 8 |
| Elementwise / Norm | 1.080 | 2.2% | 32 |
| **合计** | **49.755** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0815001` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.249689` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.249689` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.503864` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**77**
- **全局 batch**(DP=1 × per-DP):**77**

### 在 max_bs=77 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.677 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.13 |
| **tokens/s/gpu(单卡吞吐)** | **1550.0** |
| tokens/s(整集群 / 单 decode worker) | 1550.0 |
| seq/s(请求速率) | 7.789 |
| seq/s/gpu | 7.7890 |

### 在 max_bs=77 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 39.48 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **63.02** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=77 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=77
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.677 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.680 ms |
| TPOT(decode 平均每 token) | 49.677 ms |
| tokens/s/gpu | 1550.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.110 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.769 ms |
| MFU(Σ sol_math / 每步实测) | 8.27% |
| MBU(Σ sol_mem / 每步实测)  | 78.04% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 39.48 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.02** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 32.355 | 65.1% | 8 |
| GEMM | 15.838 | 31.9% | 40 |
| Elementwise / Norm | 1.486 | 3.0% | 32 |
| **合计** | **49.680** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.136283` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.360761` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.360761` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.603922` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**495**
- **全局 batch**(DP=1 × per-DP):**495**

### 在 max_bs=495 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.071 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.80 |
| **tokens/s/gpu(单卡吞吐)** | **10297.3** |
| tokens/s(整集群 / 单 decode worker) | 10297.3 |
| seq/s(请求速率) | 51.745 |
| seq/s/gpu | 51.7450 |

### 在 max_bs=495 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 253.78 |
| 激活 activations | 0.12 |
| NCCL / 其他       | 4.20 |
| **合计**          | **277.35** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=495 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=495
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **48.071 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.075 ms |
| TPOT(decode 平均每 token) | 48.071 ms |
| tokens/s/gpu | 10297.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.216 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.879 ms |
| MFU(Σ sol_math / 每步实测) | 6.69% |
| MBU(Σ sol_mem / 每步实测)  | 76.71% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 253.78 |
| 激活 activations  | 0.12 |
| NCCL / 其他        | 4.20 |
| **合计**           | **277.35** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 41.600 | 86.5% | 8 |
| GEMM | 4.730 | 9.8% | 40 |
| Elementwise / Norm | 1.746 | 3.6% | 32 |
| **合计** | **48.075** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.167089` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.410895` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.410895` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.63871` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**85**
- **全局 batch**(DP=1 × per-DP):**85**

### 在 max_bs=85 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 31.544 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 31.70 |
| **tokens/s/gpu(单卡吞吐)** | **2694.7** |
| tokens/s(整集群 / 单 decode worker) | 2694.7 |
| seq/s(请求速率) | 13.541 |
| seq/s/gpu | 13.5410 |

### 在 max_bs=85 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 43.58 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.84** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=85 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=85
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **31.544 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 31.545 ms |
| TPOT(decode 平均每 token) | 31.544 ms |
| tokens/s/gpu | 2694.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.184 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.005 ms |
| MFU(Σ sol_math / 每步实测) | 10.09% |
| MBU(Σ sol_mem / 每步实测)  | 76.10% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 43.58 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.84** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17.059 | 54.1% | 8 |
| GEMM | 13.429 | 42.6% | 40 |
| Elementwise / Norm | 1.057 | 3.4% | 32 |
| **合计** | **31.545** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0781469` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.241744` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.241744` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.495108` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**77**
- **全局 batch**(DP=1 × per-DP):**77**

### 在 max_bs=77 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.768 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.09 |
| **tokens/s/gpu(单卡吞吐)** | **1547.2** |
| tokens/s(整集群 / 单 decode worker) | 1547.2 |
| seq/s(请求速率) | 7.775 |
| seq/s/gpu | 7.7750 |

### 在 max_bs=77 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 39.48 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **63.02** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=77 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=77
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.768 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.771 ms |
| TPOT(decode 平均每 token) | 49.768 ms |
| tokens/s/gpu | 1547.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.319 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.842 ms |
| MFU(Σ sol_math / 每步实测) | 6.67% |
| MBU(Σ sol_mem / 每步实测)  | 78.04% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 39.48 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.02** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 32.416 | 65.1% | 8 |
| GEMM | 15.867 | 31.9% | 40 |
| Elementwise / Norm | 1.488 | 3.0% | 32 |
| **合计** | **49.771** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.136496` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.361133` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.361133` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.604199` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**515**
- **全局 batch**(DP=1 × per-DP):**515**

### 在 max_bs=515 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.880 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.05 |
| **tokens/s/gpu(单卡吞吐)** | **10324.9** |
| tokens/s(整集群 / 单 decode worker) | 10324.9 |
| seq/s(请求速率) | 51.884 |
| seq/s/gpu | 51.8840 |

### 在 max_bs=515 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 264.04 |
| 激活 activations | 0.13 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.61** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=515 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=515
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.880 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.884 ms |
| TPOT(decode 平均每 token) | 49.880 ms |
| tokens/s/gpu | 10324.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.786 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.272 ms |
| MFU(Σ sol_math / 每步实测) | 7.59% |
| MBU(Σ sol_mem / 每步实测)  | 76.72% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 264.04 |
| 激活 activations  | 0.13 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.61** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 43.280 | 86.8% | 8 |
| GEMM | 4.811 | 9.6% | 40 |
| Elementwise / Norm | 1.793 | 3.6% | 32 |
| **合计** | **49.884** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.172385` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.418806` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.418806` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.64375` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**204**
- **全局 batch**(DP=1 × per-DP):**204**

### 在 max_bs=204 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 39.852 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 25.09 |
| **tokens/s/gpu(单卡吞吐)** | **5118.9** |
| tokens/s(整集群 / 单 decode worker) | 5118.9 |
| seq/s(请求速率) | 25.723 |
| seq/s/gpu | 25.7230 |

### 在 max_bs=204 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 104.59 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **140.85** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=204 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=204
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **39.852 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 39.856 ms |
| TPOT(decode 平均每 token) | 39.852 ms |
| tokens/s/gpu | 5118.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.642 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.653 ms |
| MFU(Σ sol_math / 每步实测) | 19.17% |
| MBU(Σ sol_mem / 每步实测)  | 76.91% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 104.59 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **140.85** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 28.573 | 71.7% | 8 |
| GEMM | 9.902 | 24.8% | 40 |
| Elementwise / Norm | 1.380 | 3.5% | 32 |
| **合计** | **39.856** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.122799` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.336321` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.336321` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.584946` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**2**
- **全局 batch**(DP=1 × per-DP):**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.919 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.03 |
| **tokens/s/gpu(单卡吞吐)** | **40.1** |
| tokens/s(整集群 / 单 decode worker) | 40.1 |
| seq/s(请求速率) | 0.201 |
| seq/s/gpu | 0.2010 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 1.03 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **37.29** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=2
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.919 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.919 ms |
| TPOT(decode 平均每 token) | 49.919 ms |
| tokens/s/gpu | 40.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.310 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 39.216 ms |
| MFU(Σ sol_math / 每步实测) | 0.62% |
| MBU(Σ sol_mem / 每步实测)  | 78.56% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 1.03 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **37.29** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 47.420 | 95.0% | 40 |
| Attention | 1.876 | 3.8% | 8 |
| Elementwise / Norm | 0.623 | 1.2% | 32 |
| **合计** | **49.919** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00782396` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0304038` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0304038` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.103226` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**109**
- **全局 batch**(DP=1 × per-DP):**109**

### 在 max_bs=109 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.753 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.10 |
| **tokens/s/gpu(单卡吞吐)** | **2190.8** |
| tokens/s(整集群 / 单 decode worker) | 2190.8 |
| seq/s(请求速率) | 11.009 |
| seq/s/gpu | 11.0090 |

### 在 max_bs=109 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 55.88 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **92.15** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=109 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=109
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.753 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.755 ms |
| TPOT(decode 平均每 token) | 49.753 ms |
| tokens/s/gpu | 2190.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 27.285 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.896 ms |
| MFU(Σ sol_math / 每步实测) | 54.84% |
| MBU(Σ sol_mem / 每步实测)  | 46.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 55.88 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **92.15** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 30.800 | 61.9% | 40 |
| Attention | 17.874 | 35.9% | 8 |
| Elementwise / Norm | 1.080 | 2.2% | 32 |
| **合计** | **49.755** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0815001` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.249689` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.249689` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.503864` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**16**
- **全局 batch**(DP=1 × per-DP):**16**

### 在 max_bs=16 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 20.682 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 48.35 |
| **tokens/s/gpu(单卡吞吐)** | **773.6** |
| tokens/s(整集群 / 单 decode worker) | 773.6 |
| seq/s(请求速率) | 3.888 |
| seq/s/gpu | 3.8880 |

### 在 max_bs=16 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 8.20 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **31.75** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=16 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=16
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **20.682 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 20.683 ms |
| TPOT(decode 平均每 token) | 20.682 ms |
| tokens/s/gpu | 773.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.818 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.571 ms |
| MFU(Σ sol_math / 每步实测) | 3.96% |
| MBU(Σ sol_mem / 每步实测)  | 75.28% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 8.20 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **31.75** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 13.960 | 67.5% | 40 |
| Attention | 5.976 | 28.9% | 8 |
| Elementwise / Norm | 0.747 | 3.6% | 32 |
| **合计** | **20.683** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0292321` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.105377` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.105377` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.290085` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**146**
- **全局 batch**(DP=1 × per-DP):**146**

### 在 max_bs=146 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.710 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.12 |
| **tokens/s/gpu(单卡吞吐)** | **2937.0** |
| tokens/s(整集群 / 单 decode worker) | 2937.0 |
| seq/s(请求速率) | 14.759 |
| seq/s/gpu | 14.7590 |

### 在 max_bs=146 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 74.85 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **111.12** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=146 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=146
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.710 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.712 ms |
| TPOT(decode 平均每 token) | 49.710 ms |
| tokens/s/gpu | 2937.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 26.645 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 21.626 ms |
| MFU(Σ sol_math / 每步实测) | 53.60% |
| MBU(Σ sol_mem / 每步实测)  | 43.50% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 74.85 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **111.12** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 30.093 | 60.5% | 40 |
| Attention | 18.520 | 37.3% | 8 |
| Elementwise / Norm | 1.098 | 2.2% | 32 |
| **合计** | **49.712** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0841385` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.255834` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.255834` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.510462` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**314**
- **全局 batch**(DP=1 × per-DP):**314**

### 在 max_bs=314 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 32.190 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 31.07 |
| **tokens/s/gpu(单卡吞吐)** | **9754.5** |
| tokens/s(整集群 / 单 decode worker) | 9754.5 |
| seq/s(请求速率) | 49.018 |
| seq/s/gpu | 49.0180 |

### 在 max_bs=314 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 160.99 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **184.53** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=314 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=314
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **32.190 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 32.193 ms |
| TPOT(decode 平均每 token) | 32.190 ms |
| tokens/s/gpu | 9754.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.693 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.267 ms |
| MFU(Σ sol_math / 每步实测) | 8.37% |
| MBU(Σ sol_mem / 每步实测)  | 75.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 160.99 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **184.53** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 26.388 | 82.0% | 8 |
| GEMM | 4.486 | 13.9% | 40 |
| Elementwise / Norm | 1.319 | 4.1% | 32 |
| **合计** | **32.193** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.114756` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.32092` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.32092` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.57221` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**507**
- **全局 batch**(DP=1 × per-DP):**507**

### 在 max_bs=507 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.979 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.01 |
| **tokens/s/gpu(单卡吞吐)** | **10144.3** |
| tokens/s(整集群 / 单 decode worker) | 10144.3 |
| seq/s(请求速率) | 50.977 |
| seq/s/gpu | 50.9770 |

### 在 max_bs=507 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 259.94 |
| 激活 activations | 0.12 |
| NCCL / 其他       | 4.20 |
| **合计**          | **283.51** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=507 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=507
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.979 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.983 ms |
| TPOT(decode 平均每 token) | 49.979 ms |
| tokens/s/gpu | 10144.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.320 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.715 ms |
| MFU(Σ sol_math / 每步实测) | 8.64% |
| MBU(Σ sol_mem / 每步实测)  | 75.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 259.94 |
| 激活 activations  | 0.12 |
| NCCL / 其他        | 4.20 |
| **合计**           | **283.51** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 42.608 | 85.2% | 8 |
| GEMM | 5.601 | 11.2% | 40 |
| Elementwise / Norm | 1.774 | 3.5% | 32 |
| **合计** | **49.983** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.170277` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.41568` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.41568` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.641772` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**85**
- **全局 batch**(DP=1 × per-DP):**85**

### 在 max_bs=85 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 31.544 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 31.70 |
| **tokens/s/gpu(单卡吞吐)** | **2694.7** |
| tokens/s(整集群 / 单 decode worker) | 2694.7 |
| seq/s(请求速率) | 13.541 |
| seq/s/gpu | 13.5410 |

### 在 max_bs=85 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 43.58 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.84** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=85 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=85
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **31.544 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 31.545 ms |
| TPOT(decode 平均每 token) | 31.544 ms |
| tokens/s/gpu | 2694.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.183 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.005 ms |
| MFU(Σ sol_math / 每步实测) | 10.09% |
| MBU(Σ sol_mem / 每步实测)  | 76.10% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 43.58 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.84** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17.059 | 54.1% | 8 |
| GEMM | 13.429 | 42.6% | 40 |
| Elementwise / Norm | 1.057 | 3.4% | 32 |
| **合计** | **31.545** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0781469` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.241744` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.241744` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.495108` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**59**
- **全局 batch**(DP=1 × per-DP):**59**

### 在 max_bs=59 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.576 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.17 |
| **tokens/s/gpu(单卡吞吐)** | **1190.1** |
| tokens/s(整集群 / 单 decode worker) | 1190.1 |
| seq/s(请求速率) | 5.980 |
| seq/s/gpu | 5.9800 |

### 在 max_bs=59 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 30.25 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **53.80** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=59 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=59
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.576 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.579 ms |
| TPOT(decode 平均每 token) | 49.576 ms |
| tokens/s/gpu | 1190.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.610 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.688 ms |
| MFU(Σ sol_math / 每步实测) | 9.30% |
| MBU(Σ sol_mem / 每步实测)  | 78.03% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 30.25 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **53.80** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.514 | 59.5% | 8 |
| GEMM | 18.658 | 37.6% | 40 |
| Elementwise / Norm | 1.407 | 2.8% | 32 |
| **合计** | **49.579** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.126203` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.34265` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.34265` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.59` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**78**
- **全局 batch**(DP=1 × per-DP):**78**

### 在 max_bs=78 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 34.134 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 29.30 |
| **tokens/s/gpu(单卡吞吐)** | **2285.1** |
| tokens/s(整集群 / 单 decode worker) | 2285.1 |
| seq/s(请求速率) | 11.483 |
| seq/s/gpu | 11.4830 |

### 在 max_bs=78 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 39.99 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **63.54** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=78 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=78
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **34.134 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 34.137 ms |
| TPOT(decode 平均每 token) | 34.134 ms |
| tokens/s/gpu | 2285.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.812 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.078 ms |
| MFU(Σ sol_math / 每步实测) | 19.96% |
| MBU(Σ sol_mem / 每步实测)  | 76.39% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 39.99 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.54** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 21.850 | 64.0% | 8 |
| GEMM | 11.095 | 32.5% | 40 |
| Elementwise / Norm | 1.192 | 3.5% | 32 |
| **合计** | **34.137** | 100.0% | 80 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0974239` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.28542` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.28542` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.54026` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**12**
- **全局 batch**(DP=1 × per-DP):**12**

### 在 max_bs=12 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.548 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.18 |
| **tokens/s/gpu(单卡吞吐)** | **242.2** |
| tokens/s(整集群 / 单 decode worker) | 242.2 |
| seq/s(请求速率) | 1.217 |
| seq/s/gpu | 1.2170 |

### 在 max_bs=12 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 6.15 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **42.41** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=12 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=12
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.548 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.549 ms |
| TPOT(decode 平均每 token) | 49.548 ms |
| tokens/s/gpu | 242.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.345 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 39.176 ms |
| MFU(Σ sol_math / 每步实测) | 2.71% |
| MBU(Σ sol_mem / 每步实测)  | 79.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 6.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **42.41** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 40.742 | 82.2% | 40 |
| Attention | 8.004 | 16.2% | 8 |
| Elementwise / Norm | 0.803 | 1.6% | 32 |
| **合计** | **49.549** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0386707` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.135092` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.135092` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.345946` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **42.220 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 42.222 ms |
| TPOT(decode 平均每 token) | 42.220 ms |
| tokens/s/gpu | 23.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.112 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.059 ms |
| MFU(Σ sol_math / 每步实测) | 0.27% |
| MBU(Σ sol_mem / 每步实测)  | 78.30% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 0.51 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **36.77** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 40.636 | 96.2% | 35 |
| Attention | 0.988 | 2.3% | 7 |
| Elementwise / Norm | 0.598 | 1.4% | 28 |
| **合计** | **42.222** | 100.0% | 70 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00337197` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0133195` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0133195` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0477612` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**141**
- **全局 batch**(DP=1 × per-DP):**141**

### 在 max_bs=141 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 38.095 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 26.25 |
| **tokens/s/gpu(单卡吞吐)** | **3701.2** |
| tokens/s(整集群 / 单 decode worker) | 3701.2 |
| seq/s(请求速率) | 18.599 |
| seq/s/gpu | 18.5990 |

### 在 max_bs=141 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 72.29 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.84** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=141 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=141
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **38.095 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 38.098 ms |
| TPOT(decode 平均每 token) | 38.095 ms |
| tokens/s/gpu | 3701.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.895 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.737 ms |
| MFU(Σ sol_math / 每步实测) | 20.72% |
| MBU(Σ sol_mem / 每步实测)  | 75.43% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 72.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.84** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.881 | 73.2% | 8 |
| GEMM | 8.856 | 23.2% | 40 |
| Elementwise / Norm | 1.361 | 3.6% | 32 |
| **合计** | **38.098** | 100.0% | 80 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.120272` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.331551` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.331551` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.581069` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**190**
- **全局 batch**(DP=1 × per-DP):**190**

### 在 max_bs=190 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.979 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.01 |
| **tokens/s/gpu(单卡吞吐)** | **3801.6** |
| tokens/s(整集群 / 单 decode worker) | 3801.6 |
| seq/s(请求速率) | 19.104 |
| seq/s/gpu | 19.1040 |

### 在 max_bs=190 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 97.41 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **120.96** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=190 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=190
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.979 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.983 ms |
| TPOT(decode 平均每 token) | 49.979 ms |
| tokens/s/gpu | 3801.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9.818 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.770 ms |
| MFU(Σ sol_math / 每步实测) | 19.64% |
| MBU(Σ sol_mem / 每步实测)  | 73.57% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 97.41 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.96** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 37.571 | 75.2% | 8 |
| GEMM | 10.780 | 21.6% | 40 |
| Elementwise / Norm | 1.633 | 3.3% | 32 |
| **合计** | **49.983** | 100.0% | 80 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.154022` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.390526` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.390526` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.625193` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20_96gb | h20 | b300_sxm | mi355x | mi308x | gb300 | gb200 | h200_sxm | h100_sxm | b200_sxm | ascend_950pr | rtx5090 | h800_sxm | rtx_pro_5000 | l20 | ppu_m530 | ppu_m890l | rtx_pro_6000 | ppu_m890p | rtx4090 | rtx4090_48gb | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 96 GiB | 141 GiB | 288 GiB | 288 GiB | 192 GiB | 278 GiB | 185 GiB | 141 GiB | 80 GiB | 180 GiB | 128 GiB | 32 GiB | 80 GiB | 72 GiB | 48 GiB | 64 GiB | 96 GiB | 96 GiB | 144 GiB | 24 GiB | 48 GiB | h20=1.47×, b300_sxm=3.00×, mi355x=3.00×, mi308x=2.00×, gb300=2.89×, gb200=1.93×, h200_sxm=1.47×, h100_sxm=0.83×, b200_sxm=1.88×, ascend_950pr=1.33×, rtx5090=0.33×, h800_sxm=0.83×, rtx_pro_5000=0.75×, l20=0.50×, ppu_m530=0.67×, ppu_m890l=1.00×, rtx_pro_6000=1.00×, ppu_m890p=1.50×, rtx4090=0.25×, rtx4090_48gb=0.50× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 5.3 TB/s | 8.0 TB/s | 8.0 TB/s | 4.8 TB/s | 3.4 TB/s | 8.0 TB/s | 1.6 TB/s | 1.8 TB/s | 3.4 TB/s | 1.3 TB/s | 0.9 TB/s | 2.4 TB/s | 3.4 TB/s | 1.6 TB/s | 3.4 TB/s | 1.0 TB/s | 1.0 TB/s | h20=1.00×, b300_sxm=1.95×, mi355x=1.95×, mi308x=1.29×, gb300=1.95×, gb200=1.95×, h200_sxm=1.17×, h100_sxm=0.82×, b200_sxm=1.95×, ascend_950pr=0.39×, rtx5090=0.44×, h800_sxm=0.82×, rtx_pro_5000=0.33×, l20=0.21×, ppu_m530=0.59×, ppu_m890l=0.83×, rtx_pro_6000=0.39×, ppu_m890p=0.83×, rtx4090=0.25×, rtx4090_48gb=0.25× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2517 TFLOPS | 203 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 425 TFLOPS | 419 TFLOPS | 989 TFLOPS | 274 TFLOPS | 239 TFLOPS | 246 TFLOPS | 383 TFLOPS | 468 TFLOPS | 415 TFLOPS | 330 TFLOPS | 330 TFLOPS | h20=1.00×, b300_sxm=15.20×, mi355x=17.00×, mi308x=1.37×, gb300=16.89×, gb200=16.89×, h200_sxm=6.68×, h100_sxm=6.68×, b200_sxm=15.20×, ascend_950pr=2.87×, rtx5090=2.83×, h800_sxm=6.68×, rtx_pro_5000=1.85×, l20=1.61×, ppu_m530=1.66×, ppu_m890l=2.59×, rtx_pro_6000=3.16×, ppu_m890p=2.80×, rtx4090=2.23×, rtx4090_48gb=2.23× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 5033 TFLOPS | 406 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 800 TFLOPS | 838 TFLOPS | 1979 TFLOPS | 549 TFLOPS | 478 TFLOPS | 491 TFLOPS | 766 TFLOPS | 1000 TFLOPS | 830 TFLOPS | 661 TFLOPS | 661 TFLOPS | h20=1.00×, b300_sxm=15.20×, mi355x=17.00×, mi308x=1.37×, gb300=16.89×, gb200=16.89×, h200_sxm=6.68×, h100_sxm=6.68×, b200_sxm=15.20×, ascend_950pr=2.70×, rtx5090=2.83×, h800_sxm=6.69×, rtx_pro_5000=1.85×, l20=1.61×, ppu_m530=1.66×, ppu_m890l=2.59×, rtx_pro_6000=3.38×, ppu_m890p=2.80×, rtx4090=2.23×, rtx4090_48gb=2.23× |
| FP4 TFLOPS | — | — | 13125 TFLOPS | 10066 TFLOPS | — | 15000 TFLOPS | 10000 TFLOPS | — | — | 9000 TFLOPS | 1600 TFLOPS | 1678 TFLOPS | — | 1098 TFLOPS | — | 982 TFLOPS | 1532 TFLOPS | 2000 TFLOPS | 1660 TFLOPS | — | — | h20=—, b300_sxm=—, mi355x=—, mi308x=—, gb300=—, gb200=—, h200_sxm=—, h100_sxm=—, b200_sxm=—, ascend_950pr=—, rtx5090=—, h800_sxm=—, rtx_pro_5000=—, l20=—, ppu_m530=—, ppu_m890l=—, rtx_pro_6000=—, ppu_m890p=—, rtx4090=—, rtx4090_48gb=— |
| TDP | 500 W | 400 W | 1400 W | 750 W | 650 W | 1400 W | 1200 W | 700 W | 700 W | 1000 W | 600 W | 575 W | 700 W | 250 W | 275 W | 450 W | 850 W | 600 W | 1000 W | 450 W | 450 W | h20=0.80×, b300_sxm=2.80×, mi355x=1.50×, mi308x=1.30×, gb300=2.80×, gb200=2.40×, h200_sxm=1.40×, h100_sxm=1.40×, b200_sxm=2.00×, ascend_950pr=1.20×, rtx5090=1.15×, h800_sxm=1.40×, rtx_pro_5000=0.50×, l20=0.55×, ppu_m530=0.90×, ppu_m890l=1.70×, rtx_pro_6000=1.20×, ppu_m890p=2.00×, rtx4090=0.90×, rtx4090_48gb=0.90× |
| SM 架构版本 | 90 | 90 | 103 | 0 | 0 | 103 | 100 | 90 | 90 | 100 | 0 | 100 | 90 | 100 | 89 | 0 | 0 | 100 | 0 | 89 | 89 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 64 | 64 | 8 | 64 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 538 GB/s | 448 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 450 GB/s | 900 GB/s | 150 GB/s | 48 GB/s | 200 GB/s | 48 GB/s | 25 GB/s | 400 GB/s | 800 GB/s | 48 GB/s | 800 GB/s | 28 GB/s | 28 GB/s | h20=1.00×, b300_sxm=2.00×, mi355x=1.19×, mi308x=1.00×, gb300=2.00×, gb200=2.00×, h200_sxm=1.00×, h100_sxm=1.00×, b200_sxm=2.00×, ascend_950pr=0.33×, rtx5090=0.11×, h800_sxm=0.44×, rtx_pro_5000=0.11×, l20=0.06×, ppu_m530=0.89×, ppu_m890l=1.78×, rtx_pro_6000=0.11×, ppu_m890p=1.78×, rtx4090=0.06×, rtx4090_48gb=0.06× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 800 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | h20=1.00×, b300_sxm=2.00×, mi355x=1.00×, mi308x=1.00×, gb300=18.00×, gb200=18.00×, h200_sxm=1.00×, h100_sxm=1.00×, b200_sxm=2.00×, ascend_950pr=1.00×, rtx5090=1.00×, h800_sxm=1.00×, rtx_pro_5000=1.00×, l20=1.00×, ppu_m530=8.00×, ppu_m890l=16.00×, rtx_pro_6000=1.00×, ppu_m890p=16.00×, rtx4090=1.00×, rtx4090_48gb=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | fullmesh | fullmesh | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | pcie | nvswitch | pcie | pcie | icn_switch | icn_switch | pcie | icn_switch | pcie | pcie | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 32 GB/s | h20=1.00×, b300_sxm=2.00×, mi355x=1.00×, mi308x=1.00×, gb300=1.00×, gb200=1.00×, h200_sxm=1.00×, h100_sxm=1.00×, b200_sxm=2.00×, ascend_950pr=1.00×, rtx5090=1.00×, h800_sxm=1.00×, rtx_pro_5000=1.00×, l20=0.50×, ppu_m530=2.00×, ppu_m890l=2.00×, rtx_pro_6000=1.00×, ppu_m890p=2.00×, rtx4090=0.50×, rtx4090_48gb=0.50× |

## 端到端对比

| 指标 | h20_96gb | h20 | b300_sxm | mi355x | mi308x | gb300 | gb200 | h200_sxm | h100_sxm | b200_sxm | ascend_950pr | rtx5090 | h800_sxm | rtx_pro_5000 | l20 | ppu_m530 | ppu_m890l | rtx_pro_6000 | ppu_m890p | rtx4090 | rtx4090_48gb | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **15** | **26** | **67** | **67** | **39** | **64** | **41** | **26** | **11** | **39** | **10** | **2** | **11** | **7** | **1** | **10** | **18** | **10** | **26** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 15 | 26 | 67 | 67 | 39 | 64 | 41 | 26 | 11 | 39 | 10 | 2 | 11 | 7 | 1 | 10 | 18 | 10 | 26 | 1 | 1 | — |
| 单 decode step 延时(= TPOT) | 30.875 ms | 45.063 ms | 49.100 ms | 49.100 ms | 48.249 ms | 47.119 ms | 31.926 ms | 38.715 ms | 31.128 ms | 30.605 ms | 49.174 ms | 20.360 ms | 31.128 ms | 46.513 ms | 54.097 ms | 33.509 ms | 36.540 ms | 49.264 ms | 48.973 ms | 46.452 ms | 46.452 ms | h20=1.46×, b300_sxm=1.59×, mi355x=1.59×, mi308x=1.56×, gb300=1.53×, gb200=1.03×, h200_sxm=1.25×, h100_sxm=1.01×, b200_sxm=0.99×, ascend_950pr=1.59×, rtx5090=0.66×, h800_sxm=1.01×, rtx_pro_5000=1.51×, l20=1.75×, ppu_m530=1.09×, ppu_m890l=1.18×, rtx_pro_6000=1.60×, ppu_m890p=1.59×, rtx4090=1.50×, rtx4090_48gb=1.50×  (越低越好) |
| tokens/s/gpu | 485.837 | 576.975 | 1364.559 | 1364.559 | 808.303 | 1358.277 | 1284.204 | 671.567 | 353.381 | 1274.287 | 203.358 | 98.229 | 353.381 | 150.494 | 18.485 | 298.426 | 492.616 | 202.987 | 530.904 | 21.528 | 21.528 | h20=1.19×, b300_sxm=2.81×, mi355x=2.81×, mi308x=1.66×, gb300=2.80×, gb200=2.64×, h200_sxm=1.38×, h100_sxm=0.73×, b200_sxm=2.62×, ascend_950pr=0.42×, rtx5090=0.20×, h800_sxm=0.73×, rtx_pro_5000=0.31×, l20=0.04×, ppu_m530=0.61×, ppu_m890l=1.01×, rtx_pro_6000=0.42×, ppu_m890p=1.09×, rtx4090=0.04×, rtx4090_48gb=0.04×  (越高越好) |
| Σ sol_math(SDK 口径) | 6.731 ms | 11.666 ms | 1.367 ms | 1.353 ms | 12.758 ms | 1.167 ms | 0.833 ms | 1.746 ms | 0.739 ms | 0.881 ms | 1.268 ms | 0.242 ms | 0.738 ms | 1.296 ms | 0.278 ms | 2.069 ms | 2.388 ms | 1.018 ms | 3.183 ms | 0.201 ms | 0.201 ms | h20=1.73×, b300_sxm=0.20×, mi355x=0.20×, mi308x=1.90×, gb300=0.17×, gb200=0.12×, h200_sxm=0.26×, h100_sxm=0.11×, b200_sxm=0.13×, ascend_950pr=0.19×, rtx5090=0.04×, h800_sxm=0.11×, rtx_pro_5000=0.19×, l20=0.04×, ppu_m530=0.31×, ppu_m890l=0.35×, rtx_pro_6000=0.15×, ppu_m890p=0.47×, rtx4090=0.03×, rtx4090_48gb=0.03×  (越低越好) |
| Σ sol_mem(SDK 口径) | 23.469 ms | 34.819 ms | 37.793 ms | 37.793 ms | 37.313 ms | 36.208 ms | 24.054 ms | 29.741 ms | 23.671 ms | 22.997 ms | 38.365 ms | 15.313 ms | 23.671 ms | 36.236 ms | 42.816 ms | 25.576 ms | 28.001 ms | 38.437 ms | 37.948 ms | 36.700 ms | 36.699 ms | h20=1.48×, b300_sxm=1.61×, mi355x=1.61×, mi308x=1.59×, gb300=1.54×, gb200=1.02×, h200_sxm=1.27×, h100_sxm=1.01×, b200_sxm=0.98×, ascend_950pr=1.63×, rtx5090=0.65×, h800_sxm=1.01×, rtx_pro_5000=1.54×, l20=1.82×, ppu_m530=1.09×, ppu_m890l=1.19×, rtx_pro_6000=1.64×, ppu_m890p=1.62×, rtx4090=1.56×, rtx4090_48gb=1.56×  (越低越好) |
| MFU | 21.80 % | 25.89 % | 2.78 % | 2.75 % | 26.44 % | 2.48 % | 2.61 % | 4.51 % | 2.37 % | 2.88 % | 2.58 % | 1.19 % | 2.37 % | 2.79 % | 0.51 % | 6.18 % | 6.53 % | 2.07 % | 6.50 % | 0.43 % | 0.43 % | h20=1.19×, b300_sxm=0.13×, mi355x=0.13×, mi308x=1.21×, gb300=0.11×, gb200=0.12×, h200_sxm=0.21×, h100_sxm=0.11×, b200_sxm=0.13×, ascend_950pr=0.12×, rtx5090=0.05×, h800_sxm=0.11×, rtx_pro_5000=0.13×, l20=0.02×, ppu_m530=0.28×, ppu_m890l=0.30×, rtx_pro_6000=0.09×, ppu_m890p=0.30×, rtx4090=0.02×, rtx4090_48gb=0.02×  (越高越好) |
| MBU | 76.01 % | 77.27 % | 76.97 % | 76.97 % | 77.33 % | 76.84 % | 75.34 % | 76.82 % | 76.04 % | 75.14 % | 78.02 % | 75.21 % | 76.04 % | 77.90 % | 79.14 % | 76.33 % | 76.63 % | 78.02 % | 77.49 % | 79.00 % | 79.00 % | h20=1.02×, b300_sxm=1.01×, mi355x=1.01×, mi308x=1.02×, gb300=1.01×, gb200=0.99×, h200_sxm=1.01×, h100_sxm=1.00×, b200_sxm=0.99×, ascend_950pr=1.03×, rtx5090=0.99×, h800_sxm=1.00×, rtx_pro_5000=1.02×, l20=1.04×, ppu_m530=1.00×, ppu_m890l=1.01×, rtx_pro_6000=1.03×, ppu_m890p=1.02×, rtx4090=1.04×, rtx4090_48gb=1.04×  (越高越好) |
| 显存合计 / 容量 | 95.2 / 96 GiB (✅) | 138.5 / 141 GiB (✅) | 286.9 / 288 GiB (✅) | 286.9 / 288 GiB (✅) | 189.6 / 192 GiB (✅) | 275.1 / 278 GiB (✅) | 184.7 / 185 GiB (✅) | 138.5 / 141 GiB (✅) | 79.5 / 80 GiB (✅) | 176.8 / 180 GiB (✅) | 62.9 / 128 GiB (✅) | 31.4 / 32 GiB (✅) | 79.5 / 80 GiB (✅) | 51.1 / 72 GiB (✅) | 40.2 / 48 GiB (✅) | 62.9 / 64 GiB (✅) | 94.3 / 96 GiB (✅) | 62.9 / 96 GiB (✅) | 125.7 / 144 GiB (✅) | 40.2 / 24 GiB (❌ OOM) | 40.2 / 48 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20_96gb | h20 | b300_sxm | mi355x | mi308x | gb300 | gb200 | h200_sxm | h100_sxm | b200_sxm | ascend_950pr | rtx5090 | h800_sxm | rtx_pro_5000 | l20 | ppu_m530 | ppu_m890l | rtx_pro_6000 | ppu_m890p | rtx4090 | rtx4090_48gb |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=15  TPOT=30.88ms  tok/s/gpu=485.8 | max_bs=26  TPOT=45.06ms  tok/s/gpu=577.0 | max_bs=67  TPOT=49.10ms  tok/s/gpu=1364.6 | max_bs=67  TPOT=49.10ms  tok/s/gpu=1364.6 | max_bs=39  TPOT=48.25ms  tok/s/gpu=808.3 | max_bs=64  TPOT=47.12ms  tok/s/gpu=1358.3 | max_bs=41  TPOT=31.93ms  tok/s/gpu=1284.2 | max_bs=26  TPOT=38.72ms  tok/s/gpu=671.6 | max_bs=11  TPOT=31.13ms  tok/s/gpu=353.4 | max_bs=39  TPOT=30.61ms  tok/s/gpu=1274.3 | max_bs=10  TPOT=49.17ms  tok/s/gpu=203.4 | max_bs=2  TPOT=20.36ms  tok/s/gpu=98.2 | max_bs=11  TPOT=31.13ms  tok/s/gpu=353.4 | max_bs=7  TPOT=46.51ms  tok/s/gpu=150.5 | — | max_bs=10  TPOT=33.51ms  tok/s/gpu=298.4 | max_bs=18  TPOT=36.54ms  tok/s/gpu=492.6 | max_bs=10  TPOT=49.26ms  tok/s/gpu=203.0 | max_bs=26  TPOT=48.97ms  tok/s/gpu=530.9 | — | max_bs=1  TPOT=46.45ms  tok/s/gpu=21.5 |

## 大类耗时对比

| 算子大类 | h20_96gb | h20 | b300_sxm | mi355x | mi308x | gb300 | gb200 | h200_sxm | h100_sxm | b200_sxm | ascend_950pr | rtx5090 | h800_sxm | rtx_pro_5000 | l20 | ppu_m530 | ppu_m890l | rtx_pro_6000 | ppu_m890p | rtx4090 | rtx4090_48gb | 差值(vs h20_96gb) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GEMM | 10.984 ms | 11.009 ms | 4.313 ms | 4.313 ms | 8.828 ms | 4.311 ms | 4.294 ms | 9.544 ms | 13.216 ms | 4.293 ms | 15.604 ms | 13.916 ms | 13.216 ms | 18.442 ms | 47.409 ms | 10.936 ms | 8.015 ms | 15.632 ms | 8.028 ms | 40.636 ms | 40.636 ms | +0.026 ms | 1.00× |
| Attention | 19.243 ms | 33.355 ms | 44.051 ms | 44.051 ms | 38.704 ms | 42.079 ms | 26.957 ms | 28.491 ms | 17.271 ms | 25.642 ms | 32.874 ms | 5.844 ms | 17.271 ms | 27.395 ms | 6.089 ms | 21.916 ms | 27.846 ms | 32.936 ms | 40.222 ms | 5.219 ms | 5.218 ms | +14.112 ms | 1.73× |
| Elementwise / Norm | 0.648 ms | 0.699 ms | 0.737 ms | 0.737 ms | 0.718 ms | 0.730 ms | 0.676 ms | 0.681 ms | 0.641 ms | 0.671 ms | 0.697 ms | 0.600 ms | 0.641 ms | 0.677 ms | 0.601 ms | 0.658 ms | 0.679 ms | 0.697 ms | 0.723 ms | 0.598 ms | 0.598 ms | +0.051 ms | 1.08× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **485.8**,`h20` = **577.0**,后者高 **1.19×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TPOT?

| 算子大类 | `h20_96gb` ms(占比) | `h20` ms(占比) |
|---|---|---|
| Attention | 19.243  (62.3%) | 33.355  (74.0%) |
| GEMM | 10.984  (35.6%) | 11.009  (24.4%) |
| Elementwise / Norm | 0.648  (2.1%) | 0.699  (1.6%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **19.24 ms**,占 62%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 19.24 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`h20_96gb` 耗 **10.98 ms**,占 36%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 10.98 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**15**
- **全局 batch**(DP=1 × per-DP):**15**

### 在 max_bs=15 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 30.875 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 32.39 |
| **tokens/s/gpu(单卡吞吐)** | **485.8** |
| tokens/s(整集群 / 单 decode worker) | 485.8 |
| seq/s(请求速率) | 2.441 |
| seq/s/gpu | 2.4410 |

### 在 max_bs=15 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 58.96 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.22** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=15 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=15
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **30.875 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.875 ms |
| TPOT(decode 平均每 token) | 30.875 ms |
| tokens/s/gpu | 485.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.731 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.469 ms |
| MFU(Σ sol_math / 每步实测) | 21.80% |
| MBU(Σ sol_mem / 每步实测)  | 76.01% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 58.96 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.22** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19.243 | 62.3% | 8 |
| GEMM | 10.984 | 35.6% | 40 |
| Elementwise / Norm | 0.648 | 2.1% | 32 |
| **合计** | **30.875** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0122959` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0470156` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0470156` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.151779` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**26**
- **全局 batch**(DP=1 × per-DP):**26**

### 在 max_bs=26 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 45.063 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.19 |
| **tokens/s/gpu(单卡吞吐)** | **577.0** |
| tokens/s(整集群 / 单 decode worker) | 577.0 |
| seq/s(请求速率) | 2.899 |
| seq/s/gpu | 2.8990 |

### 在 max_bs=26 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 102.20 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **138.46** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=26 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=26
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **45.063 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 45.063 ms |
| TPOT(decode 平均每 token) | 45.063 ms |
| tokens/s/gpu | 577.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11.666 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 34.819 ms |
| MFU(Σ sol_math / 每步实测) | 25.89% |
| MBU(Σ sol_mem / 每步实测)  | 77.27% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 102.20 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **138.46** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 33.355 | 74.0% | 8 |
| GEMM | 11.009 | 24.4% | 40 |
| Elementwise / Norm | 0.699 | 1.6% | 32 |
| **合计** | **45.063** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0210753` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0781267` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0781267` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.230951` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**67**
- **全局 batch**(DP=1 × per-DP):**67**

### 在 max_bs=67 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.100 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.37 |
| **tokens/s/gpu(单卡吞吐)** | **1364.6** |
| tokens/s(整集群 / 单 decode worker) | 1364.6 |
| seq/s(请求速率) | 6.857 |
| seq/s/gpu | 6.8570 |

### 在 max_bs=67 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 263.35 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **286.90** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=67 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=67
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.100 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.101 ms |
| TPOT(decode 平均每 token) | 49.100 ms |
| tokens/s/gpu | 1364.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.367 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.793 ms |
| MFU(Σ sol_math / 每步实测) | 2.78% |
| MBU(Σ sol_mem / 每步实测)  | 76.97% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 263.35 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **286.90** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 44.051 | 89.7% | 8 |
| GEMM | 4.313 | 8.8% | 40 |
| Elementwise / Norm | 0.737 | 1.5% | 32 |
| **合计** | **49.101** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0276004` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.100047` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.100047` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.279167` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**67**
- **全局 batch**(DP=1 × per-DP):**67**

### 在 max_bs=67 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.100 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.37 |
| **tokens/s/gpu(单卡吞吐)** | **1364.6** |
| tokens/s(整集群 / 单 decode worker) | 1364.6 |
| seq/s(请求速率) | 6.857 |
| seq/s/gpu | 6.8570 |

### 在 max_bs=67 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 263.35 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **286.90** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=67 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=67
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.100 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.101 ms |
| TPOT(decode 平均每 token) | 49.100 ms |
| tokens/s/gpu | 1364.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.353 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.793 ms |
| MFU(Σ sol_math / 每步实测) | 2.75% |
| MBU(Σ sol_mem / 每步实测)  | 76.97% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 263.35 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **286.90** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 44.051 | 89.7% | 8 |
| GEMM | 4.313 | 8.8% | 40 |
| Elementwise / Norm | 0.737 | 1.5% | 32 |
| **合计** | **49.101** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0276004` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.100047` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.100047` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.279167` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**39**
- **全局 batch**(DP=1 × per-DP):**39**

### 在 max_bs=39 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.249 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.73 |
| **tokens/s/gpu(单卡吞吐)** | **808.3** |
| tokens/s(整集群 / 单 decode worker) | 808.3 |
| seq/s(请求速率) | 4.062 |
| seq/s/gpu | 4.0620 |

### 在 max_bs=39 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 153.30 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **189.56** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=39 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=39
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **48.249 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.250 ms |
| TPOT(decode 平均每 token) | 48.249 ms |
| tokens/s/gpu | 808.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12.758 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.313 ms |
| MFU(Σ sol_math / 每步实测) | 26.44% |
| MBU(Σ sol_mem / 每步实测)  | 77.33% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 153.30 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **189.56** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 38.704 | 80.2% | 8 |
| GEMM | 8.828 | 18.3% | 40 |
| Elementwise / Norm | 0.718 | 1.5% | 32 |
| **合计** | **48.250** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0243524` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0892584` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0892584` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.256131` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**64**
- **全局 batch**(DP=1 × per-DP):**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.119 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.22 |
| **tokens/s/gpu(单卡吞吐)** | **1358.3** |
| tokens/s(整集群 / 单 decode worker) | 1358.3 |
| seq/s(请求速率) | 6.826 |
| seq/s/gpu | 6.8260 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 251.56 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **275.11** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=64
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **47.119 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.119 ms |
| TPOT(decode 平均每 token) | 47.119 ms |
| tokens/s/gpu | 1358.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.167 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.208 ms |
| MFU(Σ sol_math / 每步实测) | 2.48% |
| MBU(Σ sol_mem / 每步实测)  | 76.84% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 251.56 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **275.11** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 42.079 | 89.3% | 8 |
| GEMM | 4.311 | 9.1% | 40 |
| Elementwise / Norm | 0.730 | 1.5% | 32 |
| **合计** | **47.119** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0264054` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0961051` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0961051` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.270899` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**41**
- **全局 batch**(DP=1 × per-DP):**41**

### 在 max_bs=41 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 31.926 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 31.32 |
| **tokens/s/gpu(单卡吞吐)** | **1284.2** |
| tokens/s(整集群 / 单 decode worker) | 1284.2 |
| seq/s(请求速率) | 6.453 |
| seq/s/gpu | 6.4530 |

### 在 max_bs=41 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 161.16 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **184.70** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=41 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=41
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **31.926 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 31.927 ms |
| TPOT(decode 平均每 token) | 31.926 ms |
| tokens/s/gpu | 1284.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.833 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.054 ms |
| MFU(Σ sol_math / 每步实测) | 2.61% |
| MBU(Σ sol_mem / 每步实测)  | 75.34% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 161.16 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **184.70** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 26.957 | 84.4% | 8 |
| GEMM | 4.294 | 13.5% | 40 |
| Elementwise / Norm | 0.676 | 2.1% | 32 |
| **合计** | **31.927** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.017119` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0643453` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0643453` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.19759` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**26**
- **全局 batch**(DP=1 × per-DP):**26**

### 在 max_bs=26 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 38.715 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 25.83 |
| **tokens/s/gpu(单卡吞吐)** | **671.6** |
| tokens/s(整集群 / 单 decode worker) | 671.6 |
| seq/s(请求速率) | 3.375 |
| seq/s/gpu | 3.3750 |

### 在 max_bs=26 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 102.20 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **138.46** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=26 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=26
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **38.715 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 38.716 ms |
| TPOT(decode 平均每 token) | 38.715 ms |
| tokens/s/gpu | 671.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.746 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.741 ms |
| MFU(Σ sol_math / 每步实测) | 4.51% |
| MBU(Σ sol_mem / 每步实测)  | 76.82% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 102.20 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **138.46** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 28.491 | 73.6% | 8 |
| GEMM | 9.544 | 24.7% | 40 |
| Elementwise / Norm | 0.681 | 1.8% | 32 |
| **合计** | **38.716** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0180712` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0676973` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0676973` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.205941` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**11**
- **全局 batch**(DP=1 × per-DP):**11**

### 在 max_bs=11 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 31.128 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 32.13 |
| **tokens/s/gpu(单卡吞吐)** | **353.4** |
| tokens/s(整集群 / 单 decode worker) | 353.4 |
| seq/s(请求速率) | 1.776 |
| seq/s/gpu | 1.7760 |

### 在 max_bs=11 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 43.24 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.50** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=11 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=11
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **31.128 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 31.128 ms |
| TPOT(decode 平均每 token) | 31.128 ms |
| tokens/s/gpu | 353.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.739 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.671 ms |
| MFU(Σ sol_math / 每步实测) | 2.37% |
| MBU(Σ sol_mem / 每步实测)  | 76.04% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 43.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.50** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17.271 | 55.5% | 8 |
| GEMM | 13.216 | 42.5% | 40 |
| Elementwise / Norm | 0.641 | 2.1% | 32 |
| **合计** | **31.128** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0110531` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0424528` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0424528` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.138925` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**39**
- **全局 batch**(DP=1 × per-DP):**39**

### 在 max_bs=39 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 30.605 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 32.67 |
| **tokens/s/gpu(单卡吞吐)** | **1274.3** |
| tokens/s(整集群 / 单 decode worker) | 1274.3 |
| seq/s(请求速率) | 6.403 |
| seq/s/gpu | 6.4030 |

### 在 max_bs=39 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 153.30 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **176.84** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=39 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=39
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **30.605 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.606 ms |
| TPOT(decode 平均每 token) | 30.605 ms |
| tokens/s/gpu | 1274.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.881 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.997 ms |
| MFU(Σ sol_math / 每步实测) | 2.88% |
| MBU(Σ sol_mem / 每步实测)  | 75.14% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 153.30 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **176.84** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 25.642 | 83.8% | 8 |
| GEMM | 4.293 | 14.0% | 40 |
| Elementwise / Norm | 0.671 | 2.2% | 32 |
| **合计** | **30.606** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0163009` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0614476` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0614476` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.190244` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**10**
- **全局 batch**(DP=1 × per-DP):**10**

### 在 max_bs=10 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.174 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.34 |
| **tokens/s/gpu(单卡吞吐)** | **203.4** |
| tokens/s(整集群 / 单 decode worker) | 203.4 |
| seq/s(请求速率) | 1.022 |
| seq/s/gpu | 1.0220 |

### 在 max_bs=10 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 39.31 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **62.85** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=10 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=10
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.174 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.175 ms |
| TPOT(decode 平均每 token) | 49.174 ms |
| tokens/s/gpu | 203.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.268 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.365 ms |
| MFU(Σ sol_math / 每步实测) | 2.58% |
| MBU(Σ sol_mem / 每步实测)  | 78.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 39.31 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **62.85** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 32.874 | 66.9% | 8 |
| GEMM | 15.604 | 31.7% | 40 |
| Elementwise / Norm | 0.697 | 1.4% | 32 |
| **合计** | **49.175** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0207792` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0771084` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0771084` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.228571` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**2**
- **全局 batch**(DP=1 × per-DP):**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 20.360 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 49.12 |
| **tokens/s/gpu(单卡吞吐)** | **98.2** |
| tokens/s(整集群 / 单 decode worker) | 98.2 |
| seq/s(请求速率) | 0.494 |
| seq/s/gpu | 0.4940 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 7.86 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **31.41** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=2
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **20.360 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 20.361 ms |
| TPOT(decode 平均每 token) | 20.360 ms |
| tokens/s/gpu | 98.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.242 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.313 ms |
| MFU(Σ sol_math / 每步实测) | 1.19% |
| MBU(Σ sol_mem / 每步实测)  | 75.21% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 7.86 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **31.41** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 13.916 | 68.3% | 40 |
| Attention | 5.844 | 28.7% | 8 |
| Elementwise / Norm | 0.600 | 2.9% | 32 |
| **合计** | **20.361** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0037747` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.014888` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.014888` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.053112` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**11**
- **全局 batch**(DP=1 × per-DP):**11**

### 在 max_bs=11 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 31.128 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 32.13 |
| **tokens/s/gpu(单卡吞吐)** | **353.4** |
| tokens/s(整集群 / 单 decode worker) | 353.4 |
| seq/s(请求速率) | 1.776 |
| seq/s/gpu | 1.7760 |

### 在 max_bs=11 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 43.24 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.50** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=11 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=11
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **31.128 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 31.128 ms |
| TPOT(decode 平均每 token) | 31.128 ms |
| tokens/s/gpu | 353.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.738 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.671 ms |
| MFU(Σ sol_math / 每步实测) | 2.37% |
| MBU(Σ sol_mem / 每步实测)  | 76.04% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 43.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.50** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17.271 | 55.5% | 8 |
| GEMM | 13.216 | 42.5% | 40 |
| Elementwise / Norm | 0.641 | 2.1% | 32 |
| **合计** | **31.128** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0110531` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0424528` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0424528` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.138925` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**7**
- **全局 batch**(DP=1 × per-DP):**7**

### 在 max_bs=7 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 46.513 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.50 |
| **tokens/s/gpu(单卡吞吐)** | **150.5** |
| tokens/s(整集群 / 单 decode worker) | 150.5 |
| seq/s(请求速率) | 0.756 |
| seq/s/gpu | 0.7560 |

### 在 max_bs=7 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 27.51 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **51.06** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=7 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=7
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **46.513 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 46.514 ms |
| TPOT(decode 平均每 token) | 46.513 ms |
| tokens/s/gpu | 150.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.296 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.236 ms |
| MFU(Σ sol_math / 每步实测) | 2.79% |
| MBU(Σ sol_mem / 每步实测)  | 77.90% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 27.51 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **51.06** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.395 | 58.9% | 8 |
| GEMM | 18.442 | 39.6% | 40 |
| Elementwise / Norm | 0.677 | 1.5% | 32 |
| **合计** | **46.514** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0173913` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0653061` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0653061` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.2` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **54.097 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 54.099 ms |
| TPOT(decode 平均每 token) | 54.097 ms |
| tokens/s/gpu | 18.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.278 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 42.816 ms |
| MFU(Σ sol_math / 每步实测) | 0.51% |
| MBU(Σ sol_mem / 每步实测)  | 79.14% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 3.93 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **40.19** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 47.409 | 87.6% | 35 |
| Attention | 6.089 | 11.3% | 7 |
| Elementwise / Norm | 0.601 | 1.1% | 28 |
| **合计** | **54.099** | 100.0% | 70 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0039312` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0154964` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0154964` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0551724` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**10**
- **全局 batch**(DP=1 × per-DP):**10**

### 在 max_bs=10 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 33.509 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 29.84 |
| **tokens/s/gpu(单卡吞吐)** | **298.4** |
| tokens/s(整集群 / 单 decode worker) | 298.4 |
| seq/s(请求速率) | 1.500 |
| seq/s/gpu | 1.5000 |

### 在 max_bs=10 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 39.31 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **62.85** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=10 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=10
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **33.509 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 33.509 ms |
| TPOT(decode 平均每 token) | 33.509 ms |
| tokens/s/gpu | 298.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.069 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 25.576 ms |
| MFU(Σ sol_math / 每步实测) | 6.18% |
| MBU(Σ sol_mem / 每步实测)  | 76.33% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 39.31 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **62.85** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 21.916 | 65.4% | 8 |
| GEMM | 10.936 | 32.6% | 40 |
| Elementwise / Norm | 0.658 | 2.0% | 32 |
| **合计** | **33.509** | 100.0% | 80 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0139738` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.053112` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.053112` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.168421` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**18**
- **全局 batch**(DP=1 × per-DP):**18**

### 在 max_bs=18 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 36.540 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 27.37 |
| **tokens/s/gpu(单卡吞吐)** | **492.6** |
| tokens/s(整集群 / 单 decode worker) | 492.6 |
| seq/s(请求速率) | 2.475 |
| seq/s/gpu | 2.4750 |

### 在 max_bs=18 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 70.75 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.30** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=18 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=18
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **36.540 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 36.540 ms |
| TPOT(decode 平均每 token) | 36.540 ms |
| tokens/s/gpu | 492.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.388 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.001 ms |
| MFU(Σ sol_math / 每步实测) | 6.53% |
| MBU(Σ sol_mem / 每步实测)  | 76.63% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 70.75 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.30** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.846 | 76.2% | 8 |
| GEMM | 8.015 | 21.9% | 40 |
| Elementwise / Norm | 0.679 | 1.9% | 32 |
| **合计** | **36.540** | 100.0% | 80 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0176714` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0662926` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0662926` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.20246` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**10**
- **全局 batch**(DP=1 × per-DP):**10**

### 在 max_bs=10 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.264 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.30 |
| **tokens/s/gpu(单卡吞吐)** | **203.0** |
| tokens/s(整集群 / 单 decode worker) | 203.0 |
| seq/s(请求速率) | 1.020 |
| seq/s/gpu | 1.0200 |

### 在 max_bs=10 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 39.31 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **62.85** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=10 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=10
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.264 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.265 ms |
| TPOT(decode 平均每 token) | 49.264 ms |
| tokens/s/gpu | 203.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.018 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.437 ms |
| MFU(Σ sol_math / 每步实测) | 2.07% |
| MBU(Σ sol_mem / 每步实测)  | 78.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 39.31 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **62.85** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 32.936 | 66.9% | 8 |
| GEMM | 15.632 | 31.7% | 40 |
| Elementwise / Norm | 0.697 | 1.4% | 32 |
| **合计** | **49.265** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0208172` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0772393` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0772393` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.228878` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**26**
- **全局 batch**(DP=1 × per-DP):**26**

### 在 max_bs=26 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.973 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.42 |
| **tokens/s/gpu(单卡吞吐)** | **530.9** |
| tokens/s(整集群 / 单 decode worker) | 530.9 |
| seq/s(请求速率) | 2.668 |
| seq/s/gpu | 2.6680 |

### 在 max_bs=26 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 102.20 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **125.74** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=26 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=26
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **48.973 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.974 ms |
| TPOT(decode 平均每 token) | 48.973 ms |
| tokens/s/gpu | 530.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.183 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.948 ms |
| MFU(Σ sol_math / 每步实测) | 6.50% |
| MBU(Σ sol_mem / 每步实测)  | 77.49% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 102.20 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **125.74** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 40.222 | 82.1% | 8 |
| GEMM | 8.028 | 16.4% | 40 |
| Elementwise / Norm | 0.723 | 1.5% | 32 |
| **合计** | **48.974** | 100.0% | 80 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0252772` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0923547` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0923547` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.262875` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **46.452 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 46.454 ms |
| TPOT(decode 平均每 token) | 46.452 ms |
| tokens/s/gpu | 21.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.201 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.700 ms |
| MFU(Σ sol_math / 每步实测) | 0.43% |
| MBU(Σ sol_mem / 每步实测)  | 79.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 3.93 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **40.19** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 40.636 | 87.5% | 35 |
| Attention | 5.219 | 11.2% | 7 |
| Elementwise / Norm | 0.598 | 1.3% | 28 |
| **合计** | **46.454** | 100.0% | 70 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00337197` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0133195` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0133195` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0477612` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 46.452 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.53 |
| **tokens/s/gpu(单卡吞吐)** | **21.5** |
| tokens/s(整集群 / 单 decode worker) | 21.5 |
| seq/s(请求速率) | 0.108 |
| seq/s/gpu | 0.1080 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 3.93 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **40.19** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **46.452 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 46.452 ms |
| TPOT(decode 平均每 token) | 46.452 ms |
| tokens/s/gpu | 21.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.201 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.699 ms |
| MFU(Σ sol_math / 每步实测) | 0.43% |
| MBU(Σ sol_mem / 每步实测)  | 79.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 3.93 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **40.19** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 40.636 | 87.5% | 40 |
| Attention | 5.218 | 11.2% | 8 |
| Elementwise / Norm | 0.598 | 1.3% | 32 |
| **合计** | **46.452** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00337197` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0133195` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0133195` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0477612` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | b200_sxm | h20 | gb300 | b300_sxm | h20_96gb | gb200 | h200_sxm | mi308x | h800_sxm | h100_sxm | rtx5090 | mi355x | ppu_m890l | rtx4090 | ppu_m530 | l20 | rtx_pro_6000 | rtx_pro_5000 | ascend_950pr | ppu_m890p | rtx4090_48gb | 对比(vs b200_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 180 GiB | 141 GiB | 278 GiB | 288 GiB | 96 GiB | 185 GiB | 141 GiB | 192 GiB | 80 GiB | 80 GiB | 32 GiB | 288 GiB | 96 GiB | 24 GiB | 64 GiB | 48 GiB | 96 GiB | 72 GiB | 128 GiB | 144 GiB | 48 GiB | h20=0.78×, gb300=1.54×, b300_sxm=1.60×, h20_96gb=0.53×, gb200=1.03×, h200_sxm=0.78×, mi308x=1.07×, h800_sxm=0.44×, h100_sxm=0.44×, rtx5090=0.18×, mi355x=1.60×, ppu_m890l=0.53×, rtx4090=0.13×, ppu_m530=0.36×, l20=0.27×, rtx_pro_6000=0.53×, rtx_pro_5000=0.40×, ascend_950pr=0.71×, ppu_m890p=0.80×, rtx4090_48gb=0.27× |
| HBM 带宽 | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 4.8 TB/s | 5.3 TB/s | 3.4 TB/s | 3.4 TB/s | 1.8 TB/s | 8.0 TB/s | 3.4 TB/s | 1.0 TB/s | 2.4 TB/s | 0.9 TB/s | 1.6 TB/s | 1.3 TB/s | 1.6 TB/s | 3.4 TB/s | 1.0 TB/s | h20=0.51×, gb300=1.00×, b300_sxm=1.00×, h20_96gb=0.51×, gb200=1.00×, h200_sxm=0.60×, mi308x=0.66×, h800_sxm=0.42×, h100_sxm=0.42×, rtx5090=0.23×, mi355x=1.00×, ppu_m890l=0.42×, rtx4090=0.13×, ppu_m530=0.30×, l20=0.11×, rtx_pro_6000=0.20×, rtx_pro_5000=0.17×, ascend_950pr=0.20×, ppu_m890p=0.42×, rtx4090_48gb=0.13× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 203 TFLOPS | 989 TFLOPS | 989 TFLOPS | 419 TFLOPS | 2517 TFLOPS | 383 TFLOPS | 330 TFLOPS | 246 TFLOPS | 239 TFLOPS | 468 TFLOPS | 274 TFLOPS | 425 TFLOPS | 415 TFLOPS | 330 TFLOPS | h20=0.07×, gb300=1.11×, b300_sxm=1.00×, h20_96gb=0.07×, gb200=1.11×, h200_sxm=0.44×, mi308x=0.09×, h800_sxm=0.44×, h100_sxm=0.44×, rtx5090=0.19×, mi355x=1.12×, ppu_m890l=0.17×, rtx4090=0.15×, ppu_m530=0.11×, l20=0.11×, rtx_pro_6000=0.21×, rtx_pro_5000=0.12×, ascend_950pr=0.19×, ppu_m890p=0.18×, rtx4090_48gb=0.15× |
| FP8 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 406 TFLOPS | 1979 TFLOPS | 1978 TFLOPS | 838 TFLOPS | 5033 TFLOPS | 766 TFLOPS | 661 TFLOPS | 491 TFLOPS | 478 TFLOPS | 1000 TFLOPS | 549 TFLOPS | 800 TFLOPS | 830 TFLOPS | 661 TFLOPS | h20=0.07×, gb300=1.11×, b300_sxm=1.00×, h20_96gb=0.07×, gb200=1.11×, h200_sxm=0.44×, mi308x=0.09×, h800_sxm=0.44×, h100_sxm=0.44×, rtx5090=0.19×, mi355x=1.12×, ppu_m890l=0.17×, rtx4090=0.15×, ppu_m530=0.11×, l20=0.11×, rtx_pro_6000=0.22×, rtx_pro_5000=0.12×, ascend_950pr=0.18×, ppu_m890p=0.18×, rtx4090_48gb=0.15× |
| FP4 TFLOPS | 9000 TFLOPS | — | 15000 TFLOPS | 13125 TFLOPS | — | 10000 TFLOPS | — | — | — | — | 1678 TFLOPS | 10066 TFLOPS | 1532 TFLOPS | — | 982 TFLOPS | — | 2000 TFLOPS | 1098 TFLOPS | 1600 TFLOPS | 1660 TFLOPS | — | h20=—, gb300=1.67×, b300_sxm=1.46×, h20_96gb=—, gb200=1.11×, h200_sxm=—, mi308x=—, h800_sxm=—, h100_sxm=—, rtx5090=0.19×, mi355x=1.12×, ppu_m890l=0.17×, rtx4090=—, ppu_m530=0.11×, l20=—, rtx_pro_6000=0.22×, rtx_pro_5000=0.12×, ascend_950pr=0.18×, ppu_m890p=0.18×, rtx4090_48gb=— |
| TDP | 1000 W | 400 W | 1400 W | 1400 W | 500 W | 1200 W | 700 W | 650 W | 700 W | 700 W | 575 W | 750 W | 850 W | 450 W | 450 W | 275 W | 600 W | 250 W | 600 W | 1000 W | 450 W | h20=0.40×, gb300=1.40×, b300_sxm=1.40×, h20_96gb=0.50×, gb200=1.20×, h200_sxm=0.70×, mi308x=0.65×, h800_sxm=0.70×, h100_sxm=0.70×, rtx5090=0.57×, mi355x=0.75×, ppu_m890l=0.85×, rtx4090=0.45×, ppu_m530=0.45×, l20=0.28×, rtx_pro_6000=0.60×, rtx_pro_5000=0.25×, ascend_950pr=0.60×, ppu_m890p=1.00×, rtx4090_48gb=0.45× |
| SM 架构版本 | 100 | 90 | 103 | 103 | 90 | 100 | 90 | 0 | 90 | 90 | 100 | 0 | 0 | 89 | 0 | 89 | 100 | 100 | 0 | 0 | 89 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 64 | 8 | 8 | 8 | 4 | 64 | 8 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 448 GB/s | 200 GB/s | 450 GB/s | 48 GB/s | 538 GB/s | 800 GB/s | 28 GB/s | 400 GB/s | 25 GB/s | 48 GB/s | 48 GB/s | 150 GB/s | 800 GB/s | 28 GB/s | h20=0.50×, gb300=1.00×, b300_sxm=1.00×, h20_96gb=0.50×, gb200=1.00×, h200_sxm=0.50×, mi308x=0.50×, h800_sxm=0.22×, h100_sxm=0.50×, rtx5090=0.05×, mi355x=0.60×, ppu_m890l=0.89×, rtx4090=0.03×, ppu_m530=0.44×, l20=0.03×, rtx_pro_6000=0.05×, rtx_pro_5000=0.05×, ascend_950pr=0.17×, ppu_m890p=0.89×, rtx4090_48gb=0.03× |
| 节点间单 GPU 带宽 | 100 GB/s | 50 GB/s | 900 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | h20=0.50×, gb300=9.00×, b300_sxm=1.00×, h20_96gb=0.50×, gb200=9.00×, h200_sxm=0.50×, mi308x=0.50×, h800_sxm=0.50×, h100_sxm=0.50×, rtx5090=0.50×, mi355x=0.50×, ppu_m890l=8.00×, rtx4090=0.50×, ppu_m530=4.00×, l20=0.50×, rtx_pro_6000=0.50×, rtx_pro_5000=0.50×, ascend_950pr=0.50×, ppu_m890p=8.00×, rtx4090_48gb=0.50× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | pcie | fullmesh | icn_switch | pcie | icn_switch | pcie | pcie | pcie | fullmesh | icn_switch | pcie | — |
| PCIe 带宽 | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | h20=0.50×, gb300=0.50×, b300_sxm=1.00×, h20_96gb=0.50×, gb200=0.50×, h200_sxm=0.50×, mi308x=0.50×, h800_sxm=0.50×, h100_sxm=0.50×, rtx5090=0.50×, mi355x=0.50×, ppu_m890l=1.00×, rtx4090=0.25×, ppu_m530=1.00×, l20=0.25×, rtx_pro_6000=0.50×, rtx_pro_5000=0.50×, ascend_950pr=0.50×, ppu_m890p=1.00×, rtx4090_48gb=0.25× |

## 端到端对比

| 指标 | b200_sxm | h20 | gb300 | b300_sxm | h20_96gb | gb200 | h200_sxm | mi308x | h800_sxm | h100_sxm | rtx5090 | mi355x | ppu_m890l | rtx4090 | ppu_m530 | l20 | rtx_pro_6000 | rtx_pro_5000 | ascend_950pr | ppu_m890p | rtx4090_48gb | 对比(vs b200_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **19** | **13** | **32** | **33** | **7** | **20** | **13** | **19** | **5** | **5** | **1** | **33** | **9** | **1** | **5** | **1** | **5** | **3** | **5** | **13** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 19 | 13 | 32 | 33 | 7 | 20 | 13 | 19 | 5 | 5 | 1 | 33 | 9 | 1 | 5 | 1 | 5 | 3 | 5 | 13 | 1 | — |
| 单 decode step 延时(= TPOT) | 29.847 ms | 44.919 ms | 46.953 ms | 48.269 ms | 29.507 ms | 31.163 ms | 38.592 ms | 47.019 ms | 29.482 ms | 29.482 ms | 20.338 ms | 48.269 ms | 36.430 ms | 51.653 ms | 33.423 ms | 60.165 ms | 49.135 ms | 42.489 ms | 49.045 ms | 48.815 ms | 51.653 ms | h20=1.50×, gb300=1.57×, b300_sxm=1.62×, h20_96gb=0.99×, gb200=1.04×, h200_sxm=1.29×, mi308x=1.58×, h800_sxm=0.99×, h100_sxm=0.99×, rtx5090=0.68×, mi355x=1.62×, ppu_m890l=1.22×, rtx4090=1.73×, ppu_m530=1.12×, l20=2.02×, rtx_pro_6000=1.65×, rtx_pro_5000=1.42×, ascend_950pr=1.64×, ppu_m890p=1.64×, rtx4090_48gb=1.73×  (越低越好) |
| tokens/s/gpu | 636.588 | 289.412 | 681.530 | 683.668 | 237.230 | 641.796 | 336.853 | 404.093 | 169.598 | 169.598 | 49.170 | 683.668 | 247.048 | 19.360 | 149.597 | 16.621 | 101.761 | 70.606 | 101.947 | 266.311 | 19.360 | h20=0.45×, gb300=1.07×, b300_sxm=1.07×, h20_96gb=0.37×, gb200=1.01×, h200_sxm=0.53×, mi308x=0.63×, h800_sxm=0.27×, h100_sxm=0.27×, rtx5090=0.08×, mi355x=1.07×, ppu_m890l=0.39×, rtx4090=0.03×, ppu_m530=0.23×, l20=0.03×, rtx_pro_6000=0.16×, rtx_pro_5000=0.11×, ascend_950pr=0.16×, ppu_m890p=0.42×, rtx4090_48gb=0.03×  (越高越好) |
| Σ sol_math(SDK 口径) | 0.712 ms | 8.780 ms | 1.013 ms | 1.165 ms | 4.728 ms | 0.675 ms | 1.314 ms | 9.356 ms | 0.505 ms | 0.505 ms | 0.201 ms | 1.106 ms | 1.982 ms | 0.302 ms | 1.718 ms | 0.418 ms | 0.845 ms | 0.922 ms | 1.053 ms | 2.643 ms | 0.302 ms | h20=12.33×, gb300=1.42×, b300_sxm=1.64×, h20_96gb=6.64×, gb200=0.95×, h200_sxm=1.84×, mi308x=13.13×, h800_sxm=0.71×, h100_sxm=0.71×, rtx5090=0.28×, mi355x=1.55×, ppu_m890l=2.78×, rtx4090=0.42×, ppu_m530=2.41×, l20=0.59×, rtx_pro_6000=1.19×, rtx_pro_5000=1.29×, ascend_950pr=1.48×, ppu_m890p=3.71×, rtx4090_48gb=0.42×  (越低越好) |
| Σ sol_mem(SDK 口径) | 22.390 ms | 34.704 ms | 36.076 ms | 37.128 ms | 22.375 ms | 23.443 ms | 29.643 ms | 36.384 ms | 22.354 ms | 22.354 ms | 15.295 ms | 37.128 ms | 27.913 ms | 40.861 ms | 25.507 ms | 47.671 ms | 38.333 ms | 33.017 ms | 38.261 ms | 37.821 ms | 40.861 ms | h20=1.55×, gb300=1.61×, b300_sxm=1.66×, h20_96gb=1.00×, gb200=1.05×, h200_sxm=1.32×, mi308x=1.62×, h800_sxm=1.00×, h100_sxm=1.00×, rtx5090=0.68×, mi355x=1.66×, ppu_m890l=1.25×, rtx4090=1.82×, ppu_m530=1.14×, l20=2.13×, rtx_pro_6000=1.71×, rtx_pro_5000=1.47×, ascend_950pr=1.71×, ppu_m890p=1.69×, rtx4090_48gb=1.82×  (越低越好) |
| MFU | 2.39 % | 19.55 % | 2.16 % | 2.41 % | 16.02 % | 2.17 % | 3.40 % | 19.90 % | 1.71 % | 1.71 % | 0.99 % | 2.29 % | 5.44 % | 0.59 % | 5.14 % | 0.70 % | 1.72 % | 2.17 % | 2.15 % | 5.41 % | 0.59 % | h20=8.19×, gb300=0.90×, b300_sxm=1.01×, h20_96gb=6.71×, gb200=0.91×, h200_sxm=1.43×, mi308x=8.34×, h800_sxm=0.72×, h100_sxm=0.72×, rtx5090=0.41×, mi355x=0.96×, ppu_m890l=2.28×, rtx4090=0.25×, ppu_m530=2.15×, l20=0.29×, rtx_pro_6000=0.72×, rtx_pro_5000=0.91×, ascend_950pr=0.90×, ppu_m890p=2.27×, rtx4090_48gb=0.25×  (越高越好) |
| MBU | 75.02 % | 77.26 % | 76.83 % | 76.92 % | 75.83 % | 75.23 % | 76.81 % | 77.38 % | 75.82 % | 75.82 % | 75.20 % | 76.92 % | 76.62 % | 79.10 % | 76.32 % | 79.23 % | 78.02 % | 77.70 % | 78.01 % | 77.48 % | 79.10 % | h20=1.03×, gb300=1.02×, b300_sxm=1.03×, h20_96gb=1.01×, gb200=1.00×, h200_sxm=1.02×, mi308x=1.03×, h800_sxm=1.01×, h100_sxm=1.01×, rtx5090=1.00×, mi355x=1.03×, ppu_m890l=1.02×, rtx4090=1.05×, ppu_m530=1.02×, l20=1.06×, rtx_pro_6000=1.04×, rtx_pro_5000=1.04×, ascend_950pr=1.04×, ppu_m890p=1.03×, rtx4090_48gb=1.05×  (越高越好) |
| 显存合计 / 容量 | 172.4 / 180 GiB (✅) | 138.1 / 141 GiB (✅) | 274.3 / 278 GiB (✅) | 282.2 / 288 GiB (✅) | 91.1 / 96 GiB (✅) | 180.3 / 185 GiB (✅) | 138.1 / 141 GiB (✅) | 185.2 / 192 GiB (✅) | 75.4 / 80 GiB (✅) | 75.4 / 80 GiB (✅) | 31.4 / 32 GiB (✅) | 282.2 / 288 GiB (✅) | 94.1 / 96 GiB (✅) | 44.1 / 24 GiB (❌ OOM) | 62.7 / 64 GiB (✅) | 44.1 / 48 GiB (✅) | 62.7 / 96 GiB (✅) | 47.1 / 72 GiB (✅) | 62.7 / 128 GiB (✅) | 125.4 / 144 GiB (✅) | 44.1 / 48 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | b200_sxm | h20 | gb300 | b300_sxm | h20_96gb | gb200 | h200_sxm | mi308x | h800_sxm | h100_sxm | rtx5090 | mi355x | ppu_m890l | rtx4090 | ppu_m530 | l20 | rtx_pro_6000 | rtx_pro_5000 | ascend_950pr | ppu_m890p | rtx4090_48gb |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=19  TPOT=29.85ms  tok/s/gpu=636.6 | max_bs=13  TPOT=44.92ms  tok/s/gpu=289.4 | max_bs=32  TPOT=46.95ms  tok/s/gpu=681.5 | max_bs=33  TPOT=48.27ms  tok/s/gpu=683.7 | max_bs=7  TPOT=29.51ms  tok/s/gpu=237.2 | max_bs=20  TPOT=31.16ms  tok/s/gpu=641.8 | max_bs=13  TPOT=38.59ms  tok/s/gpu=336.9 | max_bs=19  TPOT=47.02ms  tok/s/gpu=404.1 | max_bs=5  TPOT=29.48ms  tok/s/gpu=169.6 | max_bs=5  TPOT=29.48ms  tok/s/gpu=169.6 | max_bs=1  TPOT=20.34ms  tok/s/gpu=49.2 | max_bs=33  TPOT=48.27ms  tok/s/gpu=683.7 | max_bs=9  TPOT=36.43ms  tok/s/gpu=247.0 | — | max_bs=5  TPOT=33.42ms  tok/s/gpu=149.6 | — | max_bs=5  TPOT=49.13ms  tok/s/gpu=101.8 | max_bs=3  TPOT=42.49ms  tok/s/gpu=70.6 | max_bs=5  TPOT=49.05ms  tok/s/gpu=101.9 | max_bs=13  TPOT=48.81ms  tok/s/gpu=266.3 | — |

## 大类耗时对比

| 算子大类 | b200_sxm | h20 | gb300 | b300_sxm | h20_96gb | gb200 | h200_sxm | mi308x | h800_sxm | h100_sxm | rtx5090 | mi355x | ppu_m890l | rtx4090 | ppu_m530 | l20 | rtx_pro_6000 | rtx_pro_5000 | ascend_950pr | ppu_m890p | rtx4090_48gb | 差值(vs b200_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GEMM | 4.279 ms | 10.979 ms | 4.288 ms | 4.289 ms | 10.965 ms | 4.280 ms | 9.518 ms | 8.721 ms | 13.199 ms | 13.199 ms | 13.913 ms | 4.289 ms | 8.000 ms | 40.636 ms | 10.924 ms | 47.409 ms | 15.614 ms | 18.425 ms | 15.586 ms | 8.007 ms | 40.636 ms | +6.700 ms | 2.57× |
| Attention | 24.944 ms | 33.301 ms | 42.011 ms | 43.324 ms | 17.931 ms | 26.257 ms | 28.445 ms | 37.651 ms | 15.676 ms | 15.676 ms | 5.835 ms | 43.324 ms | 27.801 ms | 10.421 ms | 21.881 ms | 12.158 ms | 32.883 ms | 23.444 ms | 32.821 ms | 40.157 ms | 10.421 ms | +8.357 ms | 1.34× |
| Elementwise / Norm | 0.624 ms | 0.639 ms | 0.654 ms | 0.657 ms | 0.611 ms | 0.626 ms | 0.630 ms | 0.647 ms | 0.607 ms | 0.607 ms | 0.589 ms | 0.657 ms | 0.629 ms | 0.598 ms | 0.618 ms | 0.601 ms | 0.638 ms | 0.621 ms | 0.638 ms | 0.651 ms | 0.598 ms | +0.015 ms | 1.02× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **289.4**,`b200_sxm` = **636.6**,后者高 **2.20×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| Attention | 33.301  (74.1%) | 24.944  (83.6%) |
| GEMM | 10.979  (24.4%) | 4.279  (14.3%) |
| Elementwise / Norm | 0.639  (1.4%) | 0.624  (2.1%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **33.30 ms**,占 74%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 8.000e+12,`b200_sxm` = 4.100e+12(差 **0.51×**)。  若 `h20` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 64.98 ms(省 -31.68 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **10.98 ms**,占 24%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 8.000e+12,`b200_sxm` = 4.100e+12(差 **0.51×**)。  若 `h20` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 21.42 ms(省 -10.44 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**19**
- **全局 batch**(DP=1 × per-DP):**19**

### 在 max_bs=19 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 29.847 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 33.51 |
| **tokens/s/gpu(单卡吞吐)** | **636.6** |
| tokens/s(整集群 / 单 decode worker) | 636.6 |
| seq/s(请求速率) | 3.199 |
| seq/s/gpu | 3.1990 |

### 在 max_bs=19 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 148.90 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **172.45** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=19 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=19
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **29.847 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 29.847 ms |
| TPOT(decode 平均每 token) | 29.847 ms |
| tokens/s/gpu | 636.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.712 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.390 ms |
| MFU(Σ sol_math / 每步实测) | 2.39% |
| MBU(Σ sol_mem / 每步实测)  | 75.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 148.90 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **172.45** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 24.944 | 83.6% | 8 |
| GEMM | 4.279 | 14.3% | 40 |
| Elementwise / Norm | 0.624 | 2.1% | 32 |
| **合计** | **29.847** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00802534` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0311635` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0311635` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.105556` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**13**
- **全局 batch**(DP=1 × per-DP):**13**

### 在 max_bs=13 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 44.919 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.26 |
| **tokens/s/gpu(单卡吞吐)** | **289.4** |
| tokens/s(整集群 / 单 decode worker) | 289.4 |
| seq/s(请求速率) | 1.454 |
| seq/s/gpu | 1.4540 |

### 在 max_bs=13 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 101.88 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **138.14** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=13 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=13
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **44.919 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 44.919 ms |
| TPOT(decode 平均每 token) | 44.919 ms |
| tokens/s/gpu | 289.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8.780 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 34.704 ms |
| MFU(Σ sol_math / 每步实测) | 19.55% |
| MBU(Σ sol_mem / 每步实测)  | 77.26% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 101.88 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **138.14** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 33.301 | 74.1% | 8 |
| GEMM | 10.979 | 24.4% | 40 |
| Elementwise / Norm | 0.639 | 1.4% | 32 |
| **合计** | **44.919** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0106783` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0410687` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0410687` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.134955` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**32**
- **全局 batch**(DP=1 × per-DP):**32**

### 在 max_bs=32 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 46.953 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.30 |
| **tokens/s/gpu(单卡吞吐)** | **681.5** |
| tokens/s(整集群 / 单 decode worker) | 681.5 |
| seq/s(请求速率) | 3.425 |
| seq/s/gpu | 3.4250 |

### 在 max_bs=32 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 250.78 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **274.33** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=32 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=32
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **46.953 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 46.953 ms |
| TPOT(decode 平均每 token) | 46.953 ms |
| tokens/s/gpu | 681.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.013 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.076 ms |
| MFU(Σ sol_math / 每步实测) | 2.16% |
| MBU(Σ sol_mem / 每步实测)  | 76.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 250.78 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **274.33** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 42.011 | 89.5% | 8 |
| GEMM | 4.288 | 9.1% | 40 |
| Elementwise / Norm | 0.654 | 1.4% | 32 |
| **合计** | **46.953** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0134242` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0511233` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0511233` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.163057` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**33**
- **全局 batch**(DP=1 × per-DP):**33**

### 在 max_bs=33 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.269 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.72 |
| **tokens/s/gpu(单卡吞吐)** | **683.7** |
| tokens/s(整集群 / 单 decode worker) | 683.7 |
| seq/s(请求速率) | 3.436 |
| seq/s/gpu | 3.4360 |

### 在 max_bs=33 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 258.62 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **282.16** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=33 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=33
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **48.269 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.269 ms |
| TPOT(decode 平均每 token) | 48.269 ms |
| tokens/s/gpu | 683.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.165 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.128 ms |
| MFU(Σ sol_math / 每步实测) | 2.41% |
| MBU(Σ sol_mem / 每步实测)  | 76.92% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 258.62 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **282.16** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 43.324 | 89.8% | 8 |
| GEMM | 4.289 | 8.9% | 40 |
| Elementwise / Norm | 0.657 | 1.4% | 32 |
| **合计** | **48.269** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0138365` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0526158` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0526158` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.167089` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**7**
- **全局 batch**(DP=1 × per-DP):**7**

### 在 max_bs=7 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 29.507 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 33.89 |
| **tokens/s/gpu(单卡吞吐)** | **237.2** |
| tokens/s(整集群 / 单 decode worker) | 237.2 |
| seq/s(请求速率) | 1.192 |
| seq/s/gpu | 1.1920 |

### 在 max_bs=7 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 54.86 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **91.12** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=7 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=7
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **29.507 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 29.507 ms |
| TPOT(decode 平均每 token) | 29.507 ms |
| tokens/s/gpu | 237.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.728 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.375 ms |
| MFU(Σ sol_math / 每步实测) | 16.02% |
| MBU(Σ sol_mem / 每步实测)  | 75.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 54.86 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **91.12** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17.931 | 60.8% | 8 |
| GEMM | 10.965 | 37.2% | 40 |
| Elementwise / Norm | 0.611 | 2.1% | 32 |
| **合计** | **29.507** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0057855` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0226506` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0226506` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0788039` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**20**
- **全局 batch**(DP=1 × per-DP):**20**

### 在 max_bs=20 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 31.163 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 32.09 |
| **tokens/s/gpu(单卡吞吐)** | **641.8** |
| tokens/s(整集群 / 单 decode worker) | 641.8 |
| seq/s(请求速率) | 3.225 |
| seq/s/gpu | 3.2250 |

### 在 max_bs=20 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 156.74 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **180.28** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=20 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=20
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **31.163 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 31.163 ms |
| TPOT(decode 平均每 token) | 31.163 ms |
| tokens/s/gpu | 641.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.675 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.443 ms |
| MFU(Σ sol_math / 每步实测) | 2.17% |
| MBU(Σ sol_mem / 每步实测)  | 75.23% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 156.74 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.28** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 26.257 | 84.3% | 8 |
| GEMM | 4.280 | 13.7% | 40 |
| Elementwise / Norm | 0.626 | 2.0% | 32 |
| **合计** | **31.163** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00844327` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0327366` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0327366` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.110345` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**13**
- **全局 batch**(DP=1 × per-DP):**13**

### 在 max_bs=13 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 38.592 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 25.91 |
| **tokens/s/gpu(单卡吞吐)** | **336.9** |
| tokens/s(整集群 / 单 decode worker) | 336.9 |
| seq/s(请求速率) | 1.693 |
| seq/s/gpu | 1.6930 |

### 在 max_bs=13 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 101.88 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **138.14** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=13 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=13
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **38.592 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 38.593 ms |
| TPOT(decode 平均每 token) | 38.592 ms |
| tokens/s/gpu | 336.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.314 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.643 ms |
| MFU(Σ sol_math / 每步实测) | 3.40% |
| MBU(Σ sol_mem / 每步实测)  | 76.81% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 101.88 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **138.14** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 28.445 | 73.7% | 8 |
| GEMM | 9.518 | 24.7% | 40 |
| Elementwise / Norm | 0.630 | 1.6% | 32 |
| **合计** | **38.593** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00913884` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0353441` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0353441` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.118182` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**19**
- **全局 batch**(DP=1 × per-DP):**19**

### 在 max_bs=19 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.019 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.27 |
| **tokens/s/gpu(单卡吞吐)** | **404.1** |
| tokens/s(整集群 / 单 decode worker) | 404.1 |
| seq/s(请求速率) | 2.031 |
| seq/s/gpu | 2.0310 |

### 在 max_bs=19 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 148.90 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **185.16** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=19 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=19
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **47.019 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.019 ms |
| TPOT(decode 平均每 token) | 47.019 ms |
| tokens/s/gpu | 404.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9.356 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.384 ms |
| MFU(Σ sol_math / 每步实测) | 19.90% |
| MBU(Σ sol_mem / 每步实测)  | 77.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 148.90 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **185.16** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 37.651 | 80.1% | 8 |
| GEMM | 8.721 | 18.5% | 40 |
| Elementwise / Norm | 0.647 | 1.4% | 32 |
| **合计** | **47.019** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0120521` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0461239` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0461239` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.149294` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**5**
- **全局 batch**(DP=1 × per-DP):**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 29.482 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 33.92 |
| **tokens/s/gpu(单卡吞吐)** | **169.6** |
| tokens/s(整集群 / 单 decode worker) | 169.6 |
| seq/s(请求速率) | 0.852 |
| seq/s/gpu | 0.8520 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 39.18 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **75.45** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=5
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **29.482 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 29.482 ms |
| TPOT(decode 平均每 token) | 29.482 ms |
| tokens/s/gpu | 169.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.505 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.354 ms |
| MFU(Σ sol_math / 每步实测) | 1.71% |
| MBU(Σ sol_mem / 每步实测)  | 75.82% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 39.18 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.45** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 15.676 | 53.2% | 8 |
| GEMM | 13.199 | 44.8% | 40 |
| Elementwise / Norm | 0.607 | 2.1% | 32 |
| **合计** | **29.482** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00506229` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0198719` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0198719` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0697548` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**5**
- **全局 batch**(DP=1 × per-DP):**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 29.482 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 33.92 |
| **tokens/s/gpu(单卡吞吐)** | **169.6** |
| tokens/s(整集群 / 单 decode worker) | 169.6 |
| seq/s(请求速率) | 0.852 |
| seq/s/gpu | 0.8520 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 31.96 |
| KV cache         | 39.18 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **75.45** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=5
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **29.482 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 29.482 ms |
| TPOT(decode 平均每 token) | 29.482 ms |
| tokens/s/gpu | 169.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.505 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.354 ms |
| MFU(Σ sol_math / 每步实测) | 1.71% |
| MBU(Σ sol_mem / 每步实测)  | 75.82% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 39.18 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.45** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 15.676 | 53.2% | 8 |
| GEMM | 13.199 | 44.8% | 40 |
| Elementwise / Norm | 0.607 | 2.1% | 32 |
| **合计** | **29.482** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00506229` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0198719` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0198719` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0697548` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 20.338 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 49.17 |
| **tokens/s/gpu(单卡吞吐)** | **49.2** |
| tokens/s(整集群 / 单 decode worker) | 49.2 |
| seq/s(请求速率) | 0.247 |
| seq/s/gpu | 0.2470 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 7.84 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **31.38** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **20.338 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 20.338 ms |
| TPOT(decode 平均每 token) | 20.338 ms |
| tokens/s/gpu | 49.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.201 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.295 ms |
| MFU(Σ sol_math / 每步实测) | 0.99% |
| MBU(Σ sol_mem / 每步实测)  | 75.20% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 7.84 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **31.38** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 13.913 | 68.4% | 40 |
| Attention | 5.835 | 28.7% | 8 |
| Elementwise / Norm | 0.589 | 2.9% | 32 |
| **合计** | **20.338** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00189181` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00751394` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00751394` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0274678` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**33**
- **全局 batch**(DP=1 × per-DP):**33**

### 在 max_bs=33 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.269 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.72 |
| **tokens/s/gpu(单卡吞吐)** | **683.7** |
| tokens/s(整集群 / 单 decode worker) | 683.7 |
| seq/s(请求速率) | 3.436 |
| seq/s/gpu | 3.4360 |

### 在 max_bs=33 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 258.62 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **282.16** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=33 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=33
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **48.269 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.269 ms |
| TPOT(decode 平均每 token) | 48.269 ms |
| tokens/s/gpu | 683.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.106 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.128 ms |
| MFU(Σ sol_math / 每步实测) | 2.29% |
| MBU(Σ sol_mem / 每步实测)  | 76.92% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 258.62 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **282.16** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 43.324 | 89.8% | 8 |
| GEMM | 4.289 | 8.9% | 40 |
| Elementwise / Norm | 0.657 | 1.4% | 32 |
| **合计** | **48.269** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0138365` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0526158` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0526158` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.167089` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**9**
- **全局 batch**(DP=1 × per-DP):**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 36.430 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 27.45 |
| **tokens/s/gpu(单卡吞吐)** | **247.0** |
| tokens/s(整集群 / 单 decode worker) | 247.0 |
| seq/s(请求速率) | 1.241 |
| seq/s/gpu | 1.2410 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 70.53 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.08** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=9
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **36.430 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 36.430 ms |
| TPOT(decode 平均每 token) | 36.430 ms |
| tokens/s/gpu | 247.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.982 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 27.913 ms |
| MFU(Σ sol_math / 每步实测) | 5.44% |
| MBU(Σ sol_mem / 每步实测)  | 76.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 70.53 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.08** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.801 | 76.3% | 8 |
| GEMM | 8.000 | 22.0% | 40 |
| Elementwise / Norm | 0.629 | 1.7% | 32 |
| **合计** | **36.430** | 100.0% | 80 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00893439` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.034579` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.034579` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.115895` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **51.653 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 51.655 ms |
| TPOT(decode 平均每 token) | 51.653 ms |
| tokens/s/gpu | 19.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.302 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 40.861 ms |
| MFU(Σ sol_math / 每步实测) | 0.59% |
| MBU(Σ sol_mem / 每步实测)  | 79.10% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.84 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **44.10** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 40.636 | 78.7% | 35 |
| Attention | 10.421 | 20.2% | 7 |
| Elementwise / Norm | 0.598 | 1.2% | 28 |
| **合计** | **51.655** | 100.0% | 70 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00337197` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0133195` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0133195` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0477612` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**5**
- **全局 batch**(DP=1 × per-DP):**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 33.423 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 29.92 |
| **tokens/s/gpu(单卡吞吐)** | **149.6** |
| tokens/s(整集群 / 单 decode worker) | 149.6 |
| seq/s(请求速率) | 0.752 |
| seq/s/gpu | 0.7520 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 39.18 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **62.73** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=5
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **33.423 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 33.423 ms |
| TPOT(decode 平均每 token) | 33.423 ms |
| tokens/s/gpu | 149.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.718 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 25.507 ms |
| MFU(Σ sol_math / 每步实测) | 5.14% |
| MBU(Σ sol_mem / 每步实测)  | 76.32% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 39.18 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **62.73** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 21.881 | 65.5% | 8 |
| GEMM | 10.924 | 32.7% | 40 |
| Elementwise / Norm | 0.618 | 1.8% | 32 |
| **合计** | **33.423** | 100.0% | 80 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00704846` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0274678` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0274678` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0941176` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **60.165 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 60.167 ms |
| TPOT(decode 平均每 token) | 60.165 ms |
| tokens/s/gpu | 16.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.418 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 47.671 ms |
| MFU(Σ sol_math / 每步实测) | 0.70% |
| MBU(Σ sol_mem / 每步实测)  | 79.23% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.84 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **44.10** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 47.409 | 78.8% | 35 |
| Attention | 12.158 | 20.2% | 7 |
| Elementwise / Norm | 0.601 | 1.0% | 28 |
| **合计** | **60.167** | 100.0% | 70 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0039312` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0154964` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0154964` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0551724` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**5**
- **全局 batch**(DP=1 × per-DP):**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.135 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.35 |
| **tokens/s/gpu(单卡吞吐)** | **101.8** |
| tokens/s(整集群 / 单 decode worker) | 101.8 |
| seq/s(请求速率) | 0.511 |
| seq/s/gpu | 0.5110 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 39.18 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **62.73** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=5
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.135 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.135 ms |
| TPOT(decode 平均每 token) | 49.135 ms |
| tokens/s/gpu | 101.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.845 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.333 ms |
| MFU(Σ sol_math / 每步实测) | 1.72% |
| MBU(Σ sol_mem / 每步实测)  | 78.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 39.18 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **62.73** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 32.883 | 66.9% | 8 |
| GEMM | 15.614 | 31.8% | 40 |
| Elementwise / Norm | 0.638 | 1.3% | 32 |
| **合计** | **49.135** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0105458` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0405786` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0405786` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.133542` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**3**
- **全局 batch**(DP=1 × per-DP):**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 42.489 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.54 |
| **tokens/s/gpu(单卡吞吐)** | **70.6** |
| tokens/s(整集群 / 单 decode worker) | 70.6 |
| seq/s(请求速率) | 0.355 |
| seq/s/gpu | 0.3550 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 23.51 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **47.06** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=3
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **42.489 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 42.490 ms |
| TPOT(decode 平均每 token) | 42.489 ms |
| tokens/s/gpu | 70.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.922 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.017 ms |
| MFU(Σ sol_math / 每步实测) | 2.17% |
| MBU(Σ sol_mem / 每步实测)  | 77.70% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 23.51 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.06** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.444 | 55.2% | 8 |
| GEMM | 18.425 | 43.4% | 40 |
| Elementwise / Norm | 0.621 | 1.5% | 32 |
| **合计** | **42.490** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00754717` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0293578` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0293578` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.1` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**5**
- **全局 batch**(DP=1 × per-DP):**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.045 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.39 |
| **tokens/s/gpu(单卡吞吐)** | **101.9** |
| tokens/s(整集群 / 单 decode worker) | 101.9 |
| seq/s(请求速率) | 0.512 |
| seq/s/gpu | 0.5120 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 39.18 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **62.73** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=5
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **49.045 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.045 ms |
| TPOT(decode 平均每 token) | 49.045 ms |
| tokens/s/gpu | 101.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.053 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.261 ms |
| MFU(Σ sol_math / 每步实测) | 2.15% |
| MBU(Σ sol_mem / 每步实测)  | 78.01% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 39.18 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **62.73** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 32.821 | 66.9% | 8 |
| GEMM | 15.586 | 31.8% | 40 |
| Elementwise / Norm | 0.638 | 1.3% | 32 |
| **合计** | **49.045** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0105263` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0405063` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0405063` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.133333` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**13**
- **全局 batch**(DP=1 × per-DP):**13**

### 在 max_bs=13 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.815 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.48 |
| **tokens/s/gpu(单卡吞吐)** | **266.3** |
| tokens/s(整集群 / 单 decode worker) | 266.3 |
| seq/s(请求速率) | 1.338 |
| seq/s/gpu | 1.3380 |

### 在 max_bs=13 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.25 |
| KV cache         | 101.88 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **125.43** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=13 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=13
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **48.815 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.815 ms |
| TPOT(decode 平均每 token) | 48.815 ms |
| tokens/s/gpu | 266.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.643 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.821 ms |
| MFU(Σ sol_math / 每步实测) | 5.41% |
| MBU(Σ sol_mem / 每步实测)  | 77.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.25 |
| KV cache          | 101.88 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **125.43** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 40.157 | 82.3% | 8 |
| GEMM | 8.007 | 16.4% | 40 |
| Elementwise / Norm | 0.651 | 1.3% | 32 |
| **合计** | **48.815** | 100.0% | 80 |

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

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0128415` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.049006` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.049006` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.157278` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-32B-FP8`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **51.653 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 51.655 ms |
| TPOT(decode 平均每 token) | 51.653 ms |
| tokens/s/gpu | 19.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.302 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 40.861 ms |
| MFU(Σ sol_math / 每步实测) | 0.59% |
| MBU(Σ sol_mem / 每步实测)  | 79.10% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 31.96 |
| KV cache          | 7.84 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **44.10** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 40.636 | 78.7% | 35 |
| Attention | 10.421 | 20.2% | 7 |
| Elementwise / Norm | 0.598 | 1.2% | 28 |
| **合计** | **51.655** | 100.0% | 70 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00337197` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0133195` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0133195` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0477612` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

