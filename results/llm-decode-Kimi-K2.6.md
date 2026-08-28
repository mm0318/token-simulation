# Decode 拆解分析

```bash
python -m tools.decode_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e ppu_m890p ppu_m890l ppu_m530 --model moonshotai/Kimi-K2.6 --best-parallel --wordy --quant best --db-mode sol empirical --tpot-slo 50 --isl 4000 32000 64000 --osl 200 --report results/llm-decode-Kimi-K2.6.md
```
# 紧凑汇总

> **模型**:moonshotai/Kimi-K2.6  **量化**:`nvfp4`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ascend_950pr` | `SOL` | 1/4/4 | 1 | **84** | 1.1% | 0.66x | 1 | **80** | 5.8% | 0.75x | 1 | **75** | 10.6% | 0.85x |
| `b300_sxm` | `SOL` | 1/8/8 | 1074 | **21482** | 45.3% | 168.44x | 193 | **4748** | 60.2% | 44.86x | 97 | **2488** | 61.6% | 28.07x |
| `mi308x` | `SOL` | 1/8/8 | 103 | **2062** | 66.8% | 16.17x | 17 | **343** | 51.4% | 3.24x | 8 | **167** | 47.4% | 1.89x |
| `h800_sxm` | `SOL` | 1/8/8 | 1 | **107** | 0.7% | 0.84x | 1 | **103** | 3.2% | 0.98x | 1 | **100** | 5.8% | 1.13x |
| `mi355x` | `SOL` | 1/8/8 | 861 | **17235** | 35.5% | 135.14x | 193 | **4550** | 52.4% | 42.99x | 97 | **2432** | 54.3% | 27.45x |
| `rtx_pro_6000` | `SOL` | 1/8/8 | 5 | **114** | 1.2% | 0.89x | 5 | **106** | 6.2% | 1.00x | 4 | **97** | 10.9% | 1.09x |
| `h20_96gb` | `SOL` | 1/8/8 | 1 | **128** | 5.7% | 1.00x | 1 | **106** | 21.7% | 1.00x | 1 | **89** | 34.5% | 1.00x |
| `h20` | `SOL` | 1/8/8 | 1 | **128** | 5.7% | 1.00x | 1 | **106** | 21.7% | 1.00x | 1 | **89** | 34.5% | 1.00x |
| `rtx_pro_5000` | `SOL` | 1/8/8 | 1 | **69** | 1.3% | 0.54x | 1 | **65** | 6.9% | 0.62x | 1 | **61** | 12.6% | 0.69x |
| `l20` | `SOL` | 1/8/8 | 1 | **27** | 0.8% | 0.21x | 1 | **26** | 3.4% | 0.25x | 1 | **26** | 6.2% | 0.29x |
| `rtx5090` | `SOL` | 1/8/8 | 1 | **92** | 1.1% | 0.72x | 1 | **88** | 6.1% | 0.83x | 1 | **83** | 11.1% | 0.94x |
| `rtx4090_48gb` | `SOL` | 1/8/8 | 1 | **32** | 0.6% | 0.25x | 1 | **31** | 2.8% | 0.29x | 1 | **30** | 5.2% | 0.34x |
| `ppu_m530` | `SOL` | 1/64/64 | 101 | **2021** | 42.7% | 15.84x | 31 | **622** | 73.4% | 5.88x | 17 | **346** | 79.1% | 3.90x |
| `ppu_m890p` | `SOL` | 1/64/64 | 188 | **3763** | 47.0% | 29.50x | 56 | **1131** | 79.0% | 10.69x | 31 | **623** | 84.3% | 7.03x |
| `rtx4090` | `SOL` | 1/8/8 | 1 | **32** | 0.6% | 0.25x | 1 | **31** | 2.8% | 0.29x | 1 | **30** | 5.2% | 0.34x |
| `h100_sxm` | `SOL` | 1/8/8 | 1 | **107** | 0.7% | 0.84x | 1 | **104** | 3.2% | 0.98x | 1 | **100** | 5.8% | 1.13x |
| `ppu_m890l` | `SOL` | 1/64/64 | 181 | **3621** | 49.0% | 28.39x | 52 | **1058** | 80.0% | 10.00x | 28 | **577** | 84.7% | 6.52x |
| `h200_sxm` | `SOL` | 1/8/8 | 1 | **153** | 1.0% | 1.20x | 1 | **148** | 4.5% | 1.39x | 1 | **142** | 8.3% | 1.60x |
| `b200_sxm` | `SOL` | 1/8/8 | 693 | **19346** | 44.6% | 151.69x | 91 | **3729** | 48.0% | 35.23x | 45 | **1923** | 48.0% | 21.70x |
| `gb300` | `SOL` | 1/64/64 | 330 | **6619** | 12.5% | 51.90x | 179 | **3583** | 40.9% | 33.85x | 117 | **2350** | 52.4% | 26.52x |
| `gb200` | `SOL` | 1/64/64 | 330 | **6612** | 13.7% | 51.84x | 151 | **3557** | 41.2% | 33.60x | 76 | **2301** | 51.7% | 25.96x |
| `b200_sxm` | `EMPIRICAL` | 1/8/8 | 693 | **14510** | 33.4% | 187.43x | 91 | **2723** | 35.1% | 40.65x | 45 | **1401** | 35.0% | 23.71x |
| `h20` | `EMPIRICAL` | 1/8/8 | 1 | **77** | 3.4% | 1.00x | 1 | **67** | 13.7% | 1.00x | 1 | **59** | 23.0% | 1.00x |
| `gb300` | `EMPIRICAL` | 1/64/64 | 235 | **4701** | 8.9% | 60.72x | 130 | **2607** | 29.7% | 38.91x | 86 | **1728** | 38.5% | 29.23x |
| `gb200` | `EMPIRICAL` | 1/64/64 | 235 | **4701** | 9.7% | 60.72x | 130 | **2607** | 30.2% | 38.91x | 76 | **1705** | 38.3% | 28.85x |
| `h20_96gb` | `EMPIRICAL` | 1/8/8 | 1 | **77** | 3.4% | 1.00x | 1 | **67** | 13.7% | 1.00x | 1 | **59** | 23.0% | 1.00x |
| `h200_sxm` | `EMPIRICAL` | 1/8/8 | 1 | **89** | 0.6% | 1.14x | 1 | **86** | 2.7% | 1.29x | 1 | **84** | 4.9% | 1.42x |
| `h100_sxm` | `EMPIRICAL` | 1/8/8 | 1 | **68** | 0.4% | 0.87x | 1 | **66** | 2.0% | 0.98x | 1 | **64** | 3.7% | 1.09x |
| `ascend_950pr` | `EMPIRICAL` | 1/4/4 | 1 | **55** | 0.7% | 0.72x | 1 | **53** | 3.9% | 0.79x | 1 | **51** | 7.1% | 0.86x |
| `h800_sxm` | `EMPIRICAL` | 1/8/8 | 1 | **67** | 0.4% | 0.87x | 1 | **66** | 2.0% | 0.98x | 1 | **64** | 3.7% | 1.08x |
| `l20` | `EMPIRICAL` | 1/8/8 | 1 | **21** | 0.6% | 0.27x | 1 | **20** | 2.5% | 0.30x | 1 | **19** | 4.7% | 0.33x |
| `rtx4090_48gb` | `EMPIRICAL` | 1/8/8 | 1 | **24** | 0.5% | 0.30x | 1 | **23** | 2.1% | 0.34x | 1 | **22** | 3.9% | 0.38x |
| `rtx5090` | `EMPIRICAL` | 1/8/8 | 1 | **59** | 0.7% | 0.77x | 1 | **57** | 3.9% | 0.85x | 1 | **55** | 7.3% | 0.92x |
| `b300_sxm` | `EMPIRICAL` | 1/8/8 | 746 | **14934** | 31.5% | 192.90x | 173 | **3472** | 44.0% | 51.82x | 92 | **1848** | 45.8% | 31.27x |
| `rtx_pro_6000` | `EMPIRICAL` | 1/8/8 | 4 | **82** | 0.9% | 1.06x | 3 | **73** | 4.2% | 1.09x | 3 | **69** | 7.8% | 1.17x |
| `ppu_m530` | `EMPIRICAL` | 1/64/64 | 71 | **1424** | 30.1% | 18.40x | 22 | **446** | 52.7% | 6.66x | 12 | **246** | 56.2% | 4.15x |
| `mi308x` | `EMPIRICAL` | 1/8/8 | 54 | **1081** | 35.0% | 13.96x | 8 | **163** | 24.3% | 2.43x | 5 | **106** | 29.9% | 1.79x |
| `mi355x` | `EMPIRICAL` | 1/8/8 | 622 | **12447** | 25.6% | 160.78x | 165 | **3314** | 38.1% | 49.46x | 90 | **1804** | 40.3% | 30.52x |
| `ppu_m890l` | `EMPIRICAL` | 1/64/64 | 133 | **2674** | 36.2% | 34.54x | 38 | **774** | 58.5% | 11.55x | 21 | **420** | 61.6% | 7.11x |
| `rtx4090` | `EMPIRICAL` | 1/8/8 | 1 | **24** | 0.5% | 0.30x | 1 | **23** | 2.1% | 0.34x | 1 | **22** | 3.9% | 0.38x |
| `ppu_m890p` | `EMPIRICAL` | 1/64/64 | 138 | **2772** | 34.6% | 35.80x | 41 | **828** | 57.8% | 12.36x | 22 | **450** | 60.9% | 7.61x |
| `rtx_pro_5000` | `EMPIRICAL` | 1/8/8 | 1 | **47** | 0.9% | 0.61x | 1 | **45** | 4.7% | 0.67x | 1 | **42** | 8.7% | 0.72x |
| `ppu_zw810e` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | — | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — | — | — | — |

# 执行总结 (decode)

> **模型**:moonshotai/Kimi-K2.6  **并行**:TP=1 DP=4 EP=4 MoE-TP=1  **量化 baseline**:`nvfp4` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TPOT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TPOT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TPOT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ascend_950pr` | `SOL` | 1 | 11.9 ms | **84** | 1 | 12.6 ms | **80** | 1 | 13.3 ms | **75** |
| `b300_sxm` | `SOL` | 1074 | 50.0 ms | **21482** | 193 | 40.6 ms | **4748** | 97 | 39.0 ms | **2488** |
| `mi308x` | `SOL` | 103 | 49.9 ms | **2062** | 17 | 49.5 ms | **343** | 8 | 47.8 ms | **167** |
| `h800_sxm` | `SOL` | 1 | 9.4 ms | **107** | 1 | 9.7 ms | **103** | 1 | 10.0 ms | **100** |
| `mi355x` | `SOL` | 861 | 50.0 ms | **17235** | 193 | 42.4 ms | **4550** | 97 | 39.9 ms | **2432** |
| `rtx_pro_6000` | `SOL` | 5 | 43.9 ms | **114** | 5 | 47.0 ms | **106** | 4 | 41.3 ms | **97** |
| `h20_96gb` | `SOL` | 1 | 7.8 ms | **128** | 1 | 9.4 ms | **106** | 1 | 11.3 ms | **89** |
| `h20` | `SOL` | 1 | 7.8 ms | **128** | 1 | 9.4 ms | **106** | 1 | 11.3 ms | **89** |
| `rtx_pro_5000` | `SOL` | 1 | 14.4 ms | **69** | 1 | 15.3 ms | **65** | 1 | 16.3 ms | **61** |
| `l20` | `SOL` | 1 | 36.6 ms | **27** | 1 | 37.8 ms | **26** | 1 | 39.1 ms | **26** |
| `rtx5090` | `SOL` | 1 | 10.8 ms | **92** | 1 | 11.4 ms | **88** | 1 | 12.0 ms | **83** |
| `rtx4090_48gb` | `SOL` | 1 | 31.4 ms | **32** | 1 | 32.4 ms | **31** | 1 | 33.5 ms | **30** |
| `ppu_m530` | `SOL` | 101 | 50.0 ms | **2021** | 31 | 49.8 ms | **622** | 17 | 49.1 ms | **346** |
| `ppu_m890p` | `SOL` | 188 | 50.0 ms | **3763** | 56 | 49.5 ms | **1131** | 31 | 49.8 ms | **623** |
| `rtx4090` | `SOL` | 1 | 31.4 ms | **32** | 1 | 32.4 ms | **31** | 1 | 33.5 ms | **30** |
| `h100_sxm` | `SOL` | 1 | 9.4 ms | **107** | 1 | 9.6 ms | **104** | 1 | 10.0 ms | **100** |
| `ppu_m890l` | `SOL` | 181 | 50.0 ms | **3621** | 52 | 49.1 ms | **1058** | 28 | 48.5 ms | **577** |
| `h200_sxm` | `SOL` | 1 | 6.5 ms | **153** | 1 | 6.8 ms | **148** | 1 | 7.1 ms | **142** |
| `b200_sxm` | `SOL` | 693 | 35.8 ms | **19346** | 91 | 24.4 ms | **3729** | 45 | 23.4 ms | **1923** |
| `gb300` | `SOL` | 330 | 49.9 ms | **6619** | 179 | 50.0 ms | **3583** | 117 | 49.8 ms | **2350** |
| `gb200` | `SOL` | 330 | 49.9 ms | **6612** | 151 | 42.5 ms | **3557** | 76 | 33.0 ms | **2301** |
| `b200_sxm` | `EMPIRICAL` | 693 | 47.8 ms | **14510** | 91 | 33.4 ms | **2723** | 45 | 32.1 ms | **1401** |
| `h20` | `EMPIRICAL` | 1 | 12.9 ms | **77** | 1 | 14.9 ms | **67** | 1 | 16.9 ms | **59** |
| `gb300` | `EMPIRICAL` | 235 | 50.0 ms | **4701** | 130 | 49.9 ms | **2607** | 86 | 49.8 ms | **1728** |
| `gb200` | `EMPIRICAL` | 235 | 50.0 ms | **4701** | 130 | 49.9 ms | **2607** | 76 | 44.6 ms | **1705** |
| `h20_96gb` | `EMPIRICAL` | 1 | 12.9 ms | **77** | 1 | 14.9 ms | **67** | 1 | 16.9 ms | **59** |
| `h200_sxm` | `EMPIRICAL` | 1 | 11.3 ms | **89** | 1 | 11.6 ms | **86** | 1 | 11.9 ms | **84** |
| `h100_sxm` | `EMPIRICAL` | 1 | 14.8 ms | **68** | 1 | 15.2 ms | **66** | 1 | 15.6 ms | **64** |
| `ascend_950pr` | `EMPIRICAL` | 1 | 18.0 ms | **55** | 1 | 18.8 ms | **53** | 1 | 19.7 ms | **51** |
| `h800_sxm` | `EMPIRICAL` | 1 | 14.8 ms | **67** | 1 | 15.2 ms | **66** | 1 | 15.6 ms | **64** |
| `l20` | `EMPIRICAL` | 1 | 48.6 ms | **21** | 1 | 50.1 ms | **20** | 1 | 51.4 ms | **19** |
| `rtx4090_48gb` | `EMPIRICAL` | 1 | 42.4 ms | **24** | 1 | 43.6 ms | **23** | 1 | 45.0 ms | **22** |
| `rtx5090` | `EMPIRICAL` | 1 | 16.8 ms | **59** | 1 | 17.5 ms | **57** | 1 | 18.3 ms | **55** |
| `b300_sxm` | `EMPIRICAL` | 746 | 50.0 ms | **14934** | 173 | 49.8 ms | **3472** | 92 | 49.8 ms | **1848** |
| `rtx_pro_6000` | `EMPIRICAL` | 4 | 48.8 ms | **82** | 3 | 41.0 ms | **73** | 3 | 43.4 ms | **69** |
| `ppu_m530` | `EMPIRICAL` | 71 | 49.8 ms | **1424** | 22 | 49.3 ms | **446** | 12 | 48.9 ms | **246** |
| `mi308x` | `EMPIRICAL` | 54 | 50.0 ms | **1081** | 8 | 49.2 ms | **163** | 5 | 47.4 ms | **106** |
| `mi355x` | `EMPIRICAL` | 622 | 50.0 ms | **12447** | 165 | 49.8 ms | **3314** | 90 | 49.9 ms | **1804** |
| `ppu_m890l` | `EMPIRICAL` | 133 | 49.7 ms | **2674** | 38 | 49.1 ms | **774** | 21 | 50.0 ms | **420** |
| `rtx4090` | `EMPIRICAL` | 1 | 42.4 ms | **24** | 1 | 43.6 ms | **23** | 1 | 45.0 ms | **22** |
| `ppu_m890p` | `EMPIRICAL` | 138 | 49.8 ms | **2772** | 41 | 49.5 ms | **828** | 22 | 48.9 ms | **450** |
| `rtx_pro_5000` | `EMPIRICAL` | 1 | 21.3 ms | **47** | 1 | 22.4 ms | **45** | 1 | 23.7 ms | **42** |
| `ppu_zw810e` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ascend_950pr` | `SOL` | 1.1% | 100.0% | 0% | 5.8% | 100.0% | 0% | 10.6% | 100.0% | 0% |
| `b300_sxm` | `SOL` | 45.3% | 97.7% | 0% | 60.2% | 100.0% | 0% | 61.6% | 100.0% | 0% |
| `mi308x` | `SOL` | 66.8% | 65.2% | 0% | 51.4% | 61.3% | 0% | 47.4% | 62.3% | 0% |
| `h800_sxm` | `SOL` | 0.7% | 100.0% | 0% | 3.2% | 100.0% | 0% | 5.8% | 100.0% | 0% |
| `mi355x` | `SOL` | 35.5% | 98.1% | 0% | 52.4% | 100.0% | 0% | 54.3% | 100.0% | 0% |
| `rtx_pro_6000` | `SOL` | 1.2% | 100.0% | 0% | 6.2% | 100.0% | 0% | 10.9% | 100.0% | 0% |
| `h20_96gb` | `SOL` | 5.7% | 97.5% | 0% | 21.7% | 83.5% | 0% | 34.5% | 72.3% | 0% |
| `h20` | `SOL` | 5.7% | 97.5% | 0% | 21.7% | 83.5% | 0% | 34.5% | 72.3% | 0% |
| `rtx_pro_5000` | `SOL` | 1.3% | 100.0% | 0% | 6.9% | 99.1% | 0% | 12.6% | 98.2% | 0% |
| `l20` | `SOL` | 0.8% | 100.0% | 0% | 3.4% | 100.0% | 0% | 6.2% | 100.0% | 0% |
| `rtx5090` | `SOL` | 1.1% | 100.0% | 0% | 6.1% | 99.9% | 0% | 11.1% | 99.7% | 0% |
| `rtx4090_48gb` | `SOL` | 0.6% | 100.0% | 0% | 2.8% | 100.0% | 0% | 5.2% | 100.0% | 0% |
| `ppu_m530` | `SOL` | 42.7% | 84.1% | 0% | 73.4% | 60.6% | 0% | 79.1% | 56.0% | 0% |
| `ppu_m890p` | `SOL` | 47.0% | 81.2% | 0% | 79.0% | 63.8% | 0% | 84.3% | 59.9% | 0% |
| `rtx4090` | `SOL` | 0.6% | 100.0% | 0% | 2.8% | 100.0% | 0% | 5.2% | 100.0% | 0% |
| `h100_sxm` | `SOL` | 0.7% | 100.0% | 0% | 3.2% | 100.0% | 0% | 5.8% | 100.0% | 0% |
| `ppu_m890l` | `SOL` | 49.0% | 78.5% | 0% | 80.0% | 60.3% | 0% | 84.7% | 56.4% | 0% |
| `h200_sxm` | `SOL` | 1.0% | 100.0% | 0% | 4.5% | 99.5% | 0% | 8.3% | 98.9% | 0% |
| `b200_sxm` | `SOL` | 44.6% | 97.8% | 0% | 48.0% | 100.0% | 0% | 48.0% | 100.0% | 0% |
| `gb300` | `SOL` | 12.5% | 100.0% | 0% | 40.9% | 100.0% | 0% | 52.4% | 100.0% | 0% |
| `gb200` | `SOL` | 13.7% | 99.9% | 0% | 41.2% | 100.0% | 0% | 51.7% | 100.0% | 0% |
| `b200_sxm` | `EMPIRICAL` | 33.4% | 73.4% | 0% | 35.1% | 73.0% | 0% | 35.0% | 72.9% | 0% |
| `h20` | `EMPIRICAL` | 3.4% | 59.2% | 0% | 13.7% | 52.8% | 0% | 23.0% | 48.2% | 0% |
| `gb300` | `EMPIRICAL` | 8.9% | 72.2% | 0% | 29.7% | 73.9% | 0% | 38.5% | 74.6% | 0% |
| `gb200` | `EMPIRICAL` | 9.7% | 72.2% | 0% | 30.2% | 73.9% | 0% | 38.3% | 74.1% | 0% |
| `h20_96gb` | `EMPIRICAL` | 3.4% | 59.2% | 0% | 13.7% | 52.8% | 0% | 23.0% | 48.2% | 0% |
| `h200_sxm` | `EMPIRICAL` | 0.6% | 57.9% | 0% | 2.7% | 58.2% | 0% | 4.9% | 58.5% | 0% |
| `h100_sxm` | `EMPIRICAL` | 0.4% | 63.2% | 0% | 2.0% | 63.6% | 0% | 3.7% | 64.0% | 0% |
| `ascend_950pr` | `EMPIRICAL` | 0.7% | 66.2% | 0% | 3.9% | 66.8% | 0% | 7.1% | 67.3% | 0% |
| `h800_sxm` | `EMPIRICAL` | 0.4% | 63.2% | 0% | 2.0% | 63.6% | 0% | 3.7% | 64.0% | 0% |
| `l20` | `EMPIRICAL` | 0.6% | 75.3% | 0% | 2.5% | 75.5% | 0% | 4.7% | 76.0% | 0% |
| `rtx4090_48gb` | `EMPIRICAL` | 0.5% | 74.1% | 0% | 2.1% | 74.3% | 0% | 3.9% | 74.5% | 0% |
| `rtx5090` | `EMPIRICAL` | 0.7% | 64.4% | 0% | 3.9% | 64.9% | 0% | 7.3% | 65.4% | 0% |
| `b300_sxm` | `EMPIRICAL` | 31.5% | 74.0% | 0% | 44.0% | 75.2% | 0% | 45.8% | 75.3% | 0% |
| `rtx_pro_6000` | `EMPIRICAL` | 0.9% | 73.7% | 0% | 4.2% | 72.9% | 0% | 7.8% | 73.8% | 0% |
| `ppu_m530` | `EMPIRICAL` | 30.1% | 63.2% | 0% | 52.7% | 47.3% | 0% | 56.2% | 43.7% | 0% |
| `mi308x` | `EMPIRICAL` | 35.0% | 59.1% | 0% | 24.3% | 57.1% | 0% | 29.9% | 51.5% | 0% |
| `mi355x` | `EMPIRICAL` | 25.6% | 76.4% | 0% | 38.1% | 75.7% | 0% | 40.3% | 75.6% | 0% |
| `ppu_m890l` | `EMPIRICAL` | 36.2% | 60.5% | 0% | 58.5% | 46.7% | 0% | 61.6% | 43.4% | 0% |
| `rtx4090` | `EMPIRICAL` | 0.5% | 74.1% | 0% | 2.1% | 74.3% | 0% | 3.9% | 74.5% | 0% |
| `ppu_m890p` | `EMPIRICAL` | 34.6% | 62.3% | 0% | 57.8% | 49.2% | 0% | 60.9% | 46.0% | 0% |
| `rtx_pro_5000` | `EMPIRICAL` | 0.9% | 67.6% | 0% | 4.7% | 67.6% | 0% | 8.7% | 67.6% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `ascend_950pr` (SOL) BS | `ascend_950pr` (SOL) TPOT ms | `ascend_950pr` (SOL) tok/s/gpu | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TPOT ms | `b300_sxm` (SOL) tok/s/gpu | `mi308x` (SOL) BS | `mi308x` (SOL) TPOT ms | `mi308x` (SOL) tok/s/gpu | `h800_sxm` (SOL) BS | `h800_sxm` (SOL) TPOT ms | `h800_sxm` (SOL) tok/s/gpu | `mi355x` (SOL) BS | `mi355x` (SOL) TPOT ms | `mi355x` (SOL) tok/s/gpu | `rtx_pro_6000` (SOL) BS | `rtx_pro_6000` (SOL) TPOT ms | `rtx_pro_6000` (SOL) tok/s/gpu | `h20_96gb` (SOL) BS | `h20_96gb` (SOL) TPOT ms | `h20_96gb` (SOL) tok/s/gpu | `h20` (SOL) BS | `h20` (SOL) TPOT ms | `h20` (SOL) tok/s/gpu | `rtx_pro_5000` (SOL) BS | `rtx_pro_5000` (SOL) TPOT ms | `rtx_pro_5000` (SOL) tok/s/gpu | `l20` (SOL) BS | `l20` (SOL) TPOT ms | `l20` (SOL) tok/s/gpu | `rtx5090` (SOL) BS | `rtx5090` (SOL) TPOT ms | `rtx5090` (SOL) tok/s/gpu | `rtx4090_48gb` (SOL) BS | `rtx4090_48gb` (SOL) TPOT ms | `rtx4090_48gb` (SOL) tok/s/gpu | `ppu_m530` (SOL) BS | `ppu_m530` (SOL) TPOT ms | `ppu_m530` (SOL) tok/s/gpu | `ppu_m890p` (SOL) BS | `ppu_m890p` (SOL) TPOT ms | `ppu_m890p` (SOL) tok/s/gpu | `rtx4090` (SOL) BS | `rtx4090` (SOL) TPOT ms | `rtx4090` (SOL) tok/s/gpu | `h100_sxm` (SOL) BS | `h100_sxm` (SOL) TPOT ms | `h100_sxm` (SOL) tok/s/gpu | `ppu_m890l` (SOL) BS | `ppu_m890l` (SOL) TPOT ms | `ppu_m890l` (SOL) tok/s/gpu | `h200_sxm` (SOL) BS | `h200_sxm` (SOL) TPOT ms | `h200_sxm` (SOL) tok/s/gpu | `b200_sxm` (SOL) BS | `b200_sxm` (SOL) TPOT ms | `b200_sxm` (SOL) tok/s/gpu | `gb300` (SOL) BS | `gb300` (SOL) TPOT ms | `gb300` (SOL) tok/s/gpu | `gb200` (SOL) BS | `gb200` (SOL) TPOT ms | `gb200` (SOL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TPOT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TPOT ms | `h20` (EMPIRICAL) tok/s/gpu | `gb300` (EMPIRICAL) BS | `gb300` (EMPIRICAL) TPOT ms | `gb300` (EMPIRICAL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TPOT ms | `gb200` (EMPIRICAL) tok/s/gpu | `h20_96gb` (EMPIRICAL) BS | `h20_96gb` (EMPIRICAL) TPOT ms | `h20_96gb` (EMPIRICAL) tok/s/gpu | `h200_sxm` (EMPIRICAL) BS | `h200_sxm` (EMPIRICAL) TPOT ms | `h200_sxm` (EMPIRICAL) tok/s/gpu | `h100_sxm` (EMPIRICAL) BS | `h100_sxm` (EMPIRICAL) TPOT ms | `h100_sxm` (EMPIRICAL) tok/s/gpu | `ascend_950pr` (EMPIRICAL) BS | `ascend_950pr` (EMPIRICAL) TPOT ms | `ascend_950pr` (EMPIRICAL) tok/s/gpu | `h800_sxm` (EMPIRICAL) BS | `h800_sxm` (EMPIRICAL) TPOT ms | `h800_sxm` (EMPIRICAL) tok/s/gpu | `l20` (EMPIRICAL) BS | `l20` (EMPIRICAL) TPOT ms | `l20` (EMPIRICAL) tok/s/gpu | `rtx4090_48gb` (EMPIRICAL) BS | `rtx4090_48gb` (EMPIRICAL) TPOT ms | `rtx4090_48gb` (EMPIRICAL) tok/s/gpu | `rtx5090` (EMPIRICAL) BS | `rtx5090` (EMPIRICAL) TPOT ms | `rtx5090` (EMPIRICAL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TPOT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `rtx_pro_6000` (EMPIRICAL) BS | `rtx_pro_6000` (EMPIRICAL) TPOT ms | `rtx_pro_6000` (EMPIRICAL) tok/s/gpu | `ppu_m530` (EMPIRICAL) BS | `ppu_m530` (EMPIRICAL) TPOT ms | `ppu_m530` (EMPIRICAL) tok/s/gpu | `mi308x` (EMPIRICAL) BS | `mi308x` (EMPIRICAL) TPOT ms | `mi308x` (EMPIRICAL) tok/s/gpu | `mi355x` (EMPIRICAL) BS | `mi355x` (EMPIRICAL) TPOT ms | `mi355x` (EMPIRICAL) tok/s/gpu | `ppu_m890l` (EMPIRICAL) BS | `ppu_m890l` (EMPIRICAL) TPOT ms | `ppu_m890l` (EMPIRICAL) tok/s/gpu | `rtx4090` (EMPIRICAL) BS | `rtx4090` (EMPIRICAL) TPOT ms | `rtx4090` (EMPIRICAL) tok/s/gpu | `ppu_m890p` (EMPIRICAL) BS | `ppu_m890p` (EMPIRICAL) TPOT ms | `ppu_m890p` (EMPIRICAL) tok/s/gpu | `rtx_pro_5000` (EMPIRICAL) BS | `rtx_pro_5000` (EMPIRICAL) TPOT ms | `rtx_pro_5000` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 1 | 11.9 | **84** | 1074 | 50.0 | **21482** | 103 | 49.9 | **2062** | 1 | 9.4 | **107** | 861 | 50.0 | **17235** | 5 | 43.9 | **114** | 1 | 7.8 | **128** | 1 | 7.8 | **128** | 1 | 14.4 | **69** | 1 | 36.6 | **27** | 1 | 10.8 | **92** | 1 | 31.4 | **32** | 101 | 50.0 | **2021** | 188 | 50.0 | **3763** | 1 | 31.4 | **32** | 1 | 9.4 | **107** | 181 | 50.0 | **3621** | 1 | 6.5 | **153** | 693 | 35.8 | **19346** | 330 | 49.9 | **6619** | 330 | 49.9 | **6612** | 693 | 47.8 | **14510** | 1 | 12.9 | **77** | 235 | 50.0 | **4701** | 235 | 50.0 | **4701** | 1 | 12.9 | **77** | 1 | 11.3 | **89** | 1 | 14.8 | **68** | 1 | 18.0 | **55** | 1 | 14.8 | **67** | 1 | 48.6 | **21** | 1 | 42.4 | **24** | 1 | 16.8 | **59** | 746 | 50.0 | **14934** | 4 | 48.8 | **82** | 71 | 49.8 | **1424** | 54 | 50.0 | **1081** | 622 | 50.0 | **12447** | 133 | 49.7 | **2674** | 1 | 42.4 | **24** | 138 | 49.8 | **2772** | 1 | 21.3 | **47** |
| 32000 | 1 | 12.6 | **80** | 193 | 40.6 | **4748** | 17 | 49.5 | **343** | 1 | 9.7 | **103** | 193 | 42.4 | **4550** | 5 | 47.0 | **106** | 1 | 9.4 | **106** | 1 | 9.4 | **106** | 1 | 15.3 | **65** | 1 | 37.8 | **26** | 1 | 11.4 | **88** | 1 | 32.4 | **31** | 31 | 49.8 | **622** | 56 | 49.5 | **1131** | 1 | 32.4 | **31** | 1 | 9.6 | **104** | 52 | 49.1 | **1058** | 1 | 6.8 | **148** | 91 | 24.4 | **3729** | 179 | 50.0 | **3583** | 151 | 42.5 | **3557** | 91 | 33.4 | **2723** | 1 | 14.9 | **67** | 130 | 49.9 | **2607** | 130 | 49.9 | **2607** | 1 | 14.9 | **67** | 1 | 11.6 | **86** | 1 | 15.2 | **66** | 1 | 18.8 | **53** | 1 | 15.2 | **66** | 1 | 50.1 | **20** | 1 | 43.6 | **23** | 1 | 17.5 | **57** | 173 | 49.8 | **3472** | 3 | 41.0 | **73** | 22 | 49.3 | **446** | 8 | 49.2 | **163** | 165 | 49.8 | **3314** | 38 | 49.1 | **774** | 1 | 43.6 | **23** | 41 | 49.5 | **828** | 1 | 22.4 | **45** |
| 64000 | 1 | 13.3 | **75** | 97 | 39.0 | **2488** | 8 | 47.8 | **167** | 1 | 10.0 | **100** | 97 | 39.9 | **2432** | 4 | 41.3 | **97** | 1 | 11.3 | **89** | 1 | 11.3 | **89** | 1 | 16.3 | **61** | 1 | 39.1 | **26** | 1 | 12.0 | **83** | 1 | 33.5 | **30** | 17 | 49.1 | **346** | 31 | 49.8 | **623** | 1 | 33.5 | **30** | 1 | 10.0 | **100** | 28 | 48.5 | **577** | 1 | 7.1 | **142** | 45 | 23.4 | **1923** | 117 | 49.8 | **2350** | 76 | 33.0 | **2301** | 45 | 32.1 | **1401** | 1 | 16.9 | **59** | 86 | 49.8 | **1728** | 76 | 44.6 | **1705** | 1 | 16.9 | **59** | 1 | 11.9 | **84** | 1 | 15.6 | **64** | 1 | 19.7 | **51** | 1 | 15.6 | **64** | 1 | 51.4 | **19** | 1 | 45.0 | **22** | 1 | 18.3 | **55** | 92 | 49.8 | **1848** | 3 | 43.4 | **69** | 12 | 48.9 | **246** | 5 | 47.4 | **106** | 90 | 49.9 | **1804** | 21 | 50.0 | **420** | 1 | 45.0 | **22** | 22 | 48.9 | **450** | 1 | 23.7 | **42** |
# 各 ISL 详细拆解

## ISL=4000, `ascend_950pr` (SOL), BS=1, TPOT=11.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.013 | 16.9% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (nvfp4)  → 单次 **0.0181 ms** × 61 层 = **1.102 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (nvfp4)  → 单次 **0.0133 ms** × 61 层 = **0.810 ms**<br>`generation_attention` (query_generation_mla, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0016 ms** × 61 层 = **0.101 ms** |
| Logits + Other | 1.468 | 12.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **1.4682 ms** × 1 层 = **1.468 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.323 | 2.7% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0026 ms** × 61 层 = **0.161 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0026 ms** × 61 层 = **0.161 ms** |
| * Elementwise / Norm | 0.004 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| * GEMM | 0.535 | 4.5% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0053 ms** × 61 层 = **0.325 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0035 ms** × 61 层 = **0.210 ms** |
| * MoE Communication | 0.035 | 0.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0003 ms** × 61 层 = **0.017 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0003 ms** × 61 层 = **0.017 ms** |
| * MoE Compute | 7.559 | 63.3% | `generation_moe` (query_moe, memory): MoE tok=4·topk=8, H=7168, I=2048, E=384/EP=4  → 单次 **0.1239 ms** × 61 层 = **7.559 ms** |
| **总计** | **11.938** | **100%** | |

> 通信合计:0.03 ms(0.3%)  — 计算合计:11.90 ms(99.7%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.805 ms, group_b=0.945 ms → 计入 max = 7.805 ms;被遮蔽的 group_b(0.945 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `b300_sxm` (SOL), BS=1074, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 22.451 | 44.9% | `generation_attention` (query_generation_mla, memory): attn b=1074 s=4176 n=?/n_kv=? h=?  → 单次 **0.3535 ms** × 61 层 = **21.562 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 1074×7168×7168 (nvfp4)  → 单次 **0.0084 ms** × 61 层 = **0.513 ms**<br>`generation_q_b_proj_gemm` (query_gemm, compute): GEMM 1074×24576×1536 (nvfp4)  → 单次 **0.0062 ms** × 61 层 = **0.377 ms** |
| Logits + Other | 1.123 | 2.2% | `generation_logits_gemm` (query_gemm, compute): GEMM 1074×163840×7168 (float16)  → 单次 **1.1212 ms** × 1 层 = **1.121 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 15,396,864B  → 单次 **0.0019 ms** × 1 层 = **0.002 ms** |
| * Attention | 0.735 | 1.5% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1,074, num_heads=64, quant_mode=fp8  → 单次 **0.0060 ms** × 61 层 = **0.367 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1,074, num_heads=64, quant_mode=fp8  → 单次 **0.0060 ms** × 61 层 = **0.367 ms** |
| * Elementwise / Norm | 0.939 | 1.9% | `generation_add_norm_1` (query_mem_op, memory): mem-op 61,587,456B  → 单次 **0.0077 ms** × 61 层 = **0.470 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 61,587,456B  → 单次 **0.0077 ms** × 61 层 = **0.470 ms** |
| * GEMM | 0.317 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1074×384×7168 (float16)  → 单次 **0.0027 ms** × 61 层 = **0.166 ms**<br>`generation_downscale_gemm` (query_gemm, compute): GEMM 1074×2112×7168 (nvfp4)  → 单次 **0.0025 ms** × 61 层 = **0.151 ms** |
| * MoE Communication | 14.610 | 29.2% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 123,174,912B on bw=900,000,000,000B/s  → 单次 **0.1198 ms** × 61 层 = **7.305 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 123,174,912B on bw=900,000,000,000B/s  → 单次 **0.1198 ms** × 61 层 = **7.305 ms** |
| * MoE Compute | 9.821 | 19.6% | `generation_moe` (query_moe, memory): MoE tok=8592·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1610 ms** × 61 层 = **9.821 ms** |
| **总计** | **49.997** | **100%** | |

> 通信合计:14.61 ms(29.2%)  — 计算合计:35.39 ms(70.8%)  — 通信/计算 = 0.41×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=24.597 ms, group_b=0.540 ms → 计入 max = 24.597 ms;被遮蔽的 group_b(0.540 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `mi308x` (SOL), BS=103, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.381 | 40.8% | `generation_attention` (query_generation_mla, compute): attn b=103 s=4176 n=?/n_kv=? h=?  → 单次 **0.2889 ms** × 61 层 = **17.623 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 103×7168×7168 (fp8)  → 单次 **0.0261 ms** × 61 层 = **1.590 ms**<br>`generation_q_b_proj_gemm` (query_gemm, compute): GEMM 103×24576×1536 (fp8)  → 单次 **0.0192 ms** × 61 层 = **1.168 ms** |
| Logits + Other | 1.192 | 2.4% | `generation_logits_gemm` (query_gemm, compute): GEMM 103×163840×7168 (float16)  → 单次 **1.1918 ms** × 1 层 = **1.192 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,476,608B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.260 | 0.5% | `generation_bmm_pre` (query_mla_bmm, compute): num_tokens=103, num_heads=64, quant_mode=fp8  → 单次 **0.0021 ms** × 61 层 = **0.130 ms**<br>`generation_bmm_post` (query_mla_bmm, compute): num_tokens=103, num_heads=64, quant_mode=fp8  → 单次 **0.0021 ms** × 61 层 = **0.130 ms** |
| * Elementwise / Norm | 0.136 | 0.3% | `generation_add_norm_1` (query_mem_op, memory): mem-op 5,906,432B  → 单次 **0.0011 ms** × 61 层 = **0.068 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 5,906,432B  → 单次 **0.0011 ms** × 61 层 = **0.068 ms** |
| * GEMM | 0.639 | 1.3% | `generation_downscale_gemm` (query_gemm, compute): GEMM 103×2112×7168 (fp8)  → 单次 **0.0077 ms** × 61 层 = **0.469 ms**<br>`generation_router_gemm` (query_gemm, compute): GEMM 103×384×7168 (float16)  → 单次 **0.0028 ms** × 61 层 = **0.170 ms** |
| * MoE Communication | 2.815 | 5.6% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 11,812,864B on bw=4.480e+11B/s  → 单次 **0.0231 ms** × 61 层 = **1.407 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 11,812,864B on bw=4.480e+11B/s  → 单次 **0.0231 ms** × 61 层 = **1.407 ms** |
| * MoE Compute | 24.524 | 49.1% | `generation_moe` (query_moe, memory): MoE tok=824·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.4020 ms** × 61 层 = **24.524 ms** |
| **总计** | **49.947** | **100%** | |

> 通信合计:2.81 ms(5.6%)  — 计算合计:47.13 ms(94.4%)  — 通信/计算 = 0.06×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=27.510 ms, group_b=1.378 ms → 计入 max = 27.510 ms;被遮蔽的 group_b(1.378 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h800_sxm` (SOL), BS=1, TPOT=9.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1.672 | 17.8% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0153 ms** × 61 层 = **0.936 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0113 ms** × 61 层 = **0.688 ms**<br>`generation_attention` (query_generation_mla, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0008 ms** × 61 层 = **0.048 ms** |
| Logits + Other | 0.701 | 7.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.7012 ms** × 1 层 = **0.701 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.154 | 1.6% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0013 ms** × 61 层 = **0.077 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0013 ms** × 61 层 = **0.077 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.376 | 4.0% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0045 ms** × 61 层 = **0.276 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0016 ms** × 61 层 = **0.101 ms** |
| * MoE Communication | 0.061 | 0.7% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0005 ms** × 61 层 = **0.031 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0005 ms** × 61 层 = **0.031 ms** |
| * MoE Compute | 6.418 | 68.4% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1052 ms** × 61 层 = **6.418 ms** |
| **总计** | **9.385** | **100%** | |

> 通信合计:0.06 ms(0.7%)  — 计算合计:9.32 ms(99.3%)  — 通信/计算 = 0.01×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.580 ms, group_b=0.803 ms → 计入 max = 6.580 ms;被遮蔽的 group_b(0.803 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `mi355x` (SOL), BS=861, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 18.216 | 36.5% | `generation_attention` (query_generation_mla, memory): attn b=861 s=4176 n=?/n_kv=? h=?  → 单次 **0.2834 ms** × 61 层 = **17.286 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 861×7168×7168 (nvfp4)  → 单次 **0.0088 ms** × 61 层 = **0.536 ms**<br>`generation_q_b_proj_gemm` (query_gemm, compute): GEMM 861×24576×1536 (nvfp4)  → 单次 **0.0065 ms** × 61 层 = **0.394 ms** |
| Logits + Other | 0.805 | 1.6% | `generation_logits_gemm` (query_gemm, compute): GEMM 861×163840×7168 (float16)  → 单次 **0.8036 ms** × 1 层 = **0.804 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,343,296B  → 单次 **0.0015 ms** × 1 层 = **0.002 ms** |
| * Attention | 0.602 | 1.2% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=861, num_heads=64, quant_mode=fp8  → 单次 **0.0049 ms** × 61 层 = **0.301 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=861, num_heads=64, quant_mode=fp8  → 单次 **0.0049 ms** × 61 层 = **0.301 ms** |
| * Elementwise / Norm | 0.753 | 1.5% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,373,184B  → 单次 **0.0062 ms** × 61 层 = **0.376 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,373,184B  → 单次 **0.0062 ms** × 61 层 = **0.376 ms** |
| * GEMM | 0.299 | 0.6% | `generation_downscale_gemm` (query_gemm, compute): GEMM 861×2112×7168 (nvfp4)  → 单次 **0.0026 ms** × 61 层 = **0.158 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 861×384×7168 (float16)  → 单次 **0.0023 ms** × 61 层 = **0.141 ms** |
| * MoE Communication | 19.611 | 39.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 98,746,368B on bw=5.375e+11B/s  → 单次 **0.1607 ms** × 61 层 = **9.806 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 98,746,368B on bw=5.375e+11B/s  → 单次 **0.1607 ms** × 61 层 = **9.806 ms** |
| * MoE Compute | 9.672 | 19.4% | `generation_moe` (query_moe, memory): MoE tok=6888·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1586 ms** × 61 层 = **9.672 ms** |
| **总计** | **49.958** | **100%** | |

> 通信合计:19.61 ms(39.3%)  — 计算合计:30.35 ms(60.7%)  — 通信/计算 = 0.65×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=29.424 ms, group_b=0.540 ms → 计入 max = 29.424 ms;被遮蔽的 group_b(0.540 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx_pro_6000` (SOL), BS=5, TPOT=43.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.422 | 5.5% | `generation_proj_gemm` (query_gemm, memory): GEMM 5×7168×7168 (nvfp4)  → 单次 **0.0181 ms** × 61 层 = **1.105 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 5×24576×1536 (nvfp4)  → 单次 **0.0133 ms** × 61 层 = **0.814 ms**<br>`generation_attention` (query_generation_mla, memory): attn b=5 s=4176 n=?/n_kv=? h=?  → 单次 **0.0082 ms** × 61 层 = **0.503 ms** |
| Logits + Other | 1.472 | 3.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 5×163840×7168 (float16)  → 单次 **1.4718 ms** × 1 层 = **1.472 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 71,680B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.336 | 0.8% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=5, num_heads=64, quant_mode=fp8  → 单次 **0.0028 ms** × 61 层 = **0.168 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=5, num_heads=64, quant_mode=fp8  → 单次 **0.0028 ms** × 61 层 = **0.168 ms** |
| * Elementwise / Norm | 0.022 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 286,720B  → 单次 **0.0002 ms** × 61 层 = **0.011 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 286,720B  → 单次 **0.0002 ms** × 61 层 = **0.011 ms** |
| * GEMM | 0.539 | 1.2% | `generation_downscale_gemm` (query_gemm, memory): GEMM 5×2112×7168 (nvfp4)  → 单次 **0.0053 ms** × 61 层 = **0.326 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 5×384×7168 (float16)  → 单次 **0.0035 ms** × 61 层 = **0.213 ms** |
| * MoE Communication | 1.275 | 2.9% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 573,440B on bw=48,000,000,000B/s  → 单次 **0.0105 ms** × 61 层 = **0.638 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 573,440B on bw=48,000,000,000B/s  → 单次 **0.0105 ms** × 61 层 = **0.638 ms** |
| * MoE Compute | 37.867 | 86.2% | `generation_moe` (query_moe, memory): MoE tok=40·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.6208 ms** × 61 层 = **37.867 ms** |
| **总计** | **43.934** | **100%** | |

> 通信合计:1.28 ms(2.9%)  — 计算合计:42.66 ms(97.1%)  — 通信/计算 = 0.03×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=39.355 ms, group_b=0.951 ms → 计入 max = 39.355 ms;被遮蔽的 group_b(0.951 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h20_96gb` (SOL), BS=1, TPOT=7.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1.562 | 19.9% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0125 ms** × 61 层 = **0.765 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0092 ms** × 61 层 = **0.562 ms**<br>`generation_attention` (query_generation_mla, compute): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0039 ms** × 61 层 = **0.235 ms** |
| Logits + Other | 0.573 | 7.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.5730 ms** × 1 层 = **0.573 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.126 | 1.6% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0010 ms** × 61 层 = **0.063 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0010 ms** × 61 层 = **0.063 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.308 | 3.9% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0037 ms** × 61 层 = **0.225 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0013 ms** × 61 层 = **0.082 ms** |
| * MoE Communication | 0.027 | 0.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 5.244 | 66.9% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.0860 ms** × 61 层 = **5.244 ms** |
| **总计** | **7.842** | **100%** | |

> 通信合计:0.03 ms(0.3%)  — 计算合计:7.81 ms(99.7%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.354 ms, group_b=0.656 ms → 计入 max = 5.354 ms;被遮蔽的 group_b(0.656 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h20` (SOL), BS=1, TPOT=7.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1.562 | 19.9% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0125 ms** × 61 层 = **0.765 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0092 ms** × 61 层 = **0.562 ms**<br>`generation_attention` (query_generation_mla, compute): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0039 ms** × 61 层 = **0.235 ms** |
| Logits + Other | 0.573 | 7.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.5730 ms** × 1 层 = **0.573 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.126 | 1.6% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0010 ms** × 61 层 = **0.063 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0010 ms** × 61 层 = **0.063 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.308 | 3.9% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0037 ms** × 61 层 = **0.225 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0013 ms** × 61 层 = **0.082 ms** |
| * MoE Communication | 0.027 | 0.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 5.244 | 66.9% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.0860 ms** × 61 层 = **5.244 ms** |
| **总计** | **7.842** | **100%** | |

> 通信合计:0.03 ms(0.3%)  — 计算合计:7.81 ms(99.7%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.354 ms, group_b=0.656 ms → 计入 max = 5.354 ms;被遮蔽的 group_b(0.656 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx_pro_5000` (SOL), BS=1, TPOT=14.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.403 | 16.7% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (nvfp4)  → 单次 **0.0215 ms** × 61 层 = **1.312 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (nvfp4)  → 单次 **0.0158 ms** × 61 层 = **0.964 ms**<br>`generation_attention` (query_generation_mla, compute): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0021 ms** × 61 层 = **0.127 ms** |
| Logits + Other | 1.748 | 12.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **1.7479 ms** × 1 层 = **1.748 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.384 | 2.7% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0032 ms** × 61 层 = **0.192 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0032 ms** × 61 层 = **0.192 ms** |
| * Elementwise / Norm | 0.005 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.003 ms** |
| * GEMM | 0.637 | 4.4% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.387 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0041 ms** × 61 层 = **0.251 ms** |
| * MoE Communication | 0.255 | 1.8% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms** |
| * MoE Compute | 8.999 | 62.4% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1475 ms** × 61 层 = **8.999 ms** |
| **总计** | **14.432** | **100%** | |

> 通信合计:0.26 ms(1.8%)  — 计算合计:14.18 ms(98.2%)  — 通信/计算 = 0.02×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=9.505 ms, group_b=1.125 ms → 计入 max = 9.505 ms;被遮蔽的 group_b(1.125 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `l20` (SOL), BS=1, TPOT=36.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.482 | 17.7% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0595 ms** × 61 层 = **3.629 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0437 ms** × 61 层 = **2.667 ms**<br>`generation_attention` (query_generation_mla, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0031 ms** × 61 层 = **0.186 ms** |
| Logits + Other | 2.719 | 7.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **2.7189 ms** × 1 层 = **2.719 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.598 | 1.6% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0049 ms** × 61 层 = **0.299 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0049 ms** × 61 层 = **0.299 ms** |
| * Elementwise / Norm | 0.008 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.004 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.004 ms** |
| * GEMM | 1.459 | 4.0% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0175 ms** × 61 层 = **1.069 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0064 ms** × 61 层 = **0.390 ms** |
| * MoE Communication | 0.490 | 1.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0040 ms** × 61 层 = **0.245 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0040 ms** × 61 层 = **0.245 ms** |
| * MoE Compute | 24.886 | 67.9% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.4080 ms** × 61 层 = **24.886 ms** |
| **总计** | **36.642** | **100%** | |

> 通信合计:0.49 ms(1.3%)  — 计算合计:36.15 ms(98.7%)  — 通信/计算 = 0.01×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=25.766 ms, group_b=3.112 ms → 计入 max = 25.766 ms;被遮蔽的 group_b(3.112 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx5090` (SOL), BS=1, TPOT=10.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1.789 | 16.5% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (nvfp4)  → 单次 **0.0161 ms** × 61 层 = **0.980 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (nvfp4)  → 单次 **0.0118 ms** × 61 层 = **0.720 ms**<br>`generation_attention` (query_generation_mla, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0015 ms** × 61 层 = **0.089 ms** |
| Logits + Other | 1.305 | 12.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **1.3051 ms** × 1 层 = **1.305 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.287 | 2.6% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0024 ms** × 61 层 = **0.144 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0024 ms** × 61 层 = **0.144 ms** |
| * Elementwise / Norm | 0.004 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| * GEMM | 0.476 | 4.4% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0047 ms** × 61 层 = **0.289 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0031 ms** × 61 层 = **0.187 ms** |
| * MoE Communication | 0.255 | 2.4% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms** |
| * MoE Compute | 6.719 | 62.0% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1102 ms** × 61 层 = **6.719 ms** |
| **总计** | **10.835** | **100%** | |

> 通信合计:0.26 ms(2.4%)  — 计算合计:10.58 ms(97.6%)  — 通信/计算 = 0.02×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.161 ms, group_b=0.840 ms → 计入 max = 7.161 ms;被遮蔽的 group_b(0.840 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx4090_48gb` (SOL), BS=1, TPOT=31.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.556 | 17.7% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0510 ms** × 61 层 = **3.110 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0375 ms** × 61 层 = **2.286 ms**<br>`generation_attention` (query_generation_mla, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0026 ms** × 61 层 = **0.160 ms** |
| Logits + Other | 2.331 | 7.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **2.3305 ms** × 1 层 = **2.331 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.513 | 1.6% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0042 ms** × 61 层 = **0.256 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0042 ms** × 61 层 = **0.256 ms** |
| * Elementwise / Norm | 0.007 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms** |
| * GEMM | 1.251 | 4.0% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0150 ms** × 61 层 = **0.917 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0055 ms** × 61 层 = **0.334 ms** |
| * MoE Communication | 0.437 | 1.4% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms** |
| * MoE Compute | 21.331 | 67.9% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.3497 ms** × 61 层 = **21.331 ms** |
| **总计** | **31.425** | **100%** | |

> 通信合计:0.44 ms(1.4%)  — 计算合计:30.99 ms(98.6%)  — 通信/计算 = 0.01×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=22.102 ms, group_b=2.667 ms → 计入 max = 22.102 ms;被遮蔽的 group_b(2.667 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `ppu_m530` (SOL), BS=101, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.622 | 31.3% | `generation_attention` (query_generation_mla, compute): attn b=101 s=4176 n=?/n_kv=? h=?  → 单次 **0.2342 ms** × 61 层 = **14.289 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 101×7168×7168 (nvfp4)  → 单次 **0.0124 ms** × 61 层 = **0.755 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 101×24576×1536 (nvfp4)  → 单次 **0.0095 ms** × 61 层 = **0.577 ms** |
| Logits + Other | 0.994 | 2.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 101×163840×7168 (float16)  → 单次 **0.9931 ms** × 1 层 = **0.993 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,447,936B  → 单次 **0.0006 ms** × 1 层 = **0.001 ms** |
| * Attention | 0.424 | 0.8% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=101, num_heads=64, quant_mode=fp8  → 单次 **0.0035 ms** × 61 层 = **0.212 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=101, num_heads=64, quant_mode=fp8  → 单次 **0.0035 ms** × 61 层 = **0.212 ms** |
| * Elementwise / Norm | 0.294 | 0.6% | `generation_add_norm_1` (query_mem_op, memory): mem-op 5,791,744B  → 单次 **0.0024 ms** × 61 层 = **0.147 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 5,791,744B  → 单次 **0.0024 ms** × 61 层 = **0.147 ms** |
| * GEMM | 0.409 | 0.8% | `generation_downscale_gemm` (query_gemm, memory): GEMM 101×2112×7168 (nvfp4)  → 单次 **0.0038 ms** × 61 层 = **0.230 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 101×384×7168 (float16)  → 单次 **0.0029 ms** × 61 层 = **0.179 ms** |
| * MoE Communication | 27.822 | 55.7% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 92,667,904B on bw=400,000,000,000B/s  → 单次 **0.2280 ms** × 61 层 = **13.911 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 92,667,904B on bw=400,000,000,000B/s  → 单次 **0.2280 ms** × 61 层 = **13.911 ms** |
| * MoE Compute | 4.421 | 8.8% | `generation_moe` (query_moe, compute): MoE tok=6464·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0725 ms** × 61 层 = **4.421 ms** |
| **总计** | **49.985** | **100%** | |

> 通信合计:27.82 ms(55.7%)  — 计算合计:22.16 ms(44.3%)  — 通信/计算 = 1.26×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=32.422 ms, group_b=0.691 ms → 计入 max = 32.422 ms;被遮蔽的 group_b(0.691 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `ppu_m890p` (SOL), BS=188, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16.966 | 34.0% | `generation_attention` (query_generation_mla, compute): attn b=188 s=4176 n=?/n_kv=? h=?  → 单次 **0.2579 ms** × 61 层 = **15.734 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 188×7168×7168 (nvfp4)  → 单次 **0.0116 ms** × 61 层 = **0.710 ms**<br>`generation_q_b_proj_gemm` (query_gemm, compute): GEMM 188×24576×1536 (nvfp4)  → 单次 **0.0086 ms** × 61 层 = **0.522 ms** |
| Logits + Other | 1.065 | 2.1% | `generation_logits_gemm` (query_gemm, compute): GEMM 188×163840×7168 (float16)  → 单次 **1.0640 ms** × 1 层 = **1.064 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 2,695,168B  → 单次 **0.0008 ms** × 1 层 = **0.001 ms** |
| * Attention | 0.427 | 0.9% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=188, num_heads=64, quant_mode=fp8  → 单次 **0.0035 ms** × 61 层 = **0.213 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=188, num_heads=64, quant_mode=fp8  → 单次 **0.0035 ms** × 61 层 = **0.213 ms** |
| * Elementwise / Norm | 0.387 | 0.8% | `generation_add_norm_1` (query_mem_op, memory): mem-op 10,780,672B  → 单次 **0.0032 ms** × 61 层 = **0.193 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 10,780,672B  → 单次 **0.0032 ms** × 61 层 = **0.193 ms** |
| * GEMM | 0.361 | 0.7% | `generation_downscale_gemm` (query_gemm, compute): GEMM 188×2112×7168 (nvfp4)  → 单次 **0.0034 ms** × 61 层 = **0.209 ms**<br>`generation_router_gemm` (query_gemm, compute): GEMM 188×384×7168 (float16)  → 单次 **0.0025 ms** × 61 层 = **0.152 ms** |
| * MoE Communication | 25.894 | 51.8% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 172,490,752B on bw=800,000,000,000B/s  → 单次 **0.2122 ms** × 61 层 = **12.947 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 172,490,752B on bw=800,000,000,000B/s  → 单次 **0.2122 ms** × 61 层 = **12.947 ms** |
| * MoE Compute | 4.868 | 9.7% | `generation_moe` (query_moe, compute): MoE tok=12032·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0798 ms** × 61 层 = **4.868 ms** |
| **总计** | **49.967** | **100%** | |

> 通信合计:25.89 ms(51.8%)  — 计算合计:24.07 ms(48.2%)  — 通信/计算 = 1.08×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=30.914 ms, group_b=0.650 ms → 计入 max = 30.914 ms;被遮蔽的 group_b(0.650 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx4090` (SOL), BS=1, TPOT=31.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.556 | 17.7% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0510 ms** × 61 层 = **3.110 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0375 ms** × 61 层 = **2.286 ms**<br>`generation_attention` (query_generation_mla, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0026 ms** × 61 层 = **0.160 ms** |
| Logits + Other | 2.331 | 7.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **2.3305 ms** × 1 层 = **2.331 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.513 | 1.6% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0042 ms** × 61 层 = **0.256 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0042 ms** × 61 层 = **0.256 ms** |
| * Elementwise / Norm | 0.007 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms** |
| * GEMM | 1.251 | 4.0% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0150 ms** × 61 层 = **0.917 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0055 ms** × 61 层 = **0.334 ms** |
| * MoE Communication | 0.437 | 1.4% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms** |
| * MoE Compute | 21.331 | 67.9% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.3497 ms** × 61 层 = **21.331 ms** |
| **总计** | **31.425** | **100%** | |

> 通信合计:0.44 ms(1.4%)  — 计算合计:30.99 ms(98.6%)  — 通信/计算 = 0.01×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=22.102 ms, group_b=2.667 ms → 计入 max = 22.102 ms;被遮蔽的 group_b(2.667 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h100_sxm` (SOL), BS=1, TPOT=9.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1.672 | 17.9% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0153 ms** × 61 层 = **0.936 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0113 ms** × 61 层 = **0.688 ms**<br>`generation_attention` (query_generation_mla, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0008 ms** × 61 层 = **0.048 ms** |
| Logits + Other | 0.701 | 7.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.7012 ms** × 1 层 = **0.701 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.154 | 1.6% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0013 ms** × 61 层 = **0.077 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0013 ms** × 61 层 = **0.077 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.376 | 4.0% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0045 ms** × 61 层 = **0.276 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0016 ms** × 61 层 = **0.101 ms** |
| * MoE Communication | 0.027 | 0.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 6.418 | 68.6% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1052 ms** × 61 层 = **6.418 ms** |
| **总计** | **9.351** | **100%** | |

> 通信合计:0.03 ms(0.3%)  — 计算合计:9.32 ms(99.7%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.546 ms, group_b=0.803 ms → 计入 max = 6.546 ms;被遮蔽的 group_b(0.803 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `ppu_m890l` (SOL), BS=181, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.699 | 35.4% | `generation_attention` (query_generation_mla, compute): attn b=181 s=4176 n=?/n_kv=? h=?  → 单次 **0.2691 ms** × 61 层 = **16.414 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 181×7168×7168 (nvfp4)  → 单次 **0.0121 ms** × 61 层 = **0.741 ms**<br>`generation_q_b_proj_gemm` (query_gemm, compute): GEMM 181×24576×1536 (nvfp4)  → 单次 **0.0089 ms** × 61 层 = **0.544 ms** |
| Logits + Other | 1.111 | 2.2% | `generation_logits_gemm` (query_gemm, compute): GEMM 181×163840×7168 (float16)  → 单次 **1.1100 ms** × 1 层 = **1.110 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 2,594,816B  → 单次 **0.0008 ms** × 1 层 = **0.001 ms** |
| * Attention | 0.417 | 0.8% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=181, num_heads=64, quant_mode=fp8  → 单次 **0.0034 ms** × 61 层 = **0.208 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=181, num_heads=64, quant_mode=fp8  → 单次 **0.0034 ms** × 61 层 = **0.208 ms** |
| * Elementwise / Norm | 0.372 | 0.7% | `generation_add_norm_1` (query_mem_op, memory): mem-op 10,379,264B  → 单次 **0.0031 ms** × 61 层 = **0.186 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 10,379,264B  → 单次 **0.0031 ms** × 61 层 = **0.186 ms** |
| * GEMM | 0.377 | 0.8% | `generation_downscale_gemm` (query_gemm, compute): GEMM 181×2112×7168 (nvfp4)  → 单次 **0.0036 ms** × 61 层 = **0.218 ms**<br>`generation_router_gemm` (query_gemm, compute): GEMM 181×384×7168 (float16)  → 单次 **0.0026 ms** × 61 层 = **0.159 ms** |
| * MoE Communication | 24.930 | 49.9% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 166,068,224B on bw=800,000,000,000B/s  → 单次 **0.2043 ms** × 61 层 = **12.465 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 166,068,224B on bw=800,000,000,000B/s  → 单次 **0.2043 ms** × 61 层 = **12.465 ms** |
| * MoE Compute | 5.078 | 10.2% | `generation_moe` (query_moe, compute): MoE tok=11584·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0833 ms** × 61 层 = **5.078 ms** |
| **总计** | **49.983** | **100%** | |

> 通信合计:24.93 ms(49.9%)  — 计算合计:25.05 ms(50.1%)  — 通信/计算 = 1.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=30.167 ms, group_b=0.675 ms → 计入 max = 30.167 ms;被遮蔽的 group_b(0.675 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h200_sxm` (SOL), BS=1, TPOT=6.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1.168 | 17.9% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.653 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0079 ms** × 61 层 = **0.480 ms**<br>`generation_attention` (query_generation_mla, compute): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0006 ms** × 61 层 = **0.035 ms** |
| Logits + Other | 0.489 | 7.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.4894 ms** × 1 层 = **0.489 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.108 | 1.6% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0009 ms** × 61 层 = **0.054 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0009 ms** × 61 层 = **0.054 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.263 | 4.0% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0032 ms** × 61 层 = **0.193 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0012 ms** × 61 层 = **0.070 ms** |
| * MoE Communication | 0.027 | 0.4% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 4.480 | 68.5% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.0734 ms** × 61 层 = **4.480 ms** |
| **总计** | **6.536** | **100%** | |

> 通信合计:0.03 ms(0.4%)  — 计算合计:6.51 ms(99.6%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=4.577 ms, group_b=0.560 ms → 计入 max = 4.577 ms;被遮蔽的 group_b(0.560 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `b200_sxm` (SOL), BS=693, TPOT=35.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14.750 | 41.2% | `generation_attention` (query_generation_mla, memory): attn b=693 s=4176 n=?/n_kv=? h=?  → 单次 **0.2281 ms** × 61 层 = **13.913 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 693×7168×7168 (nvfp4)  → 单次 **0.0079 ms** × 61 层 = **0.483 ms**<br>`generation_q_b_proj_gemm` (query_gemm, compute): GEMM 693×24576×1536 (nvfp4)  → 单次 **0.0058 ms** × 61 层 = **0.355 ms** |
| Logits + Other | 0.725 | 2.0% | `generation_logits_gemm` (query_gemm, compute): GEMM 693×163840×7168 (float16)  → 单次 **0.7234 ms** × 1 层 = **0.723 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 9,934,848B  → 单次 **0.0012 ms** × 1 层 = **0.001 ms** |
| * Attention | 0.497 | 1.4% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=693, num_heads=64, quant_mode=fp8  → 单次 **0.0041 ms** × 61 层 = **0.248 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=693, num_heads=64, quant_mode=fp8  → 单次 **0.0041 ms** × 61 层 = **0.248 ms** |
| * Elementwise / Norm | 0.606 | 1.7% | `generation_add_norm_1` (query_mem_op, memory): mem-op 39,739,392B  → 单次 **0.0050 ms** × 61 层 = **0.303 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 39,739,392B  → 单次 **0.0050 ms** × 61 层 = **0.303 ms** |
| * GEMM | 0.264 | 0.7% | `generation_downscale_gemm` (query_gemm, compute): GEMM 693×2112×7168 (nvfp4)  → 单次 **0.0023 ms** × 61 层 = **0.142 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 693×384×7168 (float16)  → 单次 **0.0020 ms** × 61 层 = **0.122 ms** |
| * MoE Communication | 9.427 | 26.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 79,478,784B on bw=900,000,000,000B/s  → 单次 **0.0773 ms** × 61 层 = **4.714 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 79,478,784B on bw=900,000,000,000B/s  → 单次 **0.0773 ms** × 61 层 = **4.714 ms** |
| * MoE Compute | 9.554 | 26.7% | `generation_moe` (query_moe, memory): MoE tok=5544·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1566 ms** × 61 层 = **9.554 ms** |
| **总计** | **35.822** | **100%** | |

> 通信合计:9.43 ms(26.3%)  — 计算合计:26.40 ms(73.7%)  — 通信/计算 = 0.36×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=19.103 ms, group_b=0.479 ms → 计入 max = 19.103 ms;被遮蔽的 group_b(0.479 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `gb300` (SOL), BS=330, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.065 | 14.2% | `generation_attention` (query_generation_mla, memory): attn b=330 s=4176 n=?/n_kv=? h=?  → 单次 **0.1086 ms** × 61 层 = **6.625 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 330×7168×7168 (nvfp4)  → 单次 **0.0039 ms** × 61 层 = **0.241 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 330×24576×1536 (nvfp4)  → 单次 **0.0033 ms** × 61 层 = **0.199 ms** |
| Logits + Other | 0.311 | 0.6% | `generation_logits_gemm` (query_gemm, compute): GEMM 330×163840×7168 (float16)  → 单次 **0.3100 ms** × 1 层 = **0.310 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 4,730,880B  → 单次 **0.0006 ms** × 1 层 = **0.001 ms** |
| * Attention | 0.270 | 0.5% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=330, num_heads=64, quant_mode=fp8  → 单次 **0.0022 ms** × 61 层 = **0.135 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=330, num_heads=64, quant_mode=fp8  → 单次 **0.0022 ms** × 61 层 = **0.135 ms** |
| * Elementwise / Norm | 0.289 | 0.6% | `generation_add_norm_1` (query_mem_op, memory): mem-op 18,923,520B  → 单次 **0.0024 ms** × 61 层 = **0.144 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 18,923,520B  → 单次 **0.0024 ms** × 61 层 = **0.144 ms** |
| * GEMM | 0.158 | 0.3% | `generation_router_gemm` (query_gemm, memory): GEMM 330×384×7168 (float16)  → 单次 **0.0013 ms** × 61 层 = **0.080 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 330×2112×7168 (nvfp4)  → 单次 **0.0013 ms** × 61 层 = **0.078 ms** |
| * MoE Communication | 40.402 | 81.0% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 302,776,320B on bw=900,000,000,000B/s  → 单次 **0.3312 ms** × 61 层 = **20.201 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 302,776,320B on bw=900,000,000,000B/s  → 单次 **0.3312 ms** × 61 层 = **20.201 ms** |
| * MoE Compute | 1.365 | 2.7% | `generation_moe` (query_moe, memory): MoE tok=21120·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0224 ms** × 61 层 = **1.365 ms** |
| **总计** | **49.859** | **100%** | |

> 通信合计:40.40 ms(81.0%)  — 计算合计:9.46 ms(19.0%)  — 通信/计算 = 4.27×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=41.847 ms, group_b=0.249 ms → 计入 max = 41.847 ms;被遮蔽的 group_b(0.249 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `gb200` (SOL), BS=330, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.065 | 14.2% | `generation_attention` (query_generation_mla, memory): attn b=330 s=4176 n=?/n_kv=? h=?  → 单次 **0.1086 ms** × 61 层 = **6.625 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 330×7168×7168 (nvfp4)  → 单次 **0.0039 ms** × 61 层 = **0.241 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 330×24576×1536 (nvfp4)  → 单次 **0.0033 ms** × 61 层 = **0.199 ms** |
| Logits + Other | 0.311 | 0.6% | `generation_logits_gemm` (query_gemm, compute): GEMM 330×163840×7168 (float16)  → 单次 **0.3100 ms** × 1 层 = **0.310 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 4,730,880B  → 单次 **0.0006 ms** × 1 层 = **0.001 ms** |
| * Attention | 0.270 | 0.5% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=330, num_heads=64, quant_mode=fp8  → 单次 **0.0022 ms** × 61 层 = **0.135 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=330, num_heads=64, quant_mode=fp8  → 单次 **0.0022 ms** × 61 层 = **0.135 ms** |
| * Elementwise / Norm | 0.289 | 0.6% | `generation_add_norm_1` (query_mem_op, memory): mem-op 18,923,520B  → 单次 **0.0024 ms** × 61 层 = **0.144 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 18,923,520B  → 单次 **0.0024 ms** × 61 层 = **0.144 ms** |
| * GEMM | 0.158 | 0.3% | `generation_router_gemm` (query_gemm, memory): GEMM 330×384×7168 (float16)  → 单次 **0.0013 ms** × 61 层 = **0.080 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 330×2112×7168 (nvfp4)  → 单次 **0.0013 ms** × 61 层 = **0.078 ms** |
| * MoE Communication | 40.402 | 80.9% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 302,776,320B on bw=900,000,000,000B/s  → 单次 **0.3312 ms** × 61 层 = **20.201 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 302,776,320B on bw=900,000,000,000B/s  → 单次 **0.3312 ms** × 61 层 = **20.201 ms** |
| * MoE Compute | 1.418 | 2.8% | `generation_moe` (query_moe, compute): MoE tok=21120·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0233 ms** × 61 层 = **1.418 ms** |
| **总计** | **49.912** | **100%** | |

> 通信合计:40.40 ms(80.9%)  — 计算合计:9.51 ms(19.1%)  — 通信/计算 = 4.25×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=41.900 ms, group_b=0.249 ms → 计入 max = 41.900 ms;被遮蔽的 group_b(0.249 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h20` (SOL), BS=1, TPOT=9.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.169 | 33.5% | `generation_attention` (query_generation_mla, compute): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0302 ms** × 61 层 = **1.842 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0125 ms** × 61 层 = **0.765 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0092 ms** × 61 层 = **0.562 ms** |
| Logits + Other | 0.573 | 6.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.5730 ms** × 1 层 = **0.573 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.126 | 1.3% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0010 ms** × 61 层 = **0.063 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0010 ms** × 61 层 = **0.063 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.308 | 3.3% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0037 ms** × 61 层 = **0.225 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0013 ms** × 61 层 = **0.082 ms** |
| * MoE Communication | 0.027 | 0.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 5.244 | 55.5% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.0860 ms** × 61 层 = **5.244 ms** |
| **总计** | **9.449** | **100%** | |

> 通信合计:0.03 ms(0.3%)  — 计算合计:9.42 ms(99.7%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.354 ms, group_b=0.656 ms → 计入 max = 5.354 ms;被遮蔽的 group_b(0.656 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `b200_sxm` (SOL), BS=91, TPOT=24.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.416 | 55.0% | `generation_attention` (query_generation_mla, memory): attn b=91 s=32176 n=?/n_kv=? h=?  → 单次 **0.2134 ms** × 61 层 = **13.018 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 91×7168×7168 (nvfp4)  → 单次 **0.0037 ms** × 61 层 = **0.226 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 91×24576×1536 (nvfp4)  → 单次 **0.0028 ms** × 61 层 = **0.172 ms** |
| Logits + Other | 0.298 | 1.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 91×163840×7168 (float16)  → 单次 **0.2975 ms** × 1 层 = **0.297 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,304,576B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.121 | 0.5% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=91, num_heads=64, quant_mode=fp8  → 单次 **0.0010 ms** × 61 层 = **0.060 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=91, num_heads=64, quant_mode=fp8  → 单次 **0.0010 ms** × 61 层 = **0.060 ms** |
| * Elementwise / Norm | 0.080 | 0.3% | `generation_add_norm_1` (query_mem_op, memory): mem-op 5,218,304B  → 单次 **0.0007 ms** × 61 层 = **0.040 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 5,218,304B  → 单次 **0.0007 ms** × 61 层 = **0.040 ms** |
| * GEMM | 0.121 | 0.5% | `generation_downscale_gemm` (query_gemm, memory): GEMM 91×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.069 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 91×384×7168 (float16)  → 单次 **0.0009 ms** × 61 层 = **0.052 ms** |
| * MoE Communication | 1.238 | 5.1% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 10,436,608B on bw=900,000,000,000B/s  → 单次 **0.0101 ms** × 61 层 = **0.619 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 10,436,608B on bw=900,000,000,000B/s  → 单次 **0.0101 ms** × 61 层 = **0.619 ms** |
| * MoE Compute | 9.131 | 37.4% | `generation_moe` (query_moe, memory): MoE tok=728·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1497 ms** × 61 层 = **9.131 ms** |
| **总计** | **24.403** | **100%** | |

> 通信合计:1.24 ms(5.1%)  — 计算合计:23.17 ms(94.9%)  — 通信/计算 = 0.05×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.421 ms, group_b=0.205 ms → 计入 max = 10.421 ms;被遮蔽的 group_b(0.205 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h20_96gb` (SOL), BS=1, TPOT=9.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.169 | 33.5% | `generation_attention` (query_generation_mla, compute): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0302 ms** × 61 层 = **1.842 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0125 ms** × 61 层 = **0.765 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0092 ms** × 61 层 = **0.562 ms** |
| Logits + Other | 0.573 | 6.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.5730 ms** × 1 层 = **0.573 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.126 | 1.3% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0010 ms** × 61 层 = **0.063 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0010 ms** × 61 层 = **0.063 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.308 | 3.3% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0037 ms** × 61 层 = **0.225 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0013 ms** × 61 层 = **0.082 ms** |
| * MoE Communication | 0.027 | 0.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 5.244 | 55.5% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.0860 ms** × 61 层 = **5.244 ms** |
| **总计** | **9.449** | **100%** | |

> 通信合计:0.03 ms(0.3%)  — 计算合计:9.42 ms(99.7%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.354 ms, group_b=0.656 ms → 计入 max = 5.354 ms;被遮蔽的 group_b(0.656 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `b300_sxm` (SOL), BS=193, TPOT=40.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 28.025 | 69.0% | `generation_attention` (query_generation_mla, memory): attn b=193 s=32176 n=?/n_kv=? h=?  → 单次 **0.4526 ms** × 61 层 = **27.609 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 193×7168×7168 (nvfp4)  → 单次 **0.0038 ms** × 61 层 = **0.232 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 193×24576×1536 (nvfp4)  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| Logits + Other | 0.302 | 0.7% | `generation_logits_gemm` (query_gemm, memory): GEMM 193×163840×7168 (float16)  → 单次 **0.3019 ms** × 1 层 = **0.302 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 2,766,848B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.185 | 0.5% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=193, num_heads=64, quant_mode=fp8  → 单次 **0.0015 ms** × 61 层 = **0.092 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=193, num_heads=64, quant_mode=fp8  → 单次 **0.0015 ms** × 61 层 = **0.092 ms** |
| * Elementwise / Norm | 0.169 | 0.4% | `generation_add_norm_1` (query_mem_op, memory): mem-op 11,067,392B  → 单次 **0.0014 ms** × 61 层 = **0.084 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 11,067,392B  → 单次 **0.0014 ms** × 61 层 = **0.084 ms** |
| * GEMM | 0.137 | 0.3% | `generation_downscale_gemm` (query_gemm, memory): GEMM 193×2112×7168 (nvfp4)  → 单次 **0.0012 ms** × 61 层 = **0.073 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 193×384×7168 (float16)  → 单次 **0.0011 ms** × 61 层 = **0.064 ms** |
| * MoE Communication | 2.625 | 6.5% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 22,134,784B on bw=900,000,000,000B/s  → 单次 **0.0215 ms** × 61 层 = **1.313 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 22,134,784B on bw=900,000,000,000B/s  → 单次 **0.0215 ms** × 61 层 = **1.313 ms** |
| * MoE Compute | 9.202 | 22.6% | `generation_moe` (query_moe, memory): MoE tok=1544·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1509 ms** × 61 层 = **9.202 ms** |
| **总计** | **40.645** | **100%** | |

> 通信合计:2.63 ms(6.5%)  — 计算合计:38.02 ms(93.5%)  — 通信/计算 = 0.07×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=11.892 ms, group_b=0.224 ms → 计入 max = 11.892 ms;被遮蔽的 group_b(0.224 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `gb200` (SOL), BS=151, TPOT=42.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 22.009 | 51.8% | `generation_attention` (query_generation_mla, memory): attn b=151 s=32176 n=?/n_kv=? h=?  → 单次 **0.3541 ms** × 61 层 = **21.601 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 151×7168×7168 (nvfp4)  → 单次 **0.0038 ms** × 61 层 = **0.230 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 151×24576×1536 (nvfp4)  → 单次 **0.0029 ms** × 61 层 = **0.179 ms** |
| Logits + Other | 0.300 | 0.7% | `generation_logits_gemm` (query_gemm, memory): GEMM 151×163840×7168 (float16)  → 单次 **0.3001 ms** × 1 层 = **0.300 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 2,164,736B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.158 | 0.4% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=151, num_heads=64, quant_mode=fp8  → 单次 **0.0013 ms** × 61 层 = **0.079 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=151, num_heads=64, quant_mode=fp8  → 单次 **0.0013 ms** × 61 层 = **0.079 ms** |
| * Elementwise / Norm | 0.132 | 0.3% | `generation_add_norm_1` (query_mem_op, memory): mem-op 8,658,944B  → 单次 **0.0011 ms** × 61 层 = **0.066 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 8,658,944B  → 单次 **0.0011 ms** × 61 层 = **0.066 ms** |
| * GEMM | 0.130 | 0.3% | `generation_downscale_gemm` (query_gemm, memory): GEMM 151×2112×7168 (nvfp4)  → 单次 **0.0012 ms** × 61 层 = **0.071 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 151×384×7168 (float16)  → 单次 **0.0010 ms** × 61 层 = **0.059 ms** |
| * MoE Communication | 18.487 | 43.5% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 138,543,104B on bw=900,000,000,000B/s  → 单次 **0.1515 ms** × 61 层 = **9.243 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 138,543,104B on bw=900,000,000,000B/s  → 单次 **0.1515 ms** × 61 层 = **9.243 ms** |
| * MoE Compute | 1.239 | 2.9% | `generation_moe` (query_moe, memory): MoE tok=9664·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0203 ms** × 61 层 = **1.239 ms** |
| **总计** | **42.457** | **100%** | |

> 通信合计:18.49 ms(43.5%)  — 计算合计:23.97 ms(56.5%)  — 通信/计算 = 0.77×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=19.786 ms, group_b=0.216 ms → 计入 max = 19.786 ms;被遮蔽的 group_b(0.216 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `mi355x` (SOL), BS=193, TPOT=42.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 28.025 | 66.1% | `generation_attention` (query_generation_mla, memory): attn b=193 s=32176 n=?/n_kv=? h=?  → 单次 **0.4526 ms** × 61 层 = **27.609 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 193×7168×7168 (nvfp4)  → 单次 **0.0038 ms** × 61 层 = **0.232 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 193×24576×1536 (nvfp4)  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| Logits + Other | 0.302 | 0.7% | `generation_logits_gemm` (query_gemm, memory): GEMM 193×163840×7168 (float16)  → 单次 **0.3019 ms** × 1 层 = **0.302 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 2,766,848B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.185 | 0.4% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=193, num_heads=64, quant_mode=fp8  → 单次 **0.0015 ms** × 61 层 = **0.092 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=193, num_heads=64, quant_mode=fp8  → 单次 **0.0015 ms** × 61 层 = **0.092 ms** |
| * Elementwise / Norm | 0.169 | 0.4% | `generation_add_norm_1` (query_mem_op, memory): mem-op 11,067,392B  → 单次 **0.0014 ms** × 61 层 = **0.084 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 11,067,392B  → 单次 **0.0014 ms** × 61 层 = **0.084 ms** |
| * GEMM | 0.137 | 0.3% | `generation_downscale_gemm` (query_gemm, memory): GEMM 193×2112×7168 (nvfp4)  → 单次 **0.0012 ms** × 61 层 = **0.073 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 193×384×7168 (float16)  → 单次 **0.0011 ms** × 61 层 = **0.064 ms** |
| * MoE Communication | 4.396 | 10.4% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 22,134,784B on bw=5.375e+11B/s  → 单次 **0.0360 ms** × 61 层 = **2.198 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 22,134,784B on bw=5.375e+11B/s  → 单次 **0.0360 ms** × 61 层 = **2.198 ms** |
| * MoE Compute | 9.202 | 21.7% | `generation_moe` (query_moe, memory): MoE tok=1544·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1509 ms** × 61 层 = **9.202 ms** |
| **总计** | **42.416** | **100%** | |

> 通信合计:4.40 ms(10.4%)  — 计算合计:38.02 ms(89.6%)  — 通信/计算 = 0.12×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=13.663 ms, group_b=0.224 ms → 计入 max = 13.663 ms;被遮蔽的 group_b(0.224 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `mi308x` (SOL), BS=17, TPOT=49.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.862 | 48.2% | `generation_attention` (query_generation_mla, compute): attn b=17 s=32176 n=?/n_kv=? h=?  → 单次 **0.3742 ms** × 61 层 = **22.828 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 17×7168×7168 (fp8)  → 单次 **0.0097 ms** × 61 层 = **0.594 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 17×24576×1536 (fp8)  → 单次 **0.0072 ms** × 61 层 = **0.440 ms** |
| Logits + Other | 0.444 | 0.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 17×163840×7168 (float16)  → 单次 **0.4443 ms** × 1 层 = **0.444 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 243,712B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.113 | 0.2% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=17, num_heads=64, quant_mode=fp8  → 单次 **0.0009 ms** × 61 层 = **0.056 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=17, num_heads=64, quant_mode=fp8  → 单次 **0.0009 ms** × 61 层 = **0.056 ms** |
| * Elementwise / Norm | 0.022 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 974,848B  → 单次 **0.0002 ms** × 61 层 = **0.011 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 974,848B  → 单次 **0.0002 ms** × 61 层 = **0.011 ms** |
| * GEMM | 0.242 | 0.5% | `generation_downscale_gemm` (query_gemm, memory): GEMM 17×2112×7168 (fp8)  → 单次 **0.0029 ms** × 61 层 = **0.176 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 17×384×7168 (float16)  → 单次 **0.0011 ms** × 61 层 = **0.066 ms** |
| * MoE Communication | 0.465 | 0.9% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 1,949,696B on bw=4.480e+11B/s  → 单次 **0.0038 ms** × 61 层 = **0.232 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 1,949,696B on bw=4.480e+11B/s  → 单次 **0.0038 ms** × 61 层 = **0.232 ms** |
| * MoE Compute | 24.362 | 49.2% | `generation_moe` (query_moe, memory): MoE tok=136·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.3994 ms** × 61 层 = **24.362 ms** |
| **总计** | **49.510** | **100%** | |

> 通信合计:0.46 ms(0.9%)  — 计算合计:49.05 ms(99.1%)  — 通信/计算 = 0.01×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=24.893 ms, group_b=0.513 ms → 计入 max = 24.893 ms;被遮蔽的 group_b(0.513 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h800_sxm` (SOL), BS=1, TPOT=9.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1.965 | 20.3% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0153 ms** × 61 层 = **0.936 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0113 ms** × 61 层 = **0.688 ms**<br>`generation_attention` (query_generation_mla, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0056 ms** × 61 层 = **0.342 ms** |
| Logits + Other | 0.701 | 7.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.7012 ms** × 1 层 = **0.701 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.154 | 1.6% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0013 ms** × 61 层 = **0.077 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0013 ms** × 61 层 = **0.077 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.376 | 3.9% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0045 ms** × 61 层 = **0.276 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0016 ms** × 61 层 = **0.101 ms** |
| * MoE Communication | 0.061 | 0.6% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0005 ms** × 61 层 = **0.031 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0005 ms** × 61 层 = **0.031 ms** |
| * MoE Compute | 6.418 | 66.3% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1052 ms** × 61 层 = **6.418 ms** |
| **总计** | **9.679** | **100%** | |

> 通信合计:0.06 ms(0.6%)  — 计算合计:9.62 ms(99.4%)  — 通信/计算 = 0.01×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.580 ms, group_b=0.803 ms → 计入 max = 6.580 ms;被遮蔽的 group_b(0.803 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx4090_48gb` (SOL), BS=1, TPOT=32.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.532 | 20.2% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0510 ms** × 61 层 = **3.110 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0375 ms** × 61 层 = **2.286 ms**<br>`generation_attention` (query_generation_mla, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0186 ms** × 61 层 = **1.136 ms** |
| Logits + Other | 2.331 | 7.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **2.3305 ms** × 1 层 = **2.331 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.513 | 1.6% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0042 ms** × 61 层 = **0.256 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0042 ms** × 61 层 = **0.256 ms** |
| * Elementwise / Norm | 0.007 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms** |
| * GEMM | 1.251 | 3.9% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0150 ms** × 61 层 = **0.917 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0055 ms** × 61 层 = **0.334 ms** |
| * MoE Communication | 0.437 | 1.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms** |
| * MoE Compute | 21.331 | 65.8% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.3497 ms** × 61 层 = **21.331 ms** |
| **总计** | **32.401** | **100%** | |

> 通信合计:0.44 ms(1.3%)  — 计算合计:31.96 ms(98.7%)  — 通信/计算 = 0.01×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=22.102 ms, group_b=2.667 ms → 计入 max = 22.102 ms;被遮蔽的 group_b(2.667 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx5090` (SOL), BS=1, TPOT=11.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.351 | 20.6% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (nvfp4)  → 单次 **0.0161 ms** × 61 层 = **0.980 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (nvfp4)  → 单次 **0.0118 ms** × 61 层 = **0.720 ms**<br>`generation_attention` (query_generation_mla, compute): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0107 ms** × 61 层 = **0.651 ms** |
| Logits + Other | 1.305 | 11.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **1.3051 ms** × 1 层 = **1.305 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.287 | 2.5% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0024 ms** × 61 层 = **0.144 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0024 ms** × 61 层 = **0.144 ms** |
| * Elementwise / Norm | 0.004 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| * GEMM | 0.476 | 4.2% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0047 ms** × 61 层 = **0.289 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0031 ms** × 61 层 = **0.187 ms** |
| * MoE Communication | 0.255 | 2.2% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms** |
| * MoE Compute | 6.719 | 59.0% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1102 ms** × 61 层 = **6.719 ms** |
| **总计** | **11.397** | **100%** | |

> 通信合计:0.26 ms(2.2%)  — 计算合计:11.14 ms(97.8%)  — 通信/计算 = 0.02×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.161 ms, group_b=0.840 ms → 计入 max = 7.161 ms;被遮蔽的 group_b(0.840 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h100_sxm` (SOL), BS=1, TPOT=9.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1.965 | 20.4% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0153 ms** × 61 层 = **0.936 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0113 ms** × 61 层 = **0.688 ms**<br>`generation_attention` (query_generation_mla, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0056 ms** × 61 层 = **0.342 ms** |
| Logits + Other | 0.701 | 7.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.7012 ms** × 1 层 = **0.701 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.154 | 1.6% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0013 ms** × 61 层 = **0.077 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0013 ms** × 61 层 = **0.077 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.376 | 3.9% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0045 ms** × 61 层 = **0.276 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0016 ms** × 61 层 = **0.101 ms** |
| * MoE Communication | 0.027 | 0.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 6.418 | 66.5% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1052 ms** × 61 层 = **6.418 ms** |
| **总计** | **9.645** | **100%** | |

> 通信合计:0.03 ms(0.3%)  — 计算合计:9.62 ms(99.7%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.546 ms, group_b=0.803 ms → 计入 max = 6.546 ms;被遮蔽的 group_b(0.803 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx_pro_6000` (SOL), BS=5, TPOT=47.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.502 | 11.7% | `generation_attention` (query_generation_mla, memory): attn b=5 s=32176 n=?/n_kv=? h=?  → 单次 **0.0587 ms** × 61 层 = **3.583 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 5×7168×7168 (nvfp4)  → 单次 **0.0181 ms** × 61 层 = **1.105 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 5×24576×1536 (nvfp4)  → 单次 **0.0133 ms** × 61 层 = **0.814 ms** |
| Logits + Other | 1.472 | 3.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 5×163840×7168 (float16)  → 单次 **1.4718 ms** × 1 层 = **1.472 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 71,680B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.336 | 0.7% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=5, num_heads=64, quant_mode=fp8  → 单次 **0.0028 ms** × 61 层 = **0.168 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=5, num_heads=64, quant_mode=fp8  → 单次 **0.0028 ms** × 61 层 = **0.168 ms** |
| * Elementwise / Norm | 0.022 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 286,720B  → 单次 **0.0002 ms** × 61 层 = **0.011 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 286,720B  → 单次 **0.0002 ms** × 61 层 = **0.011 ms** |
| * GEMM | 0.539 | 1.1% | `generation_downscale_gemm` (query_gemm, memory): GEMM 5×2112×7168 (nvfp4)  → 单次 **0.0053 ms** × 61 层 = **0.326 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 5×384×7168 (float16)  → 单次 **0.0035 ms** × 61 层 = **0.213 ms** |
| * MoE Communication | 1.275 | 2.7% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 573,440B on bw=48,000,000,000B/s  → 单次 **0.0105 ms** × 61 层 = **0.638 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 573,440B on bw=48,000,000,000B/s  → 单次 **0.0105 ms** × 61 层 = **0.638 ms** |
| * MoE Compute | 37.867 | 80.5% | `generation_moe` (query_moe, memory): MoE tok=40·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.6208 ms** × 61 层 = **37.867 ms** |
| **总计** | **47.014** | **100%** | |

> 通信合计:1.28 ms(2.7%)  — 计算合计:45.74 ms(97.3%)  — 通信/计算 = 0.03×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=39.355 ms, group_b=0.951 ms → 计入 max = 39.355 ms;被遮蔽的 group_b(0.951 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `gb300` (SOL), BS=179, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 26.020 | 52.1% | `generation_attention` (query_generation_mla, memory): attn b=179 s=32176 n=?/n_kv=? h=?  → 单次 **0.4198 ms** × 61 层 = **25.606 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 179×7168×7168 (nvfp4)  → 单次 **0.0038 ms** × 61 层 = **0.231 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 179×24576×1536 (nvfp4)  → 单次 **0.0030 ms** × 61 层 = **0.182 ms** |
| Logits + Other | 0.302 | 0.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 179×163840×7168 (float16)  → 单次 **0.3013 ms** × 1 层 = **0.301 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 2,566,144B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.176 | 0.4% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=179, num_heads=64, quant_mode=fp8  → 单次 **0.0014 ms** × 61 层 = **0.088 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=179, num_heads=64, quant_mode=fp8  → 单次 **0.0014 ms** × 61 层 = **0.088 ms** |
| * Elementwise / Norm | 0.157 | 0.3% | `generation_add_norm_1` (query_mem_op, memory): mem-op 10,264,576B  → 单次 **0.0013 ms** × 61 层 = **0.078 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 10,264,576B  → 单次 **0.0013 ms** × 61 层 = **0.078 ms** |
| * GEMM | 0.135 | 0.3% | `generation_downscale_gemm` (query_gemm, memory): GEMM 179×2112×7168 (nvfp4)  → 单次 **0.0012 ms** × 61 层 = **0.072 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 179×384×7168 (float16)  → 单次 **0.0010 ms** × 61 层 = **0.063 ms** |
| * MoE Communication | 21.915 | 43.9% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 164,233,216B on bw=900,000,000,000B/s  → 单次 **0.1796 ms** × 61 层 = **10.957 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 164,233,216B on bw=900,000,000,000B/s  → 单次 **0.1796 ms** × 61 层 = **10.957 ms** |
| * MoE Compute | 1.259 | 2.5% | `generation_moe` (query_moe, memory): MoE tok=11456·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0206 ms** × 61 层 = **1.259 ms** |
| **总计** | **49.962** | **100%** | |

> 通信合计:21.91 ms(43.9%)  — 计算合计:28.05 ms(56.1%)  — 通信/计算 = 0.78×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=23.237 ms, group_b=0.221 ms → 计入 max = 23.237 ms;被遮蔽的 group_b(0.221 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx_pro_5000` (SOL), BS=1, TPOT=15.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.270 | 21.4% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (nvfp4)  → 单次 **0.0215 ms** × 61 层 = **1.312 ms**<br>`generation_attention` (query_generation_mla, compute): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0163 ms** × 61 层 = **0.993 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (nvfp4)  → 单次 **0.0158 ms** × 61 层 = **0.964 ms** |
| Logits + Other | 1.748 | 11.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **1.7479 ms** × 1 层 = **1.748 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.384 | 2.5% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0032 ms** × 61 层 = **0.192 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0032 ms** × 61 层 = **0.192 ms** |
| * Elementwise / Norm | 0.005 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.003 ms** |
| * GEMM | 0.637 | 4.2% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.387 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0041 ms** × 61 层 = **0.251 ms** |
| * MoE Communication | 0.255 | 1.7% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms** |
| * MoE Compute | 8.999 | 58.8% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1475 ms** × 61 层 = **8.999 ms** |
| **总计** | **15.299** | **100%** | |

> 通信合计:0.26 ms(1.7%)  — 计算合计:15.04 ms(98.3%)  — 通信/计算 = 0.02×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=9.505 ms, group_b=1.125 ms → 计入 max = 9.505 ms;被遮蔽的 group_b(1.125 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `ppu_m530` (SOL), BS=31, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.714 | 71.7% | `generation_attention` (query_generation_mla, compute): attn b=31 s=32176 n=?/n_kv=? h=?  → 单次 **0.5643 ms** × 61 层 = **34.421 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 31×7168×7168 (nvfp4)  → 单次 **0.0121 ms** × 61 层 = **0.741 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 31×24576×1536 (nvfp4)  → 单次 **0.0090 ms** × 61 层 = **0.551 ms** |
| Logits + Other | 0.983 | 2.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 31×163840×7168 (float16)  → 单次 **0.9831 ms** × 1 层 = **0.983 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 444,416B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.278 | 0.6% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=31, num_heads=64, quant_mode=fp8  → 单次 **0.0023 ms** × 61 层 = **0.139 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=31, num_heads=64, quant_mode=fp8  → 单次 **0.0023 ms** × 61 层 = **0.139 ms** |
| * Elementwise / Norm | 0.090 | 0.2% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,777,664B  → 单次 **0.0007 ms** × 61 层 = **0.045 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,777,664B  → 单次 **0.0007 ms** × 61 层 = **0.045 ms** |
| * GEMM | 0.372 | 0.7% | `generation_downscale_gemm` (query_gemm, memory): GEMM 31×2112×7168 (nvfp4)  → 单次 **0.0036 ms** × 61 层 = **0.221 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 31×384×7168 (float16)  → 单次 **0.0025 ms** × 61 层 = **0.152 ms** |
| * MoE Communication | 8.539 | 17.1% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 28,442,624B on bw=400,000,000,000B/s  → 单次 **0.0700 ms** × 61 层 = **4.270 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 28,442,624B on bw=400,000,000,000B/s  → 单次 **0.0700 ms** × 61 层 = **4.270 ms** |
| * MoE Compute | 3.850 | 7.7% | `generation_moe` (query_moe, memory): MoE tok=1984·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0631 ms** × 61 层 = **3.850 ms** |
| **总计** | **49.827** | **100%** | |

> 通信合计:8.54 ms(17.1%)  — 计算合计:41.29 ms(82.9%)  — 通信/计算 = 0.21×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=12.542 ms, group_b=0.648 ms → 计入 max = 12.542 ms;被遮蔽的 group_b(0.648 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx4090` (SOL), BS=1, TPOT=32.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.532 | 20.2% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0510 ms** × 61 层 = **3.110 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0375 ms** × 61 层 = **2.286 ms**<br>`generation_attention` (query_generation_mla, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0186 ms** × 61 层 = **1.136 ms** |
| Logits + Other | 2.331 | 7.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **2.3305 ms** × 1 层 = **2.331 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.513 | 1.6% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0042 ms** × 61 层 = **0.256 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0042 ms** × 61 层 = **0.256 ms** |
| * Elementwise / Norm | 0.007 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms** |
| * GEMM | 1.251 | 3.9% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0150 ms** × 61 层 = **0.917 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0055 ms** × 61 层 = **0.334 ms** |
| * MoE Communication | 0.437 | 1.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms** |
| * MoE Compute | 21.331 | 65.8% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.3497 ms** × 61 层 = **21.331 ms** |
| **总计** | **32.401** | **100%** | |

> 通信合计:0.44 ms(1.3%)  — 计算合计:31.96 ms(98.7%)  — 通信/计算 = 0.01×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=22.102 ms, group_b=2.667 ms → 计入 max = 22.102 ms;被遮蔽的 group_b(2.667 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h200_sxm` (SOL), BS=1, TPOT=6.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1.409 | 20.8% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.653 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0079 ms** × 61 层 = **0.480 ms**<br>`generation_attention` (query_generation_mla, compute): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0045 ms** × 61 层 = **0.276 ms** |
| Logits + Other | 0.489 | 7.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.4894 ms** × 1 层 = **0.489 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.108 | 1.6% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0009 ms** × 61 层 = **0.054 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0009 ms** × 61 层 = **0.054 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.263 | 3.9% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0032 ms** × 61 层 = **0.193 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0012 ms** × 61 层 = **0.070 ms** |
| * MoE Communication | 0.027 | 0.4% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 4.480 | 66.1% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.0734 ms** × 61 层 = **4.480 ms** |
| **总计** | **6.777** | **100%** | |

> 通信合计:0.03 ms(0.4%)  — 计算合计:6.75 ms(99.6%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=4.577 ms, group_b=0.560 ms → 计入 max = 4.577 ms;被遮蔽的 group_b(0.560 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `ascend_950pr` (SOL), BS=1, TPOT=12.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.628 | 20.9% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (nvfp4)  → 单次 **0.0181 ms** × 61 层 = **1.102 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (nvfp4)  → 单次 **0.0133 ms** × 61 层 = **0.810 ms**<br>`generation_attention` (query_generation_mla, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0117 ms** × 61 层 = **0.715 ms** |
| Logits + Other | 1.468 | 11.7% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **1.4682 ms** × 1 层 = **1.468 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.323 | 2.6% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0026 ms** × 61 层 = **0.161 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0026 ms** × 61 层 = **0.161 ms** |
| * Elementwise / Norm | 0.004 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| * GEMM | 0.535 | 4.3% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0053 ms** × 61 层 = **0.325 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0035 ms** × 61 层 = **0.210 ms** |
| * MoE Communication | 0.035 | 0.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0003 ms** × 61 层 = **0.017 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0003 ms** × 61 层 = **0.017 ms** |
| * MoE Compute | 7.559 | 60.2% | `generation_moe` (query_moe, memory): MoE tok=4·topk=8, H=7168, I=2048, E=384/EP=4  → 单次 **0.1239 ms** × 61 层 = **7.559 ms** |
| **总计** | **12.553** | **100%** | |

> 通信合计:0.03 ms(0.3%)  — 计算合计:12.52 ms(99.7%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.805 ms, group_b=0.945 ms → 计入 max = 7.805 ms;被遮蔽的 group_b(0.945 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `l20` (SOL), BS=1, TPOT=37.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.620 | 20.2% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0595 ms** × 61 层 = **3.629 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0437 ms** × 61 层 = **2.667 ms**<br>`generation_attention` (query_generation_mla, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0217 ms** × 61 层 = **1.325 ms** |
| Logits + Other | 2.719 | 7.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **2.7189 ms** × 1 层 = **2.719 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.598 | 1.6% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0049 ms** × 61 层 = **0.299 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0049 ms** × 61 层 = **0.299 ms** |
| * Elementwise / Norm | 0.008 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.004 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.004 ms** |
| * GEMM | 1.459 | 3.9% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0175 ms** × 61 层 = **1.069 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0064 ms** × 61 层 = **0.390 ms** |
| * MoE Communication | 0.490 | 1.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0040 ms** × 61 层 = **0.245 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0040 ms** × 61 层 = **0.245 ms** |
| * MoE Compute | 24.886 | 65.9% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.4080 ms** × 61 层 = **24.886 ms** |
| **总计** | **37.781** | **100%** | |

> 通信合计:0.49 ms(1.3%)  — 计算合计:37.29 ms(98.7%)  — 通信/计算 = 0.01×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=25.766 ms, group_b=3.112 ms → 计入 max = 25.766 ms;被遮蔽的 group_b(3.112 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `ppu_m890l` (SOL), BS=52, TPOT=49.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 37.931 | 77.2% | `generation_attention` (query_generation_mla, compute): attn b=52 s=32176 n=?/n_kv=? h=?  → 单次 **0.6067 ms** × 61 层 = **37.010 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 52×7168×7168 (nvfp4)  → 单次 **0.0086 ms** × 61 层 = **0.526 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 52×24576×1536 (nvfp4)  → 单次 **0.0065 ms** × 61 层 = **0.395 ms** |
| Logits + Other | 0.696 | 1.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 52×163840×7168 (float16)  → 单次 **0.6961 ms** × 1 层 = **0.696 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 745,472B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.227 | 0.5% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=52, num_heads=64, quant_mode=fp8  → 单次 **0.0019 ms** × 61 层 = **0.113 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=52, num_heads=64, quant_mode=fp8  → 单次 **0.0019 ms** × 61 层 = **0.113 ms** |
| * Elementwise / Norm | 0.107 | 0.2% | `generation_add_norm_1` (query_mem_op, memory): mem-op 2,981,888B  → 单次 **0.0009 ms** × 61 层 = **0.053 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 2,981,888B  → 单次 **0.0009 ms** × 61 层 = **0.053 ms** |
| * GEMM | 0.271 | 0.6% | `generation_downscale_gemm` (query_gemm, memory): GEMM 52×2112×7168 (nvfp4)  → 单次 **0.0026 ms** × 61 层 = **0.158 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 52×384×7168 (float16)  → 单次 **0.0019 ms** × 61 层 = **0.113 ms** |
| * MoE Communication | 7.162 | 14.6% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 47,710,208B on bw=800,000,000,000B/s  → 单次 **0.0587 ms** × 61 层 = **3.581 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 47,710,208B on bw=800,000,000,000B/s  → 单次 **0.0587 ms** × 61 层 = **3.581 ms** |
| * MoE Compute | 2.753 | 5.6% | `generation_moe` (query_moe, memory): MoE tok=3328·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0451 ms** × 61 层 = **2.753 ms** |
| **总计** | **49.147** | **100%** | |

> 通信合计:7.16 ms(14.6%)  — 计算合计:41.98 ms(85.4%)  — 通信/计算 = 0.17×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.028 ms, group_b=0.467 ms → 计入 max = 10.028 ms;被遮蔽的 group_b(0.467 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `ppu_m890p` (SOL), BS=56, TPOT=49.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 37.706 | 76.2% | `generation_attention` (query_generation_mla, compute): attn b=56 s=32176 n=?/n_kv=? h=?  → 单次 **0.6030 ms** × 61 层 = **36.784 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 56×7168×7168 (nvfp4)  → 单次 **0.0086 ms** × 61 层 = **0.527 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 56×24576×1536 (nvfp4)  → 单次 **0.0065 ms** × 61 层 = **0.396 ms** |
| Logits + Other | 0.697 | 1.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 56×163840×7168 (float16)  → 单次 **0.6965 ms** × 1 层 = **0.696 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 802,816B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.233 | 0.5% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=56, num_heads=64, quant_mode=fp8  → 单次 **0.0019 ms** × 61 层 = **0.116 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=56, num_heads=64, quant_mode=fp8  → 单次 **0.0019 ms** × 61 层 = **0.116 ms** |
| * Elementwise / Norm | 0.115 | 0.2% | `generation_add_norm_1` (query_mem_op, memory): mem-op 3,211,264B  → 单次 **0.0009 ms** × 61 层 = **0.058 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 3,211,264B  → 单次 **0.0009 ms** × 61 层 = **0.058 ms** |
| * GEMM | 0.272 | 0.5% | `generation_downscale_gemm` (query_gemm, memory): GEMM 56×2112×7168 (nvfp4)  → 单次 **0.0026 ms** × 61 层 = **0.158 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 56×384×7168 (float16)  → 单次 **0.0019 ms** × 61 层 = **0.114 ms** |
| * MoE Communication | 7.713 | 15.6% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 51,380,224B on bw=800,000,000,000B/s  → 单次 **0.0632 ms** × 61 层 = **3.857 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 51,380,224B on bw=800,000,000,000B/s  → 单次 **0.0632 ms** × 61 层 = **3.857 ms** |
| * MoE Compute | 2.759 | 5.6% | `generation_moe` (query_moe, memory): MoE tok=3584·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0452 ms** × 61 层 = **2.759 ms** |
| **总计** | **49.495** | **100%** | |

> 通信合计:7.71 ms(15.6%)  — 计算合计:41.78 ms(84.4%)  — 通信/计算 = 0.18×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.586 ms, group_b=0.468 ms → 计入 max = 10.586 ms;被遮蔽的 group_b(0.468 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `b300_sxm` (SOL), BS=97, TPOT=39.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.908 | 71.6% | `generation_attention` (query_generation_mla, memory): attn b=97 s=64176 n=?/n_kv=? h=?  → 单次 **0.4510 ms** × 61 层 = **27.509 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 97×7168×7168 (nvfp4)  → 单次 **0.0037 ms** × 61 层 = **0.226 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 97×24576×1536 (nvfp4)  → 单次 **0.0028 ms** × 61 层 = **0.173 ms** |
| Logits + Other | 0.298 | 0.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 97×163840×7168 (float16)  → 单次 **0.2977 ms** × 1 层 = **0.298 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,390,592B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.125 | 0.3% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=97, num_heads=64, quant_mode=fp8  → 单次 **0.0010 ms** × 61 层 = **0.062 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=97, num_heads=64, quant_mode=fp8  → 单次 **0.0010 ms** × 61 层 = **0.062 ms** |
| * Elementwise / Norm | 0.085 | 0.2% | `generation_add_norm_1` (query_mem_op, memory): mem-op 5,562,368B  → 单次 **0.0007 ms** × 61 层 = **0.042 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 5,562,368B  → 单次 **0.0007 ms** × 61 层 = **0.042 ms** |
| * GEMM | 0.122 | 0.3% | `generation_downscale_gemm` (query_gemm, memory): GEMM 97×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.069 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 97×384×7168 (float16)  → 单次 **0.0009 ms** × 61 层 = **0.053 ms** |
| * MoE Communication | 1.320 | 3.4% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 11,124,736B on bw=900,000,000,000B/s  → 单次 **0.0108 ms** × 61 层 = **0.660 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 11,124,736B on bw=900,000,000,000B/s  → 单次 **0.0108 ms** × 61 层 = **0.660 ms** |
| * MoE Compute | 9.135 | 23.4% | `generation_moe` (query_moe, memory): MoE tok=776·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1498 ms** × 61 层 = **9.135 ms** |
| **总计** | **38.992** | **100%** | |

> 通信合计:1.32 ms(3.4%)  — 计算合计:37.67 ms(96.6%)  — 通信/计算 = 0.04×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.508 ms, group_b=0.207 ms → 计入 max = 10.508 ms;被遮蔽的 group_b(0.207 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `gb300` (SOL), BS=117, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 33.583 | 67.5% | `generation_attention` (query_generation_mla, memory): attn b=117 s=64176 n=?/n_kv=? h=?  → 单次 **0.5439 ms** × 61 层 = **33.181 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 117×7168×7168 (nvfp4)  → 单次 **0.0037 ms** × 61 层 = **0.228 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 117×24576×1536 (nvfp4)  → 单次 **0.0029 ms** × 61 层 = **0.175 ms** |
| Logits + Other | 0.299 | 0.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 117×163840×7168 (float16)  → 单次 **0.2986 ms** × 1 层 = **0.299 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,677,312B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.137 | 0.3% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=117, num_heads=64, quant_mode=fp8  → 单次 **0.0011 ms** × 61 层 = **0.069 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=117, num_heads=64, quant_mode=fp8  → 单次 **0.0011 ms** × 61 层 = **0.069 ms** |
| * Elementwise / Norm | 0.102 | 0.2% | `generation_add_norm_1` (query_mem_op, memory): mem-op 6,709,248B  → 单次 **0.0008 ms** × 61 层 = **0.051 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 6,709,248B  → 单次 **0.0008 ms** × 61 层 = **0.051 ms** |
| * GEMM | 0.125 | 0.3% | `generation_downscale_gemm` (query_gemm, memory): GEMM 117×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.070 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 117×384×7168 (float16)  → 单次 **0.0009 ms** × 61 层 = **0.055 ms** |
| * MoE Communication | 14.324 | 28.8% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 107,347,968B on bw=900,000,000,000B/s  → 单次 **0.1174 ms** × 61 层 = **7.162 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 107,347,968B on bw=900,000,000,000B/s  → 单次 **0.1174 ms** × 61 层 = **7.162 ms** |
| * MoE Compute | 1.216 | 2.4% | `generation_moe` (query_moe, memory): MoE tok=7488·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0199 ms** × 61 层 = **1.216 ms** |
| **总计** | **49.786** | **100%** | |

> 通信合计:14.32 ms(28.8%)  — 计算合计:35.46 ms(71.2%)  — 通信/计算 = 0.40×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=15.595 ms, group_b=0.210 ms → 计入 max = 15.595 ms;被遮蔽的 group_b(0.210 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h20_96gb` (SOL), BS=1, TPOT=11.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.006 | 44.4% | `generation_attention` (query_generation_mla, compute): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0603 ms** × 61 层 = **3.679 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0125 ms** × 61 层 = **0.765 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0092 ms** × 61 层 = **0.562 ms** |
| Logits + Other | 0.573 | 5.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.5730 ms** × 1 层 = **0.573 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.126 | 1.1% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0010 ms** × 61 层 = **0.063 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0010 ms** × 61 层 = **0.063 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.308 | 2.7% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0037 ms** × 61 层 = **0.225 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0013 ms** × 61 层 = **0.082 ms** |
| * MoE Communication | 0.027 | 0.2% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 5.244 | 46.5% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.0860 ms** × 61 层 = **5.244 ms** |
| **总计** | **11.285** | **100%** | |

> 通信合计:0.03 ms(0.2%)  — 计算合计:11.26 ms(99.8%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.354 ms, group_b=0.656 ms → 计入 max = 5.354 ms;被遮蔽的 group_b(0.656 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h20` (SOL), BS=1, TPOT=11.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.006 | 44.4% | `generation_attention` (query_generation_mla, compute): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0603 ms** × 61 层 = **3.679 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0125 ms** × 61 层 = **0.765 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0092 ms** × 61 层 = **0.562 ms** |
| Logits + Other | 0.573 | 5.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.5730 ms** × 1 层 = **0.573 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.126 | 1.1% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0010 ms** × 61 层 = **0.063 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0010 ms** × 61 层 = **0.063 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.308 | 2.7% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0037 ms** × 61 层 = **0.225 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0013 ms** × 61 层 = **0.082 ms** |
| * MoE Communication | 0.027 | 0.2% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 5.244 | 46.5% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.0860 ms** × 61 层 = **5.244 ms** |
| **总计** | **11.285** | **100%** | |

> 通信合计:0.03 ms(0.2%)  — 计算合计:11.26 ms(99.8%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.354 ms, group_b=0.656 ms → 计入 max = 5.354 ms;被遮蔽的 group_b(0.656 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `mi308x` (SOL), BS=8, TPOT=47.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 22.485 | 47.0% | `generation_attention` (query_generation_mla, compute): attn b=8 s=64176 n=?/n_kv=? h=?  → 单次 **0.3517 ms** × 61 层 = **21.456 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 8×7168×7168 (fp8)  → 单次 **0.0097 ms** × 61 层 = **0.593 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 8×24576×1536 (fp8)  → 单次 **0.0072 ms** × 61 层 = **0.437 ms** |
| Logits + Other | 0.444 | 0.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 8×163840×7168 (float16)  → 单次 **0.4437 ms** × 1 层 = **0.444 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 114,688B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.104 | 0.2% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=8, num_heads=64, quant_mode=fp8  → 单次 **0.0009 ms** × 61 层 = **0.052 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=8, num_heads=64, quant_mode=fp8  → 单次 **0.0009 ms** × 61 层 = **0.052 ms** |
| * Elementwise / Norm | 0.011 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 458,752B  → 单次 **0.0001 ms** × 61 层 = **0.005 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 458,752B  → 单次 **0.0001 ms** × 61 层 = **0.005 ms** |
| * GEMM | 0.240 | 0.5% | `generation_downscale_gemm` (query_gemm, memory): GEMM 8×2112×7168 (fp8)  → 单次 **0.0029 ms** × 61 层 = **0.175 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 8×384×7168 (float16)  → 单次 **0.0011 ms** × 61 层 = **0.065 ms** |
| * MoE Communication | 0.219 | 0.5% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 917,504B on bw=4.480e+11B/s  → 单次 **0.0018 ms** × 61 层 = **0.109 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 917,504B on bw=4.480e+11B/s  → 单次 **0.0018 ms** × 61 层 = **0.109 ms** |
| * MoE Compute | 24.345 | 50.9% | `generation_moe` (query_moe, memory): MoE tok=64·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.3991 ms** × 61 层 = **24.345 ms** |
| **总计** | **47.847** | **100%** | |

> 通信合计:0.22 ms(0.5%)  — 计算合计:47.63 ms(99.5%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=24.629 ms, group_b=0.510 ms → 计入 max = 24.629 ms;被遮蔽的 group_b(0.510 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx4090` (SOL), BS=1, TPOT=33.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.647 | 22.8% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0510 ms** × 61 层 = **3.110 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0375 ms** × 61 层 = **2.286 ms**<br>`generation_attention` (query_generation_mla, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0369 ms** × 61 层 = **2.251 ms** |
| Logits + Other | 2.331 | 7.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **2.3305 ms** × 1 层 = **2.331 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.513 | 1.5% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0042 ms** × 61 层 = **0.256 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0042 ms** × 61 层 = **0.256 ms** |
| * Elementwise / Norm | 0.007 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms** |
| * GEMM | 1.251 | 3.7% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0150 ms** × 61 层 = **0.917 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0055 ms** × 61 层 = **0.334 ms** |
| * MoE Communication | 0.437 | 1.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms** |
| * MoE Compute | 21.331 | 63.6% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.3497 ms** × 61 层 = **21.331 ms** |
| **总计** | **33.516** | **100%** | |

> 通信合计:0.44 ms(1.3%)  — 计算合计:33.08 ms(98.7%)  — 通信/计算 = 0.01×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=22.102 ms, group_b=2.667 ms → 计入 max = 22.102 ms;被遮蔽的 group_b(2.667 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `l20` (SOL), BS=1, TPOT=39.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.922 | 22.8% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0595 ms** × 61 层 = **3.629 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0437 ms** × 61 层 = **2.667 ms**<br>`generation_attention` (query_generation_mla, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0431 ms** × 61 层 = **2.626 ms** |
| Logits + Other | 2.719 | 7.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **2.7189 ms** × 1 层 = **2.719 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.598 | 1.5% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0049 ms** × 61 层 = **0.299 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0049 ms** × 61 层 = **0.299 ms** |
| * Elementwise / Norm | 0.008 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.004 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.004 ms** |
| * GEMM | 1.459 | 3.7% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0175 ms** × 61 层 = **1.069 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0064 ms** × 61 层 = **0.390 ms** |
| * MoE Communication | 0.490 | 1.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0040 ms** × 61 层 = **0.245 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0040 ms** × 61 层 = **0.245 ms** |
| * MoE Compute | 24.886 | 63.7% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.4080 ms** × 61 层 = **24.886 ms** |
| **总计** | **39.082** | **100%** | |

> 通信合计:0.49 ms(1.3%)  — 计算合计:38.59 ms(98.7%)  — 通信/计算 = 0.01×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=25.766 ms, group_b=3.112 ms → 计入 max = 25.766 ms;被遮蔽的 group_b(3.112 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `b200_sxm` (SOL), BS=45, TPOT=23.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.152 | 56.2% | `generation_attention` (query_generation_mla, memory): attn b=45 s=64176 n=?/n_kv=? h=?  → 单次 **0.2092 ms** × 61 层 = **12.762 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 45×7168×7168 (nvfp4)  → 单次 **0.0037 ms** × 61 层 = **0.223 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 45×24576×1536 (nvfp4)  → 单次 **0.0027 ms** × 61 层 = **0.167 ms** |
| Logits + Other | 0.296 | 1.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 45×163840×7168 (float16)  → 单次 **0.2955 ms** × 1 层 = **0.296 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 645,120B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.092 | 0.4% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=45, num_heads=64, quant_mode=fp8  → 单次 **0.0008 ms** × 61 层 = **0.046 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=45, num_heads=64, quant_mode=fp8  → 单次 **0.0008 ms** × 61 层 = **0.046 ms** |
| * Elementwise / Norm | 0.039 | 0.2% | `generation_add_norm_1` (query_mem_op, memory): mem-op 2,580,480B  → 单次 **0.0003 ms** × 61 层 = **0.020 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 2,580,480B  → 单次 **0.0003 ms** × 61 层 = **0.020 ms** |
| * GEMM | 0.114 | 0.5% | `generation_downscale_gemm` (query_gemm, memory): GEMM 45×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.067 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 45×384×7168 (float16)  → 单次 **0.0008 ms** × 61 层 = **0.047 ms** |
| * MoE Communication | 0.612 | 2.6% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 5,160,960B on bw=900,000,000,000B/s  → 单次 **0.0050 ms** × 61 层 = **0.306 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 5,160,960B on bw=900,000,000,000B/s  → 单次 **0.0050 ms** × 61 层 = **0.306 ms** |
| * MoE Compute | 9.098 | 38.9% | `generation_moe` (query_moe, memory): MoE tok=360·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1492 ms** × 61 层 = **9.098 ms** |
| **总计** | **23.403** | **100%** | |

> 通信合计:0.61 ms(2.6%)  — 计算合计:22.79 ms(97.4%)  — 通信/计算 = 0.03×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=9.758 ms, group_b=0.197 ms → 计入 max = 9.758 ms;被遮蔽的 group_b(0.197 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h100_sxm` (SOL), BS=1, TPOT=10.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.301 | 23.1% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0153 ms** × 61 层 = **0.936 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0113 ms** × 61 层 = **0.688 ms**<br>`generation_attention` (query_generation_mla, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0111 ms** × 61 层 = **0.677 ms** |
| Logits + Other | 0.701 | 7.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.7012 ms** × 1 层 = **0.701 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.154 | 1.5% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0013 ms** × 61 层 = **0.077 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0013 ms** × 61 层 = **0.077 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.376 | 3.8% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0045 ms** × 61 层 = **0.276 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0016 ms** × 61 层 = **0.101 ms** |
| * MoE Communication | 0.027 | 0.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 6.418 | 64.3% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1052 ms** × 61 层 = **6.418 ms** |
| **总计** | **9.981** | **100%** | |

> 通信合计:0.03 ms(0.3%)  — 计算合计:9.95 ms(99.7%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.546 ms, group_b=0.803 ms → 计入 max = 6.546 ms;被遮蔽的 group_b(0.803 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `ascend_950pr` (SOL), BS=1, TPOT=13.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.330 | 25.1% | `generation_attention` (query_generation_mla, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0232 ms** × 61 层 = **1.418 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (nvfp4)  → 单次 **0.0181 ms** × 61 层 = **1.102 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (nvfp4)  → 单次 **0.0133 ms** × 61 层 = **0.810 ms** |
| Logits + Other | 1.468 | 11.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **1.4682 ms** × 1 层 = **1.468 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.323 | 2.4% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0026 ms** × 61 层 = **0.161 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0026 ms** × 61 层 = **0.161 ms** |
| * Elementwise / Norm | 0.004 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| * GEMM | 0.535 | 4.0% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0053 ms** × 61 层 = **0.325 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0035 ms** × 61 层 = **0.210 ms** |
| * MoE Communication | 0.035 | 0.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0003 ms** × 61 层 = **0.017 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0003 ms** × 61 层 = **0.017 ms** |
| * MoE Compute | 7.559 | 57.0% | `generation_moe` (query_moe, memory): MoE tok=4·topk=8, H=7168, I=2048, E=384/EP=4  → 单次 **0.1239 ms** × 61 层 = **7.559 ms** |
| **总计** | **13.255** | **100%** | |

> 通信合计:0.03 ms(0.3%)  — 计算合计:13.22 ms(99.7%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.805 ms, group_b=0.945 ms → 计入 max = 7.805 ms;被遮蔽的 group_b(0.945 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx_pro_6000` (SOL), BS=4, TPOT=41.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.601 | 18.4% | `generation_attention` (query_generation_mla, memory): attn b=4 s=64176 n=?/n_kv=? h=?  → 单次 **0.0932 ms** × 61 层 = **5.683 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 4×7168×7168 (nvfp4)  → 单次 **0.0181 ms** × 61 层 = **1.105 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 4×24576×1536 (nvfp4)  → 单次 **0.0133 ms** × 61 层 = **0.813 ms** |
| Logits + Other | 1.472 | 3.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 4×163840×7168 (float16)  → 单次 **1.4716 ms** × 1 层 = **1.472 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.333 | 0.8% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=4, num_heads=64, quant_mode=fp8  → 单次 **0.0027 ms** × 61 层 = **0.166 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=4, num_heads=64, quant_mode=fp8  → 单次 **0.0027 ms** × 61 层 = **0.166 ms** |
| * Elementwise / Norm | 0.018 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 229,376B  → 单次 **0.0001 ms** × 61 层 = **0.009 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 229,376B  → 单次 **0.0001 ms** × 61 层 = **0.009 ms** |
| * GEMM | 0.539 | 1.3% | `generation_downscale_gemm` (query_gemm, memory): GEMM 4×2112×7168 (nvfp4)  → 单次 **0.0053 ms** × 61 层 = **0.326 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 4×384×7168 (float16)  → 单次 **0.0035 ms** × 61 层 = **0.213 ms** |
| * MoE Communication | 1.020 | 2.5% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752B on bw=48,000,000,000B/s  → 单次 **0.0084 ms** × 61 层 = **0.510 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752B on bw=48,000,000,000B/s  → 单次 **0.0084 ms** × 61 层 = **0.510 ms** |
| * MoE Compute | 30.293 | 73.4% | `generation_moe` (query_moe, memory): MoE tok=32·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.4966 ms** × 61 层 = **30.293 ms** |
| **总计** | **41.275** | **100%** | |

> 通信合计:1.02 ms(2.5%)  — 计算合计:40.26 ms(97.5%)  — 通信/计算 = 0.03×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=31.526 ms, group_b=0.950 ms → 计入 max = 31.526 ms;被遮蔽的 group_b(0.950 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h800_sxm` (SOL), BS=1, TPOT=10.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.301 | 23.0% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0153 ms** × 61 层 = **0.936 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0113 ms** × 61 层 = **0.688 ms**<br>`generation_attention` (query_generation_mla, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0111 ms** × 61 层 = **0.677 ms** |
| Logits + Other | 0.701 | 7.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.7012 ms** × 1 层 = **0.701 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.154 | 1.5% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0013 ms** × 61 层 = **0.077 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0013 ms** × 61 层 = **0.077 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.376 | 3.8% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0045 ms** × 61 层 = **0.276 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0016 ms** × 61 层 = **0.101 ms** |
| * MoE Communication | 0.061 | 0.6% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0005 ms** × 61 层 = **0.031 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0005 ms** × 61 层 = **0.031 ms** |
| * MoE Compute | 6.418 | 64.1% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1052 ms** × 61 层 = **6.418 ms** |
| **总计** | **10.015** | **100%** | |

> 通信合计:0.06 ms(0.6%)  — 计算合计:9.95 ms(99.4%)  — 通信/计算 = 0.01×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.580 ms, group_b=0.803 ms → 计入 max = 6.580 ms;被遮蔽的 group_b(0.803 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `gb200` (SOL), BS=76, TPOT=33.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21.949 | 66.4% | `generation_attention` (query_generation_mla, memory): attn b=76 s=64176 n=?/n_kv=? h=?  → 单次 **0.3533 ms** × 61 层 = **21.553 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 76×7168×7168 (nvfp4)  → 单次 **0.0037 ms** × 61 层 = **0.225 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 76×24576×1536 (nvfp4)  → 单次 **0.0028 ms** × 61 层 = **0.170 ms** |
| Logits + Other | 0.297 | 0.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 76×163840×7168 (float16)  → 单次 **0.2969 ms** × 1 层 = **0.297 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,089,536B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.111 | 0.3% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=76, num_heads=64, quant_mode=fp8  → 单次 **0.0009 ms** × 61 层 = **0.056 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=76, num_heads=64, quant_mode=fp8  → 单次 **0.0009 ms** × 61 层 = **0.056 ms** |
| * Elementwise / Norm | 0.066 | 0.2% | `generation_add_norm_1` (query_mem_op, memory): mem-op 4,358,144B  → 单次 **0.0005 ms** × 61 层 = **0.033 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 4,358,144B  → 单次 **0.0005 ms** × 61 层 = **0.033 ms** |
| * GEMM | 0.119 | 0.4% | `generation_downscale_gemm` (query_gemm, memory): GEMM 76×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.068 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 76×384×7168 (float16)  → 单次 **0.0008 ms** × 61 层 = **0.051 ms** |
| * MoE Communication | 9.305 | 28.2% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 69,730,304B on bw=900,000,000,000B/s  → 单次 **0.0763 ms** × 61 层 = **4.652 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 69,730,304B on bw=900,000,000,000B/s  → 单次 **0.0763 ms** × 61 层 = **4.652 ms** |
| * MoE Compute | 1.187 | 3.6% | `generation_moe` (query_moe, memory): MoE tok=4864·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0195 ms** × 61 层 = **1.187 ms** |
| **总计** | **33.034** | **100%** | |

> 通信合计:9.30 ms(28.2%)  — 计算合计:23.73 ms(71.8%)  — 通信/计算 = 0.39×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.542 ms, group_b=0.203 ms → 计入 max = 10.542 ms;被遮蔽的 group_b(0.203 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx_pro_5000` (SOL), BS=1, TPOT=16.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.260 | 26.2% | `generation_attention` (query_generation_mla, compute): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0325 ms** × 61 层 = **1.984 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (nvfp4)  → 单次 **0.0215 ms** × 61 层 = **1.312 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (nvfp4)  → 单次 **0.0158 ms** × 61 层 = **0.964 ms** |
| Logits + Other | 1.748 | 10.7% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **1.7479 ms** × 1 层 = **1.748 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.384 | 2.4% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0032 ms** × 61 层 = **0.192 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0032 ms** × 61 层 = **0.192 ms** |
| * Elementwise / Norm | 0.005 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.003 ms** |
| * GEMM | 0.637 | 3.9% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.387 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0041 ms** × 61 层 = **0.251 ms** |
| * MoE Communication | 0.255 | 1.6% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms** |
| * MoE Compute | 8.999 | 55.2% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1475 ms** × 61 层 = **8.999 ms** |
| **总计** | **16.289** | **100%** | |

> 通信合计:0.26 ms(1.6%)  — 计算合计:16.03 ms(98.4%)  — 通信/计算 = 0.02×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=9.505 ms, group_b=1.125 ms → 计入 max = 9.505 ms;被遮蔽的 group_b(1.125 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `ppu_m530` (SOL), BS=17, TPOT=49.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 38.985 | 79.4% | `generation_attention` (query_generation_mla, compute): attn b=17 s=64176 n=?/n_kv=? h=?  → 单次 **0.6180 ms** × 61 层 = **37.700 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 17×7168×7168 (nvfp4)  → 单次 **0.0121 ms** × 61 层 = **0.738 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 17×24576×1536 (nvfp4)  → 单次 **0.0090 ms** × 61 层 = **0.546 ms** |
| Logits + Other | 0.981 | 2.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 17×163840×7168 (float16)  → 单次 **0.9811 ms** × 1 层 = **0.981 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 243,712B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.249 | 0.5% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=17, num_heads=64, quant_mode=fp8  → 单次 **0.0020 ms** × 61 层 = **0.124 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=17, num_heads=64, quant_mode=fp8  → 单次 **0.0020 ms** × 61 层 = **0.124 ms** |
| * Elementwise / Norm | 0.050 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 974,848B  → 单次 **0.0004 ms** × 61 层 = **0.025 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 974,848B  → 单次 **0.0004 ms** × 61 层 = **0.025 ms** |
| * GEMM | 0.365 | 0.7% | `generation_downscale_gemm` (query_gemm, memory): GEMM 17×2112×7168 (nvfp4)  → 单次 **0.0036 ms** × 61 层 = **0.219 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 17×384×7168 (float16)  → 单次 **0.0024 ms** × 61 层 = **0.146 ms** |
| * MoE Communication | 4.683 | 9.5% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 15,597,568B on bw=400,000,000,000B/s  → 单次 **0.0384 ms** × 61 层 = **2.341 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 15,597,568B on bw=400,000,000,000B/s  → 单次 **0.0384 ms** × 61 层 = **2.341 ms** |
| * MoE Compute | 3.818 | 7.8% | `generation_moe` (query_moe, memory): MoE tok=1088·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0626 ms** × 61 层 = **3.818 ms** |
| **总计** | **49.130** | **100%** | |

> 通信合计:4.68 ms(9.5%)  — 计算合计:44.45 ms(90.5%)  — 通信/计算 = 0.11×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.647 ms, group_b=0.640 ms → 计入 max = 8.647 ms;被遮蔽的 group_b(0.640 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h200_sxm` (SOL), BS=1, TPOT=7.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1.684 | 23.9% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.653 ms**<br>`generation_attention` (query_generation_mla, compute): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0090 ms** × 61 层 = **0.551 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0079 ms** × 61 层 = **0.480 ms** |
| Logits + Other | 0.489 | 6.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.4894 ms** × 1 层 = **0.489 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.108 | 1.5% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0009 ms** × 61 层 = **0.054 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0009 ms** × 61 层 = **0.054 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.263 | 3.7% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0032 ms** × 61 层 = **0.193 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0012 ms** × 61 层 = **0.070 ms** |
| * MoE Communication | 0.027 | 0.4% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 4.480 | 63.5% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.0734 ms** × 61 层 = **4.480 ms** |
| **总计** | **7.052** | **100%** | |

> 通信合计:0.03 ms(0.4%)  — 计算合计:7.02 ms(99.6%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=4.577 ms, group_b=0.560 ms → 计入 max = 4.577 ms;被遮蔽的 group_b(0.560 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx4090_48gb` (SOL), BS=1, TPOT=33.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.647 | 22.8% | `generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (fp8)  → 单次 **0.0510 ms** × 61 层 = **3.110 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (fp8)  → 单次 **0.0375 ms** × 61 层 = **2.286 ms**<br>`generation_attention` (query_generation_mla, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0369 ms** × 61 层 = **2.251 ms** |
| Logits + Other | 2.331 | 7.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **2.3305 ms** × 1 层 = **2.331 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.513 | 1.5% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0042 ms** × 61 层 = **0.256 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0042 ms** × 61 层 = **0.256 ms** |
| * Elementwise / Norm | 0.007 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms** |
| * GEMM | 1.251 | 3.7% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0150 ms** × 61 层 = **0.917 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0055 ms** × 61 层 = **0.334 ms** |
| * MoE Communication | 0.437 | 1.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms** |
| * MoE Compute | 21.331 | 63.6% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.3497 ms** × 61 层 = **21.331 ms** |
| **总计** | **33.516** | **100%** | |

> 通信合计:0.44 ms(1.3%)  — 计算合计:33.08 ms(98.7%)  — 通信/计算 = 0.01×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=22.102 ms, group_b=2.667 ms → 计入 max = 22.102 ms;被遮蔽的 group_b(2.667 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `ppu_m890l` (SOL), BS=28, TPOT=48.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 40.713 | 84.0% | `generation_attention` (query_generation_mla, compute): attn b=28 s=64176 n=?/n_kv=? h=?  → 单次 **0.6525 ms** × 61 层 = **39.802 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 28×7168×7168 (nvfp4)  → 单次 **0.0086 ms** × 61 层 = **0.523 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 28×24576×1536 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.388 ms** |
| Logits + Other | 0.694 | 1.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 28×163840×7168 (float16)  → 单次 **0.6936 ms** × 1 层 = **0.694 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 401,408B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.192 | 0.4% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=28, num_heads=64, quant_mode=fp8  → 单次 **0.0016 ms** × 61 层 = **0.096 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=28, num_heads=64, quant_mode=fp8  → 单次 **0.0016 ms** × 61 层 = **0.096 ms** |
| * Elementwise / Norm | 0.058 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,605,632B  → 单次 **0.0005 ms** × 61 层 = **0.029 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,605,632B  → 单次 **0.0005 ms** × 61 层 = **0.029 ms** |
| * GEMM | 0.262 | 0.5% | `generation_downscale_gemm` (query_gemm, memory): GEMM 28×2112×7168 (nvfp4)  → 单次 **0.0025 ms** × 61 层 = **0.155 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 28×384×7168 (float16)  → 单次 **0.0017 ms** × 61 层 = **0.106 ms** |
| * MoE Communication | 3.857 | 8.0% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 25,690,112B on bw=800,000,000,000B/s  → 单次 **0.0316 ms** × 61 层 = **1.928 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 25,690,112B on bw=800,000,000,000B/s  → 单次 **0.0316 ms** × 61 层 = **1.928 ms** |
| * MoE Compute | 2.713 | 5.6% | `generation_moe` (query_moe, memory): MoE tok=1792·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0445 ms** × 61 层 = **2.713 ms** |
| **总计** | **48.488** | **100%** | |

> 通信合计:3.86 ms(8.0%)  — 计算合计:44.63 ms(92.0%)  — 通信/计算 = 0.09×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.676 ms, group_b=0.456 ms → 计入 max = 6.676 ms;被遮蔽的 group_b(0.456 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx5090` (SOL), BS=1, TPOT=12.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.999 | 24.9% | `generation_attention` (query_generation_mla, compute): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0213 ms** × 61 层 = **1.300 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×7168×7168 (nvfp4)  → 单次 **0.0161 ms** × 61 层 = **0.980 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 1×24576×1536 (nvfp4)  → 单次 **0.0118 ms** × 61 层 = **0.720 ms** |
| Logits + Other | 1.305 | 10.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **1.3051 ms** × 1 层 = **1.305 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.287 | 2.4% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0024 ms** × 61 层 = **0.144 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0024 ms** × 61 层 = **0.144 ms** |
| * Elementwise / Norm | 0.004 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| * GEMM | 0.476 | 4.0% | `generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0047 ms** × 61 层 = **0.289 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0031 ms** × 61 层 = **0.187 ms** |
| * MoE Communication | 0.255 | 2.1% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms** |
| * MoE Compute | 6.719 | 55.8% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1102 ms** × 61 层 = **6.719 ms** |
| **总计** | **12.046** | **100%** | |

> 通信合计:0.26 ms(2.1%)  — 计算合计:11.79 ms(97.9%)  — 通信/计算 = 0.02×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.161 ms, group_b=0.840 ms → 计入 max = 7.161 ms;被遮蔽的 group_b(0.840 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `mi355x` (SOL), BS=97, TPOT=39.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.908 | 70.0% | `generation_attention` (query_generation_mla, memory): attn b=97 s=64176 n=?/n_kv=? h=?  → 单次 **0.4510 ms** × 61 层 = **27.509 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 97×7168×7168 (nvfp4)  → 单次 **0.0037 ms** × 61 层 = **0.226 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 97×24576×1536 (nvfp4)  → 单次 **0.0028 ms** × 61 层 = **0.173 ms** |
| Logits + Other | 0.298 | 0.7% | `generation_logits_gemm` (query_gemm, memory): GEMM 97×163840×7168 (float16)  → 单次 **0.2977 ms** × 1 层 = **0.298 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,390,592B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.125 | 0.3% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=97, num_heads=64, quant_mode=fp8  → 单次 **0.0010 ms** × 61 层 = **0.062 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=97, num_heads=64, quant_mode=fp8  → 单次 **0.0010 ms** × 61 层 = **0.062 ms** |
| * Elementwise / Norm | 0.085 | 0.2% | `generation_add_norm_1` (query_mem_op, memory): mem-op 5,562,368B  → 单次 **0.0007 ms** × 61 层 = **0.042 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 5,562,368B  → 单次 **0.0007 ms** × 61 层 = **0.042 ms** |
| * GEMM | 0.122 | 0.3% | `generation_downscale_gemm` (query_gemm, memory): GEMM 97×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.069 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 97×384×7168 (float16)  → 单次 **0.0009 ms** × 61 层 = **0.053 ms** |
| * MoE Communication | 2.209 | 5.5% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 11,124,736B on bw=5.375e+11B/s  → 单次 **0.0181 ms** × 61 层 = **1.105 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 11,124,736B on bw=5.375e+11B/s  → 单次 **0.0181 ms** × 61 层 = **1.105 ms** |
| * MoE Compute | 9.135 | 22.9% | `generation_moe` (query_moe, memory): MoE tok=776·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1498 ms** × 61 层 = **9.135 ms** |
| **总计** | **39.882** | **100%** | |

> 通信合计:2.21 ms(5.5%)  — 计算合计:37.67 ms(94.5%)  — 通信/计算 = 0.06×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=11.398 ms, group_b=0.207 ms → 计入 max = 11.398 ms;被遮蔽的 group_b(0.207 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `ppu_m890p` (SOL), BS=31, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 41.581 | 83.5% | `generation_attention` (query_generation_mla, compute): attn b=31 s=64176 n=?/n_kv=? h=?  → 单次 **0.6667 ms** × 61 层 = **40.669 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 31×7168×7168 (nvfp4)  → 单次 **0.0086 ms** × 61 层 = **0.523 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 31×24576×1536 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.389 ms** |
| Logits + Other | 0.694 | 1.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 31×163840×7168 (float16)  → 单次 **0.6939 ms** × 1 层 = **0.694 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 444,416B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.196 | 0.4% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=31, num_heads=64, quant_mode=fp8  → 单次 **0.0016 ms** × 61 层 = **0.098 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=31, num_heads=64, quant_mode=fp8  → 单次 **0.0016 ms** × 61 层 = **0.098 ms** |
| * Elementwise / Norm | 0.064 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,777,664B  → 单次 **0.0005 ms** × 61 层 = **0.032 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,777,664B  → 单次 **0.0005 ms** × 61 层 = **0.032 ms** |
| * GEMM | 0.263 | 0.5% | `generation_downscale_gemm` (query_gemm, memory): GEMM 31×2112×7168 (nvfp4)  → 单次 **0.0026 ms** × 61 层 = **0.156 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 31×384×7168 (float16)  → 单次 **0.0018 ms** × 61 层 = **0.107 ms** |
| * MoE Communication | 4.270 | 8.6% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 28,442,624B on bw=800,000,000,000B/s  → 单次 **0.0350 ms** × 61 层 = **2.135 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 28,442,624B on bw=800,000,000,000B/s  → 单次 **0.0350 ms** × 61 层 = **2.135 ms** |
| * MoE Compute | 2.718 | 5.5% | `generation_moe` (query_moe, memory): MoE tok=1984·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0446 ms** × 61 层 = **2.718 ms** |
| **总计** | **49.785** | **100%** | |

> 通信合计:4.27 ms(8.6%)  — 计算合计:45.52 ms(91.4%)  — 通信/计算 = 0.09×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.095 ms, group_b=0.458 ms → 计入 max = 7.095 ms;被遮蔽的 group_b(0.458 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `b200_sxm` (EMPIRICAL), BS=693, TPOT=47.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.047 | 39.9% | `generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=693 s=4176 n=?/n_kv=? h=?  → 单次 **0.2851 ms** × 61 层 = **17.391 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 693×7168×7168 (nvfp4)  → 单次 **0.0149 ms** × 61 层 = **0.908 ms**<br>`generation_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 693×24576×1536 (nvfp4)  → 单次 **0.0123 ms** × 61 层 = **0.748 ms** |
| Logits + Other | 0.909 | 1.9% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 693×163840×7168 (float16)  → 单次 **0.9043 ms** × 1 层 = **0.904 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.27): mem-op 9,934,848B  → 单次 **0.0046 ms** × 1 层 = **0.005 ms** |
| * Attention | 1.231 | 2.6% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=693, num_heads=64, quant_mode=fp8  → 单次 **0.0101 ms** × 61 层 = **0.616 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=693, num_heads=64, quant_mode=fp8  → 单次 **0.0101 ms** × 61 层 = **0.616 ms** |
| * Elementwise / Norm | 1.124 | 2.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.54): mem-op 39,739,392B  → 单次 **0.0092 ms** × 61 层 = **0.562 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.54): mem-op 39,739,392B  → 单次 **0.0092 ms** × 61 层 = **0.562 ms** |
| * GEMM | 0.940 | 2.0% | `generation_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 693×2112×7168 (nvfp4)  → 单次 **0.0079 ms** × 61 层 = **0.483 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 693×384×7168 (float16)  → 单次 **0.0075 ms** × 61 层 = **0.457 ms** |
| * MoE Communication | 12.569 | 26.3% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 79,478,784B on bw=900,000,000,000B/s  → 单次 **0.1030 ms** × 61 层 = **6.285 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 79,478,784B on bw=900,000,000,000B/s  → 单次 **0.1030 ms** × 61 层 = **6.285 ms** |
| * MoE Compute | 11.942 | 25.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=5544·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1958 ms** × 61 层 = **11.942 ms** |
| **总计** | **47.763** | **100%** | |

> 通信合计:12.57 ms(26.3%)  — 计算合计:35.19 ms(73.7%)  — 通信/计算 = 0.36×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=24.969 ms, group_b=1.391 ms → 计入 max = 24.969 ms;被遮蔽的 group_b(1.391 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h20` (EMPIRICAL), BS=1, TPOT=12.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.867 | 22.2% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0207 ms** × 61 层 = **1.261 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0165 ms** × 61 层 = **1.008 ms**<br>`generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0098 ms** × 61 层 = **0.599 ms** |
| Logits + Other | 0.719 | 5.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.7162 ms** × 1 层 = **0.716 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.768 | 5.9% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0063 ms** × 61 层 = **0.384 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0063 ms** × 61 层 = **0.384 ms** |
| * Elementwise / Norm | 0.368 | 2.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0046): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0046): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.994 | 7.7% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0067 ms** × 61 层 = **0.408 ms** |
| * MoE Communication | 0.646 | 5.0% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 6.555 | 50.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1075 ms** × 61 层 = **6.555 ms** |
| **总计** | **12.918** | **100%** | |

> 通信合计:0.65 ms(5.0%)  — 计算合计:12.27 ms(95.0%)  — 通信/计算 = 0.05×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.609 ms, group_b=1.613 ms → 计入 max = 7.609 ms;被遮蔽的 group_b(1.613 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `gb300` (EMPIRICAL), BS=235, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.036 | 14.1% | `generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=235 s=4176 n=?/n_kv=? h=?  → 单次 **0.0967 ms** × 61 层 = **5.897 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 235×7168×7168 (nvfp4)  → 单次 **0.0098 ms** × 61 层 = **0.599 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 235×24576×1536 (nvfp4)  → 单次 **0.0089 ms** × 61 层 = **0.540 ms** |
| Logits + Other | 0.383 | 0.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 235×163840×7168 (float16)  → 单次 **0.3796 ms** × 1 层 = **0.380 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.12): mem-op 3,368,960B  → 单次 **0.0035 ms** × 1 层 = **0.004 ms** |
| * Attention | 0.873 | 1.7% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=235, num_heads=64, quant_mode=fp8  → 单次 **0.0072 ms** × 61 层 = **0.437 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=235, num_heads=64, quant_mode=fp8  → 单次 **0.0072 ms** × 61 层 = **0.437 ms** |
| * Elementwise / Norm | 0.623 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.33): mem-op 13,475,840B  → 单次 **0.0051 ms** × 61 层 = **0.311 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.33): mem-op 13,475,840B  → 单次 **0.0051 ms** × 61 层 = **0.311 ms** |
| * GEMM | 0.789 | 1.6% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 235×2112×7168 (nvfp4)  → 单次 **0.0065 ms** × 61 层 = **0.398 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 235×384×7168 (float16)  → 单次 **0.0064 ms** × 61 层 = **0.391 ms** |
| * MoE Communication | 38.361 | 76.7% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 215,613,440B on bw=900,000,000,000B/s  → 单次 **0.3144 ms** × 61 层 = **19.181 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 215,613,440B on bw=900,000,000,000B/s  → 单次 **0.3144 ms** × 61 层 = **19.181 ms** |
| * MoE Compute | 1.928 | 3.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=15040·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0316 ms** × 61 层 = **1.928 ms** |
| **总计** | **49.994** | **100%** | |

> 通信合计:38.36 ms(76.7%)  — 计算合计:11.63 ms(23.3%)  — 通信/计算 = 3.30×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=40.681 ms, group_b=1.082 ms → 计入 max = 40.681 ms;被遮蔽的 group_b(1.082 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `gb200` (EMPIRICAL), BS=235, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.036 | 14.1% | `generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=235 s=4176 n=?/n_kv=? h=?  → 单次 **0.0967 ms** × 61 层 = **5.897 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 235×7168×7168 (nvfp4)  → 单次 **0.0098 ms** × 61 层 = **0.599 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 235×24576×1536 (nvfp4)  → 单次 **0.0089 ms** × 61 层 = **0.540 ms** |
| Logits + Other | 0.383 | 0.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 235×163840×7168 (float16)  → 单次 **0.3796 ms** × 1 层 = **0.380 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.12): mem-op 3,368,960B  → 单次 **0.0035 ms** × 1 层 = **0.004 ms** |
| * Attention | 0.873 | 1.7% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=235, num_heads=64, quant_mode=fp8  → 单次 **0.0072 ms** × 61 层 = **0.437 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=235, num_heads=64, quant_mode=fp8  → 单次 **0.0072 ms** × 61 层 = **0.437 ms** |
| * Elementwise / Norm | 0.623 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.33): mem-op 13,475,840B  → 单次 **0.0051 ms** × 61 层 = **0.311 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.33): mem-op 13,475,840B  → 单次 **0.0051 ms** × 61 层 = **0.311 ms** |
| * GEMM | 0.789 | 1.6% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 235×2112×7168 (nvfp4)  → 单次 **0.0065 ms** × 61 层 = **0.398 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 235×384×7168 (float16)  → 单次 **0.0064 ms** × 61 层 = **0.391 ms** |
| * MoE Communication | 38.361 | 76.7% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 215,613,440B on bw=900,000,000,000B/s  → 单次 **0.3144 ms** × 61 层 = **19.181 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 215,613,440B on bw=900,000,000,000B/s  → 单次 **0.3144 ms** × 61 层 = **19.181 ms** |
| * MoE Compute | 1.928 | 3.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=15040·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0316 ms** × 61 层 = **1.928 ms** |
| **总计** | **49.994** | **100%** | |

> 通信合计:38.36 ms(76.7%)  — 计算合计:11.63 ms(23.3%)  — 通信/计算 = 3.30×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=40.681 ms, group_b=1.082 ms → 计入 max = 40.681 ms;被遮蔽的 group_b(1.082 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h20_96gb` (EMPIRICAL), BS=1, TPOT=12.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.867 | 22.2% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0207 ms** × 61 层 = **1.261 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0165 ms** × 61 层 = **1.008 ms**<br>`generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0098 ms** × 61 层 = **0.599 ms** |
| Logits + Other | 0.719 | 5.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.7162 ms** × 1 层 = **0.716 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.768 | 5.9% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0063 ms** × 61 层 = **0.384 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0063 ms** × 61 层 = **0.384 ms** |
| * Elementwise / Norm | 0.368 | 2.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0046): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0046): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.994 | 7.7% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0067 ms** × 61 层 = **0.408 ms** |
| * MoE Communication | 0.646 | 5.0% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 6.555 | 50.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1075 ms** × 61 层 = **6.555 ms** |
| **总计** | **12.918** | **100%** | |

> 通信合计:0.65 ms(5.0%)  — 计算合计:12.27 ms(95.0%)  — 通信/计算 = 0.05×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.609 ms, group_b=1.613 ms → 计入 max = 7.609 ms;被遮蔽的 group_b(1.613 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h200_sxm` (EMPIRICAL), BS=1, TPOT=11.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.375 | 21.0% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0184 ms** × 61 层 = **1.121 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0148 ms** × 61 层 = **0.905 ms**<br>`generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0057 ms** × 61 层 = **0.349 ms** |
| Logits + Other | 0.615 | 5.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.6118 ms** × 1 层 = **0.612 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00099): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.745 | 6.6% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0061 ms** × 61 层 = **0.372 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0061 ms** × 61 层 = **0.372 ms** |
| * Elementwise / Norm | 0.368 | 3.3% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.004): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.004): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.938 | 8.3% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0089 ms** × 61 层 = **0.546 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0064 ms** × 61 层 = **0.393 ms** |
| * MoE Communication | 0.646 | 5.7% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 5.599 | 49.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.0918 ms** × 61 层 = **5.599 ms** |
| **总计** | **11.287** | **100%** | |

> 通信合计:0.65 ms(5.7%)  — 计算合计:10.64 ms(94.3%)  — 通信/计算 = 0.06×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.638 ms, group_b=1.493 ms → 计入 max = 6.638 ms;被遮蔽的 group_b(1.493 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h100_sxm` (EMPIRICAL), BS=1, TPOT=14.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.005 | 20.3% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0242 ms** × 61 层 = **1.475 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0191 ms** × 61 层 = **1.165 ms**<br>`generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0060 ms** × 61 层 = **0.365 ms** |
| Logits + Other | 0.880 | 5.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.8765 ms** × 1 层 = **0.877 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0014): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.803 | 5.4% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0066 ms** × 61 层 = **0.401 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0066 ms** × 61 层 = **0.401 ms** |
| * Elementwise / Norm | 0.369 | 2.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0057): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0057): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 1.080 | 7.3% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.650 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0071 ms** × 61 层 = **0.431 ms** |
| * MoE Communication | 0.646 | 4.4% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 8.023 | 54.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1315 ms** × 61 层 = **8.023 ms** |
| **总计** | **14.805** | **100%** | |

> 通信合计:0.65 ms(4.4%)  — 计算合计:14.16 ms(95.6%)  — 通信/计算 = 0.05×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=9.100 ms, group_b=1.796 ms → 计入 max = 9.100 ms;被遮蔽的 group_b(1.796 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `ascend_950pr` (EMPIRICAL), BS=1, TPOT=18.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.431 | 19.0% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (nvfp4)  → 单次 **0.0276 ms** × 61 层 = **1.683 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (nvfp4)  → 单次 **0.0216 ms** × 61 层 = **1.318 ms**<br>`generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0071 ms** × 61 层 = **0.431 ms** |
| Logits + Other | 1.838 | 10.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **1.8353 ms** × 1 层 = **1.835 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.003): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 1.014 | 5.6% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0083 ms** × 61 层 = **0.507 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0083 ms** × 61 层 = **0.507 ms** |
| * Elementwise / Norm | 0.371 | 2.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.012): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.186 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.012): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.186 ms** |
| * GEMM | 1.279 | 7.1% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0117 ms** × 61 层 = **0.711 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0093 ms** × 61 层 = **0.568 ms** |
| * MoE Communication | 0.652 | 3.6% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0054 ms** × 61 层 = **0.327 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0053 ms** × 61 层 = **0.326 ms** |
| * MoE Compute | 9.449 | 52.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4·topk=8, H=7168, I=2048, E=384/EP=4  → 单次 **0.1549 ms** × 61 层 = **9.449 ms** |
| **总计** | **18.035** | **100%** | |

> 通信合计:0.65 ms(3.6%)  — 计算合计:17.38 ms(96.4%)  — 通信/计算 = 0.04×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.669 ms, group_b=1.975 ms → 计入 max = 10.669 ms;被遮蔽的 group_b(1.975 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h800_sxm` (EMPIRICAL), BS=1, TPOT=14.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.005 | 20.2% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0242 ms** × 61 层 = **1.475 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0191 ms** × 61 层 = **1.165 ms**<br>`generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0060 ms** × 61 层 = **0.365 ms** |
| Logits + Other | 0.880 | 5.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.8765 ms** × 1 层 = **0.877 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0014): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.803 | 5.4% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0066 ms** × 61 层 = **0.401 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0066 ms** × 61 层 = **0.401 ms** |
| * Elementwise / Norm | 0.369 | 2.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0057): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0057): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 1.080 | 7.3% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.650 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0071 ms** × 61 层 = **0.431 ms** |
| * MoE Communication | 0.692 | 4.7% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0057 ms** × 61 层 = **0.346 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0057 ms** × 61 层 = **0.346 ms** |
| * MoE Compute | 8.023 | 54.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1315 ms** × 61 层 = **8.023 ms** |
| **总计** | **14.851** | **100%** | |

> 通信合计:0.69 ms(4.7%)  — 计算合计:14.16 ms(95.3%)  — 通信/计算 = 0.05×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=9.145 ms, group_b=1.796 ms → 计入 max = 9.145 ms;被遮蔽的 group_b(1.796 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `l20` (EMPIRICAL), BS=1, TPOT=48.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.407 | 17.3% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0744 ms** × 61 层 = **4.536 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0547 ms** × 61 层 = **3.334 ms**<br>`generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0088 ms** × 61 层 = **0.538 ms** |
| Logits + Other | 3.402 | 7.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **3.3987 ms** × 1 层 = **3.399 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0055): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 1.358 | 2.8% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0111 ms** × 61 层 = **0.679 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0111 ms** × 61 层 = **0.679 ms** |
| * Elementwise / Norm | 0.376 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.022): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.188 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.022): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.188 ms** |
| * GEMM | 2.434 | 5.0% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0269 ms** × 61 层 = **1.642 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0130 ms** × 61 层 = **0.792 ms** |
| * MoE Communication | 1.562 | 3.2% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0139 ms** × 61 层 = **0.849 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0117 ms** × 61 层 = **0.713 ms** |
| * MoE Compute | 31.108 | 63.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.5100 ms** × 61 层 = **31.108 ms** |
| **总计** | **48.646** | **100%** | |

> 通信合计:1.56 ms(3.2%)  — 计算合计:47.08 ms(96.8%)  — 通信/计算 = 0.03×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=33.462 ms, group_b=4.683 ms → 计入 max = 33.462 ms;被遮蔽的 group_b(4.683 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx4090_48gb` (EMPIRICAL), BS=1, TPOT=42.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.555 | 17.8% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0637 ms** × 61 层 = **3.888 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0518 ms** × 61 层 = **3.162 ms**<br>`generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0083 ms** × 61 层 = **0.505 ms** |
| Logits + Other | 2.916 | 6.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **2.9131 ms** × 1 层 = **2.913 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 1.251 | 3.0% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0103 ms** × 61 层 = **0.625 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0103 ms** × 61 层 = **0.625 ms** |
| * Elementwise / Norm | 0.375 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.019): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.019): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms** |
| * GEMM | 2.173 | 5.1% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0238 ms** × 61 层 = **1.451 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0118 ms** × 61 层 = **0.723 ms** |
| * MoE Communication | 1.460 | 3.4% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0130 ms** × 61 层 = **0.791 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0110 ms** × 61 层 = **0.669 ms** |
| * MoE Compute | 26.664 | 62.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.4371 ms** × 61 层 = **26.664 ms** |
| **总计** | **42.394** | **100%** | |

> 通信合计:1.46 ms(3.4%)  — 计算合计:40.93 ms(96.6%)  — 通信/计算 = 0.04×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=28.846 ms, group_b=4.127 ms → 计入 max = 28.846 ms;被遮蔽的 group_b(4.127 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx5090` (EMPIRICAL), BS=1, TPOT=16.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.151 | 18.7% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (nvfp4)  → 单次 **0.0251 ms** × 61 层 = **1.530 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (nvfp4)  → 单次 **0.0198 ms** × 61 层 = **1.205 ms**<br>`generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0068 ms** × 61 层 = **0.417 ms** |
| Logits + Other | 1.634 | 9.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **1.6314 ms** × 1 层 = **1.631 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0026): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.969 | 5.8% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0079 ms** × 61 层 = **0.484 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0079 ms** × 61 层 = **0.484 ms** |
| * Elementwise / Norm | 0.371 | 2.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.01): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.01): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| * GEMM | 1.205 | 7.2% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0109 ms** × 61 层 = **0.666 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0088 ms** × 61 层 = **0.539 ms** |
| * MoE Communication | 1.106 | 6.6% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0096 ms** × 61 层 = **0.588 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0085 ms** × 61 层 = **0.518 ms** |
| * MoE Compute | 8.399 | 49.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1377 ms** × 61 层 = **8.399 ms** |
| **总计** | **16.835** | **100%** | |

> 通信合计:1.11 ms(6.6%)  — 计算合计:15.73 ms(93.4%)  — 通信/计算 = 0.07×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.044 ms, group_b=1.843 ms → 计入 max = 10.044 ms;被遮蔽的 group_b(1.843 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `b300_sxm` (EMPIRICAL), BS=746, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.103 | 40.2% | `generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=746 s=4176 n=?/n_kv=? h=?  → 单次 **0.3069 ms** × 61 层 = **18.721 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 746×7168×7168 (nvfp4)  → 单次 **0.0123 ms** × 61 层 = **0.750 ms**<br>`generation_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 746×24576×1536 (nvfp4)  → 单次 **0.0104 ms** × 61 层 = **0.632 ms** |
| Logits + Other | 0.978 | 2.0% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 746×163840×7168 (float16)  → 单次 **0.9735 ms** × 1 层 = **0.973 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.29): mem-op 10,694,656B  → 单次 **0.0047 ms** × 1 层 = **0.005 ms** |
| * Attention | 1.272 | 2.5% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=746, num_heads=64, quant_mode=fp8  → 单次 **0.0104 ms** × 61 层 = **0.636 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=746, num_heads=64, quant_mode=fp8  → 单次 **0.0104 ms** × 61 层 = **0.636 ms** |
| * Elementwise / Norm | 1.181 | 2.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.55): mem-op 42,778,624B  → 单次 **0.0097 ms** × 61 层 = **0.591 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.55): mem-op 42,778,624B  → 单次 **0.0097 ms** × 61 层 = **0.591 ms** |
| * GEMM | 0.901 | 1.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 746×384×7168 (float16)  → 单次 **0.0076 ms** × 61 层 = **0.465 ms**<br>`generation_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 746×2112×7168 (nvfp4)  → 单次 **0.0072 ms** × 61 层 = **0.436 ms** |
| * MoE Communication | 13.531 | 27.1% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 85,557,248B on bw=900,000,000,000B/s  → 单次 **0.1109 ms** × 61 层 = **6.765 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 85,557,248B on bw=900,000,000,000B/s  → 单次 **0.1109 ms** × 61 层 = **6.765 ms** |
| * MoE Compute | 11.989 | 24.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=5968·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1965 ms** × 61 层 = **11.989 ms** |
| **总计** | **49.956** | **100%** | |

> 通信合计:13.53 ms(27.1%)  — 计算合计:36.43 ms(72.9%)  — 通信/计算 = 0.37×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=25.984 ms, group_b=1.262 ms → 计入 max = 25.984 ms;被遮蔽的 group_b(1.262 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx_pro_6000` (EMPIRICAL), BS=4, TPOT=48.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.816 | 7.8% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×7168×7168 (nvfp4)  → 单次 **0.0276 ms** × 61 层 = **1.686 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×24576×1536 (nvfp4)  → 单次 **0.0217 ms** × 61 层 = **1.322 ms**<br>`generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=4 s=4176 n=?/n_kv=? h=?  → 单次 **0.0132 ms** × 61 层 = **0.808 ms** |
| Logits + Other | 1.843 | 3.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×163840×7168 (float16)  → 单次 **1.8395 ms** × 1 层 = **1.840 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.012): mem-op 57,344B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 1.026 | 2.1% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=4, num_heads=64, quant_mode=fp8  → 单次 **0.0084 ms** × 61 层 = **0.513 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=4, num_heads=64, quant_mode=fp8  → 单次 **0.0084 ms** × 61 层 = **0.513 ms** |
| * Elementwise / Norm | 0.388 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.045): mem-op 229,376B  → 单次 **0.0032 ms** × 61 层 = **0.194 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.045): mem-op 229,376B  → 单次 **0.0032 ms** × 61 层 = **0.194 ms** |
| * GEMM | 1.283 | 2.6% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×2112×7168 (nvfp4)  → 单次 **0.0117 ms** × 61 层 = **0.713 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×384×7168 (float16)  → 单次 **0.0094 ms** × 61 层 = **0.571 ms** |
| * MoE Communication | 2.594 | 5.3% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 458,752B on bw=48,000,000,000B/s  → 单次 **0.0236 ms** × 61 层 = **1.439 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 458,752B on bw=48,000,000,000B/s  → 单次 **0.0189 ms** × 61 层 = **1.155 ms** |
| * MoE Compute | 37.867 | 77.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=32·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.6208 ms** × 61 层 = **37.867 ms** |
| **总计** | **48.816** | **100%** | |

> 通信合计:2.59 ms(5.3%)  — 计算合计:46.22 ms(94.7%)  — 通信/计算 = 0.06×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=41.031 ms, group_b=1.980 ms → 计入 max = 41.031 ms;被遮蔽的 group_b(1.980 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `ppu_m530` (EMPIRICAL), BS=71, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14.810 | 29.7% | `generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=71 s=4176 n=?/n_kv=? h=?  → 单次 **0.2058 ms** × 61 层 = **12.556 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 71×7168×7168 (nvfp4)  → 单次 **0.0204 ms** × 61 层 = **1.241 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 71×24576×1536 (nvfp4)  → 单次 **0.0166 ms** × 61 层 = **1.013 ms** |
| Logits + Other | 1.240 | 2.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 71×163840×7168 (float16)  → 单次 **1.2360 ms** × 1 层 = **1.236 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.12): mem-op 1,017,856B  → 单次 **0.0035 ms** × 1 层 = **0.004 ms** |
| * Attention | 1.061 | 2.1% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=71, num_heads=64, quant_mode=fp8  → 单次 **0.0087 ms** × 61 层 = **0.531 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=71, num_heads=64, quant_mode=fp8  → 单次 **0.0087 ms** × 61 层 = **0.531 ms** |
| * Elementwise / Norm | 0.625 | 1.3% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.33): mem-op 4,071,424B  → 单次 **0.0051 ms** × 61 层 = **0.312 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.33): mem-op 4,071,424B  → 单次 **0.0051 ms** × 61 层 = **0.312 ms** |
| * GEMM | 1.101 | 2.2% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 71×2112×7168 (nvfp4)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 71×384×7168 (float16)  → 单次 **0.0084 ms** × 61 层 = **0.514 ms** |
| * MoE Communication | 26.077 | 52.3% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 65,142,784B on bw=400,000,000,000B/s  → 单次 **0.2137 ms** × 61 层 = **13.039 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 65,142,784B on bw=400,000,000,000B/s  → 单次 **0.2137 ms** × 61 层 = **13.039 ms** |
| * MoE Compute | 4.930 | 9.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4544·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0808 ms** × 61 层 = **4.930 ms** |
| **总计** | **49.845** | **100%** | |

> 通信合计:26.08 ms(52.3%)  — 计算合计:23.77 ms(47.7%)  — 通信/计算 = 1.10×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=31.522 ms, group_b=1.634 ms → 计入 max = 31.522 ms;被遮蔽的 group_b(1.634 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `mi308x` (EMPIRICAL), BS=54, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.967 | 28.0% | `generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=54 s=4176 n=?/n_kv=? h=?  → 单次 **0.1893 ms** × 61 层 = **11.549 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 54×7168×7168 (fp8)  → 单次 **0.0221 ms** × 61 层 = **1.347 ms**<br>`generation_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 54×24576×1536 (fp8)  → 单次 **0.0176 ms** × 61 层 = **1.071 ms** |
| Logits + Other | 0.784 | 1.6% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 54×163840×7168 (float16)  → 单次 **0.7810 ms** × 1 层 = **0.781 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.046): mem-op 774,144B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.794 | 1.6% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=54, num_heads=64, quant_mode=fp8  → 单次 **0.0065 ms** × 61 层 = **0.397 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=54, num_heads=64, quant_mode=fp8  → 单次 **0.0065 ms** × 61 层 = **0.397 ms** |
| * Elementwise / Norm | 0.455 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.16): mem-op 3,096,576B  → 单次 **0.0037 ms** × 61 层 = **0.228 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.16): mem-op 3,096,576B  → 单次 **0.0037 ms** × 61 层 = **0.228 ms** |
| * GEMM | 1.029 | 2.1% | `generation_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 54×2112×7168 (fp8)  → 单次 **0.0100 ms** × 61 层 = **0.612 ms**<br>`generation_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 54×384×7168 (float16)  → 单次 **0.0068 ms** × 61 层 = **0.417 ms** |
| * MoE Communication | 2.400 | 4.8% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 6,193,152B on bw=4.480e+11B/s  → 单次 **0.0201 ms** × 61 层 = **1.227 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 6,193,152B on bw=4.480e+11B/s  → 单次 **0.0192 ms** × 61 层 = **1.173 ms** |
| * MoE Compute | 30.540 | 61.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=432·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.5007 ms** × 61 层 = **30.540 ms** |
| **总计** | **49.969** | **100%** | |

> 通信合计:2.40 ms(4.8%)  — 计算合计:47.57 ms(95.2%)  — 通信/计算 = 0.05×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=33.357 ms, group_b=1.696 ms → 计入 max = 33.357 ms;被遮蔽的 group_b(1.696 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `mi355x` (EMPIRICAL), BS=622, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.059 | 34.1% | `generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=622 s=4176 n=?/n_kv=? h=?  → 单次 **0.2559 ms** × 61 层 = **15.609 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 622×7168×7168 (nvfp4)  → 单次 **0.0129 ms** × 61 层 = **0.789 ms**<br>`generation_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 622×24576×1536 (nvfp4)  → 单次 **0.0108 ms** × 61 层 = **0.661 ms** |
| Logits + Other | 0.730 | 1.5% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 622×163840×7168 (float16)  → 单次 **0.7257 ms** × 1 层 = **0.726 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.25): mem-op 8,916,992B  → 单次 **0.0044 ms** × 1 层 = **0.004 ms** |
| * Attention | 1.176 | 2.4% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=622, num_heads=64, quant_mode=fp8  → 单次 **0.0096 ms** × 61 层 = **0.588 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=622, num_heads=64, quant_mode=fp8  → 单次 **0.0096 ms** × 61 层 = **0.588 ms** |
| * Elementwise / Norm | 1.046 | 2.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.52): mem-op 35,667,968B  → 单次 **0.0086 ms** × 61 层 = **0.523 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.52): mem-op 35,667,968B  → 单次 **0.0086 ms** × 61 层 = **0.523 ms** |
| * GEMM | 0.895 | 1.8% | `generation_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 622×2112×7168 (nvfp4)  → 单次 **0.0073 ms** × 61 层 = **0.448 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 622×384×7168 (float16)  → 单次 **0.0073 ms** × 61 层 = **0.447 ms** |
| * MoE Communication | 17.189 | 34.4% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 71,335,936B on bw=5.375e+11B/s  → 单次 **0.1452 ms** × 61 层 = **8.855 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 71,335,936B on bw=5.375e+11B/s  → 单次 **0.1366 ms** × 61 层 = **8.334 ms** |
| * MoE Compute | 11.880 | 23.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4976·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1948 ms** × 61 层 = **11.880 ms** |
| **总计** | **49.974** | **100%** | |

> 通信合计:17.19 ms(34.4%)  — 计算合计:32.79 ms(65.6%)  — 通信/计算 = 0.52×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=29.516 ms, group_b=1.281 ms → 计入 max = 29.516 ms;被遮蔽的 group_b(1.281 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `ppu_m890l` (EMPIRICAL), BS=133, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16.887 | 34.0% | `generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=133 s=4176 n=?/n_kv=? h=?  → 单次 **0.2472 ms** × 61 层 = **15.076 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 133×7168×7168 (nvfp4)  → 单次 **0.0162 ms** × 61 层 = **0.985 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 133×24576×1536 (nvfp4)  → 单次 **0.0135 ms** × 61 层 = **0.825 ms** |
| Logits + Other | 1.023 | 2.1% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 133×163840×7168 (float16)  → 单次 **1.0196 ms** × 1 层 = **1.020 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.15): mem-op 1,906,688B  → 单次 **0.0037 ms** × 1 层 = **0.004 ms** |
| * Attention | 1.042 | 2.1% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=133, num_heads=64, quant_mode=fp8  → 单次 **0.0085 ms** × 61 层 = **0.521 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=133, num_heads=64, quant_mode=fp8  → 单次 **0.0085 ms** × 61 层 = **0.521 ms** |
| * Elementwise / Norm | 0.708 | 1.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.39): mem-op 7,626,752B  → 单次 **0.0058 ms** × 61 层 = **0.354 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.39): mem-op 7,626,752B  → 单次 **0.0058 ms** × 61 层 = **0.354 ms** |
| * GEMM | 0.985 | 2.0% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 133×2112×7168 (nvfp4)  → 单次 **0.0084 ms** × 61 层 = **0.512 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 133×384×7168 (float16)  → 单次 **0.0078 ms** × 61 层 = **0.474 ms** |
| * MoE Communication | 24.425 | 49.1% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 122,028,032B on bw=800,000,000,000B/s  → 单次 **0.2002 ms** × 61 层 = **12.212 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 122,028,032B on bw=800,000,000,000B/s  → 单次 **0.2002 ms** × 61 层 = **12.212 ms** |
| * MoE Compute | 4.664 | 9.4% | `generation_moe` (query_moe, compute, empirical ÷0.8): MoE tok=8512·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0765 ms** × 61 层 = **4.664 ms** |
| **总计** | **49.735** | **100%** | |

> 通信合计:24.42 ms(49.1%)  — 计算合计:25.31 ms(50.9%)  — 通信/计算 = 0.97×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=29.563 ms, group_b=1.420 ms → 计入 max = 29.563 ms;被遮蔽的 group_b(1.420 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx4090` (EMPIRICAL), BS=1, TPOT=42.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.555 | 17.8% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0637 ms** × 61 层 = **3.888 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0518 ms** × 61 层 = **3.162 ms**<br>`generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0083 ms** × 61 层 = **0.505 ms** |
| Logits + Other | 2.916 | 6.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **2.9131 ms** × 1 层 = **2.913 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 1.251 | 3.0% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0103 ms** × 61 层 = **0.625 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0103 ms** × 61 层 = **0.625 ms** |
| * Elementwise / Norm | 0.375 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.019): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.019): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms** |
| * GEMM | 2.173 | 5.1% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0238 ms** × 61 层 = **1.451 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0118 ms** × 61 层 = **0.723 ms** |
| * MoE Communication | 1.460 | 3.4% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0130 ms** × 61 层 = **0.791 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0110 ms** × 61 层 = **0.669 ms** |
| * MoE Compute | 26.664 | 62.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.4371 ms** × 61 层 = **26.664 ms** |
| **总计** | **42.394** | **100%** | |

> 通信合计:1.46 ms(3.4%)  — 计算合计:40.93 ms(96.6%)  — 通信/计算 = 0.04×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=28.846 ms, group_b=4.127 ms → 计入 max = 28.846 ms;被遮蔽的 group_b(4.127 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `ppu_m890p` (EMPIRICAL), BS=138, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16.242 | 32.6% | `generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=138 s=4176 n=?/n_kv=? h=?  → 单次 **0.2367 ms** × 61 层 = **14.437 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 138×7168×7168 (nvfp4)  → 单次 **0.0160 ms** × 61 层 = **0.978 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 138×24576×1536 (nvfp4)  → 单次 **0.0136 ms** × 61 层 = **0.827 ms** |
| Logits + Other | 0.980 | 2.0% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 138×163840×7168 (float16)  → 单次 **0.9763 ms** × 1 层 = **0.976 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.16): mem-op 1,978,368B  → 单次 **0.0037 ms** × 1 层 = **0.004 ms** |
| * Attention | 1.052 | 2.1% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=138, num_heads=64, quant_mode=fp8  → 单次 **0.0086 ms** × 61 层 = **0.526 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=138, num_heads=64, quant_mode=fp8  → 单次 **0.0086 ms** × 61 层 = **0.526 ms** |
| * Elementwise / Norm | 0.721 | 1.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.39): mem-op 7,913,472B  → 单次 **0.0059 ms** × 61 层 = **0.360 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.39): mem-op 7,913,472B  → 单次 **0.0059 ms** × 61 层 = **0.360 ms** |
| * GEMM | 0.987 | 2.0% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 138×2112×7168 (nvfp4)  → 单次 **0.0084 ms** × 61 层 = **0.512 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 138×384×7168 (float16)  → 单次 **0.0078 ms** × 61 层 = **0.475 ms** |
| * MoE Communication | 25.343 | 50.9% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 126,615,552B on bw=800,000,000,000B/s  → 单次 **0.2077 ms** × 61 层 = **12.671 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 126,615,552B on bw=800,000,000,000B/s  → 单次 **0.2077 ms** × 61 层 = **12.671 ms** |
| * MoE Compute | 4.467 | 9.0% | `generation_moe` (query_moe, compute, empirical ÷0.8): MoE tok=8832·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0732 ms** × 61 层 = **4.467 ms** |
| **总计** | **49.791** | **100%** | |

> 通信合计:25.34 ms(50.9%)  — 计算合计:24.45 ms(49.1%)  — 通信/计算 = 1.04×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=30.285 ms, group_b=1.422 ms → 计入 max = 30.285 ms;被遮蔽的 group_b(1.422 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx_pro_5000` (EMPIRICAL), BS=1, TPOT=21.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.919 | 18.4% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (nvfp4)  → 单次 **0.0319 ms** × 61 层 = **1.945 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (nvfp4)  → 单次 **0.0248 ms** × 61 层 = **1.510 ms**<br>`generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0076 ms** × 61 层 = **0.463 ms** |
| Logits + Other | 2.188 | 10.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **2.1849 ms** × 1 层 = **2.185 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0035): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 1.091 | 5.1% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0089 ms** × 61 层 = **0.545 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0089 ms** × 61 层 = **0.545 ms** |
| * Elementwise / Norm | 0.373 | 1.7% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.014): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.186 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.014): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.186 ms** |
| * GEMM | 1.407 | 6.6% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0129 ms** × 61 层 = **0.788 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0101 ms** × 61 层 = **0.618 ms** |
| * MoE Communication | 1.106 | 5.2% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0096 ms** × 61 层 = **0.588 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0085 ms** × 61 层 = **0.518 ms** |
| * MoE Compute | 11.249 | 52.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1844 ms** × 61 层 = **11.249 ms** |
| **总计** | **21.331** | **100%** | |

> 通信合计:1.11 ms(5.2%)  — 计算合计:20.23 ms(94.8%)  — 通信/计算 = 0.05×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=12.973 ms, group_b=2.200 ms → 计入 max = 12.973 ms;被遮蔽的 group_b(2.200 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h20` (EMPIRICAL), BS=1, TPOT=14.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.876 | 32.7% | `generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0428 ms** × 61 层 = **2.608 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0207 ms** × 61 层 = **1.261 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0165 ms** × 61 层 = **1.008 ms** |
| Logits + Other | 0.719 | 4.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.7162 ms** × 1 层 = **0.716 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.768 | 5.1% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0063 ms** × 61 层 = **0.384 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0063 ms** × 61 层 = **0.384 ms** |
| * Elementwise / Norm | 0.368 | 2.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0046): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0046): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.994 | 6.7% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0067 ms** × 61 层 = **0.408 ms** |
| * MoE Communication | 0.646 | 4.3% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 6.555 | 43.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1075 ms** × 61 层 = **6.555 ms** |
| **总计** | **14.927** | **100%** | |

> 通信合计:0.65 ms(4.3%)  — 计算合计:14.28 ms(95.7%)  — 通信/计算 = 0.05×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.609 ms, group_b=1.613 ms → 计入 max = 7.609 ms;被遮蔽的 group_b(1.613 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `b200_sxm` (EMPIRICAL), BS=91, TPOT=33.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.380 | 52.0% | `generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=91 s=32176 n=?/n_kv=? h=?  → 单次 **0.2668 ms** × 61 层 = **16.272 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 91×7168×7168 (nvfp4)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 91×24576×1536 (nvfp4)  → 单次 **0.0085 ms** × 61 层 = **0.520 ms** |
| Logits + Other | 0.375 | 1.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 91×163840×7168 (float16)  → 单次 **0.3719 ms** × 1 层 = **0.372 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.051): mem-op 1,304,576B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.761 | 2.3% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=91, num_heads=64, quant_mode=fp8  → 单次 **0.0062 ms** × 61 层 = **0.381 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=91, num_heads=64, quant_mode=fp8  → 单次 **0.0062 ms** × 61 层 = **0.381 ms** |
| * Elementwise / Norm | 0.465 | 1.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.17): mem-op 5,218,304B  → 单次 **0.0038 ms** × 61 层 = **0.233 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.17): mem-op 5,218,304B  → 单次 **0.0038 ms** × 61 层 = **0.233 ms** |
| * GEMM | 0.761 | 2.3% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 91×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.391 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 91×384×7168 (float16)  → 单次 **0.0061 ms** × 61 层 = **0.371 ms** |
| * MoE Communication | 2.261 | 6.8% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 10,436,608B on bw=900,000,000,000B/s  → 单次 **0.0185 ms** × 61 层 = **1.130 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 10,436,608B on bw=900,000,000,000B/s  → 单次 **0.0185 ms** × 61 层 = **1.130 ms** |
| * MoE Compute | 11.413 | 34.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=728·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1871 ms** × 61 层 = **11.413 ms** |
| **总计** | **33.417** | **100%** | |

> 通信合计:2.26 ms(6.8%)  — 计算合计:31.16 ms(93.2%)  — 通信/计算 = 0.07×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=14.045 ms, group_b=1.050 ms → 计入 max = 14.045 ms;被遮蔽的 group_b(1.050 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h20_96gb` (EMPIRICAL), BS=1, TPOT=14.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.876 | 32.7% | `generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0428 ms** × 61 层 = **2.608 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0207 ms** × 61 层 = **1.261 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0165 ms** × 61 层 = **1.008 ms** |
| Logits + Other | 0.719 | 4.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.7162 ms** × 1 层 = **0.716 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.768 | 5.1% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0063 ms** × 61 层 = **0.384 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0063 ms** × 61 层 = **0.384 ms** |
| * Elementwise / Norm | 0.368 | 2.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0046): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0046): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.994 | 6.7% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0067 ms** × 61 层 = **0.408 ms** |
| * MoE Communication | 0.646 | 4.3% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 6.555 | 43.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1075 ms** × 61 层 = **6.555 ms** |
| **总计** | **14.927** | **100%** | |

> 通信合计:0.65 ms(4.3%)  — 计算合计:14.28 ms(95.7%)  — 通信/计算 = 0.05×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.609 ms, group_b=1.613 ms → 计入 max = 7.609 ms;被遮蔽的 group_b(1.613 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `b300_sxm` (EMPIRICAL), BS=173, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 32.060 | 64.3% | `generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=173 s=32176 n=?/n_kv=? h=?  → 单次 **0.5071 ms** × 61 层 = **30.935 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 173×7168×7168 (nvfp4)  → 单次 **0.0097 ms** × 61 层 = **0.594 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 173×24576×1536 (nvfp4)  → 单次 **0.0087 ms** × 61 层 = **0.532 ms** |
| Logits + Other | 0.380 | 0.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 173×163840×7168 (float16)  → 单次 **0.3762 ms** × 1 层 = **0.376 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.092): mem-op 2,480,128B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.825 | 1.7% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=173, num_heads=64, quant_mode=fp8  → 单次 **0.0068 ms** × 61 层 = **0.413 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=173, num_heads=64, quant_mode=fp8  → 单次 **0.0068 ms** × 61 层 = **0.413 ms** |
| * Elementwise / Norm | 0.555 | 1.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.27): mem-op 9,920,512B  → 单次 **0.0046 ms** × 61 层 = **0.278 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.27): mem-op 9,920,512B  → 单次 **0.0046 ms** × 61 层 = **0.278 ms** |
| * GEMM | 0.777 | 1.6% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 173×2112×7168 (nvfp4)  → 单次 **0.0065 ms** × 61 层 = **0.395 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 173×384×7168 (float16)  → 单次 **0.0063 ms** × 61 层 = **0.382 ms** |
| * MoE Communication | 3.748 | 7.5% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 19,841,024B on bw=900,000,000,000B/s  → 单次 **0.0307 ms** × 61 层 = **1.874 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 19,841,024B on bw=900,000,000,000B/s  → 单次 **0.0307 ms** × 61 层 = **1.874 ms** |
| * MoE Compute | 11.485 | 23.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1384·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1883 ms** × 61 层 = **11.485 ms** |
| **总计** | **49.831** | **100%** | |

> 通信合计:3.75 ms(7.5%)  — 计算合计:46.08 ms(92.5%)  — 通信/计算 = 0.08×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=15.616 ms, group_b=1.068 ms → 计入 max = 15.616 ms;被遮蔽的 group_b(1.068 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `gb200` (EMPIRICAL), BS=130, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.362 | 48.9% | `generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=130 s=32176 n=?/n_kv=? h=?  → 单次 **0.3811 ms** × 61 层 = **23.246 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 130×7168×7168 (nvfp4)  → 单次 **0.0097 ms** × 61 层 = **0.590 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 130×24576×1536 (nvfp4)  → 单次 **0.0086 ms** × 61 层 = **0.526 ms** |
| Logits + Other | 0.377 | 0.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 130×163840×7168 (float16)  → 单次 **0.3739 ms** × 1 层 = **0.374 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.071): mem-op 1,863,680B  → 单次 **0.0033 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.791 | 1.6% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=130, num_heads=64, quant_mode=fp8  → 单次 **0.0065 ms** × 61 层 = **0.396 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=130, num_heads=64, quant_mode=fp8  → 单次 **0.0065 ms** × 61 层 = **0.396 ms** |
| * Elementwise / Norm | 0.508 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.22): mem-op 7,454,720B  → 单次 **0.0042 ms** × 61 层 = **0.254 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.22): mem-op 7,454,720B  → 单次 **0.0042 ms** × 61 层 = **0.254 ms** |
| * GEMM | 0.769 | 1.5% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 130×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.393 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 130×384×7168 (float16)  → 单次 **0.0062 ms** × 61 层 = **0.376 ms** |
| * MoE Communication | 21.221 | 42.6% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 119,275,520B on bw=900,000,000,000B/s  → 单次 **0.1739 ms** × 61 层 = **10.611 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 119,275,520B on bw=900,000,000,000B/s  → 单次 **0.1739 ms** × 61 层 = **10.611 ms** |
| * MoE Compute | 1.836 | 3.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8320·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0301 ms** × 61 层 = **1.836 ms** |
| **总计** | **49.865** | **100%** | |

> 通信合计:21.22 ms(42.6%)  — 计算合计:28.64 ms(57.4%)  — 通信/计算 = 0.74×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=23.433 ms, group_b=1.059 ms → 计入 max = 23.433 ms;被遮蔽的 group_b(1.059 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h200_sxm` (EMPIRICAL), BS=1, TPOT=11.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.676 | 23.1% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0184 ms** × 61 层 = **1.121 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0148 ms** × 61 层 = **0.905 ms**<br>`generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0106 ms** × 61 层 = **0.650 ms** |
| Logits + Other | 0.615 | 5.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.6118 ms** × 1 层 = **0.612 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00099): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.745 | 6.4% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0061 ms** × 61 层 = **0.372 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0061 ms** × 61 层 = **0.372 ms** |
| * Elementwise / Norm | 0.368 | 3.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.004): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.004): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.938 | 8.1% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0089 ms** × 61 层 = **0.546 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0064 ms** × 61 层 = **0.393 ms** |
| * MoE Communication | 0.646 | 5.6% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 5.599 | 48.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.0918 ms** × 61 层 = **5.599 ms** |
| **总计** | **11.587** | **100%** | |

> 通信合计:0.65 ms(5.6%)  — 计算合计:10.94 ms(94.4%)  — 通信/计算 = 0.06×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.638 ms, group_b=1.493 ms → 计入 max = 6.638 ms;被遮蔽的 group_b(1.493 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `ascend_950pr` (EMPIRICAL), BS=1, TPOT=18.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.200 | 22.3% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (nvfp4)  → 单次 **0.0276 ms** × 61 层 = **1.683 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (nvfp4)  → 单次 **0.0216 ms** × 61 层 = **1.318 ms**<br>`generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0197 ms** × 61 层 = **1.199 ms** |
| Logits + Other | 1.838 | 9.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **1.8353 ms** × 1 层 = **1.835 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.003): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 1.014 | 5.4% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0083 ms** × 61 层 = **0.507 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0083 ms** × 61 层 = **0.507 ms** |
| * Elementwise / Norm | 0.371 | 2.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.012): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.186 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.012): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.186 ms** |
| * GEMM | 1.279 | 6.8% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0117 ms** × 61 层 = **0.711 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0093 ms** × 61 层 = **0.568 ms** |
| * MoE Communication | 0.652 | 3.5% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0054 ms** × 61 层 = **0.327 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0053 ms** × 61 层 = **0.326 ms** |
| * MoE Compute | 9.449 | 50.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4·topk=8, H=7168, I=2048, E=384/EP=4  → 单次 **0.1549 ms** × 61 层 = **9.449 ms** |
| **总计** | **18.804** | **100%** | |

> 通信合计:0.65 ms(3.5%)  — 计算合计:18.15 ms(96.5%)  — 通信/计算 = 0.04×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.669 ms, group_b=1.975 ms → 计入 max = 10.669 ms;被遮蔽的 group_b(1.975 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `gb300` (EMPIRICAL), BS=130, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.362 | 48.9% | `generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=130 s=32176 n=?/n_kv=? h=?  → 单次 **0.3811 ms** × 61 层 = **23.246 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 130×7168×7168 (nvfp4)  → 单次 **0.0097 ms** × 61 层 = **0.590 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 130×24576×1536 (nvfp4)  → 单次 **0.0086 ms** × 61 层 = **0.526 ms** |
| Logits + Other | 0.377 | 0.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 130×163840×7168 (float16)  → 单次 **0.3739 ms** × 1 层 = **0.374 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.071): mem-op 1,863,680B  → 单次 **0.0033 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.791 | 1.6% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=130, num_heads=64, quant_mode=fp8  → 单次 **0.0065 ms** × 61 层 = **0.396 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=130, num_heads=64, quant_mode=fp8  → 单次 **0.0065 ms** × 61 层 = **0.396 ms** |
| * Elementwise / Norm | 0.508 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.22): mem-op 7,454,720B  → 单次 **0.0042 ms** × 61 层 = **0.254 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.22): mem-op 7,454,720B  → 单次 **0.0042 ms** × 61 层 = **0.254 ms** |
| * GEMM | 0.769 | 1.5% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 130×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.393 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 130×384×7168 (float16)  → 单次 **0.0062 ms** × 61 层 = **0.376 ms** |
| * MoE Communication | 21.221 | 42.6% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 119,275,520B on bw=900,000,000,000B/s  → 单次 **0.1739 ms** × 61 层 = **10.611 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 119,275,520B on bw=900,000,000,000B/s  → 单次 **0.1739 ms** × 61 层 = **10.611 ms** |
| * MoE Compute | 1.836 | 3.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8320·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0301 ms** × 61 层 = **1.836 ms** |
| **总计** | **49.865** | **100%** | |

> 通信合计:21.22 ms(42.6%)  — 计算合计:28.64 ms(57.4%)  — 通信/计算 = 0.74×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=23.433 ms, group_b=1.059 ms → 计入 max = 23.433 ms;被遮蔽的 group_b(1.059 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx_pro_6000` (EMPIRICAL), BS=3, TPOT=41.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.999 | 14.6% | `generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=3 s=32176 n=?/n_kv=? h=?  → 单次 **0.0491 ms** × 61 层 = **2.992 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×7168×7168 (nvfp4)  → 单次 **0.0276 ms** × 61 层 = **1.686 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×24576×1536 (nvfp4)  → 单次 **0.0217 ms** × 61 层 = **1.321 ms** |
| Logits + Other | 1.842 | 4.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×163840×7168 (float16)  → 单次 **1.8393 ms** × 1 层 = **1.839 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0089): mem-op 43,008B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 1.022 | 2.5% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=3, num_heads=64, quant_mode=fp8  → 单次 **0.0084 ms** × 61 层 = **0.511 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=3, num_heads=64, quant_mode=fp8  → 单次 **0.0084 ms** × 61 层 = **0.511 ms** |
| * Elementwise / Norm | 0.382 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.034): mem-op 172,032B  → 单次 **0.0031 ms** × 61 层 = **0.191 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.034): mem-op 172,032B  → 单次 **0.0031 ms** × 61 层 = **0.191 ms** |
| * GEMM | 1.282 | 3.1% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×2112×7168 (nvfp4)  → 单次 **0.0117 ms** × 61 层 = **0.712 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×384×7168 (float16)  → 单次 **0.0093 ms** × 61 层 = **0.570 ms** |
| * MoE Communication | 2.098 | 5.1% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 344,064B on bw=48,000,000,000B/s  → 单次 **0.0189 ms** × 61 层 = **1.155 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 344,064B on bw=48,000,000,000B/s  → 单次 **0.0155 ms** × 61 层 = **0.943 ms** |
| * MoE Compute | 28.400 | 69.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=24·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.4656 ms** × 61 层 = **28.400 ms** |
| **总计** | **41.027** | **100%** | |

> 通信合计:2.10 ms(5.1%)  — 计算合计:38.93 ms(94.9%)  — 通信/计算 = 0.05×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=31.068 ms, group_b=1.979 ms → 计入 max = 31.068 ms;被遮蔽的 group_b(1.979 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h100_sxm` (EMPIRICAL), BS=1, TPOT=15.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.372 | 22.2% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0242 ms** × 61 层 = **1.475 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0191 ms** × 61 层 = **1.165 ms**<br>`generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0120 ms** × 61 层 = **0.732 ms** |
| Logits + Other | 0.880 | 5.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.8765 ms** × 1 层 = **0.877 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0014): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.803 | 5.3% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0066 ms** × 61 层 = **0.401 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0066 ms** × 61 层 = **0.401 ms** |
| * Elementwise / Norm | 0.369 | 2.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0057): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0057): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 1.080 | 7.1% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.650 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0071 ms** × 61 层 = **0.431 ms** |
| * MoE Communication | 0.646 | 4.3% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 8.023 | 52.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1315 ms** × 61 层 = **8.023 ms** |
| **总计** | **15.172** | **100%** | |

> 通信合计:0.65 ms(4.3%)  — 计算合计:14.53 ms(95.7%)  — 通信/计算 = 0.04×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=9.100 ms, group_b=1.796 ms → 计入 max = 9.100 ms;被遮蔽的 group_b(1.796 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `ppu_m890p` (EMPIRICAL), BS=41, TPOT=49.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.419 | 71.5% | `generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=41 s=32176 n=?/n_kv=? h=?  → 单次 **0.5519 ms** × 61 层 = **33.664 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 41×7168×7168 (nvfp4)  → 单次 **0.0157 ms** × 61 层 = **0.961 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 41×24576×1536 (nvfp4)  → 单次 **0.0130 ms** × 61 层 = **0.795 ms** |
| Logits + Other | 0.872 | 1.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 41×163840×7168 (float16)  → 单次 **0.8687 ms** × 1 层 = **0.869 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.054): mem-op 587,776B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.873 | 1.8% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=41, num_heads=64, quant_mode=fp8  → 单次 **0.0072 ms** × 61 层 = **0.437 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=41, num_heads=64, quant_mode=fp8  → 单次 **0.0072 ms** × 61 层 = **0.437 ms** |
| * Elementwise / Norm | 0.471 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.18): mem-op 2,351,104B  → 单次 **0.0039 ms** × 61 层 = **0.236 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.18): mem-op 2,351,104B  → 单次 **0.0039 ms** × 61 层 = **0.236 ms** |
| * GEMM | 0.943 | 1.9% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 41×2112×7168 (nvfp4)  → 单次 **0.0082 ms** × 61 层 = **0.501 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 41×384×7168 (float16)  → 单次 **0.0073 ms** × 61 层 = **0.442 ms** |
| * MoE Communication | 7.529 | 15.2% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 37,617,664B on bw=800,000,000,000B/s  → 单次 **0.0617 ms** × 61 层 = **3.765 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 37,617,664B on bw=800,000,000,000B/s  → 单次 **0.0617 ms** × 61 层 = **3.765 ms** |
| * MoE Compute | 3.418 | 6.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2624·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0560 ms** × 61 层 = **3.418 ms** |
| **总计** | **49.527** | **100%** | |

> 通信合计:7.53 ms(15.2%)  — 计算合计:42.00 ms(84.8%)  — 通信/计算 = 0.18×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=11.390 ms, group_b=1.370 ms → 计入 max = 11.390 ms;被遮蔽的 group_b(1.370 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `ppu_m890l` (EMPIRICAL), BS=38, TPOT=49.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.561 | 72.4% | `generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=38 s=32176 n=?/n_kv=? h=?  → 单次 **0.5542 ms** × 61 层 = **33.807 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 38×7168×7168 (nvfp4)  → 单次 **0.0157 ms** × 61 层 = **0.960 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 38×24576×1536 (nvfp4)  → 单次 **0.0130 ms** × 61 层 = **0.794 ms** |
| Logits + Other | 0.872 | 1.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 38×163840×7168 (float16)  → 单次 **0.8683 ms** × 1 层 = **0.868 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.05): mem-op 544,768B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.868 | 1.8% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=38, num_heads=64, quant_mode=fp8  → 单次 **0.0071 ms** × 61 层 = **0.434 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=38, num_heads=64, quant_mode=fp8  → 单次 **0.0071 ms** × 61 层 = **0.434 ms** |
| * Elementwise / Norm | 0.464 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.17): mem-op 2,179,072B  → 单次 **0.0038 ms** × 61 层 = **0.232 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.17): mem-op 2,179,072B  → 单次 **0.0038 ms** × 61 层 = **0.232 ms** |
| * GEMM | 0.942 | 1.9% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 38×2112×7168 (nvfp4)  → 单次 **0.0082 ms** × 61 层 = **0.500 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 38×384×7168 (float16)  → 单次 **0.0072 ms** × 61 层 = **0.441 ms** |
| * MoE Communication | 6.978 | 14.2% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 34,865,152B on bw=800,000,000,000B/s  → 单次 **0.0572 ms** × 61 层 = **3.489 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 34,865,152B on bw=800,000,000,000B/s  → 单次 **0.0572 ms** × 61 层 = **3.489 ms** |
| * MoE Compute | 3.412 | 6.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2432·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0559 ms** × 61 层 = **3.412 ms** |
| **总计** | **49.097** | **100%** | |

> 通信合计:6.98 ms(14.2%)  — 计算合计:42.12 ms(85.8%)  — 通信/计算 = 0.17×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.832 ms, group_b=1.369 ms → 计入 max = 10.832 ms;被遮蔽的 group_b(1.369 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h800_sxm` (EMPIRICAL), BS=1, TPOT=15.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.372 | 22.2% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0242 ms** × 61 层 = **1.475 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0191 ms** × 61 层 = **1.165 ms**<br>`generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0120 ms** × 61 层 = **0.732 ms** |
| Logits + Other | 0.880 | 5.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.8765 ms** × 1 层 = **0.877 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0014): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.803 | 5.3% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0066 ms** × 61 层 = **0.401 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0066 ms** × 61 层 = **0.401 ms** |
| * Elementwise / Norm | 0.369 | 2.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0057): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0057): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 1.080 | 7.1% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.650 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0071 ms** × 61 层 = **0.431 ms** |
| * MoE Communication | 0.692 | 4.5% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0057 ms** × 61 层 = **0.346 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0057 ms** × 61 层 = **0.346 ms** |
| * MoE Compute | 8.023 | 52.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1315 ms** × 61 层 = **8.023 ms** |
| **总计** | **15.218** | **100%** | |

> 通信合计:0.69 ms(4.5%)  — 计算合计:14.53 ms(95.5%)  — 通信/计算 = 0.05×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=9.145 ms, group_b=1.796 ms → 计入 max = 9.145 ms;被遮蔽的 group_b(1.796 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `mi308x` (EMPIRICAL), BS=8, TPOT=49.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.325 | 31.1% | `generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=8 s=32176 n=?/n_kv=? h=?  → 单次 **0.2201 ms** × 61 层 = **13.428 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×7168×7168 (fp8)  → 单次 **0.0171 ms** × 61 层 = **1.046 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×24576×1536 (fp8)  → 单次 **0.0140 ms** × 61 层 = **0.851 ms** |
| Logits + Other | 0.558 | 1.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×163840×7168 (float16)  → 单次 **0.5546 ms** × 1 层 = **0.555 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0071): mem-op 114,688B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.740 | 1.5% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=8, num_heads=64, quant_mode=fp8  → 单次 **0.0061 ms** × 61 层 = **0.370 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=8, num_heads=64, quant_mode=fp8  → 单次 **0.0061 ms** × 61 层 = **0.370 ms** |
| * Elementwise / Norm | 0.379 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.028): mem-op 458,752B  → 单次 **0.0031 ms** × 61 层 = **0.190 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.028): mem-op 458,752B  → 单次 **0.0031 ms** × 61 层 = **0.190 ms** |
| * GEMM | 0.910 | 1.8% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×2112×7168 (fp8)  → 单次 **0.0086 ms** × 61 层 = **0.524 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×384×7168 (float16)  → 单次 **0.0063 ms** × 61 层 = **0.386 ms** |
| * MoE Communication | 0.875 | 1.8% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 917,504B on bw=4.480e+11B/s  → 单次 **0.0072 ms** × 61 层 = **0.442 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 917,504B on bw=4.480e+11B/s  → 单次 **0.0071 ms** × 61 层 = **0.434 ms** |
| * MoE Compute | 30.432 | 61.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=64·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.4989 ms** × 61 层 = **30.432 ms** |
| **总计** | **49.219** | **100%** | |

> 通信合计:0.88 ms(1.8%)  — 计算合计:48.34 ms(98.2%)  — 通信/计算 = 0.02×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=31.693 ms, group_b=1.430 ms → 计入 max = 31.693 ms;被遮蔽的 group_b(1.430 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx5090` (EMPIRICAL), BS=1, TPOT=17.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.853 | 22.0% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (nvfp4)  → 单次 **0.0251 ms** × 61 层 = **1.530 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (nvfp4)  → 单次 **0.0198 ms** × 61 层 = **1.205 ms**<br>`generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0183 ms** × 61 层 = **1.118 ms** |
| Logits + Other | 1.634 | 9.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **1.6314 ms** × 1 层 = **1.631 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0026): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.969 | 5.5% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0079 ms** × 61 层 = **0.484 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0079 ms** × 61 层 = **0.484 ms** |
| * Elementwise / Norm | 0.371 | 2.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.01): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.01): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| * GEMM | 1.205 | 6.9% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0109 ms** × 61 层 = **0.666 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0088 ms** × 61 层 = **0.539 ms** |
| * MoE Communication | 1.106 | 6.3% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0096 ms** × 61 层 = **0.588 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0085 ms** × 61 层 = **0.518 ms** |
| * MoE Compute | 8.399 | 47.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1377 ms** × 61 层 = **8.399 ms** |
| **总计** | **17.537** | **100%** | |

> 通信合计:1.11 ms(6.3%)  — 计算合计:16.43 ms(93.7%)  — 通信/计算 = 0.07×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.044 ms, group_b=1.843 ms → 计入 max = 10.044 ms;被遮蔽的 group_b(1.843 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `l20` (EMPIRICAL), BS=1, TPOT=50.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9.831 | 19.6% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0744 ms** × 61 层 = **4.536 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0547 ms** × 61 层 = **3.334 ms**<br>`generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0321 ms** × 61 层 = **1.961 ms** |
| Logits + Other | 3.402 | 6.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **3.3987 ms** × 1 层 = **3.399 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0055): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 1.358 | 2.7% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0111 ms** × 61 层 = **0.679 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0111 ms** × 61 层 = **0.679 ms** |
| * Elementwise / Norm | 0.376 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.022): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.188 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.022): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.188 ms** |
| * GEMM | 2.434 | 4.9% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0269 ms** × 61 层 = **1.642 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0130 ms** × 61 层 = **0.792 ms** |
| * MoE Communication | 1.562 | 3.1% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0139 ms** × 61 层 = **0.849 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0117 ms** × 61 层 = **0.713 ms** |
| * MoE Compute | 31.108 | 62.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.5100 ms** × 61 层 = **31.108 ms** |
| **总计** | **50.070** | **100%** | |

> 通信合计:1.56 ms(3.1%)  — 计算合计:48.51 ms(96.9%)  — 通信/计算 = 0.03×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=33.462 ms, group_b=4.683 ms → 计入 max = 33.462 ms;被遮蔽的 group_b(4.683 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `mi355x` (EMPIRICAL), BS=165, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.628 | 61.5% | `generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=165 s=32176 n=?/n_kv=? h=?  → 单次 **0.4837 ms** × 61 层 = **29.504 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 165×7168×7168 (nvfp4)  → 单次 **0.0097 ms** × 61 层 = **0.593 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 165×24576×1536 (nvfp4)  → 单次 **0.0087 ms** × 61 层 = **0.530 ms** |
| Logits + Other | 0.379 | 0.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 165×163840×7168 (float16)  → 单次 **0.3758 ms** × 1 层 = **0.376 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.088): mem-op 2,365,440B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.819 | 1.6% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=165, num_heads=64, quant_mode=fp8  → 单次 **0.0067 ms** × 61 层 = **0.409 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=165, num_heads=64, quant_mode=fp8  → 单次 **0.0067 ms** × 61 层 = **0.409 ms** |
| * Elementwise / Norm | 0.546 | 1.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.26): mem-op 9,461,760B  → 单次 **0.0045 ms** × 61 层 = **0.273 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.26): mem-op 9,461,760B  → 单次 **0.0045 ms** × 61 层 = **0.273 ms** |
| * GEMM | 0.776 | 1.6% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 165×2112×7168 (nvfp4)  → 单次 **0.0065 ms** × 61 层 = **0.394 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 165×384×7168 (float16)  → 单次 **0.0062 ms** × 61 层 = **0.381 ms** |
| * MoE Communication | 5.170 | 10.4% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 18,923,520B on bw=5.375e+11B/s  → 单次 **0.0435 ms** × 61 层 = **2.654 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 18,923,520B on bw=5.375e+11B/s  → 单次 **0.0412 ms** × 61 层 = **2.516 ms** |
| * MoE Compute | 11.478 | 23.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1320·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1882 ms** × 61 层 = **11.478 ms** |
| **总计** | **49.796** | **100%** | |

> 通信合计:5.17 ms(10.4%)  — 计算合计:44.63 ms(89.6%)  — 通信/计算 = 0.12×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=17.029 ms, group_b=1.067 ms → 计入 max = 17.029 ms;被遮蔽的 group_b(1.067 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `ppu_m530` (EMPIRICAL), BS=22, TPOT=49.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 32.754 | 66.4% | `generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=22 s=32176 n=?/n_kv=? h=?  → 单次 **0.5006 ms** × 61 层 = **30.535 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 22×7168×7168 (nvfp4)  → 单次 **0.0201 ms** × 61 层 = **1.229 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 22×24576×1536 (nvfp4)  → 单次 **0.0162 ms** × 61 层 = **0.990 ms** |
| Logits + Other | 1.230 | 2.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 22×163840×7168 (float16)  → 单次 **1.2273 ms** × 1 层 = **1.227 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.042): mem-op 315,392B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.934 | 1.9% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=22, num_heads=64, quant_mode=fp8  → 单次 **0.0077 ms** × 61 层 = **0.467 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=22, num_heads=64, quant_mode=fp8  → 单次 **0.0077 ms** × 61 层 = **0.467 ms** |
| * Elementwise / Norm | 0.446 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.14): mem-op 1,261,568B  → 单次 **0.0037 ms** × 61 层 = **0.223 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.14): mem-op 1,261,568B  → 单次 **0.0037 ms** × 61 层 = **0.223 ms** |
| * GEMM | 1.070 | 2.2% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 22×2112×7168 (nvfp4)  → 单次 **0.0095 ms** × 61 层 = **0.579 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 22×384×7168 (float16)  → 单次 **0.0080 ms** × 61 层 = **0.490 ms** |
| * MoE Communication | 8.080 | 16.4% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 20,185,088B on bw=400,000,000,000B/s  → 单次 **0.0662 ms** × 61 层 = **4.040 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 20,185,088B on bw=400,000,000,000B/s  → 单次 **0.0662 ms** × 61 层 = **4.040 ms** |
| * MoE Compute | 4.787 | 9.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1408·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0785 ms** × 61 层 = **4.787 ms** |
| **总计** | **49.301** | **100%** | |

> 通信合计:8.08 ms(16.4%)  — 计算合计:41.22 ms(83.6%)  — 通信/计算 = 0.20×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=13.357 ms, group_b=1.597 ms → 计入 max = 13.357 ms;被遮蔽的 group_b(1.597 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx4090` (EMPIRICAL), BS=1, TPOT=43.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.775 | 20.1% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0637 ms** × 61 层 = **3.888 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0518 ms** × 61 层 = **3.162 ms**<br>`generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0283 ms** × 61 层 = **1.725 ms** |
| Logits + Other | 2.916 | 6.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **2.9131 ms** × 1 层 = **2.913 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 1.251 | 2.9% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0103 ms** × 61 层 = **0.625 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0103 ms** × 61 层 = **0.625 ms** |
| * Elementwise / Norm | 0.375 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.019): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.019): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms** |
| * GEMM | 2.173 | 5.0% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0238 ms** × 61 层 = **1.451 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0118 ms** × 61 层 = **0.723 ms** |
| * MoE Communication | 1.460 | 3.3% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0130 ms** × 61 层 = **0.791 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0110 ms** × 61 层 = **0.669 ms** |
| * MoE Compute | 26.664 | 61.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.4371 ms** × 61 层 = **26.664 ms** |
| **总计** | **43.614** | **100%** | |

> 通信合计:1.46 ms(3.3%)  — 计算合计:42.15 ms(96.7%)  — 通信/计算 = 0.03×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=28.846 ms, group_b=4.127 ms → 计入 max = 28.846 ms;被遮蔽的 group_b(4.127 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx_pro_5000` (EMPIRICAL), BS=1, TPOT=22.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.002 | 22.3% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (nvfp4)  → 单次 **0.0319 ms** × 61 层 = **1.945 ms**<br>`generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0254 ms** × 61 层 = **1.547 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (nvfp4)  → 单次 **0.0248 ms** × 61 层 = **1.510 ms** |
| Logits + Other | 2.188 | 9.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **2.1849 ms** × 1 层 = **2.185 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0035): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 1.091 | 4.9% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0089 ms** × 61 层 = **0.545 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0089 ms** × 61 层 = **0.545 ms** |
| * Elementwise / Norm | 0.373 | 1.7% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.014): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.186 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.014): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.186 ms** |
| * GEMM | 1.407 | 6.3% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0129 ms** × 61 层 = **0.788 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0101 ms** × 61 层 = **0.618 ms** |
| * MoE Communication | 1.106 | 4.9% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0096 ms** × 61 层 = **0.588 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0085 ms** × 61 层 = **0.518 ms** |
| * MoE Compute | 11.249 | 50.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1844 ms** × 61 层 = **11.249 ms** |
| **总计** | **22.415** | **100%** | |

> 通信合计:1.11 ms(4.9%)  — 计算合计:21.31 ms(95.1%)  — 通信/计算 = 0.05×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=12.973 ms, group_b=2.200 ms → 计入 max = 12.973 ms;被遮蔽的 group_b(2.200 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx4090_48gb` (EMPIRICAL), BS=1, TPOT=43.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.775 | 20.1% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0637 ms** × 61 层 = **3.888 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0518 ms** × 61 层 = **3.162 ms**<br>`generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0283 ms** × 61 层 = **1.725 ms** |
| Logits + Other | 2.916 | 6.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **2.9131 ms** × 1 层 = **2.913 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 1.251 | 2.9% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0103 ms** × 61 层 = **0.625 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0103 ms** × 61 层 = **0.625 ms** |
| * Elementwise / Norm | 0.375 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.019): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.019): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms** |
| * GEMM | 2.173 | 5.0% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0238 ms** × 61 层 = **1.451 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0118 ms** × 61 层 = **0.723 ms** |
| * MoE Communication | 1.460 | 3.3% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0130 ms** × 61 层 = **0.791 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0110 ms** × 61 层 = **0.669 ms** |
| * MoE Compute | 26.664 | 61.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.4371 ms** × 61 层 = **26.664 ms** |
| **总计** | **43.614** | **100%** | |

> 通信合计:1.46 ms(3.3%)  — 计算合计:42.15 ms(96.7%)  — 通信/计算 = 0.03×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=28.846 ms, group_b=4.127 ms → 计入 max = 28.846 ms;被遮蔽的 group_b(4.127 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h20_96gb` (EMPIRICAL), BS=1, TPOT=16.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.867 | 40.6% | `generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0754 ms** × 61 层 = **4.599 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0207 ms** × 61 层 = **1.261 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0165 ms** × 61 层 = **1.008 ms** |
| Logits + Other | 0.719 | 4.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.7162 ms** × 1 层 = **0.716 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.768 | 4.5% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0063 ms** × 61 层 = **0.384 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0063 ms** × 61 层 = **0.384 ms** |
| * Elementwise / Norm | 0.368 | 2.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0046): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0046): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.994 | 5.9% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0067 ms** × 61 层 = **0.408 ms** |
| * MoE Communication | 0.646 | 3.8% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 6.555 | 38.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1075 ms** × 61 层 = **6.555 ms** |
| **总计** | **16.918** | **100%** | |

> 通信合计:0.65 ms(3.8%)  — 计算合计:16.27 ms(96.2%)  — 通信/计算 = 0.04×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.609 ms, group_b=1.613 ms → 计入 max = 7.609 ms;被遮蔽的 group_b(1.613 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `b200_sxm` (EMPIRICAL), BS=45, TPOT=32.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.050 | 53.1% | `generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=45 s=64176 n=?/n_kv=? h=?  → 单次 **0.2615 ms** × 61 层 = **15.952 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 45×7168×7168 (nvfp4)  → 单次 **0.0096 ms** × 61 层 = **0.584 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 45×24576×1536 (nvfp4)  → 单次 **0.0084 ms** × 61 层 = **0.514 ms** |
| Logits + Other | 0.373 | 1.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 45×163840×7168 (float16)  → 单次 **0.3694 ms** × 1 层 = **0.369 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.026): mem-op 645,120B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.725 | 2.3% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=45, num_heads=64, quant_mode=fp8  → 单次 **0.0059 ms** × 61 层 = **0.363 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=45, num_heads=64, quant_mode=fp8  → 单次 **0.0059 ms** × 61 层 = **0.363 ms** |
| * Elementwise / Norm | 0.415 | 1.3% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.095): mem-op 2,580,480B  → 单次 **0.0034 ms** × 61 层 = **0.208 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.095): mem-op 2,580,480B  → 单次 **0.0034 ms** × 61 层 = **0.208 ms** |
| * GEMM | 0.752 | 2.3% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 45×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.388 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 45×384×7168 (float16)  → 单次 **0.0060 ms** × 61 层 = **0.364 ms** |
| * MoE Communication | 1.426 | 4.4% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 5,160,960B on bw=900,000,000,000B/s  → 单次 **0.0117 ms** × 61 层 = **0.713 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 5,160,960B on bw=900,000,000,000B/s  → 单次 **0.0117 ms** × 61 层 = **0.713 ms** |
| * MoE Compute | 11.373 | 35.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=360·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1864 ms** × 61 层 = **11.373 ms** |
| **总计** | **32.114** | **100%** | |

> 通信合计:1.43 ms(4.4%)  — 计算合计:30.69 ms(95.6%)  — 通信/计算 = 0.05×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=13.163 ms, group_b=1.039 ms → 计入 max = 13.163 ms;被遮蔽的 group_b(1.039 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `gb200` (EMPIRICAL), BS=76, TPOT=44.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 28.046 | 62.9% | `generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=76 s=64176 n=?/n_kv=? h=?  → 单次 **0.4417 ms** × 61 层 = **26.942 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 76×7168×7168 (nvfp4)  → 单次 **0.0096 ms** × 61 层 = **0.586 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 76×24576×1536 (nvfp4)  → 单次 **0.0085 ms** × 61 层 = **0.518 ms** |
| Logits + Other | 0.374 | 0.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 76×163840×7168 (float16)  → 单次 **0.3711 ms** × 1 层 = **0.371 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.043): mem-op 1,089,536B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.749 | 1.7% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=76, num_heads=64, quant_mode=fp8  → 单次 **0.0061 ms** × 61 层 = **0.375 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=76, num_heads=64, quant_mode=fp8  → 单次 **0.0061 ms** × 61 层 = **0.375 ms** |
| * Elementwise / Norm | 0.449 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.15): mem-op 4,358,144B  → 单次 **0.0037 ms** × 61 层 = **0.225 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.15): mem-op 4,358,144B  → 单次 **0.0037 ms** × 61 层 = **0.225 ms** |
| * GEMM | 0.758 | 1.7% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 76×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.390 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 76×384×7168 (float16)  → 单次 **0.0060 ms** × 61 层 = **0.368 ms** |
| * MoE Communication | 12.406 | 27.8% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 69,730,304B on bw=900,000,000,000B/s  → 单次 **0.1017 ms** × 61 层 = **6.203 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 69,730,304B on bw=900,000,000,000B/s  → 单次 **0.1017 ms** × 61 层 = **6.203 ms** |
| * MoE Compute | 1.788 | 4.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4864·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0293 ms** × 61 层 = **1.788 ms** |
| **总计** | **44.572** | **100%** | |

> 通信合计:12.41 ms(27.8%)  — 计算合计:32.17 ms(72.2%)  — 通信/计算 = 0.39×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=14.563 ms, group_b=1.046 ms → 计入 max = 14.563 ms;被遮蔽的 group_b(1.046 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `b300_sxm` (EMPIRICAL), BS=92, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 33.721 | 67.7% | `generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=92 s=64176 n=?/n_kv=? h=?  → 单次 **0.5346 ms** × 61 层 = **32.614 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 92×7168×7168 (nvfp4)  → 单次 **0.0096 ms** × 61 层 = **0.588 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 92×24576×1536 (nvfp4)  → 单次 **0.0085 ms** × 61 层 = **0.520 ms** |
| Logits + Other | 0.375 | 0.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 92×163840×7168 (float16)  → 单次 **0.3719 ms** × 1 层 = **0.372 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.051): mem-op 1,318,912B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.762 | 1.5% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=92, num_heads=64, quant_mode=fp8  → 单次 **0.0062 ms** × 61 层 = **0.381 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=92, num_heads=64, quant_mode=fp8  → 单次 **0.0062 ms** × 61 层 = **0.381 ms** |
| * Elementwise / Norm | 0.467 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.17): mem-op 5,275,648B  → 单次 **0.0038 ms** × 61 层 = **0.233 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.17): mem-op 5,275,648B  → 单次 **0.0038 ms** × 61 层 = **0.233 ms** |
| * GEMM | 0.761 | 1.5% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 92×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.391 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 92×384×7168 (float16)  → 单次 **0.0061 ms** × 61 层 = **0.371 ms** |
| * MoE Communication | 2.279 | 4.6% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 10,551,296B on bw=900,000,000,000B/s  → 单次 **0.0187 ms** × 61 层 = **1.139 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 10,551,296B on bw=900,000,000,000B/s  → 单次 **0.0187 ms** × 61 层 = **1.139 ms** |
| * MoE Compute | 11.414 | 22.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=736·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1871 ms** × 61 层 = **11.414 ms** |
| **总计** | **49.779** | **100%** | |

> 通信合计:2.28 ms(4.6%)  — 计算合计:47.50 ms(95.4%)  — 通信/计算 = 0.05×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=14.064 ms, group_b=1.050 ms → 计入 max = 14.064 ms;被遮蔽的 group_b(1.050 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h20` (EMPIRICAL), BS=1, TPOT=16.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.867 | 40.6% | `generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0754 ms** × 61 层 = **4.599 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0207 ms** × 61 层 = **1.261 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0165 ms** × 61 层 = **1.008 ms** |
| Logits + Other | 0.719 | 4.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.7162 ms** × 1 层 = **0.716 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.768 | 4.5% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0063 ms** × 61 层 = **0.384 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0063 ms** × 61 层 = **0.384 ms** |
| * Elementwise / Norm | 0.368 | 2.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0046): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0046): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.994 | 5.9% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0067 ms** × 61 层 = **0.408 ms** |
| * MoE Communication | 0.646 | 3.8% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 6.555 | 38.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1075 ms** × 61 层 = **6.555 ms** |
| **总计** | **16.918** | **100%** | |

> 通信合计:0.65 ms(3.8%)  — 计算合计:16.27 ms(96.2%)  — 通信/计算 = 0.04×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.609 ms, group_b=1.613 ms → 计入 max = 7.609 ms;被遮蔽的 group_b(1.613 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h100_sxm` (EMPIRICAL), BS=1, TPOT=15.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.791 | 24.3% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0242 ms** × 61 层 = **1.475 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0191 ms** × 61 层 = **1.165 ms**<br>`generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0189 ms** × 61 层 = **1.152 ms** |
| Logits + Other | 0.880 | 5.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.8765 ms** × 1 层 = **0.877 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0014): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.803 | 5.1% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0066 ms** × 61 层 = **0.401 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0066 ms** × 61 层 = **0.401 ms** |
| * Elementwise / Norm | 0.369 | 2.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0057): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0057): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 1.080 | 6.9% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.650 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0071 ms** × 61 层 = **0.431 ms** |
| * MoE Communication | 0.646 | 4.1% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 8.023 | 51.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1315 ms** × 61 层 = **8.023 ms** |
| **总计** | **15.592** | **100%** | |

> 通信合计:0.65 ms(4.1%)  — 计算合计:14.95 ms(95.9%)  — 通信/计算 = 0.04×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=9.100 ms, group_b=1.796 ms → 计入 max = 9.100 ms;被遮蔽的 group_b(1.796 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `mi355x` (EMPIRICAL), BS=90, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 33.012 | 66.2% | `generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=90 s=64176 n=?/n_kv=? h=?  → 单次 **0.5230 ms** × 61 层 = **31.905 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 90×7168×7168 (nvfp4)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 90×24576×1536 (nvfp4)  → 单次 **0.0085 ms** × 61 层 = **0.520 ms** |
| Logits + Other | 0.375 | 0.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 90×163840×7168 (float16)  → 单次 **0.3718 ms** × 1 层 = **0.372 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.05): mem-op 1,290,240B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.760 | 1.5% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=90, num_heads=64, quant_mode=fp8  → 单次 **0.0062 ms** × 61 层 = **0.380 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=90, num_heads=64, quant_mode=fp8  → 单次 **0.0062 ms** × 61 层 = **0.380 ms** |
| * Elementwise / Norm | 0.464 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.17): mem-op 5,160,960B  → 单次 **0.0038 ms** × 61 层 = **0.232 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.17): mem-op 5,160,960B  → 单次 **0.0038 ms** × 61 层 = **0.232 ms** |
| * GEMM | 0.761 | 1.5% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 90×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.391 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 90×384×7168 (float16)  → 单次 **0.0061 ms** × 61 层 = **0.370 ms** |
| * MoE Communication | 3.097 | 6.2% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 10,321,920B on bw=5.375e+11B/s  → 单次 **0.0260 ms** × 61 层 = **1.586 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 10,321,920B on bw=5.375e+11B/s  → 单次 **0.0248 ms** × 61 层 = **1.511 ms** |
| * MoE Compute | 11.413 | 22.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=720·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1871 ms** × 61 层 = **11.413 ms** |
| **总计** | **49.882** | **100%** | |

> 通信合计:3.10 ms(6.2%)  — 计算合计:46.79 ms(93.8%)  — 通信/计算 = 0.07×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=14.880 ms, group_b=1.050 ms → 计入 max = 14.880 ms;被遮蔽的 group_b(1.050 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `ppu_m890l` (EMPIRICAL), BS=21, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 39.060 | 78.2% | `generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=21 s=64176 n=?/n_kv=? h=?  → 单次 **0.6117 ms** × 61 层 = **37.315 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×7168×7168 (nvfp4)  → 单次 **0.0157 ms** × 61 层 = **0.957 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×24576×1536 (nvfp4)  → 单次 **0.0129 ms** × 61 层 = **0.788 ms** |
| Logits + Other | 0.869 | 1.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×163840×7168 (float16)  → 单次 **0.8662 ms** × 1 层 = **0.866 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.028): mem-op 301,056B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.837 | 1.7% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=21, num_heads=64, quant_mode=fp8  → 单次 **0.0069 ms** × 61 层 = **0.418 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=21, num_heads=64, quant_mode=fp8  → 单次 **0.0069 ms** × 61 层 = **0.418 ms** |
| * Elementwise / Norm | 0.420 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.1): mem-op 1,204,224B  → 单次 **0.0034 ms** × 61 层 = **0.210 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.1): mem-op 1,204,224B  → 单次 **0.0034 ms** × 61 层 = **0.210 ms** |
| * GEMM | 0.934 | 1.9% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×2112×7168 (nvfp4)  → 单次 **0.0082 ms** × 61 层 = **0.498 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×384×7168 (float16)  → 单次 **0.0071 ms** × 61 层 = **0.436 ms** |
| * MoE Communication | 4.467 | 8.9% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 19,267,584B on bw=800,000,000,000B/s  → 单次 **0.0366 ms** × 61 层 = **2.233 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 19,267,584B on bw=800,000,000,000B/s  → 单次 **0.0366 ms** × 61 层 = **2.233 ms** |
| * MoE Compute | 3.377 | 6.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1344·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0554 ms** × 61 层 = **3.377 ms** |
| **总计** | **49.963** | **100%** | |

> 通信合计:4.47 ms(8.9%)  — 计算合计:45.50 ms(91.1%)  — 通信/计算 = 0.10×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.279 ms, group_b=1.360 ms → 计入 max = 8.279 ms;被遮蔽的 group_b(1.360 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h200_sxm` (EMPIRICAL), BS=1, TPOT=11.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.020 | 25.3% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0184 ms** × 61 层 = **1.121 ms**<br>`generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0163 ms** × 61 层 = **0.993 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0148 ms** × 61 层 = **0.905 ms** |
| Logits + Other | 0.615 | 5.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.6118 ms** × 1 层 = **0.612 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00099): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.745 | 6.2% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0061 ms** × 61 层 = **0.372 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0061 ms** × 61 层 = **0.372 ms** |
| * Elementwise / Norm | 0.368 | 3.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.004): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.004): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.938 | 7.9% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0089 ms** × 61 层 = **0.546 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0064 ms** × 61 层 = **0.393 ms** |
| * MoE Communication | 0.646 | 5.4% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 5.599 | 46.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.0918 ms** × 61 层 = **5.599 ms** |
| **总计** | **11.931** | **100%** | |

> 通信合计:0.65 ms(5.4%)  — 计算合计:11.28 ms(94.6%)  — 通信/计算 = 0.06×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.638 ms, group_b=1.493 ms → 计入 max = 6.638 ms;被遮蔽的 group_b(1.493 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `gb300` (EMPIRICAL), BS=86, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.593 | 63.5% | `generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=86 s=64176 n=?/n_kv=? h=?  → 单次 **0.4998 ms** × 61 层 = **30.487 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 86×7168×7168 (nvfp4)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 86×24576×1536 (nvfp4)  → 单次 **0.0085 ms** × 61 层 = **0.519 ms** |
| Logits + Other | 0.375 | 0.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 86×163840×7168 (float16)  → 单次 **0.3716 ms** × 1 层 = **0.372 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.048): mem-op 1,232,896B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.757 | 1.5% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=86, num_heads=64, quant_mode=fp8  → 单次 **0.0062 ms** × 61 层 = **0.379 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=86, num_heads=64, quant_mode=fp8  → 单次 **0.0062 ms** × 61 层 = **0.379 ms** |
| * Elementwise / Norm | 0.460 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.16): mem-op 4,931,584B  → 单次 **0.0038 ms** × 61 层 = **0.230 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.16): mem-op 4,931,584B  → 单次 **0.0038 ms** × 61 层 = **0.230 ms** |
| * GEMM | 0.760 | 1.5% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 86×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.390 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 86×384×7168 (float16)  → 单次 **0.0061 ms** × 61 层 = **0.370 ms** |
| * MoE Communication | 14.039 | 28.2% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 78,905,344B on bw=900,000,000,000B/s  → 单次 **0.1151 ms** × 61 层 = **7.019 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 78,905,344B on bw=900,000,000,000B/s  → 单次 **0.1151 ms** × 61 层 = **7.019 ms** |
| * MoE Compute | 1.797 | 3.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=5504·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0295 ms** × 61 层 = **1.797 ms** |
| **总计** | **49.781** | **100%** | |

> 通信合计:14.04 ms(28.2%)  — 计算合计:35.74 ms(71.8%)  — 通信/计算 = 0.39×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=16.206 ms, group_b=1.049 ms → 计入 max = 16.206 ms;被遮蔽的 group_b(1.049 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `mi308x` (EMPIRICAL), BS=5, TPOT=47.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 18.657 | 39.4% | `generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=5 s=64176 n=?/n_kv=? h=?  → 单次 **0.2748 ms** × 61 层 = **16.762 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×7168×7168 (fp8)  → 单次 **0.0171 ms** × 61 层 = **1.045 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×24576×1536 (fp8)  → 单次 **0.0139 ms** × 61 层 = **0.850 ms** |
| Logits + Other | 0.557 | 1.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×163840×7168 (float16)  → 单次 **0.5544 ms** × 1 层 = **0.554 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0045): mem-op 71,680B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.737 | 1.6% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=5, num_heads=64, quant_mode=fp8  → 单次 **0.0060 ms** × 61 层 = **0.368 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=5, num_heads=64, quant_mode=fp8  → 单次 **0.0060 ms** × 61 层 = **0.368 ms** |
| * Elementwise / Norm | 0.374 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.018): mem-op 286,720B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.018): mem-op 286,720B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms** |
| * GEMM | 0.909 | 1.9% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×2112×7168 (fp8)  → 单次 **0.0086 ms** × 61 层 = **0.523 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×384×7168 (float16)  → 单次 **0.0063 ms** × 61 层 = **0.385 ms** |
| * MoE Communication | 0.776 | 1.6% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 573,440B on bw=4.480e+11B/s  → 单次 **0.0064 ms** × 61 层 = **0.390 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 573,440B on bw=4.480e+11B/s  → 单次 **0.0063 ms** × 61 层 = **0.385 ms** |
| * MoE Compute | 25.356 | 53.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=40·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.4157 ms** × 61 层 = **25.356 ms** |
| **总计** | **47.366** | **100%** | |

> 通信合计:0.78 ms(1.6%)  — 计算合计:46.59 ms(98.4%)  — 通信/计算 = 0.02×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=26.517 ms, group_b=1.429 ms → 计入 max = 26.517 ms;被遮蔽的 group_b(1.429 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `ascend_950pr` (EMPIRICAL), BS=1, TPOT=19.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.078 | 25.8% | `generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0341 ms** × 61 层 = **2.078 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (nvfp4)  → 单次 **0.0276 ms** × 61 层 = **1.683 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (nvfp4)  → 单次 **0.0216 ms** × 61 层 = **1.318 ms** |
| Logits + Other | 1.838 | 9.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **1.8353 ms** × 1 层 = **1.835 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.003): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 1.014 | 5.2% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0083 ms** × 61 层 = **0.507 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0083 ms** × 61 层 = **0.507 ms** |
| * Elementwise / Norm | 0.371 | 1.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.012): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.186 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.012): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.186 ms** |
| * GEMM | 1.279 | 6.5% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0117 ms** × 61 层 = **0.711 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0093 ms** × 61 层 = **0.568 ms** |
| * MoE Communication | 0.652 | 3.3% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0054 ms** × 61 层 = **0.327 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0053 ms** × 61 层 = **0.326 ms** |
| * MoE Compute | 9.449 | 48.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4·topk=8, H=7168, I=2048, E=384/EP=4  → 单次 **0.1549 ms** × 61 层 = **9.449 ms** |
| **总计** | **19.682** | **100%** | |

> 通信合计:0.65 ms(3.3%)  — 计算合计:19.03 ms(96.7%)  — 通信/计算 = 0.03×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.669 ms, group_b=1.975 ms → 计入 max = 10.669 ms;被遮蔽的 group_b(1.975 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `l20` (EMPIRICAL), BS=1, TPOT=51.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11.152 | 21.7% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0744 ms** × 61 层 = **4.536 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0547 ms** × 61 层 = **3.334 ms**<br>`generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0538 ms** × 61 层 = **3.283 ms** |
| Logits + Other | 3.402 | 6.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **3.3987 ms** × 1 层 = **3.399 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0055): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 1.358 | 2.6% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0111 ms** × 61 层 = **0.679 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0111 ms** × 61 层 = **0.679 ms** |
| * Elementwise / Norm | 0.376 | 0.7% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.022): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.188 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.022): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.188 ms** |
| * GEMM | 2.434 | 4.7% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0269 ms** × 61 层 = **1.642 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0130 ms** × 61 层 = **0.792 ms** |
| * MoE Communication | 1.562 | 3.0% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0139 ms** × 61 层 = **0.849 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0117 ms** × 61 层 = **0.713 ms** |
| * MoE Compute | 31.108 | 60.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.5100 ms** × 61 层 = **31.108 ms** |
| **总计** | **51.391** | **100%** | |

> 通信合计:1.56 ms(3.0%)  — 计算合计:49.83 ms(97.0%)  — 通信/计算 = 0.03×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=33.462 ms, group_b=4.683 ms → 计入 max = 33.462 ms;被遮蔽的 group_b(4.683 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `ppu_m890p` (EMPIRICAL), BS=22, TPOT=48.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 37.823 | 77.3% | `generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=22 s=64176 n=?/n_kv=? h=?  → 单次 **0.5914 ms** × 61 层 = **36.077 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 22×7168×7168 (nvfp4)  → 单次 **0.0157 ms** × 61 层 = **0.957 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 22×24576×1536 (nvfp4)  → 单次 **0.0129 ms** × 61 层 = **0.788 ms** |
| Logits + Other | 0.869 | 1.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 22×163840×7168 (float16)  → 单次 **0.8663 ms** × 1 层 = **0.866 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.03): mem-op 315,392B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.839 | 1.7% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=22, num_heads=64, quant_mode=fp8  → 单次 **0.0069 ms** × 61 层 = **0.419 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=22, num_heads=64, quant_mode=fp8  → 单次 **0.0069 ms** × 61 层 = **0.419 ms** |
| * Elementwise / Norm | 0.423 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.11): mem-op 1,261,568B  → 单次 **0.0035 ms** × 61 层 = **0.211 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.11): mem-op 1,261,568B  → 单次 **0.0035 ms** × 61 层 = **0.211 ms** |
| * GEMM | 0.934 | 1.9% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 22×2112×7168 (nvfp4)  → 单次 **0.0082 ms** × 61 层 = **0.499 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 22×384×7168 (float16)  → 单次 **0.0071 ms** × 61 层 = **0.436 ms** |
| * MoE Communication | 4.650 | 9.5% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 20,185,088B on bw=800,000,000,000B/s  → 单次 **0.0381 ms** × 61 层 = **2.325 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 20,185,088B on bw=800,000,000,000B/s  → 单次 **0.0381 ms** × 61 层 = **2.325 ms** |
| * MoE Compute | 3.379 | 6.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1408·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0554 ms** × 61 层 = **3.379 ms** |
| **总计** | **48.917** | **100%** | |

> 通信合计:4.65 ms(9.5%)  — 计算合计:44.27 ms(90.5%)  — 通信/计算 = 0.11×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.465 ms, group_b=1.360 ms → 计入 max = 8.465 ms;被遮蔽的 group_b(1.360 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx_pro_6000` (EMPIRICAL), BS=3, TPOT=43.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.334 | 19.2% | `generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=3 s=64176 n=?/n_kv=? h=?  → 单次 **0.0873 ms** × 61 层 = **5.327 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×7168×7168 (nvfp4)  → 单次 **0.0276 ms** × 61 层 = **1.686 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×24576×1536 (nvfp4)  → 单次 **0.0217 ms** × 61 层 = **1.321 ms** |
| Logits + Other | 1.842 | 4.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×163840×7168 (float16)  → 单次 **1.8393 ms** × 1 层 = **1.839 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0089): mem-op 43,008B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 1.022 | 2.4% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=3, num_heads=64, quant_mode=fp8  → 单次 **0.0084 ms** × 61 层 = **0.511 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=3, num_heads=64, quant_mode=fp8  → 单次 **0.0084 ms** × 61 层 = **0.511 ms** |
| * Elementwise / Norm | 0.382 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.034): mem-op 172,032B  → 单次 **0.0031 ms** × 61 层 = **0.191 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.034): mem-op 172,032B  → 单次 **0.0031 ms** × 61 层 = **0.191 ms** |
| * GEMM | 1.282 | 3.0% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×2112×7168 (nvfp4)  → 单次 **0.0117 ms** × 61 层 = **0.712 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×384×7168 (float16)  → 单次 **0.0093 ms** × 61 层 = **0.570 ms** |
| * MoE Communication | 2.098 | 4.8% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 344,064B on bw=48,000,000,000B/s  → 单次 **0.0189 ms** × 61 层 = **1.155 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 344,064B on bw=48,000,000,000B/s  → 单次 **0.0155 ms** × 61 层 = **0.943 ms** |
| * MoE Compute | 28.400 | 65.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=24·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.4656 ms** × 61 层 = **28.400 ms** |
| **总计** | **43.362** | **100%** | |

> 通信合计:2.10 ms(4.8%)  — 计算合计:41.26 ms(95.2%)  — 通信/计算 = 0.05×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=31.068 ms, group_b=1.979 ms → 计入 max = 31.068 ms;被遮蔽的 group_b(1.979 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx4090` (EMPIRICAL), BS=1, TPOT=45.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 10.169 | 22.6% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0637 ms** × 61 层 = **3.888 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0518 ms** × 61 层 = **3.162 ms**<br>`generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0511 ms** × 61 层 = **3.119 ms** |
| Logits + Other | 2.916 | 6.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **2.9131 ms** × 1 层 = **2.913 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 1.251 | 2.8% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0103 ms** × 61 层 = **0.625 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0103 ms** × 61 层 = **0.625 ms** |
| * Elementwise / Norm | 0.375 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.019): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.019): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms** |
| * GEMM | 2.173 | 4.8% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0238 ms** × 61 层 = **1.451 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0118 ms** × 61 层 = **0.723 ms** |
| * MoE Communication | 1.460 | 3.2% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0130 ms** × 61 层 = **0.791 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0110 ms** × 61 层 = **0.669 ms** |
| * MoE Compute | 26.664 | 59.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.4371 ms** × 61 层 = **26.664 ms** |
| **总计** | **45.008** | **100%** | |

> 通信合计:1.46 ms(3.2%)  — 计算合计:43.55 ms(96.8%)  — 通信/计算 = 0.03×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=28.846 ms, group_b=4.127 ms → 计入 max = 28.846 ms;被遮蔽的 group_b(4.127 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `ppu_m530` (EMPIRICAL), BS=12, TPOT=48.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.477 | 72.6% | `generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=12 s=64176 n=?/n_kv=? h=?  → 单次 **0.5453 ms** × 61 层 = **33.265 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 12×7168×7168 (nvfp4)  → 单次 **0.0201 ms** × 61 层 = **1.226 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 12×24576×1536 (nvfp4)  → 单次 **0.0162 ms** × 61 层 = **0.985 ms** |
| Logits + Other | 1.229 | 2.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 12×163840×7168 (float16)  → 单次 **1.2255 ms** × 1 层 = **1.225 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.023): mem-op 172,032B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.908 | 1.9% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=12, num_heads=64, quant_mode=fp8  → 单次 **0.0074 ms** × 61 层 = **0.454 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=12, num_heads=64, quant_mode=fp8  → 单次 **0.0074 ms** × 61 层 = **0.454 ms** |
| * Elementwise / Norm | 0.410 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.085): mem-op 688,128B  → 单次 **0.0034 ms** × 61 层 = **0.205 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.085): mem-op 688,128B  → 单次 **0.0034 ms** × 61 层 = **0.205 ms** |
| * GEMM | 1.063 | 2.2% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 12×2112×7168 (nvfp4)  → 单次 **0.0095 ms** × 61 层 = **0.578 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 12×384×7168 (float16)  → 单次 **0.0080 ms** × 61 层 = **0.486 ms** |
| * MoE Communication | 5.017 | 10.3% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 11,010,048B on bw=400,000,000,000B/s  → 单次 **0.0411 ms** × 61 层 = **2.509 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 11,010,048B on bw=400,000,000,000B/s  → 单次 **0.0411 ms** × 61 层 = **2.509 ms** |
| * MoE Compute | 4.757 | 9.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=768·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **0.0780 ms** × 61 层 = **4.757 ms** |
| **总计** | **48.861** | **100%** | |

> 通信合计:5.02 ms(10.3%)  — 计算合计:43.84 ms(89.7%)  — 通信/计算 = 0.11×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.261 ms, group_b=1.589 ms → 计入 max = 10.261 ms;被遮蔽的 group_b(1.589 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx5090` (EMPIRICAL), BS=1, TPOT=18.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.664 | 25.4% | `generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0316 ms** × 61 层 = **1.929 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (nvfp4)  → 单次 **0.0251 ms** × 61 层 = **1.530 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (nvfp4)  → 单次 **0.0198 ms** × 61 层 = **1.205 ms** |
| Logits + Other | 1.634 | 8.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **1.6314 ms** × 1 层 = **1.631 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0026): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.969 | 5.3% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0079 ms** × 61 层 = **0.484 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0079 ms** × 61 层 = **0.484 ms** |
| * Elementwise / Norm | 0.371 | 2.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.01): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.01): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| * GEMM | 1.205 | 6.6% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0109 ms** × 61 层 = **0.666 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0088 ms** × 61 层 = **0.539 ms** |
| * MoE Communication | 1.106 | 6.0% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0096 ms** × 61 层 = **0.588 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0085 ms** × 61 层 = **0.518 ms** |
| * MoE Compute | 8.399 | 45.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1377 ms** × 61 层 = **8.399 ms** |
| **总计** | **18.348** | **100%** | |

> 通信合计:1.11 ms(6.0%)  — 计算合计:17.24 ms(94.0%)  — 通信/计算 = 0.06×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.044 ms, group_b=1.843 ms → 计入 max = 10.044 ms;被遮蔽的 group_b(1.843 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx4090_48gb` (EMPIRICAL), BS=1, TPOT=45.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 10.169 | 22.6% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0637 ms** × 61 层 = **3.888 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0518 ms** × 61 层 = **3.162 ms**<br>`generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0511 ms** × 61 层 = **3.119 ms** |
| Logits + Other | 2.916 | 6.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **2.9131 ms** × 1 层 = **2.913 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 1.251 | 2.8% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0103 ms** × 61 层 = **0.625 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0103 ms** × 61 层 = **0.625 ms** |
| * Elementwise / Norm | 0.375 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.019): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.019): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms** |
| * GEMM | 2.173 | 4.8% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0238 ms** × 61 层 = **1.451 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0118 ms** × 61 层 = **0.723 ms** |
| * MoE Communication | 1.460 | 3.2% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0130 ms** × 61 层 = **0.791 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0110 ms** × 61 层 = **0.669 ms** |
| * MoE Compute | 26.664 | 59.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.4371 ms** × 61 层 = **26.664 ms** |
| **总计** | **45.008** | **100%** | |

> 通信合计:1.46 ms(3.2%)  — 计算合计:43.55 ms(96.8%)  — 通信/计算 = 0.03×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=28.846 ms, group_b=4.127 ms → 计入 max = 28.846 ms;被遮蔽的 group_b(4.127 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h800_sxm` (EMPIRICAL), BS=1, TPOT=15.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.791 | 24.2% | `generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (fp8)  → 单次 **0.0242 ms** × 61 层 = **1.475 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (fp8)  → 单次 **0.0191 ms** × 61 层 = **1.165 ms**<br>`generation_attention` (query_generation_mla, memory, empirical ÷0.8): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0189 ms** × 61 层 = **1.152 ms** |
| Logits + Other | 0.880 | 5.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.8765 ms** × 1 层 = **0.877 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0014): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 0.803 | 5.1% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0066 ms** × 61 层 = **0.401 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0066 ms** × 61 层 = **0.401 ms** |
| * Elementwise / Norm | 0.369 | 2.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0057): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0057): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 1.080 | 6.9% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.650 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0071 ms** × 61 层 = **0.431 ms** |
| * MoE Communication | 0.692 | 4.4% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0057 ms** × 61 层 = **0.346 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0057 ms** × 61 层 = **0.346 ms** |
| * MoE Compute | 8.023 | 51.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1315 ms** × 61 层 = **8.023 ms** |
| **总计** | **15.637** | **100%** | |

> 通信合计:0.69 ms(4.4%)  — 计算合计:14.95 ms(95.6%)  — 通信/计算 = 0.05×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=9.145 ms, group_b=1.796 ms → 计入 max = 9.145 ms;被遮蔽的 group_b(1.796 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx_pro_5000` (EMPIRICAL), BS=1, TPOT=23.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.240 | 26.4% | `generation_attention` (query_generation_mla, compute, empirical ÷0.8): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0456 ms** × 61 层 = **2.785 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×7168 (nvfp4)  → 单次 **0.0319 ms** × 61 层 = **1.945 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×24576×1536 (nvfp4)  → 单次 **0.0248 ms** × 61 层 = **1.510 ms** |
| Logits + Other | 2.188 | 9.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **2.1849 ms** × 1 层 = **2.185 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0035): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Attention | 1.091 | 4.6% | `generation_bmm_pre` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0089 ms** × 61 层 = **0.545 ms**<br>`generation_bmm_post` (query_mla_bmm, memory, empirical ÷0.8): num_tokens=1, num_heads=64, quant_mode=fp8  → 单次 **0.0089 ms** × 61 层 = **0.545 ms** |
| * Elementwise / Norm | 0.373 | 1.6% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.014): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.186 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.014): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.186 ms** |
| * GEMM | 1.407 | 5.9% | `generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0129 ms** × 61 层 = **0.788 ms**<br>`generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0101 ms** × 61 层 = **0.618 ms** |
| * MoE Communication | 1.106 | 4.7% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0096 ms** × 61 层 = **0.588 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0085 ms** × 61 层 = **0.518 ms** |
| * MoE Compute | 11.249 | 47.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.1844 ms** × 61 层 = **11.249 ms** |
| **总计** | **23.652** | **100%** | |

> 通信合计:1.11 ms(4.7%)  — 计算合计:22.55 ms(95.3%)  — 通信/计算 = 0.05×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=12.973 ms, group_b=2.200 ms → 计入 max = 12.973 ms;被遮蔽的 group_b(2.200 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## 通信 vs 计算汇总


**`ascend_950pr` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.03 | 0.3% | 11.90 | 99.7% | 0.00× |
| 32000 | 0.03 | 0.3% | 12.52 | 99.7% | 0.00× |
| 64000 | 0.03 | 0.3% | 13.22 | 99.7% | 0.00× |

**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 14.61 | 29.2% | 35.39 | 70.8% | 0.41× |
| 32000 | 2.63 | 6.5% | 38.02 | 93.5% | 0.07× |
| 64000 | 1.32 | 3.4% | 37.67 | 96.6% | 0.04× |

**`mi308x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2.81 | 5.6% | 47.13 | 94.4% | 0.06× |
| 32000 | 0.46 | 0.9% | 49.05 | 99.1% | 0.01× |
| 64000 | 0.22 | 0.5% | 47.63 | 99.5% | 0.00× |

**`h800_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.06 | 0.7% | 9.32 | 99.3% | 0.01× |
| 32000 | 0.06 | 0.6% | 9.62 | 99.4% | 0.01× |
| 64000 | 0.06 | 0.6% | 9.95 | 99.4% | 0.01× |

**`mi355x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 19.61 | 39.3% | 30.35 | 60.7% | 0.65× |
| 32000 | 4.40 | 10.4% | 38.02 | 89.6% | 0.12× |
| 64000 | 2.21 | 5.5% | 37.67 | 94.5% | 0.06× |

**`rtx_pro_6000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1.28 | 2.9% | 42.66 | 97.1% | 0.03× |
| 32000 | 1.28 | 2.7% | 45.74 | 97.3% | 0.03× |
| 64000 | 1.02 | 2.5% | 40.26 | 97.5% | 0.03× |

**`h20_96gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.03 | 0.3% | 7.81 | 99.7% | 0.00× |
| 32000 | 0.03 | 0.3% | 9.42 | 99.7% | 0.00× |
| 64000 | 0.03 | 0.2% | 11.26 | 99.8% | 0.00× |

**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.03 | 0.3% | 7.81 | 99.7% | 0.00× |
| 32000 | 0.03 | 0.3% | 9.42 | 99.7% | 0.00× |
| 64000 | 0.03 | 0.2% | 11.26 | 99.8% | 0.00× |

**`rtx_pro_5000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.26 | 1.8% | 14.18 | 98.2% | 0.02× |
| 32000 | 0.26 | 1.7% | 15.04 | 98.3% | 0.02× |
| 64000 | 0.26 | 1.6% | 16.03 | 98.4% | 0.02× |

**`l20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.49 | 1.3% | 36.15 | 98.7% | 0.01× |
| 32000 | 0.49 | 1.3% | 37.29 | 98.7% | 0.01× |
| 64000 | 0.49 | 1.3% | 38.59 | 98.7% | 0.01× |

**`rtx5090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.26 | 2.4% | 10.58 | 97.6% | 0.02× |
| 32000 | 0.26 | 2.2% | 11.14 | 97.8% | 0.02× |
| 64000 | 0.26 | 2.1% | 11.79 | 97.9% | 0.02× |

**`rtx4090_48gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.44 | 1.4% | 30.99 | 98.6% | 0.01× |
| 32000 | 0.44 | 1.3% | 31.96 | 98.7% | 0.01× |
| 64000 | 0.44 | 1.3% | 33.08 | 98.7% | 0.01× |

**`ppu_m530` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 27.82 | 55.7% | 22.16 | 44.3% | 1.26× |
| 32000 | 8.54 | 17.1% | 41.29 | 82.9% | 0.21× |
| 64000 | 4.68 | 9.5% | 44.45 | 90.5% | 0.11× |

**`ppu_m890p` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 25.89 | 51.8% | 24.07 | 48.2% | 1.08× |
| 32000 | 7.71 | 15.6% | 41.78 | 84.4% | 0.18× |
| 64000 | 4.27 | 8.6% | 45.52 | 91.4% | 0.09× |

**`rtx4090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.44 | 1.4% | 30.99 | 98.6% | 0.01× |
| 32000 | 0.44 | 1.3% | 31.96 | 98.7% | 0.01× |
| 64000 | 0.44 | 1.3% | 33.08 | 98.7% | 0.01× |

**`h100_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.03 | 0.3% | 9.32 | 99.7% | 0.00× |
| 32000 | 0.03 | 0.3% | 9.62 | 99.7% | 0.00× |
| 64000 | 0.03 | 0.3% | 9.95 | 99.7% | 0.00× |

**`ppu_m890l` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 24.93 | 49.9% | 25.05 | 50.1% | 1.00× |
| 32000 | 7.16 | 14.6% | 41.98 | 85.4% | 0.17× |
| 64000 | 3.86 | 8.0% | 44.63 | 92.0% | 0.09× |

**`h200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.03 | 0.4% | 6.51 | 99.6% | 0.00× |
| 32000 | 0.03 | 0.4% | 6.75 | 99.6% | 0.00× |
| 64000 | 0.03 | 0.4% | 7.02 | 99.6% | 0.00× |

**`b200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 9.43 | 26.3% | 26.40 | 73.7% | 0.36× |
| 32000 | 1.24 | 5.1% | 23.17 | 94.9% | 0.05× |
| 64000 | 0.61 | 2.6% | 22.79 | 97.4% | 0.03× |

**`gb300` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 40.40 | 81.0% | 9.46 | 19.0% | 4.27× |
| 32000 | 21.91 | 43.9% | 28.05 | 56.1% | 0.78× |
| 64000 | 14.32 | 28.8% | 35.46 | 71.2% | 0.40× |

**`gb200` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 40.40 | 80.9% | 9.51 | 19.1% | 4.25× |
| 32000 | 18.49 | 43.5% | 23.97 | 56.5% | 0.77× |
| 64000 | 9.30 | 28.2% | 23.73 | 71.8% | 0.39× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 12.57 | 26.3% | 35.19 | 73.7% | 0.36× |
| 32000 | 2.26 | 6.8% | 31.16 | 93.2% | 0.07× |
| 64000 | 1.43 | 4.4% | 30.69 | 95.6% | 0.05× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.65 | 5.0% | 12.27 | 95.0% | 0.05× |
| 32000 | 0.65 | 4.3% | 14.28 | 95.7% | 0.05× |
| 64000 | 0.65 | 3.8% | 16.27 | 96.2% | 0.04× |

**`gb300` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 38.36 | 76.7% | 11.63 | 23.3% | 3.30× |
| 32000 | 21.22 | 42.6% | 28.64 | 57.4% | 0.74× |
| 64000 | 14.04 | 28.2% | 35.74 | 71.8% | 0.39× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 38.36 | 76.7% | 11.63 | 23.3% | 3.30× |
| 32000 | 21.22 | 42.6% | 28.64 | 57.4% | 0.74× |
| 64000 | 12.41 | 27.8% | 32.17 | 72.2% | 0.39× |

**`h20_96gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.65 | 5.0% | 12.27 | 95.0% | 0.05× |
| 32000 | 0.65 | 4.3% | 14.28 | 95.7% | 0.05× |
| 64000 | 0.65 | 3.8% | 16.27 | 96.2% | 0.04× |

**`h200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.65 | 5.7% | 10.64 | 94.3% | 0.06× |
| 32000 | 0.65 | 5.6% | 10.94 | 94.4% | 0.06× |
| 64000 | 0.65 | 5.4% | 11.28 | 94.6% | 0.06× |

**`h100_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.65 | 4.4% | 14.16 | 95.6% | 0.05× |
| 32000 | 0.65 | 4.3% | 14.53 | 95.7% | 0.04× |
| 64000 | 0.65 | 4.1% | 14.95 | 95.9% | 0.04× |

**`ascend_950pr` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.65 | 3.6% | 17.38 | 96.4% | 0.04× |
| 32000 | 0.65 | 3.5% | 18.15 | 96.5% | 0.04× |
| 64000 | 0.65 | 3.3% | 19.03 | 96.7% | 0.03× |

**`h800_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.69 | 4.7% | 14.16 | 95.3% | 0.05× |
| 32000 | 0.69 | 4.5% | 14.53 | 95.5% | 0.05× |
| 64000 | 0.69 | 4.4% | 14.95 | 95.6% | 0.05× |

**`l20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1.56 | 3.2% | 47.08 | 96.8% | 0.03× |
| 32000 | 1.56 | 3.1% | 48.51 | 96.9% | 0.03× |
| 64000 | 1.56 | 3.0% | 49.83 | 97.0% | 0.03× |

**`rtx4090_48gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1.46 | 3.4% | 40.93 | 96.6% | 0.04× |
| 32000 | 1.46 | 3.3% | 42.15 | 96.7% | 0.03× |
| 64000 | 1.46 | 3.2% | 43.55 | 96.8% | 0.03× |

**`rtx5090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1.11 | 6.6% | 15.73 | 93.4% | 0.07× |
| 32000 | 1.11 | 6.3% | 16.43 | 93.7% | 0.07× |
| 64000 | 1.11 | 6.0% | 17.24 | 94.0% | 0.06× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 13.53 | 27.1% | 36.43 | 72.9% | 0.37× |
| 32000 | 3.75 | 7.5% | 46.08 | 92.5% | 0.08× |
| 64000 | 2.28 | 4.6% | 47.50 | 95.4% | 0.05× |

**`rtx_pro_6000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2.59 | 5.3% | 46.22 | 94.7% | 0.06× |
| 32000 | 2.10 | 5.1% | 38.93 | 94.9% | 0.05× |
| 64000 | 2.10 | 4.8% | 41.26 | 95.2% | 0.05× |

**`ppu_m530` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 26.08 | 52.3% | 23.77 | 47.7% | 1.10× |
| 32000 | 8.08 | 16.4% | 41.22 | 83.6% | 0.20× |
| 64000 | 5.02 | 10.3% | 43.84 | 89.7% | 0.11× |

**`mi308x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2.40 | 4.8% | 47.57 | 95.2% | 0.05× |
| 32000 | 0.88 | 1.8% | 48.34 | 98.2% | 0.02× |
| 64000 | 0.78 | 1.6% | 46.59 | 98.4% | 0.02× |

**`mi355x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 17.19 | 34.4% | 32.79 | 65.6% | 0.52× |
| 32000 | 5.17 | 10.4% | 44.63 | 89.6% | 0.12× |
| 64000 | 3.10 | 6.2% | 46.79 | 93.8% | 0.07× |

**`ppu_m890l` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 24.42 | 49.1% | 25.31 | 50.9% | 0.97× |
| 32000 | 6.98 | 14.2% | 42.12 | 85.8% | 0.17× |
| 64000 | 4.47 | 8.9% | 45.50 | 91.1% | 0.10× |

**`rtx4090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1.46 | 3.4% | 40.93 | 96.6% | 0.04× |
| 32000 | 1.46 | 3.3% | 42.15 | 96.7% | 0.03× |
| 64000 | 1.46 | 3.2% | 43.55 | 96.8% | 0.03× |

**`ppu_m890p` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 25.34 | 50.9% | 24.45 | 49.1% | 1.04× |
| 32000 | 7.53 | 15.2% | 42.00 | 84.8% | 0.18× |
| 64000 | 4.65 | 9.5% | 44.27 | 90.5% | 0.11× |

**`rtx_pro_5000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1.11 | 5.2% | 20.23 | 94.8% | 0.05× |
| 32000 | 1.11 | 4.9% | 21.31 | 95.1% | 0.05× |
| 64000 | 1.11 | 4.7% | 22.55 | 95.3% | 0.05× |

# 系统对比总览

## 硬件规格对比

| 指标 | ascend_950pr | b300_sxm | mi308x | h800_sxm | mi355x | rtx_pro_6000 | h20_96gb | h20 | rtx_pro_5000 | l20 | rtx5090 | rtx4090_48gb | ppu_m530 | ppu_m890p | rtx4090 | h100_sxm | ppu_m890l | h200_sxm | b200_sxm | gb300 | gb200 | 对比(vs ascend_950pr) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 128 GiB | 288 GiB | 192 GiB | 80 GiB | 288 GiB | 96 GiB | 96 GiB | 141 GiB | 72 GiB | 48 GiB | 32 GiB | 48 GiB | 64 GiB | 144 GiB | 24 GiB | 80 GiB | 96 GiB | 141 GiB | 180 GiB | 278 GiB | 185 GiB | b300_sxm=2.25×, mi308x=1.50×, h800_sxm=0.62×, mi355x=2.25×, rtx_pro_6000=0.75×, h20_96gb=0.75×, h20=1.10×, rtx_pro_5000=0.56×, l20=0.38×, rtx5090=0.25×, rtx4090_48gb=0.38×, ppu_m530=0.50×, ppu_m890p=1.12×, rtx4090=0.19×, h100_sxm=0.62×, ppu_m890l=0.75×, h200_sxm=1.10×, b200_sxm=1.41×, gb300=2.17×, gb200=1.45× |
| HBM 带宽 | 1.6 TB/s | 8.0 TB/s | 5.3 TB/s | 3.4 TB/s | 8.0 TB/s | 1.6 TB/s | 4.1 TB/s | 4.1 TB/s | 1.3 TB/s | 0.9 TB/s | 1.8 TB/s | 1.0 TB/s | 2.4 TB/s | 3.4 TB/s | 1.0 TB/s | 3.4 TB/s | 3.4 TB/s | 4.8 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | b300_sxm=5.00×, mi308x=3.31×, h800_sxm=2.09×, mi355x=5.00×, rtx_pro_6000=1.00×, h20_96gb=2.56×, h20=2.56×, rtx_pro_5000=0.84×, l20=0.54×, rtx5090=1.12×, rtx4090_48gb=0.63×, ppu_m530=1.50×, ppu_m890p=2.12×, rtx4090=0.63×, h100_sxm=2.09×, ppu_m890l=2.12×, h200_sxm=3.00×, b200_sxm=5.00×, gb300=5.00×, gb200=5.00× |
| BF16/FP16 TFLOPS | 425 TFLOPS | 2250 TFLOPS | 203 TFLOPS | 989 TFLOPS | 2517 TFLOPS | 468 TFLOPS | 148 TFLOPS | 148 TFLOPS | 274 TFLOPS | 239 TFLOPS | 419 TFLOPS | 330 TFLOPS | 246 TFLOPS | 415 TFLOPS | 330 TFLOPS | 989 TFLOPS | 383 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | b300_sxm=5.29×, mi308x=0.48×, h800_sxm=2.33×, mi355x=5.92×, rtx_pro_6000=1.10×, h20_96gb=0.35×, h20=0.35×, rtx_pro_5000=0.64×, l20=0.56×, rtx5090=0.99×, rtx4090_48gb=0.78×, ppu_m530=0.58×, ppu_m890p=0.98×, rtx4090=0.78×, h100_sxm=2.33×, ppu_m890l=0.90×, h200_sxm=2.33×, b200_sxm=5.29×, gb300=5.88×, gb200=5.88× |
| FP8 TFLOPS | 800 TFLOPS | 4500 TFLOPS | 406 TFLOPS | 1979 TFLOPS | 5033 TFLOPS | 1000 TFLOPS | 296 TFLOPS | 296 TFLOPS | 549 TFLOPS | 478 TFLOPS | 838 TFLOPS | 661 TFLOPS | 491 TFLOPS | 830 TFLOPS | 661 TFLOPS | 1978 TFLOPS | 766 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | b300_sxm=5.62×, mi308x=0.51×, h800_sxm=2.47×, mi355x=6.29×, rtx_pro_6000=1.25×, h20_96gb=0.37×, h20=0.37×, rtx_pro_5000=0.69×, l20=0.60×, rtx5090=1.05×, rtx4090_48gb=0.83×, ppu_m530=0.61×, ppu_m890p=1.04×, rtx4090=0.83×, h100_sxm=2.47×, ppu_m890l=0.96×, h200_sxm=2.47×, b200_sxm=5.62×, gb300=6.25×, gb200=6.25× |
| FP4 TFLOPS | 1600 TFLOPS | 13125 TFLOPS | — | — | 10066 TFLOPS | 2000 TFLOPS | — | — | 1098 TFLOPS | — | 1678 TFLOPS | — | 982 TFLOPS | 1660 TFLOPS | — | — | 1532 TFLOPS | — | 9000 TFLOPS | 15000 TFLOPS | 10000 TFLOPS | b300_sxm=8.20×, mi308x=—, h800_sxm=—, mi355x=6.29×, rtx_pro_6000=1.25×, h20_96gb=—, h20=—, rtx_pro_5000=0.69×, l20=—, rtx5090=1.05×, rtx4090_48gb=—, ppu_m530=0.61×, ppu_m890p=1.04×, rtx4090=—, h100_sxm=—, ppu_m890l=0.96×, h200_sxm=—, b200_sxm=5.62×, gb300=9.38×, gb200=6.25× |
| TDP | 600 W | 1400 W | 650 W | 700 W | 750 W | 600 W | 500 W | 400 W | 250 W | 275 W | 575 W | 450 W | 450 W | 1000 W | 450 W | 700 W | 850 W | 700 W | 1000 W | 1400 W | 1200 W | b300_sxm=2.33×, mi308x=1.08×, h800_sxm=1.17×, mi355x=1.25×, rtx_pro_6000=1.00×, h20_96gb=0.83×, h20=0.67×, rtx_pro_5000=0.42×, l20=0.46×, rtx5090=0.96×, rtx4090_48gb=0.75×, ppu_m530=0.75×, ppu_m890p=1.67×, rtx4090=0.75×, h100_sxm=1.17×, ppu_m890l=1.42×, h200_sxm=1.17×, b200_sxm=1.67×, gb300=2.33×, gb200=2.00× |
| SM 架构版本 | 0 | 103 | 0 | 90 | 0 | 100 | 90 | 90 | 100 | 89 | 100 | 89 | 0 | 0 | 89 | 90 | 0 | 90 | 100 | 103 | 100 | — |
| 每节点 GPU 数 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 64 | 8 | 8 | 64 | 8 | 8 | 4 | 4 | — |
| 节点内单 GPU 带宽 | 150 GB/s | 900 GB/s | 448 GB/s | 200 GB/s | 538 GB/s | 48 GB/s | 450 GB/s | 450 GB/s | 48 GB/s | 25 GB/s | 48 GB/s | 28 GB/s | 400 GB/s | 800 GB/s | 28 GB/s | 450 GB/s | 800 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | b300_sxm=6.00×, mi308x=2.99×, h800_sxm=1.33×, mi355x=3.58×, rtx_pro_6000=0.32×, h20_96gb=3.00×, h20=3.00×, rtx_pro_5000=0.32×, l20=0.17×, rtx5090=0.32×, rtx4090_48gb=0.19×, ppu_m530=2.67×, ppu_m890p=5.33×, rtx4090=0.19×, h100_sxm=3.00×, ppu_m890l=5.33×, h200_sxm=3.00×, b200_sxm=6.00×, gb300=6.00×, gb200=6.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 900 GB/s | b300_sxm=2.00×, mi308x=1.00×, h800_sxm=1.00×, mi355x=1.00×, rtx_pro_6000=1.00×, h20_96gb=1.00×, h20=1.00×, rtx_pro_5000=1.00×, l20=1.00×, rtx5090=1.00×, rtx4090_48gb=1.00×, ppu_m530=8.00×, ppu_m890p=16.00×, rtx4090=1.00×, h100_sxm=1.00×, ppu_m890l=16.00×, h200_sxm=1.00×, b200_sxm=2.00×, gb300=18.00×, gb200=18.00× |
| 互联拓扑 | fullmesh | nvswitch | fullmesh | nvswitch | fullmesh | pcie | nvswitch | nvswitch | pcie | pcie | pcie | pcie | icn_switch | icn_switch | pcie | nvswitch | icn_switch | nvswitch | nvswitch | nvswitch | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | b300_sxm=2.00×, mi308x=1.00×, h800_sxm=1.00×, mi355x=1.00×, rtx_pro_6000=1.00×, h20_96gb=1.00×, h20=1.00×, rtx_pro_5000=1.00×, l20=0.50×, rtx5090=1.00×, rtx4090_48gb=0.50×, ppu_m530=2.00×, ppu_m890p=2.00×, rtx4090=0.50×, h100_sxm=1.00×, ppu_m890l=2.00×, h200_sxm=1.00×, b200_sxm=2.00×, gb300=1.00×, gb200=1.00× |

## 端到端对比

| 指标 | ascend_950pr | b300_sxm | mi308x | h800_sxm | mi355x | rtx_pro_6000 | h20_96gb | h20 | rtx_pro_5000 | l20 | rtx5090 | rtx4090_48gb | ppu_m530 | ppu_m890p | rtx4090 | h100_sxm | ppu_m890l | h200_sxm | b200_sxm | gb300 | gb200 | 对比(vs ascend_950pr) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1074** | **103** | **1** | **861** | **5** | **1** | **1** | **1** | **1** | **1** | **1** | **101** | **188** | **1** | **1** | **181** | **1** | **693** | **330** | **330** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 4 | 8592 | 824 | 8 | 6888 | 40 | 8 | 8 | 8 | 8 | 8 | 8 | 6464 | 12032 | 8 | 8 | 11584 | 8 | 5544 | 21120 | 21120 | — |
| 单 decode step 延时(= TPOT) | 11.938 ms | 49.995 ms | 49.945 ms | 9.385 ms | 49.956 ms | 43.933 ms | 7.841 ms | 7.841 ms | 14.432 ms | 36.641 ms | 10.835 ms | 31.424 ms | 49.983 ms | 49.965 ms | 31.424 ms | 9.351 ms | 49.981 ms | 6.536 ms | 35.821 ms | 49.858 ms | 49.912 ms | b300_sxm=4.19×, mi308x=4.18×, h800_sxm=0.79×, mi355x=4.18×, rtx_pro_6000=3.68×, h20_96gb=0.66×, h20=0.66×, rtx_pro_5000=1.21×, l20=3.07×, rtx5090=0.91×, rtx4090_48gb=2.63×, ppu_m530=4.19×, ppu_m890p=4.19×, rtx4090=2.63×, h100_sxm=0.78×, ppu_m890l=4.19×, h200_sxm=0.55×, b200_sxm=3.00×, gb300=4.18×, gb200=4.18×  (越低越好) |
| tokens/s/gpu | 83.769 | 21482.257 | 2062.261 | 106.552 | 17235.097 | 113.808 | 127.537 | 127.537 | 69.291 | 27.292 | 92.292 | 31.822 | 2020.677 | 3762.597 | 31.822 | 106.939 | 3621.341 | 152.995 | 19346.179 | 6618.755 | 6611.700 | b300_sxm=256.45×, mi308x=24.62×, h800_sxm=1.27×, mi355x=205.75×, rtx_pro_6000=1.36×, h20_96gb=1.52×, h20=1.52×, rtx_pro_5000=0.83×, l20=0.33×, rtx5090=1.10×, rtx4090_48gb=0.38×, ppu_m530=24.12×, ppu_m890p=44.92×, rtx4090=0.38×, h100_sxm=1.28×, ppu_m890l=43.23×, h200_sxm=1.83×, b200_sxm=230.95×, gb300=79.01×, gb200=78.93×  (越高越好) |
| Σ sol_math(SDK 口径) | 0.129 ms | 22.663 ms | 33.376 ms | 0.067 ms | 17.742 ms | 0.520 ms | 0.445 ms | 0.445 ms | 0.189 ms | 0.276 ms | 0.124 ms | 0.199 ms | 21.331 ms | 23.491 ms | 0.199 ms | 0.067 ms | 24.506 ms | 0.067 ms | 15.971 ms | 6.232 ms | 6.845 ms | b300_sxm=175.11×, mi308x=257.89×, h800_sxm=0.51×, mi355x=137.08×, rtx_pro_6000=4.02×, h20_96gb=3.44×, h20=3.44×, rtx_pro_5000=1.46×, l20=2.13×, rtx5090=0.96×, rtx4090_48gb=1.54×, ppu_m530=164.82×, ppu_m890p=181.50×, rtx4090=1.54×, h100_sxm=0.51×, ppu_m890l=189.35×, h200_sxm=0.51×, b200_sxm=123.40×, gb300=48.15×, gb200=52.89×  (越低越好) |
| Σ sol_mem(SDK 口径) | 11.938 ms | 48.851 ms | 32.580 ms | 9.385 ms | 49.027 ms | 43.934 ms | 7.646 ms | 7.646 ms | 14.425 ms | 36.642 ms | 10.835 ms | 31.425 ms | 42.048 ms | 40.573 ms | 31.425 ms | 9.351 ms | 39.235 ms | 6.535 ms | 35.038 ms | 49.857 ms | 49.857 ms | b300_sxm=4.09×, mi308x=2.73×, h800_sxm=0.79×, mi355x=4.11×, rtx_pro_6000=3.68×, h20_96gb=0.64×, h20=0.64×, rtx_pro_5000=1.21×, l20=3.07×, rtx5090=0.91×, rtx4090_48gb=2.63×, ppu_m530=3.52×, ppu_m890p=3.40×, rtx4090=2.63×, h100_sxm=0.78×, ppu_m890l=3.29×, h200_sxm=0.55×, b200_sxm=2.94×, gb300=4.18×, gb200=4.18×  (越低越好) |
| MFU | 1.08 % | 45.33 % | 66.82 % | 0.71 % | 35.51 % | 1.18 % | 5.67 % | 5.67 % | 1.31 % | 0.75 % | 1.14 % | 0.63 % | 42.67 % | 47.01 % | 0.63 % | 0.71 % | 49.03 % | 1.02 % | 44.58 % | 12.50 % | 13.71 % | b300_sxm=41.81×, mi308x=61.64×, h800_sxm=0.65×, mi355x=32.76×, rtx_pro_6000=1.09×, h20_96gb=5.23×, h20=5.23×, rtx_pro_5000=1.21×, l20=0.69×, rtx5090=1.05×, rtx4090_48gb=0.58×, ppu_m530=39.36×, ppu_m890p=43.36×, rtx4090=0.58×, h100_sxm=0.66×, ppu_m890l=45.22×, h200_sxm=0.94×, b200_sxm=41.12×, gb300=11.53×, gb200=12.65×  (越高越好) |
| MBU | 100.00 % | 97.71 % | 65.23 % | 100.00 % | 98.14 % | 100.00 % | 97.50 % | 97.50 % | 99.95 % | 100.00 % | 100.00 % | 100.00 % | 84.12 % | 81.20 % | 100.00 % | 100.00 % | 78.50 % | 99.97 % | 97.81 % | 100.00 % | 99.89 % | b300_sxm=0.98×, mi308x=0.65×, h800_sxm=1.00×, mi355x=0.98×, rtx_pro_6000=1.00×, h20_96gb=0.98×, h20=0.98×, rtx_pro_5000=1.00×, l20=1.00×, rtx5090=1.00×, rtx4090_48gb=1.00×, ppu_m530=0.84×, ppu_m890p=0.81×, rtx4090=1.00×, h100_sxm=1.00×, ppu_m890l=0.78×, h200_sxm=1.00×, b200_sxm=0.98×, gb300=1.00×, gb200=1.00×  (越高越好) |
| 显存合计 / 容量 | 151.6 / 128 GiB (❌ OOM) | 232.7 / 288 GiB (✅) | 156.4 / 192 GiB (✅) | 142.4 / 80 GiB (❌ OOM) | 203.2 / 288 GiB (✅) | 84.6 / 96 GiB (✅) | 142.4 / 96 GiB (❌ OOM) | 142.4 / 141 GiB (❌ OOM) | 84.1 / 72 GiB (❌ OOM) | 142.4 / 48 GiB (❌ OOM) | 84.1 / 32 GiB (❌ OOM) | 142.4 / 48 GiB (❌ OOM) | 38.7 / 64 GiB (✅) | 50.8 / 144 GiB (✅) | 142.4 / 24 GiB (❌ OOM) | 142.4 / 80 GiB (❌ OOM) | 49.8 / 96 GiB (✅) | 142.4 / 141 GiB (❌ OOM) | 179.9 / 180 GiB (✅) | 70.5 / 278 GiB (✅) | 70.5 / 185 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | ascend_950pr | b300_sxm | mi308x | h800_sxm | mi355x | rtx_pro_6000 | h20_96gb | h20 | rtx_pro_5000 | l20 | rtx5090 | rtx4090_48gb | ppu_m530 | ppu_m890p | rtx4090 | h100_sxm | ppu_m890l | h200_sxm | b200_sxm | gb300 | gb200 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | max_bs=1074  TPOT=49.99ms  tok/s/gpu=21482.3 | max_bs=103  TPOT=49.95ms  tok/s/gpu=2062.3 | — | max_bs=861  TPOT=49.96ms  tok/s/gpu=17235.1 | max_bs=5  TPOT=43.93ms  tok/s/gpu=113.8 | — | — | — | — | — | — | — | — | max_bs=101  TPOT=49.98ms  tok/s/gpu=2020.7 | max_bs=188  TPOT=49.97ms  tok/s/gpu=3762.6 | — | — | max_bs=181  TPOT=49.98ms  tok/s/gpu=3621.3 | — | max_bs=693  TPOT=35.82ms  tok/s/gpu=19346.2 | max_bs=330  TPOT=49.86ms  tok/s/gpu=6618.8 | max_bs=330  TPOT=49.91ms  tok/s/gpu=6611.7 |

## 大类耗时对比

| 算子大类 | ascend_950pr | b300_sxm | mi308x | h800_sxm | mi355x | rtx_pro_6000 | h20_96gb | h20 | rtx_pro_5000 | l20 | rtx5090 | rtx4090_48gb | ppu_m530 | ppu_m890p | rtx4090 | h100_sxm | ppu_m890l | h200_sxm | b200_sxm | gb300 | gb200 | 差值(vs ascend_950pr) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.035 ms | 14.610 ms | 2.815 ms | 0.061 ms | 19.611 ms | 1.275 ms | 0.027 ms | 0.027 ms | 0.255 ms | 0.490 ms | 0.255 ms | 0.437 ms | 27.822 ms | 25.894 ms | 0.437 ms | 0.027 ms | 24.930 ms | 0.027 ms | 9.427 ms | 40.402 ms | 40.402 ms | +14.575 ms | 417.67× |
| MoE 计算 | 7.559 ms | 9.821 ms | 24.524 ms | 6.418 ms | 9.672 ms | 37.867 ms | 5.244 ms | 5.244 ms | 8.999 ms | 24.886 ms | 6.719 ms | 21.331 ms | 4.421 ms | 4.868 ms | 21.331 ms | 6.418 ms | 5.078 ms | 4.480 ms | 9.554 ms | 1.365 ms | 1.418 ms | +2.262 ms | 1.30× |
| Attention | 0.424 ms | 22.297 ms | 17.882 ms | 0.202 ms | 17.887 ms | 0.839 ms | 0.361 ms | 0.361 ms | 0.511 ms | 0.784 ms | 0.376 ms | 0.672 ms | 14.713 ms | 16.161 ms | 0.672 ms | 0.202 ms | 16.830 ms | 0.143 ms | 14.410 ms | 6.895 ms | 6.895 ms | +21.873 ms | 52.65× |
| GEMM | 3.916 ms | 2.328 ms | 4.589 ms | 2.701 ms | 2.033 ms | 3.931 ms | 2.207 ms | 2.207 ms | 4.662 ms | 10.474 ms | 3.481 ms | 8.977 ms | 2.734 ms | 2.657 ms | 8.977 ms | 2.701 ms | 2.772 ms | 1.885 ms | 1.825 ms | 0.908 ms | 0.908 ms | -1.588 ms | 0.59× |
| Elementwise / Norm | 0.004 ms | 0.941 ms | 0.136 ms | 0.002 ms | 0.754 ms | 0.022 ms | 0.002 ms | 0.002 ms | 0.005 ms | 0.008 ms | 0.004 ms | 0.007 ms | 0.295 ms | 0.388 ms | 0.007 ms | 0.002 ms | 0.373 ms | 0.001 ms | 0.607 ms | 0.289 ms | 0.289 ms | +0.937 ms | 214.80× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`ascend_950pr` 单卡吞吐(tokens/s/gpu)= **83.8**,`b300_sxm` = **21482.3**,后者高 **256.45×**。问:为什么 `ascend_950pr` 吞吐更低?

### 第一步:`ascend_950pr` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `ascend_950pr` 的 TPOT?

| 算子大类 | `ascend_950pr` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| MoE 计算 | 7.559  (63.3%) | 9.821  (19.6%) |
| GEMM | 3.916  (32.8%) | 2.328  (4.7%) |
| Attention | 0.424  (3.5%) | 22.297  (44.6%) |

### 第三步:根因 —— 哪个硬件轴让 `ascend_950pr` 受限?

- **MoE 计算**(`ascend_950pr` 耗 **7.56 ms**,占 63%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `ascend_950pr` 此轴 = 1.600e+12,`b300_sxm` = 8.000e+12(差 **5.00×**)。  若 `ascend_950pr` 拥有 `b300_sxm` 的 mem_bw,这段延时会降到 ≈ 1.51 ms(省 6.05 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`ascend_950pr` 耗 **3.92 ms**,占 33%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `ascend_950pr` 此轴 = 1.600e+12,`b300_sxm` = 8.000e+12(差 **5.00×**)。  若 `ascend_950pr` 拥有 `b300_sxm` 的 mem_bw,这段延时会降到 ≈ 0.78 ms(省 3.13 ms),TPOT 放松后 max batch 才能拉大。

> ⚠️ **`ascend_950pr` 上 OOM**,另一个系统装得下 —— 通常源于 HBM 容量差异,对比表的 HBM 容量 行直接解释。


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **11.938 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.938 ms |
| TPOT(decode 平均每 token) | 11.938 ms |
| tokens/s/gpu | 83.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.129 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 11.938 ms |
| MFU(Σ sol_math / 每步实测) | 1.08% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 147.18 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.62** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.559 | 63.3% | 7 |
| GEMM | 3.916 | 32.8% | 49 |
| Attention | 0.424 | 3.5% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.035 | 0.3% | 14 |
| Elementwise / Norm | 0.004 | 0.0% | 28 |
| **合计** | **11.938** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1074**
- **全局 batch**(DP=1 × per-DP):**1074**

### 在 max_bs=1074 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.995 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **21482.3** |
| tokens/s(整集群 / 单 decode worker) | 171858.1 |
| seq/s(请求速率) | 863.608 |
| seq/s/gpu | 107.9510 |

### 在 max_bs=1074 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 147.61 |
| 激活 activations | 1.25 |
| NCCL / 其他       | 4.20 |
| **合计**          | **232.69** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1074 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1074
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
| 单 decode step 延时(= TPOT) | **49.995 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.997 ms |
| TPOT(decode 平均每 token) | 49.995 ms |
| tokens/s/gpu | 21482.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 22.663 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 48.851 ms |
| MFU(Σ sol_math / 每步实测) | 45.33% |
| MBU(Σ sol_mem / 每步实测)  | 97.71% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 147.61 |
| 激活 activations  | 1.25 |
| NCCL / 其他        | 4.20 |
| **合计**           | **232.69** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 22.297 | 44.6% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14.610 | 29.2% | 16 |
| MoE 计算 | 9.821 | 19.6% | 8 |
| GEMM | 2.328 | 4.7% | 56 |
| Elementwise / Norm | 0.941 | 1.9% | 32 |
| **合计** | **49.997** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**103**
- **全局 batch**(DP=1 × per-DP):**103**

### 在 max_bs=103 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.945 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.02 |
| **tokens/s/gpu(单卡吞吐)** | **2062.3** |
| tokens/s(整集群 / 单 decode worker) | 16498.1 |
| seq/s(请求速率) | 82.905 |
| seq/s/gpu | 10.3630 |

### 在 max_bs=103 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 137.91 |
| KV cache         | 14.16 |
| 激活 activations | 0.12 |
| NCCL / 其他       | 4.20 |
| **合计**          | **156.39** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=103 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=103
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
| 单 decode step 延时(= TPOT) | **49.945 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.947 ms |
| TPOT(decode 平均每 token) | 49.945 ms |
| tokens/s/gpu | 2062.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 33.376 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 32.580 ms |
| MFU(Σ sol_math / 每步实测) | 66.82% |
| MBU(Σ sol_mem / 每步实测)  | 65.23% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 14.16 |
| 激活 activations  | 0.12 |
| NCCL / 其他        | 4.20 |
| **合计**           | **156.39** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 24.524 | 49.1% | 8 |
| Attention | 17.882 | 35.8% | 24 |
| GEMM | 4.589 | 9.2% | 56 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.815 | 5.6% | 16 |
| Elementwise / Norm | 0.136 | 0.3% | 32 |
| **合计** | **49.947** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `448000.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **9.385 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.385 ms |
| TPOT(decode 平均每 token) | 9.385 ms |
| tokens/s/gpu | 106.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.067 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.385 ms |
| MFU(Σ sol_math / 每步实测) | 0.71% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **142.35** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.418 | 68.4% | 7 |
| GEMM | 2.701 | 28.8% | 49 |
| Attention | 0.202 | 2.2% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.061 | 0.7% | 14 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **9.385** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `200,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**861**
- **全局 batch**(DP=1 × per-DP):**861**

### 在 max_bs=861 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.956 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.02 |
| **tokens/s/gpu(单卡吞吐)** | **17235.1** |
| tokens/s(整集群 / 单 decode worker) | 137880.8 |
| seq/s(请求速率) | 692.868 |
| seq/s/gpu | 86.6090 |

### 在 max_bs=861 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 118.33 |
| 激活 activations | 1.00 |
| NCCL / 其他       | 4.20 |
| **合计**          | **203.16** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=861 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=861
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
| 单 decode step 延时(= TPOT) | **49.956 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.958 ms |
| TPOT(decode 平均每 token) | 49.956 ms |
| tokens/s/gpu | 17235.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 17.742 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 49.027 ms |
| MFU(Σ sol_math / 每步实测) | 35.51% |
| MBU(Σ sol_mem / 每步实测)  | 98.14% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 118.33 |
| 激活 activations  | 1.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **203.16** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 19.611 | 39.3% | 16 |
| Attention | 17.887 | 35.8% | 24 |
| MoE 计算 | 9.672 | 19.4% | 8 |
| GEMM | 2.033 | 4.1% | 56 |
| Elementwise / Norm | 0.754 | 1.5% | 32 |
| **合计** | **49.958** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**5**
- **全局 batch**(DP=1 × per-DP):**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 43.933 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.76 |
| **tokens/s/gpu(单卡吞吐)** | **113.8** |
| tokens/s(整集群 / 单 decode worker) | 910.5 |
| seq/s(请求速率) | 4.575 |
| seq/s/gpu | 0.5720 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 0.69 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **84.62** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=5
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
| 单 decode step 延时(= TPOT) | **43.933 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 43.934 ms |
| TPOT(decode 平均每 token) | 43.933 ms |
| tokens/s/gpu | 113.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.520 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 43.934 ms |
| MFU(Σ sol_math / 每步实测) | 1.18% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 0.69 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **84.62** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 37.867 | 86.2% | 8 |
| GEMM | 3.931 | 8.9% | 56 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.275 | 2.9% | 16 |
| Attention | 0.839 | 1.9% | 24 |
| Elementwise / Norm | 0.022 | 0.0% | 32 |
| **合计** | **43.934** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **7.841 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 7.842 ms |
| TPOT(decode 平均每 token) | 7.841 ms |
| tokens/s/gpu | 127.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.445 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.646 ms |
| MFU(Σ sol_math / 每步实测) | 5.67% |
| MBU(Σ sol_mem / 每步实测)  | 97.50% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **142.35** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.244 | 66.9% | 7 |
| GEMM | 2.207 | 28.1% | 49 |
| Attention | 0.361 | 4.6% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.3% | 14 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **7.842** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **7.841 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 7.842 ms |
| TPOT(decode 平均每 token) | 7.841 ms |
| tokens/s/gpu | 127.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.445 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.646 ms |
| MFU(Σ sol_math / 每步实测) | 5.67% |
| MBU(Σ sol_mem / 每步实测)  | 97.50% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **142.35** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.244 | 66.9% | 7 |
| GEMM | 2.207 | 28.1% | 49 |
| Attention | 0.361 | 4.6% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.3% | 14 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **7.842** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **14.432 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.432 ms |
| TPOT(decode 平均每 token) | 14.432 ms |
| tokens/s/gpu | 69.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.189 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.425 ms |
| MFU(Σ sol_math / 每步实测) | 1.31% |
| MBU(Σ sol_mem / 每步实测)  | 99.95% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **84.07** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.999 | 62.4% | 7 |
| GEMM | 4.662 | 32.3% | 49 |
| Attention | 0.511 | 3.5% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.255 | 1.8% | 14 |
| Elementwise / Norm | 0.005 | 0.0% | 28 |
| **合计** | **14.432** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **36.641 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 36.642 ms |
| TPOT(decode 平均每 token) | 36.641 ms |
| tokens/s/gpu | 27.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.276 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.642 ms |
| MFU(Σ sol_math / 每步实测) | 0.75% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **142.35** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 24.886 | 67.9% | 7 |
| GEMM | 10.474 | 28.6% | 49 |
| Attention | 0.784 | 2.1% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.490 | 1.3% | 14 |
| Elementwise / Norm | 0.008 | 0.0% | 28 |
| **合计** | **36.642** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `25,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **10.835 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 10.835 ms |
| TPOT(decode 平均每 token) | 10.835 ms |
| tokens/s/gpu | 92.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.124 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.835 ms |
| MFU(Σ sol_math / 每步实测) | 1.14% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **84.07** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.719 | 62.0% | 7 |
| GEMM | 3.481 | 32.1% | 49 |
| Attention | 0.376 | 3.5% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.255 | 2.4% | 14 |
| Elementwise / Norm | 0.004 | 0.0% | 28 |
| **合计** | **10.835** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **31.424 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 31.425 ms |
| TPOT(decode 平均每 token) | 31.424 ms |
| tokens/s/gpu | 31.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.199 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.425 ms |
| MFU(Σ sol_math / 每步实测) | 0.63% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **142.35** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 21.331 | 67.9% | 7 |
| GEMM | 8.977 | 28.6% | 49 |
| Attention | 0.672 | 2.1% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.437 | 1.4% | 14 |
| Elementwise / Norm | 0.007 | 0.0% | 28 |
| **合计** | **31.425** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**101**
- **全局 batch**(DP=1 × per-DP):**101**

### 在 max_bs=101 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.983 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.01 |
| **tokens/s/gpu(单卡吞吐)** | **2020.7** |
| tokens/s(整集群 / 单 decode worker) | 129323.3 |
| seq/s(请求速率) | 649.866 |
| seq/s/gpu | 10.1540 |

### 在 max_bs=101 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 13.88 |
| 激活 activations | 0.12 |
| NCCL / 其他       | 4.20 |
| **合计**          | **38.72** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=101 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=101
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
| 单 decode step 延时(= TPOT) | **49.983 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.985 ms |
| TPOT(decode 平均每 token) | 49.983 ms |
| tokens/s/gpu | 2020.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 21.331 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 42.048 ms |
| MFU(Σ sol_math / 每步实测) | 42.67% |
| MBU(Σ sol_mem / 每步实测)  | 84.12% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 13.88 |
| 激活 activations  | 0.12 |
| NCCL / 其他        | 4.20 |
| **合计**           | **38.72** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 27.822 | 55.7% | 16 |
| Attention | 14.713 | 29.4% | 24 |
| MoE 计算 | 4.421 | 8.8% | 8 |
| GEMM | 2.734 | 5.5% | 56 |
| Elementwise / Norm | 0.295 | 0.6% | 32 |
| **合计** | **49.985** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**188**
- **全局 batch**(DP=1 × per-DP):**188**

### 在 max_bs=188 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.965 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.01 |
| **tokens/s/gpu(单卡吞吐)** | **3762.6** |
| tokens/s(整集群 / 单 decode worker) | 240806.2 |
| seq/s(请求速率) | 1210.081 |
| seq/s/gpu | 18.9080 |

### 在 max_bs=188 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 25.84 |
| 激活 activations | 0.22 |
| NCCL / 其他       | 4.20 |
| **合计**          | **50.78** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=188 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=188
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
| 单 decode step 延时(= TPOT) | **49.965 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.967 ms |
| TPOT(decode 平均每 token) | 49.965 ms |
| tokens/s/gpu | 3762.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 23.491 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 40.573 ms |
| MFU(Σ sol_math / 每步实测) | 47.01% |
| MBU(Σ sol_mem / 每步实测)  | 81.20% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 25.84 |
| 激活 activations  | 0.22 |
| NCCL / 其他        | 4.20 |
| **合计**           | **50.78** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 25.894 | 51.8% | 16 |
| Attention | 16.161 | 32.3% | 24 |
| MoE 计算 | 4.868 | 9.7% | 8 |
| GEMM | 2.657 | 5.3% | 56 |
| Elementwise / Norm | 0.388 | 0.8% | 32 |
| **合计** | **49.967** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **31.424 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 31.425 ms |
| TPOT(decode 平均每 token) | 31.424 ms |
| tokens/s/gpu | 31.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.199 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.425 ms |
| MFU(Σ sol_math / 每步实测) | 0.63% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **142.35** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 21.331 | 67.9% | 7 |
| GEMM | 8.977 | 28.6% | 49 |
| Attention | 0.672 | 2.1% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.437 | 1.4% | 14 |
| Elementwise / Norm | 0.007 | 0.0% | 28 |
| **合计** | **31.425** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **9.351 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.351 ms |
| TPOT(decode 平均每 token) | 9.351 ms |
| tokens/s/gpu | 106.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.067 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.351 ms |
| MFU(Σ sol_math / 每步实测) | 0.71% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **142.35** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.418 | 68.6% | 7 |
| GEMM | 2.701 | 28.9% | 49 |
| Attention | 0.202 | 2.2% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.3% | 14 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **9.351** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**181**
- **全局 batch**(DP=1 × per-DP):**181**

### 在 max_bs=181 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.981 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.01 |
| **tokens/s/gpu(单卡吞吐)** | **3621.3** |
| tokens/s(整集群 / 单 decode worker) | 231765.8 |
| seq/s(请求速率) | 1164.652 |
| seq/s/gpu | 18.1980 |

### 在 max_bs=181 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 24.88 |
| 激活 activations | 0.21 |
| NCCL / 其他       | 4.20 |
| **合计**          | **49.81** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=181 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=181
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
| 单 decode step 延时(= TPOT) | **49.981 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.983 ms |
| TPOT(decode 平均每 token) | 49.981 ms |
| tokens/s/gpu | 3621.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 24.506 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 39.235 ms |
| MFU(Σ sol_math / 每步实测) | 49.03% |
| MBU(Σ sol_mem / 每步实测)  | 78.50% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 24.88 |
| 激活 activations  | 0.21 |
| NCCL / 其他        | 4.20 |
| **合计**           | **49.81** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 24.930 | 49.9% | 16 |
| Attention | 16.830 | 33.7% | 24 |
| MoE 计算 | 5.078 | 10.2% | 8 |
| GEMM | 2.772 | 5.5% | 56 |
| Elementwise / Norm | 0.373 | 0.7% | 32 |
| **合计** | **49.983** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **6.536 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 6.536 ms |
| TPOT(decode 平均每 token) | 6.536 ms |
| tokens/s/gpu | 153.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.067 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.535 ms |
| MFU(Σ sol_math / 每步实测) | 1.02% |
| MBU(Σ sol_mem / 每步实测)  | 99.97% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **142.35** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 4.480 | 68.5% | 7 |
| GEMM | 1.885 | 28.8% | 49 |
| Attention | 0.143 | 2.2% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.4% | 14 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **6.536** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**693**
- **全局 batch**(DP=1 × per-DP):**693**

### 在 max_bs=693 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 35.821 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 27.92 |
| **tokens/s/gpu(单卡吞吐)** | **19346.2** |
| tokens/s(整集群 / 单 decode worker) | 154769.4 |
| seq/s(请求速率) | 777.736 |
| seq/s/gpu | 97.2170 |

### 在 max_bs=693 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 95.24 |
| 激活 activations | 0.81 |
| NCCL / 其他       | 4.20 |
| **合计**          | **179.88** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=693 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=693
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
| 单 decode step 延时(= TPOT) | **35.821 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 35.822 ms |
| TPOT(decode 平均每 token) | 35.821 ms |
| tokens/s/gpu | 19346.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15.971 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 35.038 ms |
| MFU(Σ sol_math / 每步实测) | 44.58% |
| MBU(Σ sol_mem / 每步实测)  | 97.81% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 95.24 |
| 激活 activations  | 0.81 |
| NCCL / 其他        | 4.20 |
| **合计**           | **179.88** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 14.410 | 40.2% | 24 |
| MoE 计算 | 9.554 | 26.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 9.427 | 26.3% | 16 |
| GEMM | 1.825 | 5.1% | 56 |
| Elementwise / Norm | 0.607 | 1.7% | 32 |
| **合计** | **35.822** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**330**
- **全局 batch**(DP=1 × per-DP):**330**

### 在 max_bs=330 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.858 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.06 |
| **tokens/s/gpu(单卡吞吐)** | **6618.8** |
| tokens/s(整集群 / 单 decode worker) | 423600.3 |
| seq/s(请求速率) | 2128.645 |
| seq/s/gpu | 33.2600 |

### 在 max_bs=330 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 45.35 |
| 激活 activations | 0.39 |
| NCCL / 其他       | 4.20 |
| **合计**          | **70.46** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=330 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=330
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
| 单 decode step 延时(= TPOT) | **49.858 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.859 ms |
| TPOT(decode 平均每 token) | 49.858 ms |
| tokens/s/gpu | 6618.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.232 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 49.857 ms |
| MFU(Σ sol_math / 每步实测) | 12.50% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 45.35 |
| 激活 activations  | 0.39 |
| NCCL / 其他        | 4.20 |
| **合计**           | **70.46** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 40.402 | 81.0% | 16 |
| Attention | 6.895 | 13.8% | 24 |
| MoE 计算 | 1.365 | 2.7% | 8 |
| GEMM | 0.908 | 1.8% | 56 |
| Elementwise / Norm | 0.289 | 0.6% | 32 |
| **合计** | **49.859** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**330**
- **全局 batch**(DP=1 × per-DP):**330**

### 在 max_bs=330 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.912 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.04 |
| **tokens/s/gpu(单卡吞吐)** | **6611.7** |
| tokens/s(整集群 / 单 decode worker) | 423148.8 |
| seq/s(请求速率) | 2126.376 |
| seq/s/gpu | 33.2250 |

### 在 max_bs=330 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 45.35 |
| 激活 activations | 0.39 |
| NCCL / 其他       | 4.20 |
| **合计**          | **70.46** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=330 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=330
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
| 单 decode step 延时(= TPOT) | **49.912 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.912 ms |
| TPOT(decode 平均每 token) | 49.912 ms |
| tokens/s/gpu | 6611.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.845 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 49.857 ms |
| MFU(Σ sol_math / 每步实测) | 13.71% |
| MBU(Σ sol_mem / 每步实测)  | 99.89% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 45.35 |
| 激活 activations  | 0.39 |
| NCCL / 其他        | 4.20 |
| **合计**           | **70.46** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 40.402 | 80.9% | 16 |
| Attention | 6.895 | 13.8% | 24 |
| MoE 计算 | 1.418 | 2.8% | 8 |
| GEMM | 0.908 | 1.8% | 56 |
| Elementwise / Norm | 0.289 | 0.6% | 32 |
| **合计** | **49.912** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b200_sxm | h20_96gb | b300_sxm | gb200 | mi355x | mi308x | h800_sxm | rtx4090_48gb | rtx5090 | h100_sxm | rtx_pro_6000 | gb300 | rtx_pro_5000 | ppu_m530 | rtx4090 | h200_sxm | ascend_950pr | l20 | ppu_m890l | ppu_m890p | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 180 GiB | 96 GiB | 288 GiB | 185 GiB | 288 GiB | 192 GiB | 80 GiB | 48 GiB | 32 GiB | 80 GiB | 96 GiB | 278 GiB | 72 GiB | 64 GiB | 24 GiB | 141 GiB | 128 GiB | 48 GiB | 96 GiB | 144 GiB | b200_sxm=1.28×, h20_96gb=0.68×, b300_sxm=2.04×, gb200=1.31×, mi355x=2.04×, mi308x=1.36×, h800_sxm=0.57×, rtx4090_48gb=0.34×, rtx5090=0.23×, h100_sxm=0.57×, rtx_pro_6000=0.68×, gb300=1.97×, rtx_pro_5000=0.51×, ppu_m530=0.45×, rtx4090=0.17×, h200_sxm=1.00×, ascend_950pr=0.91×, l20=0.34×, ppu_m890l=0.68×, ppu_m890p=1.02× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 5.3 TB/s | 3.4 TB/s | 1.0 TB/s | 1.8 TB/s | 3.4 TB/s | 1.6 TB/s | 8.0 TB/s | 1.3 TB/s | 2.4 TB/s | 1.0 TB/s | 4.8 TB/s | 1.6 TB/s | 0.9 TB/s | 3.4 TB/s | 3.4 TB/s | b200_sxm=1.95×, h20_96gb=1.00×, b300_sxm=1.95×, gb200=1.95×, mi355x=1.95×, mi308x=1.29×, h800_sxm=0.82×, rtx4090_48gb=0.25×, rtx5090=0.44×, h100_sxm=0.82×, rtx_pro_6000=0.39×, gb300=1.95×, rtx_pro_5000=0.33×, ppu_m530=0.59×, rtx4090=0.25×, h200_sxm=1.17×, ascend_950pr=0.39×, l20=0.21×, ppu_m890l=0.83×, ppu_m890p=0.83× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 2517 TFLOPS | 203 TFLOPS | 989 TFLOPS | 330 TFLOPS | 419 TFLOPS | 989 TFLOPS | 468 TFLOPS | 2500 TFLOPS | 274 TFLOPS | 246 TFLOPS | 330 TFLOPS | 989 TFLOPS | 425 TFLOPS | 239 TFLOPS | 383 TFLOPS | 415 TFLOPS | b200_sxm=15.20×, h20_96gb=1.00×, b300_sxm=15.20×, gb200=16.89×, mi355x=17.00×, mi308x=1.37×, h800_sxm=6.68×, rtx4090_48gb=2.23×, rtx5090=2.83×, h100_sxm=6.68×, rtx_pro_6000=3.16×, gb300=16.89×, rtx_pro_5000=1.85×, ppu_m530=1.66×, rtx4090=2.23×, h200_sxm=6.68×, ascend_950pr=2.87×, l20=1.61×, ppu_m890l=2.59×, ppu_m890p=2.80× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 5033 TFLOPS | 406 TFLOPS | 1979 TFLOPS | 661 TFLOPS | 838 TFLOPS | 1978 TFLOPS | 1000 TFLOPS | 5000 TFLOPS | 549 TFLOPS | 491 TFLOPS | 661 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 478 TFLOPS | 766 TFLOPS | 830 TFLOPS | b200_sxm=15.20×, h20_96gb=1.00×, b300_sxm=15.20×, gb200=16.89×, mi355x=17.00×, mi308x=1.37×, h800_sxm=6.69×, rtx4090_48gb=2.23×, rtx5090=2.83×, h100_sxm=6.68×, rtx_pro_6000=3.38×, gb300=16.89×, rtx_pro_5000=1.85×, ppu_m530=1.66×, rtx4090=2.23×, h200_sxm=6.68×, ascend_950pr=2.70×, l20=1.61×, ppu_m890l=2.59×, ppu_m890p=2.80× |
| FP4 TFLOPS | — | 9000 TFLOPS | — | 13125 TFLOPS | 10000 TFLOPS | 10066 TFLOPS | — | — | — | 1678 TFLOPS | — | 2000 TFLOPS | 15000 TFLOPS | 1098 TFLOPS | 982 TFLOPS | — | — | 1600 TFLOPS | — | 1532 TFLOPS | 1660 TFLOPS | b200_sxm=—, h20_96gb=—, b300_sxm=—, gb200=—, mi355x=—, mi308x=—, h800_sxm=—, rtx4090_48gb=—, rtx5090=—, h100_sxm=—, rtx_pro_6000=—, gb300=—, rtx_pro_5000=—, ppu_m530=—, rtx4090=—, h200_sxm=—, ascend_950pr=—, l20=—, ppu_m890l=—, ppu_m890p=— |
| TDP | 400 W | 1000 W | 500 W | 1400 W | 1200 W | 750 W | 650 W | 700 W | 450 W | 575 W | 700 W | 600 W | 1400 W | 250 W | 450 W | 450 W | 700 W | 600 W | 275 W | 850 W | 1000 W | b200_sxm=2.50×, h20_96gb=1.25×, b300_sxm=3.50×, gb200=3.00×, mi355x=1.88×, mi308x=1.62×, h800_sxm=1.75×, rtx4090_48gb=1.12×, rtx5090=1.44×, h100_sxm=1.75×, rtx_pro_6000=1.50×, gb300=3.50×, rtx_pro_5000=0.62×, ppu_m530=1.12×, rtx4090=1.12×, h200_sxm=1.75×, ascend_950pr=1.50×, l20=0.69×, ppu_m890l=2.12×, ppu_m890p=2.50× |
| SM 架构版本 | 90 | 100 | 90 | 103 | 100 | 0 | 0 | 90 | 89 | 100 | 90 | 100 | 103 | 100 | 0 | 89 | 90 | 0 | 89 | 0 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 64 | 8 | 8 | 4 | 8 | 64 | 64 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 538 GB/s | 448 GB/s | 200 GB/s | 28 GB/s | 48 GB/s | 450 GB/s | 48 GB/s | 900 GB/s | 48 GB/s | 400 GB/s | 28 GB/s | 450 GB/s | 150 GB/s | 25 GB/s | 800 GB/s | 800 GB/s | b200_sxm=2.00×, h20_96gb=1.00×, b300_sxm=2.00×, gb200=2.00×, mi355x=1.19×, mi308x=1.00×, h800_sxm=0.44×, rtx4090_48gb=0.06×, rtx5090=0.11×, h100_sxm=1.00×, rtx_pro_6000=0.11×, gb300=2.00×, rtx_pro_5000=0.11×, ppu_m530=0.89×, rtx4090=0.06×, h200_sxm=1.00×, ascend_950pr=0.33×, l20=0.06×, ppu_m890l=1.78×, ppu_m890p=1.78× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 800 GB/s | b200_sxm=2.00×, h20_96gb=1.00×, b300_sxm=2.00×, gb200=18.00×, mi355x=1.00×, mi308x=1.00×, h800_sxm=1.00×, rtx4090_48gb=1.00×, rtx5090=1.00×, h100_sxm=1.00×, rtx_pro_6000=1.00×, gb300=18.00×, rtx_pro_5000=1.00×, ppu_m530=8.00×, rtx4090=1.00×, h200_sxm=1.00×, ascend_950pr=1.00×, l20=1.00×, ppu_m890l=16.00×, ppu_m890p=16.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | fullmesh | nvswitch | pcie | pcie | nvswitch | pcie | nvswitch | pcie | icn_switch | pcie | nvswitch | fullmesh | pcie | icn_switch | icn_switch | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 128 GB/s | b200_sxm=2.00×, h20_96gb=1.00×, b300_sxm=2.00×, gb200=1.00×, mi355x=1.00×, mi308x=1.00×, h800_sxm=1.00×, rtx4090_48gb=0.50×, rtx5090=1.00×, h100_sxm=1.00×, rtx_pro_6000=1.00×, gb300=1.00×, rtx_pro_5000=1.00×, ppu_m530=2.00×, rtx4090=0.50×, h200_sxm=1.00×, ascend_950pr=1.00×, l20=0.50×, ppu_m890l=2.00×, ppu_m890p=2.00× |

## 端到端对比

| 指标 | h20 | b200_sxm | h20_96gb | b300_sxm | gb200 | mi355x | mi308x | h800_sxm | rtx4090_48gb | rtx5090 | h100_sxm | rtx_pro_6000 | gb300 | rtx_pro_5000 | ppu_m530 | rtx4090 | h200_sxm | ascend_950pr | l20 | ppu_m890l | ppu_m890p | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **91** | **1** | **193** | **151** | **193** | **17** | **1** | **1** | **1** | **1** | **5** | **179** | **1** | **31** | **1** | **1** | **1** | **1** | **52** | **56** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 728 | 8 | 1544 | 9664 | 1544 | 136 | 8 | 8 | 8 | 8 | 40 | 11456 | 8 | 1984 | 8 | 8 | 4 | 8 | 3328 | 3584 | — |
| 单 decode step 延时(= TPOT) | 9.448 ms | 24.403 ms | 9.448 ms | 40.645 ms | 42.456 ms | 42.415 ms | 49.510 ms | 9.679 ms | 32.400 ms | 11.396 ms | 9.645 ms | 47.014 ms | 49.962 ms | 15.298 ms | 49.827 ms | 32.400 ms | 6.777 ms | 12.552 ms | 37.780 ms | 49.146 ms | 49.495 ms | b200_sxm=2.58×, h20_96gb=1.00×, b300_sxm=4.30×, gb200=4.49×, mi355x=4.49×, mi308x=5.24×, h800_sxm=1.02×, rtx4090_48gb=3.43×, rtx5090=1.21×, h100_sxm=1.02×, rtx_pro_6000=4.98×, gb300=5.29×, rtx_pro_5000=1.62×, ppu_m530=5.27×, rtx4090=3.43×, h200_sxm=0.72×, ascend_950pr=1.33×, l20=4.00×, ppu_m890l=5.20×, ppu_m890p=5.24×  (越低越好) |
| tokens/s/gpu | 105.842 | 3729.004 | 105.842 | 4748.480 | 3556.597 | 4550.253 | 343.365 | 103.319 | 30.864 | 87.746 | 103.683 | 106.352 | 3582.734 | 65.367 | 622.156 | 30.864 | 147.565 | 79.666 | 26.469 | 1058.071 | 1131.432 | b200_sxm=35.23×, h20_96gb=1.00×, b300_sxm=44.86×, gb200=33.60×, mi355x=42.99×, mi308x=3.24×, h800_sxm=0.98×, rtx4090_48gb=0.29×, rtx5090=0.83×, h100_sxm=0.98×, rtx_pro_6000=1.00×, gb300=33.85×, rtx_pro_5000=0.62×, ppu_m530=5.88×, rtx4090=0.29×, h200_sxm=1.39×, ascend_950pr=0.75×, l20=0.25×, ppu_m890l=10.00×, ppu_m890p=10.69×  (越高越好) |
| Σ sol_math(SDK 口径) | 2.052 ms | 11.717 ms | 2.052 ms | 24.476 ms | 17.499 ms | 22.220 ms | 25.428 ms | 0.307 ms | 0.919 ms | 0.692 ms | 0.307 ms | 2.899 ms | 20.411 ms | 1.056 ms | 36.583 ms | 0.919 ms | 0.307 ms | 0.724 ms | 1.271 ms | 39.335 ms | 39.094 ms | b200_sxm=5.71×, h20_96gb=1.00×, b300_sxm=11.93×, gb200=8.53×, mi355x=10.83×, mi308x=12.39×, h800_sxm=0.15×, rtx4090_48gb=0.45×, rtx5090=0.34×, h100_sxm=0.15×, rtx_pro_6000=1.41×, gb300=9.95×, rtx_pro_5000=0.51×, ppu_m530=17.83×, rtx4090=0.45×, h200_sxm=0.15×, ascend_950pr=0.35×, l20=0.62×, ppu_m890l=19.17×, ppu_m890p=19.05×  (越低越好) |
| Σ sol_mem(SDK 口径) | 7.886 ms | 24.403 ms | 7.886 ms | 40.645 ms | 42.457 ms | 42.416 ms | 30.353 ms | 9.679 ms | 32.401 ms | 11.382 ms | 9.645 ms | 47.014 ms | 49.962 ms | 15.157 ms | 30.188 ms | 32.401 ms | 6.740 ms | 12.553 ms | 37.781 ms | 29.639 ms | 31.561 ms | b200_sxm=3.09×, h20_96gb=1.00×, b300_sxm=5.15×, gb200=5.38×, mi355x=5.38×, mi308x=3.85×, h800_sxm=1.23×, rtx4090_48gb=4.11×, rtx5090=1.44×, h100_sxm=1.22×, rtx_pro_6000=5.96×, gb300=6.34×, rtx_pro_5000=1.92×, ppu_m530=3.83×, rtx4090=4.11×, h200_sxm=0.85×, ascend_950pr=1.59×, l20=4.79×, ppu_m890l=3.76×, ppu_m890p=4.00×  (越低越好) |
| MFU | 21.72 % | 48.02 % | 21.72 % | 60.22 % | 41.22 % | 52.39 % | 51.36 % | 3.17 % | 2.84 % | 6.07 % | 3.18 % | 6.17 % | 40.85 % | 6.90 % | 73.42 % | 2.84 % | 4.53 % | 5.77 % | 3.36 % | 80.04 % | 78.99 % | b200_sxm=2.21×, h20_96gb=1.00×, b300_sxm=2.77×, gb200=1.90×, mi355x=2.41×, mi308x=2.36×, h800_sxm=0.15×, rtx4090_48gb=0.13×, rtx5090=0.28×, h100_sxm=0.15×, rtx_pro_6000=0.28×, gb300=1.88×, rtx_pro_5000=0.32×, ppu_m530=3.38×, rtx4090=0.13×, h200_sxm=0.21×, ascend_950pr=0.27×, l20=0.15×, ppu_m890l=3.69×, ppu_m890p=3.64×  (越高越好) |
| MBU | 83.46 % | 100.00 % | 83.46 % | 100.00 % | 100.00 % | 100.00 % | 61.31 % | 100.00 % | 100.00 % | 99.87 % | 100.00 % | 100.00 % | 100.00 % | 99.07 % | 60.59 % | 100.00 % | 99.45 % | 100.00 % | 100.00 % | 60.31 % | 63.76 % | b200_sxm=1.20×, h20_96gb=1.00×, b300_sxm=1.20×, gb200=1.20×, mi355x=1.20×, mi308x=0.73×, h800_sxm=1.20×, rtx4090_48gb=1.20×, rtx5090=1.20×, h100_sxm=1.20×, rtx_pro_6000=1.20×, gb300=1.20×, rtx_pro_5000=1.19×, ppu_m530=0.73×, rtx4090=1.20×, h200_sxm=1.19×, ascend_950pr=1.20×, l20=1.20×, ppu_m890l=0.72×, ppu_m890p=0.76×  (越高越好) |
| 显存合计 / 容量 | 143.3 / 141 GiB (❌ OOM) | 179.8 / 180 GiB (✅) | 143.3 / 96 GiB (❌ OOM) | 287.4 / 288 GiB (✅) | 184.0 / 185 GiB (✅) | 287.4 / 288 GiB (✅) | 160.1 / 192 GiB (✅) | 143.3 / 80 GiB (❌ OOM) | 143.3 / 48 GiB (❌ OOM) | 85.0 / 32 GiB (❌ OOM) | 143.3 / 80 GiB (❌ OOM) | 89.2 / 96 GiB (✅) | 213.5 / 278 GiB (✅) | 85.0 / 72 GiB (❌ OOM) | 57.5 / 64 GiB (✅) | 143.3 / 24 GiB (❌ OOM) | 143.3 / 141 GiB (❌ OOM) | 152.5 / 128 GiB (❌ OOM) | 143.3 / 48 GiB (❌ OOM) | 79.6 / 96 GiB (✅) | 83.8 / 144 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | b200_sxm | h20_96gb | b300_sxm | gb200 | mi355x | mi308x | h800_sxm | rtx4090_48gb | rtx5090 | h100_sxm | rtx_pro_6000 | gb300 | rtx_pro_5000 | ppu_m530 | rtx4090 | h200_sxm | ascend_950pr | l20 | ppu_m890l | ppu_m890p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | — | max_bs=91  TPOT=24.40ms  tok/s/gpu=3729.0 | — | max_bs=193  TPOT=40.65ms  tok/s/gpu=4748.5 | max_bs=151  TPOT=42.46ms  tok/s/gpu=3556.6 | max_bs=193  TPOT=42.41ms  tok/s/gpu=4550.3 | max_bs=17  TPOT=49.51ms  tok/s/gpu=343.4 | — | — | — | — | max_bs=5  TPOT=47.01ms  tok/s/gpu=106.4 | max_bs=179  TPOT=49.96ms  tok/s/gpu=3582.7 | — | max_bs=31  TPOT=49.83ms  tok/s/gpu=622.2 | — | — | — | — | max_bs=52  TPOT=49.15ms  tok/s/gpu=1058.1 | max_bs=56  TPOT=49.49ms  tok/s/gpu=1131.4 |

## 大类耗时对比

| 算子大类 | h20 | b200_sxm | h20_96gb | b300_sxm | gb200 | mi355x | mi308x | h800_sxm | rtx4090_48gb | rtx5090 | h100_sxm | rtx_pro_6000 | gb300 | rtx_pro_5000 | ppu_m530 | rtx4090 | h200_sxm | ascend_950pr | l20 | ppu_m890l | ppu_m890p | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 5.244 ms | 9.131 ms | 5.244 ms | 9.202 ms | 1.239 ms | 9.202 ms | 24.362 ms | 6.418 ms | 21.331 ms | 6.719 ms | 6.418 ms | 37.867 ms | 1.259 ms | 8.999 ms | 3.850 ms | 21.331 ms | 4.480 ms | 7.559 ms | 24.886 ms | 2.753 ms | 2.759 ms | +3.886 ms | 1.74× |
| Attention | 1.968 ms | 13.139 ms | 1.968 ms | 27.794 ms | 21.759 ms | 27.794 ms | 22.941 ms | 0.496 ms | 1.648 ms | 0.938 ms | 0.496 ms | 3.919 ms | 25.782 ms | 1.378 ms | 34.699 ms | 1.648 ms | 0.383 ms | 1.038 ms | 1.923 ms | 37.237 ms | 37.017 ms | +11.170 ms | 6.67× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 ms | 1.238 ms | 0.027 ms | 2.625 ms | 18.487 ms | 4.396 ms | 0.465 ms | 0.061 ms | 0.437 ms | 0.255 ms | 0.027 ms | 1.275 ms | 21.915 ms | 0.255 ms | 8.539 ms | 0.437 ms | 0.027 ms | 0.035 ms | 0.490 ms | 7.162 ms | 7.713 ms | +1.211 ms | 45.50× |
| GEMM | 2.207 ms | 0.817 ms | 2.207 ms | 0.854 ms | 0.839 ms | 0.854 ms | 1.720 ms | 2.701 ms | 8.977 ms | 3.481 ms | 2.701 ms | 3.931 ms | 0.849 ms | 4.662 ms | 2.648 ms | 8.977 ms | 1.885 ms | 3.916 ms | 10.474 ms | 1.887 ms | 1.891 ms | -1.391 ms | 0.37× |
| Elementwise / Norm | 0.002 ms | 0.080 ms | 0.002 ms | 0.169 ms | 0.132 ms | 0.169 ms | 0.022 ms | 0.002 ms | 0.007 ms | 0.004 ms | 0.002 ms | 0.022 ms | 0.157 ms | 0.005 ms | 0.091 ms | 0.007 ms | 0.001 ms | 0.004 ms | 0.008 ms | 0.107 ms | 0.115 ms | +0.078 ms | 46.64× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **105.8**,`b200_sxm` = **3729.0**,后者高 **35.23×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| MoE 计算 | 5.244  (55.5%) | 9.131  (37.4%) |
| GEMM | 2.207  (23.4%) | 0.817  (3.3%) |
| Attention | 1.968  (20.8%) | 13.139  (53.8%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **5.24 ms**,占 56%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`b200_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 2.69 ms(省 2.56 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **2.21 ms**,占 23%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`b200_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 1.13 ms(省 1.08 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **1.97 ms**,占 21%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 0.13 ms(省 1.84 ms),TPOT 放松后 max batch 才能拉大。

> ⚠️ **`h20` 上 OOM**,另一个系统装得下 —— 通常源于 HBM 容量差异,对比表的 HBM 容量 行直接解释。


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **9.448 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.449 ms |
| TPOT(decode 平均每 token) | 9.448 ms |
| tokens/s/gpu | 105.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.052 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.886 ms |
| MFU(Σ sol_math / 每步实测) | 21.72% |
| MBU(Σ sol_mem / 每步实测)  | 83.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.27** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.244 | 55.5% | 7 |
| GEMM | 2.207 | 23.4% | 49 |
| Attention | 1.968 | 20.8% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.3% | 14 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **9.449** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**91**
- **全局 batch**(DP=1 × per-DP):**91**

### 在 max_bs=91 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 24.403 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 40.98 |
| **tokens/s/gpu(单卡吞吐)** | **3729.0** |
| tokens/s(整集群 / 单 decode worker) | 29832.0 |
| seq/s(请求速率) | 149.910 |
| seq/s/gpu | 18.7390 |

### 在 max_bs=91 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 95.88 |
| 激活 activations | 0.11 |
| NCCL / 其他       | 4.20 |
| **合计**          | **179.82** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=91 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=91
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
| 单 decode step 延时(= TPOT) | **24.403 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 24.403 ms |
| TPOT(decode 平均每 token) | 24.403 ms |
| tokens/s/gpu | 3729.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11.717 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.403 ms |
| MFU(Σ sol_math / 每步实测) | 48.02% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 95.88 |
| 激活 activations  | 0.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **179.82** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 13.139 | 53.8% | 24 |
| MoE 计算 | 9.131 | 37.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.238 | 5.1% | 16 |
| GEMM | 0.817 | 3.3% | 56 |
| Elementwise / Norm | 0.080 | 0.3% | 32 |
| **合计** | **24.403** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **9.448 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.449 ms |
| TPOT(decode 平均每 token) | 9.448 ms |
| tokens/s/gpu | 105.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.052 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.886 ms |
| MFU(Σ sol_math / 每步实测) | 21.72% |
| MBU(Σ sol_mem / 每步实测)  | 83.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.27** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.244 | 55.5% | 7 |
| GEMM | 2.207 | 23.4% | 49 |
| Attention | 1.968 | 20.8% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.3% | 14 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **9.449** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**193**
- **全局 batch**(DP=1 × per-DP):**193**

### 在 max_bs=193 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 40.645 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.60 |
| **tokens/s/gpu(单卡吞吐)** | **4748.5** |
| tokens/s(整集群 / 单 decode worker) | 37987.8 |
| seq/s(请求速率) | 190.894 |
| seq/s/gpu | 23.8620 |

### 在 max_bs=193 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 203.36 |
| 激活 activations | 0.23 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.41** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=193 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=193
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
| 单 decode step 延时(= TPOT) | **40.645 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.645 ms |
| TPOT(decode 平均每 token) | 40.645 ms |
| tokens/s/gpu | 4748.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 24.476 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 40.645 ms |
| MFU(Σ sol_math / 每步实测) | 60.22% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 203.36 |
| 激活 activations  | 0.23 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.41** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.794 | 68.4% | 24 |
| MoE 计算 | 9.202 | 22.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.625 | 6.5% | 16 |
| GEMM | 0.854 | 2.1% | 56 |
| Elementwise / Norm | 0.169 | 0.4% | 32 |
| **合计** | **40.645** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**151**
- **全局 batch**(DP=1 × per-DP):**151**

### 在 max_bs=151 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 42.456 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.55 |
| **tokens/s/gpu(单卡吞吐)** | **3556.6** |
| tokens/s(整集群 / 单 decode worker) | 227622.2 |
| seq/s(请求速率) | 1143.830 |
| seq/s/gpu | 17.8720 |

### 在 max_bs=151 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 159.11 |
| 激活 activations | 0.18 |
| NCCL / 其他       | 4.20 |
| **合计**          | **184.00** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=151 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=151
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
| 单 decode step 延时(= TPOT) | **42.456 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 42.457 ms |
| TPOT(decode 平均每 token) | 42.456 ms |
| tokens/s/gpu | 3556.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 17.499 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 42.457 ms |
| MFU(Σ sol_math / 每步实测) | 41.22% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 159.11 |
| 激活 activations  | 0.18 |
| NCCL / 其他        | 4.20 |
| **合计**           | **184.00** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 21.759 | 51.3% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 18.487 | 43.5% | 16 |
| MoE 计算 | 1.239 | 2.9% | 8 |
| GEMM | 0.839 | 2.0% | 56 |
| Elementwise / Norm | 0.132 | 0.3% | 32 |
| **合计** | **42.457** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**193**
- **全局 batch**(DP=1 × per-DP):**193**

### 在 max_bs=193 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 42.415 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.58 |
| **tokens/s/gpu(单卡吞吐)** | **4550.3** |
| tokens/s(整集群 / 单 decode worker) | 36402.0 |
| seq/s(请求速率) | 182.925 |
| seq/s/gpu | 22.8660 |

### 在 max_bs=193 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 203.36 |
| 激活 activations | 0.23 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.41** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=193 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=193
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
| 单 decode step 延时(= TPOT) | **42.415 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 42.416 ms |
| TPOT(decode 平均每 token) | 42.415 ms |
| tokens/s/gpu | 4550.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 22.220 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 42.416 ms |
| MFU(Σ sol_math / 每步实测) | 52.39% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 203.36 |
| 激活 activations  | 0.23 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.41** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.794 | 65.5% | 24 |
| MoE 计算 | 9.202 | 21.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.396 | 10.4% | 16 |
| GEMM | 0.854 | 2.0% | 56 |
| Elementwise / Norm | 0.169 | 0.4% | 32 |
| **合计** | **42.416** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**17**
- **全局 batch**(DP=1 × per-DP):**17**

### 在 max_bs=17 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.510 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.20 |
| **tokens/s/gpu(单卡吞吐)** | **343.4** |
| tokens/s(整集群 / 单 decode worker) | 2746.9 |
| seq/s(请求速率) | 13.804 |
| seq/s/gpu | 1.7250 |

### 在 max_bs=17 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 137.91 |
| KV cache         | 17.91 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **160.13** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=17 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=17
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
| 单 decode step 延时(= TPOT) | **49.510 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.510 ms |
| TPOT(decode 平均每 token) | 49.510 ms |
| tokens/s/gpu | 343.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 25.428 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.353 ms |
| MFU(Σ sol_math / 每步实测) | 51.36% |
| MBU(Σ sol_mem / 每步实测)  | 61.31% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 17.91 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **160.13** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 24.362 | 49.2% | 8 |
| Attention | 22.941 | 46.3% | 24 |
| GEMM | 1.720 | 3.5% | 56 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.465 | 0.9% | 16 |
| Elementwise / Norm | 0.022 | 0.0% | 32 |
| **合计** | **49.510** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `448000.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **9.679 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.679 ms |
| TPOT(decode 平均每 token) | 9.679 ms |
| tokens/s/gpu | 103.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.307 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.679 ms |
| MFU(Σ sol_math / 每步实测) | 3.17% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.27** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.418 | 66.3% | 7 |
| GEMM | 2.701 | 27.9% | 49 |
| Attention | 0.496 | 5.1% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.061 | 0.6% | 14 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **9.679** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `200,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **32.400 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 32.401 ms |
| TPOT(decode 平均每 token) | 32.400 ms |
| tokens/s/gpu | 30.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.919 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 32.401 ms |
| MFU(Σ sol_math / 每步实测) | 2.84% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.27** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 21.331 | 65.8% | 7 |
| GEMM | 8.977 | 27.7% | 49 |
| Attention | 1.648 | 5.1% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.437 | 1.3% | 14 |
| Elementwise / Norm | 0.007 | 0.0% | 28 |
| **合计** | **32.401** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **11.396 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.397 ms |
| TPOT(decode 平均每 token) | 11.396 ms |
| tokens/s/gpu | 87.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.692 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 11.382 ms |
| MFU(Σ sol_math / 每步实测) | 6.07% |
| MBU(Σ sol_mem / 每步实测)  | 99.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **84.98** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.719 | 59.0% | 7 |
| GEMM | 3.481 | 30.5% | 49 |
| Attention | 0.938 | 8.2% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.255 | 2.2% | 14 |
| Elementwise / Norm | 0.004 | 0.0% | 28 |
| **合计** | **11.397** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **9.645 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.645 ms |
| TPOT(decode 平均每 token) | 9.645 ms |
| tokens/s/gpu | 103.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.307 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.645 ms |
| MFU(Σ sol_math / 每步实测) | 3.18% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.27** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.418 | 66.5% | 7 |
| GEMM | 2.701 | 28.0% | 49 |
| Attention | 0.496 | 5.1% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.3% | 14 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **9.645** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**5**
- **全局 batch**(DP=1 × per-DP):**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.014 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.27 |
| **tokens/s/gpu(单卡吞吐)** | **106.4** |
| tokens/s(整集群 / 单 decode worker) | 850.8 |
| seq/s(请求速率) | 4.275 |
| seq/s/gpu | 0.5340 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 5.27 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **89.20** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=5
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
| 单 decode step 延时(= TPOT) | **47.014 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.014 ms |
| TPOT(decode 平均每 token) | 47.014 ms |
| tokens/s/gpu | 106.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.899 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 47.014 ms |
| MFU(Σ sol_math / 每步实测) | 6.17% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 5.27 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **89.20** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 37.867 | 80.5% | 8 |
| GEMM | 3.931 | 8.4% | 56 |
| Attention | 3.919 | 8.3% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.275 | 2.7% | 16 |
| Elementwise / Norm | 0.022 | 0.0% | 32 |
| **合计** | **47.014** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**179**
- **全局 batch**(DP=1 × per-DP):**179**

### 在 max_bs=179 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.962 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.02 |
| **tokens/s/gpu(单卡吞吐)** | **3582.7** |
| tokens/s(整集群 / 单 decode worker) | 229295.0 |
| seq/s(请求速率) | 1152.236 |
| seq/s/gpu | 18.0040 |

### 在 max_bs=179 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 188.61 |
| 激活 activations | 0.21 |
| NCCL / 其他       | 4.20 |
| **合计**          | **213.54** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=179 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=179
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
| 单 decode step 延时(= TPOT) | **49.962 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.962 ms |
| TPOT(decode 平均每 token) | 49.962 ms |
| tokens/s/gpu | 3582.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 20.411 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 49.962 ms |
| MFU(Σ sol_math / 每步实测) | 40.85% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 188.61 |
| 激活 activations  | 0.21 |
| NCCL / 其他        | 4.20 |
| **合计**           | **213.54** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 25.782 | 51.6% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 21.915 | 43.9% | 16 |
| MoE 计算 | 1.259 | 2.5% | 8 |
| GEMM | 0.849 | 1.7% | 56 |
| Elementwise / Norm | 0.157 | 0.3% | 32 |
| **合计** | **49.962** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **15.298 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.299 ms |
| TPOT(decode 平均每 token) | 15.298 ms |
| tokens/s/gpu | 65.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.056 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.157 ms |
| MFU(Σ sol_math / 每步实测) | 6.90% |
| MBU(Σ sol_mem / 每步实测)  | 99.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **84.98** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.999 | 58.8% | 7 |
| GEMM | 4.662 | 30.5% | 49 |
| Attention | 1.378 | 9.0% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.255 | 1.7% | 14 |
| Elementwise / Norm | 0.005 | 0.0% | 28 |
| **合计** | **15.299** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**31**
- **全局 batch**(DP=1 × per-DP):**31**

### 在 max_bs=31 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.827 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.07 |
| **tokens/s/gpu(单卡吞吐)** | **622.2** |
| tokens/s(整集群 / 单 decode worker) | 39818.0 |
| seq/s(请求速率) | 200.090 |
| seq/s/gpu | 3.1260 |

### 在 max_bs=31 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 32.66 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **57.48** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=31 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=31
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
| 单 decode step 延时(= TPOT) | **49.827 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.827 ms |
| TPOT(decode 平均每 token) | 49.827 ms |
| tokens/s/gpu | 622.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 36.583 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.188 ms |
| MFU(Σ sol_math / 每步实测) | 73.42% |
| MBU(Σ sol_mem / 每步实测)  | 60.59% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 32.66 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **57.48** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.699 | 69.6% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.539 | 17.1% | 16 |
| MoE 计算 | 3.850 | 7.7% | 8 |
| GEMM | 2.648 | 5.3% | 56 |
| Elementwise / Norm | 0.091 | 0.2% | 32 |
| **合计** | **49.827** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **32.400 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 32.401 ms |
| TPOT(decode 平均每 token) | 32.400 ms |
| tokens/s/gpu | 30.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.919 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 32.401 ms |
| MFU(Σ sol_math / 每步实测) | 2.84% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.27** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 21.331 | 65.8% | 7 |
| GEMM | 8.977 | 27.7% | 49 |
| Attention | 1.648 | 5.1% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.437 | 1.3% | 14 |
| Elementwise / Norm | 0.007 | 0.0% | 28 |
| **合计** | **32.401** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **6.777 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 6.777 ms |
| TPOT(decode 平均每 token) | 6.777 ms |
| tokens/s/gpu | 147.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.307 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.740 ms |
| MFU(Σ sol_math / 每步实测) | 4.53% |
| MBU(Σ sol_mem / 每步实测)  | 99.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.27** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 4.480 | 66.1% | 7 |
| GEMM | 1.885 | 27.8% | 49 |
| Attention | 0.383 | 5.7% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.4% | 14 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **6.777** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **12.552 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 12.553 ms |
| TPOT(decode 平均每 token) | 12.552 ms |
| tokens/s/gpu | 79.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.724 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.553 ms |
| MFU(Σ sol_math / 每步实测) | 5.77% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 147.18 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **152.53** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.559 | 60.2% | 7 |
| GEMM | 3.916 | 31.2% | 49 |
| Attention | 1.038 | 8.3% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.035 | 0.3% | 14 |
| Elementwise / Norm | 0.004 | 0.0% | 28 |
| **合计** | **12.553** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **37.780 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 37.781 ms |
| TPOT(decode 平均每 token) | 37.780 ms |
| tokens/s/gpu | 26.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.271 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.781 ms |
| MFU(Σ sol_math / 每步实测) | 3.36% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.27** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 24.886 | 65.9% | 7 |
| GEMM | 10.474 | 27.7% | 49 |
| Attention | 1.923 | 5.1% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.490 | 1.3% | 14 |
| Elementwise / Norm | 0.008 | 0.0% | 28 |
| **合计** | **37.781** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `25,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**52**
- **全局 batch**(DP=1 × per-DP):**52**

### 在 max_bs=52 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.146 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.35 |
| **tokens/s/gpu(单卡吞吐)** | **1058.1** |
| tokens/s(整集群 / 单 decode worker) | 67716.6 |
| seq/s(请求速率) | 340.284 |
| seq/s/gpu | 5.3170 |

### 在 max_bs=52 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 54.79 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.61** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=52 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=52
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
| 单 decode step 延时(= TPOT) | **49.146 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.147 ms |
| TPOT(decode 平均每 token) | 49.146 ms |
| tokens/s/gpu | 1058.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 39.335 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.639 ms |
| MFU(Σ sol_math / 每步实测) | 80.04% |
| MBU(Σ sol_mem / 每步实测)  | 60.31% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 54.79 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.61** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 37.237 | 75.8% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.162 | 14.6% | 16 |
| MoE 计算 | 2.753 | 5.6% | 8 |
| GEMM | 1.887 | 3.8% | 56 |
| Elementwise / Norm | 0.107 | 0.2% | 32 |
| **合计** | **49.147** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**56**
- **全局 batch**(DP=1 × per-DP):**56**

### 在 max_bs=56 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.495 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.20 |
| **tokens/s/gpu(单卡吞吐)** | **1131.4** |
| tokens/s(整集群 / 单 decode worker) | 72411.6 |
| seq/s(请求速率) | 363.878 |
| seq/s/gpu | 5.6860 |

### 在 max_bs=56 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 59.01 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **83.83** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=56 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=56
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
| 单 decode step 延时(= TPOT) | **49.495 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.495 ms |
| TPOT(decode 平均每 token) | 49.495 ms |
| tokens/s/gpu | 1131.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 39.094 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.561 ms |
| MFU(Σ sol_math / 每步实测) | 78.99% |
| MBU(Σ sol_mem / 每步实测)  | 63.76% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 59.01 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.83** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 37.017 | 74.8% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.713 | 15.6% | 16 |
| MoE 计算 | 2.759 | 5.6% | 8 |
| GEMM | 1.891 | 3.8% | 56 |
| Elementwise / Norm | 0.115 | 0.2% | 32 |
| **合计** | **49.495** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | b300_sxm | gb300 | h20_96gb | h20 | mi308x | rtx4090 | l20 | b200_sxm | h100_sxm | ascend_950pr | rtx_pro_6000 | h800_sxm | gb200 | rtx_pro_5000 | ppu_m530 | h200_sxm | rtx4090_48gb | ppu_m890l | rtx5090 | mi355x | ppu_m890p | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 288 GiB | 278 GiB | 96 GiB | 141 GiB | 192 GiB | 24 GiB | 48 GiB | 180 GiB | 80 GiB | 128 GiB | 96 GiB | 80 GiB | 185 GiB | 72 GiB | 64 GiB | 141 GiB | 48 GiB | 96 GiB | 32 GiB | 288 GiB | 144 GiB | gb300=0.96×, h20_96gb=0.33×, h20=0.49×, mi308x=0.67×, rtx4090=0.08×, l20=0.17×, b200_sxm=0.62×, h100_sxm=0.28×, ascend_950pr=0.44×, rtx_pro_6000=0.33×, h800_sxm=0.28×, gb200=0.64×, rtx_pro_5000=0.25×, ppu_m530=0.22×, h200_sxm=0.49×, rtx4090_48gb=0.17×, ppu_m890l=0.33×, rtx5090=0.11×, mi355x=1.00×, ppu_m890p=0.50× |
| HBM 带宽 | 8.0 TB/s | 8.0 TB/s | 4.1 TB/s | 4.1 TB/s | 5.3 TB/s | 1.0 TB/s | 0.9 TB/s | 8.0 TB/s | 3.4 TB/s | 1.6 TB/s | 1.6 TB/s | 3.4 TB/s | 8.0 TB/s | 1.3 TB/s | 2.4 TB/s | 4.8 TB/s | 1.0 TB/s | 3.4 TB/s | 1.8 TB/s | 8.0 TB/s | 3.4 TB/s | gb300=1.00×, h20_96gb=0.51×, h20=0.51×, mi308x=0.66×, rtx4090=0.13×, l20=0.11×, b200_sxm=1.00×, h100_sxm=0.42×, ascend_950pr=0.20×, rtx_pro_6000=0.20×, h800_sxm=0.42×, gb200=1.00×, rtx_pro_5000=0.17×, ppu_m530=0.30×, h200_sxm=0.60×, rtx4090_48gb=0.13×, ppu_m890l=0.42×, rtx5090=0.23×, mi355x=1.00×, ppu_m890p=0.42× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 148 TFLOPS | 148 TFLOPS | 203 TFLOPS | 330 TFLOPS | 239 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 425 TFLOPS | 468 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 274 TFLOPS | 246 TFLOPS | 989 TFLOPS | 330 TFLOPS | 383 TFLOPS | 419 TFLOPS | 2517 TFLOPS | 415 TFLOPS | gb300=1.11×, h20_96gb=0.07×, h20=0.07×, mi308x=0.09×, rtx4090=0.15×, l20=0.11×, b200_sxm=1.00×, h100_sxm=0.44×, ascend_950pr=0.19×, rtx_pro_6000=0.21×, h800_sxm=0.44×, gb200=1.11×, rtx_pro_5000=0.12×, ppu_m530=0.11×, h200_sxm=0.44×, rtx4090_48gb=0.15×, ppu_m890l=0.17×, rtx5090=0.19×, mi355x=1.12×, ppu_m890p=0.18× |
| FP8 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 296 TFLOPS | 296 TFLOPS | 406 TFLOPS | 661 TFLOPS | 478 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 1000 TFLOPS | 1979 TFLOPS | 5000 TFLOPS | 549 TFLOPS | 491 TFLOPS | 1978 TFLOPS | 661 TFLOPS | 766 TFLOPS | 838 TFLOPS | 5033 TFLOPS | 830 TFLOPS | gb300=1.11×, h20_96gb=0.07×, h20=0.07×, mi308x=0.09×, rtx4090=0.15×, l20=0.11×, b200_sxm=1.00×, h100_sxm=0.44×, ascend_950pr=0.18×, rtx_pro_6000=0.22×, h800_sxm=0.44×, gb200=1.11×, rtx_pro_5000=0.12×, ppu_m530=0.11×, h200_sxm=0.44×, rtx4090_48gb=0.15×, ppu_m890l=0.17×, rtx5090=0.19×, mi355x=1.12×, ppu_m890p=0.18× |
| FP4 TFLOPS | 13125 TFLOPS | 15000 TFLOPS | — | — | — | — | — | 9000 TFLOPS | — | 1600 TFLOPS | 2000 TFLOPS | — | 10000 TFLOPS | 1098 TFLOPS | 982 TFLOPS | — | — | 1532 TFLOPS | 1678 TFLOPS | 10066 TFLOPS | 1660 TFLOPS | gb300=1.14×, h20_96gb=—, h20=—, mi308x=—, rtx4090=—, l20=—, b200_sxm=0.69×, h100_sxm=—, ascend_950pr=0.12×, rtx_pro_6000=0.15×, h800_sxm=—, gb200=0.76×, rtx_pro_5000=0.08×, ppu_m530=0.07×, h200_sxm=—, rtx4090_48gb=—, ppu_m890l=0.12×, rtx5090=0.13×, mi355x=0.77×, ppu_m890p=0.13× |
| TDP | 1400 W | 1400 W | 500 W | 400 W | 650 W | 450 W | 275 W | 1000 W | 700 W | 600 W | 600 W | 700 W | 1200 W | 250 W | 450 W | 700 W | 450 W | 850 W | 575 W | 750 W | 1000 W | gb300=1.00×, h20_96gb=0.36×, h20=0.29×, mi308x=0.46×, rtx4090=0.32×, l20=0.20×, b200_sxm=0.71×, h100_sxm=0.50×, ascend_950pr=0.43×, rtx_pro_6000=0.43×, h800_sxm=0.50×, gb200=0.86×, rtx_pro_5000=0.18×, ppu_m530=0.32×, h200_sxm=0.50×, rtx4090_48gb=0.32×, ppu_m890l=0.61×, rtx5090=0.41×, mi355x=0.54×, ppu_m890p=0.71× |
| SM 架构版本 | 103 | 103 | 90 | 90 | 0 | 89 | 89 | 100 | 90 | 0 | 100 | 90 | 100 | 100 | 0 | 90 | 89 | 0 | 100 | 0 | 0 | — |
| 每节点 GPU 数 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 4 | 8 | 64 | 8 | 8 | 64 | 8 | 8 | 64 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 900 GB/s | 450 GB/s | 450 GB/s | 448 GB/s | 28 GB/s | 25 GB/s | 900 GB/s | 450 GB/s | 150 GB/s | 48 GB/s | 200 GB/s | 900 GB/s | 48 GB/s | 400 GB/s | 450 GB/s | 28 GB/s | 800 GB/s | 48 GB/s | 538 GB/s | 800 GB/s | gb300=1.00×, h20_96gb=0.50×, h20=0.50×, mi308x=0.50×, rtx4090=0.03×, l20=0.03×, b200_sxm=1.00×, h100_sxm=0.50×, ascend_950pr=0.17×, rtx_pro_6000=0.05×, h800_sxm=0.22×, gb200=1.00×, rtx_pro_5000=0.05×, ppu_m530=0.44×, h200_sxm=0.50×, rtx4090_48gb=0.03×, ppu_m890l=0.89×, rtx5090=0.05×, mi355x=0.60×, ppu_m890p=0.89× |
| 节点间单 GPU 带宽 | 100 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | gb300=9.00×, h20_96gb=0.50×, h20=0.50×, mi308x=0.50×, rtx4090=0.50×, l20=0.50×, b200_sxm=1.00×, h100_sxm=0.50×, ascend_950pr=0.50×, rtx_pro_6000=0.50×, h800_sxm=0.50×, gb200=9.00×, rtx_pro_5000=0.50×, ppu_m530=4.00×, h200_sxm=0.50×, rtx4090_48gb=0.50×, ppu_m890l=8.00×, rtx5090=0.50×, mi355x=0.50×, ppu_m890p=8.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | pcie | pcie | nvswitch | nvswitch | fullmesh | pcie | nvswitch | nvswitch | pcie | icn_switch | nvswitch | pcie | icn_switch | pcie | fullmesh | icn_switch | — |
| PCIe 带宽 | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | gb300=0.50×, h20_96gb=0.50×, h20=0.50×, mi308x=0.50×, rtx4090=0.25×, l20=0.25×, b200_sxm=1.00×, h100_sxm=0.50×, ascend_950pr=0.50×, rtx_pro_6000=0.50×, h800_sxm=0.50×, gb200=0.50×, rtx_pro_5000=0.50×, ppu_m530=1.00×, h200_sxm=0.50×, rtx4090_48gb=0.25×, ppu_m890l=1.00×, rtx5090=0.50×, mi355x=0.50×, ppu_m890p=1.00× |

## 端到端对比

| 指标 | b300_sxm | gb300 | h20_96gb | h20 | mi308x | rtx4090 | l20 | b200_sxm | h100_sxm | ascend_950pr | rtx_pro_6000 | h800_sxm | gb200 | rtx_pro_5000 | ppu_m530 | h200_sxm | rtx4090_48gb | ppu_m890l | rtx5090 | mi355x | ppu_m890p | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **97** | **117** | **1** | **1** | **8** | **1** | **1** | **45** | **1** | **1** | **4** | **1** | **76** | **1** | **17** | **1** | **1** | **28** | **1** | **97** | **31** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 776 | 7488 | 8 | 8 | 64 | 8 | 8 | 360 | 8 | 4 | 32 | 8 | 4864 | 8 | 1088 | 8 | 8 | 1792 | 8 | 776 | 1984 | — |
| 单 decode step 延时(= TPOT) | 38.991 ms | 49.786 ms | 11.285 ms | 11.285 ms | 47.847 ms | 33.516 ms | 39.081 ms | 23.403 ms | 9.980 ms | 13.255 ms | 41.275 ms | 10.014 ms | 33.034 ms | 16.289 ms | 49.129 ms | 7.052 ms | 33.516 ms | 48.487 ms | 12.045 ms | 39.881 ms | 49.785 ms | gb300=1.28×, h20_96gb=0.29×, h20=0.29×, mi308x=1.23×, rtx4090=0.86×, l20=1.00×, b200_sxm=0.60×, h100_sxm=0.26×, ascend_950pr=0.34×, rtx_pro_6000=1.06×, h800_sxm=0.26×, gb200=0.85×, rtx_pro_5000=0.42×, ppu_m530=1.26×, h200_sxm=0.18×, rtx4090_48gb=0.86×, ppu_m890l=1.24×, rtx5090=0.31×, mi355x=1.02×, ppu_m890p=1.28×  (越低越好) |
| tokens/s/gpu | 2487.726 | 2350.053 | 88.615 | 88.615 | 167.199 | 29.837 | 25.588 | 1922.808 | 100.196 | 75.442 | 96.910 | 99.856 | 2300.689 | 61.392 | 346.026 | 141.813 | 29.837 | 577.472 | 83.020 | 2432.215 | 622.675 | gb300=0.94×, h20_96gb=0.04×, h20=0.04×, mi308x=0.07×, rtx4090=0.01×, l20=0.01×, b200_sxm=0.77×, h100_sxm=0.04×, ascend_950pr=0.03×, rtx_pro_6000=0.04×, h800_sxm=0.04×, gb200=0.92×, rtx_pro_5000=0.02×, ppu_m530=0.14×, h200_sxm=0.06×, rtx4090_48gb=0.01×, ppu_m890l=0.23×, rtx5090=0.03×, mi355x=0.98×, ppu_m890p=0.25×  (越高越好) |
| Σ sol_math(SDK 口径) | 24.021 ms | 26.064 ms | 3.889 ms | 3.889 ms | 22.679 ms | 1.741 ms | 2.408 ms | 11.231 ms | 0.582 ms | 1.404 ms | 4.494 ms | 0.582 ms | 17.071 ms | 2.046 ms | 38.886 ms | 0.582 ms | 1.741 ms | 41.054 ms | 1.340 ms | 21.646 ms | 41.948 ms | gb300=1.09×, h20_96gb=0.16×, h20=0.16×, mi308x=0.94×, rtx4090=0.07×, l20=0.10×, b200_sxm=0.47×, h100_sxm=0.02×, ascend_950pr=0.06×, rtx_pro_6000=0.19×, h800_sxm=0.02×, gb200=0.71×, rtx_pro_5000=0.09×, ppu_m530=1.62×, h200_sxm=0.02×, rtx4090_48gb=0.07×, ppu_m890l=1.71×, rtx5090=0.06×, mi355x=0.90×, ppu_m890p=1.75×  (越低越好) |
| Σ sol_mem(SDK 口径) | 38.992 ms | 49.786 ms | 8.160 ms | 8.160 ms | 29.816 ms | 33.516 ms | 39.082 ms | 23.403 ms | 9.981 ms | 13.255 ms | 41.275 ms | 10.015 ms | 33.034 ms | 15.994 ms | 27.500 ms | 6.974 ms | 33.516 ms | 27.369 ms | 12.007 ms | 39.882 ms | 29.802 ms | gb300=1.28×, h20_96gb=0.21×, h20=0.21×, mi308x=0.76×, rtx4090=0.86×, l20=1.00×, b200_sxm=0.60×, h100_sxm=0.26×, ascend_950pr=0.34×, rtx_pro_6000=1.06×, h800_sxm=0.26×, gb200=0.85×, rtx_pro_5000=0.41×, ppu_m530=0.71×, h200_sxm=0.18×, rtx4090_48gb=0.86×, ppu_m890l=0.70×, rtx5090=0.31×, mi355x=1.02×, ppu_m890p=0.76×  (越低越好) |
| MFU | 61.61 % | 52.35 % | 34.46 % | 34.46 % | 47.40 % | 5.20 % | 6.16 % | 47.99 % | 5.83 % | 10.59 % | 10.89 % | 5.81 % | 51.68 % | 12.56 % | 79.15 % | 8.25 % | 5.20 % | 84.67 % | 11.13 % | 54.27 % | 84.26 % | gb300=0.85×, h20_96gb=0.56×, h20=0.56×, mi308x=0.77×, rtx4090=0.08×, l20=0.10×, b200_sxm=0.78×, h100_sxm=0.09×, ascend_950pr=0.17×, rtx_pro_6000=0.18×, h800_sxm=0.09×, gb200=0.84×, rtx_pro_5000=0.20×, ppu_m530=1.28×, h200_sxm=0.13×, rtx4090_48gb=0.08×, ppu_m890l=1.37×, rtx5090=0.18×, mi355x=0.88×, ppu_m890p=1.37×  (越高越好) |
| MBU | 100.00 % | 100.00 % | 72.30 % | 72.30 % | 62.32 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 98.19 % | 55.97 % | 98.90 % | 100.00 % | 56.45 % | 99.68 % | 100.00 % | 59.86 % | gb300=1.00×, h20_96gb=0.72×, h20=0.72×, mi308x=0.62×, rtx4090=1.00×, l20=1.00×, b200_sxm=1.00×, h100_sxm=1.00×, ascend_950pr=1.00×, rtx_pro_6000=1.00×, h800_sxm=1.00×, gb200=1.00×, rtx_pro_5000=0.98×, ppu_m530=0.56×, h200_sxm=0.99×, rtx4090_48gb=1.00×, ppu_m890l=0.56×, rtx5090=1.00×, mi355x=1.00×, ppu_m890p=0.60×  (越高越好) |
| 显存合计 / 容量 | 287.7 / 288 GiB (✅) | 270.7 / 278 GiB (✅) | 144.3 / 96 GiB (❌ OOM) | 144.3 / 141 GiB (❌ OOM) | 159.0 / 192 GiB (✅) | 144.3 / 24 GiB (❌ OOM) | 144.3 / 48 GiB (❌ OOM) | 178.5 / 180 GiB (✅) | 144.3 / 80 GiB (❌ OOM) | 153.6 / 128 GiB (❌ OOM) | 92.3 / 96 GiB (✅) | 144.3 / 80 GiB (❌ OOM) | 184.5 / 185 GiB (✅) | 86.0 / 72 GiB (❌ OOM) | 60.5 / 64 GiB (✅) | 144.3 / 141 GiB (❌ OOM) | 144.3 / 48 GiB (❌ OOM) | 83.6 / 96 GiB (✅) | 86.0 / 32 GiB (❌ OOM) | 287.7 / 288 GiB (✅) | 89.9 / 144 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | b300_sxm | gb300 | h20_96gb | h20 | mi308x | rtx4090 | l20 | b200_sxm | h100_sxm | ascend_950pr | rtx_pro_6000 | h800_sxm | gb200 | rtx_pro_5000 | ppu_m530 | h200_sxm | rtx4090_48gb | ppu_m890l | rtx5090 | mi355x | ppu_m890p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=97  TPOT=38.99ms  tok/s/gpu=2487.7 | max_bs=117  TPOT=49.79ms  tok/s/gpu=2350.1 | — | — | max_bs=8  TPOT=47.85ms  tok/s/gpu=167.2 | — | — | max_bs=45  TPOT=23.40ms  tok/s/gpu=1922.8 | — | — | max_bs=4  TPOT=41.27ms  tok/s/gpu=96.9 | — | max_bs=76  TPOT=33.03ms  tok/s/gpu=2300.7 | — | max_bs=17  TPOT=49.13ms  tok/s/gpu=346.0 | — | — | max_bs=28  TPOT=48.49ms  tok/s/gpu=577.5 | — | max_bs=97  TPOT=39.88ms  tok/s/gpu=2432.2 | max_bs=31  TPOT=49.78ms  tok/s/gpu=622.7 |

## 大类耗时对比

| 算子大类 | b300_sxm | gb300 | h20_96gb | h20 | mi308x | rtx4090 | l20 | b200_sxm | h100_sxm | ascend_950pr | rtx_pro_6000 | h800_sxm | gb200 | rtx_pro_5000 | ppu_m530 | h200_sxm | rtx4090_48gb | ppu_m890l | rtx5090 | mi355x | ppu_m890p | 差值(vs b300_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 27.633 ms | 33.318 ms | 3.805 ms | 3.805 ms | 21.560 ms | 2.764 ms | 3.224 ms | 12.854 ms | 0.832 ms | 1.741 ms | 6.016 ms | 0.832 ms | 21.665 ms | 2.368 ms | 37.949 ms | 0.658 ms | 2.764 ms | 39.994 ms | 1.587 ms | 27.633 ms | 40.865 ms | +5.684 ms | 1.21× |
| MoE 计算 | 9.135 ms | 1.216 ms | 5.244 ms | 5.244 ms | 24.345 ms | 21.331 ms | 24.886 ms | 9.098 ms | 6.418 ms | 7.559 ms | 30.293 ms | 6.418 ms | 1.187 ms | 8.999 ms | 3.818 ms | 4.480 ms | 21.331 ms | 2.713 ms | 6.719 ms | 9.135 ms | 2.718 ms | -7.919 ms | 0.13× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.320 ms | 14.324 ms | 0.027 ms | 0.027 ms | 0.219 ms | 0.437 ms | 0.490 ms | 0.612 ms | 0.027 ms | 0.035 ms | 1.020 ms | 0.061 ms | 9.305 ms | 0.255 ms | 4.683 ms | 0.027 ms | 0.437 ms | 3.857 ms | 0.255 ms | 2.209 ms | 4.270 ms | +13.005 ms | 10.86× |
| GEMM | 0.819 ms | 0.826 ms | 2.207 ms | 2.207 ms | 1.713 ms | 8.977 ms | 10.474 ms | 0.799 ms | 2.701 ms | 3.916 ms | 3.929 ms | 2.701 ms | 0.811 ms | 4.662 ms | 2.630 ms | 1.885 ms | 8.977 ms | 1.866 ms | 3.481 ms | 0.819 ms | 1.869 ms | +0.007 ms | 1.01× |
| Elementwise / Norm | 0.085 ms | 0.103 ms | 0.002 ms | 0.002 ms | 0.011 ms | 0.007 ms | 0.008 ms | 0.039 ms | 0.002 ms | 0.004 ms | 0.018 ms | 0.002 ms | 0.067 ms | 0.005 ms | 0.050 ms | 0.001 ms | 0.007 ms | 0.058 ms | 0.004 ms | 0.085 ms | 0.064 ms | +0.018 ms | 1.21× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`gb300` 单卡吞吐(tokens/s/gpu)= **2350.1**,`b300_sxm` = **2487.7**,后者高 **1.06×**。问:为什么 `gb300` 吞吐更低?

### 第一步:`gb300` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `gb300` 的 TPOT?

| 算子大类 | `gb300` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| Attention | 33.318  (66.9%) | 27.633  (70.9%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14.324  (28.8%) | 1.320  (3.4%) |
| MoE 计算 | 1.216  (2.4%) | 9.135  (23.4%) |
| GEMM | 0.826  (1.7%) | 0.819  (2.1%) |

### 第三步:根因 —— 哪个硬件轴让 `gb300` 受限?

- **Attention**(`gb300` 耗 **33.32 ms**,占 67%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `gb300` 此轴 = 8.000e+12,`b300_sxm` = 8.000e+12(差 **1.00×**)。  若 `gb300` 拥有 `b300_sxm` 的 mem_bw,这段延时会降到 ≈ 33.32 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`gb300` 耗 **14.32 ms**,占 29%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `gb300` 此轴 = 8.000e+12,`b300_sxm` = 8.000e+12(差 **1.00×**)。  若 `gb300` 拥有 `b300_sxm` 的 mem_bw,这段延时会降到 ≈ 14.32 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**97**
- **全局 batch**(DP=1 × per-DP):**97**

### 在 max_bs=97 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 38.991 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 25.65 |
| **tokens/s/gpu(单卡吞吐)** | **2487.7** |
| tokens/s(整集群 / 单 decode worker) | 19901.8 |
| seq/s(请求速率) | 100.009 |
| seq/s/gpu | 12.5010 |

### 在 max_bs=97 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 203.78 |
| 激活 activations | 0.11 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.72** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=97 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=97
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
| 单 decode step 延时(= TPOT) | **38.991 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 38.992 ms |
| TPOT(decode 平均每 token) | 38.991 ms |
| tokens/s/gpu | 2487.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 24.021 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.992 ms |
| MFU(Σ sol_math / 每步实测) | 61.61% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 203.78 |
| 激活 activations  | 0.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.72** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.633 | 70.9% | 24 |
| MoE 计算 | 9.135 | 23.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.320 | 3.4% | 16 |
| GEMM | 0.819 | 2.1% | 56 |
| Elementwise / Norm | 0.085 | 0.2% | 32 |
| **合计** | **38.992** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**117**
- **全局 batch**(DP=1 × per-DP):**117**

### 在 max_bs=117 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.786 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.09 |
| **tokens/s/gpu(单卡吞吐)** | **2350.1** |
| tokens/s(整集群 / 单 decode worker) | 150403.4 |
| seq/s(请求速率) | 755.796 |
| seq/s/gpu | 11.8090 |

### 在 max_bs=117 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 245.80 |
| 激活 activations | 0.14 |
| NCCL / 其他       | 4.20 |
| **合计**          | **270.65** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=117 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=117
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
| 单 decode step 延时(= TPOT) | **49.786 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.786 ms |
| TPOT(decode 平均每 token) | 49.786 ms |
| tokens/s/gpu | 2350.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 26.064 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 49.786 ms |
| MFU(Σ sol_math / 每步实测) | 52.35% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 245.80 |
| 激活 activations  | 0.14 |
| NCCL / 其他        | 4.20 |
| **合计**           | **270.65** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 33.318 | 66.9% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14.324 | 28.8% | 16 |
| MoE 计算 | 1.216 | 2.4% | 8 |
| GEMM | 0.826 | 1.7% | 56 |
| Elementwise / Norm | 0.103 | 0.2% | 32 |
| **合计** | **49.786** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **11.285 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.285 ms |
| TPOT(decode 平均每 token) | 11.285 ms |
| tokens/s/gpu | 88.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.889 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8.160 ms |
| MFU(Σ sol_math / 每步实测) | 34.46% |
| MBU(Σ sol_mem / 每步实测)  | 72.30% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **144.31** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.244 | 46.5% | 7 |
| Attention | 3.805 | 33.7% | 21 |
| GEMM | 2.207 | 19.6% | 49 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.2% | 14 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **11.285** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **11.285 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.285 ms |
| TPOT(decode 平均每 token) | 11.285 ms |
| tokens/s/gpu | 88.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.889 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8.160 ms |
| MFU(Σ sol_math / 每步实测) | 34.46% |
| MBU(Σ sol_mem / 每步实测)  | 72.30% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **144.31** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.244 | 46.5% | 7 |
| Attention | 3.805 | 33.7% | 21 |
| GEMM | 2.207 | 19.6% | 49 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.2% | 14 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **11.285** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**8**
- **全局 batch**(DP=1 × per-DP):**8**

### 在 max_bs=8 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.847 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.90 |
| **tokens/s/gpu(单卡吞吐)** | **167.2** |
| tokens/s(整集群 / 单 decode worker) | 1337.6 |
| seq/s(请求速率) | 6.722 |
| seq/s/gpu | 0.8400 |

### 在 max_bs=8 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 137.91 |
| KV cache         | 16.81 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **159.02** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=8 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=8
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
| 单 decode step 延时(= TPOT) | **47.847 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.847 ms |
| TPOT(decode 平均每 token) | 47.847 ms |
| tokens/s/gpu | 167.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 22.679 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.816 ms |
| MFU(Σ sol_math / 每步实测) | 47.40% |
| MBU(Σ sol_mem / 每步实测)  | 62.32% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 16.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **159.02** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 24.345 | 50.9% | 8 |
| Attention | 21.560 | 45.1% | 24 |
| GEMM | 1.713 | 3.6% | 56 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.219 | 0.5% | 16 |
| Elementwise / Norm | 0.011 | 0.0% | 32 |
| **合计** | **47.847** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `448000.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **33.516 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 33.516 ms |
| TPOT(decode 平均每 token) | 33.516 ms |
| tokens/s/gpu | 29.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.741 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.516 ms |
| MFU(Σ sol_math / 每步实测) | 5.20% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **144.31** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 21.331 | 63.6% | 7 |
| GEMM | 8.977 | 26.8% | 49 |
| Attention | 2.764 | 8.2% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.437 | 1.3% | 14 |
| Elementwise / Norm | 0.007 | 0.0% | 28 |
| **合计** | **33.516** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **39.081 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 39.082 ms |
| TPOT(decode 平均每 token) | 39.081 ms |
| tokens/s/gpu | 25.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.408 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 39.082 ms |
| MFU(Σ sol_math / 每步实测) | 6.16% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **144.31** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 24.886 | 63.7% | 7 |
| GEMM | 10.474 | 26.8% | 49 |
| Attention | 3.224 | 8.3% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.490 | 1.3% | 14 |
| Elementwise / Norm | 0.008 | 0.0% | 28 |
| **合计** | **39.082** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `25,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**45**
- **全局 batch**(DP=1 × per-DP):**45**

### 在 max_bs=45 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 23.403 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 42.73 |
| **tokens/s/gpu(单卡吞吐)** | **1922.8** |
| tokens/s(整集群 / 单 decode worker) | 15382.5 |
| seq/s(请求速率) | 77.299 |
| seq/s/gpu | 9.6620 |

### 在 max_bs=45 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 94.54 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **178.46** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=45 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=45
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
| 单 decode step 延时(= TPOT) | **23.403 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.403 ms |
| TPOT(decode 平均每 token) | 23.403 ms |
| tokens/s/gpu | 1922.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11.231 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.403 ms |
| MFU(Σ sol_math / 每步实测) | 47.99% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 94.54 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **178.46** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 12.854 | 54.9% | 24 |
| MoE 计算 | 9.098 | 38.9% | 8 |
| GEMM | 0.799 | 3.4% | 56 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.612 | 2.6% | 16 |
| Elementwise / Norm | 0.039 | 0.2% | 32 |
| **合计** | **23.403** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **9.980 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.981 ms |
| TPOT(decode 平均每 token) | 9.980 ms |
| tokens/s/gpu | 100.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.582 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.981 ms |
| MFU(Σ sol_math / 每步实测) | 5.83% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **144.31** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.418 | 64.3% | 7 |
| GEMM | 2.701 | 27.1% | 49 |
| Attention | 0.832 | 8.3% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.3% | 14 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **9.981** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **13.255 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 13.255 ms |
| TPOT(decode 平均每 token) | 13.255 ms |
| tokens/s/gpu | 75.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.404 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 13.255 ms |
| MFU(Σ sol_math / 每步实测) | 10.59% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 147.18 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **153.58** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.559 | 57.0% | 7 |
| GEMM | 3.916 | 29.5% | 49 |
| Attention | 1.741 | 13.1% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.035 | 0.3% | 14 |
| Elementwise / Norm | 0.004 | 0.0% | 28 |
| **合计** | **13.255** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**4**
- **全局 batch**(DP=1 × per-DP):**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 41.275 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.23 |
| **tokens/s/gpu(单卡吞吐)** | **96.9** |
| tokens/s(整集群 / 单 decode worker) | 775.3 |
| seq/s(请求速率) | 3.896 |
| seq/s/gpu | 0.4870 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 8.40 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **92.33** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=4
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
| 单 decode step 延时(= TPOT) | **41.275 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 41.275 ms |
| TPOT(decode 平均每 token) | 41.275 ms |
| tokens/s/gpu | 96.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.494 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 41.275 ms |
| MFU(Σ sol_math / 每步实测) | 10.89% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 8.40 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **92.33** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 30.293 | 73.4% | 8 |
| Attention | 6.016 | 14.6% | 24 |
| GEMM | 3.929 | 9.5% | 56 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.020 | 2.5% | 16 |
| Elementwise / Norm | 0.018 | 0.0% | 32 |
| **合计** | **41.275** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **10.014 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 10.015 ms |
| TPOT(decode 平均每 token) | 10.014 ms |
| tokens/s/gpu | 99.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.582 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.015 ms |
| MFU(Σ sol_math / 每步实测) | 5.81% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **144.31** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.418 | 64.1% | 7 |
| GEMM | 2.701 | 27.0% | 49 |
| Attention | 0.832 | 8.3% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.061 | 0.6% | 14 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **10.015** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `200,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**76**
- **全局 batch**(DP=1 × per-DP):**76**

### 在 max_bs=76 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 33.034 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 30.27 |
| **tokens/s/gpu(单卡吞吐)** | **2300.7** |
| tokens/s(整集群 / 单 decode worker) | 147244.1 |
| seq/s(请求速率) | 739.920 |
| seq/s/gpu | 11.5610 |

### 在 max_bs=76 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 159.66 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **184.48** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=76 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=76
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
| 单 decode step 延时(= TPOT) | **33.034 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 33.034 ms |
| TPOT(decode 平均每 token) | 33.034 ms |
| tokens/s/gpu | 2300.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 17.071 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.034 ms |
| MFU(Σ sol_math / 每步实测) | 51.68% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 159.66 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **184.48** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 21.665 | 65.6% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 9.305 | 28.2% | 16 |
| MoE 计算 | 1.187 | 3.6% | 8 |
| GEMM | 0.811 | 2.5% | 56 |
| Elementwise / Norm | 0.067 | 0.2% | 32 |
| **合计** | **33.034** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **16.289 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 16.289 ms |
| TPOT(decode 平均每 token) | 16.289 ms |
| tokens/s/gpu | 61.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.046 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.994 ms |
| MFU(Σ sol_math / 每步实测) | 12.56% |
| MBU(Σ sol_mem / 每步实测)  | 98.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **86.03** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.999 | 55.2% | 7 |
| GEMM | 4.662 | 28.6% | 49 |
| Attention | 2.368 | 14.5% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.255 | 1.6% | 14 |
| Elementwise / Norm | 0.005 | 0.0% | 28 |
| **合计** | **16.289** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**17**
- **全局 batch**(DP=1 × per-DP):**17**

### 在 max_bs=17 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.129 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.35 |
| **tokens/s/gpu(单卡吞吐)** | **346.0** |
| tokens/s(整集群 / 单 decode worker) | 22145.6 |
| seq/s(请求速率) | 111.285 |
| seq/s/gpu | 1.7390 |

### 在 max_bs=17 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 35.71 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **60.53** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=17 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=17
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
| 单 decode step 延时(= TPOT) | **49.129 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.130 ms |
| TPOT(decode 平均每 token) | 49.129 ms |
| tokens/s/gpu | 346.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 38.886 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 27.500 ms |
| MFU(Σ sol_math / 每步实测) | 79.15% |
| MBU(Σ sol_mem / 每步实测)  | 55.97% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 35.71 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **60.53** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 37.949 | 77.2% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.683 | 9.5% | 16 |
| MoE 计算 | 3.818 | 7.8% | 8 |
| GEMM | 2.630 | 5.4% | 56 |
| Elementwise / Norm | 0.050 | 0.1% | 32 |
| **合计** | **49.130** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **7.052 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 7.052 ms |
| TPOT(decode 平均每 token) | 7.052 ms |
| tokens/s/gpu | 141.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.582 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.974 ms |
| MFU(Σ sol_math / 每步实测) | 8.25% |
| MBU(Σ sol_mem / 每步实测)  | 98.90% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **144.31** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 4.480 | 63.5% | 7 |
| GEMM | 1.885 | 26.7% | 49 |
| Attention | 0.658 | 9.3% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.4% | 14 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **7.052** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **33.516 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 33.516 ms |
| TPOT(decode 平均每 token) | 33.516 ms |
| tokens/s/gpu | 29.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.741 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.516 ms |
| MFU(Σ sol_math / 每步实测) | 5.20% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **144.31** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 21.331 | 63.6% | 7 |
| GEMM | 8.977 | 26.8% | 49 |
| Attention | 2.764 | 8.2% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.437 | 1.3% | 14 |
| Elementwise / Norm | 0.007 | 0.0% | 28 |
| **合计** | **33.516** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**28**
- **全局 batch**(DP=1 × per-DP):**28**

### 在 max_bs=28 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.487 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.62 |
| **tokens/s/gpu(单卡吞吐)** | **577.5** |
| tokens/s(整集群 / 单 decode worker) | 36958.2 |
| seq/s(请求速率) | 185.719 |
| seq/s/gpu | 2.9020 |

### 在 max_bs=28 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 58.82 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **83.64** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=28 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=28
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
| 单 decode step 延时(= TPOT) | **48.487 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.488 ms |
| TPOT(decode 平均每 token) | 48.487 ms |
| tokens/s/gpu | 577.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 41.054 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 27.369 ms |
| MFU(Σ sol_math / 每步实测) | 84.67% |
| MBU(Σ sol_mem / 每步实测)  | 56.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 58.82 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.64** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 39.994 | 82.5% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.857 | 8.0% | 16 |
| MoE 计算 | 2.713 | 5.6% | 8 |
| GEMM | 1.866 | 3.8% | 56 |
| Elementwise / Norm | 0.058 | 0.1% | 32 |
| **合计** | **48.488** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **12.045 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 12.046 ms |
| TPOT(decode 平均每 token) | 12.045 ms |
| tokens/s/gpu | 83.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.340 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.007 ms |
| MFU(Σ sol_math / 每步实测) | 11.13% |
| MBU(Σ sol_mem / 每步实测)  | 99.68% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **86.03** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.719 | 55.8% | 7 |
| GEMM | 3.481 | 28.9% | 49 |
| Attention | 1.587 | 13.2% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.255 | 2.1% | 14 |
| Elementwise / Norm | 0.004 | 0.0% | 28 |
| **合计** | **12.046** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**97**
- **全局 batch**(DP=1 × per-DP):**97**

### 在 max_bs=97 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 39.881 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 25.07 |
| **tokens/s/gpu(单卡吞吐)** | **2432.2** |
| tokens/s(整集群 / 单 decode worker) | 19457.7 |
| seq/s(请求速率) | 97.777 |
| seq/s/gpu | 12.2220 |

### 在 max_bs=97 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 203.78 |
| 激活 activations | 0.11 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.72** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=97 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=97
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
| 单 decode step 延时(= TPOT) | **39.881 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 39.882 ms |
| TPOT(decode 平均每 token) | 39.881 ms |
| tokens/s/gpu | 2432.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 21.646 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 39.882 ms |
| MFU(Σ sol_math / 每步实测) | 54.27% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 203.78 |
| 激活 activations  | 0.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.72** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.633 | 69.3% | 24 |
| MoE 计算 | 9.135 | 22.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.209 | 5.5% | 16 |
| GEMM | 0.819 | 2.1% | 56 |
| Elementwise / Norm | 0.085 | 0.2% | 32 |
| **合计** | **39.882** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**31**
- **全局 batch**(DP=1 × per-DP):**31**

### 在 max_bs=31 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.785 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.09 |
| **tokens/s/gpu(单卡吞吐)** | **622.7** |
| tokens/s(整集群 / 单 decode worker) | 39851.2 |
| seq/s(请求速率) | 200.257 |
| seq/s/gpu | 3.1290 |

### 在 max_bs=31 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 65.13 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **89.94** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=31 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=31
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
| 单 decode step 延时(= TPOT) | **49.785 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.785 ms |
| TPOT(decode 平均每 token) | 49.785 ms |
| tokens/s/gpu | 622.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 41.948 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.802 ms |
| MFU(Σ sol_math / 每步实测) | 84.26% |
| MBU(Σ sol_mem / 每步实测)  | 59.86% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 65.13 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **89.94** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 40.865 | 82.1% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.270 | 8.6% | 16 |
| MoE 计算 | 2.718 | 5.5% | 8 |
| GEMM | 1.869 | 3.8% | 56 |
| Elementwise / Norm | 0.064 | 0.1% | 32 |
| **合计** | **49.785** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | b200_sxm | h20 | gb300 | gb200 | h20_96gb | h200_sxm | h100_sxm | ascend_950pr | h800_sxm | l20 | rtx4090_48gb | rtx5090 | b300_sxm | rtx_pro_6000 | ppu_m530 | mi308x | mi355x | ppu_m890l | rtx4090 | ppu_m890p | rtx_pro_5000 | 对比(vs b200_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 180 GiB | 141 GiB | 278 GiB | 185 GiB | 96 GiB | 141 GiB | 80 GiB | 128 GiB | 80 GiB | 48 GiB | 48 GiB | 32 GiB | 288 GiB | 96 GiB | 64 GiB | 192 GiB | 288 GiB | 96 GiB | 24 GiB | 144 GiB | 72 GiB | h20=0.78×, gb300=1.54×, gb200=1.03×, h20_96gb=0.53×, h200_sxm=0.78×, h100_sxm=0.44×, ascend_950pr=0.71×, h800_sxm=0.44×, l20=0.27×, rtx4090_48gb=0.27×, rtx5090=0.18×, b300_sxm=1.60×, rtx_pro_6000=0.53×, ppu_m530=0.36×, mi308x=1.07×, mi355x=1.60×, ppu_m890l=0.53×, rtx4090=0.13×, ppu_m890p=0.80×, rtx_pro_5000=0.40× |
| HBM 带宽 | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 4.1 TB/s | 4.8 TB/s | 3.4 TB/s | 1.6 TB/s | 3.4 TB/s | 0.9 TB/s | 1.0 TB/s | 1.8 TB/s | 8.0 TB/s | 1.6 TB/s | 2.4 TB/s | 5.3 TB/s | 8.0 TB/s | 3.4 TB/s | 1.0 TB/s | 3.4 TB/s | 1.3 TB/s | h20=0.51×, gb300=1.00×, gb200=1.00×, h20_96gb=0.51×, h200_sxm=0.60×, h100_sxm=0.42×, ascend_950pr=0.20×, h800_sxm=0.42×, l20=0.11×, rtx4090_48gb=0.13×, rtx5090=0.23×, b300_sxm=1.00×, rtx_pro_6000=0.20×, ppu_m530=0.30×, mi308x=0.66×, mi355x=1.00×, ppu_m890l=0.42×, rtx4090=0.13×, ppu_m890p=0.42×, rtx_pro_5000=0.17× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 148 TFLOPS | 989 TFLOPS | 989 TFLOPS | 425 TFLOPS | 989 TFLOPS | 239 TFLOPS | 330 TFLOPS | 419 TFLOPS | 2250 TFLOPS | 468 TFLOPS | 246 TFLOPS | 203 TFLOPS | 2517 TFLOPS | 383 TFLOPS | 330 TFLOPS | 415 TFLOPS | 274 TFLOPS | h20=0.07×, gb300=1.11×, gb200=1.11×, h20_96gb=0.07×, h200_sxm=0.44×, h100_sxm=0.44×, ascend_950pr=0.19×, h800_sxm=0.44×, l20=0.11×, rtx4090_48gb=0.15×, rtx5090=0.19×, b300_sxm=1.00×, rtx_pro_6000=0.21×, ppu_m530=0.11×, mi308x=0.09×, mi355x=1.12×, ppu_m890l=0.17×, rtx4090=0.15×, ppu_m890p=0.18×, rtx_pro_5000=0.12× |
| FP8 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 1979 TFLOPS | 478 TFLOPS | 661 TFLOPS | 838 TFLOPS | 4500 TFLOPS | 1000 TFLOPS | 491 TFLOPS | 406 TFLOPS | 5033 TFLOPS | 766 TFLOPS | 661 TFLOPS | 830 TFLOPS | 549 TFLOPS | h20=0.07×, gb300=1.11×, gb200=1.11×, h20_96gb=0.07×, h200_sxm=0.44×, h100_sxm=0.44×, ascend_950pr=0.18×, h800_sxm=0.44×, l20=0.11×, rtx4090_48gb=0.15×, rtx5090=0.19×, b300_sxm=1.00×, rtx_pro_6000=0.22×, ppu_m530=0.11×, mi308x=0.09×, mi355x=1.12×, ppu_m890l=0.17×, rtx4090=0.15×, ppu_m890p=0.18×, rtx_pro_5000=0.12× |
| FP4 TFLOPS | 9000 TFLOPS | — | 15000 TFLOPS | 10000 TFLOPS | — | — | — | 1600 TFLOPS | — | — | — | 1678 TFLOPS | 13125 TFLOPS | 2000 TFLOPS | 982 TFLOPS | — | 10066 TFLOPS | 1532 TFLOPS | — | 1660 TFLOPS | 1098 TFLOPS | h20=—, gb300=1.67×, gb200=1.11×, h20_96gb=—, h200_sxm=—, h100_sxm=—, ascend_950pr=0.18×, h800_sxm=—, l20=—, rtx4090_48gb=—, rtx5090=0.19×, b300_sxm=1.46×, rtx_pro_6000=0.22×, ppu_m530=0.11×, mi308x=—, mi355x=1.12×, ppu_m890l=0.17×, rtx4090=—, ppu_m890p=0.18×, rtx_pro_5000=0.12× |
| TDP | 1000 W | 400 W | 1400 W | 1200 W | 500 W | 700 W | 700 W | 600 W | 700 W | 275 W | 450 W | 575 W | 1400 W | 600 W | 450 W | 650 W | 750 W | 850 W | 450 W | 1000 W | 250 W | h20=0.40×, gb300=1.40×, gb200=1.20×, h20_96gb=0.50×, h200_sxm=0.70×, h100_sxm=0.70×, ascend_950pr=0.60×, h800_sxm=0.70×, l20=0.28×, rtx4090_48gb=0.45×, rtx5090=0.57×, b300_sxm=1.40×, rtx_pro_6000=0.60×, ppu_m530=0.45×, mi308x=0.65×, mi355x=0.75×, ppu_m890l=0.85×, rtx4090=0.45×, ppu_m890p=1.00×, rtx_pro_5000=0.25× |
| SM 架构版本 | 100 | 90 | 103 | 100 | 90 | 90 | 90 | 0 | 90 | 89 | 89 | 100 | 103 | 100 | 0 | 0 | 0 | 0 | 89 | 0 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 4 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 8 | 64 | 8 | 64 | 8 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 450 GB/s | 450 GB/s | 150 GB/s | 200 GB/s | 25 GB/s | 28 GB/s | 48 GB/s | 900 GB/s | 48 GB/s | 400 GB/s | 448 GB/s | 538 GB/s | 800 GB/s | 28 GB/s | 800 GB/s | 48 GB/s | h20=0.50×, gb300=1.00×, gb200=1.00×, h20_96gb=0.50×, h200_sxm=0.50×, h100_sxm=0.50×, ascend_950pr=0.17×, h800_sxm=0.22×, l20=0.03×, rtx4090_48gb=0.03×, rtx5090=0.05×, b300_sxm=1.00×, rtx_pro_6000=0.05×, ppu_m530=0.44×, mi308x=0.50×, mi355x=0.60×, ppu_m890l=0.89×, rtx4090=0.03×, ppu_m890p=0.89×, rtx_pro_5000=0.05× |
| 节点间单 GPU 带宽 | 100 GB/s | 50 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | h20=0.50×, gb300=9.00×, gb200=9.00×, h20_96gb=0.50×, h200_sxm=0.50×, h100_sxm=0.50×, ascend_950pr=0.50×, h800_sxm=0.50×, l20=0.50×, rtx4090_48gb=0.50×, rtx5090=0.50×, b300_sxm=1.00×, rtx_pro_6000=0.50×, ppu_m530=4.00×, mi308x=0.50×, mi355x=0.50×, ppu_m890l=8.00×, rtx4090=0.50×, ppu_m890p=8.00×, rtx_pro_5000=0.50× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | pcie | pcie | pcie | nvswitch | pcie | icn_switch | fullmesh | fullmesh | icn_switch | pcie | icn_switch | pcie | — |
| PCIe 带宽 | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | h20=0.50×, gb300=0.50×, gb200=0.50×, h20_96gb=0.50×, h200_sxm=0.50×, h100_sxm=0.50×, ascend_950pr=0.50×, h800_sxm=0.50×, l20=0.25×, rtx4090_48gb=0.25×, rtx5090=0.50×, b300_sxm=1.00×, rtx_pro_6000=0.50×, ppu_m530=1.00×, mi308x=0.50×, mi355x=0.50×, ppu_m890l=1.00×, rtx4090=0.25×, ppu_m890p=1.00×, rtx_pro_5000=0.50× |

## 端到端对比

| 指标 | b200_sxm | h20 | gb300 | gb200 | h20_96gb | h200_sxm | h100_sxm | ascend_950pr | h800_sxm | l20 | rtx4090_48gb | rtx5090 | b300_sxm | rtx_pro_6000 | ppu_m530 | mi308x | mi355x | ppu_m890l | rtx4090 | ppu_m890p | rtx_pro_5000 | 对比(vs b200_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **693** | **1** | **235** | **235** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **746** | **4** | **71** | **54** | **622** | **133** | **1** | **138** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 5544 | 8 | 15040 | 15040 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 5968 | 32 | 4544 | 432 | 4976 | 8512 | 8 | 8832 | 8 | — |
| 单 decode step 延时(= TPOT) | 47.761 ms | 12.917 ms | 49.993 ms | 49.993 ms | 12.917 ms | 11.286 ms | 14.805 ms | 18.035 ms | 14.850 ms | 48.646 ms | 42.393 ms | 16.835 ms | 49.954 ms | 48.816 ms | 49.843 ms | 49.968 ms | 49.972 ms | 49.733 ms | 42.393 ms | 49.790 ms | 21.331 ms | h20=0.27×, gb300=1.05×, gb200=1.05×, h20_96gb=0.27×, h200_sxm=0.24×, h100_sxm=0.31×, ascend_950pr=0.38×, h800_sxm=0.31×, l20=1.02×, rtx4090_48gb=0.89×, rtx5090=0.35×, b300_sxm=1.05×, rtx_pro_6000=1.02×, ppu_m530=1.04×, mi308x=1.05×, mi355x=1.05×, ppu_m890l=1.04×, rtx4090=0.89×, ppu_m890p=1.04×, rtx_pro_5000=0.45×  (越低越好) |
| tokens/s/gpu | 14509.785 | 77.415 | 4700.612 | 4700.612 | 77.415 | 88.602 | 67.544 | 55.449 | 67.338 | 20.557 | 23.589 | 59.400 | 14933.658 | 81.940 | 1424.467 | 1080.688 | 12446.891 | 2674.283 | 23.589 | 2771.663 | 46.880 | h20=0.01×, gb300=0.32×, gb200=0.32×, h20_96gb=0.01×, h200_sxm=0.01×, h100_sxm=0.00×, ascend_950pr=0.00×, h800_sxm=0.00×, l20=0.00×, rtx4090_48gb=0.00×, rtx5090=0.00×, b300_sxm=1.03×, rtx_pro_6000=0.01×, ppu_m530=0.10×, mi308x=0.07×, mi355x=0.86×, ppu_m890l=0.18×, rtx4090=0.00×, ppu_m890p=0.19×, rtx_pro_5000=0.00×  (越高越好) |
| Σ sol_math(SDK 口径) | 15.971 ms | 0.445 ms | 4.438 ms | 4.874 ms | 0.445 ms | 0.067 ms | 0.067 ms | 0.129 ms | 0.067 ms | 0.276 ms | 0.199 ms | 0.124 ms | 15.742 ms | 0.416 ms | 14.995 ms | 17.498 ms | 12.817 ms | 18.007 ms | 0.199 ms | 17.243 ms | 0.189 ms | h20=0.03×, gb300=0.28×, gb200=0.31×, h20_96gb=0.03×, h200_sxm=0.00×, h100_sxm=0.00×, ascend_950pr=0.01×, h800_sxm=0.00×, l20=0.02×, rtx4090_48gb=0.01×, rtx5090=0.01×, b300_sxm=0.99×, rtx_pro_6000=0.03×, ppu_m530=0.94×, mi308x=1.10×, mi355x=0.80×, ppu_m890l=1.13×, rtx4090=0.01×, ppu_m890p=1.08×, rtx_pro_5000=0.01×  (越低越好) |
| Σ sol_mem(SDK 口径) | 35.038 ms | 7.646 ms | 36.074 ms | 36.074 ms | 7.646 ms | 6.535 ms | 9.351 ms | 11.938 ms | 9.385 ms | 36.642 ms | 31.425 ms | 10.835 ms | 36.959 ms | 35.995 ms | 31.519 ms | 29.513 ms | 38.170 ms | 30.066 ms | 31.425 ms | 31.021 ms | 14.425 ms | h20=0.22×, gb300=1.03×, gb200=1.03×, h20_96gb=0.22×, h200_sxm=0.19×, h100_sxm=0.27×, ascend_950pr=0.34×, h800_sxm=0.27×, l20=1.05×, rtx4090_48gb=0.90×, rtx5090=0.31×, b300_sxm=1.05×, rtx_pro_6000=1.03×, ppu_m530=0.90×, mi308x=0.84×, mi355x=1.09×, ppu_m890l=0.86×, rtx4090=0.90×, ppu_m890p=0.89×, rtx_pro_5000=0.41×  (越低越好) |
| MFU | 33.44 % | 3.44 % | 8.88 % | 9.75 % | 3.44 % | 0.59 % | 0.45 % | 0.72 % | 0.45 % | 0.57 % | 0.47 % | 0.74 % | 31.51 % | 0.85 % | 30.08 % | 35.02 % | 25.65 % | 36.21 % | 0.47 % | 34.63 % | 0.89 % | h20=0.10×, gb300=0.27×, gb200=0.29×, h20_96gb=0.10×, h200_sxm=0.02×, h100_sxm=0.01×, ascend_950pr=0.02×, h800_sxm=0.01×, l20=0.02×, rtx4090_48gb=0.01×, rtx5090=0.02×, b300_sxm=0.94×, rtx_pro_6000=0.03×, ppu_m530=0.90×, mi308x=1.05×, mi355x=0.77×, ppu_m890l=1.08×, rtx4090=0.01×, ppu_m890p=1.04×, rtx_pro_5000=0.03×  (越高越好) |
| MBU | 73.36 % | 59.18 % | 72.16 % | 72.16 % | 59.18 % | 57.90 % | 63.16 % | 66.19 % | 63.20 % | 75.32 % | 74.13 % | 64.36 % | 73.98 % | 73.74 % | 63.23 % | 59.06 % | 76.38 % | 60.45 % | 74.13 % | 62.30 % | 67.62 % | h20=0.81×, gb300=0.98×, gb200=0.98×, h20_96gb=0.81×, h200_sxm=0.79×, h100_sxm=0.86×, ascend_950pr=0.90×, h800_sxm=0.86×, l20=1.03×, rtx4090_48gb=1.01×, rtx5090=0.88×, b300_sxm=1.01×, rtx_pro_6000=1.01×, ppu_m530=0.86×, mi308x=0.81×, mi355x=1.04×, ppu_m890l=0.82×, rtx4090=1.01×, ppu_m890p=0.85×, rtx_pro_5000=0.92×  (越高越好) |
| 显存合计 / 容量 | 179.9 / 180 GiB (✅) | 142.4 / 141 GiB (❌ OOM) | 57.3 / 278 GiB (✅) | 57.3 / 185 GiB (✅) | 142.4 / 96 GiB (❌ OOM) | 142.4 / 141 GiB (❌ OOM) | 142.4 / 80 GiB (❌ OOM) | 151.6 / 128 GiB (❌ OOM) | 142.4 / 80 GiB (❌ OOM) | 142.4 / 48 GiB (❌ OOM) | 142.4 / 48 GiB (❌ OOM) | 84.1 / 32 GiB (❌ OOM) | 187.2 / 288 GiB (✅) | 84.5 / 96 GiB (✅) | 34.6 / 64 GiB (✅) | 149.6 / 192 GiB (✅) | 170.0 / 288 GiB (✅) | 43.2 / 96 GiB (✅) | 142.4 / 24 GiB (❌ OOM) | 43.8 / 144 GiB (✅) | 84.1 / 72 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | b200_sxm | h20 | gb300 | gb200 | h20_96gb | h200_sxm | h100_sxm | ascend_950pr | h800_sxm | l20 | rtx4090_48gb | rtx5090 | b300_sxm | rtx_pro_6000 | ppu_m530 | mi308x | mi355x | ppu_m890l | rtx4090 | ppu_m890p | rtx_pro_5000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=693  TPOT=47.76ms  tok/s/gpu=14509.8 | — | max_bs=235  TPOT=49.99ms  tok/s/gpu=4700.6 | max_bs=235  TPOT=49.99ms  tok/s/gpu=4700.6 | — | — | — | — | — | — | — | — | max_bs=746  TPOT=49.95ms  tok/s/gpu=14933.7 | max_bs=4  TPOT=48.82ms  tok/s/gpu=81.9 | max_bs=71  TPOT=49.84ms  tok/s/gpu=1424.5 | max_bs=54  TPOT=49.97ms  tok/s/gpu=1080.7 | max_bs=622  TPOT=49.97ms  tok/s/gpu=12446.9 | max_bs=133  TPOT=49.73ms  tok/s/gpu=2674.3 | — | max_bs=138  TPOT=49.79ms  tok/s/gpu=2771.7 | — |

## 大类耗时对比

| 算子大类 | b200_sxm | h20 | gb300 | gb200 | h20_96gb | h200_sxm | h100_sxm | ascend_950pr | h800_sxm | l20 | rtx4090_48gb | rtx5090 | b300_sxm | rtx_pro_6000 | ppu_m530 | mi308x | mi355x | ppu_m890l | rtx4090 | ppu_m890p | rtx_pro_5000 | 差值(vs b200_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12.569 ms | 0.646 ms | 38.361 ms | 38.361 ms | 0.646 ms | 0.646 ms | 0.646 ms | 0.652 ms | 0.692 ms | 1.562 ms | 1.460 ms | 1.106 ms | 13.531 ms | 2.594 ms | 26.077 ms | 2.400 ms | 17.189 ms | 24.425 ms | 1.460 ms | 25.343 ms | 1.106 ms | -11.923 ms | 0.05× |
| MoE 计算 | 11.942 ms | 6.555 ms | 1.928 ms | 1.928 ms | 6.555 ms | 5.599 ms | 8.023 ms | 9.449 ms | 8.023 ms | 31.108 ms | 26.664 ms | 8.399 ms | 11.989 ms | 37.867 ms | 4.930 ms | 30.540 ms | 11.880 ms | 4.664 ms | 26.664 ms | 4.467 ms | 11.249 ms | -5.387 ms | 0.55× |
| Attention | 18.622 ms | 1.366 ms | 6.771 ms | 6.771 ms | 1.366 ms | 1.094 ms | 1.168 ms | 1.444 ms | 1.168 ms | 1.895 ms | 1.755 ms | 1.386 ms | 19.993 ms | 1.834 ms | 13.617 ms | 12.343 ms | 16.785 ms | 16.119 ms | 1.755 ms | 15.489 ms | 1.554 ms | -17.255 ms | 0.07× |
| GEMM | 3.501 ms | 3.979 ms | 2.308 ms | 2.308 ms | 3.979 ms | 3.577 ms | 4.597 ms | 6.115 ms | 4.597 ms | 13.702 ms | 12.137 ms | 5.571 ms | 3.257 ms | 6.131 ms | 4.591 ms | 4.228 ms | 3.070 ms | 3.815 ms | 12.137 ms | 3.768 ms | 7.047 ms | +0.478 ms | 1.14× |
| Elementwise / Norm | 1.128 ms | 0.371 ms | 0.626 ms | 0.626 ms | 0.371 ms | 0.371 ms | 0.372 ms | 0.374 ms | 0.372 ms | 0.379 ms | 0.378 ms | 0.374 ms | 1.186 ms | 0.391 ms | 0.628 ms | 0.458 ms | 1.050 ms | 0.712 ms | 0.378 ms | 0.725 ms | 0.376 ms | -0.757 ms | 0.33× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **77.4**,`b200_sxm` = **14509.8**,后者高 **187.43×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| MoE 计算 | 6.555  (50.7%) | 11.942  (25.0%) |
| GEMM | 3.979  (30.8%) | 3.501  (7.3%) |
| Attention | 1.366  (10.6%) | 18.622  (39.0%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646  (5.0%) | 12.569  (26.3%) |
| Elementwise / Norm | 0.371  (2.9%) | 1.128  (2.4%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **6.56 ms**,占 51%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 8.000e+12,`b200_sxm` = 4.100e+12(差 **0.51×**)。  若 `h20` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 12.79 ms(省 -6.24 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **3.98 ms**,占 31%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 8.000e+12,`b200_sxm` = 4.100e+12(差 **0.51×**)。  若 `h20` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 7.76 ms(省 -3.78 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **1.37 ms**,占 11%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 8.000e+12,`b200_sxm` = 4.100e+12(差 **0.51×**)。  若 `h20` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 2.67 ms(省 -1.30 ms),TPOT 放松后 max batch 才能拉大。

> ⚠️ **`h20` 上 OOM**,另一个系统装得下 —— 通常源于 HBM 容量差异,对比表的 HBM 容量 行直接解释。


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**693**
- **全局 batch**(DP=1 × per-DP):**693**

### 在 max_bs=693 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.761 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.94 |
| **tokens/s/gpu(单卡吞吐)** | **14509.8** |
| tokens/s(整集群 / 单 decode worker) | 116078.3 |
| seq/s(请求速率) | 583.308 |
| seq/s/gpu | 72.9130 |

### 在 max_bs=693 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 95.24 |
| 激活 activations | 0.81 |
| NCCL / 其他       | 4.20 |
| **合计**          | **179.88** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=693 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=693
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
| 单 decode step 延时(= TPOT) | **47.761 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.763 ms |
| TPOT(decode 平均每 token) | 47.761 ms |
| tokens/s/gpu | 14509.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15.971 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 35.038 ms |
| MFU(Σ sol_math / 每步实测) | 33.44% |
| MBU(Σ sol_mem / 每步实测)  | 73.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 95.24 |
| 激活 activations  | 0.81 |
| NCCL / 其他        | 4.20 |
| **合计**           | **179.88** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 18.622 | 39.0% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12.569 | 26.3% | 16 |
| MoE 计算 | 11.942 | 25.0% | 8 |
| GEMM | 3.501 | 7.3% | 56 |
| Elementwise / Norm | 1.128 | 2.4% | 32 |
| **合计** | **47.763** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.272796` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.539393` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.539393` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.245799` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **12.917 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 12.918 ms |
| TPOT(decode 平均每 token) | 12.917 ms |
| tokens/s/gpu | 77.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.445 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.646 ms |
| MFU(Σ sol_math / 每步实测) | 3.44% |
| MBU(Σ sol_mem / 每步实测)  | 59.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **142.35** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.555 | 50.7% | 7 |
| GEMM | 3.979 | 30.8% | 49 |
| Attention | 1.366 | 10.6% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 5.0% | 14 |
| Elementwise / Norm | 0.371 | 2.9% | 28 |
| **合计** | **12.918** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00116383` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0046351` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0046351` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**235**
- **全局 batch**(DP=1 × per-DP):**235**

### 在 max_bs=235 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.993 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **4700.6** |
| tokens/s(整集群 / 单 decode worker) | 300839.2 |
| seq/s(请求速率) | 1511.755 |
| seq/s/gpu | 23.6210 |

### 在 max_bs=235 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 32.30 |
| 激活 activations | 0.27 |
| NCCL / 其他       | 4.20 |
| **合计**          | **57.29** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=235 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=235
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
| 单 decode step 延时(= TPOT) | **49.993 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.994 ms |
| TPOT(decode 平均每 token) | 49.993 ms |
| tokens/s/gpu | 4700.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.438 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.074 ms |
| MFU(Σ sol_math / 每步实测) | 8.88% |
| MBU(Σ sol_mem / 每步实测)  | 72.16% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 32.30 |
| 激活 activations  | 0.27 |
| NCCL / 其他        | 4.20 |
| **合计**           | **57.29** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 38.361 | 76.7% | 16 |
| Attention | 6.771 | 13.5% | 24 |
| GEMM | 2.308 | 4.6% | 56 |
| MoE 计算 | 1.928 | 3.9% | 8 |
| Elementwise / Norm | 0.626 | 1.3% | 32 |
| **合计** | **49.994** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.119419` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.329928` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.329928` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.10459` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**235**
- **全局 batch**(DP=1 × per-DP):**235**

### 在 max_bs=235 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.993 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **4700.6** |
| tokens/s(整集群 / 单 decode worker) | 300839.2 |
| seq/s(请求速率) | 1511.755 |
| seq/s/gpu | 23.6210 |

### 在 max_bs=235 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 32.30 |
| 激活 activations | 0.27 |
| NCCL / 其他       | 4.20 |
| **合计**          | **57.29** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=235 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=235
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
| 单 decode step 延时(= TPOT) | **49.993 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.994 ms |
| TPOT(decode 平均每 token) | 49.993 ms |
| tokens/s/gpu | 4700.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.874 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.074 ms |
| MFU(Σ sol_math / 每步实测) | 9.75% |
| MBU(Σ sol_mem / 每步实测)  | 72.16% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 32.30 |
| 激活 activations  | 0.27 |
| NCCL / 其他        | 4.20 |
| **合计**           | **57.29** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 38.361 | 76.7% | 16 |
| Attention | 6.771 | 13.5% | 24 |
| GEMM | 2.308 | 4.6% | 56 |
| MoE 计算 | 1.928 | 3.9% | 8 |
| Elementwise / Norm | 0.626 | 1.3% | 32 |
| **合计** | **49.994** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.119419` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.329928` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.329928` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.10459` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **12.917 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 12.918 ms |
| TPOT(decode 平均每 token) | 12.917 ms |
| tokens/s/gpu | 77.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.445 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.646 ms |
| MFU(Σ sol_math / 每步实测) | 3.44% |
| MBU(Σ sol_mem / 每步实测)  | 59.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **142.35** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.555 | 50.7% | 7 |
| GEMM | 3.979 | 30.8% | 49 |
| Attention | 1.366 | 10.6% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 5.0% | 14 |
| Elementwise / Norm | 0.371 | 2.9% | 28 |
| **合计** | **12.918** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00116383` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0046351` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0046351` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **11.286 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.287 ms |
| TPOT(decode 平均每 token) | 11.286 ms |
| tokens/s/gpu | 88.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.067 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.535 ms |
| MFU(Σ sol_math / 每步实测) | 0.59% |
| MBU(Σ sol_mem / 每步实测)  | 57.90% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **142.35** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.599 | 49.6% | 7 |
| GEMM | 3.577 | 31.7% | 49 |
| Attention | 1.094 | 9.7% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 5.7% | 14 |
| Elementwise / Norm | 0.371 | 3.3% | 28 |
| **合计** | **11.287** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000994318` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0039625` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0039625` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000852424` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **14.805 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.805 ms |
| TPOT(decode 平均每 token) | 14.805 ms |
| tokens/s/gpu | 67.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.067 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.351 ms |
| MFU(Σ sol_math / 每步实测) | 0.45% |
| MBU(Σ sol_mem / 每步实测)  | 63.16% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **142.35** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.023 | 54.2% | 7 |
| GEMM | 4.597 | 31.0% | 49 |
| Attention | 1.168 | 7.9% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 4.4% | 14 |
| Elementwise / Norm | 0.372 | 2.5% | 28 |
| **合计** | **14.805** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00142393` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00566546` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00566546` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **18.035 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 18.035 ms |
| TPOT(decode 平均每 token) | 18.035 ms |
| tokens/s/gpu | 55.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.129 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 11.938 ms |
| MFU(Σ sol_math / 每步实测) | 0.72% |
| MBU(Σ sol_mem / 每步实测)  | 66.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 147.18 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.62** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 9.449 | 52.4% | 7 |
| GEMM | 6.115 | 33.9% | 49 |
| Attention | 1.444 | 8.0% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.652 | 3.6% | 14 |
| Elementwise / Norm | 0.374 | 2.1% | 28 |
| **合计** | **18.035** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00297556` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0117709` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0117709` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00255183` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **14.850 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.851 ms |
| TPOT(decode 平均每 token) | 14.850 ms |
| tokens/s/gpu | 67.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.067 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.385 ms |
| MFU(Σ sol_math / 每步实测) | 0.45% |
| MBU(Σ sol_mem / 每步实测)  | 63.20% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **142.35** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.023 | 54.0% | 7 |
| GEMM | 4.597 | 31.0% | 49 |
| Attention | 1.168 | 7.9% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.692 | 4.7% | 14 |
| Elementwise / Norm | 0.372 | 2.5% | 28 |
| **合计** | **14.851** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `200,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00142393` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00566546` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00566546` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **48.646 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.646 ms |
| TPOT(decode 平均每 token) | 48.646 ms |
| tokens/s/gpu | 20.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.276 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.642 ms |
| MFU(Σ sol_math / 每步实测) | 0.57% |
| MBU(Σ sol_mem / 每步实测)  | 75.32% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **142.35** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 31.108 | 63.9% | 7 |
| GEMM | 13.702 | 28.2% | 49 |
| Attention | 1.895 | 3.9% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.562 | 3.2% | 14 |
| Elementwise / Norm | 0.379 | 0.8% | 28 |
| **合计** | **48.646** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `25,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00549289` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0215281` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0215281` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **42.393 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 42.394 ms |
| TPOT(decode 平均每 token) | 42.393 ms |
| tokens/s/gpu | 23.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.199 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.425 ms |
| MFU(Σ sol_math / 每步实测) | 0.47% |
| MBU(Σ sol_mem / 每步实测)  | 74.13% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **142.35** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 26.664 | 62.9% | 7 |
| GEMM | 12.137 | 28.6% | 49 |
| Attention | 1.755 | 4.1% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.460 | 3.4% | 14 |
| Elementwise / Norm | 0.378 | 0.9% | 28 |
| **合计** | **42.394** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **16.835 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 16.835 ms |
| TPOT(decode 平均每 token) | 16.835 ms |
| tokens/s/gpu | 59.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.124 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.835 ms |
| MFU(Σ sol_math / 每步实测) | 0.74% |
| MBU(Σ sol_mem / 每步实测)  | 64.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **84.07** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.399 | 49.9% | 7 |
| GEMM | 5.571 | 33.1% | 49 |
| Attention | 1.386 | 8.2% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.106 | 6.6% | 14 |
| Elementwise / Norm | 0.374 | 2.2% | 28 |
| **合计** | **16.835** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00264603` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0104801` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0104801` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0022691` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**746**
- **全局 batch**(DP=1 × per-DP):**746**

### 在 max_bs=746 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.954 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.02 |
| **tokens/s/gpu(单卡吞吐)** | **14933.7** |
| tokens/s(整集群 / 单 decode worker) | 119469.3 |
| seq/s(请求速率) | 600.348 |
| seq/s/gpu | 75.0440 |

### 在 max_bs=746 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 102.53 |
| 激活 activations | 0.87 |
| NCCL / 其他       | 4.20 |
| **合计**          | **187.23** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=746 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=746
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
| 单 decode step 延时(= TPOT) | **49.954 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.956 ms |
| TPOT(decode 平均每 token) | 49.954 ms |
| tokens/s/gpu | 14933.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15.742 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.959 ms |
| MFU(Σ sol_math / 每步实测) | 31.51% |
| MBU(Σ sol_mem / 每步实测)  | 73.98% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 102.53 |
| 激活 activations  | 0.87 |
| NCCL / 其他        | 4.20 |
| **合计**           | **187.23** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19.993 | 40.0% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 13.531 | 27.1% | 16 |
| MoE 计算 | 11.989 | 24.0% | 8 |
| GEMM | 3.257 | 6.5% | 56 |
| Elementwise / Norm | 1.186 | 2.4% | 32 |
| **合计** | **49.956** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.286196` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.552173` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.552173` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.258523` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**4**
- **全局 batch**(DP=1 × per-DP):**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.816 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.48 |
| **tokens/s/gpu(单卡吞吐)** | **81.9** |
| tokens/s(整集群 / 单 decode worker) | 655.5 |
| seq/s(请求速率) | 3.294 |
| seq/s/gpu | 0.4120 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 0.55 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **84.48** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=4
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
| 单 decode step 延时(= TPOT) | **48.816 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.816 ms |
| TPOT(decode 平均每 token) | 48.816 ms |
| tokens/s/gpu | 81.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.416 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 35.995 ms |
| MFU(Σ sol_math / 每步实测) | 0.85% |
| MBU(Σ sol_mem / 每步实测)  | 73.74% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 0.55 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **84.48** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 37.867 | 77.6% | 8 |
| GEMM | 6.131 | 12.6% | 56 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.594 | 5.3% | 16 |
| Attention | 1.834 | 3.8% | 24 |
| Elementwise / Norm | 0.391 | 0.8% | 32 |
| **合计** | **48.816** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0117927` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.045173` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.045173` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0101293` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**71**
- **全局 batch**(DP=1 × per-DP):**71**

### 在 max_bs=71 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.843 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.06 |
| **tokens/s/gpu(单卡吞吐)** | **1424.5** |
| tokens/s(整集群 / 单 decode worker) | 91165.9 |
| seq/s(请求速率) | 458.120 |
| seq/s/gpu | 7.1580 |

### 在 max_bs=71 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 9.76 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **34.58** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=71 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=71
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
| 单 decode step 延时(= TPOT) | **49.843 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.845 ms |
| TPOT(decode 平均每 token) | 49.843 ms |
| tokens/s/gpu | 1424.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 14.995 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.519 ms |
| MFU(Σ sol_math / 每步实测) | 30.08% |
| MBU(Σ sol_mem / 每步实测)  | 63.23% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 9.76 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **34.58** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 26.077 | 52.3% | 16 |
| Attention | 13.617 | 27.3% | 24 |
| MoE 计算 | 4.930 | 9.9% | 8 |
| GEMM | 4.591 | 9.2% | 56 |
| Elementwise / Norm | 0.628 | 1.3% | 32 |
| **合计** | **49.845** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.120139` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.331299` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.331299` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.105234` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**54**
- **全局 batch**(DP=1 × per-DP):**54**

### 在 max_bs=54 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.968 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.01 |
| **tokens/s/gpu(单卡吞吐)** | **1080.7** |
| tokens/s(整集群 / 单 decode worker) | 8645.5 |
| seq/s(请求速率) | 43.445 |
| seq/s/gpu | 5.4310 |

### 在 max_bs=54 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 137.91 |
| KV cache         | 7.42 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **149.64** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=54 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=54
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
| 单 decode step 延时(= TPOT) | **49.968 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.969 ms |
| TPOT(decode 平均每 token) | 49.968 ms |
| tokens/s/gpu | 1080.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 17.498 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.513 ms |
| MFU(Σ sol_math / 每步实测) | 35.02% |
| MBU(Σ sol_mem / 每步实测)  | 59.06% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 7.42 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **149.64** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 30.540 | 61.1% | 8 |
| Attention | 12.343 | 24.7% | 24 |
| GEMM | 4.228 | 8.5% | 56 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.400 | 4.8% | 16 |
| Elementwise / Norm | 0.458 | 0.9% | 32 |
| **合计** | **49.969** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `448000.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0458951` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.156624` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.156624` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0396637` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**622**
- **全局 batch**(DP=1 × per-DP):**622**

### 在 max_bs=622 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.972 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.01 |
| **tokens/s/gpu(单卡吞吐)** | **12446.9** |
| tokens/s(整集群 / 单 decode worker) | 99575.1 |
| seq/s(请求速率) | 500.378 |
| seq/s/gpu | 62.5470 |

### 在 max_bs=622 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 85.49 |
| 激活 activations | 0.73 |
| NCCL / 其他       | 4.20 |
| **合计**          | **170.04** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=622 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=622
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
| 单 decode step 延时(= TPOT) | **49.972 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.974 ms |
| TPOT(decode 平均每 token) | 49.972 ms |
| tokens/s/gpu | 12446.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12.817 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.170 ms |
| MFU(Σ sol_math / 每步实测) | 25.65% |
| MBU(Σ sol_mem / 每步实测)  | 76.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 85.49 |
| 激活 activations  | 0.73 |
| NCCL / 其他        | 4.20 |
| **合计**           | **170.04** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 17.189 | 34.4% | 16 |
| Attention | 16.785 | 33.6% | 24 |
| MoE 计算 | 11.880 | 23.8% | 8 |
| GEMM | 3.070 | 6.1% | 56 |
| Elementwise / Norm | 1.050 | 2.1% | 32 |
| **合计** | **49.974** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.253711` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.520055` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.520055` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.227787` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**133**
- **全局 batch**(DP=1 × per-DP):**133**

### 在 max_bs=133 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.733 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.11 |
| **tokens/s/gpu(单卡吞吐)** | **2674.3** |
| tokens/s(整集群 / 单 decode worker) | 171154.1 |
| seq/s(请求速率) | 860.071 |
| seq/s/gpu | 13.4390 |

### 在 max_bs=133 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 18.28 |
| 激活 activations | 0.16 |
| NCCL / 其他       | 4.20 |
| **合计**          | **43.15** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=133 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=133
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
| 单 decode step 延时(= TPOT) | **49.733 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.735 ms |
| TPOT(decode 平均每 token) | 49.733 ms |
| tokens/s/gpu | 2674.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 18.007 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.066 ms |
| MFU(Σ sol_math / 每步实测) | 36.21% |
| MBU(Σ sol_mem / 每步实测)  | 60.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 18.28 |
| 激活 activations  | 0.16 |
| NCCL / 其他        | 4.20 |
| **合计**           | **43.15** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 24.425 | 49.1% | 16 |
| Attention | 16.119 | 32.4% | 24 |
| MoE 计算 | 4.664 | 9.4% | 8 |
| GEMM | 3.815 | 7.7% | 56 |
| Elementwise / Norm | 0.712 | 1.4% | 32 |
| **合计** | **49.735** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.151525` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.386489` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.386489` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.13349` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **42.393 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 42.394 ms |
| TPOT(decode 平均每 token) | 42.393 ms |
| tokens/s/gpu | 23.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.199 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.425 ms |
| MFU(Σ sol_math / 每步实测) | 0.47% |
| MBU(Σ sol_mem / 每步实测)  | 74.13% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **142.35** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 26.664 | 62.9% | 7 |
| GEMM | 12.137 | 28.6% | 49 |
| Attention | 1.755 | 4.1% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.460 | 3.4% | 14 |
| Elementwise / Norm | 0.378 | 0.9% | 28 |
| **合计** | **42.394** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**138**
- **全局 batch**(DP=1 × per-DP):**138**

### 在 max_bs=138 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.790 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.09 |
| **tokens/s/gpu(单卡吞吐)** | **2771.7** |
| tokens/s(整集群 / 单 decode worker) | 177386.4 |
| seq/s(请求速率) | 891.389 |
| seq/s/gpu | 13.9280 |

### 在 max_bs=138 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 18.97 |
| 激活 activations | 0.16 |
| NCCL / 其他       | 4.20 |
| **合计**          | **43.85** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=138 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=138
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
| 单 decode step 延时(= TPOT) | **49.790 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.791 ms |
| TPOT(decode 平均每 token) | 49.790 ms |
| tokens/s/gpu | 2771.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 17.243 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.021 ms |
| MFU(Σ sol_math / 每步实测) | 34.63% |
| MBU(Σ sol_mem / 每步实测)  | 62.30% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 18.97 |
| 激活 activations  | 0.16 |
| NCCL / 其他        | 4.20 |
| **合计**           | **43.85** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 25.343 | 50.9% | 16 |
| Attention | 15.489 | 31.1% | 24 |
| MoE 计算 | 4.467 | 9.0% | 8 |
| GEMM | 3.768 | 7.6% | 56 |
| Elementwise / Norm | 0.725 | 1.5% | 32 |
| **合计** | **49.791** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.156109` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.393865` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.393865` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.137645` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **21.331 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 21.331 ms |
| TPOT(decode 平均每 token) | 21.331 ms |
| tokens/s/gpu | 46.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.189 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.425 ms |
| MFU(Σ sol_math / 每步实测) | 0.89% |
| MBU(Σ sol_mem / 每步实测)  | 67.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **84.07** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 11.249 | 52.7% | 7 |
| GEMM | 7.047 | 33.0% | 49 |
| Attention | 1.554 | 7.3% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.106 | 5.2% | 14 |
| Elementwise / Norm | 0.376 | 1.8% | 28 |
| **合计** | **21.331** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00353982` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0139738` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0139738` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00303605` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b200_sxm | h20_96gb | b300_sxm | gb200 | h200_sxm | ascend_950pr | gb300 | rtx_pro_6000 | h100_sxm | ppu_m890p | ppu_m890l | h800_sxm | mi308x | rtx5090 | l20 | mi355x | ppu_m530 | rtx4090 | rtx_pro_5000 | rtx4090_48gb | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 180 GiB | 96 GiB | 288 GiB | 185 GiB | 141 GiB | 128 GiB | 278 GiB | 96 GiB | 80 GiB | 144 GiB | 96 GiB | 80 GiB | 192 GiB | 32 GiB | 48 GiB | 288 GiB | 64 GiB | 24 GiB | 72 GiB | 48 GiB | b200_sxm=1.28×, h20_96gb=0.68×, b300_sxm=2.04×, gb200=1.31×, h200_sxm=1.00×, ascend_950pr=0.91×, gb300=1.97×, rtx_pro_6000=0.68×, h100_sxm=0.57×, ppu_m890p=1.02×, ppu_m890l=0.68×, h800_sxm=0.57×, mi308x=1.36×, rtx5090=0.23×, l20=0.34×, mi355x=2.04×, ppu_m530=0.45×, rtx4090=0.17×, rtx_pro_5000=0.51×, rtx4090_48gb=0.34× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 4.8 TB/s | 1.6 TB/s | 8.0 TB/s | 1.6 TB/s | 3.4 TB/s | 3.4 TB/s | 3.4 TB/s | 3.4 TB/s | 5.3 TB/s | 1.8 TB/s | 0.9 TB/s | 8.0 TB/s | 2.4 TB/s | 1.0 TB/s | 1.3 TB/s | 1.0 TB/s | b200_sxm=1.95×, h20_96gb=1.00×, b300_sxm=1.95×, gb200=1.95×, h200_sxm=1.17×, ascend_950pr=0.39×, gb300=1.95×, rtx_pro_6000=0.39×, h100_sxm=0.82×, ppu_m890p=0.83×, ppu_m890l=0.83×, h800_sxm=0.82×, mi308x=1.29×, rtx5090=0.44×, l20=0.21×, mi355x=1.95×, ppu_m530=0.59×, rtx4090=0.25×, rtx_pro_5000=0.33×, rtx4090_48gb=0.25× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 425 TFLOPS | 2500 TFLOPS | 468 TFLOPS | 989 TFLOPS | 415 TFLOPS | 383 TFLOPS | 989 TFLOPS | 203 TFLOPS | 419 TFLOPS | 239 TFLOPS | 2517 TFLOPS | 246 TFLOPS | 330 TFLOPS | 274 TFLOPS | 330 TFLOPS | b200_sxm=15.20×, h20_96gb=1.00×, b300_sxm=15.20×, gb200=16.89×, h200_sxm=6.68×, ascend_950pr=2.87×, gb300=16.89×, rtx_pro_6000=3.16×, h100_sxm=6.68×, ppu_m890p=2.80×, ppu_m890l=2.59×, h800_sxm=6.68×, mi308x=1.37×, rtx5090=2.83×, l20=1.61×, mi355x=17.00×, ppu_m530=1.66×, rtx4090=2.23×, rtx_pro_5000=1.85×, rtx4090_48gb=2.23× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 5000 TFLOPS | 1000 TFLOPS | 1978 TFLOPS | 830 TFLOPS | 766 TFLOPS | 1979 TFLOPS | 406 TFLOPS | 838 TFLOPS | 478 TFLOPS | 5033 TFLOPS | 491 TFLOPS | 661 TFLOPS | 549 TFLOPS | 661 TFLOPS | b200_sxm=15.20×, h20_96gb=1.00×, b300_sxm=15.20×, gb200=16.89×, h200_sxm=6.68×, ascend_950pr=2.70×, gb300=16.89×, rtx_pro_6000=3.38×, h100_sxm=6.68×, ppu_m890p=2.80×, ppu_m890l=2.59×, h800_sxm=6.69×, mi308x=1.37×, rtx5090=2.83×, l20=1.61×, mi355x=17.00×, ppu_m530=1.66×, rtx4090=2.23×, rtx_pro_5000=1.85×, rtx4090_48gb=2.23× |
| FP4 TFLOPS | — | 9000 TFLOPS | — | 13125 TFLOPS | 10000 TFLOPS | — | 1600 TFLOPS | 15000 TFLOPS | 2000 TFLOPS | — | 1660 TFLOPS | 1532 TFLOPS | — | — | 1678 TFLOPS | — | 10066 TFLOPS | 982 TFLOPS | — | 1098 TFLOPS | — | b200_sxm=—, h20_96gb=—, b300_sxm=—, gb200=—, h200_sxm=—, ascend_950pr=—, gb300=—, rtx_pro_6000=—, h100_sxm=—, ppu_m890p=—, ppu_m890l=—, h800_sxm=—, mi308x=—, rtx5090=—, l20=—, mi355x=—, ppu_m530=—, rtx4090=—, rtx_pro_5000=—, rtx4090_48gb=— |
| TDP | 400 W | 1000 W | 500 W | 1400 W | 1200 W | 700 W | 600 W | 1400 W | 600 W | 700 W | 1000 W | 850 W | 700 W | 650 W | 575 W | 275 W | 750 W | 450 W | 450 W | 250 W | 450 W | b200_sxm=2.50×, h20_96gb=1.25×, b300_sxm=3.50×, gb200=3.00×, h200_sxm=1.75×, ascend_950pr=1.50×, gb300=3.50×, rtx_pro_6000=1.50×, h100_sxm=1.75×, ppu_m890p=2.50×, ppu_m890l=2.12×, h800_sxm=1.75×, mi308x=1.62×, rtx5090=1.44×, l20=0.69×, mi355x=1.88×, ppu_m530=1.12×, rtx4090=1.12×, rtx_pro_5000=0.62×, rtx4090_48gb=1.12× |
| SM 架构版本 | 90 | 100 | 90 | 103 | 100 | 90 | 0 | 103 | 100 | 90 | 0 | 0 | 90 | 0 | 100 | 89 | 0 | 0 | 89 | 100 | 89 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | 4 | 8 | 8 | 64 | 64 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 150 GB/s | 900 GB/s | 48 GB/s | 450 GB/s | 800 GB/s | 800 GB/s | 200 GB/s | 448 GB/s | 48 GB/s | 25 GB/s | 538 GB/s | 400 GB/s | 28 GB/s | 48 GB/s | 28 GB/s | b200_sxm=2.00×, h20_96gb=1.00×, b300_sxm=2.00×, gb200=2.00×, h200_sxm=1.00×, ascend_950pr=0.33×, gb300=2.00×, rtx_pro_6000=0.11×, h100_sxm=1.00×, ppu_m890p=1.78×, ppu_m890l=1.78×, h800_sxm=0.44×, mi308x=1.00×, rtx5090=0.11×, l20=0.06×, mi355x=1.19×, ppu_m530=0.89×, rtx4090=0.06×, rtx_pro_5000=0.11×, rtx4090_48gb=0.06× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | b200_sxm=2.00×, h20_96gb=1.00×, b300_sxm=2.00×, gb200=18.00×, h200_sxm=1.00×, ascend_950pr=1.00×, gb300=18.00×, rtx_pro_6000=1.00×, h100_sxm=1.00×, ppu_m890p=16.00×, ppu_m890l=16.00×, h800_sxm=1.00×, mi308x=1.00×, rtx5090=1.00×, l20=1.00×, mi355x=1.00×, ppu_m530=8.00×, rtx4090=1.00×, rtx_pro_5000=1.00×, rtx4090_48gb=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | pcie | nvswitch | icn_switch | icn_switch | nvswitch | fullmesh | pcie | pcie | fullmesh | icn_switch | pcie | pcie | pcie | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | b200_sxm=2.00×, h20_96gb=1.00×, b300_sxm=2.00×, gb200=1.00×, h200_sxm=1.00×, ascend_950pr=1.00×, gb300=1.00×, rtx_pro_6000=1.00×, h100_sxm=1.00×, ppu_m890p=2.00×, ppu_m890l=2.00×, h800_sxm=1.00×, mi308x=1.00×, rtx5090=1.00×, l20=0.50×, mi355x=1.00×, ppu_m530=2.00×, rtx4090=0.50×, rtx_pro_5000=1.00×, rtx4090_48gb=0.50× |

## 端到端对比

| 指标 | h20 | b200_sxm | h20_96gb | b300_sxm | gb200 | h200_sxm | ascend_950pr | gb300 | rtx_pro_6000 | h100_sxm | ppu_m890p | ppu_m890l | h800_sxm | mi308x | rtx5090 | l20 | mi355x | ppu_m530 | rtx4090 | rtx_pro_5000 | rtx4090_48gb | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **91** | **1** | **173** | **130** | **1** | **1** | **130** | **3** | **1** | **41** | **38** | **1** | **8** | **1** | **1** | **165** | **22** | **1** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 728 | 8 | 1384 | 8320 | 8 | 4 | 8320 | 24 | 8 | 2624 | 2432 | 8 | 64 | 8 | 8 | 1320 | 1408 | 8 | 8 | 8 | — |
| 单 decode step 延时(= TPOT) | 14.926 ms | 33.416 ms | 14.926 ms | 49.830 ms | 49.864 ms | 11.587 ms | 18.803 ms | 49.864 ms | 41.026 ms | 15.172 ms | 49.526 ms | 49.096 ms | 15.218 ms | 49.219 ms | 17.537 ms | 50.069 ms | 49.796 ms | 49.300 ms | 43.613 ms | 22.414 ms | 43.613 ms | b200_sxm=2.24×, h20_96gb=1.00×, b300_sxm=3.34×, gb200=3.34×, h200_sxm=0.78×, ascend_950pr=1.26×, gb300=3.34×, rtx_pro_6000=2.75×, h100_sxm=1.02×, ppu_m890p=3.32×, ppu_m890l=3.29×, h800_sxm=1.02×, mi308x=3.30×, rtx5090=1.17×, l20=3.35×, mi355x=3.34×, ppu_m530=3.30×, rtx4090=2.92×, rtx_pro_5000=1.50×, rtx4090_48gb=2.92×  (越低越好) |
| tokens/s/gpu | 66.996 | 2723.223 | 66.996 | 3471.795 | 2607.076 | 86.303 | 53.182 | 2607.076 | 73.123 | 65.910 | 827.846 | 773.992 | 65.713 | 162.540 | 57.023 | 19.972 | 3313.535 | 446.243 | 22.929 | 44.615 | 22.929 | b200_sxm=40.65×, h20_96gb=1.00×, b300_sxm=51.82×, gb200=38.91×, h200_sxm=1.29×, ascend_950pr=0.79×, gb300=38.91×, rtx_pro_6000=1.09×, h100_sxm=0.98×, ppu_m890p=12.36×, ppu_m890l=11.55×, h800_sxm=0.98×, mi308x=2.43×, rtx5090=0.85×, l20=0.30×, mi355x=49.46×, ppu_m530=6.66×, rtx4090=0.34×, rtx_pro_5000=0.67×, rtx4090_48gb=0.34×  (越高越好) |
| Σ sol_math(SDK 口径) | 2.052 ms | 11.717 ms | 2.052 ms | 21.940 ms | 15.065 ms | 0.307 ms | 0.724 ms | 14.824 ms | 1.739 ms | 0.307 ms | 28.623 ms | 28.745 ms | 0.307 ms | 11.966 ms | 0.692 ms | 1.271 ms | 18.996 ms | 25.962 ms | 0.919 ms | 1.056 ms | 0.919 ms | b200_sxm=5.71×, h20_96gb=1.00×, b300_sxm=10.69×, gb200=7.34×, h200_sxm=0.15×, ascend_950pr=0.35×, gb300=7.22×, rtx_pro_6000=0.85×, h100_sxm=0.15×, ppu_m890p=13.95×, ppu_m890l=14.01×, h800_sxm=0.15×, mi308x=5.83×, rtx5090=0.34×, l20=0.62×, mi355x=9.26×, ppu_m530=12.65×, rtx4090=0.45×, rtx_pro_5000=0.51×, rtx4090_48gb=0.45×  (越低越好) |
| Σ sol_mem(SDK 口径) | 7.886 ms | 24.403 ms | 7.886 ms | 37.460 ms | 36.827 ms | 6.740 ms | 12.553 ms | 36.827 ms | 29.905 ms | 9.645 ms | 24.355 ms | 22.914 ms | 9.679 ms | 28.119 ms | 11.382 ms | 37.781 ms | 37.700 ms | 23.340 ms | 32.401 ms | 15.157 ms | 32.401 ms | b200_sxm=3.09×, h20_96gb=1.00×, b300_sxm=4.75×, gb200=4.67×, h200_sxm=0.85×, ascend_950pr=1.59×, gb300=4.67×, rtx_pro_6000=3.79×, h100_sxm=1.22×, ppu_m890p=3.09×, ppu_m890l=2.91×, h800_sxm=1.23×, mi308x=3.57×, rtx5090=1.44×, l20=4.79×, mi355x=4.78×, ppu_m530=2.96×, rtx4090=4.11×, rtx_pro_5000=1.92×, rtx4090_48gb=4.11×  (越低越好) |
| MFU | 13.75 % | 35.06 % | 13.75 % | 44.03 % | 30.21 % | 2.65 % | 3.85 % | 29.73 % | 4.24 % | 2.02 % | 57.79 % | 58.55 % | 2.02 % | 24.31 % | 3.94 % | 2.54 % | 38.15 % | 52.66 % | 2.11 % | 4.71 % | 2.11 % | b200_sxm=2.55×, h20_96gb=1.00×, b300_sxm=3.20×, gb200=2.20×, h200_sxm=0.19×, ascend_950pr=0.28×, gb300=2.16×, rtx_pro_6000=0.31×, h100_sxm=0.15×, ppu_m890p=4.20×, ppu_m890l=4.26×, h800_sxm=0.15×, mi308x=1.77×, rtx5090=0.29×, l20=0.18×, mi355x=2.77×, ppu_m530=3.83×, rtx4090=0.15×, rtx_pro_5000=0.34×, rtx4090_48gb=0.15×  (越高越好) |
| MBU | 52.83 % | 73.03 % | 52.83 % | 75.18 % | 73.85 % | 58.16 % | 66.76 % | 73.85 % | 72.89 % | 63.57 % | 49.18 % | 46.67 % | 63.60 % | 57.13 % | 64.90 % | 75.46 % | 75.71 % | 47.34 % | 74.29 % | 67.62 % | 74.29 % | b200_sxm=1.38×, h20_96gb=1.00×, b300_sxm=1.42×, gb200=1.40×, h200_sxm=1.10×, ascend_950pr=1.26×, gb300=1.40×, rtx_pro_6000=1.38×, h100_sxm=1.20×, ppu_m890p=0.93×, ppu_m890l=0.88×, h800_sxm=1.20×, mi308x=1.08×, rtx5090=1.23×, l20=1.43×, mi355x=1.43×, ppu_m530=0.90×, rtx4090=1.41×, rtx_pro_5000=1.28×, rtx4090_48gb=1.41×  (越高越好) |
| 显存合计 / 容量 | 143.3 / 141 GiB (❌ OOM) | 179.8 / 180 GiB (✅) | 143.3 / 96 GiB (❌ OOM) | 266.3 / 288 GiB (✅) | 161.8 / 185 GiB (✅) | 143.3 / 141 GiB (❌ OOM) | 152.5 / 128 GiB (❌ OOM) | 161.8 / 278 GiB (✅) | 87.1 / 96 GiB (✅) | 143.3 / 80 GiB (❌ OOM) | 68.0 / 144 GiB (✅) | 64.9 / 96 GiB (✅) | 143.3 / 80 GiB (❌ OOM) | 150.6 / 192 GiB (✅) | 85.0 / 32 GiB (❌ OOM) | 143.3 / 48 GiB (❌ OOM) | 257.9 / 288 GiB (✅) | 48.0 / 64 GiB (✅) | 143.3 / 24 GiB (❌ OOM) | 85.0 / 72 GiB (❌ OOM) | 143.3 / 48 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | h20 | b200_sxm | h20_96gb | b300_sxm | gb200 | h200_sxm | ascend_950pr | gb300 | rtx_pro_6000 | h100_sxm | ppu_m890p | ppu_m890l | h800_sxm | mi308x | rtx5090 | l20 | mi355x | ppu_m530 | rtx4090 | rtx_pro_5000 | rtx4090_48gb |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | — | max_bs=91  TPOT=33.42ms  tok/s/gpu=2723.2 | — | max_bs=173  TPOT=49.83ms  tok/s/gpu=3471.8 | max_bs=130  TPOT=49.86ms  tok/s/gpu=2607.1 | — | — | max_bs=130  TPOT=49.86ms  tok/s/gpu=2607.1 | max_bs=3  TPOT=41.03ms  tok/s/gpu=73.1 | — | max_bs=41  TPOT=49.53ms  tok/s/gpu=827.8 | max_bs=38  TPOT=49.10ms  tok/s/gpu=774.0 | — | max_bs=8  TPOT=49.22ms  tok/s/gpu=162.5 | — | — | max_bs=165  TPOT=49.80ms  tok/s/gpu=3313.5 | max_bs=22  TPOT=49.30ms  tok/s/gpu=446.2 | — | — | — |

## 大类耗时对比

| 算子大类 | h20 | b200_sxm | h20_96gb | b300_sxm | gb200 | h200_sxm | ascend_950pr | gb300 | rtx_pro_6000 | h100_sxm | ppu_m890p | ppu_m890l | h800_sxm | mi308x | rtx5090 | l20 | mi355x | ppu_m530 | rtx4090 | rtx_pro_5000 | rtx4090_48gb | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 3.375 ms | 17.033 ms | 3.375 ms | 31.760 ms | 24.037 ms | 1.394 ms | 2.213 ms | 24.037 ms | 4.015 ms | 1.535 ms | 34.537 ms | 34.675 ms | 1.535 ms | 14.168 ms | 2.087 ms | 3.319 ms | 30.323 ms | 31.469 ms | 2.975 ms | 2.637 ms | 2.975 ms | +13.658 ms | 5.05× |
| MoE 计算 | 6.555 ms | 11.413 ms | 6.555 ms | 11.485 ms | 1.836 ms | 5.599 ms | 9.449 ms | 1.836 ms | 28.400 ms | 8.023 ms | 3.418 ms | 3.412 ms | 8.023 ms | 30.432 ms | 8.399 ms | 31.108 ms | 11.478 ms | 4.787 ms | 26.664 ms | 11.249 ms | 26.664 ms | +4.858 ms | 1.74× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 ms | 2.261 ms | 0.646 ms | 3.748 ms | 21.221 ms | 0.646 ms | 0.652 ms | 21.221 ms | 2.098 ms | 0.646 ms | 7.529 ms | 6.978 ms | 0.692 ms | 0.875 ms | 1.106 ms | 1.562 ms | 5.170 ms | 8.080 ms | 1.460 ms | 1.106 ms | 1.460 ms | +1.614 ms | 3.50× |
| GEMM | 3.979 ms | 2.241 ms | 3.979 ms | 2.279 ms | 2.259 ms | 3.577 ms | 6.115 ms | 2.259 ms | 6.129 ms | 4.597 ms | 3.567 ms | 3.564 ms | 4.597 ms | 3.361 ms | 5.571 ms | 13.702 ms | 2.275 ms | 4.516 ms | 12.137 ms | 7.047 ms | 12.137 ms | -1.738 ms | 0.56× |
| Elementwise / Norm | 0.371 ms | 0.469 ms | 0.371 ms | 0.558 ms | 0.511 ms | 0.371 ms | 0.374 ms | 0.511 ms | 0.385 ms | 0.372 ms | 0.475 ms | 0.467 ms | 0.372 ms | 0.382 ms | 0.374 ms | 0.379 ms | 0.550 ms | 0.449 ms | 0.378 ms | 0.376 ms | 0.378 ms | +0.098 ms | 1.26× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **67.0**,`b200_sxm` = **2723.2**,后者高 **40.65×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| MoE 计算 | 6.555  (43.9%) | 11.413  (34.2%) |
| GEMM | 3.979  (26.7%) | 2.241  (6.7%) |
| Attention | 3.375  (22.6%) | 17.033  (51.0%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646  (4.3%) | 2.261  (6.8%) |
| Elementwise / Norm | 0.371  (2.5%) | 0.469  (1.4%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **6.56 ms**,占 44%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`b200_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 3.36 ms(省 3.20 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **3.98 ms**,占 27%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`b200_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 2.04 ms(省 1.94 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **3.38 ms**,占 23%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 0.22 ms(省 3.15 ms),TPOT 放松后 max batch 才能拉大。

> ⚠️ **`h20` 上 OOM**,另一个系统装得下 —— 通常源于 HBM 容量差异,对比表的 HBM 容量 行直接解释。


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **14.926 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.927 ms |
| TPOT(decode 平均每 token) | 14.926 ms |
| tokens/s/gpu | 67.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.052 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.886 ms |
| MFU(Σ sol_math / 每步实测) | 13.75% |
| MBU(Σ sol_mem / 每步实测)  | 52.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.27** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.555 | 43.9% | 7 |
| GEMM | 3.979 | 26.7% | 49 |
| Attention | 3.375 | 22.6% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 4.3% | 14 |
| Elementwise / Norm | 0.371 | 2.5% | 28 |
| **合计** | **14.927** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00116383` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0046351` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0046351` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**91**
- **全局 batch**(DP=1 × per-DP):**91**

### 在 max_bs=91 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 33.416 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 29.93 |
| **tokens/s/gpu(单卡吞吐)** | **2723.2** |
| tokens/s(整集群 / 单 decode worker) | 21785.8 |
| seq/s(请求速率) | 109.476 |
| seq/s/gpu | 13.6850 |

### 在 max_bs=91 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 95.88 |
| 激活 activations | 0.11 |
| NCCL / 其他       | 4.20 |
| **合计**          | **179.82** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=91 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=91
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
| 单 decode step 延时(= TPOT) | **33.416 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 33.417 ms |
| TPOT(decode 平均每 token) | 33.416 ms |
| tokens/s/gpu | 2723.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11.717 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.403 ms |
| MFU(Σ sol_math / 每步实测) | 35.06% |
| MBU(Σ sol_mem / 每步实测)  | 73.03% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 95.88 |
| 激活 activations  | 0.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **179.82** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17.033 | 51.0% | 24 |
| MoE 计算 | 11.413 | 34.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.261 | 6.8% | 16 |
| GEMM | 2.241 | 6.7% | 56 |
| Elementwise / Norm | 0.469 | 1.4% | 32 |
| **合计** | **33.417** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0508989` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.170964` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.170964` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0440278` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **14.926 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.927 ms |
| TPOT(decode 平均每 token) | 14.926 ms |
| tokens/s/gpu | 67.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.052 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.886 ms |
| MFU(Σ sol_math / 每步实测) | 13.75% |
| MBU(Σ sol_mem / 每步实测)  | 52.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.27** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.555 | 43.9% | 7 |
| GEMM | 3.979 | 26.7% | 49 |
| Attention | 3.375 | 22.6% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 4.3% | 14 |
| Elementwise / Norm | 0.371 | 2.5% | 28 |
| **合计** | **14.927** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00116383` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0046351` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0046351` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**173**
- **全局 batch**(DP=1 × per-DP):**173**

### 在 max_bs=173 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.830 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.07 |
| **tokens/s/gpu(单卡吞吐)** | **3471.8** |
| tokens/s(整集群 / 单 decode worker) | 27774.4 |
| seq/s(请求速率) | 139.570 |
| seq/s/gpu | 17.4460 |

### 在 max_bs=173 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 182.29 |
| 激活 activations | 0.20 |
| NCCL / 其他       | 4.20 |
| **合计**          | **266.32** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=173 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=173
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
| 单 decode step 延时(= TPOT) | **49.830 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.831 ms |
| TPOT(decode 平均每 token) | 49.830 ms |
| tokens/s/gpu | 3471.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 21.940 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.460 ms |
| MFU(Σ sol_math / 每步实测) | 44.03% |
| MBU(Σ sol_mem / 每步实测)  | 75.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 182.29 |
| 激活 activations  | 0.20 |
| NCCL / 其他        | 4.20 |
| **合计**           | **266.32** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 31.760 | 63.7% | 24 |
| MoE 计算 | 11.485 | 23.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.748 | 7.5% | 16 |
| GEMM | 2.279 | 4.6% | 56 |
| Elementwise / Norm | 0.558 | 1.1% | 32 |
| **合计** | **49.831** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0915171` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.272537` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.272537` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0797465` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**130**
- **全局 batch**(DP=1 × per-DP):**130**

### 在 max_bs=130 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.864 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.05 |
| **tokens/s/gpu(单卡吞吐)** | **2607.1** |
| tokens/s(整集群 / 单 decode worker) | 166852.9 |
| seq/s(请求速率) | 838.457 |
| seq/s/gpu | 13.1010 |

### 在 max_bs=130 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 136.98 |
| 激活 activations | 0.15 |
| NCCL / 其他       | 4.20 |
| **合计**          | **161.85** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=130 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=130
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
| 单 decode step 延时(= TPOT) | **49.864 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.865 ms |
| TPOT(decode 平均每 token) | 49.864 ms |
| tokens/s/gpu | 2607.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15.065 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.827 ms |
| MFU(Σ sol_math / 每步实测) | 30.21% |
| MBU(Σ sol_mem / 每步实测)  | 73.85% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 136.98 |
| 激活 activations  | 0.15 |
| NCCL / 其他        | 4.20 |
| **合计**           | **161.85** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 24.037 | 48.2% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 21.221 | 42.6% | 16 |
| GEMM | 2.259 | 4.5% | 56 |
| MoE 计算 | 1.836 | 3.7% | 8 |
| Elementwise / Norm | 0.511 | 1.0% | 32 |
| **合计** | **49.865** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0707827` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.223742` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.223742` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0614476` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **11.587 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.587 ms |
| TPOT(decode 平均每 token) | 11.587 ms |
| tokens/s/gpu | 86.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.307 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.740 ms |
| MFU(Σ sol_math / 每步实测) | 2.65% |
| MBU(Σ sol_mem / 每步实测)  | 58.16% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.27** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.599 | 48.3% | 7 |
| GEMM | 3.577 | 30.9% | 49 |
| Attention | 1.394 | 12.0% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 5.6% | 14 |
| Elementwise / Norm | 0.371 | 3.2% | 28 |
| **合计** | **11.587** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000994318` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0039625` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0039625` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000852424` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **18.803 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 18.804 ms |
| TPOT(decode 平均每 token) | 18.803 ms |
| tokens/s/gpu | 53.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.724 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.553 ms |
| MFU(Σ sol_math / 每步实测) | 3.85% |
| MBU(Σ sol_mem / 每步实测)  | 66.76% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 147.18 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **152.53** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 9.449 | 50.3% | 7 |
| GEMM | 6.115 | 32.5% | 49 |
| Attention | 2.213 | 11.8% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.652 | 3.5% | 14 |
| Elementwise / Norm | 0.374 | 2.0% | 28 |
| **合计** | **18.804** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00297556` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0117709` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0117709` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00255183` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**130**
- **全局 batch**(DP=1 × per-DP):**130**

### 在 max_bs=130 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.864 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.05 |
| **tokens/s/gpu(单卡吞吐)** | **2607.1** |
| tokens/s(整集群 / 单 decode worker) | 166852.9 |
| seq/s(请求速率) | 838.457 |
| seq/s/gpu | 13.1010 |

### 在 max_bs=130 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 136.98 |
| 激活 activations | 0.15 |
| NCCL / 其他       | 4.20 |
| **合计**          | **161.85** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=130 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=130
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
| 单 decode step 延时(= TPOT) | **49.864 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.865 ms |
| TPOT(decode 平均每 token) | 49.864 ms |
| tokens/s/gpu | 2607.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 14.824 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.827 ms |
| MFU(Σ sol_math / 每步实测) | 29.73% |
| MBU(Σ sol_mem / 每步实测)  | 73.85% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 136.98 |
| 激活 activations  | 0.15 |
| NCCL / 其他        | 4.20 |
| **合计**           | **161.85** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 24.037 | 48.2% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 21.221 | 42.6% | 16 |
| GEMM | 2.259 | 4.5% | 56 |
| MoE 计算 | 1.836 | 3.7% | 8 |
| Elementwise / Norm | 0.511 | 1.0% | 32 |
| **合计** | **49.865** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0707827` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.223742` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.223742` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0614476` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**3**
- **全局 batch**(DP=1 × per-DP):**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 41.026 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.37 |
| **tokens/s/gpu(单卡吞吐)** | **73.1** |
| tokens/s(整集群 / 单 decode worker) | 585.0 |
| seq/s(请求速率) | 2.940 |
| seq/s/gpu | 0.3670 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 3.16 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **87.09** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=3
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
| 单 decode step 延时(= TPOT) | **41.026 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 41.027 ms |
| TPOT(decode 平均每 token) | 41.026 ms |
| tokens/s/gpu | 73.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.739 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.905 ms |
| MFU(Σ sol_math / 每步实测) | 4.24% |
| MBU(Σ sol_mem / 每步实测)  | 72.89% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 3.16 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **87.09** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 28.400 | 69.2% | 8 |
| GEMM | 6.129 | 14.9% | 56 |
| Attention | 4.015 | 9.8% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.098 | 5.1% | 16 |
| Elementwise / Norm | 0.385 | 0.9% | 32 |
| **合计** | **41.027** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00887722` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0343649` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0343649` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00762113` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **15.172 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.172 ms |
| TPOT(decode 平均每 token) | 15.172 ms |
| tokens/s/gpu | 65.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.307 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.645 ms |
| MFU(Σ sol_math / 每步实测) | 2.02% |
| MBU(Σ sol_mem / 每步实测)  | 63.57% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.27** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.023 | 52.9% | 7 |
| GEMM | 4.597 | 30.3% | 49 |
| Attention | 1.535 | 10.1% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 4.3% | 14 |
| Elementwise / Norm | 0.372 | 2.4% | 28 |
| **合计** | **15.172** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00142393` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00566546` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00566546` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**41**
- **全局 batch**(DP=1 × per-DP):**41**

### 在 max_bs=41 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.526 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.19 |
| **tokens/s/gpu(单卡吞吐)** | **827.8** |
| tokens/s(整集群 / 单 decode worker) | 52982.1 |
| seq/s(请求速率) | 266.242 |
| seq/s/gpu | 4.1600 |

### 在 max_bs=41 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 43.20 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **68.02** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=41 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=41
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
| 单 decode step 延时(= TPOT) | **49.526 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.527 ms |
| TPOT(decode 平均每 token) | 49.526 ms |
| tokens/s/gpu | 827.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 28.623 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.355 ms |
| MFU(Σ sol_math / 每步实测) | 57.79% |
| MBU(Σ sol_mem / 每步实测)  | 49.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 43.20 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **68.02** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.537 | 69.7% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.529 | 15.2% | 16 |
| GEMM | 3.567 | 7.2% | 56 |
| MoE 计算 | 3.418 | 6.9% | 8 |
| Elementwise / Norm | 0.475 | 1.0% | 32 |
| **合计** | **49.527** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0537532` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.178942` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.178942` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0465207` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**38**
- **全局 batch**(DP=1 × per-DP):**38**

### 在 max_bs=38 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.096 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.37 |
| **tokens/s/gpu(单卡吞吐)** | **774.0** |
| tokens/s(整集群 / 单 decode worker) | 49535.5 |
| seq/s(请求速率) | 248.922 |
| seq/s/gpu | 3.8890 |

### 在 max_bs=38 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 40.04 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **64.86** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=38 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=38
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
| 单 decode step 延时(= TPOT) | **49.096 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.097 ms |
| TPOT(decode 平均每 token) | 49.096 ms |
| tokens/s/gpu | 774.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 28.745 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.914 ms |
| MFU(Σ sol_math / 每步实测) | 58.55% |
| MBU(Σ sol_mem / 每步实测)  | 46.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 40.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **64.86** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.675 | 70.6% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.978 | 14.2% | 16 |
| GEMM | 3.564 | 7.3% | 56 |
| MoE 计算 | 3.412 | 6.9% | 8 |
| Elementwise / Norm | 0.467 | 1.0% | 32 |
| **合计** | **49.097** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0500662` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.168609` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.168609` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.043301` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **15.218 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.218 ms |
| TPOT(decode 平均每 token) | 15.218 ms |
| tokens/s/gpu | 65.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.307 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.679 ms |
| MFU(Σ sol_math / 每步实测) | 2.02% |
| MBU(Σ sol_mem / 每步实测)  | 63.60% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.27** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.023 | 52.7% | 7 |
| GEMM | 4.597 | 30.2% | 49 |
| Attention | 1.535 | 10.1% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.692 | 4.5% | 14 |
| Elementwise / Norm | 0.372 | 2.4% | 28 |
| **合计** | **15.218** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `200,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00142393` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00566546` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00566546` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**8**
- **全局 batch**(DP=1 × per-DP):**8**

### 在 max_bs=8 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.219 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.32 |
| **tokens/s/gpu(单卡吞吐)** | **162.5** |
| tokens/s(整集群 / 单 decode worker) | 1300.3 |
| seq/s(请求速率) | 6.534 |
| seq/s/gpu | 0.8170 |

### 在 max_bs=8 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 137.91 |
| KV cache         | 8.43 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **150.64** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=8 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=8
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
| 单 decode step 延时(= TPOT) | **49.219 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.219 ms |
| TPOT(decode 平均每 token) | 49.219 ms |
| tokens/s/gpu | 162.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11.966 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.119 ms |
| MFU(Σ sol_math / 每步实测) | 24.31% |
| MBU(Σ sol_mem / 每步实测)  | 57.13% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 8.43 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **150.64** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 30.432 | 61.8% | 8 |
| Attention | 14.168 | 28.8% | 24 |
| GEMM | 3.361 | 6.8% | 56 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.875 | 1.8% | 16 |
| Elementwise / Norm | 0.382 | 0.8% | 32 |
| **合计** | **49.219** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `448000.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00714863` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.027848` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.027848` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00613523` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **17.537 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 17.537 ms |
| TPOT(decode 平均每 token) | 17.537 ms |
| tokens/s/gpu | 57.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.692 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 11.382 ms |
| MFU(Σ sol_math / 每步实测) | 3.94% |
| MBU(Σ sol_mem / 每步实测)  | 64.90% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **84.98** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.399 | 47.9% | 7 |
| GEMM | 5.571 | 31.8% | 49 |
| Attention | 2.087 | 11.9% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.106 | 6.3% | 14 |
| Elementwise / Norm | 0.374 | 2.1% | 28 |
| **合计** | **17.537** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00264603` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0104801` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0104801` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0022691` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **50.069 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 50.070 ms |
| TPOT(decode 平均每 token) | 50.069 ms |
| tokens/s/gpu | 20.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.271 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.781 ms |
| MFU(Σ sol_math / 每步实测) | 2.54% |
| MBU(Σ sol_mem / 每步实测)  | 75.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.27** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 31.108 | 62.1% | 7 |
| GEMM | 13.702 | 27.4% | 49 |
| Attention | 3.319 | 6.6% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.562 | 3.1% | 14 |
| Elementwise / Norm | 0.379 | 0.8% | 28 |
| **合计** | **50.070** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `25,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00549289` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0215281` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0215281` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**165**
- **全局 batch**(DP=1 × per-DP):**165**

### 在 max_bs=165 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.796 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.08 |
| **tokens/s/gpu(单卡吞吐)** | **3313.5** |
| tokens/s(整集群 / 单 decode worker) | 26508.3 |
| seq/s(请求速率) | 133.207 |
| seq/s/gpu | 16.6510 |

### 在 max_bs=165 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 173.86 |
| 激活 activations | 0.19 |
| NCCL / 其他       | 4.20 |
| **合计**          | **257.88** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=165 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=165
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
| 单 decode step 延时(= TPOT) | **49.796 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.796 ms |
| TPOT(decode 平均每 token) | 49.796 ms |
| tokens/s/gpu | 3313.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 18.996 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.700 ms |
| MFU(Σ sol_math / 每步实测) | 38.15% |
| MBU(Σ sol_mem / 每步实测)  | 75.71% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 173.86 |
| 激活 activations  | 0.19 |
| NCCL / 其他        | 4.20 |
| **合计**           | **257.88** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 30.323 | 60.9% | 24 |
| MoE 计算 | 11.478 | 23.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.170 | 10.4% | 16 |
| GEMM | 2.275 | 4.6% | 56 |
| Elementwise / Norm | 0.550 | 1.1% | 32 |
| **合计** | **49.796** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0877493` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.264094` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.264094` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.076411` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**22**
- **全局 batch**(DP=1 × per-DP):**22**

### 在 max_bs=22 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.300 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.28 |
| **tokens/s/gpu(单卡吞吐)** | **446.2** |
| tokens/s(整集群 / 单 decode worker) | 28559.6 |
| seq/s(请求速率) | 143.515 |
| seq/s/gpu | 2.2420 |

### 在 max_bs=22 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 23.18 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **48.00** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=22 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=22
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
| 单 decode step 延时(= TPOT) | **49.300 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.301 ms |
| TPOT(decode 平均每 token) | 49.300 ms |
| tokens/s/gpu | 446.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 25.962 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.340 ms |
| MFU(Σ sol_math / 每步实测) | 52.66% |
| MBU(Σ sol_mem / 每步实测)  | 47.34% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 23.18 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **48.00** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 31.469 | 63.8% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.080 | 16.4% | 16 |
| MoE 计算 | 4.787 | 9.7% | 8 |
| GEMM | 4.516 | 9.2% | 56 |
| Elementwise / Norm | 0.449 | 0.9% | 32 |
| **合计** | **49.301** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0415304` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.143736` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.143736` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0358635` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **43.613 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 43.614 ms |
| TPOT(decode 平均每 token) | 43.613 ms |
| tokens/s/gpu | 22.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.919 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 32.401 ms |
| MFU(Σ sol_math / 每步实测) | 2.11% |
| MBU(Σ sol_mem / 每步实测)  | 74.29% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.27** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 26.664 | 61.1% | 7 |
| GEMM | 12.137 | 27.8% | 49 |
| Attention | 2.975 | 6.8% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.460 | 3.3% | 14 |
| Elementwise / Norm | 0.378 | 0.9% | 28 |
| **合计** | **43.614** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **22.414 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 22.415 ms |
| TPOT(decode 平均每 token) | 22.414 ms |
| tokens/s/gpu | 44.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.056 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.157 ms |
| MFU(Σ sol_math / 每步实测) | 4.71% |
| MBU(Σ sol_mem / 每步实测)  | 67.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **84.98** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 11.249 | 50.2% | 7 |
| GEMM | 7.047 | 31.4% | 49 |
| Attention | 2.637 | 11.8% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.106 | 4.9% | 14 |
| Elementwise / Norm | 0.376 | 1.7% | 28 |
| **合计** | **22.415** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00353982` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0139738` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0139738` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00303605` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **43.613 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 43.614 ms |
| TPOT(decode 平均每 token) | 43.613 ms |
| tokens/s/gpu | 22.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.919 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 32.401 ms |
| MFU(Σ sol_math / 每步实测) | 2.11% |
| MBU(Σ sol_mem / 每步实测)  | 74.29% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.27** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 26.664 | 61.1% | 7 |
| GEMM | 12.137 | 27.8% | 49 |
| Attention | 2.975 | 6.8% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.460 | 3.3% | 14 |
| Elementwise / Norm | 0.378 | 0.9% | 28 |
| **合计** | **43.614** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20_96gb | b200_sxm | gb200 | b300_sxm | h20 | h100_sxm | mi355x | ppu_m890l | h200_sxm | gb300 | mi308x | ascend_950pr | l20 | ppu_m890p | rtx_pro_6000 | rtx4090 | ppu_m530 | rtx5090 | rtx4090_48gb | h800_sxm | rtx_pro_5000 | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 96 GiB | 180 GiB | 185 GiB | 288 GiB | 141 GiB | 80 GiB | 288 GiB | 96 GiB | 141 GiB | 278 GiB | 192 GiB | 128 GiB | 48 GiB | 144 GiB | 96 GiB | 24 GiB | 64 GiB | 32 GiB | 48 GiB | 80 GiB | 72 GiB | b200_sxm=1.88×, gb200=1.93×, b300_sxm=3.00×, h20=1.47×, h100_sxm=0.83×, mi355x=3.00×, ppu_m890l=1.00×, h200_sxm=1.47×, gb300=2.89×, mi308x=2.00×, ascend_950pr=1.33×, l20=0.50×, ppu_m890p=1.50×, rtx_pro_6000=1.00×, rtx4090=0.25×, ppu_m530=0.67×, rtx5090=0.33×, rtx4090_48gb=0.50×, h800_sxm=0.83×, rtx_pro_5000=0.75× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 4.1 TB/s | 3.4 TB/s | 8.0 TB/s | 3.4 TB/s | 4.8 TB/s | 8.0 TB/s | 5.3 TB/s | 1.6 TB/s | 0.9 TB/s | 3.4 TB/s | 1.6 TB/s | 1.0 TB/s | 2.4 TB/s | 1.8 TB/s | 1.0 TB/s | 3.4 TB/s | 1.3 TB/s | b200_sxm=1.95×, gb200=1.95×, b300_sxm=1.95×, h20=1.00×, h100_sxm=0.82×, mi355x=1.95×, ppu_m890l=0.83×, h200_sxm=1.17×, gb300=1.95×, mi308x=1.29×, ascend_950pr=0.39×, l20=0.21×, ppu_m890p=0.83×, rtx_pro_6000=0.39×, rtx4090=0.25×, ppu_m530=0.59×, rtx5090=0.44×, rtx4090_48gb=0.25×, h800_sxm=0.82×, rtx_pro_5000=0.33× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 989 TFLOPS | 2517 TFLOPS | 383 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 203 TFLOPS | 425 TFLOPS | 239 TFLOPS | 415 TFLOPS | 468 TFLOPS | 330 TFLOPS | 246 TFLOPS | 419 TFLOPS | 330 TFLOPS | 989 TFLOPS | 274 TFLOPS | b200_sxm=15.20×, gb200=16.89×, b300_sxm=15.20×, h20=1.00×, h100_sxm=6.68×, mi355x=17.00×, ppu_m890l=2.59×, h200_sxm=6.68×, gb300=16.89×, mi308x=1.37×, ascend_950pr=2.87×, l20=1.61×, ppu_m890p=2.80×, rtx_pro_6000=3.16×, rtx4090=2.23×, ppu_m530=1.66×, rtx5090=2.83×, rtx4090_48gb=2.23×, h800_sxm=6.68×, rtx_pro_5000=1.85× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 5033 TFLOPS | 766 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 406 TFLOPS | 800 TFLOPS | 478 TFLOPS | 830 TFLOPS | 1000 TFLOPS | 661 TFLOPS | 491 TFLOPS | 838 TFLOPS | 661 TFLOPS | 1979 TFLOPS | 549 TFLOPS | b200_sxm=15.20×, gb200=16.89×, b300_sxm=15.20×, h20=1.00×, h100_sxm=6.68×, mi355x=17.00×, ppu_m890l=2.59×, h200_sxm=6.68×, gb300=16.89×, mi308x=1.37×, ascend_950pr=2.70×, l20=1.61×, ppu_m890p=2.80×, rtx_pro_6000=3.38×, rtx4090=2.23×, ppu_m530=1.66×, rtx5090=2.83×, rtx4090_48gb=2.23×, h800_sxm=6.69×, rtx_pro_5000=1.85× |
| FP4 TFLOPS | — | 9000 TFLOPS | 10000 TFLOPS | 13125 TFLOPS | — | — | 10066 TFLOPS | 1532 TFLOPS | — | 15000 TFLOPS | — | 1600 TFLOPS | — | 1660 TFLOPS | 2000 TFLOPS | — | 982 TFLOPS | 1678 TFLOPS | — | — | 1098 TFLOPS | b200_sxm=—, gb200=—, b300_sxm=—, h20=—, h100_sxm=—, mi355x=—, ppu_m890l=—, h200_sxm=—, gb300=—, mi308x=—, ascend_950pr=—, l20=—, ppu_m890p=—, rtx_pro_6000=—, rtx4090=—, ppu_m530=—, rtx5090=—, rtx4090_48gb=—, h800_sxm=—, rtx_pro_5000=— |
| TDP | 500 W | 1000 W | 1200 W | 1400 W | 400 W | 700 W | 750 W | 850 W | 700 W | 1400 W | 650 W | 600 W | 275 W | 1000 W | 600 W | 450 W | 450 W | 575 W | 450 W | 700 W | 250 W | b200_sxm=2.00×, gb200=2.40×, b300_sxm=2.80×, h20=0.80×, h100_sxm=1.40×, mi355x=1.50×, ppu_m890l=1.70×, h200_sxm=1.40×, gb300=2.80×, mi308x=1.30×, ascend_950pr=1.20×, l20=0.55×, ppu_m890p=2.00×, rtx_pro_6000=1.20×, rtx4090=0.90×, ppu_m530=0.90×, rtx5090=1.15×, rtx4090_48gb=0.90×, h800_sxm=1.40×, rtx_pro_5000=0.50× |
| SM 架构版本 | 90 | 100 | 100 | 103 | 90 | 90 | 0 | 0 | 90 | 103 | 0 | 0 | 89 | 0 | 100 | 89 | 0 | 100 | 89 | 90 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 64 | 8 | 4 | 8 | 4 | 8 | 64 | 8 | 8 | 64 | 8 | 8 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 450 GB/s | 538 GB/s | 800 GB/s | 450 GB/s | 900 GB/s | 448 GB/s | 150 GB/s | 25 GB/s | 800 GB/s | 48 GB/s | 28 GB/s | 400 GB/s | 48 GB/s | 28 GB/s | 200 GB/s | 48 GB/s | b200_sxm=2.00×, gb200=2.00×, b300_sxm=2.00×, h20=1.00×, h100_sxm=1.00×, mi355x=1.19×, ppu_m890l=1.78×, h200_sxm=1.00×, gb300=2.00×, mi308x=1.00×, ascend_950pr=0.33×, l20=0.06×, ppu_m890p=1.78×, rtx_pro_6000=0.11×, rtx4090=0.06×, ppu_m530=0.89×, rtx5090=0.11×, rtx4090_48gb=0.06×, h800_sxm=0.44×, rtx_pro_5000=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 900 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | b200_sxm=2.00×, gb200=18.00×, b300_sxm=2.00×, h20=1.00×, h100_sxm=1.00×, mi355x=1.00×, ppu_m890l=16.00×, h200_sxm=1.00×, gb300=18.00×, mi308x=1.00×, ascend_950pr=1.00×, l20=1.00×, ppu_m890p=16.00×, rtx_pro_6000=1.00×, rtx4090=1.00×, ppu_m530=8.00×, rtx5090=1.00×, rtx4090_48gb=1.00×, h800_sxm=1.00×, rtx_pro_5000=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | icn_switch | nvswitch | nvswitch | fullmesh | fullmesh | pcie | icn_switch | pcie | pcie | icn_switch | pcie | pcie | nvswitch | pcie | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | b200_sxm=2.00×, gb200=1.00×, b300_sxm=2.00×, h20=1.00×, h100_sxm=1.00×, mi355x=1.00×, ppu_m890l=2.00×, h200_sxm=1.00×, gb300=1.00×, mi308x=1.00×, ascend_950pr=1.00×, l20=0.50×, ppu_m890p=2.00×, rtx_pro_6000=1.00×, rtx4090=0.50×, ppu_m530=2.00×, rtx5090=1.00×, rtx4090_48gb=0.50×, h800_sxm=1.00×, rtx_pro_5000=1.00× |

## 端到端对比

| 指标 | h20_96gb | b200_sxm | gb200 | b300_sxm | h20 | h100_sxm | mi355x | ppu_m890l | h200_sxm | gb300 | mi308x | ascend_950pr | l20 | ppu_m890p | rtx_pro_6000 | rtx4090 | ppu_m530 | rtx5090 | rtx4090_48gb | h800_sxm | rtx_pro_5000 | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **45** | **76** | **92** | **1** | **1** | **90** | **21** | **1** | **86** | **5** | **1** | **1** | **22** | **3** | **1** | **12** | **1** | **1** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 360 | 4864 | 736 | 8 | 8 | 720 | 1344 | 8 | 5504 | 40 | 4 | 8 | 1408 | 24 | 8 | 768 | 8 | 8 | 8 | 8 | — |
| 单 decode step 延时(= TPOT) | 16.917 ms | 32.114 ms | 44.571 ms | 49.779 ms | 16.917 ms | 15.592 ms | 49.882 ms | 49.963 ms | 11.931 ms | 49.781 ms | 47.366 ms | 19.682 ms | 51.391 ms | 48.917 ms | 43.362 ms | 45.007 ms | 48.860 ms | 18.348 ms | 45.007 ms | 15.637 ms | 23.652 ms | b200_sxm=1.90×, gb200=2.63×, b300_sxm=2.94×, h20=1.00×, h100_sxm=0.92×, mi355x=2.95×, ppu_m890l=2.95×, h200_sxm=0.71×, gb300=2.94×, mi308x=2.80×, ascend_950pr=1.16×, l20=3.04×, ppu_m890p=2.89×, rtx_pro_6000=2.56×, rtx4090=2.66×, ppu_m530=2.89×, rtx5090=1.08×, rtx4090_48gb=2.66×, h800_sxm=0.92×, rtx_pro_5000=1.40×  (越低越好) |
| tokens/s/gpu | 59.111 | 1401.253 | 1705.131 | 1848.169 | 59.111 | 64.136 | 1804.257 | 420.313 | 83.817 | 1727.571 | 105.561 | 50.809 | 19.459 | 449.745 | 69.186 | 22.219 | 245.597 | 54.503 | 22.219 | 63.950 | 42.280 | b200_sxm=23.71×, gb200=28.85×, b300_sxm=31.27×, h20=1.00×, h100_sxm=1.09×, mi355x=30.52×, ppu_m890l=7.11×, h200_sxm=1.42×, gb300=29.23×, mi308x=1.79×, ascend_950pr=0.86×, l20=0.33×, ppu_m890p=7.61×, rtx_pro_6000=1.17×, rtx4090=0.38×, ppu_m530=4.15×, rtx5090=0.92×, rtx4090_48gb=0.38×, h800_sxm=1.08×, rtx_pro_5000=0.72×  (越高越好) |
| Σ sol_math(SDK 口径) | 3.889 ms | 11.231 ms | 17.071 ms | 22.783 ms | 3.889 ms | 0.582 ms | 20.084 ms | 30.791 ms | 0.582 ms | 19.158 ms | 14.175 ms | 1.404 ms | 2.408 ms | 29.769 ms | 3.370 ms | 1.741 ms | 27.449 ms | 1.340 ms | 1.741 ms | 0.582 ms | 2.046 ms | b200_sxm=2.89×, gb200=4.39×, b300_sxm=5.86×, h20=1.00×, h100_sxm=0.15×, mi355x=5.16×, ppu_m890l=7.92×, h200_sxm=0.15×, gb300=4.93×, mi308x=3.64×, ascend_950pr=0.36×, l20=0.62×, ppu_m890p=7.65×, rtx_pro_6000=0.87×, rtx4090=0.45×, ppu_m530=7.06×, rtx5090=0.34×, rtx4090_48gb=0.45×, h800_sxm=0.15×, rtx_pro_5000=0.53×  (越低越好) |
| Σ sol_mem(SDK 口径) | 8.160 ms | 23.403 ms | 33.034 ms | 37.493 ms | 8.160 ms | 9.981 ms | 37.719 ms | 21.692 ms | 6.974 ms | 37.120 ms | 24.380 ms | 13.255 ms | 39.082 ms | 22.503 ms | 32.017 ms | 33.516 ms | 21.353 ms | 12.007 ms | 33.516 ms | 10.015 ms | 15.994 ms | b200_sxm=2.87×, gb200=4.05×, b300_sxm=4.59×, h20=1.00×, h100_sxm=1.22×, mi355x=4.62×, ppu_m890l=2.66×, h200_sxm=0.85×, gb300=4.55×, mi308x=2.99×, ascend_950pr=1.62×, l20=4.79×, ppu_m890p=2.76×, rtx_pro_6000=3.92×, rtx4090=4.11×, ppu_m530=2.62×, rtx5090=1.47×, rtx4090_48gb=4.11×, h800_sxm=1.23×, rtx_pro_5000=1.96×  (越低越好) |
| MFU | 22.99 % | 34.97 % | 38.30 % | 45.77 % | 22.99 % | 3.73 % | 40.26 % | 61.63 % | 4.88 % | 38.48 % | 29.93 % | 7.13 % | 4.69 % | 60.86 % | 7.77 % | 3.87 % | 56.18 % | 7.31 % | 3.87 % | 3.72 % | 8.65 % | b200_sxm=1.52×, gb200=1.67×, b300_sxm=1.99×, h20=1.00×, h100_sxm=0.16×, mi355x=1.75×, ppu_m890l=2.68×, h200_sxm=0.21×, gb300=1.67×, mi308x=1.30×, ascend_950pr=0.31×, l20=0.20×, ppu_m890p=2.65×, rtx_pro_6000=0.34×, rtx4090=0.17×, ppu_m530=2.44×, rtx5090=0.32×, rtx4090_48gb=0.17×, h800_sxm=0.16×, rtx_pro_5000=0.38×  (越高越好) |
| MBU | 48.23 % | 72.88 % | 74.11 % | 75.32 % | 48.23 % | 64.01 % | 75.62 % | 43.42 % | 58.45 % | 74.57 % | 51.47 % | 67.35 % | 76.05 % | 46.00 % | 73.84 % | 74.47 % | 43.70 % | 65.44 % | 74.47 % | 64.04 % | 67.62 % | b200_sxm=1.51×, gb200=1.54×, b300_sxm=1.56×, h20=1.00×, h100_sxm=1.33×, mi355x=1.57×, ppu_m890l=0.90×, h200_sxm=1.21×, gb300=1.55×, mi308x=1.07×, ascend_950pr=1.40×, l20=1.58×, ppu_m890p=0.95×, rtx_pro_6000=1.53×, rtx4090=1.54×, ppu_m530=0.91×, rtx5090=1.36×, rtx4090_48gb=1.54×, h800_sxm=1.33×, rtx_pro_5000=1.40×  (越高越好) |
| 显存合计 / 容量 | 144.3 / 96 GiB (❌ OOM) | 178.5 / 180 GiB (✅) | 184.5 / 185 GiB (✅) | 277.2 / 288 GiB (✅) | 144.3 / 141 GiB (❌ OOM) | 144.3 / 80 GiB (❌ OOM) | 273.0 / 288 GiB (✅) | 68.9 / 96 GiB (✅) | 144.3 / 141 GiB (❌ OOM) | 205.5 / 278 GiB (✅) | 152.7 / 192 GiB (✅) | 153.6 / 128 GiB (❌ OOM) | 144.3 / 48 GiB (❌ OOM) | 71.0 / 144 GiB (✅) | 90.2 / 96 GiB (✅) | 144.3 / 24 GiB (❌ OOM) | 50.0 / 64 GiB (✅) | 86.0 / 32 GiB (❌ OOM) | 144.3 / 48 GiB (❌ OOM) | 144.3 / 80 GiB (❌ OOM) | 86.0 / 72 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | h20_96gb | b200_sxm | gb200 | b300_sxm | h20 | h100_sxm | mi355x | ppu_m890l | h200_sxm | gb300 | mi308x | ascend_950pr | l20 | ppu_m890p | rtx_pro_6000 | rtx4090 | ppu_m530 | rtx5090 | rtx4090_48gb | h800_sxm | rtx_pro_5000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | — | max_bs=45  TPOT=32.11ms  tok/s/gpu=1401.3 | max_bs=76  TPOT=44.57ms  tok/s/gpu=1705.1 | max_bs=92  TPOT=49.78ms  tok/s/gpu=1848.2 | — | — | max_bs=90  TPOT=49.88ms  tok/s/gpu=1804.3 | max_bs=21  TPOT=49.96ms  tok/s/gpu=420.3 | — | max_bs=86  TPOT=49.78ms  tok/s/gpu=1727.6 | max_bs=5  TPOT=47.37ms  tok/s/gpu=105.6 | — | — | max_bs=22  TPOT=48.92ms  tok/s/gpu=449.7 | max_bs=3  TPOT=43.36ms  tok/s/gpu=69.2 | — | max_bs=12  TPOT=48.86ms  tok/s/gpu=245.6 | — | — | — | — |

## 大类耗时对比

| 算子大类 | h20_96gb | b200_sxm | gb200 | b300_sxm | h20 | h100_sxm | mi355x | ppu_m890l | h200_sxm | gb300 | mi308x | ascend_950pr | l20 | ppu_m890p | rtx_pro_6000 | rtx4090 | ppu_m530 | rtx5090 | rtx4090_48gb | h800_sxm | rtx_pro_5000 | 差值(vs h20_96gb) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 5.366 ms | 16.677 ms | 27.691 ms | 33.375 ms | 5.366 ms | 1.954 ms | 32.665 ms | 38.151 ms | 1.738 ms | 31.244 ms | 17.499 ms | 3.091 ms | 4.640 ms | 36.916 ms | 6.350 ms | 4.370 ms | 34.173 ms | 2.898 ms | 4.370 ms | 1.954 ms | 3.875 ms | +11.311 ms | 3.11× |
| MoE 计算 | 6.555 ms | 11.373 ms | 1.788 ms | 11.414 ms | 6.555 ms | 8.023 ms | 11.413 ms | 3.377 ms | 5.599 ms | 1.797 ms | 25.356 ms | 9.449 ms | 31.108 ms | 3.379 ms | 28.400 ms | 26.664 ms | 4.757 ms | 8.399 ms | 26.664 ms | 8.023 ms | 11.249 ms | +4.818 ms | 1.73× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 ms | 1.426 ms | 12.406 ms | 2.279 ms | 0.646 ms | 0.646 ms | 3.097 ms | 4.467 ms | 0.646 ms | 14.039 ms | 0.776 ms | 0.652 ms | 1.562 ms | 4.650 ms | 2.098 ms | 1.460 ms | 5.017 ms | 1.106 ms | 1.460 ms | 0.692 ms | 1.106 ms | +0.780 ms | 2.21× |
| GEMM | 3.979 ms | 2.219 ms | 2.234 ms | 2.241 ms | 3.979 ms | 4.597 ms | 2.240 ms | 3.545 ms | 3.577 ms | 2.238 ms | 3.358 ms | 6.115 ms | 13.702 ms | 3.546 ms | 6.129 ms | 12.137 ms | 4.500 ms | 5.571 ms | 12.137 ms | 4.597 ms | 7.047 ms | -1.760 ms | 0.56× |
| Elementwise / Norm | 0.371 ms | 0.418 ms | 0.452 ms | 0.470 ms | 0.371 ms | 0.372 ms | 0.468 ms | 0.423 ms | 0.371 ms | 0.463 ms | 0.377 ms | 0.374 ms | 0.379 ms | 0.426 ms | 0.385 ms | 0.378 ms | 0.413 ms | 0.374 ms | 0.378 ms | 0.372 ms | 0.376 ms | +0.047 ms | 1.13× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **59.1**,`b200_sxm` = **1401.3**,后者高 **23.71×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TPOT?

| 算子大类 | `h20_96gb` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| MoE 计算 | 6.555  (38.7%) | 11.373  (35.4%) |
| Attention | 5.366  (31.7%) | 16.677  (51.9%) |
| GEMM | 3.979  (23.5%) | 2.219  (6.9%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646  (3.8%) | 1.426  (4.4%) |
| Elementwise / Norm | 0.371  (2.2%) | 0.418  (1.3%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **MoE 计算**(`h20_96gb` 耗 **6.56 ms**,占 39%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`b200_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20_96gb` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 3.36 ms(省 3.20 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`h20_96gb` 耗 **5.37 ms**,占 32%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20_96gb` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 0.35 ms(省 5.01 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`h20_96gb` 耗 **3.98 ms**,占 24%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`b200_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20_96gb` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 2.04 ms(省 1.94 ms),TPOT 放松后 max batch 才能拉大。

> ⚠️ **`h20_96gb` 上 OOM**,另一个系统装得下 —— 通常源于 HBM 容量差异,对比表的 HBM 容量 行直接解释。


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **16.917 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 16.918 ms |
| TPOT(decode 平均每 token) | 16.917 ms |
| tokens/s/gpu | 59.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.889 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8.160 ms |
| MFU(Σ sol_math / 每步实测) | 22.99% |
| MBU(Σ sol_mem / 每步实测)  | 48.23% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **144.31** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.555 | 38.7% | 7 |
| Attention | 5.366 | 31.7% | 21 |
| GEMM | 3.979 | 23.5% | 49 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 3.8% | 14 |
| Elementwise / Norm | 0.371 | 2.2% | 28 |
| **合计** | **16.918** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00116383` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0046351` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0046351` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**45**
- **全局 batch**(DP=1 × per-DP):**45**

### 在 max_bs=45 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 32.114 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 31.14 |
| **tokens/s/gpu(单卡吞吐)** | **1401.3** |
| tokens/s(整集群 / 单 decode worker) | 11210.0 |
| seq/s(请求速率) | 56.332 |
| seq/s/gpu | 7.0410 |

### 在 max_bs=45 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 94.54 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **178.46** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=45 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=45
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
| 单 decode step 延时(= TPOT) | **32.114 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 32.114 ms |
| TPOT(decode 平均每 token) | 32.114 ms |
| tokens/s/gpu | 1401.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11.231 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.403 ms |
| MFU(Σ sol_math / 每步实测) | 34.97% |
| MBU(Σ sol_mem / 每步实测)  | 72.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 94.54 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **178.46** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 16.677 | 51.9% | 24 |
| MoE 计算 | 11.373 | 35.4% | 8 |
| GEMM | 2.219 | 6.9% | 56 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.426 | 4.4% | 16 |
| Elementwise / Norm | 0.418 | 1.3% | 32 |
| **合计** | **32.114** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0260062` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0947814` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0947814` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.022395` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**76**
- **全局 batch**(DP=1 × per-DP):**76**

### 在 max_bs=76 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 44.571 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.44 |
| **tokens/s/gpu(单卡吞吐)** | **1705.1** |
| tokens/s(整集群 / 单 decode worker) | 109128.4 |
| seq/s(请求速率) | 548.384 |
| seq/s/gpu | 8.5680 |

### 在 max_bs=76 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 159.66 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **184.48** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=76 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=76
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
| 单 decode step 延时(= TPOT) | **44.571 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 44.572 ms |
| TPOT(decode 平均每 token) | 44.571 ms |
| tokens/s/gpu | 1705.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 17.071 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.034 ms |
| MFU(Σ sol_math / 每步实测) | 38.30% |
| MBU(Σ sol_mem / 每步实测)  | 74.11% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 159.66 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **184.48** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.691 | 62.1% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12.406 | 27.8% | 16 |
| GEMM | 2.234 | 5.0% | 56 |
| MoE 计算 | 1.788 | 4.0% | 8 |
| Elementwise / Norm | 0.452 | 1.0% | 32 |
| **合计** | **44.572** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0429595` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.147996` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.147996` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0371071` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**92**
- **全局 batch**(DP=1 × per-DP):**92**

### 在 max_bs=92 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.779 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.09 |
| **tokens/s/gpu(单卡吞吐)** | **1848.2** |
| tokens/s(整集群 / 单 decode worker) | 14785.3 |
| seq/s(请求速率) | 74.298 |
| seq/s/gpu | 9.2870 |

### 在 max_bs=92 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 193.27 |
| 激活 activations | 0.11 |
| NCCL / 其他       | 4.20 |
| **合计**          | **277.21** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=92 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=92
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
| 单 decode step 延时(= TPOT) | **49.779 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.779 ms |
| TPOT(decode 平均每 token) | 49.779 ms |
| tokens/s/gpu | 1848.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 22.783 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.493 ms |
| MFU(Σ sol_math / 每步实测) | 45.77% |
| MBU(Σ sol_mem / 每步实测)  | 75.32% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 193.27 |
| 激活 activations  | 0.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **277.21** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 33.375 | 67.0% | 24 |
| MoE 计算 | 11.414 | 22.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.279 | 4.6% | 16 |
| GEMM | 2.241 | 4.5% | 56 |
| Elementwise / Norm | 0.470 | 0.9% | 32 |
| **合计** | **49.779** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0514223` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.172437` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.172437` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0444847` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **16.917 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 16.918 ms |
| TPOT(decode 平均每 token) | 16.917 ms |
| tokens/s/gpu | 59.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.889 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8.160 ms |
| MFU(Σ sol_math / 每步实测) | 22.99% |
| MBU(Σ sol_mem / 每步实测)  | 48.23% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **144.31** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.555 | 38.7% | 7 |
| Attention | 5.366 | 31.7% | 21 |
| GEMM | 3.979 | 23.5% | 49 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 3.8% | 14 |
| Elementwise / Norm | 0.371 | 2.2% | 28 |
| **合计** | **16.918** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00116383` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0046351` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0046351` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **15.592 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.592 ms |
| TPOT(decode 平均每 token) | 15.592 ms |
| tokens/s/gpu | 64.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.582 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.981 ms |
| MFU(Σ sol_math / 每步实测) | 3.73% |
| MBU(Σ sol_mem / 每步实测)  | 64.01% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **144.31** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.023 | 51.5% | 7 |
| GEMM | 4.597 | 29.5% | 49 |
| Attention | 1.954 | 12.5% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 4.1% | 14 |
| Elementwise / Norm | 0.372 | 2.4% | 28 |
| **合计** | **15.592** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00142393` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00566546` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00566546` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**90**
- **全局 batch**(DP=1 × per-DP):**90**

### 在 max_bs=90 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.882 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.05 |
| **tokens/s/gpu(单卡吞吐)** | **1804.3** |
| tokens/s(整集群 / 单 decode worker) | 14434.1 |
| seq/s(请求速率) | 72.533 |
| seq/s/gpu | 9.0670 |

### 在 max_bs=90 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 189.07 |
| 激活 activations | 0.11 |
| NCCL / 其他       | 4.20 |
| **合计**          | **273.01** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=90 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=90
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
| 单 decode step 延时(= TPOT) | **49.882 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.882 ms |
| TPOT(decode 平均每 token) | 49.882 ms |
| tokens/s/gpu | 1804.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 20.084 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.719 ms |
| MFU(Σ sol_math / 每步实测) | 40.26% |
| MBU(Σ sol_mem / 每步实测)  | 75.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 189.07 |
| 激活 activations  | 0.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **273.01** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 32.665 | 65.5% | 24 |
| MoE 计算 | 11.413 | 22.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.097 | 6.2% | 16 |
| GEMM | 2.240 | 4.5% | 56 |
| Elementwise / Norm | 0.468 | 0.9% | 32 |
| **合计** | **49.882** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0503748` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.169483` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.169483` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0435703` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**21**
- **全局 batch**(DP=1 × per-DP):**21**

### 在 max_bs=21 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.963 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.02 |
| **tokens/s/gpu(单卡吞吐)** | **420.3** |
| tokens/s(整集群 / 单 decode worker) | 26900.0 |
| seq/s(请求速率) | 135.176 |
| seq/s/gpu | 2.1120 |

### 在 max_bs=21 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 44.12 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **68.94** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=21 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=21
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
| 单 decode step 延时(= TPOT) | **49.963 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.963 ms |
| TPOT(decode 平均每 token) | 49.963 ms |
| tokens/s/gpu | 420.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 30.791 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 21.692 ms |
| MFU(Σ sol_math / 每步实测) | 61.63% |
| MBU(Σ sol_mem / 每步实测)  | 43.42% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 44.12 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **68.94** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 38.151 | 76.4% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.467 | 8.9% | 16 |
| GEMM | 3.545 | 7.1% | 56 |
| MoE 计算 | 3.377 | 6.8% | 8 |
| Elementwise / Norm | 0.423 | 0.8% | 32 |
| **合计** | **49.963** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0284651` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.102879` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.102879` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0245233` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **11.931 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.931 ms |
| TPOT(decode 平均每 token) | 11.931 ms |
| tokens/s/gpu | 83.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.582 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.974 ms |
| MFU(Σ sol_math / 每步实测) | 4.88% |
| MBU(Σ sol_mem / 每步实测)  | 58.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **144.31** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.599 | 46.9% | 7 |
| GEMM | 3.577 | 30.0% | 49 |
| Attention | 1.738 | 14.6% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 5.4% | 14 |
| Elementwise / Norm | 0.371 | 3.1% | 28 |
| **合计** | **11.931** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000994318` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0039625` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0039625` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000852424` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**86**
- **全局 batch**(DP=1 × per-DP):**86**

### 在 max_bs=86 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.781 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.09 |
| **tokens/s/gpu(单卡吞吐)** | **1727.6** |
| tokens/s(整集群 / 单 decode worker) | 110564.6 |
| seq/s(请求速率) | 555.601 |
| seq/s/gpu | 8.6810 |

### 在 max_bs=86 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 180.67 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **205.49** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=86 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=86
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
| 单 decode step 延时(= TPOT) | **49.781 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.781 ms |
| TPOT(decode 平均每 token) | 49.781 ms |
| tokens/s/gpu | 1727.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 19.158 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.120 ms |
| MFU(Σ sol_math / 每步实测) | 38.48% |
| MBU(Σ sol_mem / 每步实测)  | 74.57% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 180.67 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **205.49** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 31.244 | 62.8% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14.039 | 28.2% | 16 |
| GEMM | 2.238 | 4.5% | 56 |
| MoE 计算 | 1.797 | 3.6% | 8 |
| Elementwise / Norm | 0.463 | 0.9% | 32 |
| **合计** | **49.781** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.048271` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.16349` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.16349` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0417349` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**5**
- **全局 batch**(DP=1 × per-DP):**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.366 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.11 |
| **tokens/s/gpu(单卡吞吐)** | **105.6** |
| tokens/s(整集群 / 单 decode worker) | 844.5 |
| seq/s(请求速率) | 4.244 |
| seq/s/gpu | 0.5300 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 137.91 |
| KV cache         | 10.50 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **152.72** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=5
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
| 单 decode step 延时(= TPOT) | **47.366 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.366 ms |
| TPOT(decode 平均每 token) | 47.366 ms |
| tokens/s/gpu | 105.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 14.175 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.380 ms |
| MFU(Σ sol_math / 每步实测) | 29.93% |
| MBU(Σ sol_mem / 每步实测)  | 51.47% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 10.50 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **152.72** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 25.356 | 53.5% | 8 |
| Attention | 17.499 | 36.9% | 24 |
| GEMM | 3.358 | 7.1% | 56 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.776 | 1.6% | 16 |
| Elementwise / Norm | 0.377 | 0.8% | 32 |
| **合计** | **47.366** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `448000.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00448291` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0176352` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0176352` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00384558` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **19.682 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 19.682 ms |
| TPOT(decode 平均每 token) | 19.682 ms |
| tokens/s/gpu | 50.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.404 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 13.255 ms |
| MFU(Σ sol_math / 每步实测) | 7.13% |
| MBU(Σ sol_mem / 每步实测)  | 67.35% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 147.18 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **153.58** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 9.449 | 48.0% | 7 |
| GEMM | 6.115 | 31.1% | 49 |
| Attention | 3.091 | 15.7% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.652 | 3.3% | 14 |
| Elementwise / Norm | 0.374 | 1.9% | 28 |
| **合计** | **19.682** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00297556` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0117709` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0117709` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00255183` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **51.391 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 51.391 ms |
| TPOT(decode 平均每 token) | 51.391 ms |
| tokens/s/gpu | 19.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.408 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 39.082 ms |
| MFU(Σ sol_math / 每步实测) | 4.69% |
| MBU(Σ sol_mem / 每步实测)  | 76.05% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **144.31** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 31.108 | 60.5% | 7 |
| GEMM | 13.702 | 26.7% | 49 |
| Attention | 4.640 | 9.0% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.562 | 3.0% | 14 |
| Elementwise / Norm | 0.379 | 0.7% | 28 |
| **合计** | **51.391** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `25,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00549289` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0215281` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0215281` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**22**
- **全局 batch**(DP=1 × per-DP):**22**

### 在 max_bs=22 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.917 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.44 |
| **tokens/s/gpu(单卡吞吐)** | **449.7** |
| tokens/s(整集群 / 单 decode worker) | 28783.7 |
| seq/s(请求速率) | 144.642 |
| seq/s/gpu | 2.2600 |

### 在 max_bs=22 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 46.22 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **71.04** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=22 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=22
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
| 单 decode step 延时(= TPOT) | **48.917 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.917 ms |
| TPOT(decode 平均每 token) | 48.917 ms |
| tokens/s/gpu | 449.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 29.769 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.503 ms |
| MFU(Σ sol_math / 每步实测) | 60.86% |
| MBU(Σ sol_mem / 每步实测)  | 46.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 46.22 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **71.04** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36.916 | 75.5% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.650 | 9.5% | 16 |
| GEMM | 3.546 | 7.2% | 56 |
| MoE 计算 | 3.379 | 6.9% | 8 |
| Elementwise / Norm | 0.426 | 0.9% | 32 |
| **合计** | **48.917** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0297701` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.107122` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.107122` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0256536` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**3**
- **全局 batch**(DP=1 × per-DP):**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 43.362 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.06 |
| **tokens/s/gpu(单卡吞吐)** | **69.2** |
| tokens/s(整集群 / 单 decode worker) | 553.5 |
| seq/s(请求速率) | 2.781 |
| seq/s/gpu | 0.3480 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 6.30 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **90.23** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=3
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
| 单 decode step 延时(= TPOT) | **43.362 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 43.362 ms |
| TPOT(decode 平均每 token) | 43.362 ms |
| tokens/s/gpu | 69.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.370 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 32.017 ms |
| MFU(Σ sol_math / 每步实测) | 7.77% |
| MBU(Σ sol_mem / 每步实测)  | 73.84% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 6.30 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **90.23** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 28.400 | 65.5% | 8 |
| Attention | 6.350 | 14.6% | 24 |
| GEMM | 6.129 | 14.1% | 56 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.098 | 4.8% | 16 |
| Elementwise / Norm | 0.385 | 0.9% | 32 |
| **合计** | **43.362** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00887722` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0343649` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0343649` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00762113` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **45.007 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 45.008 ms |
| TPOT(decode 平均每 token) | 45.007 ms |
| tokens/s/gpu | 22.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.741 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.516 ms |
| MFU(Σ sol_math / 每步实测) | 3.87% |
| MBU(Σ sol_mem / 每步实测)  | 74.47% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **144.31** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 26.664 | 59.2% | 7 |
| GEMM | 12.137 | 27.0% | 49 |
| Attention | 4.370 | 9.7% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.460 | 3.2% | 14 |
| Elementwise / Norm | 0.378 | 0.8% | 28 |
| **合计** | **45.008** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**12**
- **全局 batch**(DP=1 × per-DP):**12**

### 在 max_bs=12 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.860 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.47 |
| **tokens/s/gpu(单卡吞吐)** | **245.6** |
| tokens/s(整集群 / 单 decode worker) | 15718.2 |
| seq/s(请求速率) | 78.986 |
| seq/s/gpu | 1.2340 |

### 在 max_bs=12 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 25.21 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **50.03** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=12 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=12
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
| 单 decode step 延时(= TPOT) | **48.860 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.861 ms |
| TPOT(decode 平均每 token) | 48.860 ms |
| tokens/s/gpu | 245.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 27.449 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 21.353 ms |
| MFU(Σ sol_math / 每步实测) | 56.18% |
| MBU(Σ sol_mem / 每步实测)  | 43.70% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 25.21 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **50.03** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.173 | 69.9% | 24 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.017 | 10.3% | 16 |
| MoE 计算 | 4.757 | 9.7% | 8 |
| GEMM | 4.500 | 9.2% | 56 |
| Elementwise / Norm | 0.413 | 0.8% | 32 |
| **合计** | **48.861** | 100.0% | 136 |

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
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0232004` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.085374` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.085374` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0199688` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **18.348 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 18.348 ms |
| TPOT(decode 平均每 token) | 18.348 ms |
| tokens/s/gpu | 54.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.340 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.007 ms |
| MFU(Σ sol_math / 每步实测) | 7.31% |
| MBU(Σ sol_mem / 每步实测)  | 65.44% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **86.03** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.399 | 45.8% | 7 |
| GEMM | 5.571 | 30.4% | 49 |
| Attention | 2.898 | 15.8% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.106 | 6.0% | 14 |
| Elementwise / Norm | 0.374 | 2.0% | 28 |
| **合计** | **18.348** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00264603` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0104801` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0104801` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0022691` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **45.007 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 45.008 ms |
| TPOT(decode 平均每 token) | 45.007 ms |
| tokens/s/gpu | 22.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.741 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.516 ms |
| MFU(Σ sol_math / 每步实测) | 3.87% |
| MBU(Σ sol_mem / 每步实测)  | 74.47% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **144.31** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 26.664 | 59.2% | 7 |
| GEMM | 12.137 | 27.0% | 49 |
| Attention | 4.370 | 9.7% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.460 | 3.2% | 14 |
| Elementwise / Norm | 0.378 | 0.8% | 28 |
| **合计** | **45.008** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **15.637 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.637 ms |
| TPOT(decode 平均每 token) | 15.637 ms |
| tokens/s/gpu | 64.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.582 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.015 ms |
| MFU(Σ sol_math / 每步实测) | 3.72% |
| MBU(Σ sol_mem / 每步实测)  | 64.04% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **144.31** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.023 | 51.3% | 7 |
| GEMM | 4.597 | 29.4% | 49 |
| Attention | 1.954 | 12.5% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.692 | 4.4% | 14 |
| Elementwise / Norm | 0.372 | 2.4% | 28 |
| **合计** | **15.637** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `200,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00142393` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00566546` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00566546` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **23.652 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.652 ms |
| TPOT(decode 平均每 token) | 23.652 ms |
| tokens/s/gpu | 42.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.046 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.994 ms |
| MFU(Σ sol_math / 每步实测) | 8.65% |
| MBU(Σ sol_mem / 每步实测)  | 67.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **86.03** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 11.249 | 47.6% | 7 |
| GEMM | 7.047 | 29.8% | 49 |
| Attention | 3.875 | 16.4% | 21 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.106 | 4.7% | 14 |
| Elementwise / Norm | 0.376 | 1.6% | 28 |
| **合计** | **23.652** | 100.0% | 119 |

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
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00353982` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0139738` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_pre/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_mla/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mla_bmm/generation_bmm_post/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0139738` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00303605` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

