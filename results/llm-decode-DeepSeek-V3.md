# Decode 拆解分析

```bash
python -m tools.decode_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e ppu_m890p ppu_m890l ppu_m530 --model deepseek-ai/DeepSeek-V3 --best-parallel --wordy --quant best --db-mode sol empirical --tpot-slo 50 --isl 4000 32000 64000 --osl 200 --report results/llm-decode-DeepSeek-V3.md
```
# 紧凑汇总

> **模型**:deepseek-ai/DeepSeek-V3  **量化**:`nvfp4`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `b300_sxm` | `SOL` | 1/8/8 | 401 | **8021** | 51.3% | 10.21x | 65 | **1309** | 40.2% | 10.40x | 33 | **668** | 39.1% | 9.32x |
| `ppu_m890p` | `SOL` | 1/64/64 | 173 | **3466** | 96.6% | 4.41x | 28 | **567** | 84.9% | 4.50x | 14 | **287** | 83.1% | 4.00x |
| `h100_sxm` | `SOL` | 1/8/8 | 1 | **60** | 15.5% | 0.08x | 1 | **56** | 17.2% | 0.44x | 1 | **52** | 18.8% | 0.73x |
| `rtx5090` | `SOL` | 1/8/8 | 1 | **44** | 12.9% | 0.06x | 1 | **40** | 16.3% | 0.32x | 1 | **36** | 19.5% | 0.51x |
| `mi355x` | `SOL` | 1/8/8 | 349 | **6989** | 53.1% | 8.90x | 64 | **1281** | 37.9% | 10.17x | 33 | **662** | 36.3% | 9.24x |
| `ppu_m890l` | `SOL` | 1/64/64 | 165 | **3316** | 99.6% | 4.22x | 28 | **567** | 91.5% | 4.50x | 14 | **287** | 89.6% | 4.00x |
| `h20` | `SOL` | 1/8/8 | 39 | **786** | 68.9% | 1.00x | 6 | **126** | 55.8% | 1.00x | 3 | **72** | 61.0% | 1.00x |
| `rtx4090_48gb` | `SOL` | 1/8/8 | 1 | **20** | 6.4% | 0.03x | 1 | **18** | 8.6% | 0.15x | 1 | **17** | 10.8% | 0.24x |
| `rtx4090` | `SOL` | 1/8/8 | 1 | **20** | 6.4% | 0.03x | 1 | **18** | 8.6% | 0.15x | 1 | **17** | 10.8% | 0.24x |
| `h800_sxm` | `SOL` | 1/8/8 | 1 | **60** | 15.7% | 0.08x | 1 | **56** | 17.3% | 0.44x | 1 | **52** | 19.0% | 0.72x |
| `ascend_950pr` | `SOL` | 1/4/4 | 4 | **81** | 7.7% | 0.10x | 3 | **62** | 14.0% | 0.49x | 2 | **46** | 18.1% | 0.64x |
| `l20` | `SOL` | 1/8/8 | 1 | **17** | 5.9% | 0.02x | 1 | **16** | 8.6% | 0.13x | 1 | **15** | 11.3% | 0.21x |
| `ppu_m530` | `SOL` | 1/64/64 | 104 | **2091** | 99.3% | 2.66x | 18 | **362** | 91.2% | 2.87x | 9 | **183** | 89.1% | 2.56x |
| `rtx_pro_5000` | `SOL` | 1/8/8 | 3 | **61** | 8.8% | 0.08x | 2 | **44** | 15.9% | 0.35x | 1 | **28** | 18.9% | 0.39x |
| `mi308x` | `SOL` | 1/8/8 | 62 | **1242** | 80.3% | 1.58x | 10 | **209** | 66.9% | 1.66x | 5 | **106** | 65.0% | 1.48x |
| `gb200` | `SOL` | 1/64/64 | 447 | **8941** | 54.1% | 11.38x | 74 | **1490** | 41.5% | 11.84x | 38 | **762** | 40.2% | 10.64x |
| `h20_96gb` | `SOL` | 1/8/8 | 39 | **786** | 68.9% | 1.00x | 5 | **114** | 51.6% | 0.91x | 2 | **69** | 61.3% | 0.96x |
| `rtx_pro_6000` | `SOL` | 1/8/8 | 3 | **72** | 9.2% | 0.09x | 3 | **61** | 14.0% | 0.48x | 2 | **45** | 17.5% | 0.63x |
| `h200_sxm` | `SOL` | 1/8/8 | 146 | **2926** | 47.4% | 3.72x | 24 | **487** | 35.4% | 3.86x | 12 | **246** | 34.0% | 3.44x |
| `b200_sxm` | `SOL` | 1/8/8 | 400 | **8014** | 52.7% | 10.20x | 65 | **1309** | 40.4% | 10.40x | 33 | **668** | 39.2% | 9.32x |
| `gb300` | `SOL` | 1/64/64 | 453 | **9073** | 53.3% | 11.55x | 74 | **1490** | 41.2% | 11.84x | 38 | **762** | 40.0% | 10.64x |
| `h20` | `EMPIRICAL` | 1/8/8 | 17 | **341** | 32.6% | 1.00x | 3 | **68** | 33.0% | 1.00x | 2 | **47** | 42.0% | 1.00x |
| `h20_96gb` | `EMPIRICAL` | 1/8/8 | 17 | **341** | 32.6% | 1.00x | 3 | **68** | 33.0% | 1.00x | 2 | **47** | 42.0% | 1.00x |
| `h200_sxm` | `EMPIRICAL` | 1/8/8 | 54 | **1082** | 20.6% | 3.18x | 9 | **183** | 16.5% | 2.69x | 4 | **85** | 15.1% | 1.80x |
| `b200_sxm` | `EMPIRICAL` | 1/8/8 | 219 | **4387** | 31.1% | 12.88x | 37 | **747** | 25.2% | 10.98x | 19 | **384** | 24.6% | 8.15x |
| `gb300` | `EMPIRICAL` | 1/64/64 | 263 | **5261** | 33.0% | 15.45x | 44 | **895** | 26.8% | 13.15x | 23 | **462** | 26.2% | 9.81x |
| `h800_sxm` | `EMPIRICAL` | 1/8/8 | 1 | **39** | 10.3% | 0.12x | 1 | **37** | 11.4% | 0.54x | 1 | **34** | 12.5% | 0.73x |
| `rtx_pro_6000` | `EMPIRICAL` | 1/8/8 | 2 | **41** | 7.0% | 0.12x | 1 | **24** | 9.5% | 0.36x | 1 | **22** | 11.2% | 0.47x |
| `ascend_950pr` | `EMPIRICAL` | 1/4/4 | 2 | **42** | 6.6% | 0.12x | 1 | **24** | 9.5% | 0.36x | 1 | **22** | 11.5% | 0.47x |
| `b300_sxm` | `EMPIRICAL` | 1/8/8 | 219 | **4387** | 30.3% | 12.88x | 37 | **747** | 25.0% | 10.98x | 19 | **384** | 24.5% | 8.15x |
| `rtx_pro_5000` | `EMPIRICAL` | 1/8/8 | 1 | **23** | 7.1% | 0.07x | 1 | **21** | 10.1% | 0.31x | 1 | **19** | 12.9% | 0.40x |
| `mi355x` | `EMPIRICAL` | 1/8/8 | 183 | **3668** | 30.2% | 10.77x | 36 | **724** | 23.6% | 10.64x | 18 | **372** | 22.7% | 7.90x |
| `h100_sxm` | `EMPIRICAL` | 1/8/8 | 1 | **39** | 10.2% | 0.12x | 1 | **37** | 11.3% | 0.54x | 1 | **34** | 12.4% | 0.73x |
| `mi308x` | `EMPIRICAL` | 1/8/8 | 31 | **623** | 42.7% | 1.83x | 5 | **104** | 35.8% | 1.53x | 3 | **65** | 41.7% | 1.37x |
| `l20` | `EMPIRICAL` | 1/8/8 | 1 | **12** | 4.2% | 0.04x | 1 | **11** | 6.2% | 0.17x | 1 | **11** | 8.1% | 0.22x |
| `rtx4090_48gb` | `EMPIRICAL` | 1/8/8 | 1 | **14** | 4.6% | 0.04x | 1 | **13** | 6.2% | 0.19x | 1 | **12** | 7.7% | 0.26x |
| `ppu_m530` | `EMPIRICAL` | 1/64/64 | 58 | **1166** | 57.6% | 3.42x | 9 | **185** | 49.2% | 2.72x | 4 | **88** | 45.9% | 1.88x |
| `rtx4090` | `EMPIRICAL` | 1/8/8 | 1 | **14** | 4.6% | 0.04x | 1 | **13** | 6.2% | 0.19x | 1 | **12** | 7.7% | 0.26x |
| `ppu_m890p` | `EMPIRICAL` | 1/64/64 | 100 | **2000** | 57.8% | 5.87x | 15 | **311** | 49.0% | 4.58x | 8 | **161** | 48.9% | 3.43x |
| `rtx5090` | `EMPIRICAL` | 1/8/8 | 1 | **29** | 8.6% | 0.09x | 1 | **27** | 10.9% | 0.39x | 1 | **24** | 13.1% | 0.52x |
| `ppu_m890l` | `EMPIRICAL` | 1/64/64 | 99 | **1983** | 61.5% | 5.82x | 15 | **311** | 52.6% | 4.58x | 8 | **161** | 52.5% | 3.43x |
| `gb200` | `EMPIRICAL` | 1/64/64 | 261 | **5227** | 33.7% | 15.35x | 44 | **895** | 26.9% | 13.15x | 23 | **462** | 26.3% | 9.81x |
| `ppu_zw810` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | — | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — | — | — | — |

# 执行总结 (decode)

> **模型**:deepseek-ai/DeepSeek-V3  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`nvfp4` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TPOT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TPOT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TPOT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `b300_sxm` | `SOL` | 401 | 50.0 ms | **8021** | 65 | 49.7 ms | **1309** | 33 | 49.4 ms | **668** |
| `ppu_m890p` | `SOL` | 173 | 49.9 ms | **3466** | 28 | 49.4 ms | **567** | 14 | 48.8 ms | **287** |
| `h100_sxm` | `SOL` | 1 | 16.7 ms | **60** | 1 | 17.9 ms | **56** | 1 | 19.2 ms | **52** |
| `rtx5090` | `SOL` | 1 | 22.9 ms | **44** | 1 | 25.0 ms | **40** | 1 | 27.5 ms | **36** |
| `mi355x` | `SOL` | 349 | 49.9 ms | **6989** | 64 | 50.0 ms | **1281** | 33 | 49.9 ms | **662** |
| `ppu_m890l` | `SOL` | 165 | 49.8 ms | **3316** | 28 | 49.4 ms | **567** | 14 | 48.8 ms | **287** |
| `h20` | `SOL` | 39 | 49.6 ms | **786** | 6 | 47.7 ms | **126** | 3 | 41.9 ms | **72** |
| `rtx4090_48gb` | `SOL` | 1 | 50.2 ms | **20** | 1 | 54.1 ms | **18** | 1 | 58.5 ms | **17** |
| `rtx4090` | `SOL` | 1 | 50.2 ms | **20** | 1 | 54.1 ms | **18** | 1 | 58.5 ms | **17** |
| `h800_sxm` | `SOL` | 1 | 16.7 ms | **60** | 1 | 17.9 ms | **56** | 1 | 19.2 ms | **52** |
| `ascend_950pr` | `SOL` | 4 | 49.4 ms | **81** | 3 | 48.7 ms | **62** | 2 | 43.8 ms | **46** |
| `l20` | `SOL` | 1 | 58.1 ms | **17** | 1 | 62.7 ms | **16** | 1 | 67.9 ms | **15** |
| `ppu_m530` | `SOL` | 104 | 49.7 ms | **2091** | 18 | 49.8 ms | **362** | 9 | 49.1 ms | **183** |
| `rtx_pro_5000` | `SOL` | 3 | 49.2 ms | **61** | 2 | 45.3 ms | **44** | 1 | 36.0 ms | **28** |
| `mi308x` | `SOL` | 62 | 49.9 ms | **1242** | 10 | 47.8 ms | **209** | 5 | 47.0 ms | **106** |
| `gb200` | `SOL` | 447 | 50.0 ms | **8941** | 74 | 49.7 ms | **1490** | 38 | 49.8 ms | **762** |
| `h20_96gb` | `SOL` | 39 | 49.6 ms | **786** | 5 | 43.8 ms | **114** | 2 | 29.1 ms | **69** |
| `rtx_pro_6000` | `SOL` | 3 | 41.9 ms | **72** | 3 | 49.3 ms | **61** | 2 | 44.2 ms | **45** |
| `h200_sxm` | `SOL` | 146 | 49.9 ms | **2926** | 24 | 49.3 ms | **487** | 12 | 48.7 ms | **246** |
| `b200_sxm` | `SOL` | 400 | 49.9 ms | **8014** | 65 | 49.7 ms | **1309** | 33 | 49.4 ms | **668** |
| `gb300` | `SOL` | 453 | 49.9 ms | **9073** | 74 | 49.7 ms | **1490** | 38 | 49.8 ms | **762** |
| `h20` | `EMPIRICAL` | 17 | 49.9 ms | **341** | 3 | 44.1 ms | **68** | 2 | 42.5 ms | **47** |
| `h20_96gb` | `EMPIRICAL` | 17 | 49.9 ms | **341** | 3 | 44.1 ms | **68** | 2 | 42.5 ms | **47** |
| `h200_sxm` | `EMPIRICAL` | 54 | 49.9 ms | **1082** | 9 | 49.1 ms | **183** | 4 | 47.3 ms | **85** |
| `b200_sxm` | `EMPIRICAL` | 219 | 49.9 ms | **4387** | 37 | 49.5 ms | **747** | 19 | 49.5 ms | **384** |
| `gb300` | `EMPIRICAL` | 263 | 50.0 ms | **5261** | 44 | 49.2 ms | **895** | 23 | 49.8 ms | **462** |
| `h800_sxm` | `EMPIRICAL` | 1 | 25.5 ms | **39** | 1 | 27.2 ms | **37** | 1 | 29.1 ms | **34** |
| `rtx_pro_6000` | `EMPIRICAL` | 2 | 48.4 ms | **41** | 1 | 41.3 ms | **24** | 1 | 45.3 ms | **22** |
| `ascend_950pr` | `EMPIRICAL` | 2 | 47.7 ms | **42** | 1 | 40.9 ms | **24** | 1 | 45.0 ms | **22** |
| `b300_sxm` | `EMPIRICAL` | 219 | 49.9 ms | **4387** | 37 | 49.5 ms | **747** | 19 | 49.5 ms | **384** |
| `rtx_pro_5000` | `EMPIRICAL` | 1 | 43.6 ms | **23** | 1 | 47.8 ms | **21** | 1 | 52.6 ms | **19** |
| `mi355x` | `EMPIRICAL` | 183 | 49.9 ms | **3668** | 36 | 49.7 ms | **724** | 18 | 48.4 ms | **372** |
| `h100_sxm` | `EMPIRICAL` | 1 | 25.5 ms | **39** | 1 | 27.1 ms | **37** | 1 | 29.1 ms | **34** |
| `mi308x` | `EMPIRICAL` | 31 | 49.7 ms | **623** | 5 | 48.1 ms | **104** | 3 | 46.4 ms | **65** |
| `l20` | `EMPIRICAL` | 1 | 80.9 ms | **12** | 1 | 87.4 ms | **11** | 1 | 94.8 ms | **11** |
| `rtx4090_48gb` | `EMPIRICAL` | 1 | 70.3 ms | **14** | 1 | 75.9 ms | **13** | 1 | 82.2 ms | **12** |
| `ppu_m530` | `EMPIRICAL` | 58 | 49.7 ms | **1166** | 9 | 48.6 ms | **185** | 4 | 45.3 ms | **88** |
| `rtx4090` | `EMPIRICAL` | 1 | 70.3 ms | **14** | 1 | 75.9 ms | **13** | 1 | 82.2 ms | **12** |
| `ppu_m890p` | `EMPIRICAL` | 100 | 50.0 ms | **2000** | 15 | 48.2 ms | **311** | 8 | 49.6 ms | **161** |
| `rtx5090` | `EMPIRICAL` | 1 | 34.3 ms | **29** | 1 | 37.4 ms | **27** | 1 | 41.0 ms | **24** |
| `ppu_m890l` | `EMPIRICAL` | 99 | 49.9 ms | **1983** | 15 | 48.2 ms | **311** | 8 | 49.6 ms | **161** |
| `gb200` | `EMPIRICAL` | 261 | 49.9 ms | **5227** | 44 | 49.2 ms | **895** | 23 | 49.8 ms | **462** |
| `ppu_zw810` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `b300_sxm` | `SOL` | 51.3% | 84.1% | 0% | 40.2% | 93.3% | 0% | 39.1% | 94.1% | 0% |
| `ppu_m890p` | `SOL` | 96.6% | 84.7% | 0% | 84.9% | 94.2% | 0% | 83.1% | 94.6% | 0% |
| `h100_sxm` | `SOL` | 15.5% | 85.2% | 0% | 17.2% | 86.2% | 0% | 18.8% | 87.2% | 0% |
| `rtx5090` | `SOL` | 12.9% | 88.2% | 0% | 16.3% | 89.2% | 0% | 19.5% | 90.2% | 0% |
| `mi355x` | `SOL` | 53.1% | 75.6% | 0% | 37.9% | 91.5% | 0% | 36.3% | 93.3% | 0% |
| `ppu_m890l` | `SOL` | 99.6% | 81.8% | 0% | 91.5% | 94.2% | 0% | 89.6% | 94.6% | 0% |
| `h20` | `SOL` | 68.9% | 67.5% | 0% | 55.8% | 71.2% | 0% | 61.0% | 68.3% | 0% |
| `rtx4090_48gb` | `SOL` | 6.4% | 94.3% | 0% | 8.6% | 94.7% | 0% | 10.8% | 95.1% | 0% |
| `rtx4090` | `SOL` | 6.4% | 94.3% | 0% | 8.6% | 94.7% | 0% | 10.8% | 95.1% | 0% |
| `h800_sxm` | `SOL` | 15.7% | 85.0% | 0% | 17.3% | 86.0% | 0% | 19.0% | 87.0% | 0% |
| `ascend_950pr` | `SOL` | 7.7% | 94.3% | 0% | 14.0% | 94.4% | 0% | 18.1% | 94.0% | 0% |
| `l20` | `SOL` | 5.9% | 95.0% | 0% | 8.6% | 95.3% | 0% | 11.3% | 95.7% | 0% |
| `ppu_m530` | `SOL` | 99.3% | 82.2% | 0% | 91.2% | 94.0% | 0% | 89.1% | 94.5% | 0% |
| `rtx_pro_5000` | `SOL` | 8.8% | 93.5% | 0% | 15.9% | 93.5% | 0% | 18.9% | 92.5% | 0% |
| `mi308x` | `SOL` | 80.3% | 57.7% | 0% | 66.9% | 62.2% | 0% | 65.0% | 63.0% | 0% |
| `gb200` | `SOL` | 54.1% | 81.1% | 0% | 41.5% | 93.0% | 0% | 40.2% | 94.1% | 0% |
| `h20_96gb` | `SOL` | 68.9% | 67.5% | 0% | 51.6% | 74.9% | 0% | 61.3% | 72.7% | 0% |
| `rtx_pro_6000` | `SOL` | 9.2% | 92.3% | 0% | 14.0% | 93.5% | 0% | 17.5% | 93.3% | 0% |
| `h200_sxm` | `SOL` | 47.4% | 87.1% | 0% | 35.4% | 93.7% | 0% | 34.0% | 94.3% | 0% |
| `b200_sxm` | `SOL` | 52.7% | 84.1% | 0% | 40.4% | 93.3% | 0% | 39.2% | 94.1% | 0% |
| `gb300` | `SOL` | 53.3% | 82.2% | 0% | 41.2% | 93.0% | 0% | 40.0% | 94.1% | 0% |
| `h20` | `EMPIRICAL` | 32.6% | 60.0% | 0% | 33.0% | 57.4% | 0% | 42.0% | 49.7% | 0% |
| `h20_96gb` | `EMPIRICAL` | 32.6% | 60.0% | 0% | 33.0% | 57.4% | 0% | 42.0% | 49.7% | 0% |
| `h200_sxm` | `EMPIRICAL` | 20.6% | 61.5% | 0% | 16.5% | 64.9% | 0% | 15.1% | 65.1% | 0% |
| `b200_sxm` | `EMPIRICAL` | 31.1% | 54.2% | 0% | 25.2% | 61.0% | 0% | 24.6% | 61.7% | 0% |
| `gb300` | `EMPIRICAL` | 33.0% | 50.8% | 0% | 26.8% | 58.9% | 0% | 26.2% | 59.9% | 0% |
| `h800_sxm` | `EMPIRICAL` | 10.3% | 55.7% | 0% | 11.4% | 56.6% | 0% | 12.5% | 57.5% | 0% |
| `rtx_pro_6000` | `EMPIRICAL` | 7.0% | 63.5% | 0% | 9.5% | 60.9% | 0% | 11.2% | 61.7% | 0% |
| `ascend_950pr` | `EMPIRICAL` | 6.6% | 64.3% | 0% | 9.5% | 61.4% | 0% | 11.5% | 62.2% | 0% |
| `b300_sxm` | `EMPIRICAL` | 30.3% | 54.2% | 0% | 25.0% | 61.0% | 0% | 24.5% | 61.7% | 0% |
| `rtx_pro_5000` | `EMPIRICAL` | 7.1% | 61.9% | 0% | 10.1% | 62.6% | 0% | 12.9% | 63.3% | 0% |
| `mi355x` | `EMPIRICAL` | 30.2% | 48.3% | 0% | 23.6% | 59.7% | 0% | 22.7% | 60.8% | 0% |
| `h100_sxm` | `EMPIRICAL` | 10.2% | 55.9% | 0% | 11.3% | 56.8% | 0% | 12.4% | 57.6% | 0% |
| `mi308x` | `EMPIRICAL` | 42.7% | 50.1% | 0% | 35.8% | 52.8% | 0% | 41.7% | 47.7% | 0% |
| `l20` | `EMPIRICAL` | 4.2% | 68.2% | 0% | 6.2% | 68.3% | 0% | 8.1% | 68.5% | 0% |
| `rtx4090_48gb` | `EMPIRICAL` | 4.6% | 67.3% | 0% | 6.2% | 67.5% | 0% | 7.7% | 67.7% | 0% |
| `ppu_m530` | `EMPIRICAL` | 57.6% | 56.8% | 0% | 49.2% | 60.8% | 0% | 45.9% | 60.6% | 0% |
| `rtx4090` | `EMPIRICAL` | 4.6% | 67.3% | 0% | 6.2% | 67.5% | 0% | 7.7% | 67.7% | 0% |
| `ppu_m890p` | `EMPIRICAL` | 57.8% | 56.2% | 0% | 49.0% | 60.2% | 0% | 48.9% | 60.7% | 0% |
| `rtx5090` | `EMPIRICAL` | 8.6% | 58.7% | 0% | 10.9% | 59.7% | 0% | 13.1% | 60.6% | 0% |
| `ppu_m890l` | `EMPIRICAL` | 61.5% | 55.9% | 0% | 52.6% | 60.2% | 0% | 52.5% | 60.7% | 0% |
| `gb200` | `EMPIRICAL` | 33.7% | 50.5% | 0% | 26.9% | 58.9% | 0% | 26.3% | 59.9% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TPOT ms | `b300_sxm` (SOL) tok/s/gpu | `ppu_m890p` (SOL) BS | `ppu_m890p` (SOL) TPOT ms | `ppu_m890p` (SOL) tok/s/gpu | `h100_sxm` (SOL) BS | `h100_sxm` (SOL) TPOT ms | `h100_sxm` (SOL) tok/s/gpu | `rtx5090` (SOL) BS | `rtx5090` (SOL) TPOT ms | `rtx5090` (SOL) tok/s/gpu | `mi355x` (SOL) BS | `mi355x` (SOL) TPOT ms | `mi355x` (SOL) tok/s/gpu | `ppu_m890l` (SOL) BS | `ppu_m890l` (SOL) TPOT ms | `ppu_m890l` (SOL) tok/s/gpu | `h20` (SOL) BS | `h20` (SOL) TPOT ms | `h20` (SOL) tok/s/gpu | `rtx4090_48gb` (SOL) BS | `rtx4090_48gb` (SOL) TPOT ms | `rtx4090_48gb` (SOL) tok/s/gpu | `rtx4090` (SOL) BS | `rtx4090` (SOL) TPOT ms | `rtx4090` (SOL) tok/s/gpu | `h800_sxm` (SOL) BS | `h800_sxm` (SOL) TPOT ms | `h800_sxm` (SOL) tok/s/gpu | `ascend_950pr` (SOL) BS | `ascend_950pr` (SOL) TPOT ms | `ascend_950pr` (SOL) tok/s/gpu | `l20` (SOL) BS | `l20` (SOL) TPOT ms | `l20` (SOL) tok/s/gpu | `ppu_m530` (SOL) BS | `ppu_m530` (SOL) TPOT ms | `ppu_m530` (SOL) tok/s/gpu | `rtx_pro_5000` (SOL) BS | `rtx_pro_5000` (SOL) TPOT ms | `rtx_pro_5000` (SOL) tok/s/gpu | `mi308x` (SOL) BS | `mi308x` (SOL) TPOT ms | `mi308x` (SOL) tok/s/gpu | `gb200` (SOL) BS | `gb200` (SOL) TPOT ms | `gb200` (SOL) tok/s/gpu | `h20_96gb` (SOL) BS | `h20_96gb` (SOL) TPOT ms | `h20_96gb` (SOL) tok/s/gpu | `rtx_pro_6000` (SOL) BS | `rtx_pro_6000` (SOL) TPOT ms | `rtx_pro_6000` (SOL) tok/s/gpu | `h200_sxm` (SOL) BS | `h200_sxm` (SOL) TPOT ms | `h200_sxm` (SOL) tok/s/gpu | `b200_sxm` (SOL) BS | `b200_sxm` (SOL) TPOT ms | `b200_sxm` (SOL) tok/s/gpu | `gb300` (SOL) BS | `gb300` (SOL) TPOT ms | `gb300` (SOL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TPOT ms | `h20` (EMPIRICAL) tok/s/gpu | `h20_96gb` (EMPIRICAL) BS | `h20_96gb` (EMPIRICAL) TPOT ms | `h20_96gb` (EMPIRICAL) tok/s/gpu | `h200_sxm` (EMPIRICAL) BS | `h200_sxm` (EMPIRICAL) TPOT ms | `h200_sxm` (EMPIRICAL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TPOT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu | `gb300` (EMPIRICAL) BS | `gb300` (EMPIRICAL) TPOT ms | `gb300` (EMPIRICAL) tok/s/gpu | `h800_sxm` (EMPIRICAL) BS | `h800_sxm` (EMPIRICAL) TPOT ms | `h800_sxm` (EMPIRICAL) tok/s/gpu | `rtx_pro_6000` (EMPIRICAL) BS | `rtx_pro_6000` (EMPIRICAL) TPOT ms | `rtx_pro_6000` (EMPIRICAL) tok/s/gpu | `ascend_950pr` (EMPIRICAL) BS | `ascend_950pr` (EMPIRICAL) TPOT ms | `ascend_950pr` (EMPIRICAL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TPOT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `rtx_pro_5000` (EMPIRICAL) BS | `rtx_pro_5000` (EMPIRICAL) TPOT ms | `rtx_pro_5000` (EMPIRICAL) tok/s/gpu | `mi355x` (EMPIRICAL) BS | `mi355x` (EMPIRICAL) TPOT ms | `mi355x` (EMPIRICAL) tok/s/gpu | `h100_sxm` (EMPIRICAL) BS | `h100_sxm` (EMPIRICAL) TPOT ms | `h100_sxm` (EMPIRICAL) tok/s/gpu | `mi308x` (EMPIRICAL) BS | `mi308x` (EMPIRICAL) TPOT ms | `mi308x` (EMPIRICAL) tok/s/gpu | `l20` (EMPIRICAL) BS | `l20` (EMPIRICAL) TPOT ms | `l20` (EMPIRICAL) tok/s/gpu | `rtx4090_48gb` (EMPIRICAL) BS | `rtx4090_48gb` (EMPIRICAL) TPOT ms | `rtx4090_48gb` (EMPIRICAL) tok/s/gpu | `ppu_m530` (EMPIRICAL) BS | `ppu_m530` (EMPIRICAL) TPOT ms | `ppu_m530` (EMPIRICAL) tok/s/gpu | `rtx4090` (EMPIRICAL) BS | `rtx4090` (EMPIRICAL) TPOT ms | `rtx4090` (EMPIRICAL) tok/s/gpu | `ppu_m890p` (EMPIRICAL) BS | `ppu_m890p` (EMPIRICAL) TPOT ms | `ppu_m890p` (EMPIRICAL) tok/s/gpu | `rtx5090` (EMPIRICAL) BS | `rtx5090` (EMPIRICAL) TPOT ms | `rtx5090` (EMPIRICAL) tok/s/gpu | `ppu_m890l` (EMPIRICAL) BS | `ppu_m890l` (EMPIRICAL) TPOT ms | `ppu_m890l` (EMPIRICAL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TPOT ms | `gb200` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 401 | 50.0 | **8021** | 173 | 49.9 | **3466** | 1 | 16.7 | **60** | 1 | 22.9 | **44** | 349 | 49.9 | **6989** | 165 | 49.8 | **3316** | 39 | 49.6 | **786** | 1 | 50.2 | **20** | 1 | 50.2 | **20** | 1 | 16.7 | **60** | 4 | 49.4 | **81** | 1 | 58.1 | **17** | 104 | 49.7 | **2091** | 3 | 49.2 | **61** | 62 | 49.9 | **1242** | 447 | 50.0 | **8941** | 39 | 49.6 | **786** | 3 | 41.9 | **72** | 146 | 49.9 | **2926** | 400 | 49.9 | **8014** | 453 | 49.9 | **9073** | 17 | 49.9 | **341** | 17 | 49.9 | **341** | 54 | 49.9 | **1082** | 219 | 49.9 | **4387** | 263 | 50.0 | **5261** | 1 | 25.5 | **39** | 2 | 48.4 | **41** | 2 | 47.7 | **42** | 219 | 49.9 | **4387** | 1 | 43.6 | **23** | 183 | 49.9 | **3668** | 1 | 25.5 | **39** | 31 | 49.7 | **623** | 1 | 80.9 | **12** | 1 | 70.3 | **14** | 58 | 49.7 | **1166** | 1 | 70.3 | **14** | 100 | 50.0 | **2000** | 1 | 34.3 | **29** | 99 | 49.9 | **1983** | 261 | 49.9 | **5227** |
| 32000 | 65 | 49.7 | **1309** | 28 | 49.4 | **567** | 1 | 17.9 | **56** | 1 | 25.0 | **40** | 64 | 50.0 | **1281** | 28 | 49.4 | **567** | 6 | 47.7 | **126** | 1 | 54.1 | **18** | 1 | 54.1 | **18** | 1 | 17.9 | **56** | 3 | 48.7 | **62** | 1 | 62.7 | **16** | 18 | 49.8 | **362** | 2 | 45.3 | **44** | 10 | 47.8 | **209** | 74 | 49.7 | **1490** | 5 | 43.8 | **114** | 3 | 49.3 | **61** | 24 | 49.3 | **487** | 65 | 49.7 | **1309** | 74 | 49.7 | **1490** | 3 | 44.1 | **68** | 3 | 44.1 | **68** | 9 | 49.1 | **183** | 37 | 49.5 | **747** | 44 | 49.2 | **895** | 1 | 27.2 | **37** | 1 | 41.3 | **24** | 1 | 40.9 | **24** | 37 | 49.5 | **747** | 1 | 47.8 | **21** | 36 | 49.7 | **724** | 1 | 27.1 | **37** | 5 | 48.1 | **104** | 1 | 87.4 | **11** | 1 | 75.9 | **13** | 9 | 48.6 | **185** | 1 | 75.9 | **13** | 15 | 48.2 | **311** | 1 | 37.4 | **27** | 15 | 48.2 | **311** | 44 | 49.2 | **895** |
| 64000 | 33 | 49.4 | **668** | 14 | 48.8 | **287** | 1 | 19.2 | **52** | 1 | 27.5 | **36** | 33 | 49.9 | **662** | 14 | 48.8 | **287** | 3 | 41.9 | **72** | 1 | 58.5 | **17** | 1 | 58.5 | **17** | 1 | 19.2 | **52** | 2 | 43.8 | **46** | 1 | 67.9 | **15** | 9 | 49.1 | **183** | 1 | 36.0 | **28** | 5 | 47.0 | **106** | 38 | 49.8 | **762** | 2 | 29.1 | **69** | 2 | 44.2 | **45** | 12 | 48.7 | **246** | 33 | 49.4 | **668** | 38 | 49.8 | **762** | 2 | 42.5 | **47** | 2 | 42.5 | **47** | 4 | 47.3 | **85** | 19 | 49.5 | **384** | 23 | 49.8 | **462** | 1 | 29.1 | **34** | 1 | 45.3 | **22** | 1 | 45.0 | **22** | 19 | 49.5 | **384** | 1 | 52.6 | **19** | 18 | 48.4 | **372** | 1 | 29.1 | **34** | 3 | 46.4 | **65** | 1 | 94.8 | **11** | 1 | 82.2 | **12** | 4 | 45.3 | **88** | 1 | 82.2 | **12** | 8 | 49.6 | **161** | 1 | 41.0 | **24** | 8 | 49.6 | **161** | 23 | 49.8 | **462** |
# 各 ISL 详细拆解

## ISL=4000, `b300_sxm` (SOL), BS=401, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.210 | 70.4% | `generation_attention` (query_wideep_generation_mla, memory): attn b=401 s=4176 n=?/n_kv=? h=?  → 单次 **0.5759 ms** × 61 层 = **35.129 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 401×2112×7168 (nvfp4)  → 单次 **0.0013 ms** × 61 层 = **0.081 ms** |
| Logits + Other | 0.001 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 5,748,736B  → 单次 **0.0007 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 0.213 | 0.4% | `generation_add_norm_1` (query_mem_op, memory): mem-op 22,994,944B  → 单次 **0.0029 ms** × 61 层 = **0.175 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 4,927,488B  → 单次 **0.0006 ms** × 61 层 = **0.038 ms** |
| * GEMM | 0.305 | 0.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 401×4096×7168 (nvfp4)  → 单次 **0.0024 ms** × 61 层 = **0.145 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 401×2112×7168 (nvfp4)  → 单次 **0.0013 ms** × 61 层 = **0.081 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 401×7168×2048 (nvfp4)  → 单次 **0.0013 ms** × 61 层 = **0.079 ms** |
| * MoE Communication | 7.941 | 15.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=401·topk=8, H=7168, D+C=22,994,944+45,989,888B, intra on bw=900,000,000,000B/s  → 单次 **0.1302 ms** × 61 层 = **7.941 ms** |
| * MoE Compute | 6.326 | 12.7% | `generation_moe` (query_moe, memory): MoE tok=3208·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1037 ms** × 61 层 = **6.326 ms** |
| **总计** | **49.996** | **100%** | |

> 通信合计:7.94 ms(15.9%)  — 计算合计:42.05 ms(84.1%)  — 通信/计算 = 0.19×

## ISL=4000, `ppu_m890p` (SOL), BS=173, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 39.361 | 78.8% | `generation_attention` (query_wideep_generation_mla, memory): attn b=173 s=4176 n=?/n_kv=? h=?  → 单次 **0.6421 ms** × 61 层 = **39.168 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, compute): GEMM 173×2112×7168 (nvfp4)  → 单次 **0.0032 ms** × 61 层 = **0.192 ms** |
| Logits + Other | 0.001 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 2,480,128B  → 单次 **0.0007 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 0.216 | 0.4% | `generation_add_norm_1` (query_mem_op, memory): mem-op 9,920,512B  → 单次 **0.0029 ms** × 61 层 = **0.178 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 2,125,824B  → 单次 **0.0006 ms** × 61 层 = **0.038 ms** |
| * GEMM | 0.752 | 1.5% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 173×4096×7168 (nvfp4)  → 单次 **0.0061 ms** × 61 层 = **0.373 ms**<br>`generation_downscale_gemm` (query_gemm, compute): GEMM 173×2112×7168 (nvfp4)  → 单次 **0.0032 ms** × 61 层 = **0.192 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 173×7168×2048 (nvfp4)  → 单次 **0.0031 ms** × 61 层 = **0.187 ms** |
| * MoE Communication | 5.110 | 10.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=173·topk=8, H=7168, D+C=9,920,512+19,841,024B, intra on bw=800,000,000,000B/s  → 单次 **0.0838 ms** × 61 层 = **5.110 ms** |
| * MoE Compute | 4.480 | 9.0% | `generation_moe` (query_moe, compute): MoE tok=11072·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0734 ms** × 61 层 = **4.480 ms** |
| **总计** | **49.919** | **100%** | |

> 通信合计:5.11 ms(10.2%)  — 计算合计:44.81 ms(89.8%)  — 通信/计算 = 0.11×

## ISL=4000, `h100_sxm` (SOL), BS=1, TPOT=16.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.732 | 40.3% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.1058 ms** × 61 层 = **6.457 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0045 ms** × 61 层 = **0.276 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 1.078 | 6.5% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×4096×7168 (fp8)  → 单次 **0.0088 ms** × 61 层 = **0.535 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0045 ms** × 61 层 = **0.276 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×2048 (fp8)  → 单次 **0.0044 ms** × 61 层 = **0.267 ms** |
| * MoE Communication | 2.467 | 14.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=450,000,000,000B/s  → 单次 **0.0404 ms** × 61 层 = **2.467 ms** |
| * MoE Compute | 6.418 | 38.4% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1052 ms** × 61 层 = **6.418 ms** |
| **总计** | **16.698** | **100%** | |

> 通信合计:2.47 ms(14.8%)  — 计算合计:14.23 ms(85.2%)  — 通信/计算 = 0.17×

## ISL=4000, `rtx5090` (SOL), BS=1, TPOT=22.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 12.305 | 53.8% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.1970 ms** × 61 层 = **12.016 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0047 ms** × 61 层 = **0.289 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 1.129 | 4.9% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×4096×7168 (nvfp4)  → 单次 **0.0092 ms** × 61 层 = **0.560 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0047 ms** × 61 层 = **0.289 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×2048 (nvfp4)  → 单次 **0.0046 ms** × 61 层 = **0.280 ms** |
| * MoE Communication | 2.697 | 11.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=48,000,000,000B/s  → 单次 **0.0442 ms** × 61 层 = **2.697 ms** |
| * MoE Compute | 6.719 | 29.4% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1102 ms** × 61 层 = **6.719 ms** |
| **总计** | **22.853** | **100%** | |

> 通信合计:2.70 ms(11.8%)  — 计算合计:20.16 ms(88.2%)  — 通信/计算 = 0.13×

## ISL=4000, `mi355x` (SOL), BS=349, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.993 | 62.1% | `generation_attention` (query_wideep_generation_mla, memory): attn b=349 s=4176 n=?/n_kv=? h=?  → 单次 **0.5068 ms** × 61 层 = **30.914 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 349×2112×7168 (nvfp4)  → 单次 **0.0013 ms** × 61 层 = **0.079 ms** |
| Logits + Other | 0.001 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 5,003,264B  → 单次 **0.0006 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 0.185 | 0.4% | `generation_add_norm_1` (query_mem_op, memory): mem-op 20,013,056B  → 单次 **0.0025 ms** × 61 层 = **0.153 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 4,288,512B  → 单次 **0.0005 ms** × 61 层 = **0.033 ms** |
| * GEMM | 0.298 | 0.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 349×4096×7168 (nvfp4)  → 单次 **0.0023 ms** × 61 层 = **0.143 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 349×2112×7168 (nvfp4)  → 单次 **0.0013 ms** × 61 层 = **0.079 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 349×7168×2048 (nvfp4)  → 单次 **0.0013 ms** × 61 层 = **0.077 ms** |
| * MoE Communication | 12.174 | 24.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=349·topk=8, H=7168, D+C=20,013,056+40,026,112B, intra on bw=5.375e+11B/s  → 单次 **0.1996 ms** × 61 层 = **12.174 ms** |
| * MoE Compute | 6.290 | 12.6% | `generation_moe` (query_moe, memory): MoE tok=2792·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1031 ms** × 61 层 = **6.290 ms** |
| **总计** | **49.941** | **100%** | |

> 通信合计:12.17 ms(24.4%)  — 计算合计:37.77 ms(75.6%)  — 通信/计算 = 0.32×

## ISL=4000, `ppu_m890l` (SOL), BS=165, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 39.163 | 78.7% | `generation_attention` (query_wideep_generation_mla, compute): attn b=165 s=4176 n=?/n_kv=? h=?  → 单次 **0.6388 ms** × 61 层 = **38.964 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, compute): GEMM 165×2112×7168 (nvfp4)  → 单次 **0.0033 ms** × 61 层 = **0.199 ms** |
| Logits + Other | 0.001 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 2,365,440B  → 单次 **0.0007 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 0.206 | 0.4% | `generation_add_norm_1` (query_mem_op, memory): mem-op 9,461,760B  → 单次 **0.0028 ms** × 61 层 = **0.170 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 2,027,520B  → 单次 **0.0006 ms** × 61 层 = **0.036 ms** |
| * GEMM | 0.778 | 1.6% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 165×4096×7168 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.386 ms**<br>`generation_downscale_gemm` (query_gemm, compute): GEMM 165×2112×7168 (nvfp4)  → 单次 **0.0033 ms** × 61 层 = **0.199 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 165×7168×2048 (nvfp4)  → 单次 **0.0032 ms** × 61 层 = **0.193 ms** |
| * MoE Communication | 4.986 | 10.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=165·topk=8, H=7168, D+C=9,461,760+18,923,520B, intra on bw=800,000,000,000B/s  → 单次 **0.0817 ms** × 61 层 = **4.986 ms** |
| * MoE Compute | 4.629 | 9.3% | `generation_moe` (query_moe, compute): MoE tok=10560·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0759 ms** × 61 层 = **4.629 ms** |
| **总计** | **49.763** | **100%** | |

> 通信合计:4.99 ms(10.0%)  — 计算合计:44.78 ms(90.0%)  — 通信/计算 = 0.11×

## ISL=4000, `h20` (SOL), BS=39, TPOT=49.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.077 | 48.5% | `generation_attention` (query_wideep_generation_mla, compute): attn b=39 s=4176 n=?/n_kv=? h=?  → 单次 **0.3907 ms** × 61 层 = **23.833 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, compute): GEMM 39×2112×7168 (fp8)  → 单次 **0.0040 ms** × 61 层 = **0.243 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 559,104B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.040 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 2,236,416B  → 单次 **0.0005 ms** × 61 层 = **0.033 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 479,232B  → 单次 **0.0001 ms** × 61 层 = **0.007 ms** |
| * GEMM | 0.951 | 1.9% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 39×4096×7168 (fp8)  → 单次 **0.0077 ms** × 61 层 = **0.472 ms**<br>`generation_downscale_gemm` (query_gemm, compute): GEMM 39×2112×7168 (fp8)  → 单次 **0.0040 ms** × 61 层 = **0.243 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 39×7168×2048 (fp8)  → 单次 **0.0039 ms** × 61 层 = **0.236 ms** |
| * MoE Communication | 3.510 | 7.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=39·topk=8, H=7168, D+C=2,236,416+4,472,832B, intra on bw=450,000,000,000B/s  → 单次 **0.0575 ms** × 61 层 = **3.510 ms** |
| * MoE Compute | 21.062 | 42.4% | `generation_moe` (query_moe, memory): MoE tok=312·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.3453 ms** × 61 层 = **21.062 ms** |
| **总计** | **49.641** | **100%** | |

> 通信合计:3.51 ms(7.1%)  — 计算合计:46.13 ms(92.9%)  — 通信/计算 = 0.08×

## ISL=4000, `rtx4090_48gb` (SOL), BS=1, TPOT=50.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 22.375 | 44.6% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.3518 ms** × 61 层 = **21.458 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0150 ms** × 61 层 = **0.917 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.004 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 3.583 | 7.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×4096×7168 (fp8)  → 单次 **0.0291 ms** × 61 层 = **1.777 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0150 ms** × 61 层 = **0.917 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×2048 (fp8)  → 单次 **0.0146 ms** × 61 层 = **0.889 ms** |
| * MoE Communication | 2.881 | 5.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=28,000,000,000B/s  → 单次 **0.0472 ms** × 61 层 = **2.881 ms** |
| * MoE Compute | 21.331 | 42.5% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.3497 ms** × 61 层 = **21.331 ms** |
| **总计** | **50.174** | **100%** | |

> 通信合计:2.88 ms(5.7%)  — 计算合计:47.29 ms(94.3%)  — 通信/计算 = 0.06×

## ISL=4000, `rtx4090` (SOL), BS=1, TPOT=50.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 22.375 | 44.6% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.3518 ms** × 61 层 = **21.458 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0150 ms** × 61 层 = **0.917 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.004 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 3.583 | 7.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×4096×7168 (fp8)  → 单次 **0.0291 ms** × 61 层 = **1.777 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0150 ms** × 61 层 = **0.917 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×2048 (fp8)  → 单次 **0.0146 ms** × 61 层 = **0.889 ms** |
| * MoE Communication | 2.881 | 5.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=28,000,000,000B/s  → 单次 **0.0472 ms** × 61 层 = **2.881 ms** |
| * MoE Compute | 21.331 | 42.5% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.3497 ms** × 61 层 = **21.331 ms** |
| **总计** | **50.174** | **100%** | |

> 通信合计:2.88 ms(5.7%)  — 计算合计:47.29 ms(94.3%)  — 通信/计算 = 0.06×

## ISL=4000, `h800_sxm` (SOL), BS=1, TPOT=16.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.732 | 40.2% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.1058 ms** × 61 层 = **6.457 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0045 ms** × 61 层 = **0.276 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 1.078 | 6.4% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×4096×7168 (fp8)  → 单次 **0.0088 ms** × 61 层 = **0.535 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0045 ms** × 61 层 = **0.276 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×2048 (fp8)  → 单次 **0.0044 ms** × 61 层 = **0.267 ms** |
| * MoE Communication | 2.502 | 15.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=200,000,000,000B/s  → 单次 **0.0410 ms** × 61 层 = **2.502 ms** |
| * MoE Compute | 6.418 | 38.4% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1052 ms** × 61 层 = **6.418 ms** |
| **总计** | **16.732** | **100%** | |

> 通信合计:2.50 ms(15.0%)  — 计算合计:14.23 ms(85.0%)  — 通信/计算 = 0.18×

## ISL=4000, `ascend_950pr` (SOL), BS=4, TPOT=49.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.059 | 30.5% | `generation_attention` (query_wideep_generation_mla, memory): attn b=4 s=4176 n=?/n_kv=? h=?  → 单次 **0.2415 ms** × 61 层 = **14.734 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 4×2112×7168 (nvfp4)  → 单次 **0.0053 ms** × 61 层 = **0.325 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.011 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 229,376B  → 单次 **0.0001 ms** × 61 层 = **0.009 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| * GEMM | 1.272 | 2.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 4×4096×7168 (nvfp4)  → 单次 **0.0103 ms** × 61 层 = **0.631 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 4×2112×7168 (nvfp4)  → 单次 **0.0053 ms** × 61 层 = **0.325 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 4×7168×2048 (nvfp4)  → 单次 **0.0052 ms** × 61 层 = **0.316 ms** |
| * MoE Communication | 2.840 | 5.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=4·topk=8, H=7168, D+C=229,376+458,752B, intra on bw=1.500e+11B/s  → 单次 **0.0466 ms** × 61 层 = **2.840 ms** |
| * MoE Compute | 30.237 | 61.2% | `generation_moe` (query_moe, memory): MoE tok=16·topk=8, H=7168, I=2048, E=256/EP=4  → 单次 **0.4957 ms** × 61 层 = **30.237 ms** |
| **总计** | **49.418** | **100%** | |

> 通信合计:2.84 ms(5.7%)  — 计算合计:46.58 ms(94.3%)  — 通信/计算 = 0.06×

## ISL=4000, `l20` (SOL), BS=1, TPOT=58.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 26.104 | 44.9% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.4104 ms** × 61 层 = **25.034 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0175 ms** × 61 层 = **1.069 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.005 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.004 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 4.180 | 7.2% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×4096×7168 (fp8)  → 单次 **0.0340 ms** × 61 层 = **2.074 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0175 ms** × 61 层 = **1.069 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×2048 (fp8)  → 单次 **0.0170 ms** × 61 层 = **1.037 ms** |
| * MoE Communication | 2.934 | 5.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=25,000,000,000B/s  → 单次 **0.0481 ms** × 61 层 = **2.934 ms** |
| * MoE Compute | 24.886 | 42.8% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.4080 ms** × 61 层 = **24.886 ms** |
| **总计** | **58.109** | **100%** | |

> 通信合计:2.93 ms(5.0%)  — 计算合计:55.18 ms(95.0%)  — 通信/计算 = 0.05×

## ISL=4000, `ppu_m530` (SOL), BS=104, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 38.467 | 77.3% | `generation_attention` (query_wideep_generation_mla, compute): attn b=104 s=4176 n=?/n_kv=? h=?  → 单次 **0.6268 ms** × 61 层 = **38.237 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 104×2112×7168 (nvfp4)  → 单次 **0.0038 ms** × 61 层 = **0.230 ms** |
| Logits + Other | 0.001 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 1,490,944B  → 单次 **0.0006 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 0.184 | 0.4% | `generation_add_norm_1` (query_mem_op, memory): mem-op 5,963,776B  → 单次 **0.0025 ms** × 61 层 = **0.152 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 1,277,952B  → 单次 **0.0005 ms** × 61 层 = **0.032 ms** |
| * GEMM | 0.890 | 1.8% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 104×4096×7168 (nvfp4)  → 单次 **0.0072 ms** × 61 层 = **0.437 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 104×2112×7168 (nvfp4)  → 单次 **0.0038 ms** × 61 层 = **0.230 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 104×7168×2048 (nvfp4)  → 单次 **0.0037 ms** × 61 层 = **0.224 ms** |
| * MoE Communication | 5.650 | 11.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=104·topk=8, H=7168, D+C=5,963,776+11,927,552B, intra on bw=400,000,000,000B/s  → 单次 **0.0926 ms** × 61 层 = **5.650 ms** |
| * MoE Compute | 4.552 | 9.2% | `generation_moe` (query_moe, compute): MoE tok=6656·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0746 ms** × 61 层 = **4.552 ms** |
| **总计** | **49.744** | **100%** | |

> 通信合计:5.65 ms(11.4%)  — 计算合计:44.09 ms(88.6%)  — 通信/计算 = 0.13×

## ISL=4000, `rtx_pro_5000` (SOL), BS=3, TPOT=49.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.445 | 35.5% | `generation_attention` (query_wideep_generation_mla, memory): attn b=3 s=4176 n=?/n_kv=? h=?  → 单次 **0.2796 ms** × 61 层 = **17.058 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 3×2112×7168 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.387 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 43,008B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.009 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 172,032B  → 单次 **0.0001 ms** × 61 层 = **0.008 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 36,864B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| * GEMM | 1.513 | 3.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 3×4096×7168 (nvfp4)  → 单次 **0.0123 ms** × 61 层 = **0.750 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 3×2112×7168 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.387 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 3×7168×2048 (nvfp4)  → 单次 **0.0062 ms** × 61 层 = **0.375 ms** |
| * MoE Communication | 3.212 | 6.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=3·topk=8, H=7168, D+C=172,032+344,064B, intra on bw=48,000,000,000B/s  → 单次 **0.0526 ms** × 61 层 = **3.212 ms** |
| * MoE Compute | 26.997 | 54.9% | `generation_moe` (query_moe, memory): MoE tok=24·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.4426 ms** × 61 层 = **26.997 ms** |
| **总计** | **49.176** | **100%** | |

> 通信合计:3.21 ms(6.5%)  — 计算合计:45.96 ms(93.5%)  — 通信/计算 = 0.07×

## ISL=4000, `mi308x` (SOL), BS=62, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.905 | 55.9% | `generation_attention` (query_wideep_generation_mla, compute): attn b=62 s=4176 n=?/n_kv=? h=?  → 单次 **0.4528 ms** × 61 层 = **27.623 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, compute): GEMM 62×2112×7168 (fp8)  → 单次 **0.0046 ms** × 61 层 = **0.282 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 888,832B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.050 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 3,555,328B  → 单次 **0.0007 ms** × 61 层 = **0.041 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 761,856B  → 单次 **0.0001 ms** × 61 层 = **0.009 ms** |
| * GEMM | 1.103 | 2.2% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 62×4096×7168 (fp8)  → 单次 **0.0090 ms** × 61 层 = **0.547 ms**<br>`generation_downscale_gemm` (query_gemm, compute): GEMM 62×2112×7168 (fp8)  → 单次 **0.0046 ms** × 61 层 = **0.282 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 62×7168×2048 (fp8)  → 单次 **0.0045 ms** × 61 层 = **0.273 ms** |
| * MoE Communication | 4.515 | 9.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=62·topk=8, H=7168, D+C=3,555,328+7,110,656B, intra on bw=4.480e+11B/s  → 单次 **0.0740 ms** × 61 层 = **4.515 ms** |
| * MoE Compute | 16.337 | 32.7% | `generation_moe` (query_moe, memory): MoE tok=496·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.2678 ms** × 61 层 = **16.337 ms** |
| **总计** | **49.910** | **100%** | |

> 通信合计:4.51 ms(9.0%)  — 计算合计:45.39 ms(91.0%)  — 通信/计算 = 0.10×

## ISL=4000, `gb200` (SOL), BS=447, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 38.941 | 77.9% | `generation_attention` (query_wideep_generation_mla, memory): attn b=447 s=4176 n=?/n_kv=? h=?  → 单次 **0.6370 ms** × 61 层 = **38.858 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 447×2112×7168 (nvfp4)  → 单次 **0.0014 ms** × 61 层 = **0.083 ms** |
| Logits + Other | 0.001 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 6,408,192B  → 单次 **0.0008 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 0.237 | 0.5% | `generation_add_norm_1` (query_mem_op, memory): mem-op 25,632,768B  → 单次 **0.0032 ms** × 61 层 = **0.195 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 5,492,736B  → 单次 **0.0007 ms** × 61 层 = **0.042 ms** |
| * GEMM | 0.323 | 0.6% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 447×4096×7168 (nvfp4)  → 单次 **0.0026 ms** × 61 层 = **0.160 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 447×2112×7168 (nvfp4)  → 单次 **0.0014 ms** × 61 层 = **0.083 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 447×7168×2048 (nvfp4)  → 单次 **0.0013 ms** × 61 层 = **0.081 ms** |
| * MoE Communication | 8.572 | 17.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=447·topk=8, H=7168, D+C=25,632,768+51,265,536B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.1405 ms** × 61 层 = **8.572 ms** |
| * MoE Compute | 1.921 | 3.8% | `generation_moe` (query_moe, compute): MoE tok=28608·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0315 ms** × 61 层 = **1.921 ms** |
| **总计** | **49.995** | **100%** | |

> 通信合计:8.57 ms(17.1%)  — 计算合计:41.42 ms(82.9%)  — 通信/计算 = 0.21×

## ISL=4000, `h20_96gb` (SOL), BS=39, TPOT=49.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.077 | 48.5% | `generation_attention` (query_wideep_generation_mla, compute): attn b=39 s=4176 n=?/n_kv=? h=?  → 单次 **0.3907 ms** × 61 层 = **23.833 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, compute): GEMM 39×2112×7168 (fp8)  → 单次 **0.0040 ms** × 61 层 = **0.243 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 559,104B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.040 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 2,236,416B  → 单次 **0.0005 ms** × 61 层 = **0.033 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 479,232B  → 单次 **0.0001 ms** × 61 层 = **0.007 ms** |
| * GEMM | 0.951 | 1.9% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 39×4096×7168 (fp8)  → 单次 **0.0077 ms** × 61 层 = **0.472 ms**<br>`generation_downscale_gemm` (query_gemm, compute): GEMM 39×2112×7168 (fp8)  → 单次 **0.0040 ms** × 61 层 = **0.243 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 39×7168×2048 (fp8)  → 单次 **0.0039 ms** × 61 层 = **0.236 ms** |
| * MoE Communication | 3.510 | 7.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=39·topk=8, H=7168, D+C=2,236,416+4,472,832B, intra on bw=450,000,000,000B/s  → 单次 **0.0575 ms** × 61 层 = **3.510 ms** |
| * MoE Compute | 21.062 | 42.4% | `generation_moe` (query_moe, memory): MoE tok=312·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.3453 ms** × 61 层 = **21.062 ms** |
| **总计** | **49.641** | **100%** | |

> 通信合计:3.51 ms(7.1%)  — 计算合计:46.13 ms(92.9%)  — 通信/计算 = 0.08×

## ISL=4000, `rtx_pro_6000` (SOL), BS=3, TPOT=41.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14.681 | 35.0% | `generation_attention` (query_wideep_generation_mla, memory): attn b=3 s=4176 n=?/n_kv=? h=?  → 单次 **0.2353 ms** × 61 层 = **14.355 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 3×2112×7168 (nvfp4)  → 单次 **0.0053 ms** × 61 层 = **0.326 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 43,008B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.008 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 172,032B  → 单次 **0.0001 ms** × 61 层 = **0.007 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 36,864B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 1.273 | 3.0% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 3×4096×7168 (nvfp4)  → 单次 **0.0104 ms** × 61 层 = **0.632 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 3×2112×7168 (nvfp4)  → 单次 **0.0053 ms** × 61 层 = **0.326 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 3×7168×2048 (nvfp4)  → 单次 **0.0052 ms** × 61 层 = **0.316 ms** |
| * MoE Communication | 3.212 | 7.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=3·topk=8, H=7168, D+C=172,032+344,064B, intra on bw=48,000,000,000B/s  → 单次 **0.0526 ms** × 61 层 = **3.212 ms** |
| * MoE Compute | 22.720 | 54.2% | `generation_moe` (query_moe, memory): MoE tok=24·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.3725 ms** × 61 层 = **22.720 ms** |
| **总计** | **41.894** | **100%** | |

> 通信合计:3.21 ms(7.7%)  — 计算合计:38.68 ms(92.3%)  — 通信/计算 = 0.08×

## ISL=4000, `h200_sxm` (SOL), BS=146, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.306 | 48.7% | `generation_attention` (query_wideep_generation_mla, memory): attn b=146 s=4176 n=?/n_kv=? h=?  → 单次 **0.3950 ms** × 61 层 = **24.096 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 146×2112×7168 (fp8)  → 单次 **0.0034 ms** × 61 层 = **0.210 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 2,093,056B  → 单次 **0.0004 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.129 | 0.3% | `generation_add_norm_1` (query_mem_op, memory): mem-op 8,372,224B  → 单次 **0.0017 ms** × 61 层 = **0.106 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 1,794,048B  → 单次 **0.0004 ms** × 61 层 = **0.023 ms** |
| * GEMM | 0.807 | 1.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 146×4096×7168 (fp8)  → 单次 **0.0065 ms** × 61 层 = **0.394 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 146×2112×7168 (fp8)  → 单次 **0.0034 ms** × 61 层 = **0.210 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 146×7168×2048 (fp8)  → 单次 **0.0033 ms** × 61 层 = **0.204 ms** |
| * MoE Communication | 6.446 | 12.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=146·topk=8, H=7168, D+C=8,372,224+16,744,448B, intra on bw=450,000,000,000B/s  → 单次 **0.1057 ms** × 61 层 = **6.446 ms** |
| * MoE Compute | 18.214 | 36.5% | `generation_moe` (query_moe, memory): MoE tok=1168·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.2986 ms** × 61 层 = **18.214 ms** |
| **总计** | **49.902** | **100%** | |

> 通信合计:6.45 ms(12.9%)  — 计算合计:43.46 ms(87.1%)  — 通信/计算 = 0.15×

## ISL=4000, `b200_sxm` (SOL), BS=400, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.130 | 70.4% | `generation_attention` (query_wideep_generation_mla, memory): attn b=400 s=4176 n=?/n_kv=? h=?  → 单次 **0.5746 ms** × 61 层 = **35.048 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, compute): GEMM 400×2112×7168 (nvfp4)  → 单次 **0.0013 ms** × 61 层 = **0.082 ms** |
| Logits + Other | 0.001 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 5,734,400B  → 单次 **0.0007 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 0.212 | 0.4% | `generation_add_norm_1` (query_mem_op, memory): mem-op 22,937,600B  → 单次 **0.0029 ms** × 61 层 = **0.175 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 4,915,200B  → 单次 **0.0006 ms** × 61 层 = **0.037 ms** |
| * GEMM | 0.321 | 0.6% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 400×4096×7168 (nvfp4)  → 单次 **0.0026 ms** × 61 层 = **0.159 ms**<br>`generation_downscale_gemm` (query_gemm, compute): GEMM 400×2112×7168 (nvfp4)  → 单次 **0.0013 ms** × 61 层 = **0.082 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 400×7168×2048 (nvfp4)  → 单次 **0.0013 ms** × 61 层 = **0.080 ms** |
| * MoE Communication | 7.927 | 15.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=400·topk=8, H=7168, D+C=22,937,600+45,875,200B, intra on bw=900,000,000,000B/s  → 单次 **0.1300 ms** × 61 层 = **7.927 ms** |
| * MoE Compute | 6.326 | 12.7% | `generation_moe` (query_moe, memory): MoE tok=3200·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1037 ms** × 61 层 = **6.326 ms** |
| **总计** | **49.917** | **100%** | |

> 通信合计:7.93 ms(15.9%)  — 计算合计:41.99 ms(84.1%)  — 通信/计算 = 0.19×

## ISL=4000, `gb300` (SOL), BS=453, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 39.427 | 79.0% | `generation_attention` (query_wideep_generation_mla, memory): attn b=453 s=4176 n=?/n_kv=? h=?  → 单次 **0.6450 ms** × 61 层 = **39.344 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 453×2112×7168 (nvfp4)  → 单次 **0.0014 ms** × 61 层 = **0.083 ms** |
| Logits + Other | 0.001 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 6,494,208B  → 单次 **0.0008 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 0.241 | 0.5% | `generation_add_norm_1` (query_mem_op, memory): mem-op 25,976,832B  → 单次 **0.0032 ms** × 61 层 = **0.198 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 5,566,464B  → 单次 **0.0007 ms** × 61 层 = **0.042 ms** |
| * GEMM | 0.312 | 0.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 453×4096×7168 (nvfp4)  → 单次 **0.0024 ms** × 61 层 = **0.148 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 453×2112×7168 (nvfp4)  → 单次 **0.0014 ms** × 61 层 = **0.083 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 453×7168×2048 (nvfp4)  → 单次 **0.0013 ms** × 61 层 = **0.081 ms** |
| * MoE Communication | 8.654 | 17.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=453·topk=8, H=7168, D+C=25,976,832+51,953,664B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.1419 ms** × 61 层 = **8.654 ms** |
| * MoE Compute | 1.298 | 2.6% | `generation_moe` (query_moe, compute): MoE tok=28992·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0213 ms** × 61 层 = **1.298 ms** |
| **总计** | **49.932** | **100%** | |

> 通信合计:8.65 ms(17.3%)  — 计算合计:41.28 ms(82.7%)  — 通信/计算 = 0.21×

## ISL=32000, `h20` (SOL), BS=6, TPOT=47.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.179 | 48.6% | `generation_attention` (query_wideep_generation_mla, compute): attn b=6 s=32176 n=?/n_kv=? h=?  → 单次 **0.3763 ms** × 61 层 = **22.953 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 6×2112×7168 (fp8)  → 单次 **0.0037 ms** × 61 层 = **0.226 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 86,016B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.006 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 344,064B  → 单次 **0.0001 ms** × 61 层 = **0.005 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 73,728B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.883 | 1.9% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 6×4096×7168 (fp8)  → 单次 **0.0072 ms** × 61 层 = **0.438 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 6×2112×7168 (fp8)  → 单次 **0.0037 ms** × 61 层 = **0.226 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 6×7168×2048 (fp8)  → 单次 **0.0036 ms** × 61 层 = **0.219 ms** |
| * MoE Communication | 2.605 | 5.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=6·topk=8, H=7168, D+C=344,064+688,128B, intra on bw=450,000,000,000B/s  → 单次 **0.0427 ms** × 61 层 = **2.605 ms** |
| * MoE Compute | 20.982 | 44.0% | `generation_moe` (query_moe, memory): MoE tok=48·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.3440 ms** × 61 层 = **20.982 ms** |
| **总计** | **47.655** | **100%** | |

> 通信合计:2.60 ms(5.5%)  — 计算合计:45.05 ms(94.5%)  — 通信/计算 = 0.06×

## ISL=32000, `b300_sxm` (SOL), BS=65, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 39.933 | 80.4% | `generation_attention` (query_wideep_generation_mla, memory): attn b=65 s=32176 n=?/n_kv=? h=?  → 单次 **0.6535 ms** × 61 层 = **39.865 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 65×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.068 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 931,840B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.035 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 3,727,360B  → 单次 **0.0005 ms** × 61 层 = **0.028 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 798,720B  → 单次 **0.0001 ms** × 61 层 = **0.006 ms** |
| * GEMM | 0.262 | 0.5% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 65×4096×7168 (nvfp4)  → 单次 **0.0021 ms** × 61 层 = **0.129 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 65×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.068 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 65×7168×2048 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.066 ms** |
| * MoE Communication | 3.332 | 6.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=65·topk=8, H=7168, D+C=3,727,360+7,454,720B, intra on bw=900,000,000,000B/s  → 单次 **0.0546 ms** × 61 层 = **3.332 ms** |
| * MoE Compute | 6.090 | 12.3% | `generation_moe` (query_moe, memory): MoE tok=520·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.0998 ms** × 61 层 = **6.090 ms** |
| **总计** | **49.651** | **100%** | |

> 通信合计:3.33 ms(6.7%)  — 计算合计:46.32 ms(93.3%)  — 通信/计算 = 0.07×

## ISL=32000, `gb200` (SOL), BS=74, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 45.090 | 90.8% | `generation_attention` (query_wideep_generation_mla, memory): attn b=74 s=32176 n=?/n_kv=? h=?  → 单次 **0.7381 ms** × 61 层 = **45.022 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 74×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.068 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 1,060,864B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.039 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 4,243,456B  → 单次 **0.0005 ms** × 61 层 = **0.032 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 909,312B  → 单次 **0.0001 ms** × 61 层 = **0.007 ms** |
| * GEMM | 0.263 | 0.5% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 74×4096×7168 (nvfp4)  → 单次 **0.0021 ms** × 61 层 = **0.130 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 74×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.068 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 74×7168×2048 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.066 ms** |
| * MoE Communication | 3.455 | 7.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=74·topk=8, H=7168, D+C=4,243,456+8,486,912B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0566 ms** × 61 层 = **3.455 ms** |
| * MoE Compute | 0.808 | 1.6% | `generation_moe` (query_moe, memory): MoE tok=4736·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0132 ms** × 61 层 = **0.808 ms** |
| **总计** | **49.655** | **100%** | |

> 通信合计:3.46 ms(7.0%)  — 计算合计:46.20 ms(93.0%)  — 通信/计算 = 0.07×

## ISL=32000, `h20_96gb` (SOL), BS=5, TPOT=43.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.353 | 44.2% | `generation_attention` (query_wideep_generation_mla, compute): attn b=5 s=32176 n=?/n_kv=? h=?  → 单次 **0.3136 ms** × 61 层 = **19.127 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 5×2112×7168 (fp8)  → 单次 **0.0037 ms** × 61 层 = **0.226 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 71,680B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.005 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 286,720B  → 单次 **0.0001 ms** × 61 层 = **0.004 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 61,440B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.883 | 2.0% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 5×4096×7168 (fp8)  → 单次 **0.0072 ms** × 61 层 = **0.438 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 5×2112×7168 (fp8)  → 单次 **0.0037 ms** × 61 层 = **0.226 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 5×7168×2048 (fp8)  → 单次 **0.0036 ms** × 61 层 = **0.219 ms** |
| * MoE Communication | 2.577 | 5.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=5·topk=8, H=7168, D+C=286,720+573,440B, intra on bw=450,000,000,000B/s  → 单次 **0.0422 ms** × 61 层 = **2.577 ms** |
| * MoE Compute | 20.980 | 47.9% | `generation_moe` (query_moe, memory): MoE tok=40·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.3439 ms** × 61 层 = **20.980 ms** |
| **总计** | **43.798** | **100%** | |

> 通信合计:2.58 ms(5.9%)  — 计算合计:41.22 ms(94.1%)  — 通信/计算 = 0.06×

## ISL=32000, `b200_sxm` (SOL), BS=65, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 39.933 | 80.4% | `generation_attention` (query_wideep_generation_mla, memory): attn b=65 s=32176 n=?/n_kv=? h=?  → 单次 **0.6535 ms** × 61 层 = **39.865 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 65×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.068 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 931,840B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.035 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 3,727,360B  → 单次 **0.0005 ms** × 61 层 = **0.028 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 798,720B  → 单次 **0.0001 ms** × 61 层 = **0.006 ms** |
| * GEMM | 0.262 | 0.5% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 65×4096×7168 (nvfp4)  → 单次 **0.0021 ms** × 61 层 = **0.129 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 65×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.068 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 65×7168×2048 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.066 ms** |
| * MoE Communication | 3.332 | 6.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=65·topk=8, H=7168, D+C=3,727,360+7,454,720B, intra on bw=900,000,000,000B/s  → 单次 **0.0546 ms** × 61 层 = **3.332 ms** |
| * MoE Compute | 6.090 | 12.3% | `generation_moe` (query_moe, memory): MoE tok=520·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.0998 ms** × 61 层 = **6.090 ms** |
| **总计** | **49.651** | **100%** | |

> 通信合计:3.33 ms(6.7%)  — 计算合计:46.32 ms(93.3%)  — 通信/计算 = 0.07×

## ISL=32000, `gb300` (SOL), BS=74, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 45.090 | 90.8% | `generation_attention` (query_wideep_generation_mla, memory): attn b=74 s=32176 n=?/n_kv=? h=?  → 单次 **0.7381 ms** × 61 层 = **45.022 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 74×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.068 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 1,060,864B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.039 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 4,243,456B  → 单次 **0.0005 ms** × 61 层 = **0.032 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 909,312B  → 单次 **0.0001 ms** × 61 层 = **0.007 ms** |
| * GEMM | 0.263 | 0.5% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 74×4096×7168 (nvfp4)  → 单次 **0.0021 ms** × 61 层 = **0.130 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 74×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.068 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 74×7168×2048 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.066 ms** |
| * MoE Communication | 3.455 | 7.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=74·topk=8, H=7168, D+C=4,243,456+8,486,912B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0566 ms** × 61 层 = **3.455 ms** |
| * MoE Compute | 0.808 | 1.6% | `generation_moe` (query_moe, memory): MoE tok=4736·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0132 ms** × 61 层 = **0.808 ms** |
| **总计** | **49.655** | **100%** | |

> 通信合计:3.46 ms(7.0%)  — 计算合计:46.20 ms(93.0%)  — 通信/计算 = 0.07×

## ISL=32000, `h200_sxm` (SOL), BS=24, TPOT=49.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.485 | 55.7% | `generation_attention` (query_wideep_generation_mla, memory): attn b=24 s=32176 n=?/n_kv=? h=?  → 单次 **0.4474 ms** × 61 层 = **27.290 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 24×2112×7168 (fp8)  → 单次 **0.0032 ms** × 61 层 = **0.195 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 344,064B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.021 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,376,256B  → 单次 **0.0003 ms** × 61 层 = **0.017 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 294,912B  → 单次 **0.0001 ms** × 61 层 = **0.004 ms** |
| * GEMM | 0.761 | 1.5% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 24×4096×7168 (fp8)  → 单次 **0.0062 ms** × 61 层 = **0.377 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 24×2112×7168 (fp8)  → 单次 **0.0032 ms** × 61 层 = **0.195 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 24×7168×2048 (fp8)  → 单次 **0.0031 ms** × 61 层 = **0.189 ms** |
| * MoE Communication | 3.098 | 6.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=24·topk=8, H=7168, D+C=1,376,256+2,752,512B, intra on bw=450,000,000,000B/s  → 单次 **0.0508 ms** × 61 层 = **3.098 ms** |
| * MoE Compute | 17.960 | 36.4% | `generation_moe` (query_moe, memory): MoE tok=192·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.2944 ms** × 61 层 = **17.960 ms** |
| **总计** | **49.325** | **100%** | |

> 通信合计:3.10 ms(6.3%)  — 计算合计:46.23 ms(93.7%)  — 通信/计算 = 0.07×

## ISL=32000, `mi308x` (SOL), BS=10, TPOT=47.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 28.065 | 58.7% | `generation_attention` (query_wideep_generation_mla, compute): attn b=10 s=32176 n=?/n_kv=? h=?  → 单次 **0.4572 ms** × 61 层 = **27.890 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 10×2112×7168 (fp8)  → 单次 **0.0029 ms** × 61 层 = **0.175 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 143,360B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.008 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 573,440B  → 单次 **0.0001 ms** × 61 层 = **0.007 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 122,880B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.685 | 1.4% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 10×4096×7168 (fp8)  → 单次 **0.0056 ms** × 61 层 = **0.339 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 10×2112×7168 (fp8)  → 单次 **0.0029 ms** × 61 层 = **0.175 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 10×7168×2048 (fp8)  → 单次 **0.0028 ms** × 61 层 = **0.170 ms** |
| * MoE Communication | 2.775 | 5.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=10·topk=8, H=7168, D+C=573,440+1,146,880B, intra on bw=4.480e+11B/s  → 单次 **0.0455 ms** × 61 层 = **2.775 ms** |
| * MoE Compute | 16.239 | 34.0% | `generation_moe` (query_moe, memory): MoE tok=80·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.2662 ms** × 61 层 = **16.239 ms** |
| **总计** | **47.772** | **100%** | |

> 通信合计:2.77 ms(5.8%)  — 计算合计:45.00 ms(94.2%)  — 通信/计算 = 0.06×

## ISL=32000, `h100_sxm` (SOL), BS=1, TPOT=17.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.907 | 44.2% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.1251 ms** × 61 层 = **7.631 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0045 ms** × 61 层 = **0.276 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 1.078 | 6.0% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×4096×7168 (fp8)  → 单次 **0.0088 ms** × 61 层 = **0.535 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0045 ms** × 61 层 = **0.276 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×2048 (fp8)  → 单次 **0.0044 ms** × 61 层 = **0.267 ms** |
| * MoE Communication | 2.467 | 13.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=450,000,000,000B/s  → 单次 **0.0404 ms** × 61 层 = **2.467 ms** |
| * MoE Compute | 6.418 | 35.9% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1052 ms** × 61 层 = **6.418 ms** |
| **总计** | **17.872** | **100%** | |

> 通信合计:2.47 ms(13.8%)  — 计算合计:15.40 ms(86.2%)  — 通信/计算 = 0.16×

## ISL=32000, `rtx4090` (SOL), BS=1, TPOT=54.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 26.279 | 48.6% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.4158 ms** × 61 层 = **25.362 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0150 ms** × 61 层 = **0.917 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.004 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 3.583 | 6.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×4096×7168 (fp8)  → 单次 **0.0291 ms** × 61 层 = **1.777 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0150 ms** × 61 层 = **0.917 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×2048 (fp8)  → 单次 **0.0146 ms** × 61 层 = **0.889 ms** |
| * MoE Communication | 2.881 | 5.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=28,000,000,000B/s  → 单次 **0.0472 ms** × 61 层 = **2.881 ms** |
| * MoE Compute | 21.331 | 39.4% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.3497 ms** × 61 层 = **21.331 ms** |
| **总计** | **54.078** | **100%** | |

> 通信合计:2.88 ms(5.3%)  — 计算合计:51.20 ms(94.7%)  — 通信/计算 = 0.06×

## ISL=32000, `ascend_950pr` (SOL), BS=3, TPOT=48.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 22.032 | 45.2% | `generation_attention` (query_wideep_generation_mla, memory): attn b=3 s=32176 n=?/n_kv=? h=?  → 单次 **0.3559 ms** × 61 层 = **21.707 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 3×2112×7168 (nvfp4)  → 单次 **0.0053 ms** × 61 层 = **0.325 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 43,008B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.008 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 172,032B  → 单次 **0.0001 ms** × 61 层 = **0.007 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 36,864B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 1.271 | 2.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 3×4096×7168 (nvfp4)  → 单次 **0.0103 ms** × 61 层 = **0.630 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 3×2112×7168 (nvfp4)  → 单次 **0.0053 ms** × 61 层 = **0.325 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 3×7168×2048 (nvfp4)  → 单次 **0.0052 ms** × 61 层 = **0.315 ms** |
| * MoE Communication | 2.740 | 5.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=3·topk=8, H=7168, D+C=172,032+344,064B, intra on bw=1.500e+11B/s  → 单次 **0.0449 ms** × 61 层 = **2.740 ms** |
| * MoE Compute | 22.677 | 46.5% | `generation_moe` (query_moe, memory): MoE tok=12·topk=8, H=7168, I=2048, E=256/EP=4  → 单次 **0.3718 ms** × 61 层 = **22.677 ms** |
| **总计** | **48.729** | **100%** | |

> 通信合计:2.74 ms(5.6%)  — 计算合计:45.99 ms(94.4%)  — 通信/计算 = 0.06×

## ISL=32000, `l20` (SOL), BS=1, TPOT=62.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.658 | 48.9% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.4851 ms** × 61 层 = **29.589 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0175 ms** × 61 层 = **1.069 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.005 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.004 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 4.180 | 6.7% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×4096×7168 (fp8)  → 单次 **0.0340 ms** × 61 层 = **2.074 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0175 ms** × 61 层 = **1.069 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×2048 (fp8)  → 单次 **0.0170 ms** × 61 层 = **1.037 ms** |
| * MoE Communication | 2.934 | 4.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=25,000,000,000B/s  → 单次 **0.0481 ms** × 61 层 = **2.934 ms** |
| * MoE Compute | 24.886 | 39.7% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.4080 ms** × 61 层 = **24.886 ms** |
| **总计** | **62.664** | **100%** | |

> 通信合计:2.93 ms(4.7%)  — 计算合计:59.73 ms(95.3%)  — 通信/计算 = 0.05×

## ISL=32000, `h800_sxm` (SOL), BS=1, TPOT=17.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.907 | 44.2% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.1251 ms** × 61 层 = **7.631 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0045 ms** × 61 层 = **0.276 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 1.078 | 6.0% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×4096×7168 (fp8)  → 单次 **0.0088 ms** × 61 层 = **0.535 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0045 ms** × 61 层 = **0.276 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×2048 (fp8)  → 单次 **0.0044 ms** × 61 层 = **0.267 ms** |
| * MoE Communication | 2.502 | 14.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=200,000,000,000B/s  → 单次 **0.0410 ms** × 61 层 = **2.502 ms** |
| * MoE Compute | 6.418 | 35.8% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1052 ms** × 61 层 = **6.418 ms** |
| **总计** | **17.907** | **100%** | |

> 通信合计:2.50 ms(14.0%)  — 计算合计:15.40 ms(86.0%)  — 通信/计算 = 0.16×

## ISL=32000, `rtx4090_48gb` (SOL), BS=1, TPOT=54.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 26.279 | 48.6% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.4158 ms** × 61 层 = **25.362 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0150 ms** × 61 层 = **0.917 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.004 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 3.583 | 6.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×4096×7168 (fp8)  → 单次 **0.0291 ms** × 61 层 = **1.777 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0150 ms** × 61 层 = **0.917 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×2048 (fp8)  → 单次 **0.0146 ms** × 61 层 = **0.889 ms** |
| * MoE Communication | 2.881 | 5.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=28,000,000,000B/s  → 单次 **0.0472 ms** × 61 层 = **2.881 ms** |
| * MoE Compute | 21.331 | 39.4% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.3497 ms** × 61 层 = **21.331 ms** |
| **总计** | **54.078** | **100%** | |

> 通信合计:2.88 ms(5.3%)  — 计算合计:51.20 ms(94.7%)  — 通信/计算 = 0.06×

## ISL=32000, `mi355x` (SOL), BS=64, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 39.360 | 78.8% | `generation_attention` (query_wideep_generation_mla, memory): attn b=64 s=32176 n=?/n_kv=? h=?  → 单次 **0.6441 ms** × 61 层 = **39.292 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 64×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.067 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 917,504B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.034 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 3,670,016B  → 单次 **0.0005 ms** × 61 层 = **0.028 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 786,432B  → 单次 **0.0001 ms** × 61 层 = **0.006 ms** |
| * GEMM | 0.262 | 0.5% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 64×4096×7168 (nvfp4)  → 单次 **0.0021 ms** × 61 层 = **0.129 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 64×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.067 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 64×7168×2048 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.065 ms** |
| * MoE Communication | 4.225 | 8.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=64·topk=8, H=7168, D+C=3,670,016+7,340,032B, intra on bw=5.375e+11B/s  → 单次 **0.0693 ms** × 61 层 = **4.225 ms** |
| * MoE Compute | 6.089 | 12.2% | `generation_moe` (query_moe, memory): MoE tok=512·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.0998 ms** × 61 层 = **6.089 ms** |
| **总计** | **49.970** | **100%** | |

> 通信合计:4.23 ms(8.5%)  — 计算合计:45.75 ms(91.5%)  — 通信/计算 = 0.09×

## ISL=32000, `ppu_m530` (SOL), BS=18, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 43.339 | 87.1% | `generation_attention` (query_wideep_generation_mla, memory): attn b=18 s=32176 n=?/n_kv=? h=?  → 单次 **0.7069 ms** × 61 层 = **43.120 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 18×2112×7168 (nvfp4)  → 单次 **0.0036 ms** × 61 层 = **0.219 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 258,048B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.032 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,032,192B  → 单次 **0.0004 ms** × 61 层 = **0.026 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 221,184B  → 单次 **0.0001 ms** × 61 层 = **0.006 ms** |
| * GEMM | 0.854 | 1.7% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 18×4096×7168 (nvfp4)  → 单次 **0.0069 ms** × 61 层 = **0.423 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 18×2112×7168 (nvfp4)  → 单次 **0.0036 ms** × 61 层 = **0.219 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 18×7168×2048 (nvfp4)  → 单次 **0.0035 ms** × 61 层 = **0.212 ms** |
| * MoE Communication | 2.996 | 6.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=18·topk=8, H=7168, D+C=1,032,192+2,064,384B, intra on bw=400,000,000,000B/s  → 单次 **0.0491 ms** × 61 层 = **2.996 ms** |
| * MoE Compute | 2.561 | 5.1% | `generation_moe` (query_moe, memory): MoE tok=1152·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0420 ms** × 61 层 = **2.561 ms** |
| **总计** | **49.780** | **100%** | |

> 通信合计:3.00 ms(6.0%)  — 计算合计:46.78 ms(94.0%)  — 通信/计算 = 0.06×

## ISL=32000, `ppu_m890l` (SOL), BS=28, TPOT=49.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 44.074 | 89.2% | `generation_attention` (query_wideep_generation_mla, memory): attn b=28 s=32176 n=?/n_kv=? h=?  → 单次 **0.7200 ms** × 61 层 = **43.919 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 28×2112×7168 (nvfp4)  → 单次 **0.0025 ms** × 61 层 = **0.155 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 401,408B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.035 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,605,632B  → 单次 **0.0005 ms** × 61 层 = **0.029 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 344,064B  → 单次 **0.0001 ms** × 61 层 = **0.006 ms** |
| * GEMM | 0.606 | 1.2% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 28×4096×7168 (nvfp4)  → 单次 **0.0049 ms** × 61 层 = **0.299 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 28×2112×7168 (nvfp4)  → 单次 **0.0025 ms** × 61 层 = **0.155 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 28×7168×2048 (nvfp4)  → 单次 **0.0025 ms** × 61 层 = **0.151 ms** |
| * MoE Communication | 2.872 | 5.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=28·topk=8, H=7168, D+C=1,605,632+3,211,264B, intra on bw=800,000,000,000B/s  → 单次 **0.0471 ms** × 61 层 = **2.872 ms** |
| * MoE Compute | 1.824 | 3.7% | `generation_moe` (query_moe, memory): MoE tok=1792·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0299 ms** × 61 层 = **1.824 ms** |
| **总计** | **49.411** | **100%** | |

> 通信合计:2.87 ms(5.8%)  — 计算合计:46.54 ms(94.2%)  — 通信/计算 = 0.06×

## ISL=32000, `rtx_pro_6000` (SOL), BS=3, TPOT=49.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 22.074 | 44.8% | `generation_attention` (query_wideep_generation_mla, memory): attn b=3 s=32176 n=?/n_kv=? h=?  → 单次 **0.3565 ms** × 61 层 = **21.748 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 3×2112×7168 (nvfp4)  → 单次 **0.0053 ms** × 61 层 = **0.326 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 43,008B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.008 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 172,032B  → 单次 **0.0001 ms** × 61 层 = **0.007 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 36,864B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 1.273 | 2.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 3×4096×7168 (nvfp4)  → 单次 **0.0104 ms** × 61 层 = **0.632 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 3×2112×7168 (nvfp4)  → 单次 **0.0053 ms** × 61 层 = **0.326 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 3×7168×2048 (nvfp4)  → 单次 **0.0052 ms** × 61 层 = **0.316 ms** |
| * MoE Communication | 3.212 | 6.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=3·topk=8, H=7168, D+C=172,032+344,064B, intra on bw=48,000,000,000B/s  → 单次 **0.0526 ms** × 61 层 = **3.212 ms** |
| * MoE Compute | 22.720 | 46.1% | `generation_moe` (query_moe, memory): MoE tok=24·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.3725 ms** × 61 层 = **22.720 ms** |
| **总计** | **49.287** | **100%** | |

> 通信合计:3.21 ms(6.5%)  — 计算合计:46.08 ms(93.5%)  — 通信/计算 = 0.07×

## ISL=32000, `rtx5090` (SOL), BS=1, TPOT=25.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14.491 | 57.9% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.2328 ms** × 61 层 = **14.203 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0047 ms** × 61 层 = **0.289 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 1.129 | 4.5% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×4096×7168 (nvfp4)  → 单次 **0.0092 ms** × 61 层 = **0.560 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0047 ms** × 61 层 = **0.289 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×2048 (nvfp4)  → 单次 **0.0046 ms** × 61 层 = **0.280 ms** |
| * MoE Communication | 2.697 | 10.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=48,000,000,000B/s  → 单次 **0.0442 ms** × 61 层 = **2.697 ms** |
| * MoE Compute | 6.719 | 26.8% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1102 ms** × 61 层 = **6.719 ms** |
| **总计** | **25.039** | **100%** | |

> 通信合计:2.70 ms(10.8%)  — 计算合计:22.34 ms(89.2%)  — 通信/计算 = 0.12×

## ISL=32000, `ppu_m890p` (SOL), BS=28, TPOT=49.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 44.074 | 89.2% | `generation_attention` (query_wideep_generation_mla, memory): attn b=28 s=32176 n=?/n_kv=? h=?  → 单次 **0.7200 ms** × 61 层 = **43.919 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 28×2112×7168 (nvfp4)  → 单次 **0.0025 ms** × 61 层 = **0.155 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 401,408B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.035 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,605,632B  → 单次 **0.0005 ms** × 61 层 = **0.029 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 344,064B  → 单次 **0.0001 ms** × 61 层 = **0.006 ms** |
| * GEMM | 0.606 | 1.2% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 28×4096×7168 (nvfp4)  → 单次 **0.0049 ms** × 61 层 = **0.299 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 28×2112×7168 (nvfp4)  → 单次 **0.0025 ms** × 61 层 = **0.155 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 28×7168×2048 (nvfp4)  → 单次 **0.0025 ms** × 61 层 = **0.151 ms** |
| * MoE Communication | 2.872 | 5.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=28·topk=8, H=7168, D+C=1,605,632+3,211,264B, intra on bw=800,000,000,000B/s  → 单次 **0.0471 ms** × 61 层 = **2.872 ms** |
| * MoE Compute | 1.824 | 3.7% | `generation_moe` (query_moe, memory): MoE tok=1792·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0299 ms** × 61 层 = **1.824 ms** |
| **总计** | **49.411** | **100%** | |

> 通信合计:2.87 ms(5.8%)  — 计算合计:46.54 ms(94.2%)  — 通信/计算 = 0.06×

## ISL=32000, `rtx_pro_5000` (SOL), BS=2, TPOT=45.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 22.818 | 50.4% | `generation_attention` (query_wideep_generation_mla, memory): attn b=2 s=32176 n=?/n_kv=? h=?  → 单次 **0.3677 ms** × 61 层 = **22.431 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 2×2112×7168 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.387 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.006 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 114,688B  → 单次 **0.0001 ms** × 61 层 = **0.005 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 24,576B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 1.512 | 3.3% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 2×4096×7168 (nvfp4)  → 单次 **0.0123 ms** × 61 层 = **0.750 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 2×2112×7168 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.387 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 2×7168×2048 (nvfp4)  → 单次 **0.0062 ms** × 61 层 = **0.375 ms** |
| * MoE Communication | 2.954 | 6.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=2·topk=8, H=7168, D+C=114,688+229,376B, intra on bw=48,000,000,000B/s  → 单次 **0.0484 ms** × 61 层 = **2.954 ms** |
| * MoE Compute | 17.998 | 39.7% | `generation_moe` (query_moe, memory): MoE tok=16·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.2950 ms** × 61 层 = **17.998 ms** |
| **总计** | **45.289** | **100%** | |

> 通信合计:2.95 ms(6.5%)  — 计算合计:42.33 ms(93.5%)  — 通信/计算 = 0.07×

## ISL=64000, `h20` (SOL), BS=3, TPOT=41.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 22.723 | 54.3% | `generation_attention` (query_wideep_generation_mla, compute): attn b=3 s=64176 n=?/n_kv=? h=?  → 单次 **0.3688 ms** × 61 层 = **22.497 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 3×2112×7168 (fp8)  → 单次 **0.0037 ms** × 61 层 = **0.226 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 43,008B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.003 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 172,032B  → 单次 **0.0000 ms** × 61 层 = **0.003 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 36,864B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.882 | 2.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 3×4096×7168 (fp8)  → 单次 **0.0072 ms** × 61 层 = **0.437 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 3×2112×7168 (fp8)  → 单次 **0.0037 ms** × 61 层 = **0.226 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 3×7168×2048 (fp8)  → 单次 **0.0036 ms** × 61 层 = **0.219 ms** |
| * MoE Communication | 2.522 | 6.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=3·topk=8, H=7168, D+C=172,032+344,064B, intra on bw=450,000,000,000B/s  → 单次 **0.0413 ms** × 61 层 = **2.522 ms** |
| * MoE Compute | 15.733 | 37.6% | `generation_moe` (query_moe, memory): MoE tok=24·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.2579 ms** × 61 层 = **15.733 ms** |
| **总计** | **41.863** | **100%** | |

> 通信合计:2.52 ms(6.0%)  — 计算合计:39.34 ms(94.0%)  — 通信/计算 = 0.06×

## ISL=64000, `h20_96gb` (SOL), BS=2, TPOT=29.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.224 | 52.3% | `generation_attention` (query_wideep_generation_mla, compute): attn b=2 s=64176 n=?/n_kv=? h=?  → 单次 **0.2459 ms** × 61 层 = **14.998 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 2×2112×7168 (fp8)  → 单次 **0.0037 ms** × 61 层 = **0.226 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 114,688B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 24,576B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 0.881 | 3.0% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 2×4096×7168 (fp8)  → 单次 **0.0072 ms** × 61 层 = **0.437 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 2×2112×7168 (fp8)  → 单次 **0.0037 ms** × 61 层 = **0.226 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 2×7168×2048 (fp8)  → 单次 **0.0036 ms** × 61 层 = **0.219 ms** |
| * MoE Communication | 2.495 | 8.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=2·topk=8, H=7168, D+C=114,688+229,376B, intra on bw=450,000,000,000B/s  → 单次 **0.0409 ms** × 61 层 = **2.495 ms** |
| * MoE Compute | 10.489 | 36.1% | `generation_moe` (query_moe, memory): MoE tok=16·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1719 ms** × 61 层 = **10.489 ms** |
| **总计** | **29.090** | **100%** | |

> 通信合计:2.49 ms(8.6%)  — 计算合计:26.60 ms(91.4%)  — 通信/计算 = 0.09×

## ISL=64000, `b200_sxm` (SOL), BS=33, TPOT=49.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 40.148 | 81.3% | `generation_attention` (query_wideep_generation_mla, memory): attn b=33 s=64176 n=?/n_kv=? h=?  → 单次 **0.6571 ms** × 61 层 = **40.082 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 33×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.066 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 473,088B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.018 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,892,352B  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 405,504B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms** |
| * GEMM | 0.258 | 0.5% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 33×4096×7168 (nvfp4)  → 单次 **0.0021 ms** × 61 层 = **0.128 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 33×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.066 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 33×7168×2048 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.064 ms** |
| * MoE Communication | 2.893 | 5.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=33·topk=8, H=7168, D+C=1,892,352+3,784,704B, intra on bw=900,000,000,000B/s  → 单次 **0.0474 ms** × 61 层 = **2.893 ms** |
| * MoE Compute | 6.068 | 12.3% | `generation_moe` (query_moe, memory): MoE tok=264·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.0995 ms** × 61 层 = **6.068 ms** |
| **总计** | **49.384** | **100%** | |

> 通信合计:2.89 ms(5.9%)  — 计算合计:46.49 ms(94.1%)  — 通信/计算 = 0.06×

## ISL=64000, `gb300` (SOL), BS=38, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 45.824 | 91.9% | `generation_attention` (query_wideep_generation_mla, memory): attn b=38 s=64176 n=?/n_kv=? h=?  → 单次 **0.7501 ms** × 61 层 = **45.758 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 38×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.066 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 544,768B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.020 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 2,179,072B  → 单次 **0.0003 ms** × 61 层 = **0.017 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 466,944B  → 单次 **0.0001 ms** × 61 层 = **0.004 ms** |
| * GEMM | 0.259 | 0.5% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 38×4096×7168 (nvfp4)  → 单次 **0.0021 ms** × 61 层 = **0.128 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 38×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.066 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 38×7168×2048 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.064 ms** |
| * MoE Communication | 2.961 | 5.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=38·topk=8, H=7168, D+C=2,179,072+4,358,144B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0485 ms** × 61 层 = **2.961 ms** |
| * MoE Compute | 0.782 | 1.6% | `generation_moe` (query_moe, memory): MoE tok=2432·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0128 ms** × 61 层 = **0.782 ms** |
| **总计** | **49.847** | **100%** | |

> 通信合计:2.96 ms(5.9%)  — 计算合计:46.89 ms(94.1%)  — 通信/计算 = 0.06×

## ISL=64000, `h100_sxm` (SOL), BS=1, TPOT=19.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9.250 | 48.1% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.1471 ms** × 61 层 = **8.974 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0045 ms** × 61 层 = **0.276 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 1.078 | 5.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×4096×7168 (fp8)  → 单次 **0.0088 ms** × 61 层 = **0.535 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0045 ms** × 61 层 = **0.276 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×2048 (fp8)  → 单次 **0.0044 ms** × 61 层 = **0.267 ms** |
| * MoE Communication | 2.467 | 12.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=450,000,000,000B/s  → 单次 **0.0404 ms** × 61 层 = **2.467 ms** |
| * MoE Compute | 6.418 | 33.4% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1052 ms** × 61 层 = **6.418 ms** |
| **总计** | **19.215** | **100%** | |

> 通信合计:2.47 ms(12.8%)  — 计算合计:16.75 ms(87.2%)  — 通信/计算 = 0.15×

## ISL=64000, `b300_sxm` (SOL), BS=33, TPOT=49.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 40.148 | 81.3% | `generation_attention` (query_wideep_generation_mla, memory): attn b=33 s=64176 n=?/n_kv=? h=?  → 单次 **0.6571 ms** × 61 层 = **40.082 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 33×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.066 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 473,088B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.018 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,892,352B  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 405,504B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms** |
| * GEMM | 0.258 | 0.5% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 33×4096×7168 (nvfp4)  → 单次 **0.0021 ms** × 61 层 = **0.128 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 33×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.066 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 33×7168×2048 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.064 ms** |
| * MoE Communication | 2.893 | 5.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=33·topk=8, H=7168, D+C=1,892,352+3,784,704B, intra on bw=900,000,000,000B/s  → 单次 **0.0474 ms** × 61 层 = **2.893 ms** |
| * MoE Compute | 6.068 | 12.3% | `generation_moe` (query_moe, memory): MoE tok=264·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.0995 ms** × 61 层 = **6.068 ms** |
| **总计** | **49.384** | **100%** | |

> 通信合计:2.89 ms(5.9%)  — 计算合计:46.49 ms(94.1%)  — 通信/计算 = 0.06×

## ISL=64000, `h200_sxm` (SOL), BS=12, TPOT=48.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.267 | 55.9% | `generation_attention` (query_wideep_generation_mla, memory): attn b=12 s=64176 n=?/n_kv=? h=?  → 单次 **0.4438 ms** × 61 层 = **27.074 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 12×2112×7168 (fp8)  → 单次 **0.0032 ms** × 61 层 = **0.194 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 172,032B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.011 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 688,128B  → 单次 **0.0001 ms** × 61 层 = **0.009 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 147,456B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| * GEMM | 0.757 | 1.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 12×4096×7168 (fp8)  → 单次 **0.0061 ms** × 61 层 = **0.375 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 12×2112×7168 (fp8)  → 单次 **0.0032 ms** × 61 层 = **0.194 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 12×7168×2048 (fp8)  → 单次 **0.0031 ms** × 61 层 = **0.188 ms** |
| * MoE Communication | 2.769 | 5.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=12·topk=8, H=7168, D+C=688,128+1,376,256B, intra on bw=450,000,000,000B/s  → 单次 **0.0454 ms** × 61 层 = **2.769 ms** |
| * MoE Compute | 17.935 | 36.8% | `generation_moe` (query_moe, memory): MoE tok=96·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.2940 ms** × 61 层 = **17.935 ms** |
| **总计** | **48.739** | **100%** | |

> 通信合计:2.77 ms(5.7%)  — 计算合计:45.97 ms(94.3%)  — 通信/计算 = 0.06×

## ISL=64000, `gb200` (SOL), BS=38, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 45.824 | 91.9% | `generation_attention` (query_wideep_generation_mla, memory): attn b=38 s=64176 n=?/n_kv=? h=?  → 单次 **0.7501 ms** × 61 层 = **45.758 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 38×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.066 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 544,768B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.020 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 2,179,072B  → 单次 **0.0003 ms** × 61 层 = **0.017 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 466,944B  → 单次 **0.0001 ms** × 61 层 = **0.004 ms** |
| * GEMM | 0.259 | 0.5% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 38×4096×7168 (nvfp4)  → 单次 **0.0021 ms** × 61 层 = **0.128 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 38×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.066 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 38×7168×2048 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.064 ms** |
| * MoE Communication | 2.961 | 5.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=38·topk=8, H=7168, D+C=2,179,072+4,358,144B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0485 ms** × 61 层 = **2.961 ms** |
| * MoE Compute | 0.782 | 1.6% | `generation_moe` (query_moe, memory): MoE tok=2432·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0128 ms** × 61 层 = **0.782 ms** |
| **总计** | **49.847** | **100%** | |

> 通信合计:2.96 ms(5.9%)  — 计算合计:46.89 ms(94.1%)  — 通信/计算 = 0.06×

## ISL=64000, `ascend_950pr` (SOL), BS=2, TPOT=43.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.789 | 56.6% | `generation_attention` (query_wideep_generation_mla, memory): attn b=2 s=64176 n=?/n_kv=? h=?  → 单次 **0.4010 ms** × 61 层 = **24.464 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 2×2112×7168 (nvfp4)  → 单次 **0.0053 ms** × 61 层 = **0.325 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.005 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 114,688B  → 单次 **0.0001 ms** × 61 层 = **0.004 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 24,576B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 1.270 | 2.9% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 2×4096×7168 (nvfp4)  → 单次 **0.0103 ms** × 61 层 = **0.630 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 2×2112×7168 (nvfp4)  → 单次 **0.0053 ms** × 61 层 = **0.325 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 2×7168×2048 (nvfp4)  → 单次 **0.0052 ms** × 61 层 = **0.315 ms** |
| * MoE Communication | 2.640 | 6.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=2·topk=8, H=7168, D+C=114,688+229,376B, intra on bw=1.500e+11B/s  → 单次 **0.0433 ms** × 61 层 = **2.640 ms** |
| * MoE Compute | 15.118 | 34.5% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=4  → 单次 **0.2478 ms** × 61 层 = **15.118 ms** |
| **总计** | **43.823** | **100%** | |

> 通信合计:2.64 ms(6.0%)  — 计算合计:41.18 ms(94.0%)  — 通信/计算 = 0.06×

## ISL=64000, `h800_sxm` (SOL), BS=1, TPOT=19.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9.250 | 48.1% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.1471 ms** × 61 层 = **8.974 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0045 ms** × 61 层 = **0.276 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 1.078 | 5.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×4096×7168 (fp8)  → 单次 **0.0088 ms** × 61 层 = **0.535 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0045 ms** × 61 层 = **0.276 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×2048 (fp8)  → 单次 **0.0044 ms** × 61 层 = **0.267 ms** |
| * MoE Communication | 2.502 | 13.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=200,000,000,000B/s  → 单次 **0.0410 ms** × 61 层 = **2.502 ms** |
| * MoE Compute | 6.418 | 33.3% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1052 ms** × 61 层 = **6.418 ms** |
| **总计** | **19.249** | **100%** | |

> 通信合计:2.50 ms(13.0%)  — 计算合计:16.75 ms(87.0%)  — 通信/计算 = 0.15×

## ISL=64000, `rtx4090` (SOL), BS=1, TPOT=58.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.740 | 52.5% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.4889 ms** × 61 层 = **29.824 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0150 ms** × 61 层 = **0.917 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.004 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 3.583 | 6.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×4096×7168 (fp8)  → 单次 **0.0291 ms** × 61 层 = **1.777 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0150 ms** × 61 层 = **0.917 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×2048 (fp8)  → 单次 **0.0146 ms** × 61 层 = **0.889 ms** |
| * MoE Communication | 2.881 | 4.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=28,000,000,000B/s  → 单次 **0.0472 ms** × 61 层 = **2.881 ms** |
| * MoE Compute | 21.331 | 36.4% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.3497 ms** × 61 层 = **21.331 ms** |
| **总计** | **58.540** | **100%** | |

> 通信合计:2.88 ms(4.9%)  — 计算合计:55.66 ms(95.1%)  — 通信/计算 = 0.05×

## ISL=64000, `ppu_m890p` (SOL), BS=14, TPOT=48.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 43.718 | 89.6% | `generation_attention` (query_wideep_generation_mla, memory): attn b=14 s=64176 n=?/n_kv=? h=?  → 单次 **0.7142 ms** × 61 层 = **43.564 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 14×2112×7168 (nvfp4)  → 单次 **0.0025 ms** × 61 层 = **0.154 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 200,704B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.017 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 802,816B  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 172,032B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms** |
| * GEMM | 0.601 | 1.2% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 14×4096×7168 (nvfp4)  → 单次 **0.0049 ms** × 61 层 = **0.298 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 14×2112×7168 (nvfp4)  → 单次 **0.0025 ms** × 61 层 = **0.154 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 14×7168×2048 (nvfp4)  → 单次 **0.0025 ms** × 61 层 = **0.149 ms** |
| * MoE Communication | 2.656 | 5.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=14·topk=8, H=7168, D+C=802,816+1,605,632B, intra on bw=800,000,000,000B/s  → 单次 **0.0435 ms** × 61 层 = **2.656 ms** |
| * MoE Compute | 1.801 | 3.7% | `generation_moe` (query_moe, memory): MoE tok=896·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0295 ms** × 61 层 = **1.801 ms** |
| **总计** | **48.794** | **100%** | |

> 通信合计:2.66 ms(5.4%)  — 计算合计:46.14 ms(94.6%)  — 通信/计算 = 0.06×

## ISL=64000, `rtx_pro_5000` (SOL), BS=1, TPOT=36.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 22.754 | 63.3% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=64176 n=?/n_kv=? h=?  → 单次 **0.3667 ms** × 61 层 = **22.367 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.387 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.003 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.003 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 1.512 | 4.2% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×4096×7168 (nvfp4)  → 单次 **0.0123 ms** × 61 层 = **0.750 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.387 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×2048 (nvfp4)  → 单次 **0.0061 ms** × 61 层 = **0.375 ms** |
| * MoE Communication | 2.697 | 7.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=48,000,000,000B/s  → 单次 **0.0442 ms** × 61 层 = **2.697 ms** |
| * MoE Compute | 8.999 | 25.0% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1475 ms** × 61 层 = **8.999 ms** |
| **总计** | **35.965** | **100%** | |

> 通信合计:2.70 ms(7.5%)  — 计算合计:33.27 ms(92.5%)  — 通信/计算 = 0.08×

## ISL=64000, `rtx4090_48gb` (SOL), BS=1, TPOT=58.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.740 | 52.5% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.4889 ms** × 61 层 = **29.824 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0150 ms** × 61 层 = **0.917 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.004 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 3.583 | 6.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×4096×7168 (fp8)  → 单次 **0.0291 ms** × 61 层 = **1.777 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0150 ms** × 61 层 = **0.917 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×2048 (fp8)  → 单次 **0.0146 ms** × 61 层 = **0.889 ms** |
| * MoE Communication | 2.881 | 4.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=28,000,000,000B/s  → 单次 **0.0472 ms** × 61 层 = **2.881 ms** |
| * MoE Compute | 21.331 | 36.4% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.3497 ms** × 61 层 = **21.331 ms** |
| **总计** | **58.540** | **100%** | |

> 通信合计:2.88 ms(4.9%)  — 计算合计:55.66 ms(95.1%)  — 通信/计算 = 0.05×

## ISL=64000, `rtx_pro_6000` (SOL), BS=2, TPOT=44.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.836 | 56.2% | `generation_attention` (query_wideep_generation_mla, memory): attn b=2 s=64176 n=?/n_kv=? h=?  → 单次 **0.4018 ms** × 61 层 = **24.510 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 2×2112×7168 (nvfp4)  → 单次 **0.0053 ms** × 61 层 = **0.326 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.005 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 114,688B  → 单次 **0.0001 ms** × 61 层 = **0.004 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 24,576B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 1.273 | 2.9% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 2×4096×7168 (nvfp4)  → 单次 **0.0103 ms** × 61 层 = **0.631 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 2×2112×7168 (nvfp4)  → 单次 **0.0053 ms** × 61 层 = **0.326 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 2×7168×2048 (nvfp4)  → 单次 **0.0052 ms** × 61 层 = **0.316 ms** |
| * MoE Communication | 2.954 | 6.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=2·topk=8, H=7168, D+C=114,688+229,376B, intra on bw=48,000,000,000B/s  → 单次 **0.0484 ms** × 61 层 = **2.954 ms** |
| * MoE Compute | 15.147 | 34.3% | `generation_moe` (query_moe, memory): MoE tok=16·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.2483 ms** × 61 层 = **15.147 ms** |
| **总计** | **44.215** | **100%** | |

> 通信合计:2.95 ms(6.7%)  — 计算合计:41.26 ms(93.3%)  — 通信/计算 = 0.07×

## ISL=64000, `mi355x` (SOL), BS=33, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 40.148 | 80.5% | `generation_attention` (query_wideep_generation_mla, memory): attn b=33 s=64176 n=?/n_kv=? h=?  → 单次 **0.6571 ms** × 61 层 = **40.082 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 33×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.066 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 473,088B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.018 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,892,352B  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 405,504B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms** |
| * GEMM | 0.258 | 0.5% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 33×4096×7168 (nvfp4)  → 单次 **0.0021 ms** × 61 层 = **0.128 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 33×2112×7168 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.066 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 33×7168×2048 (nvfp4)  → 单次 **0.0011 ms** × 61 层 = **0.064 ms** |
| * MoE Communication | 3.360 | 6.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=33·topk=8, H=7168, D+C=1,892,352+3,784,704B, intra on bw=5.375e+11B/s  → 单次 **0.0551 ms** × 61 层 = **3.360 ms** |
| * MoE Compute | 6.068 | 12.2% | `generation_moe` (query_moe, memory): MoE tok=264·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.0995 ms** × 61 层 = **6.068 ms** |
| **总计** | **49.852** | **100%** | |

> 通信合计:3.36 ms(6.7%)  — 计算合计:46.49 ms(93.3%)  — 通信/计算 = 0.07×

## ISL=64000, `rtx5090` (SOL), BS=1, TPOT=27.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16.990 | 61.7% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.2738 ms** × 61 层 = **16.701 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0047 ms** × 61 层 = **0.289 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 1.129 | 4.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×4096×7168 (nvfp4)  → 单次 **0.0092 ms** × 61 层 = **0.560 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0047 ms** × 61 层 = **0.289 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×2048 (nvfp4)  → 单次 **0.0046 ms** × 61 层 = **0.280 ms** |
| * MoE Communication | 2.697 | 9.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=48,000,000,000B/s  → 单次 **0.0442 ms** × 61 层 = **2.697 ms** |
| * MoE Compute | 6.719 | 24.4% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1102 ms** × 61 层 = **6.719 ms** |
| **总计** | **27.538** | **100%** | |

> 通信合计:2.70 ms(9.8%)  — 计算合计:24.84 ms(90.2%)  — 通信/计算 = 0.11×

## ISL=64000, `ppu_m890l` (SOL), BS=14, TPOT=48.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 43.718 | 89.6% | `generation_attention` (query_wideep_generation_mla, memory): attn b=14 s=64176 n=?/n_kv=? h=?  → 单次 **0.7142 ms** × 61 层 = **43.564 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 14×2112×7168 (nvfp4)  → 单次 **0.0025 ms** × 61 层 = **0.154 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 200,704B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.017 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 802,816B  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 172,032B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms** |
| * GEMM | 0.601 | 1.2% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 14×4096×7168 (nvfp4)  → 单次 **0.0049 ms** × 61 层 = **0.298 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 14×2112×7168 (nvfp4)  → 单次 **0.0025 ms** × 61 层 = **0.154 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 14×7168×2048 (nvfp4)  → 单次 **0.0025 ms** × 61 层 = **0.149 ms** |
| * MoE Communication | 2.656 | 5.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=14·topk=8, H=7168, D+C=802,816+1,605,632B, intra on bw=800,000,000,000B/s  → 单次 **0.0435 ms** × 61 层 = **2.656 ms** |
| * MoE Compute | 1.801 | 3.7% | `generation_moe` (query_moe, memory): MoE tok=896·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0295 ms** × 61 层 = **1.801 ms** |
| **总计** | **48.794** | **100%** | |

> 通信合计:2.66 ms(5.4%)  — 计算合计:46.14 ms(94.6%)  — 通信/计算 = 0.06×

## ISL=64000, `mi308x` (SOL), BS=5, TPOT=47.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.511 | 58.5% | `generation_attention` (query_wideep_generation_mla, compute): attn b=5 s=64176 n=?/n_kv=? h=?  → 单次 **0.4481 ms** × 61 层 = **27.336 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 5×2112×7168 (fp8)  → 单次 **0.0029 ms** × 61 层 = **0.175 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 71,680B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.004 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 286,720B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 61,440B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.683 | 1.5% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 5×4096×7168 (fp8)  → 单次 **0.0056 ms** × 61 层 = **0.339 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 5×2112×7168 (fp8)  → 单次 **0.0029 ms** × 61 层 = **0.175 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 5×7168×2048 (fp8)  → 单次 **0.0028 ms** × 61 层 = **0.169 ms** |
| * MoE Communication | 2.607 | 5.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=5·topk=8, H=7168, D+C=286,720+573,440B, intra on bw=4.480e+11B/s  → 单次 **0.0427 ms** × 61 层 = **2.607 ms** |
| * MoE Compute | 16.230 | 34.5% | `generation_moe` (query_moe, memory): MoE tok=40·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.2661 ms** × 61 层 = **16.230 ms** |
| **总计** | **47.035** | **100%** | |

> 通信合计:2.61 ms(5.5%)  — 计算合计:44.43 ms(94.5%)  — 通信/计算 = 0.06×

## ISL=64000, `l20` (SOL), BS=1, TPOT=67.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.864 | 52.8% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.5704 ms** × 61 层 = **34.794 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0175 ms** × 61 层 = **1.069 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.005 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.004 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 4.180 | 6.2% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×4096×7168 (fp8)  → 单次 **0.0340 ms** × 61 层 = **2.074 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0175 ms** × 61 层 = **1.069 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×2048 (fp8)  → 单次 **0.0170 ms** × 61 层 = **1.037 ms** |
| * MoE Communication | 2.934 | 4.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=25,000,000,000B/s  → 单次 **0.0481 ms** × 61 层 = **2.934 ms** |
| * MoE Compute | 24.886 | 36.7% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.4080 ms** × 61 层 = **24.886 ms** |
| **总计** | **67.869** | **100%** | |

> 通信合计:2.93 ms(4.3%)  — 计算合计:64.94 ms(95.7%)  — 通信/计算 = 0.05×

## ISL=64000, `ppu_m530` (SOL), BS=9, TPOT=49.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 43.014 | 87.5% | `generation_attention` (query_wideep_generation_mla, memory): attn b=9 s=64176 n=?/n_kv=? h=?  → 单次 **0.7016 ms** × 61 层 = **42.796 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 9×2112×7168 (nvfp4)  → 单次 **0.0036 ms** × 61 层 = **0.218 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 129,024B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.016 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 516,096B  → 单次 **0.0002 ms** × 61 层 = **0.013 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 110,592B  → 单次 **0.0000 ms** × 61 层 = **0.003 ms** |
| * GEMM | 0.850 | 1.7% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 9×4096×7168 (nvfp4)  → 单次 **0.0069 ms** × 61 层 = **0.421 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 9×2112×7168 (nvfp4)  → 单次 **0.0036 ms** × 61 层 = **0.218 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 9×7168×2048 (nvfp4)  → 单次 **0.0035 ms** × 61 层 = **0.211 ms** |
| * MoE Communication | 2.718 | 5.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=9·topk=8, H=7168, D+C=516,096+1,032,192B, intra on bw=400,000,000,000B/s  → 单次 **0.0446 ms** × 61 层 = **2.718 ms** |
| * MoE Compute | 2.540 | 5.2% | `generation_moe` (query_moe, memory): MoE tok=576·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0416 ms** × 61 层 = **2.540 ms** |
| **总计** | **49.137** | **100%** | |

> 通信合计:2.72 ms(5.5%)  — 计算合计:46.42 ms(94.5%)  — 通信/计算 = 0.06×

## ISL=4000, `h20` (EMPIRICAL), BS=17, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.431 | 30.9% | `generation_attention` (query_wideep_generation_mla, compute, empirical ÷0.7): attn b=17 s=4176 n=?/n_kv=? h=?  → 单次 **0.2433 ms** × 61 层 = **14.841 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 17×2112×7168 (fp8)  → 单次 **0.0097 ms** × 61 层 = **0.589 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.019): mem-op 243,712B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.388 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.072): mem-op 974,848B  → 单次 **0.0033 ms** × 61 层 = **0.201 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.017): mem-op 208,896B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms** |
| * GEMM | 2.025 | 4.1% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 17×4096×7168 (fp8)  → 单次 **0.0140 ms** × 61 层 = **0.855 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 17×2112×7168 (fp8)  → 单次 **0.0097 ms** × 61 层 = **0.589 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 17×7168×2048 (fp8)  → 单次 **0.0095 ms** × 61 层 = **0.581 ms** |
| * MoE Communication | 5.813 | 11.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=17·topk=8, H=7168, D+C=974,848+1,949,696B, intra on bw=450,000,000,000B/s  → 单次 **0.0953 ms** × 61 层 = **5.813 ms** |
| * MoE Compute | 26.261 | 52.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=136·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.4305 ms** × 61 层 = **26.261 ms** |
| **总计** | **49.921** | **100%** | |

> 通信合计:5.81 ms(11.6%)  — 计算合计:44.11 ms(88.4%)  — 通信/计算 = 0.13×

## ISL=4000, `h20_96gb` (EMPIRICAL), BS=17, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.431 | 30.9% | `generation_attention` (query_wideep_generation_mla, compute, empirical ÷0.7): attn b=17 s=4176 n=?/n_kv=? h=?  → 单次 **0.2433 ms** × 61 层 = **14.841 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 17×2112×7168 (fp8)  → 单次 **0.0097 ms** × 61 层 = **0.589 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.019): mem-op 243,712B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.388 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.072): mem-op 974,848B  → 单次 **0.0033 ms** × 61 层 = **0.201 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.017): mem-op 208,896B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms** |
| * GEMM | 2.025 | 4.1% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 17×4096×7168 (fp8)  → 单次 **0.0140 ms** × 61 层 = **0.855 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 17×2112×7168 (fp8)  → 单次 **0.0097 ms** × 61 层 = **0.589 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 17×7168×2048 (fp8)  → 单次 **0.0095 ms** × 61 层 = **0.581 ms** |
| * MoE Communication | 5.813 | 11.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=17·topk=8, H=7168, D+C=974,848+1,949,696B, intra on bw=450,000,000,000B/s  → 单次 **0.0953 ms** × 61 层 = **5.813 ms** |
| * MoE Compute | 26.261 | 52.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=136·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.4305 ms** × 61 层 = **26.261 ms** |
| **总计** | **49.921** | **100%** | |

> 通信合计:5.81 ms(11.6%)  — 计算合计:44.11 ms(88.4%)  — 通信/计算 = 0.13×

## ISL=4000, `h200_sxm` (EMPIRICAL), BS=54, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.220 | 34.5% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=54 s=4176 n=?/n_kv=? h=?  → 单次 **0.2732 ms** × 61 层 = **16.666 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 54×2112×7168 (fp8)  → 单次 **0.0091 ms** × 61 层 = **0.553 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.05): mem-op 774,144B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.426 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.17): mem-op 3,096,576B  → 单次 **0.0038 ms** × 61 层 = **0.232 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.044): mem-op 663,552B  → 单次 **0.0032 ms** × 61 层 = **0.194 ms** |
| * GEMM | 1.881 | 3.8% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 54×4096×7168 (fp8)  → 单次 **0.0128 ms** × 61 层 = **0.781 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 54×2112×7168 (fp8)  → 单次 **0.0091 ms** × 61 层 = **0.553 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 54×7168×2048 (fp8)  → 单次 **0.0090 ms** × 61 层 = **0.546 ms** |
| * MoE Communication | 7.843 | 15.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=54·topk=8, H=7168, D+C=3,096,576+6,193,152B, intra on bw=450,000,000,000B/s  → 单次 **0.1286 ms** × 61 层 = **7.843 ms** |
| * MoE Compute | 22.528 | 45.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=432·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.3693 ms** × 61 层 = **22.528 ms** |
| **总计** | **49.900** | **100%** | |

> 通信合计:7.84 ms(15.7%)  — 计算合计:42.06 ms(84.3%)  — 通信/计算 = 0.19×

## ISL=4000, `b200_sxm` (EMPIRICAL), BS=219, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.505 | 59.1% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=219 s=4176 n=?/n_kv=? h=?  → 单次 **0.4772 ms** × 61 层 = **29.108 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 219×2112×7168 (nvfp4)  → 单次 **0.0065 ms** × 61 层 = **0.397 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.11): mem-op 3,139,584B  → 单次 **0.0035 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.511 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.32): mem-op 12,558,336B  → 单次 **0.0050 ms** × 61 层 = **0.303 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.098): mem-op 2,691,072B  → 单次 **0.0034 ms** × 61 层 = **0.209 ms** |
| * GEMM | 1.267 | 2.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 219×4096×7168 (nvfp4)  → 单次 **0.0078 ms** × 61 层 = **0.476 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 219×2112×7168 (nvfp4)  → 单次 **0.0065 ms** × 61 层 = **0.397 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 219×7168×2048 (nvfp4)  → 单次 **0.0065 ms** × 61 层 = **0.395 ms** |
| * MoE Communication | 10.888 | 21.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=219·topk=8, H=7168, D+C=12,558,336+25,116,672B, intra on bw=900,000,000,000B/s  → 单次 **0.1785 ms** × 61 层 = **10.888 ms** |
| * MoE Compute | 7.748 | 15.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1752·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1270 ms** × 61 层 = **7.748 ms** |
| **总计** | **49.923** | **100%** | |

> 通信合计:10.89 ms(21.8%)  — 计算合计:39.03 ms(78.2%)  — 通信/计算 = 0.28×

## ISL=4000, `gb300` (EMPIRICAL), BS=263, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 34.602 | 69.2% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=263 s=4176 n=?/n_kv=? h=?  → 单次 **0.5607 ms** × 61 层 = **34.203 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 263×2112×7168 (nvfp4)  → 单次 **0.0065 ms** × 61 层 = **0.399 ms** |
| Logits + Other | 0.004 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.13): mem-op 3,770,368B  → 单次 **0.0036 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 0.541 | 1.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.35): mem-op 15,081,472B  → 单次 **0.0054 ms** × 61 层 = **0.327 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.12): mem-op 3,231,744B  → 单次 **0.0035 ms** × 61 层 = **0.214 ms** |
| * GEMM | 1.274 | 2.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 263×4096×7168 (nvfp4)  → 单次 **0.0078 ms** × 61 层 = **0.478 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 263×2112×7168 (nvfp4)  → 单次 **0.0065 ms** × 61 层 = **0.399 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 263×7168×2048 (nvfp4)  → 单次 **0.0065 ms** × 61 层 = **0.397 ms** |
| * MoE Communication | 12.095 | 24.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=263·topk=8, H=7168, D+C=15,081,472+30,162,944B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.1983 ms** × 61 层 = **12.095 ms** |
| * MoE Compute | 1.480 | 3.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=16832·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0243 ms** × 61 层 = **1.480 ms** |
| **总计** | **49.997** | **100%** | |

> 通信合计:12.10 ms(24.2%)  — 计算合计:37.90 ms(75.8%)  — 通信/计算 = 0.32×

## ISL=4000, `h800_sxm` (EMPIRICAL), BS=1, TPOT=25.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9.874 | 38.7% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.1512 ms** × 61 层 = **9.224 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.650 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0014): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.368 | 1.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0057): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0012): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| * GEMM | 2.263 | 8.9% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (fp8)  → 单次 **0.0160 ms** × 61 层 = **0.974 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.650 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (fp8)  → 单次 **0.0105 ms** × 61 层 = **0.639 ms** |
| * MoE Communication | 5.003 | 19.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=200,000,000,000B/s  → 单次 **0.0820 ms** × 61 层 = **5.003 ms** |
| * MoE Compute | 8.023 | 31.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1315 ms** × 61 层 = **8.023 ms** |
| **总计** | **25.533** | **100%** | |

> 通信合计:5.00 ms(19.6%)  — 计算合计:20.53 ms(80.4%)  — 通信/计算 = 0.24×

## ISL=4000, `rtx_pro_6000` (EMPIRICAL), BS=2, TPOT=48.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.640 | 42.7% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=2 s=4176 n=?/n_kv=? h=?  → 单次 **0.3267 ms** × 61 层 = **19.927 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×2112×7168 (nvfp4)  → 单次 **0.0117 ms** × 61 层 = **0.712 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0059): mem-op 28,672B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.373 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.023): mem-op 114,688B  → 单次 **0.0031 ms** × 61 层 = **0.188 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0051): mem-op 24,576B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 2.506 | 5.2% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×4096×7168 (nvfp4)  → 单次 **0.0179 ms** × 61 层 = **1.094 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×2112×7168 (nvfp4)  → 单次 **0.0117 ms** × 61 层 = **0.712 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×7168×2048 (nvfp4)  → 单次 **0.0115 ms** × 61 层 = **0.700 ms** |
| * MoE Communication | 5.909 | 12.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=2·topk=8, H=7168, D+C=114,688+229,376B, intra on bw=48,000,000,000B/s  → 单次 **0.0969 ms** × 61 层 = **5.909 ms** |
| * MoE Compute | 18.933 | 39.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=16·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.3104 ms** × 61 层 = **18.933 ms** |
| **总计** | **48.363** | **100%** | |

> 通信合计:5.91 ms(12.2%)  — 计算合计:42.45 ms(87.8%)  — 通信/计算 = 0.14×

## ISL=4000, `ascend_950pr` (EMPIRICAL), BS=2, TPOT=47.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.601 | 43.2% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=2 s=4176 n=?/n_kv=? h=?  → 单次 **0.3261 ms** × 61 层 = **19.890 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×2112×7168 (nvfp4)  → 单次 **0.0117 ms** × 61 层 = **0.711 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0059): mem-op 28,672B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.373 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.023): mem-op 114,688B  → 单次 **0.0031 ms** × 61 层 = **0.188 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0051): mem-op 24,576B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 2.503 | 5.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×4096×7168 (nvfp4)  → 单次 **0.0179 ms** × 61 层 = **1.093 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×2112×7168 (nvfp4)  → 单次 **0.0117 ms** × 61 层 = **0.711 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×7168×2048 (nvfp4)  → 单次 **0.0115 ms** × 61 层 = **0.699 ms** |
| * MoE Communication | 5.280 | 11.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=2·topk=8, H=7168, D+C=114,688+229,376B, intra on bw=1.500e+11B/s  → 单次 **0.0866 ms** × 61 层 = **5.280 ms** |
| * MoE Compute | 18.898 | 39.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=4  → 单次 **0.3098 ms** × 61 层 = **18.898 ms** |
| **总计** | **47.658** | **100%** | |

> 通信合计:5.28 ms(11.1%)  — 计算合计:42.38 ms(88.9%)  — 通信/计算 = 0.12×

## ISL=4000, `b300_sxm` (EMPIRICAL), BS=219, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.505 | 59.1% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=219 s=4176 n=?/n_kv=? h=?  → 单次 **0.4772 ms** × 61 层 = **29.108 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 219×2112×7168 (nvfp4)  → 单次 **0.0065 ms** × 61 层 = **0.397 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.11): mem-op 3,139,584B  → 单次 **0.0035 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.511 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.32): mem-op 12,558,336B  → 单次 **0.0050 ms** × 61 层 = **0.303 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.098): mem-op 2,691,072B  → 单次 **0.0034 ms** × 61 层 = **0.209 ms** |
| * GEMM | 1.267 | 2.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 219×4096×7168 (nvfp4)  → 单次 **0.0078 ms** × 61 层 = **0.476 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 219×2112×7168 (nvfp4)  → 单次 **0.0065 ms** × 61 层 = **0.397 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 219×7168×2048 (nvfp4)  → 单次 **0.0065 ms** × 61 层 = **0.395 ms** |
| * MoE Communication | 10.888 | 21.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=219·topk=8, H=7168, D+C=12,558,336+25,116,672B, intra on bw=900,000,000,000B/s  → 单次 **0.1785 ms** × 61 层 = **10.888 ms** |
| * MoE Compute | 7.748 | 15.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1752·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1270 ms** × 61 层 = **7.748 ms** |
| **总计** | **49.923** | **100%** | |

> 通信合计:10.89 ms(21.8%)  — 计算合计:39.03 ms(78.2%)  — 通信/计算 = 0.28×

## ISL=4000, `rtx_pro_5000` (EMPIRICAL), BS=1, TPOT=43.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.778 | 54.5% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=4176 n=?/n_kv=? h=?  → 单次 **0.3769 ms** × 61 层 = **22.989 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0129 ms** × 61 层 = **0.788 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0035): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.370 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.014): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.186 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.003): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 2.805 | 6.4% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (nvfp4)  → 单次 **0.0204 ms** × 61 层 = **1.242 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0129 ms** × 61 层 = **0.788 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (nvfp4)  → 单次 **0.0127 ms** × 61 层 = **0.774 ms** |
| * MoE Communication | 5.394 | 12.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=48,000,000,000B/s  → 单次 **0.0884 ms** × 61 层 = **5.394 ms** |
| * MoE Compute | 11.249 | 25.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1844 ms** × 61 层 = **11.249 ms** |
| **总计** | **43.598** | **100%** | |

> 通信合计:5.39 ms(12.4%)  — 计算合计:38.20 ms(87.6%)  — 通信/计算 = 0.14×

## ISL=4000, `mi355x` (EMPIRICAL), BS=183, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 25.334 | 50.8% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=183 s=4176 n=?/n_kv=? h=?  → 单次 **0.4088 ms** × 61 层 = **24.939 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 183×2112×7168 (nvfp4)  → 单次 **0.0065 ms** × 61 层 = **0.395 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.096): mem-op 2,623,488B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.487 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.28): mem-op 10,493,952B  → 单次 **0.0046 ms** × 61 层 = **0.283 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.084): mem-op 2,248,704B  → 单次 **0.0034 ms** × 61 层 = **0.204 ms** |
| * GEMM | 1.261 | 2.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 183×4096×7168 (nvfp4)  → 单次 **0.0078 ms** × 61 层 = **0.473 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 183×2112×7168 (nvfp4)  → 单次 **0.0065 ms** × 61 层 = **0.395 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 183×7168×2048 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.393 ms** |
| * MoE Communication | 15.088 | 30.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=183·topk=8, H=7168, D+C=10,493,952+20,987,904B, intra on bw=5.375e+11B/s  → 单次 **0.2473 ms** × 61 层 = **15.088 ms** |
| * MoE Compute | 7.716 | 15.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1464·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1265 ms** × 61 层 = **7.716 ms** |
| **总计** | **49.891** | **100%** | |

> 通信合计:15.09 ms(30.2%)  — 计算合计:34.80 ms(69.8%)  — 通信/计算 = 0.43×

## ISL=4000, `h100_sxm` (EMPIRICAL), BS=1, TPOT=25.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9.874 | 38.8% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.1512 ms** × 61 层 = **9.224 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.650 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0014): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.368 | 1.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0057): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0012): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| * GEMM | 2.263 | 8.9% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (fp8)  → 单次 **0.0160 ms** × 61 层 = **0.974 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.650 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (fp8)  → 单次 **0.0105 ms** × 61 层 = **0.639 ms** |
| * MoE Communication | 4.935 | 19.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=450,000,000,000B/s  → 单次 **0.0809 ms** × 61 层 = **4.935 ms** |
| * MoE Compute | 8.023 | 31.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1315 ms** × 61 层 = **8.023 ms** |
| **总计** | **25.465** | **100%** | |

> 通信合计:4.93 ms(19.4%)  — 计算合计:20.53 ms(80.6%)  — 通信/计算 = 0.24×

## ISL=4000, `mi308x` (EMPIRICAL), BS=31, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.258 | 40.7% | `generation_attention` (query_wideep_generation_mla, compute, empirical ÷0.7): attn b=31 s=4176 n=?/n_kv=? h=?  → 单次 **0.3235 ms** × 61 层 = **19.731 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 31×2112×7168 (fp8)  → 单次 **0.0086 ms** × 61 层 = **0.527 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.027): mem-op 444,416B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.397 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.098): mem-op 1,777,664B  → 单次 **0.0034 ms** × 61 层 = **0.209 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.023): mem-op 380,928B  → 单次 **0.0031 ms** × 61 层 = **0.188 ms** |
| * GEMM | 1.780 | 3.6% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 31×4096×7168 (fp8)  → 单次 **0.0120 ms** × 61 层 = **0.732 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 31×2112×7168 (fp8)  → 单次 **0.0086 ms** × 61 层 = **0.527 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 31×7168×2048 (fp8)  → 单次 **0.0085 ms** × 61 层 = **0.520 ms** |
| * MoE Communication | 6.955 | 14.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=31·topk=8, H=7168, D+C=1,777,664+3,555,328B, intra on bw=4.480e+11B/s  → 单次 **0.1140 ms** × 61 层 = **6.955 ms** |
| * MoE Compute | 20.348 | 40.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=248·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.3336 ms** × 61 层 = **20.348 ms** |
| **总计** | **49.741** | **100%** | |

> 通信合计:6.95 ms(14.0%)  — 计算合计:42.79 ms(86.0%)  — 通信/计算 = 0.16×

## ISL=4000, `l20` (EMPIRICAL), BS=1, TPOT=80.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 37.405 | 46.2% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.5863 ms** × 61 层 = **35.763 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0269 ms** × 61 层 = **1.642 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0055): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.372 | 0.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.022): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.188 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0047): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 6.140 | 7.6% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (fp8)  → 单次 **0.0475 ms** × 61 层 = **2.897 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0269 ms** × 61 层 = **1.642 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (fp8)  → 单次 **0.0263 ms** × 61 层 = **1.601 ms** |
| * MoE Communication | 5.868 | 7.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=25,000,000,000B/s  → 单次 **0.0962 ms** × 61 层 = **5.868 ms** |
| * MoE Compute | 31.108 | 38.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.5100 ms** × 61 层 = **31.108 ms** |
| **总计** | **80.896** | **100%** | |

> 通信合计:5.87 ms(7.3%)  — 计算合计:75.03 ms(92.7%)  — 通信/计算 = 0.08×

## ISL=4000, `rtx4090_48gb` (EMPIRICAL), BS=1, TPOT=70.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 32.105 | 45.7% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.5025 ms** × 61 层 = **30.654 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0238 ms** × 61 层 = **1.451 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.371 | 0.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.019): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.004): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 5.394 | 7.7% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (fp8)  → 单次 **0.0414 ms** × 61 层 = **2.527 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0238 ms** × 61 层 = **1.451 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (fp8)  → 单次 **0.0232 ms** × 61 层 = **1.416 ms** |
| * MoE Communication | 5.762 | 8.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=28,000,000,000B/s  → 单次 **0.0945 ms** × 61 层 = **5.762 ms** |
| * MoE Compute | 26.664 | 37.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.4371 ms** × 61 层 = **26.664 ms** |
| **总计** | **70.299** | **100%** | |

> 通信合计:5.76 ms(8.2%)  — 计算合计:64.54 ms(91.8%)  — 通信/计算 = 0.09×

## ISL=4000, `ppu_m530` (EMPIRICAL), BS=58, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.462 | 71.3% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=58 s=4176 n=?/n_kv=? h=?  → 单次 **0.5718 ms** × 61 层 = **34.877 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 58×2112×7168 (nvfp4)  → 单次 **0.0096 ms** × 61 层 = **0.585 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.1): mem-op 831,488B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.494 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.29): mem-op 3,325,952B  → 单次 **0.0047 ms** × 61 层 = **0.289 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.088): mem-op 712,704B  → 单次 **0.0034 ms** × 61 层 = **0.206 ms** |
| * GEMM | 2.003 | 4.0% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 58×4096×7168 (nvfp4)  → 单次 **0.0138 ms** × 61 层 = **0.841 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 58×2112×7168 (nvfp4)  → 单次 **0.0096 ms** × 61 层 = **0.585 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 58×7168×2048 (nvfp4)  → 单次 **0.0095 ms** × 61 层 = **0.577 ms** |
| * MoE Communication | 8.460 | 17.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=58·topk=8, H=7168, D+C=3,325,952+6,651,904B, intra on bw=400,000,000,000B/s  → 单次 **0.1387 ms** × 61 层 = **8.460 ms** |
| * MoE Compute | 3.318 | 6.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=3712·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0544 ms** × 61 层 = **3.318 ms** |
| **总计** | **49.742** | **100%** | |

> 通信合计:8.46 ms(17.0%)  — 计算合计:41.28 ms(83.0%)  — 通信/计算 = 0.20×

## ISL=4000, `rtx4090` (EMPIRICAL), BS=1, TPOT=70.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 32.105 | 45.7% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.5025 ms** × 61 层 = **30.654 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0238 ms** × 61 层 = **1.451 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.371 | 0.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.019): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.004): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 5.394 | 7.7% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (fp8)  → 单次 **0.0414 ms** × 61 层 = **2.527 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0238 ms** × 61 层 = **1.451 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (fp8)  → 单次 **0.0232 ms** × 61 层 = **1.416 ms** |
| * MoE Communication | 5.762 | 8.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=28,000,000,000B/s  → 单次 **0.0945 ms** × 61 层 = **5.762 ms** |
| * MoE Compute | 26.664 | 37.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.4371 ms** × 61 层 = **26.664 ms** |
| **总计** | **70.299** | **100%** | |

> 通信合计:5.76 ms(8.2%)  — 计算合计:64.54 ms(91.8%)  — 通信/计算 = 0.09×

## ISL=4000, `ppu_m890p` (EMPIRICAL), BS=100, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 36.571 | 73.1% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=100 s=4176 n=?/n_kv=? h=?  → 单次 **0.5912 ms** × 61 层 = **36.063 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 100×2112×7168 (nvfp4)  → 单次 **0.0083 ms** × 61 层 = **0.508 ms** |
| Logits + Other | 0.004 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.12): mem-op 1,433,600B  → 单次 **0.0035 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 0.522 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.33): mem-op 5,734,400B  → 单次 **0.0051 ms** × 61 层 = **0.312 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.1): mem-op 1,228,800B  → 单次 **0.0035 ms** × 61 层 = **0.211 ms** |
| * GEMM | 1.699 | 3.4% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 100×4096×7168 (nvfp4)  → 单次 **0.0113 ms** × 61 层 = **0.690 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 100×2112×7168 (nvfp4)  → 单次 **0.0083 ms** × 61 层 = **0.508 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 100×7168×2048 (nvfp4)  → 单次 **0.0082 ms** × 61 层 = **0.502 ms** |
| * MoE Communication | 7.966 | 15.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=100·topk=8, H=7168, D+C=5,734,400+11,468,800B, intra on bw=800,000,000,000B/s  → 单次 **0.1306 ms** × 61 层 = **7.966 ms** |
| * MoE Compute | 3.237 | 6.5% | `generation_moe` (query_moe, compute, empirical ÷0.8): MoE tok=6400·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0531 ms** × 61 层 = **3.237 ms** |
| **总计** | **49.999** | **100%** | |

> 通信合计:7.97 ms(15.9%)  — 计算合计:42.03 ms(84.1%)  — 通信/计算 = 0.19×

## ISL=4000, `rtx5090` (EMPIRICAL), BS=1, TPOT=34.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.832 | 52.0% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.2814 ms** × 61 层 = **17.166 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0109 ms** × 61 层 = **0.666 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0026): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.369 | 1.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.01): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0023): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 2.326 | 6.8% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (nvfp4)  → 单次 **0.0165 ms** × 61 层 = **1.005 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0109 ms** × 61 层 = **0.666 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (nvfp4)  → 单次 **0.0107 ms** × 61 层 = **0.655 ms** |
| * MoE Communication | 5.394 | 15.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=48,000,000,000B/s  → 单次 **0.0884 ms** × 61 层 = **5.394 ms** |
| * MoE Compute | 8.399 | 24.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1377 ms** × 61 层 = **8.399 ms** |
| **总计** | **34.324** | **100%** | |

> 通信合计:5.39 ms(15.7%)  — 计算合计:28.93 ms(84.3%)  — 通信/计算 = 0.19×

## ISL=4000, `ppu_m890l` (EMPIRICAL), BS=99, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 36.298 | 72.7% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=99 s=4176 n=?/n_kv=? h=?  → 单次 **0.5867 ms** × 61 层 = **35.791 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 99×2112×7168 (nvfp4)  → 单次 **0.0083 ms** × 61 层 = **0.508 ms** |
| Logits + Other | 0.004 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.12): mem-op 1,419,264B  → 单次 **0.0035 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 0.521 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.33): mem-op 5,677,056B  → 单次 **0.0051 ms** × 61 层 = **0.310 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.1): mem-op 1,216,512B  → 单次 **0.0034 ms** × 61 层 = **0.210 ms** |
| * GEMM | 1.699 | 3.4% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 99×4096×7168 (nvfp4)  → 单次 **0.0113 ms** × 61 层 = **0.689 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 99×2112×7168 (nvfp4)  → 单次 **0.0083 ms** × 61 层 = **0.508 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 99×7168×2048 (nvfp4)  → 单次 **0.0082 ms** × 61 层 = **0.502 ms** |
| * MoE Communication | 7.936 | 15.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=99·topk=8, H=7168, D+C=5,677,056+11,354,112B, intra on bw=800,000,000,000B/s  → 单次 **0.1301 ms** × 61 层 = **7.936 ms** |
| * MoE Compute | 3.472 | 7.0% | `generation_moe` (query_moe, compute, empirical ÷0.8): MoE tok=6336·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0569 ms** × 61 层 = **3.472 ms** |
| **总计** | **49.929** | **100%** | |

> 通信合计:7.94 ms(15.9%)  — 计算合计:41.99 ms(84.1%)  — 通信/计算 = 0.19×

## ISL=4000, `gb200` (EMPIRICAL), BS=261, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 34.371 | 68.8% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=261 s=4176 n=?/n_kv=? h=?  → 单次 **0.5569 ms** × 61 层 = **33.972 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 261×2112×7168 (nvfp4)  → 单次 **0.0065 ms** × 61 层 = **0.399 ms** |
| Logits + Other | 0.004 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.13): mem-op 3,741,696B  → 单次 **0.0036 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 0.539 | 1.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.35): mem-op 14,966,784B  → 单次 **0.0053 ms** × 61 层 = **0.326 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.11): mem-op 3,207,168B  → 单次 **0.0035 ms** × 61 层 = **0.214 ms** |
| * GEMM | 1.274 | 2.6% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 261×4096×7168 (nvfp4)  → 单次 **0.0078 ms** × 61 层 = **0.478 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 261×2112×7168 (nvfp4)  → 单次 **0.0065 ms** × 61 层 = **0.399 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 261×7168×2048 (nvfp4)  → 单次 **0.0065 ms** × 61 层 = **0.397 ms** |
| * MoE Communication | 12.041 | 24.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=261·topk=8, H=7168, D+C=14,966,784+29,933,568B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.1974 ms** × 61 层 = **12.041 ms** |
| * MoE Compute | 1.707 | 3.4% | `generation_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16704·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0280 ms** × 61 层 = **1.707 ms** |
| **总计** | **49.935** | **100%** | |

> 通信合计:12.04 ms(24.1%)  — 计算合计:37.89 ms(75.9%)  — 通信/计算 = 0.32×

## ISL=32000, `h20` (EMPIRICAL), BS=3, TPOT=44.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16.982 | 38.5% | `generation_attention` (query_wideep_generation_mla, compute, empirical ÷0.7): attn b=3 s=32176 n=?/n_kv=? h=?  → 单次 **0.2688 ms** × 61 层 = **16.395 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×2112×7168 (fp8)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0035): mem-op 43,008B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.370 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.014): mem-op 172,032B  → 单次 **0.0031 ms** × 61 层 = **0.186 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.003): mem-op 36,864B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 2.017 | 4.6% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×4096×7168 (fp8)  → 单次 **0.0140 ms** × 61 层 = **0.852 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×2112×7168 (fp8)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×7168×2048 (fp8)  → 单次 **0.0095 ms** × 61 层 = **0.579 ms** |
| * MoE Communication | 5.045 | 11.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=3·topk=8, H=7168, D+C=172,032+344,064B, intra on bw=450,000,000,000B/s  → 单次 **0.0827 ms** × 61 层 = **5.045 ms** |
| * MoE Compute | 19.666 | 44.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=24·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.3224 ms** × 61 层 = **19.666 ms** |
| **总计** | **44.083** | **100%** | |

> 通信合计:5.04 ms(11.4%)  — 计算合计:39.04 ms(88.6%)  — 通信/计算 = 0.13×

## ISL=32000, `b200_sxm` (EMPIRICAL), BS=37, TPOT=49.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 34.420 | 69.5% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=37 s=32176 n=?/n_kv=? h=?  → 单次 **0.5579 ms** × 61 层 = **34.032 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 37×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.388 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.022): mem-op 530,432B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.391 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.08): mem-op 2,121,728B  → 单次 **0.0033 ms** × 61 层 = **0.203 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.019): mem-op 454,656B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms** |
| * GEMM | 1.238 | 2.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 37×4096×7168 (nvfp4)  → 单次 **0.0076 ms** × 61 层 = **0.465 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 37×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.388 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 37×7168×2048 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.386 ms** |
| * MoE Communication | 5.895 | 11.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=37·topk=8, H=7168, D+C=2,121,728+4,243,456B, intra on bw=900,000,000,000B/s  → 单次 **0.0966 ms** × 61 层 = **5.895 ms** |
| * MoE Compute | 7.588 | 15.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=296·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1244 ms** × 61 层 = **7.588 ms** |
| **总计** | **49.535** | **100%** | |

> 通信合计:5.90 ms(11.9%)  — 计算合计:43.64 ms(88.1%)  — 通信/计算 = 0.14×

## ISL=32000, `h20_96gb` (EMPIRICAL), BS=3, TPOT=44.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16.982 | 38.5% | `generation_attention` (query_wideep_generation_mla, compute, empirical ÷0.7): attn b=3 s=32176 n=?/n_kv=? h=?  → 单次 **0.2688 ms** × 61 层 = **16.395 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×2112×7168 (fp8)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0035): mem-op 43,008B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.370 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.014): mem-op 172,032B  → 单次 **0.0031 ms** × 61 层 = **0.186 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.003): mem-op 36,864B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 2.017 | 4.6% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×4096×7168 (fp8)  → 单次 **0.0140 ms** × 61 层 = **0.852 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×2112×7168 (fp8)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×7168×2048 (fp8)  → 单次 **0.0095 ms** × 61 层 = **0.579 ms** |
| * MoE Communication | 5.045 | 11.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=3·topk=8, H=7168, D+C=172,032+344,064B, intra on bw=450,000,000,000B/s  → 单次 **0.0827 ms** × 61 层 = **5.045 ms** |
| * MoE Compute | 19.666 | 44.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=24·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.3224 ms** × 61 层 = **19.666 ms** |
| **总计** | **44.083** | **100%** | |

> 通信合计:5.04 ms(11.4%)  — 计算合计:39.04 ms(88.6%)  — 通信/计算 = 0.13×

## ISL=32000, `gb200` (EMPIRICAL), BS=44, TPOT=49.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 40.150 | 81.7% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=44 s=32176 n=?/n_kv=? h=?  → 单次 **0.6518 ms** × 61 层 = **39.762 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 44×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.388 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.025): mem-op 630,784B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.395 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.093): mem-op 2,523,136B  → 单次 **0.0034 ms** × 61 层 = **0.207 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.022): mem-op 540,672B  → 单次 **0.0031 ms** × 61 层 = **0.188 ms** |
| * GEMM | 1.239 | 2.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 44×4096×7168 (nvfp4)  → 单次 **0.0076 ms** × 61 层 = **0.465 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 44×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.388 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 44×7168×2048 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.386 ms** |
| * MoE Communication | 6.087 | 12.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=44·topk=8, H=7168, D+C=2,523,136+5,046,272B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0998 ms** × 61 层 = **6.087 ms** |
| * MoE Compute | 1.288 | 2.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2816·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0211 ms** × 61 层 = **1.288 ms** |
| **总计** | **49.163** | **100%** | |

> 通信合计:6.09 ms(12.4%)  — 计算合计:43.08 ms(87.6%)  — 通信/计算 = 0.14×

## ISL=32000, `b300_sxm` (EMPIRICAL), BS=37, TPOT=49.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 34.420 | 69.5% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=37 s=32176 n=?/n_kv=? h=?  → 单次 **0.5579 ms** × 61 层 = **34.032 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 37×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.388 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.022): mem-op 530,432B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.391 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.08): mem-op 2,121,728B  → 单次 **0.0033 ms** × 61 层 = **0.203 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.019): mem-op 454,656B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms** |
| * GEMM | 1.238 | 2.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 37×4096×7168 (nvfp4)  → 单次 **0.0076 ms** × 61 层 = **0.465 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 37×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.388 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 37×7168×2048 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.386 ms** |
| * MoE Communication | 5.895 | 11.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=37·topk=8, H=7168, D+C=2,121,728+4,243,456B, intra on bw=900,000,000,000B/s  → 单次 **0.0966 ms** × 61 层 = **5.895 ms** |
| * MoE Compute | 7.588 | 15.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=296·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1244 ms** × 61 层 = **7.588 ms** |
| **总计** | **49.535** | **100%** | |

> 通信合计:5.90 ms(11.9%)  — 计算合计:43.64 ms(88.1%)  — 通信/计算 = 0.14×

## ISL=32000, `h800_sxm` (EMPIRICAL), BS=1, TPOT=27.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11.552 | 42.5% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.1787 ms** × 61 层 = **10.902 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.650 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0014): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.368 | 1.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0057): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0012): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| * GEMM | 2.263 | 8.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (fp8)  → 单次 **0.0160 ms** × 61 层 = **0.974 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.650 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (fp8)  → 单次 **0.0105 ms** × 61 层 = **0.639 ms** |
| * MoE Communication | 5.003 | 18.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=200,000,000,000B/s  → 单次 **0.0820 ms** × 61 层 = **5.003 ms** |
| * MoE Compute | 8.023 | 29.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1315 ms** × 61 层 = **8.023 ms** |
| **总计** | **27.211** | **100%** | |

> 通信合计:5.00 ms(18.4%)  — 计算合计:22.21 ms(81.6%)  — 通信/计算 = 0.23×

## ISL=32000, `h200_sxm` (EMPIRICAL), BS=9, TPOT=49.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.069 | 38.8% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=9 s=32176 n=?/n_kv=? h=?  → 单次 **0.3036 ms** × 61 层 = **18.522 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×2112×7168 (fp8)  → 单次 **0.0090 ms** × 61 层 = **0.547 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0089): mem-op 129,024B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.376 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.034): mem-op 516,096B  → 单次 **0.0031 ms** × 61 层 = **0.191 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0076): mem-op 110,592B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| * GEMM | 1.859 | 3.8% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×4096×7168 (fp8)  → 单次 **0.0127 ms** × 61 层 = **0.773 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×2112×7168 (fp8)  → 单次 **0.0090 ms** × 61 层 = **0.547 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×7168×2048 (fp8)  → 单次 **0.0088 ms** × 61 层 = **0.540 ms** |
| * MoE Communication | 5.374 | 10.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=9·topk=8, H=7168, D+C=516,096+1,032,192B, intra on bw=450,000,000,000B/s  → 单次 **0.0881 ms** × 61 层 = **5.374 ms** |
| * MoE Compute | 22.411 | 45.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=72·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.3674 ms** × 61 层 = **22.411 ms** |
| **总计** | **49.091** | **100%** | |

> 通信合计:5.37 ms(10.9%)  — 计算合计:43.72 ms(89.1%)  — 通信/计算 = 0.12×

## ISL=32000, `h100_sxm` (EMPIRICAL), BS=1, TPOT=27.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11.552 | 42.6% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.1787 ms** × 61 层 = **10.902 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.650 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0014): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.368 | 1.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0057): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0012): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| * GEMM | 2.263 | 8.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (fp8)  → 单次 **0.0160 ms** × 61 层 = **0.974 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.650 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (fp8)  → 单次 **0.0105 ms** × 61 层 = **0.639 ms** |
| * MoE Communication | 4.935 | 18.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=450,000,000,000B/s  → 单次 **0.0809 ms** × 61 层 = **4.935 ms** |
| * MoE Compute | 8.023 | 29.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1315 ms** × 61 层 = **8.023 ms** |
| **总计** | **27.143** | **100%** | |

> 通信合计:4.93 ms(18.2%)  — 计算合计:22.21 ms(81.8%)  — 通信/计算 = 0.22×

## ISL=32000, `gb300` (EMPIRICAL), BS=44, TPOT=49.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 40.150 | 81.7% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=44 s=32176 n=?/n_kv=? h=?  → 单次 **0.6518 ms** × 61 层 = **39.762 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 44×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.388 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.025): mem-op 630,784B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.395 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.093): mem-op 2,523,136B  → 单次 **0.0034 ms** × 61 层 = **0.207 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.022): mem-op 540,672B  → 单次 **0.0031 ms** × 61 层 = **0.188 ms** |
| * GEMM | 1.239 | 2.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 44×4096×7168 (nvfp4)  → 单次 **0.0076 ms** × 61 层 = **0.465 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 44×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.388 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 44×7168×2048 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.386 ms** |
| * MoE Communication | 6.087 | 12.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=44·topk=8, H=7168, D+C=2,523,136+5,046,272B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0998 ms** × 61 层 = **6.087 ms** |
| * MoE Compute | 1.288 | 2.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2816·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0211 ms** × 61 层 = **1.288 ms** |
| **总计** | **49.163** | **100%** | |

> 通信合计:6.09 ms(12.4%)  — 计算合计:43.08 ms(87.6%)  — 通信/计算 = 0.14×

## ISL=32000, `rtx_pro_5000` (EMPIRICAL), BS=1, TPOT=47.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.961 | 58.5% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=32176 n=?/n_kv=? h=?  → 单次 **0.4454 ms** × 61 层 = **27.172 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0129 ms** × 61 层 = **0.788 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0035): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.370 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.014): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.186 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.003): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 2.805 | 5.9% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (nvfp4)  → 单次 **0.0204 ms** × 61 层 = **1.242 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0129 ms** × 61 层 = **0.788 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (nvfp4)  → 单次 **0.0127 ms** × 61 层 = **0.774 ms** |
| * MoE Communication | 5.394 | 11.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=48,000,000,000B/s  → 单次 **0.0884 ms** × 61 层 = **5.394 ms** |
| * MoE Compute | 11.249 | 23.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1844 ms** × 61 层 = **11.249 ms** |
| **总计** | **47.781** | **100%** | |

> 通信合计:5.39 ms(11.3%)  — 计算合计:42.39 ms(88.7%)  — 通信/计算 = 0.13×

## ISL=32000, `ascend_950pr` (EMPIRICAL), BS=1, TPOT=40.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.536 | 57.5% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=32176 n=?/n_kv=? h=?  → 单次 **0.3742 ms** × 61 层 = **22.825 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0117 ms** × 61 层 = **0.711 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.003): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.369 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.012): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.186 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0026): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 2.502 | 6.1% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (nvfp4)  → 单次 **0.0179 ms** × 61 层 = **1.092 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0117 ms** × 61 层 = **0.711 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (nvfp4)  → 单次 **0.0115 ms** × 61 层 = **0.699 ms** |
| * MoE Communication | 5.080 | 12.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=1.500e+11B/s  → 单次 **0.0833 ms** × 61 层 = **5.080 ms** |
| * MoE Compute | 9.449 | 23.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4·topk=8, H=7168, I=2048, E=256/EP=4  → 单次 **0.1549 ms** × 61 层 = **9.449 ms** |
| **总计** | **40.939** | **100%** | |

> 通信合计:5.08 ms(12.4%)  — 计算合计:35.86 ms(87.6%)  — 通信/计算 = 0.14×

## ISL=32000, `l20` (EMPIRICAL), BS=1, TPOT=87.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 43.912 | 50.2% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.6929 ms** × 61 层 = **42.270 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0269 ms** × 61 层 = **1.642 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0055): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.372 | 0.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.022): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.188 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0047): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 6.140 | 7.0% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (fp8)  → 单次 **0.0475 ms** × 61 层 = **2.897 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0269 ms** × 61 层 = **1.642 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (fp8)  → 单次 **0.0263 ms** × 61 层 = **1.601 ms** |
| * MoE Communication | 5.868 | 6.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=25,000,000,000B/s  → 单次 **0.0962 ms** × 61 层 = **5.868 ms** |
| * MoE Compute | 31.108 | 35.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.5100 ms** × 61 层 = **31.108 ms** |
| **总计** | **87.403** | **100%** | |

> 通信合计:5.87 ms(6.7%)  — 计算合计:81.53 ms(93.3%)  — 通信/计算 = 0.07×

## ISL=32000, `mi308x` (EMPIRICAL), BS=5, TPOT=48.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.445 | 42.5% | `generation_attention` (query_wideep_generation_mla, compute, empirical ÷0.7): attn b=5 s=32176 n=?/n_kv=? h=?  → 单次 **0.3266 ms** × 61 层 = **19.922 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×2112×7168 (fp8)  → 单次 **0.0086 ms** × 61 层 = **0.523 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0045): mem-op 71,680B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.371 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.018): mem-op 286,720B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0038): mem-op 61,440B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 1.769 | 3.7% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×4096×7168 (fp8)  → 单次 **0.0119 ms** × 61 层 = **0.728 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×2112×7168 (fp8)  → 单次 **0.0086 ms** × 61 层 = **0.523 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×7168×2048 (fp8)  → 单次 **0.0085 ms** × 61 层 = **0.517 ms** |
| * MoE Communication | 5.215 | 10.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=5·topk=8, H=7168, D+C=286,720+573,440B, intra on bw=4.480e+11B/s  → 单次 **0.0855 ms** × 61 层 = **5.215 ms** |
| * MoE Compute | 20.287 | 42.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=40·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.3326 ms** × 61 层 = **20.287 ms** |
| **总计** | **48.089** | **100%** | |

> 通信合计:5.21 ms(10.8%)  — 计算合计:42.87 ms(89.2%)  — 通信/计算 = 0.12×

## ISL=32000, `rtx_pro_6000` (EMPIRICAL), BS=1, TPOT=41.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.579 | 57.1% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=32176 n=?/n_kv=? h=?  → 单次 **0.3749 ms** × 61 层 = **22.868 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0117 ms** × 61 层 = **0.712 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.003): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.369 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.012): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.186 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0026): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 2.505 | 6.1% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (nvfp4)  → 单次 **0.0179 ms** × 61 层 = **1.094 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0117 ms** × 61 层 = **0.712 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (nvfp4)  → 单次 **0.0115 ms** × 61 层 = **0.700 ms** |
| * MoE Communication | 5.394 | 13.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=48,000,000,000B/s  → 单次 **0.0884 ms** × 61 层 = **5.394 ms** |
| * MoE Compute | 9.467 | 22.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1552 ms** × 61 层 = **9.467 ms** |
| **总计** | **41.318** | **100%** | |

> 通信合计:5.39 ms(13.1%)  — 计算合计:35.92 ms(86.9%)  — 通信/计算 = 0.15×

## ISL=32000, `mi355x` (EMPIRICAL), BS=36, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 33.601 | 67.6% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=36 s=32176 n=?/n_kv=? h=?  → 单次 **0.5445 ms** × 61 层 = **33.213 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.388 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.021): mem-op 516,096B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.390 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.078): mem-op 2,064,384B  → 单次 **0.0033 ms** × 61 层 = **0.203 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.018): mem-op 442,368B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms** |
| * GEMM | 1.238 | 2.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×4096×7168 (nvfp4)  → 单次 **0.0076 ms** × 61 层 = **0.465 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.388 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×7168×2048 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.385 ms** |
| * MoE Communication | 6.888 | 13.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=36·topk=8, H=7168, D+C=2,064,384+4,128,768B, intra on bw=5.375e+11B/s  → 单次 **0.1129 ms** × 61 层 = **6.888 ms** |
| * MoE Compute | 7.587 | 15.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=288·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1244 ms** × 61 层 = **7.587 ms** |
| **总计** | **49.708** | **100%** | |

> 通信合计:6.89 ms(13.9%)  — 计算合计:42.82 ms(86.1%)  — 通信/计算 = 0.16×

## ISL=32000, `rtx4090_48gb` (EMPIRICAL), BS=1, TPOT=75.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 37.682 | 49.7% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.5940 ms** × 61 层 = **36.231 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0238 ms** × 61 层 = **1.451 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.371 | 0.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.019): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.004): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 5.394 | 7.1% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (fp8)  → 单次 **0.0414 ms** × 61 层 = **2.527 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0238 ms** × 61 层 = **1.451 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (fp8)  → 单次 **0.0232 ms** × 61 层 = **1.416 ms** |
| * MoE Communication | 5.762 | 7.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=28,000,000,000B/s  → 单次 **0.0945 ms** × 61 层 = **5.762 ms** |
| * MoE Compute | 26.664 | 35.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.4371 ms** × 61 层 = **26.664 ms** |
| **总计** | **75.876** | **100%** | |

> 通信合计:5.76 ms(7.6%)  — 计算合计:70.11 ms(92.4%)  — 通信/计算 = 0.08×

## ISL=32000, `ppu_m890p` (EMPIRICAL), BS=15, TPOT=48.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 38.202 | 79.3% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=15 s=32176 n=?/n_kv=? h=?  → 单次 **0.6181 ms** × 61 层 = **37.704 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×2112×7168 (nvfp4)  → 单次 **0.0082 ms** × 61 层 = **0.498 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.021): mem-op 215,040B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.389 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.076): mem-op 860,160B  → 单次 **0.0033 ms** × 61 层 = **0.202 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.018): mem-op 184,320B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms** |
| * GEMM | 1.667 | 3.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×4096×7168 (nvfp4)  → 单次 **0.0111 ms** × 61 层 = **0.678 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×2112×7168 (nvfp4)  → 单次 **0.0082 ms** × 61 层 = **0.498 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×7168×2048 (nvfp4)  → 单次 **0.0081 ms** × 61 层 = **0.492 ms** |
| * MoE Communication | 5.343 | 11.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=15·topk=8, H=7168, D+C=860,160+1,720,320B, intra on bw=800,000,000,000B/s  → 单次 **0.0876 ms** × 61 层 = **5.343 ms** |
| * MoE Compute | 2.558 | 5.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=960·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0419 ms** × 61 层 = **2.558 ms** |
| **总计** | **48.163** | **100%** | |

> 通信合计:5.34 ms(11.1%)  — 计算合计:42.82 ms(88.9%)  — 通信/计算 = 0.12×

## ISL=32000, `ppu_m890l` (EMPIRICAL), BS=15, TPOT=48.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 38.202 | 79.3% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=15 s=32176 n=?/n_kv=? h=?  → 单次 **0.6181 ms** × 61 层 = **37.704 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×2112×7168 (nvfp4)  → 单次 **0.0082 ms** × 61 层 = **0.498 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.021): mem-op 215,040B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.389 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.076): mem-op 860,160B  → 单次 **0.0033 ms** × 61 层 = **0.202 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.018): mem-op 184,320B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms** |
| * GEMM | 1.667 | 3.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×4096×7168 (nvfp4)  → 单次 **0.0111 ms** × 61 层 = **0.678 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×2112×7168 (nvfp4)  → 单次 **0.0082 ms** × 61 层 = **0.498 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×7168×2048 (nvfp4)  → 单次 **0.0081 ms** × 61 层 = **0.492 ms** |
| * MoE Communication | 5.343 | 11.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=15·topk=8, H=7168, D+C=860,160+1,720,320B, intra on bw=800,000,000,000B/s  → 单次 **0.0876 ms** × 61 层 = **5.343 ms** |
| * MoE Compute | 2.558 | 5.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=960·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0419 ms** × 61 层 = **2.558 ms** |
| **总计** | **48.163** | **100%** | |

> 通信合计:5.34 ms(11.1%)  — 计算合计:42.82 ms(88.9%)  — 通信/计算 = 0.12×

## ISL=32000, `rtx4090` (EMPIRICAL), BS=1, TPOT=75.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 37.682 | 49.7% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.5940 ms** × 61 层 = **36.231 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0238 ms** × 61 层 = **1.451 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.371 | 0.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.019): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.004): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 5.394 | 7.1% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (fp8)  → 单次 **0.0414 ms** × 61 层 = **2.527 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0238 ms** × 61 层 = **1.451 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (fp8)  → 单次 **0.0232 ms** × 61 层 = **1.416 ms** |
| * MoE Communication | 5.762 | 7.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=28,000,000,000B/s  → 单次 **0.0945 ms** × 61 层 = **5.762 ms** |
| * MoE Compute | 26.664 | 35.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.4371 ms** × 61 层 = **26.664 ms** |
| **总计** | **75.876** | **100%** | |

> 通信合计:5.76 ms(7.6%)  — 计算合计:70.11 ms(92.4%)  — 通信/计算 = 0.08×

## ISL=32000, `ppu_m530` (EMPIRICAL), BS=9, TPOT=48.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 37.621 | 77.4% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=9 s=32176 n=?/n_kv=? h=?  → 单次 **0.6073 ms** × 61 层 = **37.044 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×2112×7168 (nvfp4)  → 单次 **0.0095 ms** × 61 层 = **0.577 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.018): mem-op 129,024B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.386 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.066): mem-op 516,096B  → 单次 **0.0033 ms** × 61 层 = **0.199 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.015): mem-op 110,592B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms** |
| * GEMM | 1.977 | 4.1% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×4096×7168 (nvfp4)  → 单次 **0.0136 ms** × 61 层 = **0.832 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×2112×7168 (nvfp4)  → 单次 **0.0095 ms** × 61 层 = **0.577 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×7168×2048 (nvfp4)  → 单次 **0.0093 ms** × 61 层 = **0.569 ms** |
| * MoE Communication | 5.436 | 11.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=9·topk=8, H=7168, D+C=516,096+1,032,192B, intra on bw=400,000,000,000B/s  → 单次 **0.0891 ms** × 61 层 = **5.436 ms** |
| * MoE Compute | 3.175 | 6.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=576·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0520 ms** × 61 层 = **3.175 ms** |
| **总计** | **48.597** | **100%** | |

> 通信合计:5.44 ms(11.2%)  — 计算合计:43.16 ms(88.8%)  — 通信/计算 = 0.13×

## ISL=32000, `rtx5090` (EMPIRICAL), BS=1, TPOT=37.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.956 | 56.0% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.3326 ms** × 61 层 = **20.290 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0109 ms** × 61 层 = **0.666 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0026): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.369 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.01): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0023): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 2.326 | 6.2% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (nvfp4)  → 单次 **0.0165 ms** × 61 层 = **1.005 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0109 ms** × 61 层 = **0.666 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (nvfp4)  → 单次 **0.0107 ms** × 61 层 = **0.655 ms** |
| * MoE Communication | 5.394 | 14.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=48,000,000,000B/s  → 单次 **0.0884 ms** × 61 层 = **5.394 ms** |
| * MoE Compute | 8.399 | 22.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1377 ms** × 61 层 = **8.399 ms** |
| **总计** | **37.447** | **100%** | |

> 通信合计:5.39 ms(14.4%)  — 计算合计:32.05 ms(85.6%)  — 通信/计算 = 0.17×

## ISL=64000, `h20` (EMPIRICAL), BS=2, TPOT=42.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 22.013 | 51.8% | `generation_attention` (query_wideep_generation_mla, compute, empirical ÷0.7): attn b=2 s=64176 n=?/n_kv=? h=?  → 单次 **0.3512 ms** × 61 层 = **21.426 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×2112×7168 (fp8)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0023): mem-op 28,672B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.369 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0092): mem-op 114,688B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.002): mem-op 24,576B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| * GEMM | 2.017 | 4.7% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×4096×7168 (fp8)  → 单次 **0.0140 ms** × 61 层 = **0.851 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×2112×7168 (fp8)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×7168×2048 (fp8)  → 单次 **0.0095 ms** × 61 层 = **0.578 ms** |
| * MoE Communication | 4.990 | 11.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=2·topk=8, H=7168, D+C=114,688+229,376B, intra on bw=450,000,000,000B/s  → 单次 **0.0818 ms** × 61 层 = **4.990 ms** |
| * MoE Compute | 13.111 | 30.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=16·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.2149 ms** × 61 层 = **13.111 ms** |
| **总计** | **42.501** | **100%** | |

> 通信合计:4.99 ms(11.7%)  — 计算合计:37.51 ms(88.3%)  — 通信/计算 = 0.13×

## ISL=64000, `h20_96gb` (EMPIRICAL), BS=2, TPOT=42.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 22.013 | 51.8% | `generation_attention` (query_wideep_generation_mla, compute, empirical ÷0.7): attn b=2 s=64176 n=?/n_kv=? h=?  → 单次 **0.3512 ms** × 61 层 = **21.426 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×2112×7168 (fp8)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0023): mem-op 28,672B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.369 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0092): mem-op 114,688B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.002): mem-op 24,576B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| * GEMM | 2.017 | 4.7% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×4096×7168 (fp8)  → 单次 **0.0140 ms** × 61 层 = **0.851 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×2112×7168 (fp8)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×7168×2048 (fp8)  → 单次 **0.0095 ms** × 61 层 = **0.578 ms** |
| * MoE Communication | 4.990 | 11.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=2·topk=8, H=7168, D+C=114,688+229,376B, intra on bw=450,000,000,000B/s  → 单次 **0.0818 ms** × 61 层 = **4.990 ms** |
| * MoE Compute | 13.111 | 30.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=16·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.2149 ms** × 61 层 = **13.111 ms** |
| **总计** | **42.501** | **100%** | |

> 通信合计:4.99 ms(11.7%)  — 计算合计:37.51 ms(88.3%)  — 通信/计算 = 0.13×

## ISL=64000, `ascend_950pr` (EMPIRICAL), BS=1, TPOT=45.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.551 | 61.3% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=64176 n=?/n_kv=? h=?  → 单次 **0.4400 ms** × 61 层 = **26.840 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0117 ms** × 61 层 = **0.711 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.003): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.369 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.012): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.186 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0026): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 2.502 | 5.6% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (nvfp4)  → 单次 **0.0179 ms** × 61 层 = **1.092 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0117 ms** × 61 层 = **0.711 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (nvfp4)  → 单次 **0.0115 ms** × 61 层 = **0.699 ms** |
| * MoE Communication | 5.080 | 11.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=1.500e+11B/s  → 单次 **0.0833 ms** × 61 层 = **5.080 ms** |
| * MoE Compute | 9.449 | 21.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4·topk=8, H=7168, I=2048, E=256/EP=4  → 单次 **0.1549 ms** × 61 层 = **9.449 ms** |
| **总计** | **44.955** | **100%** | |

> 通信合计:5.08 ms(11.3%)  — 计算合计:39.87 ms(88.7%)  — 通信/计算 = 0.13×

## ISL=64000, `gb300` (EMPIRICAL), BS=23, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 41.431 | 83.1% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=23 s=64176 n=?/n_kv=? h=?  → 单次 **0.6729 ms** × 61 层 = **41.044 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×2112×7168 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.387 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.014): mem-op 329,728B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.381 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.051): mem-op 1,318,912B  → 单次 **0.0032 ms** × 61 层 = **0.196 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.012): mem-op 282,624B  → 单次 **0.0030 ms** × 61 层 = **0.186 ms** |
| * GEMM | 1.236 | 2.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×4096×7168 (nvfp4)  → 单次 **0.0076 ms** × 61 层 = **0.464 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×2112×7168 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.387 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×7168×2048 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.385 ms** |
| * MoE Communication | 5.511 | 11.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=23·topk=8, H=7168, D+C=1,318,912+2,637,824B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0903 ms** × 61 层 = **5.511 ms** |
| * MoE Compute | 1.270 | 2.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1472·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0208 ms** × 61 层 = **1.270 ms** |
| **总计** | **49.832** | **100%** | |

> 通信合计:5.51 ms(11.1%)  — 计算合计:44.32 ms(88.9%)  — 通信/计算 = 0.12×

## ISL=64000, `b200_sxm` (EMPIRICAL), BS=19, TPOT=49.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 34.945 | 70.5% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=19 s=64176 n=?/n_kv=? h=?  → 单次 **0.5665 ms** × 61 层 = **34.557 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 19×2112×7168 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.387 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.011): mem-op 272,384B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.379 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.043): mem-op 1,089,536B  → 单次 **0.0032 ms** × 61 层 = **0.193 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0096): mem-op 233,472B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| * GEMM | 1.235 | 2.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 19×4096×7168 (nvfp4)  → 单次 **0.0076 ms** × 61 层 = **0.464 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 19×2112×7168 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.387 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 19×7168×2048 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.385 ms** |
| * MoE Communication | 5.401 | 10.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=19·topk=8, H=7168, D+C=1,089,536+2,179,072B, intra on bw=900,000,000,000B/s  → 单次 **0.0885 ms** × 61 层 = **5.401 ms** |
| * MoE Compute | 7.572 | 15.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=152·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1241 ms** × 61 层 = **7.572 ms** |
| **总计** | **49.535** | **100%** | |

> 通信合计:5.40 ms(10.9%)  — 计算合计:44.13 ms(89.1%)  — 通信/计算 = 0.12×

## ISL=64000, `mi355x` (EMPIRICAL), BS=18, TPOT=48.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 33.323 | 68.9% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=18 s=64176 n=?/n_kv=? h=?  → 单次 **0.5399 ms** × 61 层 = **32.936 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 18×2112×7168 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.387 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.011): mem-op 258,048B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.378 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.041): mem-op 1,032,192B  → 单次 **0.0032 ms** × 61 层 = **0.193 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0091): mem-op 221,184B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| * GEMM | 1.235 | 2.6% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 18×4096×7168 (nvfp4)  → 单次 **0.0076 ms** × 61 层 = **0.463 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 18×2112×7168 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.387 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 18×7168×2048 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.385 ms** |
| * MoE Communication | 5.884 | 12.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=18·topk=8, H=7168, D+C=1,032,192+2,064,384B, intra on bw=5.375e+11B/s  → 单次 **0.0965 ms** × 61 层 = **5.884 ms** |
| * MoE Compute | 7.571 | 15.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=144·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1241 ms** × 61 层 = **7.571 ms** |
| **总计** | **48.395** | **100%** | |

> 通信合计:5.88 ms(12.2%)  — 计算合计:42.51 ms(87.8%)  — 通信/计算 = 0.14×

## ISL=64000, `gb200` (EMPIRICAL), BS=23, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 41.431 | 83.1% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=23 s=64176 n=?/n_kv=? h=?  → 单次 **0.6729 ms** × 61 层 = **41.044 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×2112×7168 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.387 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.014): mem-op 329,728B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.381 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.051): mem-op 1,318,912B  → 单次 **0.0032 ms** × 61 层 = **0.196 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.012): mem-op 282,624B  → 单次 **0.0030 ms** × 61 层 = **0.186 ms** |
| * GEMM | 1.236 | 2.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×4096×7168 (nvfp4)  → 单次 **0.0076 ms** × 61 层 = **0.464 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×2112×7168 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.387 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×7168×2048 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.385 ms** |
| * MoE Communication | 5.511 | 11.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=23·topk=8, H=7168, D+C=1,318,912+2,637,824B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0903 ms** × 61 层 = **5.511 ms** |
| * MoE Compute | 1.270 | 2.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1472·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0208 ms** × 61 层 = **1.270 ms** |
| **总计** | **49.832** | **100%** | |

> 通信合计:5.51 ms(11.1%)  — 计算合计:44.32 ms(88.9%)  — 通信/计算 = 0.12×

## ISL=64000, `h200_sxm` (EMPIRICAL), BS=4, TPOT=47.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.601 | 37.2% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=4 s=64176 n=?/n_kv=? h=?  → 单次 **0.2796 ms** × 61 层 = **17.055 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×2112×7168 (fp8)  → 单次 **0.0090 ms** × 61 层 = **0.546 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.004): mem-op 57,344B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.370 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.016): mem-op 229,376B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0034): mem-op 49,152B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 1.857 | 3.9% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×4096×7168 (fp8)  → 单次 **0.0127 ms** × 61 层 = **0.772 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×2112×7168 (fp8)  → 单次 **0.0090 ms** × 61 层 = **0.546 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×7168×2048 (fp8)  → 单次 **0.0088 ms** × 61 层 = **0.539 ms** |
| * MoE Communication | 5.099 | 10.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=4·topk=8, H=7168, D+C=229,376+458,752B, intra on bw=450,000,000,000B/s  → 单次 **0.0836 ms** × 61 层 = **5.099 ms** |
| * MoE Compute | 22.398 | 47.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=32·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.3672 ms** × 61 层 = **22.398 ms** |
| **总计** | **47.328** | **100%** | |

> 通信合计:5.10 ms(10.8%)  — 计算合计:42.23 ms(89.2%)  — 通信/计算 = 0.12×

## ISL=64000, `b300_sxm` (EMPIRICAL), BS=19, TPOT=49.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 34.945 | 70.5% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=19 s=64176 n=?/n_kv=? h=?  → 单次 **0.5665 ms** × 61 层 = **34.557 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 19×2112×7168 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.387 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.011): mem-op 272,384B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.379 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.043): mem-op 1,089,536B  → 单次 **0.0032 ms** × 61 层 = **0.193 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0096): mem-op 233,472B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| * GEMM | 1.235 | 2.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 19×4096×7168 (nvfp4)  → 单次 **0.0076 ms** × 61 层 = **0.464 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 19×2112×7168 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.387 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 19×7168×2048 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.385 ms** |
| * MoE Communication | 5.401 | 10.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=19·topk=8, H=7168, D+C=1,089,536+2,179,072B, intra on bw=900,000,000,000B/s  → 单次 **0.0885 ms** × 61 层 = **5.401 ms** |
| * MoE Compute | 7.572 | 15.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=152·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1241 ms** × 61 层 = **7.572 ms** |
| **总计** | **49.535** | **100%** | |

> 通信合计:5.40 ms(10.9%)  — 计算合计:44.13 ms(89.1%)  — 通信/计算 = 0.12×

## ISL=64000, `mi308x` (EMPIRICAL), BS=3, TPOT=46.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.954 | 51.6% | `generation_attention` (query_wideep_generation_mla, compute, empirical ÷0.7): attn b=3 s=64176 n=?/n_kv=? h=?  → 单次 **0.3841 ms** × 61 层 = **23.431 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×2112×7168 (fp8)  → 单次 **0.0086 ms** × 61 层 = **0.523 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0027): mem-op 43,008B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.369 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.011): mem-op 172,032B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0023): mem-op 36,864B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 1.768 | 3.8% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×4096×7168 (fp8)  → 单次 **0.0119 ms** × 61 层 = **0.728 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×2112×7168 (fp8)  → 单次 **0.0086 ms** × 61 层 = **0.523 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×7168×2048 (fp8)  → 单次 **0.0085 ms** × 61 层 = **0.517 ms** |
| * MoE Communication | 5.081 | 11.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=3·topk=8, H=7168, D+C=172,032+344,064B, intra on bw=4.480e+11B/s  → 单次 **0.0833 ms** × 61 层 = **5.081 ms** |
| * MoE Compute | 15.213 | 32.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=24·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.2494 ms** × 61 层 = **15.213 ms** |
| **总计** | **46.388** | **100%** | |

> 通信合计:5.08 ms(11.0%)  — 计算合计:41.31 ms(89.0%)  — 通信/计算 = 0.12×

## ISL=64000, `h800_sxm` (EMPIRICAL), BS=1, TPOT=29.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.470 | 46.2% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.2102 ms** × 61 层 = **12.820 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.650 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0014): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.368 | 1.3% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0057): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0012): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| * GEMM | 2.263 | 7.8% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (fp8)  → 单次 **0.0160 ms** × 61 层 = **0.974 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.650 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (fp8)  → 单次 **0.0105 ms** × 61 层 = **0.639 ms** |
| * MoE Communication | 5.003 | 17.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=200,000,000,000B/s  → 单次 **0.0820 ms** × 61 层 = **5.003 ms** |
| * MoE Compute | 8.023 | 27.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1315 ms** × 61 层 = **8.023 ms** |
| **总计** | **29.129** | **100%** | |

> 通信合计:5.00 ms(17.2%)  — 计算合计:24.13 ms(82.8%)  — 通信/计算 = 0.21×

## ISL=64000, `h100_sxm` (EMPIRICAL), BS=1, TPOT=29.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.470 | 46.3% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.2102 ms** × 61 层 = **12.820 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.650 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0014): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.368 | 1.3% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0057): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0012): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| * GEMM | 2.263 | 7.8% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (fp8)  → 单次 **0.0160 ms** × 61 层 = **0.974 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.650 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (fp8)  → 单次 **0.0105 ms** × 61 层 = **0.639 ms** |
| * MoE Communication | 4.935 | 17.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=450,000,000,000B/s  → 单次 **0.0809 ms** × 61 层 = **4.935 ms** |
| * MoE Compute | 8.023 | 27.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1315 ms** × 61 层 = **8.023 ms** |
| **总计** | **29.061** | **100%** | |

> 通信合计:4.93 ms(17.0%)  — 计算合计:24.13 ms(83.0%)  — 通信/计算 = 0.20×

## ISL=64000, `l20` (EMPIRICAL), BS=1, TPOT=94.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 51.348 | 54.1% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.8149 ms** × 61 层 = **49.706 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0269 ms** × 61 层 = **1.642 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0055): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.372 | 0.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.022): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.188 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0047): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 6.140 | 6.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (fp8)  → 单次 **0.0475 ms** × 61 层 = **2.897 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0269 ms** × 61 层 = **1.642 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (fp8)  → 单次 **0.0263 ms** × 61 层 = **1.601 ms** |
| * MoE Communication | 5.868 | 6.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=25,000,000,000B/s  → 单次 **0.0962 ms** × 61 层 = **5.868 ms** |
| * MoE Compute | 31.108 | 32.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.5100 ms** × 61 层 = **31.108 ms** |
| **总计** | **94.839** | **100%** | |

> 通信合计:5.87 ms(6.2%)  — 计算合计:88.97 ms(93.8%)  — 通信/计算 = 0.07×

## ISL=64000, `rtx4090` (EMPIRICAL), BS=1, TPOT=82.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 44.056 | 53.6% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.6984 ms** × 61 层 = **42.605 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0238 ms** × 61 层 = **1.451 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.371 | 0.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.019): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.004): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 5.394 | 6.6% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (fp8)  → 单次 **0.0414 ms** × 61 层 = **2.527 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0238 ms** × 61 层 = **1.451 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (fp8)  → 单次 **0.0232 ms** × 61 层 = **1.416 ms** |
| * MoE Communication | 5.762 | 7.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=28,000,000,000B/s  → 单次 **0.0945 ms** × 61 层 = **5.762 ms** |
| * MoE Compute | 26.664 | 32.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.4371 ms** × 61 层 = **26.664 ms** |
| **总计** | **82.250** | **100%** | |

> 通信合计:5.76 ms(7.0%)  — 计算合计:76.49 ms(93.0%)  — 通信/计算 = 0.08×

## ISL=64000, `rtx_pro_6000` (EMPIRICAL), BS=1, TPOT=45.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.602 | 60.9% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=64176 n=?/n_kv=? h=?  → 单次 **0.4408 ms** × 61 层 = **26.891 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0117 ms** × 61 层 = **0.712 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.003): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.369 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.012): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.186 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0026): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 2.505 | 5.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (nvfp4)  → 单次 **0.0179 ms** × 61 层 = **1.094 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0117 ms** × 61 层 = **0.712 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (nvfp4)  → 单次 **0.0115 ms** × 61 层 = **0.700 ms** |
| * MoE Communication | 5.394 | 11.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=48,000,000,000B/s  → 单次 **0.0884 ms** × 61 层 = **5.394 ms** |
| * MoE Compute | 9.467 | 20.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1552 ms** × 61 层 = **9.467 ms** |
| **总计** | **45.341** | **100%** | |

> 通信合计:5.39 ms(11.9%)  — 计算合计:39.95 ms(88.1%)  — 通信/计算 = 0.14×

## ISL=64000, `ppu_m530` (EMPIRICAL), BS=4, TPOT=45.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 34.686 | 76.5% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=4 s=64176 n=?/n_kv=? h=?  → 单次 **0.5592 ms** × 61 层 = **34.110 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×2112×7168 (nvfp4)  → 单次 **0.0094 ms** × 61 层 = **0.576 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0079): mem-op 57,344B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.375 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.031): mem-op 229,376B  → 单次 **0.0031 ms** × 61 层 = **0.190 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0068): mem-op 49,152B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| * GEMM | 1.975 | 4.4% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×4096×7168 (nvfp4)  → 单次 **0.0136 ms** × 61 层 = **0.831 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×2112×7168 (nvfp4)  → 单次 **0.0094 ms** × 61 层 = **0.576 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×7168×2048 (nvfp4)  → 单次 **0.0093 ms** × 61 层 = **0.568 ms** |
| * MoE Communication | 5.127 | 11.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=4·topk=8, H=7168, D+C=229,376+458,752B, intra on bw=400,000,000,000B/s  → 单次 **0.0840 ms** × 61 层 = **5.127 ms** |
| * MoE Compute | 3.160 | 7.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=256·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0518 ms** × 61 层 = **3.160 ms** |
| **总计** | **45.325** | **100%** | |

> 通信合计:5.13 ms(11.3%)  — 计算合计:40.20 ms(88.7%)  — 通信/计算 = 0.13×

## ISL=64000, `ppu_m890l` (EMPIRICAL), BS=8, TPOT=49.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 39.837 | 80.4% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=8 s=64176 n=?/n_kv=? h=?  → 单次 **0.6449 ms** × 61 层 = **39.340 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×2112×7168 (nvfp4)  → 单次 **0.0081 ms** × 61 层 = **0.497 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.011): mem-op 114,688B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.378 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.043): mem-op 458,752B  → 单次 **0.0032 ms** × 61 层 = **0.193 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0095): mem-op 98,304B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| * GEMM | 1.665 | 3.4% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×4096×7168 (nvfp4)  → 单次 **0.0111 ms** × 61 层 = **0.677 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×2112×7168 (nvfp4)  → 单次 **0.0081 ms** × 61 层 = **0.497 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×7168×2048 (nvfp4)  → 单次 **0.0081 ms** × 61 层 = **0.491 ms** |
| * MoE Communication | 5.127 | 10.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=8·topk=8, H=7168, D+C=458,752+917,504B, intra on bw=800,000,000,000B/s  → 单次 **0.0840 ms** × 61 层 = **5.127 ms** |
| * MoE Compute | 2.544 | 5.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=512·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0417 ms** × 61 层 = **2.544 ms** |
| **总计** | **49.554** | **100%** | |

> 通信合计:5.13 ms(10.3%)  — 计算合计:44.43 ms(89.7%)  — 通信/计算 = 0.12×

## ISL=64000, `rtx4090_48gb` (EMPIRICAL), BS=1, TPOT=82.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 44.056 | 53.6% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.6984 ms** × 61 层 = **42.605 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0238 ms** × 61 层 = **1.451 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.371 | 0.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.019): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.004): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 5.394 | 6.6% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (fp8)  → 单次 **0.0414 ms** × 61 层 = **2.527 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0238 ms** × 61 层 = **1.451 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (fp8)  → 单次 **0.0232 ms** × 61 层 = **1.416 ms** |
| * MoE Communication | 5.762 | 7.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=28,000,000,000B/s  → 单次 **0.0945 ms** × 61 层 = **5.762 ms** |
| * MoE Compute | 26.664 | 32.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.4371 ms** × 61 层 = **26.664 ms** |
| **总计** | **82.250** | **100%** | |

> 通信合计:5.76 ms(7.0%)  — 计算合计:76.49 ms(93.0%)  — 通信/计算 = 0.08×

## ISL=64000, `rtx_pro_5000` (EMPIRICAL), BS=1, TPOT=52.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 32.742 | 62.3% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.5238 ms** × 61 层 = **31.954 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0129 ms** × 61 层 = **0.788 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0035): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.370 | 0.7% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.014): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.186 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.003): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 2.805 | 5.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (nvfp4)  → 单次 **0.0204 ms** × 61 层 = **1.242 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0129 ms** × 61 层 = **0.788 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (nvfp4)  → 单次 **0.0127 ms** × 61 层 = **0.774 ms** |
| * MoE Communication | 5.394 | 10.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=48,000,000,000B/s  → 单次 **0.0884 ms** × 61 层 = **5.394 ms** |
| * MoE Compute | 11.249 | 21.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1844 ms** × 61 层 = **11.249 ms** |
| **总计** | **52.563** | **100%** | |

> 通信合计:5.39 ms(10.3%)  — 计算合计:47.17 ms(89.7%)  — 通信/计算 = 0.11×

## ISL=64000, `ppu_m890p` (EMPIRICAL), BS=8, TPOT=49.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 39.837 | 80.4% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=8 s=64176 n=?/n_kv=? h=?  → 单次 **0.6449 ms** × 61 层 = **39.340 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×2112×7168 (nvfp4)  → 单次 **0.0081 ms** × 61 层 = **0.497 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.011): mem-op 114,688B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.378 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.043): mem-op 458,752B  → 单次 **0.0032 ms** × 61 层 = **0.193 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0095): mem-op 98,304B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| * GEMM | 1.665 | 3.4% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×4096×7168 (nvfp4)  → 单次 **0.0111 ms** × 61 层 = **0.677 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×2112×7168 (nvfp4)  → 单次 **0.0081 ms** × 61 层 = **0.497 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×7168×2048 (nvfp4)  → 单次 **0.0081 ms** × 61 层 = **0.491 ms** |
| * MoE Communication | 5.127 | 10.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=8·topk=8, H=7168, D+C=458,752+917,504B, intra on bw=800,000,000,000B/s  → 单次 **0.0840 ms** × 61 层 = **5.127 ms** |
| * MoE Compute | 2.544 | 5.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=512·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0417 ms** × 61 层 = **2.544 ms** |
| **总计** | **49.554** | **100%** | |

> 通信合计:5.13 ms(10.3%)  — 计算合计:44.43 ms(89.7%)  — 通信/计算 = 0.12×

## ISL=64000, `rtx5090` (EMPIRICAL), BS=1, TPOT=41.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.525 | 59.8% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.3911 ms** × 61 层 = **23.859 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0109 ms** × 61 层 = **0.666 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0026): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.369 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.01): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0023): mem-op 12,288B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 2.326 | 5.7% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×7168 (nvfp4)  → 单次 **0.0165 ms** × 61 层 = **1.005 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0109 ms** × 61 层 = **0.666 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×2048 (nvfp4)  → 单次 **0.0107 ms** × 61 层 = **0.655 ms** |
| * MoE Communication | 5.394 | 13.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=7168, D+C=57,344+114,688B, intra on bw=48,000,000,000B/s  → 单次 **0.0884 ms** × 61 层 = **5.394 ms** |
| * MoE Compute | 8.399 | 20.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.1377 ms** × 61 层 = **8.399 ms** |
| **总计** | **41.016** | **100%** | |

> 通信合计:5.39 ms(13.2%)  — 计算合计:35.62 ms(86.8%)  — 通信/计算 = 0.15×

## 通信 vs 计算汇总


**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 7.94 | 15.9% | 42.05 | 84.1% | 0.19× |
| 32000 | 3.33 | 6.7% | 46.32 | 93.3% | 0.07× |
| 64000 | 2.89 | 5.9% | 46.49 | 94.1% | 0.06× |

**`ppu_m890p` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 5.11 | 10.2% | 44.81 | 89.8% | 0.11× |
| 32000 | 2.87 | 5.8% | 46.54 | 94.2% | 0.06× |
| 64000 | 2.66 | 5.4% | 46.14 | 94.6% | 0.06× |

**`h100_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2.47 | 14.8% | 14.23 | 85.2% | 0.17× |
| 32000 | 2.47 | 13.8% | 15.40 | 86.2% | 0.16× |
| 64000 | 2.47 | 12.8% | 16.75 | 87.2% | 0.15× |

**`rtx5090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2.70 | 11.8% | 20.16 | 88.2% | 0.13× |
| 32000 | 2.70 | 10.8% | 22.34 | 89.2% | 0.12× |
| 64000 | 2.70 | 9.8% | 24.84 | 90.2% | 0.11× |

**`mi355x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 12.17 | 24.4% | 37.77 | 75.6% | 0.32× |
| 32000 | 4.23 | 8.5% | 45.75 | 91.5% | 0.09× |
| 64000 | 3.36 | 6.7% | 46.49 | 93.3% | 0.07× |

**`ppu_m890l` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4.99 | 10.0% | 44.78 | 90.0% | 0.11× |
| 32000 | 2.87 | 5.8% | 46.54 | 94.2% | 0.06× |
| 64000 | 2.66 | 5.4% | 46.14 | 94.6% | 0.06× |

**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3.51 | 7.1% | 46.13 | 92.9% | 0.08× |
| 32000 | 2.60 | 5.5% | 45.05 | 94.5% | 0.06× |
| 64000 | 2.52 | 6.0% | 39.34 | 94.0% | 0.06× |

**`rtx4090_48gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2.88 | 5.7% | 47.29 | 94.3% | 0.06× |
| 32000 | 2.88 | 5.3% | 51.20 | 94.7% | 0.06× |
| 64000 | 2.88 | 4.9% | 55.66 | 95.1% | 0.05× |

**`rtx4090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2.88 | 5.7% | 47.29 | 94.3% | 0.06× |
| 32000 | 2.88 | 5.3% | 51.20 | 94.7% | 0.06× |
| 64000 | 2.88 | 4.9% | 55.66 | 95.1% | 0.05× |

**`h800_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2.50 | 15.0% | 14.23 | 85.0% | 0.18× |
| 32000 | 2.50 | 14.0% | 15.40 | 86.0% | 0.16× |
| 64000 | 2.50 | 13.0% | 16.75 | 87.0% | 0.15× |

**`ascend_950pr` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2.84 | 5.7% | 46.58 | 94.3% | 0.06× |
| 32000 | 2.74 | 5.6% | 45.99 | 94.4% | 0.06× |
| 64000 | 2.64 | 6.0% | 41.18 | 94.0% | 0.06× |

**`l20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2.93 | 5.0% | 55.18 | 95.0% | 0.05× |
| 32000 | 2.93 | 4.7% | 59.73 | 95.3% | 0.05× |
| 64000 | 2.93 | 4.3% | 64.94 | 95.7% | 0.05× |

**`ppu_m530` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 5.65 | 11.4% | 44.09 | 88.6% | 0.13× |
| 32000 | 3.00 | 6.0% | 46.78 | 94.0% | 0.06× |
| 64000 | 2.72 | 5.5% | 46.42 | 94.5% | 0.06× |

**`rtx_pro_5000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3.21 | 6.5% | 45.96 | 93.5% | 0.07× |
| 32000 | 2.95 | 6.5% | 42.33 | 93.5% | 0.07× |
| 64000 | 2.70 | 7.5% | 33.27 | 92.5% | 0.08× |

**`mi308x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4.51 | 9.0% | 45.39 | 91.0% | 0.10× |
| 32000 | 2.77 | 5.8% | 45.00 | 94.2% | 0.06× |
| 64000 | 2.61 | 5.5% | 44.43 | 94.5% | 0.06× |

**`gb200` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 8.57 | 17.1% | 41.42 | 82.9% | 0.21× |
| 32000 | 3.46 | 7.0% | 46.20 | 93.0% | 0.07× |
| 64000 | 2.96 | 5.9% | 46.89 | 94.1% | 0.06× |

**`h20_96gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3.51 | 7.1% | 46.13 | 92.9% | 0.08× |
| 32000 | 2.58 | 5.9% | 41.22 | 94.1% | 0.06× |
| 64000 | 2.49 | 8.6% | 26.60 | 91.4% | 0.09× |

**`rtx_pro_6000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3.21 | 7.7% | 38.68 | 92.3% | 0.08× |
| 32000 | 3.21 | 6.5% | 46.08 | 93.5% | 0.07× |
| 64000 | 2.95 | 6.7% | 41.26 | 93.3% | 0.07× |

**`h200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 6.45 | 12.9% | 43.46 | 87.1% | 0.15× |
| 32000 | 3.10 | 6.3% | 46.23 | 93.7% | 0.07× |
| 64000 | 2.77 | 5.7% | 45.97 | 94.3% | 0.06× |

**`b200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 7.93 | 15.9% | 41.99 | 84.1% | 0.19× |
| 32000 | 3.33 | 6.7% | 46.32 | 93.3% | 0.07× |
| 64000 | 2.89 | 5.9% | 46.49 | 94.1% | 0.06× |

**`gb300` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 8.65 | 17.3% | 41.28 | 82.7% | 0.21× |
| 32000 | 3.46 | 7.0% | 46.20 | 93.0% | 0.07× |
| 64000 | 2.96 | 5.9% | 46.89 | 94.1% | 0.06× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 5.81 | 11.6% | 44.11 | 88.4% | 0.13× |
| 32000 | 5.04 | 11.4% | 39.04 | 88.6% | 0.13× |
| 64000 | 4.99 | 11.7% | 37.51 | 88.3% | 0.13× |

**`h20_96gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 5.81 | 11.6% | 44.11 | 88.4% | 0.13× |
| 32000 | 5.04 | 11.4% | 39.04 | 88.6% | 0.13× |
| 64000 | 4.99 | 11.7% | 37.51 | 88.3% | 0.13× |

**`h200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 7.84 | 15.7% | 42.06 | 84.3% | 0.19× |
| 32000 | 5.37 | 10.9% | 43.72 | 89.1% | 0.12× |
| 64000 | 5.10 | 10.8% | 42.23 | 89.2% | 0.12× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 10.89 | 21.8% | 39.03 | 78.2% | 0.28× |
| 32000 | 5.90 | 11.9% | 43.64 | 88.1% | 0.14× |
| 64000 | 5.40 | 10.9% | 44.13 | 89.1% | 0.12× |

**`gb300` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 12.10 | 24.2% | 37.90 | 75.8% | 0.32× |
| 32000 | 6.09 | 12.4% | 43.08 | 87.6% | 0.14× |
| 64000 | 5.51 | 11.1% | 44.32 | 88.9% | 0.12× |

**`h800_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 5.00 | 19.6% | 20.53 | 80.4% | 0.24× |
| 32000 | 5.00 | 18.4% | 22.21 | 81.6% | 0.23× |
| 64000 | 5.00 | 17.2% | 24.13 | 82.8% | 0.21× |

**`rtx_pro_6000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 5.91 | 12.2% | 42.45 | 87.8% | 0.14× |
| 32000 | 5.39 | 13.1% | 35.92 | 86.9% | 0.15× |
| 64000 | 5.39 | 11.9% | 39.95 | 88.1% | 0.14× |

**`ascend_950pr` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 5.28 | 11.1% | 42.38 | 88.9% | 0.12× |
| 32000 | 5.08 | 12.4% | 35.86 | 87.6% | 0.14× |
| 64000 | 5.08 | 11.3% | 39.87 | 88.7% | 0.13× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 10.89 | 21.8% | 39.03 | 78.2% | 0.28× |
| 32000 | 5.90 | 11.9% | 43.64 | 88.1% | 0.14× |
| 64000 | 5.40 | 10.9% | 44.13 | 89.1% | 0.12× |

**`rtx_pro_5000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 5.39 | 12.4% | 38.20 | 87.6% | 0.14× |
| 32000 | 5.39 | 11.3% | 42.39 | 88.7% | 0.13× |
| 64000 | 5.39 | 10.3% | 47.17 | 89.7% | 0.11× |

**`mi355x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 15.09 | 30.2% | 34.80 | 69.8% | 0.43× |
| 32000 | 6.89 | 13.9% | 42.82 | 86.1% | 0.16× |
| 64000 | 5.88 | 12.2% | 42.51 | 87.8% | 0.14× |

**`h100_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4.93 | 19.4% | 20.53 | 80.6% | 0.24× |
| 32000 | 4.93 | 18.2% | 22.21 | 81.8% | 0.22× |
| 64000 | 4.93 | 17.0% | 24.13 | 83.0% | 0.20× |

**`mi308x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 6.95 | 14.0% | 42.79 | 86.0% | 0.16× |
| 32000 | 5.21 | 10.8% | 42.87 | 89.2% | 0.12× |
| 64000 | 5.08 | 11.0% | 41.31 | 89.0% | 0.12× |

**`l20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 5.87 | 7.3% | 75.03 | 92.7% | 0.08× |
| 32000 | 5.87 | 6.7% | 81.53 | 93.3% | 0.07× |
| 64000 | 5.87 | 6.2% | 88.97 | 93.8% | 0.07× |

**`rtx4090_48gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 5.76 | 8.2% | 64.54 | 91.8% | 0.09× |
| 32000 | 5.76 | 7.6% | 70.11 | 92.4% | 0.08× |
| 64000 | 5.76 | 7.0% | 76.49 | 93.0% | 0.08× |

**`ppu_m530` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 8.46 | 17.0% | 41.28 | 83.0% | 0.20× |
| 32000 | 5.44 | 11.2% | 43.16 | 88.8% | 0.13× |
| 64000 | 5.13 | 11.3% | 40.20 | 88.7% | 0.13× |

**`rtx4090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 5.76 | 8.2% | 64.54 | 91.8% | 0.09× |
| 32000 | 5.76 | 7.6% | 70.11 | 92.4% | 0.08× |
| 64000 | 5.76 | 7.0% | 76.49 | 93.0% | 0.08× |

**`ppu_m890p` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 7.97 | 15.9% | 42.03 | 84.1% | 0.19× |
| 32000 | 5.34 | 11.1% | 42.82 | 88.9% | 0.12× |
| 64000 | 5.13 | 10.3% | 44.43 | 89.7% | 0.12× |

**`rtx5090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 5.39 | 15.7% | 28.93 | 84.3% | 0.19× |
| 32000 | 5.39 | 14.4% | 32.05 | 85.6% | 0.17× |
| 64000 | 5.39 | 13.2% | 35.62 | 86.8% | 0.15× |

**`ppu_m890l` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 7.94 | 15.9% | 41.99 | 84.1% | 0.19× |
| 32000 | 5.34 | 11.1% | 42.82 | 88.9% | 0.12× |
| 64000 | 5.13 | 10.3% | 44.43 | 89.7% | 0.12× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 12.04 | 24.1% | 37.89 | 75.9% | 0.32× |
| 32000 | 6.09 | 12.4% | 43.08 | 87.6% | 0.14× |
| 64000 | 5.51 | 11.1% | 44.32 | 88.9% | 0.12× |

# 系统对比总览

## 硬件规格对比

| 指标 | b300_sxm | ppu_m890p | h100_sxm | rtx5090 | mi355x | ppu_m890l | h20 | rtx4090_48gb | rtx4090 | h800_sxm | ascend_950pr | l20 | ppu_m530 | rtx_pro_5000 | mi308x | gb200 | h20_96gb | rtx_pro_6000 | h200_sxm | b200_sxm | gb300 | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 288 GiB | 144 GiB | 80 GiB | 32 GiB | 288 GiB | 96 GiB | 141 GiB | 48 GiB | 24 GiB | 80 GiB | 128 GiB | 48 GiB | 64 GiB | 72 GiB | 192 GiB | 185 GiB | 96 GiB | 96 GiB | 141 GiB | 180 GiB | 278 GiB | ppu_m890p=0.50×, h100_sxm=0.28×, rtx5090=0.11×, mi355x=1.00×, ppu_m890l=0.33×, h20=0.49×, rtx4090_48gb=0.17×, rtx4090=0.08×, h800_sxm=0.28×, ascend_950pr=0.44×, l20=0.17×, ppu_m530=0.22×, rtx_pro_5000=0.25×, mi308x=0.67×, gb200=0.64×, h20_96gb=0.33×, rtx_pro_6000=0.33×, h200_sxm=0.49×, b200_sxm=0.62×, gb300=0.96× |
| HBM 带宽 | 8.0 TB/s | 3.4 TB/s | 3.4 TB/s | 1.8 TB/s | 8.0 TB/s | 3.4 TB/s | 4.1 TB/s | 1.0 TB/s | 1.0 TB/s | 3.4 TB/s | 1.6 TB/s | 0.9 TB/s | 2.4 TB/s | 1.3 TB/s | 5.3 TB/s | 8.0 TB/s | 4.1 TB/s | 1.6 TB/s | 4.8 TB/s | 8.0 TB/s | 8.0 TB/s | ppu_m890p=0.42×, h100_sxm=0.42×, rtx5090=0.23×, mi355x=1.00×, ppu_m890l=0.42×, h20=0.51×, rtx4090_48gb=0.13×, rtx4090=0.13×, h800_sxm=0.42×, ascend_950pr=0.20×, l20=0.11×, ppu_m530=0.30×, rtx_pro_5000=0.17×, mi308x=0.66×, gb200=1.00×, h20_96gb=0.51×, rtx_pro_6000=0.20×, h200_sxm=0.60×, b200_sxm=1.00×, gb300=1.00× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 415 TFLOPS | 989 TFLOPS | 419 TFLOPS | 2517 TFLOPS | 383 TFLOPS | 148 TFLOPS | 330 TFLOPS | 330 TFLOPS | 989 TFLOPS | 425 TFLOPS | 239 TFLOPS | 246 TFLOPS | 274 TFLOPS | 203 TFLOPS | 2500 TFLOPS | 148 TFLOPS | 468 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | ppu_m890p=0.18×, h100_sxm=0.44×, rtx5090=0.19×, mi355x=1.12×, ppu_m890l=0.17×, h20=0.07×, rtx4090_48gb=0.15×, rtx4090=0.15×, h800_sxm=0.44×, ascend_950pr=0.19×, l20=0.11×, ppu_m530=0.11×, rtx_pro_5000=0.12×, mi308x=0.09×, gb200=1.11×, h20_96gb=0.07×, rtx_pro_6000=0.21×, h200_sxm=0.44×, b200_sxm=1.00×, gb300=1.11× |
| FP8 TFLOPS | 4500 TFLOPS | 830 TFLOPS | 1978 TFLOPS | 838 TFLOPS | 5033 TFLOPS | 766 TFLOPS | 296 TFLOPS | 661 TFLOPS | 661 TFLOPS | 1979 TFLOPS | 800 TFLOPS | 478 TFLOPS | 491 TFLOPS | 549 TFLOPS | 406 TFLOPS | 5000 TFLOPS | 296 TFLOPS | 1000 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | ppu_m890p=0.18×, h100_sxm=0.44×, rtx5090=0.19×, mi355x=1.12×, ppu_m890l=0.17×, h20=0.07×, rtx4090_48gb=0.15×, rtx4090=0.15×, h800_sxm=0.44×, ascend_950pr=0.18×, l20=0.11×, ppu_m530=0.11×, rtx_pro_5000=0.12×, mi308x=0.09×, gb200=1.11×, h20_96gb=0.07×, rtx_pro_6000=0.22×, h200_sxm=0.44×, b200_sxm=1.00×, gb300=1.11× |
| FP4 TFLOPS | 13125 TFLOPS | 1660 TFLOPS | — | 1678 TFLOPS | 10066 TFLOPS | 1532 TFLOPS | — | — | — | — | 1600 TFLOPS | — | 982 TFLOPS | 1098 TFLOPS | — | 10000 TFLOPS | — | 2000 TFLOPS | — | 9000 TFLOPS | 15000 TFLOPS | ppu_m890p=0.13×, h100_sxm=—, rtx5090=0.13×, mi355x=0.77×, ppu_m890l=0.12×, h20=—, rtx4090_48gb=—, rtx4090=—, h800_sxm=—, ascend_950pr=0.12×, l20=—, ppu_m530=0.07×, rtx_pro_5000=0.08×, mi308x=—, gb200=0.76×, h20_96gb=—, rtx_pro_6000=0.15×, h200_sxm=—, b200_sxm=0.69×, gb300=1.14× |
| TDP | 1400 W | 1000 W | 700 W | 575 W | 750 W | 850 W | 400 W | 450 W | 450 W | 700 W | 600 W | 275 W | 450 W | 250 W | 650 W | 1200 W | 500 W | 600 W | 700 W | 1000 W | 1400 W | ppu_m890p=0.71×, h100_sxm=0.50×, rtx5090=0.41×, mi355x=0.54×, ppu_m890l=0.61×, h20=0.29×, rtx4090_48gb=0.32×, rtx4090=0.32×, h800_sxm=0.50×, ascend_950pr=0.43×, l20=0.20×, ppu_m530=0.32×, rtx_pro_5000=0.18×, mi308x=0.46×, gb200=0.86×, h20_96gb=0.36×, rtx_pro_6000=0.43×, h200_sxm=0.50×, b200_sxm=0.71×, gb300=1.00× |
| SM 架构版本 | 103 | 0 | 90 | 100 | 0 | 0 | 90 | 89 | 89 | 90 | 0 | 89 | 0 | 100 | 0 | 100 | 90 | 100 | 90 | 100 | 103 | — |
| 每节点 GPU 数 | 8 | 64 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 8 | 4 | 8 | 64 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 800 GB/s | 450 GB/s | 48 GB/s | 538 GB/s | 800 GB/s | 450 GB/s | 28 GB/s | 28 GB/s | 200 GB/s | 150 GB/s | 25 GB/s | 400 GB/s | 48 GB/s | 448 GB/s | 900 GB/s | 450 GB/s | 48 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | ppu_m890p=0.89×, h100_sxm=0.50×, rtx5090=0.05×, mi355x=0.60×, ppu_m890l=0.89×, h20=0.50×, rtx4090_48gb=0.03×, rtx4090=0.03×, h800_sxm=0.22×, ascend_950pr=0.17×, l20=0.03×, ppu_m530=0.44×, rtx_pro_5000=0.05×, mi308x=0.50×, gb200=1.00×, h20_96gb=0.50×, rtx_pro_6000=0.05×, h200_sxm=0.50×, b200_sxm=1.00×, gb300=1.00× |
| 节点间单 GPU 带宽 | 100 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | ppu_m890p=8.00×, h100_sxm=0.50×, rtx5090=0.50×, mi355x=0.50×, ppu_m890l=8.00×, h20=0.50×, rtx4090_48gb=0.50×, rtx4090=0.50×, h800_sxm=0.50×, ascend_950pr=0.50×, l20=0.50×, ppu_m530=4.00×, rtx_pro_5000=0.50×, mi308x=0.50×, gb200=9.00×, h20_96gb=0.50×, rtx_pro_6000=0.50×, h200_sxm=0.50×, b200_sxm=1.00×, gb300=9.00× |
| 互联拓扑 | nvswitch | icn_switch | nvswitch | pcie | fullmesh | icn_switch | nvswitch | pcie | pcie | nvswitch | fullmesh | pcie | icn_switch | pcie | fullmesh | nvswitch | nvswitch | pcie | nvswitch | nvswitch | nvswitch | — |
| PCIe 带宽 | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | ppu_m890p=1.00×, h100_sxm=0.50×, rtx5090=0.50×, mi355x=0.50×, ppu_m890l=1.00×, h20=0.50×, rtx4090_48gb=0.25×, rtx4090=0.25×, h800_sxm=0.50×, ascend_950pr=0.50×, l20=0.25×, ppu_m530=1.00×, rtx_pro_5000=0.50×, mi308x=0.50×, gb200=0.50×, h20_96gb=0.50×, rtx_pro_6000=0.50×, h200_sxm=0.50×, b200_sxm=1.00×, gb300=0.50× |

## 端到端对比

| 指标 | b300_sxm | ppu_m890p | h100_sxm | rtx5090 | mi355x | ppu_m890l | h20 | rtx4090_48gb | rtx4090 | h800_sxm | ascend_950pr | l20 | ppu_m530 | rtx_pro_5000 | mi308x | gb200 | h20_96gb | rtx_pro_6000 | h200_sxm | b200_sxm | gb300 | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **401** | **173** | **1** | **1** | **349** | **165** | **39** | **1** | **1** | **1** | **4** | **1** | **104** | **3** | **62** | **447** | **39** | **3** | **146** | **400** | **453** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 3208 | 11072 | 8 | 8 | 2792 | 10560 | 312 | 8 | 8 | 8 | 16 | 8 | 6656 | 24 | 496 | 28608 | 312 | 24 | 1168 | 3200 | 28992 | — |
| 单 decode step 延时(= TPOT) | 49.992 ms | 49.916 ms | 16.697 ms | 22.852 ms | 49.938 ms | 49.760 ms | 49.639 ms | 50.172 ms | 50.172 ms | 16.731 ms | 49.418 ms | 58.107 ms | 49.741 ms | 49.176 ms | 49.907 ms | 49.992 ms | 49.639 ms | 41.894 ms | 49.900 ms | 49.914 ms | 49.929 ms | ppu_m890p=1.00×, h100_sxm=0.33×, rtx5090=0.46×, mi355x=1.00×, ppu_m890l=1.00×, h20=0.99×, rtx4090_48gb=1.00×, rtx4090=1.00×, h800_sxm=0.33×, ascend_950pr=0.99×, l20=1.16×, ppu_m530=0.99×, rtx_pro_5000=0.98×, mi308x=1.00×, gb200=1.00×, h20_96gb=0.99×, rtx_pro_6000=0.84×, h200_sxm=1.00×, b200_sxm=1.00×, gb300=1.00×  (越低越好) |
| tokens/s/gpu | 8021.204 | 3465.808 | 59.890 | 43.760 | 6988.693 | 3315.908 | 785.673 | 19.931 | 19.931 | 59.768 | 80.943 | 17.210 | 2090.837 | 61.005 | 1242.304 | 8941.446 | 785.673 | 71.609 | 2925.843 | 8013.856 | 9072.900 | ppu_m890p=0.43×, h100_sxm=0.01×, rtx5090=0.01×, mi355x=0.87×, ppu_m890l=0.41×, h20=0.10×, rtx4090_48gb=0.00×, rtx4090=0.00×, h800_sxm=0.01×, ascend_950pr=0.01×, l20=0.00×, ppu_m530=0.26×, rtx_pro_5000=0.01×, mi308x=0.15×, gb200=1.11×, h20_96gb=0.10×, rtx_pro_6000=0.01×, h200_sxm=0.36×, b200_sxm=1.00×, gb300=1.13×  (越高越好) |
| Σ sol_math(SDK 口径) | 25.650 ms | 48.238 ms | 2.585 ms | 2.944 ms | 26.521 ms | 49.557 ms | 34.201 ms | 3.234 ms | 3.234 ms | 2.620 ms | 3.821 ms | 3.422 ms | 49.399 ms | 4.344 ms | 40.087 ms | 27.070 ms | 34.201 ms | 3.869 ms | 23.639 ms | 26.319 ms | 26.614 ms | ppu_m890p=1.88×, h100_sxm=0.10×, rtx5090=0.11×, mi355x=1.03×, ppu_m890l=1.93×, h20=1.33×, rtx4090_48gb=0.13×, rtx4090=0.13×, h800_sxm=0.10×, ascend_950pr=0.15×, l20=0.13×, ppu_m530=1.93×, rtx_pro_5000=0.17×, mi308x=1.56×, gb200=1.06×, h20_96gb=1.33×, rtx_pro_6000=0.15×, h200_sxm=0.92×, b200_sxm=1.03×, gb300=1.04×  (越低越好) |
| Σ sol_mem(SDK 口径) | 42.055 ms | 42.267 ms | 14.230 ms | 20.155 ms | 37.767 ms | 40.715 ms | 33.517 ms | 47.293 ms | 47.293 ms | 14.230 ms | 46.578 ms | 55.175 ms | 40.911 ms | 45.964 ms | 28.815 ms | 40.559 ms | 33.517 ms | 38.683 ms | 43.456 ms | 41.972 ms | 41.054 ms | ppu_m890p=1.01×, h100_sxm=0.34×, rtx5090=0.48×, mi355x=0.90×, ppu_m890l=0.97×, h20=0.80×, rtx4090_48gb=1.12×, rtx4090=1.12×, h800_sxm=0.34×, ascend_950pr=1.11×, l20=1.31×, ppu_m530=0.97×, rtx_pro_5000=1.09×, mi308x=0.69×, gb200=0.96×, h20_96gb=0.80×, rtx_pro_6000=0.92×, h200_sxm=1.03×, b200_sxm=1.00×, gb300=0.98×  (越低越好) |
| MFU | 51.30 % | 96.63 % | 15.48 % | 12.88 % | 53.11 % | 99.58 % | 68.90 % | 6.45 % | 6.45 % | 15.66 % | 7.73 % | 5.89 % | 99.31 % | 8.83 % | 80.32 % | 54.14 % | 68.90 % | 9.24 % | 47.37 % | 52.73 % | 53.30 % | ppu_m890p=1.88×, h100_sxm=0.30×, rtx5090=0.25×, mi355x=1.04×, ppu_m890l=1.94×, h20=1.34×, rtx4090_48gb=0.13×, rtx4090=0.13×, h800_sxm=0.31×, ascend_950pr=0.15×, l20=0.11×, ppu_m530=1.94×, rtx_pro_5000=0.17×, mi308x=1.57×, gb200=1.06×, h20_96gb=1.34×, rtx_pro_6000=0.18×, h200_sxm=0.92×, b200_sxm=1.03×, gb300=1.04×  (越高越好) |
| MBU | 84.12 % | 84.67 % | 85.22 % | 88.20 % | 75.62 % | 81.82 % | 67.52 % | 94.26 % | 94.26 % | 85.05 % | 94.25 % | 94.95 % | 82.24 % | 93.47 % | 57.73 % | 81.13 % | 67.52 % | 92.33 % | 87.08 % | 84.08 % | 82.22 % | ppu_m890p=1.01×, h100_sxm=1.01×, rtx5090=1.05×, mi355x=0.90×, ppu_m890l=0.97×, h20=0.80×, rtx4090_48gb=1.12×, rtx4090=1.12×, h800_sxm=1.01×, ascend_950pr=1.12×, l20=1.13×, ppu_m530=0.98×, rtx_pro_5000=1.11×, mi308x=0.69×, gb200=0.96×, h20_96gb=0.80×, rtx_pro_6000=1.10×, h200_sxm=1.04×, b200_sxm=1.00×, gb300=0.98×  (越高越好) |
| 显存合计 / 容量 | 108.8 / 288 GiB (✅) | 37.9 / 144 GiB (✅) | 90.4 / 80 GiB (❌ OOM) | 53.6 / 32 GiB (❌ OOM) | 101.6 / 288 GiB (✅) | 36.8 / 96 GiB (✅) | 95.7 / 141 GiB (✅) | 90.4 / 48 GiB (❌ OOM) | 90.4 / 24 GiB (❌ OOM) | 90.4 / 80 GiB (❌ OOM) | 99.0 / 128 GiB (✅) | 90.4 / 48 GiB (❌ OOM) | 28.3 / 64 GiB (✅) | 53.8 / 72 GiB (✅) | 98.8 / 192 GiB (✅) | 75.8 / 185 GiB (✅) | 95.7 / 96 GiB (✅) | 53.8 / 96 GiB (✅) | 110.4 / 141 GiB (✅) | 108.7 / 180 GiB (✅) | 76.6 / 278 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | b300_sxm | ppu_m890p | h100_sxm | rtx5090 | mi355x | ppu_m890l | h20 | rtx4090_48gb | rtx4090 | h800_sxm | ascend_950pr | l20 | ppu_m530 | rtx_pro_5000 | mi308x | gb200 | h20_96gb | rtx_pro_6000 | h200_sxm | b200_sxm | gb300 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | max_bs=401  TPOT=49.99ms  tok/s/gpu=8021.2 | max_bs=173  TPOT=49.92ms  tok/s/gpu=3465.8 | — | — | max_bs=349  TPOT=49.94ms  tok/s/gpu=6988.7 | max_bs=165  TPOT=49.76ms  tok/s/gpu=3315.9 | max_bs=39  TPOT=49.64ms  tok/s/gpu=785.7 | — | — | — | max_bs=4  TPOT=49.42ms  tok/s/gpu=80.9 | — | — | max_bs=104  TPOT=49.74ms  tok/s/gpu=2090.8 | max_bs=3  TPOT=49.18ms  tok/s/gpu=61.0 | max_bs=62  TPOT=49.91ms  tok/s/gpu=1242.3 | max_bs=447  TPOT=49.99ms  tok/s/gpu=8941.4 | max_bs=39  TPOT=49.64ms  tok/s/gpu=785.7 | — | max_bs=3  TPOT=41.89ms  tok/s/gpu=71.6 | max_bs=146  TPOT=49.90ms  tok/s/gpu=2925.8 | max_bs=400  TPOT=49.91ms  tok/s/gpu=8013.9 | max_bs=453  TPOT=49.93ms  tok/s/gpu=9072.9 |

## 大类耗时对比

| 算子大类 | b300_sxm | ppu_m890p | h100_sxm | rtx5090 | mi355x | ppu_m890l | h20 | rtx4090_48gb | rtx4090 | h800_sxm | ascend_950pr | l20 | ppu_m530 | rtx_pro_5000 | mi308x | gb200 | h20_96gb | rtx_pro_6000 | h200_sxm | b200_sxm | gb300 | 差值(vs b300_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 35.129 ms | 39.168 ms | 6.457 ms | 12.016 ms | 30.914 ms | 38.964 ms | 23.833 ms | 21.458 ms | 21.458 ms | 6.457 ms | 14.734 ms | 25.034 ms | 38.237 ms | 17.058 ms | 27.623 ms | 38.858 ms | 23.833 ms | 14.355 ms | 24.096 ms | 35.048 ms | 39.344 ms | +4.039 ms | 1.11× |
| MoE 计算 | 6.326 ms | 4.480 ms | 6.418 ms | 6.719 ms | 6.290 ms | 4.629 ms | 21.062 ms | 21.331 ms | 21.331 ms | 6.418 ms | 30.237 ms | 24.886 ms | 4.552 ms | 26.997 ms | 16.337 ms | 1.921 ms | 21.062 ms | 22.720 ms | 18.214 ms | 6.326 ms | 1.298 ms | -1.847 ms | 0.71× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.941 ms | 5.110 ms | 2.467 ms | 2.697 ms | 12.174 ms | 4.986 ms | 3.510 ms | 2.881 ms | 2.881 ms | 2.502 ms | 2.840 ms | 2.934 ms | 5.650 ms | 3.212 ms | 4.515 ms | 8.572 ms | 3.510 ms | 3.212 ms | 6.446 ms | 7.927 ms | 8.654 ms | -2.831 ms | 0.64× |
| GEMM | 0.386 ms | 0.945 ms | 1.354 ms | 1.417 ms | 0.377 ms | 0.977 ms | 1.195 ms | 4.500 ms | 4.500 ms | 1.354 ms | 1.597 ms | 5.250 ms | 1.121 ms | 1.900 ms | 1.385 ms | 0.406 ms | 1.195 ms | 1.599 ms | 1.017 ms | 0.403 ms | 0.395 ms | +0.559 ms | 2.45× |
| Elementwise / Norm | 0.214 ms | 0.217 ms | 0.001 ms | 0.002 ms | 0.186 ms | 0.207 ms | 0.041 ms | 0.004 ms | 0.004 ms | 0.001 ms | 0.011 ms | 0.005 ms | 0.185 ms | 0.010 ms | 0.050 ms | 0.238 ms | 0.041 ms | 0.008 ms | 0.130 ms | 0.213 ms | 0.241 ms | +0.003 ms | 1.02× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`ppu_m890p` 单卡吞吐(tokens/s/gpu)= **3465.8**,`b300_sxm` = **8021.2**,后者高 **2.31×**。问:为什么 `ppu_m890p` 吞吐更低?

### 第一步:`ppu_m890p` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `ppu_m890p` 的 TPOT?

| 算子大类 | `ppu_m890p` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| Attention | 39.168  (78.5%) | 35.129  (70.3%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.110  (10.2%) | 7.941  (15.9%) |
| MoE 计算 | 4.480  (9.0%) | 6.326  (12.7%) |
| GEMM | 0.945  (1.9%) | 0.386  (0.8%) |

### 第三步:根因 —— 哪个硬件轴让 `ppu_m890p` 受限?

- **Attention**(`ppu_m890p` 耗 **39.17 ms**,占 78%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `ppu_m890p` 此轴 = 8.000e+12,`b300_sxm` = 3.400e+12(差 **0.42×**)。  若 `ppu_m890p` 拥有 `b300_sxm` 的 mem_bw,这段延时会降到 ≈ 92.16 ms(省 -52.99 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`ppu_m890p` 耗 **5.11 ms**,占 10%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `ppu_m890p` 此轴 = 4.500e+15,`b300_sxm` = 8.300e+14(差 **0.18×**)。  若 `ppu_m890p` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 27.70 ms(省 -22.59 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 计算**(`ppu_m890p` 耗 **4.48 ms**,占 9%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `ppu_m890p` 此轴 = 4.500e+15,`b300_sxm` = 8.300e+14(差 **0.18×**)。  若 `ppu_m890p` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 24.29 ms(省 -19.81 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**401**
- **全局 batch**(DP=1 × per-DP):**401**

### 在 max_bs=401 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.992 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **8021.2** |
| tokens/s(整集群 / 单 decode worker) | 64169.6 |
| seq/s(请求速率) | 322.460 |
| seq/s/gpu | 40.3080 |

### 在 max_bs=401 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 55.11 |
| 激活 activations | 0.37 |
| NCCL / 其他       | 4.20 |
| **合计**          | **108.82** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=401 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=401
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
| 单 decode step 延时(= TPOT) | **49.992 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.996 ms |
| TPOT(decode 平均每 token) | 49.992 ms |
| tokens/s/gpu | 8021.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 25.650 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 42.055 ms |
| MFU(Σ sol_math / 每步实测) | 51.30% |
| MBU(Σ sol_mem / 每步实测)  | 84.12% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 55.11 |
| 激活 activations  | 0.37 |
| NCCL / 其他        | 4.20 |
| **合计**           | **108.82** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 35.129 | 70.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.941 | 15.9% | 8 |
| MoE 计算 | 6.326 | 12.7% | 8 |
| GEMM | 0.386 | 0.8% | 32 |
| Elementwise / Norm | 0.214 | 0.4% | 24 |
| **合计** | **49.996** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**173**
- **全局 batch**(DP=1 × per-DP):**173**

### 在 max_bs=173 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.916 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.03 |
| **tokens/s/gpu(单卡吞吐)** | **3465.8** |
| tokens/s(整集群 / 单 decode worker) | 221811.7 |
| seq/s(请求速率) | 1114.632 |
| seq/s/gpu | 17.4160 |

### 在 max_bs=173 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 23.78 |
| 激活 activations | 0.16 |
| NCCL / 其他       | 4.20 |
| **合计**          | **37.87** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=173 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=173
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
| 单 decode step 延时(= TPOT) | **49.916 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.919 ms |
| TPOT(decode 平均每 token) | 49.916 ms |
| tokens/s/gpu | 3465.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 48.238 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 42.267 ms |
| MFU(Σ sol_math / 每步实测) | 96.63% |
| MBU(Σ sol_mem / 每步实测)  | 84.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 23.78 |
| 激活 activations  | 0.16 |
| NCCL / 其他        | 4.20 |
| **合计**           | **37.87** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 39.168 | 78.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.110 | 10.2% | 8 |
| MoE 计算 | 4.480 | 9.0% | 8 |
| GEMM | 0.945 | 1.9% | 32 |
| Elementwise / Norm | 0.217 | 0.4% | 24 |
| **合计** | **49.919** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **16.697 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 16.698 ms |
| TPOT(decode 平均每 token) | 16.697 ms |
| tokens/s/gpu | 59.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.585 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.230 ms |
| MFU(Σ sol_math / 每步实测) | 15.48% |
| MBU(Σ sol_mem / 每步实测)  | 85.22% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **90.45** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 6.457 | 38.7% | 7 |
| MoE 计算 | 6.418 | 38.4% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.467 | 14.8% | 7 |
| GEMM | 1.354 | 8.1% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 21 |
| **合计** | **16.698** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **22.852 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 22.853 ms |
| TPOT(decode 平均每 token) | 22.852 ms |
| tokens/s/gpu | 43.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.944 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 20.155 ms |
| MFU(Σ sol_math / 每步实测) | 12.88% |
| MBU(Σ sol_mem / 每步实测)  | 88.20% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **53.57** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 12.016 | 52.6% | 7 |
| MoE 计算 | 6.719 | 29.4% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.697 | 11.8% | 7 |
| GEMM | 1.417 | 6.2% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 21 |
| **合计** | **22.853** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**349**
- **全局 batch**(DP=1 × per-DP):**349**

### 在 max_bs=349 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.938 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.02 |
| **tokens/s/gpu(单卡吞吐)** | **6988.7** |
| tokens/s(整集群 / 单 decode worker) | 55909.5 |
| seq/s(请求速率) | 280.952 |
| seq/s/gpu | 35.1190 |

### 在 max_bs=349 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 47.97 |
| 激活 activations | 0.32 |
| NCCL / 其他       | 4.20 |
| **合计**          | **101.62** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=349 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=349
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
| 单 decode step 延时(= TPOT) | **49.938 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.941 ms |
| TPOT(decode 平均每 token) | 49.938 ms |
| tokens/s/gpu | 6988.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 26.521 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.767 ms |
| MFU(Σ sol_math / 每步实测) | 53.11% |
| MBU(Σ sol_mem / 每步实测)  | 75.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 47.97 |
| 激活 activations  | 0.32 |
| NCCL / 其他        | 4.20 |
| **合计**           | **101.62** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 30.914 | 61.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12.174 | 24.4% | 8 |
| MoE 计算 | 6.290 | 12.6% | 8 |
| GEMM | 0.377 | 0.8% | 32 |
| Elementwise / Norm | 0.186 | 0.4% | 24 |
| **合计** | **49.941** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**165**
- **全局 batch**(DP=1 × per-DP):**165**

### 在 max_bs=165 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.760 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.10 |
| **tokens/s/gpu(单卡吞吐)** | **3315.9** |
| tokens/s(整集群 / 单 decode worker) | 212218.1 |
| seq/s(请求速率) | 1066.423 |
| seq/s/gpu | 16.6630 |

### 在 max_bs=165 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 22.68 |
| 激活 activations | 0.15 |
| NCCL / 其他       | 4.20 |
| **合计**          | **36.76** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=165 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=165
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
| 单 decode step 延时(= TPOT) | **49.760 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.763 ms |
| TPOT(decode 平均每 token) | 49.760 ms |
| tokens/s/gpu | 3315.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 49.557 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 40.715 ms |
| MFU(Σ sol_math / 每步实测) | 99.58% |
| MBU(Σ sol_mem / 每步实测)  | 81.82% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 22.68 |
| 激活 activations  | 0.15 |
| NCCL / 其他        | 4.20 |
| **合计**           | **36.76** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 38.964 | 78.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.986 | 10.0% | 8 |
| MoE 计算 | 4.629 | 9.3% | 8 |
| GEMM | 0.977 | 2.0% | 32 |
| Elementwise / Norm | 0.207 | 0.4% | 24 |
| **合计** | **49.763** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**39**
- **全局 batch**(DP=1 × per-DP):**39**

### 在 max_bs=39 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.639 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.14 |
| **tokens/s/gpu(单卡吞吐)** | **785.7** |
| tokens/s(整集群 / 单 decode worker) | 6285.4 |
| seq/s(请求速率) | 31.585 |
| seq/s/gpu | 3.9480 |

### 在 max_bs=39 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 5.36 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.67** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=39 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=39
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
| 单 decode step 延时(= TPOT) | **49.639 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.641 ms |
| TPOT(decode 平均每 token) | 49.639 ms |
| tokens/s/gpu | 785.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 34.201 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.517 ms |
| MFU(Σ sol_math / 每步实测) | 68.90% |
| MBU(Σ sol_mem / 每步实测)  | 67.52% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 5.36 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.67** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.833 | 48.0% | 8 |
| MoE 计算 | 21.062 | 42.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.510 | 7.1% | 8 |
| GEMM | 1.195 | 2.4% | 32 |
| Elementwise / Norm | 0.041 | 0.1% | 24 |
| **合计** | **49.641** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **50.172 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 50.174 ms |
| TPOT(decode 平均每 token) | 50.172 ms |
| tokens/s/gpu | 19.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.234 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 47.293 ms |
| MFU(Σ sol_math / 每步实测) | 6.45% |
| MBU(Σ sol_mem / 每步实测)  | 94.26% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **90.45** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 21.458 | 42.8% | 7 |
| MoE 计算 | 21.331 | 42.5% | 7 |
| GEMM | 4.500 | 9.0% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.881 | 5.7% | 7 |
| Elementwise / Norm | 0.004 | 0.0% | 21 |
| **合计** | **50.174** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **50.172 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 50.174 ms |
| TPOT(decode 平均每 token) | 50.172 ms |
| tokens/s/gpu | 19.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.234 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 47.293 ms |
| MFU(Σ sol_math / 每步实测) | 6.45% |
| MBU(Σ sol_mem / 每步实测)  | 94.26% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **90.45** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 21.458 | 42.8% | 7 |
| MoE 计算 | 21.331 | 42.5% | 7 |
| GEMM | 4.500 | 9.0% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.881 | 5.7% | 7 |
| Elementwise / Norm | 0.004 | 0.0% | 21 |
| **合计** | **50.174** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **16.731 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 16.732 ms |
| TPOT(decode 平均每 token) | 16.731 ms |
| tokens/s/gpu | 59.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.620 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.230 ms |
| MFU(Σ sol_math / 每步实测) | 15.66% |
| MBU(Σ sol_mem / 每步实测)  | 85.05% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **90.45** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 6.457 | 38.6% | 7 |
| MoE 计算 | 6.418 | 38.4% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.502 | 15.0% | 7 |
| GEMM | 1.354 | 8.1% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 21 |
| **合计** | **16.732** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**4**
- **全局 batch**(DP=1 × per-DP):**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.418 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.24 |
| **tokens/s/gpu(单卡吞吐)** | **80.9** |
| tokens/s(整集群 / 单 decode worker) | 323.8 |
| seq/s(请求速率) | 1.627 |
| seq/s/gpu | 0.4070 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 94.17 |
| KV cache         | 0.55 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **99.02** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=200, BS=4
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
| 单 decode step 延时(= TPOT) | **49.418 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.418 ms |
| TPOT(decode 平均每 token) | 49.418 ms |
| tokens/s/gpu | 80.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.821 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 46.578 ms |
| MFU(Σ sol_math / 每步实测) | 7.73% |
| MBU(Σ sol_mem / 每步实测)  | 94.25% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 94.17 |
| KV cache          | 0.55 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **99.02** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 30.237 | 61.2% | 8 |
| Attention | 14.734 | 29.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.840 | 5.7% | 8 |
| GEMM | 1.597 | 3.2% | 32 |
| Elementwise / Norm | 0.011 | 0.0% | 24 |
| **合计** | **49.418** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `4` |
| `domain_size` | `4` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **58.107 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 58.109 ms |
| TPOT(decode 平均每 token) | 58.107 ms |
| tokens/s/gpu | 17.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.422 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 55.175 ms |
| MFU(Σ sol_math / 每步实测) | 5.89% |
| MBU(Σ sol_mem / 每步实测)  | 94.95% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **90.45** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 25.034 | 43.1% | 7 |
| MoE 计算 | 24.886 | 42.8% | 7 |
| GEMM | 5.250 | 9.0% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.934 | 5.0% | 7 |
| Elementwise / Norm | 0.005 | 0.0% | 21 |
| **合计** | **58.109** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**104**
- **全局 batch**(DP=1 × per-DP):**104**

### 在 max_bs=104 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.741 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.10 |
| **tokens/s/gpu(单卡吞吐)** | **2090.8** |
| tokens/s(整集群 / 单 decode worker) | 133813.6 |
| seq/s(请求速率) | 672.430 |
| seq/s/gpu | 10.5070 |

### 在 max_bs=104 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 14.29 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **28.32** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=104 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=104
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
| 单 decode step 延时(= TPOT) | **49.741 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.744 ms |
| TPOT(decode 平均每 token) | 49.741 ms |
| tokens/s/gpu | 2090.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 49.399 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 40.911 ms |
| MFU(Σ sol_math / 每步实测) | 99.31% |
| MBU(Σ sol_mem / 每步实测)  | 82.24% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 14.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **28.32** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 38.237 | 76.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.650 | 11.4% | 8 |
| MoE 计算 | 4.552 | 9.2% | 8 |
| GEMM | 1.121 | 2.3% | 32 |
| Elementwise / Norm | 0.185 | 0.4% | 24 |
| **合计** | **49.744** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**3**
- **全局 batch**(DP=1 × per-DP):**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.176 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.34 |
| **tokens/s/gpu(单卡吞吐)** | **61.0** |
| tokens/s(整集群 / 单 decode worker) | 488.0 |
| seq/s(请求速率) | 2.452 |
| seq/s/gpu | 0.3070 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 0.41 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **53.85** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=3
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
| 单 decode step 延时(= TPOT) | **49.176 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.176 ms |
| TPOT(decode 平均每 token) | 49.176 ms |
| tokens/s/gpu | 61.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.344 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 45.964 ms |
| MFU(Σ sol_math / 每步实测) | 8.83% |
| MBU(Σ sol_mem / 每步实测)  | 93.47% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 0.41 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **53.85** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 26.997 | 54.9% | 8 |
| Attention | 17.058 | 34.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.212 | 6.5% | 8 |
| GEMM | 1.900 | 3.9% | 32 |
| Elementwise / Norm | 0.010 | 0.0% | 24 |
| **合计** | **49.176** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**62**
- **全局 batch**(DP=1 × per-DP):**62**

### 在 max_bs=62 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.907 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.04 |
| **tokens/s/gpu(单卡吞吐)** | **1242.3** |
| tokens/s(整集群 / 单 decode worker) | 9938.4 |
| seq/s(请求速率) | 49.942 |
| seq/s/gpu | 6.2430 |

### 在 max_bs=62 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 8.52 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **98.83** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=62 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=62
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
| 单 decode step 延时(= TPOT) | **49.907 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.910 ms |
| TPOT(decode 平均每 token) | 49.907 ms |
| tokens/s/gpu | 1242.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 40.087 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.815 ms |
| MFU(Σ sol_math / 每步实测) | 80.32% |
| MBU(Σ sol_mem / 每步实测)  | 57.73% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 8.52 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **98.83** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.623 | 55.3% | 8 |
| MoE 计算 | 16.337 | 32.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.515 | 9.0% | 8 |
| GEMM | 1.385 | 2.8% | 32 |
| Elementwise / Norm | 0.050 | 0.1% | 24 |
| **合计** | **49.910** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**447**
- **全局 batch**(DP=1 × per-DP):**447**

### 在 max_bs=447 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.992 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **8941.4** |
| tokens/s(整集群 / 单 decode worker) | 572252.5 |
| seq/s(请求速率) | 2875.641 |
| seq/s/gpu | 44.9320 |

### 在 max_bs=447 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 61.43 |
| 激活 activations | 0.41 |
| NCCL / 其他       | 4.20 |
| **合计**          | **75.78** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=447 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=447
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
| 单 decode step 延时(= TPOT) | **49.992 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.995 ms |
| TPOT(decode 平均每 token) | 49.992 ms |
| tokens/s/gpu | 8941.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 27.070 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 40.559 ms |
| MFU(Σ sol_math / 每步实测) | 54.14% |
| MBU(Σ sol_mem / 每步实测)  | 81.13% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 61.43 |
| 激活 activations  | 0.41 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.78** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 38.858 | 77.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.572 | 17.1% | 8 |
| MoE 计算 | 1.921 | 3.8% | 8 |
| GEMM | 0.406 | 0.8% | 32 |
| Elementwise / Norm | 0.238 | 0.5% | 24 |
| **合计** | **49.995** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**39**
- **全局 batch**(DP=1 × per-DP):**39**

### 在 max_bs=39 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.639 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.14 |
| **tokens/s/gpu(单卡吞吐)** | **785.7** |
| tokens/s(整集群 / 单 decode worker) | 6285.4 |
| seq/s(请求速率) | 31.585 |
| seq/s/gpu | 3.9480 |

### 在 max_bs=39 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 5.36 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.67** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=39 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=39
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
| 单 decode step 延时(= TPOT) | **49.639 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.641 ms |
| TPOT(decode 平均每 token) | 49.639 ms |
| tokens/s/gpu | 785.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 34.201 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.517 ms |
| MFU(Σ sol_math / 每步实测) | 68.90% |
| MBU(Σ sol_mem / 每步实测)  | 67.52% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 5.36 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.67** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.833 | 48.0% | 8 |
| MoE 计算 | 21.062 | 42.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.510 | 7.1% | 8 |
| GEMM | 1.195 | 2.4% | 32 |
| Elementwise / Norm | 0.041 | 0.1% | 24 |
| **合计** | **49.641** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**3**
- **全局 batch**(DP=1 × per-DP):**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 41.894 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.87 |
| **tokens/s/gpu(单卡吞吐)** | **71.6** |
| tokens/s(整集群 / 单 decode worker) | 572.9 |
| seq/s(请求速率) | 2.879 |
| seq/s/gpu | 0.3600 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 0.41 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **53.85** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=3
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
| 单 decode step 延时(= TPOT) | **41.894 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 41.894 ms |
| TPOT(decode 平均每 token) | 41.894 ms |
| tokens/s/gpu | 71.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.869 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.683 ms |
| MFU(Σ sol_math / 每步实测) | 9.24% |
| MBU(Σ sol_mem / 每步实测)  | 92.33% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 0.41 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **53.85** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 22.720 | 54.2% | 8 |
| Attention | 14.355 | 34.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.212 | 7.7% | 8 |
| GEMM | 1.599 | 3.8% | 32 |
| Elementwise / Norm | 0.008 | 0.0% | 24 |
| **合计** | **41.894** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**146**
- **全局 batch**(DP=1 × per-DP):**146**

### 在 max_bs=146 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.900 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.04 |
| **tokens/s/gpu(单卡吞吐)** | **2925.8** |
| tokens/s(整集群 / 单 decode worker) | 23406.7 |
| seq/s(请求速率) | 117.622 |
| seq/s/gpu | 14.7030 |

### 在 max_bs=146 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 20.07 |
| 激活 activations | 0.13 |
| NCCL / 其他       | 4.20 |
| **合计**          | **110.41** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=146 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=146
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
| 单 decode step 延时(= TPOT) | **49.900 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.902 ms |
| TPOT(decode 平均每 token) | 49.900 ms |
| tokens/s/gpu | 2925.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 23.639 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 43.456 ms |
| MFU(Σ sol_math / 每步实测) | 47.37% |
| MBU(Σ sol_mem / 每步实测)  | 87.08% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 20.07 |
| 激活 activations  | 0.13 |
| NCCL / 其他        | 4.20 |
| **合计**           | **110.41** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 24.096 | 48.3% | 8 |
| MoE 计算 | 18.214 | 36.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.446 | 12.9% | 8 |
| GEMM | 1.017 | 2.0% | 32 |
| Elementwise / Norm | 0.130 | 0.3% | 24 |
| **合计** | **49.902** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**400**
- **全局 batch**(DP=1 × per-DP):**400**

### 在 max_bs=400 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.914 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.04 |
| **tokens/s/gpu(单卡吞吐)** | **8013.9** |
| tokens/s(整集群 / 单 decode worker) | 64110.8 |
| seq/s(请求速率) | 322.165 |
| seq/s/gpu | 40.2710 |

### 在 max_bs=400 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 54.97 |
| 激活 activations | 0.37 |
| NCCL / 其他       | 4.20 |
| **合计**          | **108.68** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=400 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=400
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
| 单 decode step 延时(= TPOT) | **49.914 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.917 ms |
| TPOT(decode 平均每 token) | 49.914 ms |
| tokens/s/gpu | 8013.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 26.319 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 41.972 ms |
| MFU(Σ sol_math / 每步实测) | 52.73% |
| MBU(Σ sol_mem / 每步实测)  | 84.08% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 54.97 |
| 激活 activations  | 0.37 |
| NCCL / 其他        | 4.20 |
| **合计**           | **108.68** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 35.048 | 70.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.927 | 15.9% | 8 |
| MoE 计算 | 6.326 | 12.7% | 8 |
| GEMM | 0.403 | 0.8% | 32 |
| Elementwise / Norm | 0.213 | 0.4% | 24 |
| **合计** | **49.917** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**453**
- **全局 batch**(DP=1 × per-DP):**453**

### 在 max_bs=453 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.929 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.03 |
| **tokens/s/gpu(单卡吞吐)** | **9072.9** |
| tokens/s(整集群 / 单 decode worker) | 580665.6 |
| seq/s(请求速率) | 2917.918 |
| seq/s/gpu | 45.5920 |

### 在 max_bs=453 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 62.26 |
| 激活 activations | 0.42 |
| NCCL / 其他       | 4.20 |
| **合计**          | **76.61** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=453 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=453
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
| 单 decode step 延时(= TPOT) | **49.929 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.932 ms |
| TPOT(decode 平均每 token) | 49.929 ms |
| tokens/s/gpu | 9072.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 26.614 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 41.054 ms |
| MFU(Σ sol_math / 每步实测) | 53.30% |
| MBU(Σ sol_mem / 每步实测)  | 82.22% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 62.26 |
| 激活 activations  | 0.42 |
| NCCL / 其他        | 4.20 |
| **合计**           | **76.61** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 39.344 | 78.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.654 | 17.3% | 8 |
| MoE 计算 | 1.298 | 2.6% | 8 |
| GEMM | 0.395 | 0.8% | 32 |
| Elementwise / Norm | 0.241 | 0.5% | 24 |
| **合计** | **49.932** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b300_sxm | gb200 | h20_96gb | b200_sxm | gb300 | h200_sxm | mi308x | h100_sxm | rtx4090 | ascend_950pr | l20 | h800_sxm | rtx4090_48gb | mi355x | ppu_m530 | ppu_m890l | rtx_pro_6000 | rtx5090 | ppu_m890p | rtx_pro_5000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 288 GiB | 185 GiB | 96 GiB | 180 GiB | 278 GiB | 141 GiB | 192 GiB | 80 GiB | 24 GiB | 128 GiB | 48 GiB | 80 GiB | 48 GiB | 288 GiB | 64 GiB | 96 GiB | 96 GiB | 32 GiB | 144 GiB | 72 GiB | b300_sxm=2.04×, gb200=1.31×, h20_96gb=0.68×, b200_sxm=1.28×, gb300=1.97×, h200_sxm=1.00×, mi308x=1.36×, h100_sxm=0.57×, rtx4090=0.17×, ascend_950pr=0.91×, l20=0.34×, h800_sxm=0.57×, rtx4090_48gb=0.34×, mi355x=2.04×, ppu_m530=0.45×, ppu_m890l=0.68×, rtx_pro_6000=0.68×, rtx5090=0.23×, ppu_m890p=1.02×, rtx_pro_5000=0.51× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 4.8 TB/s | 5.3 TB/s | 3.4 TB/s | 1.0 TB/s | 1.6 TB/s | 0.9 TB/s | 3.4 TB/s | 1.0 TB/s | 8.0 TB/s | 2.4 TB/s | 3.4 TB/s | 1.6 TB/s | 1.8 TB/s | 3.4 TB/s | 1.3 TB/s | b300_sxm=1.95×, gb200=1.95×, h20_96gb=1.00×, b200_sxm=1.95×, gb300=1.95×, h200_sxm=1.17×, mi308x=1.29×, h100_sxm=0.82×, rtx4090=0.25×, ascend_950pr=0.39×, l20=0.21×, h800_sxm=0.82×, rtx4090_48gb=0.25×, mi355x=1.95×, ppu_m530=0.59×, ppu_m890l=0.83×, rtx_pro_6000=0.39×, rtx5090=0.44×, ppu_m890p=0.83×, rtx_pro_5000=0.33× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 203 TFLOPS | 989 TFLOPS | 330 TFLOPS | 425 TFLOPS | 239 TFLOPS | 989 TFLOPS | 330 TFLOPS | 2517 TFLOPS | 246 TFLOPS | 383 TFLOPS | 468 TFLOPS | 419 TFLOPS | 415 TFLOPS | 274 TFLOPS | b300_sxm=15.20×, gb200=16.89×, h20_96gb=1.00×, b200_sxm=15.20×, gb300=16.89×, h200_sxm=6.68×, mi308x=1.37×, h100_sxm=6.68×, rtx4090=2.23×, ascend_950pr=2.87×, l20=1.61×, h800_sxm=6.68×, rtx4090_48gb=2.23×, mi355x=17.00×, ppu_m530=1.66×, ppu_m890l=2.59×, rtx_pro_6000=3.16×, rtx5090=2.83×, ppu_m890p=2.80×, rtx_pro_5000=1.85× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 406 TFLOPS | 1978 TFLOPS | 661 TFLOPS | 800 TFLOPS | 478 TFLOPS | 1979 TFLOPS | 661 TFLOPS | 5033 TFLOPS | 491 TFLOPS | 766 TFLOPS | 1000 TFLOPS | 838 TFLOPS | 830 TFLOPS | 549 TFLOPS | b300_sxm=15.20×, gb200=16.89×, h20_96gb=1.00×, b200_sxm=15.20×, gb300=16.89×, h200_sxm=6.68×, mi308x=1.37×, h100_sxm=6.68×, rtx4090=2.23×, ascend_950pr=2.70×, l20=1.61×, h800_sxm=6.69×, rtx4090_48gb=2.23×, mi355x=17.00×, ppu_m530=1.66×, ppu_m890l=2.59×, rtx_pro_6000=3.38×, rtx5090=2.83×, ppu_m890p=2.80×, rtx_pro_5000=1.85× |
| FP4 TFLOPS | — | 13125 TFLOPS | 10000 TFLOPS | — | 9000 TFLOPS | 15000 TFLOPS | — | — | — | — | 1600 TFLOPS | — | — | — | 10066 TFLOPS | 982 TFLOPS | 1532 TFLOPS | 2000 TFLOPS | 1678 TFLOPS | 1660 TFLOPS | 1098 TFLOPS | b300_sxm=—, gb200=—, h20_96gb=—, b200_sxm=—, gb300=—, h200_sxm=—, mi308x=—, h100_sxm=—, rtx4090=—, ascend_950pr=—, l20=—, h800_sxm=—, rtx4090_48gb=—, mi355x=—, ppu_m530=—, ppu_m890l=—, rtx_pro_6000=—, rtx5090=—, ppu_m890p=—, rtx_pro_5000=— |
| TDP | 400 W | 1400 W | 1200 W | 500 W | 1000 W | 1400 W | 700 W | 650 W | 700 W | 450 W | 600 W | 275 W | 700 W | 450 W | 750 W | 450 W | 850 W | 600 W | 575 W | 1000 W | 250 W | b300_sxm=3.50×, gb200=3.00×, h20_96gb=1.25×, b200_sxm=2.50×, gb300=3.50×, h200_sxm=1.75×, mi308x=1.62×, h100_sxm=1.75×, rtx4090=1.12×, ascend_950pr=1.50×, l20=0.69×, h800_sxm=1.75×, rtx4090_48gb=1.12×, mi355x=1.88×, ppu_m530=1.12×, ppu_m890l=2.12×, rtx_pro_6000=1.50×, rtx5090=1.44×, ppu_m890p=2.50×, rtx_pro_5000=0.62× |
| SM 架构版本 | 90 | 103 | 100 | 90 | 100 | 103 | 90 | 0 | 90 | 89 | 0 | 89 | 90 | 89 | 0 | 0 | 0 | 100 | 100 | 0 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 64 | 64 | 8 | 8 | 64 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 448 GB/s | 450 GB/s | 28 GB/s | 150 GB/s | 25 GB/s | 200 GB/s | 28 GB/s | 538 GB/s | 400 GB/s | 800 GB/s | 48 GB/s | 48 GB/s | 800 GB/s | 48 GB/s | b300_sxm=2.00×, gb200=2.00×, h20_96gb=1.00×, b200_sxm=2.00×, gb300=2.00×, h200_sxm=1.00×, mi308x=1.00×, h100_sxm=1.00×, rtx4090=0.06×, ascend_950pr=0.33×, l20=0.06×, h800_sxm=0.44×, rtx4090_48gb=0.06×, mi355x=1.19×, ppu_m530=0.89×, ppu_m890l=1.78×, rtx_pro_6000=0.11×, rtx5090=0.11×, ppu_m890p=1.78×, rtx_pro_5000=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | b300_sxm=2.00×, gb200=18.00×, h20_96gb=1.00×, b200_sxm=2.00×, gb300=18.00×, h200_sxm=1.00×, mi308x=1.00×, h100_sxm=1.00×, rtx4090=1.00×, ascend_950pr=1.00×, l20=1.00×, h800_sxm=1.00×, rtx4090_48gb=1.00×, mi355x=1.00×, ppu_m530=8.00×, ppu_m890l=16.00×, rtx_pro_6000=1.00×, rtx5090=1.00×, ppu_m890p=16.00×, rtx_pro_5000=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | pcie | fullmesh | pcie | nvswitch | pcie | fullmesh | icn_switch | icn_switch | pcie | pcie | icn_switch | pcie | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | b300_sxm=2.00×, gb200=1.00×, h20_96gb=1.00×, b200_sxm=2.00×, gb300=1.00×, h200_sxm=1.00×, mi308x=1.00×, h100_sxm=1.00×, rtx4090=0.50×, ascend_950pr=1.00×, l20=0.50×, h800_sxm=1.00×, rtx4090_48gb=0.50×, mi355x=1.00×, ppu_m530=2.00×, ppu_m890l=2.00×, rtx_pro_6000=1.00×, rtx5090=1.00×, ppu_m890p=2.00×, rtx_pro_5000=1.00× |

## 端到端对比

| 指标 | h20 | b300_sxm | gb200 | h20_96gb | b200_sxm | gb300 | h200_sxm | mi308x | h100_sxm | rtx4090 | ascend_950pr | l20 | h800_sxm | rtx4090_48gb | mi355x | ppu_m530 | ppu_m890l | rtx_pro_6000 | rtx5090 | ppu_m890p | rtx_pro_5000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **6** | **65** | **74** | **5** | **65** | **74** | **24** | **10** | **1** | **1** | **3** | **1** | **1** | **1** | **64** | **18** | **28** | **3** | **1** | **28** | **2** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 48 | 520 | 4736 | 40 | 520 | 4736 | 192 | 80 | 8 | 8 | 12 | 8 | 8 | 8 | 512 | 1152 | 1792 | 24 | 8 | 1792 | 16 | — |
| 单 decode step 延时(= TPOT) | 47.655 ms | 49.651 ms | 49.655 ms | 43.798 ms | 49.651 ms | 49.655 ms | 49.325 ms | 47.771 ms | 17.872 ms | 54.076 ms | 48.728 ms | 62.662 ms | 17.906 ms | 54.076 ms | 49.970 ms | 49.780 ms | 49.411 ms | 49.287 ms | 25.038 ms | 49.411 ms | 45.289 ms | b300_sxm=1.04×, gb200=1.04×, h20_96gb=0.92×, b200_sxm=1.04×, gb300=1.04×, h200_sxm=1.04×, mi308x=1.00×, h100_sxm=0.38×, rtx4090=1.13×, ascend_950pr=1.02×, l20=1.31×, h800_sxm=0.38×, rtx4090_48gb=1.13×, mi355x=1.05×, ppu_m530=1.04×, ppu_m890l=1.04×, rtx_pro_6000=1.03×, rtx5090=0.53×, ppu_m890p=1.04×, rtx_pro_5000=0.95×  (越低越好) |
| tokens/s/gpu | 125.906 | 1309.138 | 1490.290 | 114.161 | 1309.138 | 1490.290 | 486.569 | 209.331 | 55.954 | 18.492 | 61.566 | 15.959 | 55.847 | 18.492 | 1280.769 | 361.591 | 566.677 | 60.868 | 39.939 | 566.677 | 44.161 | b300_sxm=10.40×, gb200=11.84×, h20_96gb=0.91×, b200_sxm=10.40×, gb300=11.84×, h200_sxm=3.86×, mi308x=1.66×, h100_sxm=0.44×, rtx4090=0.15×, ascend_950pr=0.49×, l20=0.13×, h800_sxm=0.44×, rtx4090_48gb=0.15×, mi355x=10.17×, ppu_m530=2.87×, ppu_m890l=4.50×, rtx_pro_6000=0.48×, rtx5090=0.32×, ppu_m890p=4.50×, rtx_pro_5000=0.35×  (越高越好) |
| Σ sol_math(SDK 口径) | 26.613 ms | 19.945 ms | 20.599 ms | 22.584 ms | 20.064 ms | 20.471 ms | 17.469 ms | 31.947 ms | 3.066 ms | 4.676 ms | 6.834 ms | 5.412 ms | 3.101 ms | 4.676 ms | 18.954 ms | 45.377 ms | 45.214 ms | 6.919 ms | 4.080 ms | 41.949 ms | 7.182 ms | b300_sxm=0.75×, gb200=0.77×, h20_96gb=0.85×, b200_sxm=0.75×, gb300=0.77×, h200_sxm=0.66×, mi308x=1.20×, h100_sxm=0.12×, rtx4090=0.18×, ascend_950pr=0.26×, l20=0.20×, h800_sxm=0.12×, rtx4090_48gb=0.18×, mi355x=0.71×, ppu_m530=1.71×, ppu_m890l=1.70×, rtx_pro_6000=0.26×, rtx5090=0.15×, ppu_m890p=1.58×, rtx_pro_5000=0.27×  (越低越好) |
| Σ sol_mem(SDK 口径) | 33.922 ms | 46.320 ms | 46.200 ms | 32.800 ms | 46.320 ms | 46.200 ms | 46.227 ms | 29.714 ms | 15.405 ms | 51.197 ms | 45.989 ms | 59.730 ms | 15.405 ms | 51.197 ms | 45.745 ms | 46.785 ms | 46.539 ms | 46.075 ms | 22.342 ms | 46.539 ms | 42.335 ms | b300_sxm=1.37×, gb200=1.36×, h20_96gb=0.97×, b200_sxm=1.37×, gb300=1.36×, h200_sxm=1.36×, mi308x=0.88×, h100_sxm=0.45×, rtx4090=1.51×, ascend_950pr=1.36×, l20=1.76×, h800_sxm=0.45×, rtx4090_48gb=1.51×, mi355x=1.35×, ppu_m530=1.38×, ppu_m890l=1.37×, rtx_pro_6000=1.36×, rtx5090=0.66×, ppu_m890p=1.37×, rtx_pro_5000=1.25×  (越低越好) |
| MFU | 55.84 % | 40.17 % | 41.48 % | 51.56 % | 40.41 % | 41.23 % | 35.42 % | 66.87 % | 17.16 % | 8.65 % | 14.02 % | 8.64 % | 17.32 % | 8.65 % | 37.93 % | 91.15 % | 91.51 % | 14.04 % | 16.29 % | 84.90 % | 15.86 % | b300_sxm=0.72×, gb200=0.74×, h20_96gb=0.92×, b200_sxm=0.72×, gb300=0.74×, h200_sxm=0.63×, mi308x=1.20×, h100_sxm=0.31×, rtx4090=0.15×, ascend_950pr=0.25×, l20=0.15×, h800_sxm=0.31×, rtx4090_48gb=0.15×, mi355x=0.68×, ppu_m530=1.63×, ppu_m890l=1.64×, rtx_pro_6000=0.25×, rtx5090=0.29×, ppu_m890p=1.52×, rtx_pro_5000=0.28×  (越高越好) |
| MBU | 71.18 % | 93.29 % | 93.04 % | 74.89 % | 93.29 % | 93.04 % | 93.72 % | 62.20 % | 86.19 % | 94.67 % | 94.38 % | 95.32 % | 86.03 % | 94.67 % | 91.54 % | 93.98 % | 94.19 % | 93.48 % | 89.23 % | 94.19 % | 93.48 % | b300_sxm=1.31×, gb200=1.31×, h20_96gb=1.05×, b200_sxm=1.31×, gb300=1.31×, h200_sxm=1.32×, mi308x=0.87×, h100_sxm=1.21×, rtx4090=1.33×, ascend_950pr=1.33×, l20=1.34×, h800_sxm=1.21×, rtx4090_48gb=1.33×, mi355x=1.29×, ppu_m530=1.32×, ppu_m890l=1.32×, rtx_pro_6000=1.31×, rtx5090=1.25×, ppu_m890p=1.32×, rtx_pro_5000=1.31×  (越高越好) |
| 显存合计 / 容量 | 96.6 / 141 GiB (✅) | 121.9 / 288 GiB (✅) | 92.0 / 185 GiB (✅) | 95.6 / 96 GiB (✅) | 121.9 / 180 GiB (✅) | 92.0 / 278 GiB (✅) | 115.6 / 141 GiB (✅) | 100.8 / 192 GiB (✅) | 91.4 / 80 GiB (❌ OOM) | 91.4 / 24 GiB (❌ OOM) | 101.6 / 128 GiB (✅) | 91.4 / 48 GiB (❌ OOM) | 91.4 / 80 GiB (❌ OOM) | 91.4 / 48 GiB (❌ OOM) | 120.9 / 288 GiB (✅) | 33.0 / 64 GiB (✅) | 43.5 / 96 GiB (✅) | 56.6 / 96 GiB (✅) | 54.5 / 32 GiB (❌ OOM) | 43.5 / 144 GiB (✅) | 55.5 / 72 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | b300_sxm | gb200 | h20_96gb | b200_sxm | gb300 | h200_sxm | mi308x | h100_sxm | rtx4090 | ascend_950pr | l20 | h800_sxm | rtx4090_48gb | mi355x | ppu_m530 | ppu_m890l | rtx_pro_6000 | rtx5090 | ppu_m890p | rtx_pro_5000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=6  TPOT=47.66ms  tok/s/gpu=125.9 | — | — | — | — | max_bs=65  TPOT=49.65ms  tok/s/gpu=1309.1 | max_bs=74  TPOT=49.66ms  tok/s/gpu=1490.3 | max_bs=5  TPOT=43.80ms  tok/s/gpu=114.2 | max_bs=65  TPOT=49.65ms  tok/s/gpu=1309.1 | max_bs=74  TPOT=49.66ms  tok/s/gpu=1490.3 | max_bs=24  TPOT=49.33ms  tok/s/gpu=486.6 | max_bs=10  TPOT=47.77ms  tok/s/gpu=209.3 | — | — | max_bs=3  TPOT=48.73ms  tok/s/gpu=61.6 | — | — | — | max_bs=64  TPOT=49.97ms  tok/s/gpu=1280.8 | max_bs=18  TPOT=49.78ms  tok/s/gpu=361.6 | max_bs=28  TPOT=49.41ms  tok/s/gpu=566.7 | max_bs=3  TPOT=49.29ms  tok/s/gpu=60.9 | — | max_bs=28  TPOT=49.41ms  tok/s/gpu=566.7 | max_bs=2  TPOT=45.29ms  tok/s/gpu=44.2 |

## 大类耗时对比

| 算子大类 | h20 | b300_sxm | gb200 | h20_96gb | b200_sxm | gb300 | h200_sxm | mi308x | h100_sxm | rtx4090 | ascend_950pr | l20 | h800_sxm | rtx4090_48gb | mi355x | ppu_m530 | ppu_m890l | rtx_pro_6000 | rtx5090 | ppu_m890p | rtx_pro_5000 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 22.953 ms | 39.865 ms | 45.022 ms | 19.127 ms | 39.865 ms | 45.022 ms | 27.290 ms | 27.890 ms | 7.631 ms | 25.362 ms | 21.707 ms | 29.589 ms | 7.631 ms | 25.362 ms | 39.292 ms | 43.120 ms | 43.919 ms | 21.748 ms | 14.203 ms | 43.919 ms | 22.431 ms | +16.913 ms | 1.74× |
| MoE 计算 | 20.982 ms | 6.090 ms | 0.808 ms | 20.980 ms | 6.090 ms | 0.808 ms | 17.960 ms | 16.239 ms | 6.418 ms | 21.331 ms | 22.677 ms | 24.886 ms | 6.418 ms | 21.331 ms | 6.089 ms | 2.561 ms | 1.824 ms | 22.720 ms | 6.719 ms | 1.824 ms | 17.998 ms | -14.892 ms | 0.29× |
| GEMM | 1.109 ms | 0.330 ms | 0.331 ms | 1.109 ms | 0.330 ms | 0.331 ms | 0.956 ms | 0.860 ms | 1.354 ms | 4.500 ms | 1.596 ms | 5.250 ms | 1.354 ms | 4.500 ms | 0.329 ms | 1.073 ms | 0.761 ms | 1.599 ms | 1.417 ms | 0.761 ms | 1.899 ms | -0.780 ms | 0.30× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.605 ms | 3.332 ms | 3.455 ms | 2.577 ms | 3.332 ms | 3.455 ms | 3.098 ms | 2.775 ms | 2.467 ms | 2.881 ms | 2.740 ms | 2.934 ms | 2.502 ms | 2.881 ms | 4.225 ms | 2.996 ms | 2.872 ms | 3.212 ms | 2.697 ms | 2.872 ms | 2.954 ms | +0.727 ms | 1.28× |
| Elementwise / Norm | 0.006 ms | 0.035 ms | 0.039 ms | 0.005 ms | 0.035 ms | 0.039 ms | 0.021 ms | 0.008 ms | 0.001 ms | 0.004 ms | 0.008 ms | 0.005 ms | 0.001 ms | 0.004 ms | 0.034 ms | 0.032 ms | 0.035 ms | 0.008 ms | 0.002 ms | 0.035 ms | 0.006 ms | +0.028 ms | 5.55× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **125.9**,`b300_sxm` = **1309.1**,后者高 **10.40×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- **TPOT SLO 限制**:在 bs=6 时 TPOT 已 = **47.66 ms**,逼近 SLO,再加 batch 会超标。  此时显存只占 96.6 / 141 GiB,HBM 还有富余 → **瓶颈不在显存,而在延时**。

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| Attention | 22.953  (48.2%) | 39.865  (80.3%) |
| MoE 计算 | 20.982  (44.0%) | 6.090  (12.3%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.605  (5.5%) | 3.332  (6.7%) |
| GEMM | 1.109  (2.3%) | 0.330  (0.7%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **22.95 ms**,占 48%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 1.51 ms(省 21.44 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **20.98 ms**,占 44%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`b300_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20` 拥有 `b300_sxm` 的 mem_bw,这段延时会降到 ≈ 10.75 ms(省 10.23 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **2.60 ms**,占 5%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 0.17 ms(省 2.43 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**6**
- **全局 batch**(DP=1 × per-DP):**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.655 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.98 |
| **tokens/s/gpu(单卡吞吐)** | **125.9** |
| tokens/s(整集群 / 单 decode worker) | 1007.2 |
| seq/s(请求速率) | 5.062 |
| seq/s/gpu | 0.6330 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 6.32 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **96.63** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=6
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
| 单 decode step 延时(= TPOT) | **47.655 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.655 ms |
| TPOT(decode 平均每 token) | 47.655 ms |
| tokens/s/gpu | 125.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 26.613 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.922 ms |
| MFU(Σ sol_math / 每步实测) | 55.84% |
| MBU(Σ sol_mem / 每步实测)  | 71.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 6.32 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **96.63** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 22.953 | 48.2% | 8 |
| MoE 计算 | 20.982 | 44.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.605 | 5.5% | 8 |
| GEMM | 1.109 | 2.3% | 32 |
| Elementwise / Norm | 0.006 | 0.0% | 24 |
| **合计** | **47.655** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**65**
- **全局 batch**(DP=1 × per-DP):**65**

### 在 max_bs=65 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.651 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.14 |
| **tokens/s/gpu(单卡吞吐)** | **1309.1** |
| tokens/s(整集群 / 单 decode worker) | 10473.1 |
| seq/s(请求速率) | 52.629 |
| seq/s/gpu | 6.5790 |

### 在 max_bs=65 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 68.49 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **121.93** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=65 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=65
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
| 单 decode step 延时(= TPOT) | **49.651 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.651 ms |
| TPOT(decode 平均每 token) | 49.651 ms |
| tokens/s/gpu | 1309.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 19.945 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 46.320 ms |
| MFU(Σ sol_math / 每步实测) | 40.17% |
| MBU(Σ sol_mem / 每步实测)  | 93.29% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 68.49 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **121.93** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 39.865 | 80.3% | 8 |
| MoE 计算 | 6.090 | 12.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.332 | 6.7% | 8 |
| GEMM | 0.330 | 0.7% | 32 |
| Elementwise / Norm | 0.035 | 0.1% | 24 |
| **合计** | **49.651** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**74**
- **全局 batch**(DP=1 × per-DP):**74**

### 在 max_bs=74 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.655 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.14 |
| **tokens/s/gpu(单卡吞吐)** | **1490.3** |
| tokens/s(整集群 / 单 decode worker) | 95378.6 |
| seq/s(请求速率) | 479.289 |
| seq/s/gpu | 7.4890 |

### 在 max_bs=74 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 77.97 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **92.00** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=74 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=74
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
| 单 decode step 延时(= TPOT) | **49.655 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.655 ms |
| TPOT(decode 平均每 token) | 49.655 ms |
| tokens/s/gpu | 1490.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 20.599 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 46.200 ms |
| MFU(Σ sol_math / 每步实测) | 41.48% |
| MBU(Σ sol_mem / 每步实测)  | 93.04% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 77.97 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **92.00** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 45.022 | 90.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.455 | 7.0% | 8 |
| MoE 计算 | 0.808 | 1.6% | 8 |
| GEMM | 0.331 | 0.7% | 32 |
| Elementwise / Norm | 0.039 | 0.1% | 24 |
| **合计** | **49.655** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**5**
- **全局 batch**(DP=1 × per-DP):**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 43.798 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.83 |
| **tokens/s/gpu(单卡吞吐)** | **114.2** |
| tokens/s(整集群 / 单 decode worker) | 913.3 |
| seq/s(请求速率) | 4.589 |
| seq/s/gpu | 0.5740 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 5.27 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.58** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=5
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
| 单 decode step 延时(= TPOT) | **43.798 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 43.798 ms |
| TPOT(decode 平均每 token) | 43.798 ms |
| tokens/s/gpu | 114.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 22.584 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 32.800 ms |
| MFU(Σ sol_math / 每步实测) | 51.56% |
| MBU(Σ sol_mem / 每步实测)  | 74.89% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 5.27 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.58** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 20.980 | 47.9% | 8 |
| Attention | 19.127 | 43.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.577 | 5.9% | 8 |
| GEMM | 1.109 | 2.5% | 32 |
| Elementwise / Norm | 0.005 | 0.0% | 24 |
| **合计** | **43.798** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**65**
- **全局 batch**(DP=1 × per-DP):**65**

### 在 max_bs=65 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.651 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.14 |
| **tokens/s/gpu(单卡吞吐)** | **1309.1** |
| tokens/s(整集群 / 单 decode worker) | 10473.1 |
| seq/s(请求速率) | 52.629 |
| seq/s/gpu | 6.5790 |

### 在 max_bs=65 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 68.49 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **121.93** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=65 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=65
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
| 单 decode step 延时(= TPOT) | **49.651 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.651 ms |
| TPOT(decode 平均每 token) | 49.651 ms |
| tokens/s/gpu | 1309.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 20.064 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 46.320 ms |
| MFU(Σ sol_math / 每步实测) | 40.41% |
| MBU(Σ sol_mem / 每步实测)  | 93.29% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 68.49 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **121.93** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 39.865 | 80.3% | 8 |
| MoE 计算 | 6.090 | 12.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.332 | 6.7% | 8 |
| GEMM | 0.330 | 0.7% | 32 |
| Elementwise / Norm | 0.035 | 0.1% | 24 |
| **合计** | **49.651** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**74**
- **全局 batch**(DP=1 × per-DP):**74**

### 在 max_bs=74 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.655 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.14 |
| **tokens/s/gpu(单卡吞吐)** | **1490.3** |
| tokens/s(整集群 / 单 decode worker) | 95378.6 |
| seq/s(请求速率) | 479.289 |
| seq/s/gpu | 7.4890 |

### 在 max_bs=74 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 77.97 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **92.00** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=74 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=74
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
| 单 decode step 延时(= TPOT) | **49.655 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.655 ms |
| TPOT(decode 平均每 token) | 49.655 ms |
| tokens/s/gpu | 1490.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 20.471 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 46.200 ms |
| MFU(Σ sol_math / 每步实测) | 41.23% |
| MBU(Σ sol_mem / 每步实测)  | 93.04% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 77.97 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **92.00** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 45.022 | 90.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.455 | 7.0% | 8 |
| MoE 计算 | 0.808 | 1.6% | 8 |
| GEMM | 0.331 | 0.7% | 32 |
| Elementwise / Norm | 0.039 | 0.1% | 24 |
| **合计** | **49.655** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**24**
- **全局 batch**(DP=1 × per-DP):**24**

### 在 max_bs=24 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.325 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.27 |
| **tokens/s/gpu(单卡吞吐)** | **486.6** |
| tokens/s(整集群 / 单 decode worker) | 3892.6 |
| seq/s(请求速率) | 19.561 |
| seq/s/gpu | 2.4450 |

### 在 max_bs=24 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 25.29 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **115.60** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=24 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=24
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
| 单 decode step 延时(= TPOT) | **49.325 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.325 ms |
| TPOT(decode 平均每 token) | 49.325 ms |
| tokens/s/gpu | 486.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 17.469 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 46.227 ms |
| MFU(Σ sol_math / 每步实测) | 35.42% |
| MBU(Σ sol_mem / 每步实测)  | 93.72% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 25.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **115.60** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.290 | 55.3% | 8 |
| MoE 计算 | 17.960 | 36.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.098 | 6.3% | 8 |
| GEMM | 0.956 | 1.9% | 32 |
| Elementwise / Norm | 0.021 | 0.0% | 24 |
| **合计** | **49.325** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**10**
- **全局 batch**(DP=1 × per-DP):**10**

### 在 max_bs=10 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.771 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.93 |
| **tokens/s/gpu(单卡吞吐)** | **209.3** |
| tokens/s(整集群 / 单 decode worker) | 1674.6 |
| seq/s(请求速率) | 8.415 |
| seq/s/gpu | 1.0520 |

### 在 max_bs=10 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 10.54 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **100.85** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=10 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=10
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
| 单 decode step 延时(= TPOT) | **47.771 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.772 ms |
| TPOT(decode 平均每 token) | 47.771 ms |
| tokens/s/gpu | 209.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 31.947 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.714 ms |
| MFU(Σ sol_math / 每步实测) | 66.87% |
| MBU(Σ sol_mem / 每步实测)  | 62.20% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 10.54 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **100.85** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.890 | 58.4% | 8 |
| MoE 计算 | 16.239 | 34.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.775 | 5.8% | 8 |
| GEMM | 0.860 | 1.8% | 32 |
| Elementwise / Norm | 0.008 | 0.0% | 24 |
| **合计** | **47.772** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **17.872 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 17.872 ms |
| TPOT(decode 平均每 token) | 17.872 ms |
| tokens/s/gpu | 56.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.066 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.405 ms |
| MFU(Σ sol_math / 每步实测) | 17.16% |
| MBU(Σ sol_mem / 每步实测)  | 86.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **91.37** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 7.631 | 42.7% | 7 |
| MoE 计算 | 6.418 | 35.9% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.467 | 13.8% | 7 |
| GEMM | 1.354 | 7.6% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 21 |
| **合计** | **17.872** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **54.076 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 54.078 ms |
| TPOT(decode 平均每 token) | 54.076 ms |
| tokens/s/gpu | 18.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.676 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 51.197 ms |
| MFU(Σ sol_math / 每步实测) | 8.65% |
| MBU(Σ sol_mem / 每步实测)  | 94.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **91.37** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 25.362 | 46.9% | 7 |
| MoE 计算 | 21.331 | 39.4% | 7 |
| GEMM | 4.500 | 8.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.881 | 5.3% | 7 |
| Elementwise / Norm | 0.004 | 0.0% | 21 |
| **合计** | **54.078** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**3**
- **全局 batch**(DP=1 × per-DP):**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.728 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.52 |
| **tokens/s/gpu(单卡吞吐)** | **61.6** |
| tokens/s(整集群 / 单 decode worker) | 246.3 |
| seq/s(请求速率) | 1.238 |
| seq/s/gpu | 0.3090 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 94.17 |
| KV cache         | 3.16 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **101.63** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=32000, OSL=200, BS=3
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
| 单 decode step 延时(= TPOT) | **48.728 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.729 ms |
| TPOT(decode 平均每 token) | 48.728 ms |
| tokens/s/gpu | 61.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.834 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 45.989 ms |
| MFU(Σ sol_math / 每步实测) | 14.02% |
| MBU(Σ sol_mem / 每步实测)  | 94.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 94.17 |
| KV cache          | 3.16 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **101.63** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 22.677 | 46.5% | 8 |
| Attention | 21.707 | 44.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.740 | 5.6% | 8 |
| GEMM | 1.596 | 3.3% | 32 |
| Elementwise / Norm | 0.008 | 0.0% | 24 |
| **合计** | **48.729** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `4` |
| `domain_size` | `4` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **62.662 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 62.664 ms |
| TPOT(decode 平均每 token) | 62.662 ms |
| tokens/s/gpu | 16.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.412 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 59.730 ms |
| MFU(Σ sol_math / 每步实测) | 8.64% |
| MBU(Σ sol_mem / 每步实测)  | 95.32% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **91.37** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.589 | 47.2% | 7 |
| MoE 计算 | 24.886 | 39.7% | 7 |
| GEMM | 5.250 | 8.4% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.934 | 4.7% | 7 |
| Elementwise / Norm | 0.005 | 0.0% | 21 |
| **合计** | **62.664** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **17.906 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 17.907 ms |
| TPOT(decode 平均每 token) | 17.906 ms |
| tokens/s/gpu | 55.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.101 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.405 ms |
| MFU(Σ sol_math / 每步实测) | 17.32% |
| MBU(Σ sol_mem / 每步实测)  | 86.03% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **91.37** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 7.631 | 42.6% | 7 |
| MoE 计算 | 6.418 | 35.8% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.502 | 14.0% | 7 |
| GEMM | 1.354 | 7.6% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 21 |
| **合计** | **17.907** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **54.076 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 54.078 ms |
| TPOT(decode 平均每 token) | 54.076 ms |
| tokens/s/gpu | 18.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.676 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 51.197 ms |
| MFU(Σ sol_math / 每步实测) | 8.65% |
| MBU(Σ sol_mem / 每步实测)  | 94.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **91.37** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 25.362 | 46.9% | 7 |
| MoE 计算 | 21.331 | 39.4% | 7 |
| GEMM | 4.500 | 8.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.881 | 5.3% | 7 |
| Elementwise / Norm | 0.004 | 0.0% | 21 |
| **合计** | **54.078** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**64**
- **全局 batch**(DP=1 × per-DP):**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.970 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.01 |
| **tokens/s/gpu(单卡吞吐)** | **1280.8** |
| tokens/s(整集群 / 单 decode worker) | 10246.1 |
| seq/s(请求速率) | 51.488 |
| seq/s/gpu | 6.4360 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 67.44 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **120.87** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=64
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
| 单 decode step 延时(= TPOT) | **49.970 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.970 ms |
| TPOT(decode 平均每 token) | 49.970 ms |
| tokens/s/gpu | 1280.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 18.954 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 45.745 ms |
| MFU(Σ sol_math / 每步实测) | 37.93% |
| MBU(Σ sol_mem / 每步实测)  | 91.54% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 67.44 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.87** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 39.292 | 78.6% | 8 |
| MoE 计算 | 6.089 | 12.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.225 | 8.5% | 8 |
| GEMM | 0.329 | 0.7% | 32 |
| Elementwise / Norm | 0.034 | 0.1% | 24 |
| **合计** | **49.970** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**18**
- **全局 batch**(DP=1 × per-DP):**18**

### 在 max_bs=18 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.780 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.09 |
| **tokens/s/gpu(单卡吞吐)** | **361.6** |
| tokens/s(整集群 / 单 decode worker) | 23141.8 |
| seq/s(请求速率) | 116.291 |
| seq/s/gpu | 1.8170 |

### 在 max_bs=18 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 18.97 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **33.00** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=18 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=18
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
| 单 decode step 延时(= TPOT) | **49.780 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.780 ms |
| TPOT(decode 平均每 token) | 49.780 ms |
| tokens/s/gpu | 361.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 45.377 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 46.785 ms |
| MFU(Σ sol_math / 每步实测) | 91.15% |
| MBU(Σ sol_mem / 每步实测)  | 93.98% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 18.97 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **33.00** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 43.120 | 86.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.996 | 6.0% | 8 |
| MoE 计算 | 2.561 | 5.1% | 8 |
| GEMM | 1.073 | 2.2% | 32 |
| Elementwise / Norm | 0.032 | 0.1% | 24 |
| **合计** | **49.780** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**28**
- **全局 batch**(DP=1 × per-DP):**28**

### 在 max_bs=28 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.411 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.24 |
| **tokens/s/gpu(单卡吞吐)** | **566.7** |
| tokens/s(整集群 / 单 decode worker) | 36267.3 |
| seq/s(请求速率) | 182.248 |
| seq/s/gpu | 2.8480 |

### 在 max_bs=28 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 29.50 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **43.53** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=28 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=28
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
| 单 decode step 延时(= TPOT) | **49.411 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.411 ms |
| TPOT(decode 平均每 token) | 49.411 ms |
| tokens/s/gpu | 566.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 45.214 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 46.539 ms |
| MFU(Σ sol_math / 每步实测) | 91.51% |
| MBU(Σ sol_mem / 每步实测)  | 94.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 29.50 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **43.53** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 43.919 | 88.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.872 | 5.8% | 8 |
| MoE 计算 | 1.824 | 3.7% | 8 |
| GEMM | 0.761 | 1.5% | 32 |
| Elementwise / Norm | 0.035 | 0.1% | 24 |
| **合计** | **49.411** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**3**
- **全局 batch**(DP=1 × per-DP):**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.287 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.29 |
| **tokens/s/gpu(单卡吞吐)** | **60.9** |
| tokens/s(整集群 / 单 decode worker) | 486.9 |
| seq/s(请求速率) | 2.447 |
| seq/s/gpu | 0.3060 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 3.16 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **56.60** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=3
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
| 单 decode step 延时(= TPOT) | **49.287 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.287 ms |
| TPOT(decode 平均每 token) | 49.287 ms |
| tokens/s/gpu | 60.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.919 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 46.075 ms |
| MFU(Σ sol_math / 每步实测) | 14.04% |
| MBU(Σ sol_mem / 每步实测)  | 93.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 3.16 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **56.60** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 22.720 | 46.1% | 8 |
| Attention | 21.748 | 44.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.212 | 6.5% | 8 |
| GEMM | 1.599 | 3.2% | 32 |
| Elementwise / Norm | 0.008 | 0.0% | 24 |
| **合计** | **49.287** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **25.038 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 25.039 ms |
| TPOT(decode 平均每 token) | 25.038 ms |
| tokens/s/gpu | 39.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.080 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.342 ms |
| MFU(Σ sol_math / 每步实测) | 16.29% |
| MBU(Σ sol_mem / 每步实测)  | 89.23% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **54.49** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 14.203 | 56.7% | 7 |
| MoE 计算 | 6.719 | 26.8% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.697 | 10.8% | 7 |
| GEMM | 1.417 | 5.7% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 21 |
| **合计** | **25.039** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**28**
- **全局 batch**(DP=1 × per-DP):**28**

### 在 max_bs=28 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.411 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.24 |
| **tokens/s/gpu(单卡吞吐)** | **566.7** |
| tokens/s(整集群 / 单 decode worker) | 36267.3 |
| seq/s(请求速率) | 182.248 |
| seq/s/gpu | 2.8480 |

### 在 max_bs=28 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 29.50 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **43.53** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=28 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=28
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
| 单 decode step 延时(= TPOT) | **49.411 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.411 ms |
| TPOT(decode 平均每 token) | 49.411 ms |
| tokens/s/gpu | 566.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 41.949 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 46.539 ms |
| MFU(Σ sol_math / 每步实测) | 84.90% |
| MBU(Σ sol_mem / 每步实测)  | 94.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 29.50 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **43.53** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 43.919 | 88.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.872 | 5.8% | 8 |
| MoE 计算 | 1.824 | 3.7% | 8 |
| GEMM | 0.761 | 1.5% | 32 |
| Elementwise / Norm | 0.035 | 0.1% | 24 |
| **合计** | **49.411** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**2**
- **全局 batch**(DP=1 × per-DP):**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 45.289 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.08 |
| **tokens/s/gpu(单卡吞吐)** | **44.2** |
| tokens/s(整集群 / 单 decode worker) | 353.3 |
| seq/s(请求速率) | 1.775 |
| seq/s/gpu | 0.2220 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 2.11 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **55.54** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=2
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
| 单 decode step 延时(= TPOT) | **45.289 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 45.289 ms |
| TPOT(decode 平均每 token) | 45.289 ms |
| tokens/s/gpu | 44.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.182 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 42.335 ms |
| MFU(Σ sol_math / 每步实测) | 15.86% |
| MBU(Σ sol_mem / 每步实测)  | 93.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.11 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **55.54** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 22.431 | 49.5% | 8 |
| MoE 计算 | 17.998 | 39.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.954 | 6.5% | 8 |
| GEMM | 1.899 | 4.2% | 32 |
| Elementwise / Norm | 0.006 | 0.0% | 24 |
| **合计** | **45.289** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h20_96gb | b200_sxm | gb300 | h100_sxm | b300_sxm | h200_sxm | gb200 | ascend_950pr | h800_sxm | rtx4090 | ppu_m890p | rtx_pro_5000 | rtx4090_48gb | rtx_pro_6000 | mi355x | rtx5090 | ppu_m890l | mi308x | l20 | ppu_m530 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 180 GiB | 278 GiB | 80 GiB | 288 GiB | 141 GiB | 185 GiB | 128 GiB | 80 GiB | 24 GiB | 144 GiB | 72 GiB | 48 GiB | 96 GiB | 288 GiB | 32 GiB | 96 GiB | 192 GiB | 48 GiB | 64 GiB | h20_96gb=0.68×, b200_sxm=1.28×, gb300=1.97×, h100_sxm=0.57×, b300_sxm=2.04×, h200_sxm=1.00×, gb200=1.31×, ascend_950pr=0.91×, h800_sxm=0.57×, rtx4090=0.17×, ppu_m890p=1.02×, rtx_pro_5000=0.51×, rtx4090_48gb=0.34×, rtx_pro_6000=0.68×, mi355x=2.04×, rtx5090=0.23×, ppu_m890l=0.68×, mi308x=1.36×, l20=0.34×, ppu_m530=0.45× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 4.8 TB/s | 8.0 TB/s | 1.6 TB/s | 3.4 TB/s | 1.0 TB/s | 3.4 TB/s | 1.3 TB/s | 1.0 TB/s | 1.6 TB/s | 8.0 TB/s | 1.8 TB/s | 3.4 TB/s | 5.3 TB/s | 0.9 TB/s | 2.4 TB/s | h20_96gb=1.00×, b200_sxm=1.95×, gb300=1.95×, h100_sxm=0.82×, b300_sxm=1.95×, h200_sxm=1.17×, gb200=1.95×, ascend_950pr=0.39×, h800_sxm=0.82×, rtx4090=0.25×, ppu_m890p=0.83×, rtx_pro_5000=0.33×, rtx4090_48gb=0.25×, rtx_pro_6000=0.39×, mi355x=1.95×, rtx5090=0.44×, ppu_m890l=0.83×, mi308x=1.29×, l20=0.21×, ppu_m530=0.59× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 425 TFLOPS | 989 TFLOPS | 330 TFLOPS | 415 TFLOPS | 274 TFLOPS | 330 TFLOPS | 468 TFLOPS | 2517 TFLOPS | 419 TFLOPS | 383 TFLOPS | 203 TFLOPS | 239 TFLOPS | 246 TFLOPS | h20_96gb=1.00×, b200_sxm=15.20×, gb300=16.89×, h100_sxm=6.68×, b300_sxm=15.20×, h200_sxm=6.68×, gb200=16.89×, ascend_950pr=2.87×, h800_sxm=6.68×, rtx4090=2.23×, ppu_m890p=2.80×, rtx_pro_5000=1.85×, rtx4090_48gb=2.23×, rtx_pro_6000=3.16×, mi355x=17.00×, rtx5090=2.83×, ppu_m890l=2.59×, mi308x=1.37×, l20=1.61×, ppu_m530=1.66× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 800 TFLOPS | 1979 TFLOPS | 661 TFLOPS | 830 TFLOPS | 549 TFLOPS | 661 TFLOPS | 1000 TFLOPS | 5033 TFLOPS | 838 TFLOPS | 766 TFLOPS | 406 TFLOPS | 478 TFLOPS | 491 TFLOPS | h20_96gb=1.00×, b200_sxm=15.20×, gb300=16.89×, h100_sxm=6.68×, b300_sxm=15.20×, h200_sxm=6.68×, gb200=16.89×, ascend_950pr=2.70×, h800_sxm=6.69×, rtx4090=2.23×, ppu_m890p=2.80×, rtx_pro_5000=1.85×, rtx4090_48gb=2.23×, rtx_pro_6000=3.38×, mi355x=17.00×, rtx5090=2.83×, ppu_m890l=2.59×, mi308x=1.37×, l20=1.61×, ppu_m530=1.66× |
| FP4 TFLOPS | — | — | 9000 TFLOPS | 15000 TFLOPS | — | 13125 TFLOPS | — | 10000 TFLOPS | 1600 TFLOPS | — | — | 1660 TFLOPS | 1098 TFLOPS | — | 2000 TFLOPS | 10066 TFLOPS | 1678 TFLOPS | 1532 TFLOPS | — | — | 982 TFLOPS | h20_96gb=—, b200_sxm=—, gb300=—, h100_sxm=—, b300_sxm=—, h200_sxm=—, gb200=—, ascend_950pr=—, h800_sxm=—, rtx4090=—, ppu_m890p=—, rtx_pro_5000=—, rtx4090_48gb=—, rtx_pro_6000=—, mi355x=—, rtx5090=—, ppu_m890l=—, mi308x=—, l20=—, ppu_m530=— |
| TDP | 400 W | 500 W | 1000 W | 1400 W | 700 W | 1400 W | 700 W | 1200 W | 600 W | 700 W | 450 W | 1000 W | 250 W | 450 W | 600 W | 750 W | 575 W | 850 W | 650 W | 275 W | 450 W | h20_96gb=1.25×, b200_sxm=2.50×, gb300=3.50×, h100_sxm=1.75×, b300_sxm=3.50×, h200_sxm=1.75×, gb200=3.00×, ascend_950pr=1.50×, h800_sxm=1.75×, rtx4090=1.12×, ppu_m890p=2.50×, rtx_pro_5000=0.62×, rtx4090_48gb=1.12×, rtx_pro_6000=1.50×, mi355x=1.88×, rtx5090=1.44×, ppu_m890l=2.12×, mi308x=1.62×, l20=0.69×, ppu_m530=1.12× |
| SM 架构版本 | 90 | 90 | 100 | 103 | 90 | 103 | 90 | 100 | 0 | 90 | 89 | 0 | 100 | 89 | 100 | 0 | 100 | 0 | 0 | 89 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 64 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 8 | 64 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 150 GB/s | 200 GB/s | 28 GB/s | 800 GB/s | 48 GB/s | 28 GB/s | 48 GB/s | 538 GB/s | 48 GB/s | 800 GB/s | 448 GB/s | 25 GB/s | 400 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, gb300=2.00×, h100_sxm=1.00×, b300_sxm=2.00×, h200_sxm=1.00×, gb200=2.00×, ascend_950pr=0.33×, h800_sxm=0.44×, rtx4090=0.06×, ppu_m890p=1.78×, rtx_pro_5000=0.11×, rtx4090_48gb=0.06×, rtx_pro_6000=0.11×, mi355x=1.19×, rtx5090=0.11×, ppu_m890l=1.78×, mi308x=1.00×, l20=0.06×, ppu_m530=0.89× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, gb300=18.00×, h100_sxm=1.00×, b300_sxm=2.00×, h200_sxm=1.00×, gb200=18.00×, ascend_950pr=1.00×, h800_sxm=1.00×, rtx4090=1.00×, ppu_m890p=16.00×, rtx_pro_5000=1.00×, rtx4090_48gb=1.00×, rtx_pro_6000=1.00×, mi355x=1.00×, rtx5090=1.00×, ppu_m890l=16.00×, mi308x=1.00×, l20=1.00×, ppu_m530=8.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | pcie | icn_switch | pcie | pcie | pcie | fullmesh | pcie | icn_switch | fullmesh | pcie | icn_switch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, gb300=1.00×, h100_sxm=1.00×, b300_sxm=2.00×, h200_sxm=1.00×, gb200=1.00×, ascend_950pr=1.00×, h800_sxm=1.00×, rtx4090=0.50×, ppu_m890p=2.00×, rtx_pro_5000=1.00×, rtx4090_48gb=0.50×, rtx_pro_6000=1.00×, mi355x=1.00×, rtx5090=1.00×, ppu_m890l=2.00×, mi308x=1.00×, l20=0.50×, ppu_m530=2.00× |

## 端到端对比

| 指标 | h20 | h20_96gb | b200_sxm | gb300 | h100_sxm | b300_sxm | h200_sxm | gb200 | ascend_950pr | h800_sxm | rtx4090 | ppu_m890p | rtx_pro_5000 | rtx4090_48gb | rtx_pro_6000 | mi355x | rtx5090 | ppu_m890l | mi308x | l20 | ppu_m530 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **3** | **2** | **33** | **38** | **1** | **33** | **12** | **38** | **2** | **1** | **1** | **14** | **1** | **1** | **2** | **33** | **1** | **14** | **5** | **1** | **9** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 24 | 16 | 264 | 2432 | 8 | 264 | 96 | 2432 | 8 | 8 | 8 | 896 | 8 | 8 | 16 | 264 | 8 | 896 | 40 | 8 | 576 | — |
| 单 decode step 延时(= TPOT) | 41.863 ms | 29.090 ms | 49.384 ms | 49.847 ms | 19.214 ms | 49.384 ms | 48.738 ms | 49.847 ms | 43.823 ms | 19.249 ms | 58.538 ms | 48.793 ms | 35.965 ms | 58.538 ms | 44.215 ms | 49.852 ms | 27.537 ms | 48.793 ms | 47.035 ms | 67.867 ms | 49.137 ms | h20_96gb=0.69×, b200_sxm=1.18×, gb300=1.19×, h100_sxm=0.46×, b300_sxm=1.18×, h200_sxm=1.16×, gb200=1.19×, ascend_950pr=1.05×, h800_sxm=0.46×, rtx4090=1.40×, ppu_m890p=1.17×, rtx_pro_5000=0.86×, rtx4090_48gb=1.40×, rtx_pro_6000=1.06×, mi355x=1.19×, rtx5090=0.66×, ppu_m890l=1.17×, mi308x=1.12×, l20=1.62×, ppu_m530=1.17×  (越低越好) |
| tokens/s/gpu | 71.663 | 68.751 | 668.230 | 762.340 | 52.044 | 668.230 | 246.212 | 762.340 | 45.638 | 51.952 | 17.083 | 286.924 | 27.805 | 17.083 | 45.234 | 661.960 | 36.315 | 286.924 | 106.305 | 14.735 | 183.163 | h20_96gb=0.96×, b200_sxm=9.32×, gb300=10.64×, h100_sxm=0.73×, b300_sxm=9.32×, h200_sxm=3.44×, gb200=10.64×, ascend_950pr=0.64×, h800_sxm=0.72×, rtx4090=0.24×, ppu_m890p=4.00×, rtx_pro_5000=0.39×, rtx4090_48gb=0.24×, rtx_pro_6000=0.63×, mi355x=9.24×, rtx5090=0.51×, ppu_m890l=4.00×, mi308x=1.48×, l20=0.21×, ppu_m530=2.56×  (越高越好) |
| Σ sol_math(SDK 口径) | 25.547 ms | 17.845 ms | 19.361 ms | 19.963 ms | 3.616 ms | 19.301 ms | 16.551 ms | 20.029 ms | 7.928 ms | 3.650 ms | 6.323 ms | 40.536 ms | 6.795 ms | 6.323 ms | 7.749 ms | 18.085 ms | 5.377 ms | 43.701 ms | 30.585 ms | 7.687 ms | 43.799 ms | h20_96gb=0.70×, b200_sxm=0.76×, gb300=0.78×, h100_sxm=0.14×, b300_sxm=0.76×, h200_sxm=0.65×, gb200=0.78×, ascend_950pr=0.31×, h800_sxm=0.14×, rtx4090=0.25×, ppu_m890p=1.59×, rtx_pro_5000=0.27×, rtx4090_48gb=0.25×, rtx_pro_6000=0.30×, mi355x=0.71×, rtx5090=0.21×, ppu_m890l=1.71×, mi308x=1.20×, l20=0.30×, ppu_m530=1.71×  (越低越好) |
| Σ sol_mem(SDK 口径) | 28.605 ms | 21.144 ms | 46.492 ms | 46.886 ms | 16.747 ms | 46.492 ms | 45.969 ms | 46.886 ms | 41.183 ms | 16.747 ms | 55.659 ms | 46.138 ms | 33.267 ms | 55.659 ms | 41.260 ms | 46.492 ms | 24.840 ms | 46.138 ms | 29.617 ms | 64.935 ms | 46.419 ms | h20_96gb=0.74×, b200_sxm=1.63×, gb300=1.64×, h100_sxm=0.59×, b300_sxm=1.63×, h200_sxm=1.61×, gb200=1.64×, ascend_950pr=1.44×, h800_sxm=0.59×, rtx4090=1.95×, ppu_m890p=1.61×, rtx_pro_5000=1.16×, rtx4090_48gb=1.95×, rtx_pro_6000=1.44×, mi355x=1.63×, rtx5090=0.87×, ppu_m890l=1.61×, mi308x=1.04×, l20=2.27×, ppu_m530=1.62×  (越低越好) |
| MFU | 61.03 % | 61.34 % | 39.21 % | 40.05 % | 18.82 % | 39.08 % | 33.96 % | 40.18 % | 18.09 % | 18.96 % | 10.80 % | 83.08 % | 18.89 % | 10.80 % | 17.53 % | 36.28 % | 19.53 % | 89.56 % | 65.03 % | 11.33 % | 89.14 % | h20_96gb=1.01×, b200_sxm=0.64×, gb300=0.66×, h100_sxm=0.31×, b300_sxm=0.64×, h200_sxm=0.56×, gb200=0.66×, ascend_950pr=0.30×, h800_sxm=0.31×, rtx4090=0.18×, ppu_m890p=1.36×, rtx_pro_5000=0.31×, rtx4090_48gb=0.18×, rtx_pro_6000=0.29×, mi355x=0.59×, rtx5090=0.32×, ppu_m890l=1.47×, mi308x=1.07×, l20=0.19×, ppu_m530=1.46×  (越高越好) |
| MBU | 68.33 % | 72.69 % | 94.14 % | 94.06 % | 87.16 % | 94.14 % | 94.32 % | 94.06 % | 93.98 % | 87.00 % | 95.08 % | 94.56 % | 92.50 % | 95.08 % | 93.32 % | 93.26 % | 90.21 % | 94.56 % | 62.97 % | 95.68 % | 94.47 % | h20_96gb=1.06×, b200_sxm=1.38×, gb300=1.38×, h100_sxm=1.28×, b300_sxm=1.38×, h200_sxm=1.38×, gb200=1.38×, ascend_950pr=1.38×, h800_sxm=1.27×, rtx4090=1.39×, ppu_m890p=1.38×, rtx_pro_5000=1.35×, rtx4090_48gb=1.39×, rtx_pro_6000=1.37×, mi355x=1.36×, rtx5090=1.32×, ppu_m890l=1.38×, mi308x=0.92×, l20=1.40×, ppu_m530=1.38×  (越高越好) |
| 显存合计 / 容量 | 96.6 / 141 GiB (✅) | 94.5 / 96 GiB (✅) | 122.8 / 180 GiB (✅) | 93.9 / 278 GiB (✅) | 92.4 / 80 GiB (❌ OOM) | 122.8 / 288 GiB (✅) | 115.5 / 141 GiB (✅) | 93.9 / 185 GiB (✅) | 102.7 / 128 GiB (✅) | 92.4 / 80 GiB (❌ OOM) | 92.4 / 24 GiB (❌ OOM) | 43.4 / 144 GiB (✅) | 55.5 / 72 GiB (✅) | 92.4 / 48 GiB (❌ OOM) | 57.6 / 96 GiB (✅) | 122.8 / 288 GiB (✅) | 55.5 / 32 GiB (❌ OOM) | 43.4 / 96 GiB (✅) | 100.8 / 192 GiB (✅) | 92.4 / 48 GiB (❌ OOM) | 32.9 / 64 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | b200_sxm | gb300 | h100_sxm | b300_sxm | h200_sxm | gb200 | ascend_950pr | h800_sxm | rtx4090 | ppu_m890p | rtx_pro_5000 | rtx4090_48gb | rtx_pro_6000 | mi355x | rtx5090 | ppu_m890l | mi308x | l20 | ppu_m530 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=3  TPOT=41.86ms  tok/s/gpu=71.7 | max_bs=2  TPOT=29.09ms  tok/s/gpu=68.8 | max_bs=33  TPOT=49.38ms  tok/s/gpu=668.2 | max_bs=38  TPOT=49.85ms  tok/s/gpu=762.3 | — | max_bs=33  TPOT=49.38ms  tok/s/gpu=668.2 | max_bs=12  TPOT=48.74ms  tok/s/gpu=246.2 | max_bs=38  TPOT=49.85ms  tok/s/gpu=762.3 | max_bs=2  TPOT=43.82ms  tok/s/gpu=45.6 | — | — | max_bs=14  TPOT=48.79ms  tok/s/gpu=286.9 | max_bs=1  TPOT=35.97ms  tok/s/gpu=27.8 | — | max_bs=2  TPOT=44.22ms  tok/s/gpu=45.2 | max_bs=33  TPOT=49.85ms  tok/s/gpu=662.0 | — | max_bs=14  TPOT=48.79ms  tok/s/gpu=286.9 | max_bs=5  TPOT=47.03ms  tok/s/gpu=106.3 | — | max_bs=9  TPOT=49.14ms  tok/s/gpu=183.2 |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | b200_sxm | gb300 | h100_sxm | b300_sxm | h200_sxm | gb200 | ascend_950pr | h800_sxm | rtx4090 | ppu_m890p | rtx_pro_5000 | rtx4090_48gb | rtx_pro_6000 | mi355x | rtx5090 | ppu_m890l | mi308x | l20 | ppu_m530 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 22.497 ms | 14.998 ms | 40.082 ms | 45.758 ms | 8.974 ms | 40.082 ms | 27.074 ms | 45.758 ms | 24.464 ms | 8.974 ms | 29.824 ms | 43.564 ms | 22.367 ms | 29.824 ms | 24.510 ms | 40.082 ms | 16.701 ms | 43.564 ms | 27.336 ms | 34.794 ms | 42.796 ms | -7.499 ms | 0.67× |
| MoE 计算 | 15.733 ms | 10.489 ms | 6.068 ms | 0.782 ms | 6.418 ms | 6.068 ms | 17.935 ms | 0.782 ms | 15.118 ms | 6.418 ms | 21.331 ms | 1.801 ms | 8.999 ms | 21.331 ms | 15.147 ms | 6.068 ms | 6.719 ms | 1.801 ms | 16.230 ms | 24.886 ms | 2.540 ms | -5.244 ms | 0.67× |
| GEMM | 1.107 ms | 1.107 ms | 0.324 ms | 0.325 ms | 1.354 ms | 0.324 ms | 0.950 ms | 0.325 ms | 1.595 ms | 1.354 ms | 4.500 ms | 0.756 ms | 1.898 ms | 4.500 ms | 1.598 ms | 0.324 ms | 1.417 ms | 0.756 ms | 0.858 ms | 5.250 ms | 1.068 ms | -0.001 ms | 1.00× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.522 ms | 2.495 ms | 2.893 ms | 2.961 ms | 2.467 ms | 2.893 ms | 2.769 ms | 2.961 ms | 2.640 ms | 2.502 ms | 2.881 ms | 2.656 ms | 2.697 ms | 2.881 ms | 2.954 ms | 3.360 ms | 2.697 ms | 2.656 ms | 2.607 ms | 2.934 ms | 2.718 ms | -0.027 ms | 0.99× |
| Elementwise / Norm | 0.003 ms | 0.002 ms | 0.018 ms | 0.020 ms | 0.001 ms | 0.018 ms | 0.011 ms | 0.020 ms | 0.005 ms | 0.001 ms | 0.004 ms | 0.018 ms | 0.003 ms | 0.004 ms | 0.005 ms | 0.018 ms | 0.002 ms | 0.018 ms | 0.004 ms | 0.005 ms | 0.016 ms | -0.001 ms | 0.67× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **68.8**,`h20` = **71.7**,后者高 **1.04×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TPOT?

| 算子大类 | `h20_96gb` ms(占比) | `h20` ms(占比) |
|---|---|---|
| Attention | 14.998  (51.6%) | 22.497  (53.7%) |
| MoE 计算 | 10.489  (36.1%) | 15.733  (37.6%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.495  (8.6%) | 2.522  (6.0%) |
| GEMM | 1.107  (3.8%) | 1.107  (2.6%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **15.00 ms**,占 52%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 15.00 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20_96gb` 耗 **10.49 ms**,占 36%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 10.49 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20_96gb` 耗 **2.49 ms**,占 9%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 2.49 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**3**
- **全局 batch**(DP=1 × per-DP):**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 41.863 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.89 |
| **tokens/s/gpu(单卡吞吐)** | **71.7** |
| tokens/s(整集群 / 单 decode worker) | 573.3 |
| seq/s(请求速率) | 2.881 |
| seq/s/gpu | 0.3600 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 6.30 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **96.61** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=3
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
| 单 decode step 延时(= TPOT) | **41.863 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 41.863 ms |
| TPOT(decode 平均每 token) | 41.863 ms |
| tokens/s/gpu | 71.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 25.547 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.605 ms |
| MFU(Σ sol_math / 每步实测) | 61.03% |
| MBU(Σ sol_mem / 每步实测)  | 68.33% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 6.30 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **96.61** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 22.497 | 53.7% | 8 |
| MoE 计算 | 15.733 | 37.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.522 | 6.0% | 8 |
| GEMM | 1.107 | 2.6% | 32 |
| Elementwise / Norm | 0.003 | 0.0% | 24 |
| **合计** | **41.863** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**2**
- **全局 batch**(DP=1 × per-DP):**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 29.090 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 34.38 |
| **tokens/s/gpu(单卡吞吐)** | **68.8** |
| tokens/s(整集群 / 单 decode worker) | 550.0 |
| seq/s(请求速率) | 2.764 |
| seq/s/gpu | 0.3450 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 4.20 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.51** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=2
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
| 单 decode step 延时(= TPOT) | **29.090 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 29.090 ms |
| TPOT(decode 平均每 token) | 29.090 ms |
| tokens/s/gpu | 68.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 17.845 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 21.144 ms |
| MFU(Σ sol_math / 每步实测) | 61.34% |
| MBU(Σ sol_mem / 每步实测)  | 72.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 4.20 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.51** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 14.998 | 51.6% | 8 |
| MoE 计算 | 10.489 | 36.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.495 | 8.6% | 8 |
| GEMM | 1.107 | 3.8% | 32 |
| Elementwise / Norm | 0.002 | 0.0% | 24 |
| **合计** | **29.090** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**33**
- **全局 batch**(DP=1 × per-DP):**33**

### 在 max_bs=33 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.384 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.25 |
| **tokens/s/gpu(单卡吞吐)** | **668.2** |
| tokens/s(整集群 / 单 decode worker) | 5345.8 |
| seq/s(请求速率) | 26.864 |
| seq/s/gpu | 3.3580 |

### 在 max_bs=33 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 69.33 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **122.76** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=33 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=33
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
| 单 decode step 延时(= TPOT) | **49.384 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.384 ms |
| TPOT(decode 平均每 token) | 49.384 ms |
| tokens/s/gpu | 668.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 19.361 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 46.492 ms |
| MFU(Σ sol_math / 每步实测) | 39.21% |
| MBU(Σ sol_mem / 每步实测)  | 94.14% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 69.33 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **122.76** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 40.082 | 81.2% | 8 |
| MoE 计算 | 6.068 | 12.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.893 | 5.9% | 8 |
| GEMM | 0.324 | 0.7% | 32 |
| Elementwise / Norm | 0.018 | 0.0% | 24 |
| **合计** | **49.384** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**38**
- **全局 batch**(DP=1 × per-DP):**38**

### 在 max_bs=38 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.847 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.06 |
| **tokens/s/gpu(单卡吞吐)** | **762.3** |
| tokens/s(整集群 / 单 decode worker) | 48789.7 |
| seq/s(请求速率) | 245.175 |
| seq/s/gpu | 3.8310 |

### 在 max_bs=38 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 79.83 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **93.86** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=38 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=38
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
| 单 decode step 延时(= TPOT) | **49.847 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.847 ms |
| TPOT(decode 平均每 token) | 49.847 ms |
| tokens/s/gpu | 762.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 19.963 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 46.886 ms |
| MFU(Σ sol_math / 每步实测) | 40.05% |
| MBU(Σ sol_mem / 每步实测)  | 94.06% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 79.83 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **93.86** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 45.758 | 91.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.961 | 5.9% | 8 |
| MoE 计算 | 0.782 | 1.6% | 8 |
| GEMM | 0.325 | 0.7% | 32 |
| Elementwise / Norm | 0.020 | 0.0% | 24 |
| **合计** | **49.847** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **19.214 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 19.215 ms |
| TPOT(decode 平均每 token) | 19.214 ms |
| tokens/s/gpu | 52.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.616 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16.747 ms |
| MFU(Σ sol_math / 每步实测) | 18.82% |
| MBU(Σ sol_mem / 每步实测)  | 87.16% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **92.41** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 8.974 | 46.7% | 7 |
| MoE 计算 | 6.418 | 33.4% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.467 | 12.8% | 7 |
| GEMM | 1.354 | 7.0% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 21 |
| **合计** | **19.215** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**33**
- **全局 batch**(DP=1 × per-DP):**33**

### 在 max_bs=33 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.384 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.25 |
| **tokens/s/gpu(单卡吞吐)** | **668.2** |
| tokens/s(整集群 / 单 decode worker) | 5345.8 |
| seq/s(请求速率) | 26.864 |
| seq/s/gpu | 3.3580 |

### 在 max_bs=33 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 69.33 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **122.76** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=33 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **49.384 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.384 ms |
| TPOT(decode 平均每 token) | 49.384 ms |
| tokens/s/gpu | 668.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 19.301 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 46.492 ms |
| MFU(Σ sol_math / 每步实测) | 39.08% |
| MBU(Σ sol_mem / 每步实测)  | 94.14% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 69.33 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **122.76** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 40.082 | 81.2% | 8 |
| MoE 计算 | 6.068 | 12.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.893 | 5.9% | 8 |
| GEMM | 0.324 | 0.7% | 32 |
| Elementwise / Norm | 0.018 | 0.0% | 24 |
| **合计** | **49.384** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**12**
- **全局 batch**(DP=1 × per-DP):**12**

### 在 max_bs=12 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.738 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.52 |
| **tokens/s/gpu(单卡吞吐)** | **246.2** |
| tokens/s(整集群 / 单 decode worker) | 1969.7 |
| seq/s(请求速率) | 9.898 |
| seq/s/gpu | 1.2370 |

### 在 max_bs=12 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 25.21 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **115.52** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=12 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=12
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
| 单 decode step 延时(= TPOT) | **48.738 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.739 ms |
| TPOT(decode 平均每 token) | 48.738 ms |
| tokens/s/gpu | 246.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 16.551 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 45.969 ms |
| MFU(Σ sol_math / 每步实测) | 33.96% |
| MBU(Σ sol_mem / 每步实测)  | 94.32% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 25.21 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **115.52** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.074 | 55.5% | 8 |
| MoE 计算 | 17.935 | 36.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.769 | 5.7% | 8 |
| GEMM | 0.950 | 2.0% | 32 |
| Elementwise / Norm | 0.011 | 0.0% | 24 |
| **合计** | **48.739** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**38**
- **全局 batch**(DP=1 × per-DP):**38**

### 在 max_bs=38 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.847 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.06 |
| **tokens/s/gpu(单卡吞吐)** | **762.3** |
| tokens/s(整集群 / 单 decode worker) | 48789.7 |
| seq/s(请求速率) | 245.175 |
| seq/s/gpu | 3.8310 |

### 在 max_bs=38 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 79.83 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **93.86** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=38 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=38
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
| 单 decode step 延时(= TPOT) | **49.847 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.847 ms |
| TPOT(decode 平均每 token) | 49.847 ms |
| tokens/s/gpu | 762.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 20.029 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 46.886 ms |
| MFU(Σ sol_math / 每步实测) | 40.18% |
| MBU(Σ sol_mem / 每步实测)  | 94.06% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 79.83 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **93.86** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 45.758 | 91.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.961 | 5.9% | 8 |
| MoE 计算 | 0.782 | 1.6% | 8 |
| GEMM | 0.325 | 0.7% | 32 |
| Elementwise / Norm | 0.020 | 0.0% | 24 |
| **合计** | **49.847** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**2**
- **全局 batch**(DP=1 × per-DP):**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 43.823 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.82 |
| **tokens/s/gpu(单卡吞吐)** | **45.6** |
| tokens/s(整集群 / 单 decode worker) | 182.6 |
| seq/s(请求速率) | 0.917 |
| seq/s/gpu | 0.2290 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 94.17 |
| KV cache         | 4.20 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **102.67** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=64000, OSL=200, BS=2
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
| 单 decode step 延时(= TPOT) | **43.823 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 43.823 ms |
| TPOT(decode 平均每 token) | 43.823 ms |
| tokens/s/gpu | 45.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.928 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 41.183 ms |
| MFU(Σ sol_math / 每步实测) | 18.09% |
| MBU(Σ sol_mem / 每步实测)  | 93.98% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 94.17 |
| KV cache          | 4.20 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **102.67** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 24.464 | 55.8% | 8 |
| MoE 计算 | 15.118 | 34.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.640 | 6.0% | 8 |
| GEMM | 1.595 | 3.6% | 32 |
| Elementwise / Norm | 0.005 | 0.0% | 24 |
| **合计** | **43.823** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `4` |
| `domain_size` | `4` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **19.249 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 19.249 ms |
| TPOT(decode 平均每 token) | 19.249 ms |
| tokens/s/gpu | 52.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.650 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16.747 ms |
| MFU(Σ sol_math / 每步实测) | 18.96% |
| MBU(Σ sol_mem / 每步实测)  | 87.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **92.41** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 8.974 | 46.6% | 7 |
| MoE 计算 | 6.418 | 33.3% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.502 | 13.0% | 7 |
| GEMM | 1.354 | 7.0% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 21 |
| **合计** | **19.249** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **58.538 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 58.540 ms |
| TPOT(decode 平均每 token) | 58.538 ms |
| tokens/s/gpu | 17.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.323 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 55.659 ms |
| MFU(Σ sol_math / 每步实测) | 10.80% |
| MBU(Σ sol_mem / 每步实测)  | 95.08% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **92.41** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.824 | 50.9% | 7 |
| MoE 计算 | 21.331 | 36.4% | 7 |
| GEMM | 4.500 | 7.7% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.881 | 4.9% | 7 |
| Elementwise / Norm | 0.004 | 0.0% | 21 |
| **合计** | **58.540** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**14**
- **全局 batch**(DP=1 × per-DP):**14**

### 在 max_bs=14 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.793 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.50 |
| **tokens/s/gpu(单卡吞吐)** | **286.9** |
| tokens/s(整集群 / 单 decode worker) | 18363.2 |
| seq/s(请求速率) | 92.277 |
| seq/s/gpu | 1.4420 |

### 在 max_bs=14 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 29.41 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **43.44** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=14 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=14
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
| 单 decode step 延时(= TPOT) | **48.793 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.794 ms |
| TPOT(decode 平均每 token) | 48.793 ms |
| tokens/s/gpu | 286.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 40.536 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 46.138 ms |
| MFU(Σ sol_math / 每步实测) | 83.08% |
| MBU(Σ sol_mem / 每步实测)  | 94.56% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 29.41 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **43.44** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 43.564 | 89.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.656 | 5.4% | 8 |
| MoE 计算 | 1.801 | 3.7% | 8 |
| GEMM | 0.756 | 1.5% | 32 |
| Elementwise / Norm | 0.018 | 0.0% | 24 |
| **合计** | **48.794** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 35.965 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 27.80 |
| **tokens/s/gpu(单卡吞吐)** | **27.8** |
| tokens/s(整集群 / 单 decode worker) | 222.4 |
| seq/s(请求速率) | 1.118 |
| seq/s/gpu | 0.1400 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 2.10 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **55.54** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **35.965 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 35.965 ms |
| TPOT(decode 平均每 token) | 35.965 ms |
| tokens/s/gpu | 27.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.795 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.267 ms |
| MFU(Σ sol_math / 每步实测) | 18.89% |
| MBU(Σ sol_mem / 每步实测)  | 92.50% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **55.54** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 22.367 | 62.2% | 8 |
| MoE 计算 | 8.999 | 25.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.697 | 7.5% | 8 |
| GEMM | 1.898 | 5.3% | 32 |
| Elementwise / Norm | 0.003 | 0.0% | 24 |
| **合计** | **35.965** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **58.538 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 58.540 ms |
| TPOT(decode 平均每 token) | 58.538 ms |
| tokens/s/gpu | 17.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.323 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 55.659 ms |
| MFU(Σ sol_math / 每步实测) | 10.80% |
| MBU(Σ sol_mem / 每步实测)  | 95.08% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **92.41** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.824 | 50.9% | 7 |
| MoE 计算 | 21.331 | 36.4% | 7 |
| GEMM | 4.500 | 7.7% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.881 | 4.9% | 7 |
| Elementwise / Norm | 0.004 | 0.0% | 21 |
| **合计** | **58.540** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**2**
- **全局 batch**(DP=1 × per-DP):**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 44.215 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.62 |
| **tokens/s/gpu(单卡吞吐)** | **45.2** |
| tokens/s(整集群 / 单 decode worker) | 361.9 |
| seq/s(请求速率) | 1.818 |
| seq/s/gpu | 0.2270 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 4.20 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **57.64** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=2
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
| 单 decode step 延时(= TPOT) | **44.215 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 44.215 ms |
| TPOT(decode 平均每 token) | 44.215 ms |
| tokens/s/gpu | 45.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.749 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 41.260 ms |
| MFU(Σ sol_math / 每步实测) | 17.53% |
| MBU(Σ sol_mem / 每步实测)  | 93.32% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 4.20 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **57.64** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 24.510 | 55.4% | 8 |
| MoE 计算 | 15.147 | 34.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.954 | 6.7% | 8 |
| GEMM | 1.598 | 3.6% | 32 |
| Elementwise / Norm | 0.005 | 0.0% | 24 |
| **合计** | **44.215** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**33**
- **全局 batch**(DP=1 × per-DP):**33**

### 在 max_bs=33 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.852 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.06 |
| **tokens/s/gpu(单卡吞吐)** | **662.0** |
| tokens/s(整集群 / 单 decode worker) | 5295.7 |
| seq/s(请求速率) | 26.611 |
| seq/s/gpu | 3.3260 |

### 在 max_bs=33 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 69.33 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **122.76** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=33 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **49.852 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.852 ms |
| TPOT(decode 平均每 token) | 49.852 ms |
| tokens/s/gpu | 662.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 18.085 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 46.492 ms |
| MFU(Σ sol_math / 每步实测) | 36.28% |
| MBU(Σ sol_mem / 每步实测)  | 93.26% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 69.33 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **122.76** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 40.082 | 80.4% | 8 |
| MoE 计算 | 6.068 | 12.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.360 | 6.7% | 8 |
| GEMM | 0.324 | 0.7% | 32 |
| Elementwise / Norm | 0.018 | 0.0% | 24 |
| **合计** | **49.852** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **27.537 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 27.538 ms |
| TPOT(decode 平均每 token) | 27.537 ms |
| tokens/s/gpu | 36.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.377 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.840 ms |
| MFU(Σ sol_math / 每步实测) | 19.53% |
| MBU(Σ sol_mem / 每步实测)  | 90.21% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **55.54** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 16.701 | 60.6% | 7 |
| MoE 计算 | 6.719 | 24.4% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.697 | 9.8% | 7 |
| GEMM | 1.417 | 5.1% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 21 |
| **合计** | **27.538** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**14**
- **全局 batch**(DP=1 × per-DP):**14**

### 在 max_bs=14 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.793 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.50 |
| **tokens/s/gpu(单卡吞吐)** | **286.9** |
| tokens/s(整集群 / 单 decode worker) | 18363.2 |
| seq/s(请求速率) | 92.277 |
| seq/s/gpu | 1.4420 |

### 在 max_bs=14 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 29.41 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **43.44** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=14 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=14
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
| 单 decode step 延时(= TPOT) | **48.793 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.794 ms |
| TPOT(decode 平均每 token) | 48.793 ms |
| tokens/s/gpu | 286.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 43.701 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 46.138 ms |
| MFU(Σ sol_math / 每步实测) | 89.56% |
| MBU(Σ sol_mem / 每步实测)  | 94.56% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 29.41 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **43.44** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 43.564 | 89.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.656 | 5.4% | 8 |
| MoE 计算 | 1.801 | 3.7% | 8 |
| GEMM | 0.756 | 1.5% | 32 |
| Elementwise / Norm | 0.018 | 0.0% | 24 |
| **合计** | **48.794** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**5**
- **全局 batch**(DP=1 × per-DP):**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.035 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.26 |
| **tokens/s/gpu(单卡吞吐)** | **106.3** |
| tokens/s(整集群 / 单 decode worker) | 850.4 |
| seq/s(请求速率) | 4.274 |
| seq/s/gpu | 0.5340 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 10.50 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **100.82** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=5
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
| 单 decode step 延时(= TPOT) | **47.035 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.035 ms |
| TPOT(decode 平均每 token) | 47.035 ms |
| tokens/s/gpu | 106.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 30.585 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.617 ms |
| MFU(Σ sol_math / 每步实测) | 65.03% |
| MBU(Σ sol_mem / 每步实测)  | 62.97% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 10.50 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **100.82** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.336 | 58.1% | 8 |
| MoE 计算 | 16.230 | 34.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.607 | 5.5% | 8 |
| GEMM | 0.858 | 1.8% | 32 |
| Elementwise / Norm | 0.004 | 0.0% | 24 |
| **合计** | **47.035** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **67.867 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 67.869 ms |
| TPOT(decode 平均每 token) | 67.867 ms |
| tokens/s/gpu | 14.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.687 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 64.935 ms |
| MFU(Σ sol_math / 每步实测) | 11.33% |
| MBU(Σ sol_mem / 每步实测)  | 95.68% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **92.41** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.794 | 51.3% | 7 |
| MoE 计算 | 24.886 | 36.7% | 7 |
| GEMM | 5.250 | 7.7% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.934 | 4.3% | 7 |
| Elementwise / Norm | 0.005 | 0.0% | 21 |
| **合计** | **67.869** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**9**
- **全局 batch**(DP=1 × per-DP):**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.137 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.35 |
| **tokens/s/gpu(单卡吞吐)** | **183.2** |
| tokens/s(整集群 / 单 decode worker) | 11722.4 |
| seq/s(请求速率) | 58.907 |
| seq/s/gpu | 0.9200 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 18.91 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **32.94** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=9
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
| 单 decode step 延时(= TPOT) | **49.137 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.137 ms |
| TPOT(decode 平均每 token) | 49.137 ms |
| tokens/s/gpu | 183.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 43.799 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 46.419 ms |
| MFU(Σ sol_math / 每步实测) | 89.14% |
| MBU(Σ sol_mem / 每步实测)  | 94.47% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 18.91 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **32.94** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 42.796 | 87.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.718 | 5.5% | 8 |
| MoE 计算 | 2.540 | 5.2% | 8 |
| GEMM | 1.068 | 2.2% | 32 |
| Elementwise / Norm | 0.016 | 0.0% | 24 |
| **合计** | **49.137** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h20_96gb | h200_sxm | b200_sxm | gb300 | h800_sxm | rtx_pro_6000 | ascend_950pr | b300_sxm | rtx_pro_5000 | mi355x | h100_sxm | mi308x | l20 | rtx4090_48gb | ppu_m530 | rtx4090 | ppu_m890p | rtx5090 | ppu_m890l | gb200 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 141 GiB | 180 GiB | 278 GiB | 80 GiB | 96 GiB | 128 GiB | 288 GiB | 72 GiB | 288 GiB | 80 GiB | 192 GiB | 48 GiB | 48 GiB | 64 GiB | 24 GiB | 144 GiB | 32 GiB | 96 GiB | 185 GiB | h20_96gb=0.68×, h200_sxm=1.00×, b200_sxm=1.28×, gb300=1.97×, h800_sxm=0.57×, rtx_pro_6000=0.68×, ascend_950pr=0.91×, b300_sxm=2.04×, rtx_pro_5000=0.51×, mi355x=2.04×, h100_sxm=0.57×, mi308x=1.36×, l20=0.34×, rtx4090_48gb=0.34×, ppu_m530=0.45×, rtx4090=0.17×, ppu_m890p=1.02×, rtx5090=0.23×, ppu_m890l=0.68×, gb200=1.31× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 4.8 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 1.6 TB/s | 1.6 TB/s | 8.0 TB/s | 1.3 TB/s | 8.0 TB/s | 3.4 TB/s | 5.3 TB/s | 0.9 TB/s | 1.0 TB/s | 2.4 TB/s | 1.0 TB/s | 3.4 TB/s | 1.8 TB/s | 3.4 TB/s | 8.0 TB/s | h20_96gb=1.00×, h200_sxm=1.17×, b200_sxm=1.95×, gb300=1.95×, h800_sxm=0.82×, rtx_pro_6000=0.39×, ascend_950pr=0.39×, b300_sxm=1.95×, rtx_pro_5000=0.33×, mi355x=1.95×, h100_sxm=0.82×, mi308x=1.29×, l20=0.21×, rtx4090_48gb=0.25×, ppu_m530=0.59×, rtx4090=0.25×, ppu_m890p=0.83×, rtx5090=0.44×, ppu_m890l=0.83×, gb200=1.95× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 468 TFLOPS | 425 TFLOPS | 2250 TFLOPS | 274 TFLOPS | 2517 TFLOPS | 989 TFLOPS | 203 TFLOPS | 239 TFLOPS | 330 TFLOPS | 246 TFLOPS | 330 TFLOPS | 415 TFLOPS | 419 TFLOPS | 383 TFLOPS | 2500 TFLOPS | h20_96gb=1.00×, h200_sxm=6.68×, b200_sxm=15.20×, gb300=16.89×, h800_sxm=6.68×, rtx_pro_6000=3.16×, ascend_950pr=2.87×, b300_sxm=15.20×, rtx_pro_5000=1.85×, mi355x=17.00×, h100_sxm=6.68×, mi308x=1.37×, l20=1.61×, rtx4090_48gb=2.23×, ppu_m530=1.66×, rtx4090=2.23×, ppu_m890p=2.80×, rtx5090=2.83×, ppu_m890l=2.59×, gb200=16.89× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 1979 TFLOPS | 1000 TFLOPS | 800 TFLOPS | 4500 TFLOPS | 549 TFLOPS | 5033 TFLOPS | 1978 TFLOPS | 406 TFLOPS | 478 TFLOPS | 661 TFLOPS | 491 TFLOPS | 661 TFLOPS | 830 TFLOPS | 838 TFLOPS | 766 TFLOPS | 5000 TFLOPS | h20_96gb=1.00×, h200_sxm=6.68×, b200_sxm=15.20×, gb300=16.89×, h800_sxm=6.69×, rtx_pro_6000=3.38×, ascend_950pr=2.70×, b300_sxm=15.20×, rtx_pro_5000=1.85×, mi355x=17.00×, h100_sxm=6.68×, mi308x=1.37×, l20=1.61×, rtx4090_48gb=2.23×, ppu_m530=1.66×, rtx4090=2.23×, ppu_m890p=2.80×, rtx5090=2.83×, ppu_m890l=2.59×, gb200=16.89× |
| FP4 TFLOPS | — | — | — | 9000 TFLOPS | 15000 TFLOPS | — | 2000 TFLOPS | 1600 TFLOPS | 13125 TFLOPS | 1098 TFLOPS | 10066 TFLOPS | — | — | — | — | 982 TFLOPS | — | 1660 TFLOPS | 1678 TFLOPS | 1532 TFLOPS | 10000 TFLOPS | h20_96gb=—, h200_sxm=—, b200_sxm=—, gb300=—, h800_sxm=—, rtx_pro_6000=—, ascend_950pr=—, b300_sxm=—, rtx_pro_5000=—, mi355x=—, h100_sxm=—, mi308x=—, l20=—, rtx4090_48gb=—, ppu_m530=—, rtx4090=—, ppu_m890p=—, rtx5090=—, ppu_m890l=—, gb200=— |
| TDP | 400 W | 500 W | 700 W | 1000 W | 1400 W | 700 W | 600 W | 600 W | 1400 W | 250 W | 750 W | 700 W | 650 W | 275 W | 450 W | 450 W | 450 W | 1000 W | 575 W | 850 W | 1200 W | h20_96gb=1.25×, h200_sxm=1.75×, b200_sxm=2.50×, gb300=3.50×, h800_sxm=1.75×, rtx_pro_6000=1.50×, ascend_950pr=1.50×, b300_sxm=3.50×, rtx_pro_5000=0.62×, mi355x=1.88×, h100_sxm=1.75×, mi308x=1.62×, l20=0.69×, rtx4090_48gb=1.12×, ppu_m530=1.12×, rtx4090=1.12×, ppu_m890p=2.50×, rtx5090=1.44×, ppu_m890l=2.12×, gb200=3.00× |
| SM 架构版本 | 90 | 90 | 90 | 100 | 103 | 90 | 100 | 0 | 103 | 100 | 0 | 90 | 0 | 89 | 89 | 0 | 89 | 0 | 100 | 0 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 64 | 8 | 64 | 4 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 200 GB/s | 48 GB/s | 150 GB/s | 900 GB/s | 48 GB/s | 538 GB/s | 450 GB/s | 448 GB/s | 25 GB/s | 28 GB/s | 400 GB/s | 28 GB/s | 800 GB/s | 48 GB/s | 800 GB/s | 900 GB/s | h20_96gb=1.00×, h200_sxm=1.00×, b200_sxm=2.00×, gb300=2.00×, h800_sxm=0.44×, rtx_pro_6000=0.11×, ascend_950pr=0.33×, b300_sxm=2.00×, rtx_pro_5000=0.11×, mi355x=1.19×, h100_sxm=1.00×, mi308x=1.00×, l20=0.06×, rtx4090_48gb=0.06×, ppu_m530=0.89×, rtx4090=0.06×, ppu_m890p=1.78×, rtx5090=0.11×, ppu_m890l=1.78×, gb200=2.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 800 GB/s | 900 GB/s | h20_96gb=1.00×, h200_sxm=1.00×, b200_sxm=2.00×, gb300=18.00×, h800_sxm=1.00×, rtx_pro_6000=1.00×, ascend_950pr=1.00×, b300_sxm=2.00×, rtx_pro_5000=1.00×, mi355x=1.00×, h100_sxm=1.00×, mi308x=1.00×, l20=1.00×, rtx4090_48gb=1.00×, ppu_m530=8.00×, rtx4090=1.00×, ppu_m890p=16.00×, rtx5090=1.00×, ppu_m890l=16.00×, gb200=18.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | fullmesh | nvswitch | pcie | fullmesh | nvswitch | fullmesh | pcie | pcie | icn_switch | pcie | icn_switch | pcie | icn_switch | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 128 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | h20_96gb=1.00×, h200_sxm=1.00×, b200_sxm=2.00×, gb300=1.00×, h800_sxm=1.00×, rtx_pro_6000=1.00×, ascend_950pr=1.00×, b300_sxm=2.00×, rtx_pro_5000=1.00×, mi355x=1.00×, h100_sxm=1.00×, mi308x=1.00×, l20=0.50×, rtx4090_48gb=0.50×, ppu_m530=2.00×, rtx4090=0.50×, ppu_m890p=2.00×, rtx5090=1.00×, ppu_m890l=2.00×, gb200=1.00× |

## 端到端对比

| 指标 | h20 | h20_96gb | h200_sxm | b200_sxm | gb300 | h800_sxm | rtx_pro_6000 | ascend_950pr | b300_sxm | rtx_pro_5000 | mi355x | h100_sxm | mi308x | l20 | rtx4090_48gb | ppu_m530 | rtx4090 | ppu_m890p | rtx5090 | ppu_m890l | gb200 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **17** | **17** | **54** | **219** | **263** | **1** | **2** | **2** | **219** | **1** | **183** | **1** | **31** | **1** | **1** | **58** | **1** | **100** | **1** | **99** | **261** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 136 | 136 | 432 | 1752 | 16832 | 8 | 16 | 8 | 1752 | 8 | 1464 | 8 | 248 | 8 | 8 | 3712 | 8 | 6400 | 8 | 6336 | 16704 | — |
| 单 decode step 延时(= TPOT) | 49.919 ms | 49.919 ms | 49.899 ms | 49.921 ms | 49.994 ms | 25.532 ms | 48.363 ms | 47.658 ms | 49.921 ms | 43.598 ms | 49.889 ms | 25.464 ms | 49.739 ms | 80.893 ms | 70.296 ms | 49.740 ms | 70.296 ms | 49.996 ms | 34.322 ms | 49.926 ms | 49.932 ms | h20_96gb=1.00×, h200_sxm=1.00×, b200_sxm=1.00×, gb300=1.00×, h800_sxm=0.51×, rtx_pro_6000=0.97×, ascend_950pr=0.95×, b300_sxm=1.00×, rtx_pro_5000=0.87×, mi355x=1.00×, h100_sxm=0.51×, mi308x=1.00×, l20=1.62×, rtx4090_48gb=1.41×, ppu_m530=1.00×, rtx4090=1.41×, ppu_m890p=1.00×, rtx5090=0.69×, ppu_m890l=1.00×, gb200=1.00×  (越低越好) |
| tokens/s/gpu | 340.548 | 340.548 | 1082.183 | 4386.952 | 5260.650 | 39.166 | 41.354 | 41.966 | 4386.952 | 22.937 | 3668.157 | 39.271 | 623.253 | 12.362 | 14.225 | 1166.074 | 14.225 | 2000.145 | 29.136 | 1982.921 | 5227.060 | h20_96gb=1.00×, h200_sxm=3.18×, b200_sxm=12.88×, gb300=15.45×, h800_sxm=0.12×, rtx_pro_6000=0.12×, ascend_950pr=0.12×, b300_sxm=12.88×, rtx_pro_5000=0.07×, mi355x=10.77×, h100_sxm=0.12×, mi308x=1.83×, l20=0.04×, rtx4090_48gb=0.04×, ppu_m530=3.42×, rtx4090=0.04×, ppu_m890p=5.87×, rtx5090=0.09×, ppu_m890l=5.82×, gb200=15.35×  (越高越好) |
| Σ sol_math(SDK 口径) | 16.285 ms | 16.285 ms | 10.281 ms | 15.514 ms | 16.475 ms | 2.620 ms | 3.393 ms | 3.131 ms | 15.116 ms | 3.075 ms | 15.067 ms | 2.585 ms | 21.263 ms | 3.422 ms | 3.234 ms | 28.629 ms | 3.234 ms | 28.913 ms | 2.944 ms | 30.710 ms | 16.821 ms | h20_96gb=1.00×, h200_sxm=0.63×, b200_sxm=0.95×, gb300=1.01×, h800_sxm=0.16×, rtx_pro_6000=0.21×, ascend_950pr=0.19×, b300_sxm=0.93×, rtx_pro_5000=0.19×, mi355x=0.93×, h100_sxm=0.16×, mi308x=1.31×, l20=0.21×, rtx4090_48gb=0.20×, ppu_m530=1.76×, rtx4090=0.20×, ppu_m890p=1.78×, rtx5090=0.18×, ppu_m890l=1.89×, gb200=1.03×  (越低越好) |
| Σ sol_mem(SDK 口径) | 29.948 ms | 29.948 ms | 30.708 ms | 27.046 ms | 25.386 ms | 14.230 ms | 30.700 ms | 30.642 ms | 27.046 ms | 26.993 ms | 24.077 ms | 14.230 ms | 24.924 ms | 55.175 ms | 47.293 ms | 28.266 ms | 47.293 ms | 28.102 ms | 20.155 ms | 27.908 ms | 25.221 ms | h20_96gb=1.00×, h200_sxm=1.03×, b200_sxm=0.90×, gb300=0.85×, h800_sxm=0.48×, rtx_pro_6000=1.03×, ascend_950pr=1.02×, b300_sxm=0.90×, rtx_pro_5000=0.90×, mi355x=0.80×, h100_sxm=0.48×, mi308x=0.83×, l20=1.84×, rtx4090_48gb=1.58×, ppu_m530=0.94×, rtx4090=1.58×, ppu_m890p=0.94×, rtx5090=0.67×, ppu_m890l=0.93×, gb200=0.84×  (越低越好) |
| MFU | 32.62 % | 32.62 % | 20.60 % | 31.08 % | 32.95 % | 10.26 % | 7.02 % | 6.57 % | 30.28 % | 7.05 % | 30.20 % | 10.15 % | 42.75 % | 4.23 % | 4.60 % | 57.55 % | 4.60 % | 57.83 % | 8.58 % | 61.51 % | 33.69 % | h20_96gb=1.00×, h200_sxm=0.63×, b200_sxm=0.95×, gb300=1.01×, h800_sxm=0.31×, rtx_pro_6000=0.22×, ascend_950pr=0.20×, b300_sxm=0.93×, rtx_pro_5000=0.22×, mi355x=0.93×, h100_sxm=0.31×, mi308x=1.31×, l20=0.13×, rtx4090_48gb=0.14×, ppu_m530=1.76×, rtx4090=0.14×, ppu_m890p=1.77×, rtx5090=0.26×, ppu_m890l=1.89×, gb200=1.03×  (越高越好) |
| MBU | 59.99 % | 59.99 % | 61.54 % | 54.18 % | 50.77 % | 55.73 % | 63.48 % | 64.30 % | 54.18 % | 61.91 % | 48.26 % | 55.88 % | 50.11 % | 68.21 % | 67.27 % | 56.83 % | 67.27 % | 56.21 % | 58.72 % | 55.90 % | 50.51 % | h20_96gb=1.00×, h200_sxm=1.03×, b200_sxm=0.90×, gb300=0.85×, h800_sxm=0.93×, rtx_pro_6000=1.06×, ascend_950pr=1.07×, b300_sxm=0.90×, rtx_pro_5000=1.03×, mi355x=0.80×, h100_sxm=0.93×, mi308x=0.84×, l20=1.14×, rtx4090_48gb=1.12×, ppu_m530=0.95×, rtx4090=1.12×, ppu_m890p=0.94×, rtx5090=0.98×, ppu_m890l=0.93×, gb200=0.84×  (越高越好) |
| 显存合计 / 容量 | 92.6 / 141 GiB (✅) | 92.6 / 96 GiB (✅) | 97.7 / 141 GiB (✅) | 83.6 / 180 GiB (✅) | 50.3 / 278 GiB (✅) | 90.4 / 80 GiB (❌ OOM) | 53.7 / 96 GiB (✅) | 98.7 / 128 GiB (✅) | 83.6 / 288 GiB (✅) | 53.6 / 72 GiB (✅) | 78.7 / 288 GiB (✅) | 90.4 / 80 GiB (❌ OOM) | 94.6 / 192 GiB (✅) | 90.4 / 48 GiB (❌ OOM) | 90.4 / 48 GiB (❌ OOM) | 22.0 / 64 GiB (✅) | 90.4 / 24 GiB (❌ OOM) | 27.8 / 144 GiB (✅) | 53.6 / 32 GiB (❌ OOM) | 27.6 / 96 GiB (✅) | 50.0 / 185 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | h200_sxm | b200_sxm | gb300 | h800_sxm | rtx_pro_6000 | ascend_950pr | b300_sxm | rtx_pro_5000 | mi355x | h100_sxm | mi308x | l20 | rtx4090_48gb | ppu_m530 | rtx4090 | ppu_m890p | rtx5090 | ppu_m890l | gb200 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=17  TPOT=49.92ms  tok/s/gpu=340.5 | max_bs=17  TPOT=49.92ms  tok/s/gpu=340.5 | max_bs=54  TPOT=49.90ms  tok/s/gpu=1082.2 | max_bs=219  TPOT=49.92ms  tok/s/gpu=4387.0 | max_bs=263  TPOT=49.99ms  tok/s/gpu=5260.6 | — | max_bs=2  TPOT=48.36ms  tok/s/gpu=41.4 | max_bs=2  TPOT=47.66ms  tok/s/gpu=42.0 | max_bs=219  TPOT=49.92ms  tok/s/gpu=4387.0 | max_bs=1  TPOT=43.60ms  tok/s/gpu=22.9 | max_bs=183  TPOT=49.89ms  tok/s/gpu=3668.2 | — | max_bs=31  TPOT=49.74ms  tok/s/gpu=623.3 | — | — | max_bs=58  TPOT=49.74ms  tok/s/gpu=1166.1 | — | max_bs=100  TPOT=50.00ms  tok/s/gpu=2000.1 | — | max_bs=99  TPOT=49.93ms  tok/s/gpu=1982.9 | max_bs=261  TPOT=49.93ms  tok/s/gpu=5227.1 |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | h200_sxm | b200_sxm | gb300 | h800_sxm | rtx_pro_6000 | ascend_950pr | b300_sxm | rtx_pro_5000 | mi355x | h100_sxm | mi308x | l20 | rtx4090_48gb | ppu_m530 | rtx4090 | ppu_m890p | rtx5090 | ppu_m890l | gb200 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 14.841 ms | 14.841 ms | 16.666 ms | 29.108 ms | 34.203 ms | 9.224 ms | 19.927 ms | 19.890 ms | 29.108 ms | 22.989 ms | 24.939 ms | 9.224 ms | 19.731 ms | 35.763 ms | 30.654 ms | 34.877 ms | 30.654 ms | 36.063 ms | 17.166 ms | 35.791 ms | 33.972 ms | 0.000 ms | 1.00× |
| MoE 计算 | 26.261 ms | 26.261 ms | 22.528 ms | 7.748 ms | 1.480 ms | 8.023 ms | 18.933 ms | 18.898 ms | 7.748 ms | 11.249 ms | 7.716 ms | 8.023 ms | 20.348 ms | 31.108 ms | 26.664 ms | 3.318 ms | 26.664 ms | 3.237 ms | 8.399 ms | 3.472 ms | 1.707 ms | 0.000 ms | 1.00× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.813 ms | 5.813 ms | 7.843 ms | 10.888 ms | 12.095 ms | 5.003 ms | 5.909 ms | 5.280 ms | 10.888 ms | 5.394 ms | 15.088 ms | 4.935 ms | 6.955 ms | 5.868 ms | 5.762 ms | 8.460 ms | 5.762 ms | 7.966 ms | 5.394 ms | 7.936 ms | 12.041 ms | 0.000 ms | 1.00× |
| GEMM | 2.614 ms | 2.614 ms | 2.434 ms | 1.664 ms | 1.673 ms | 2.912 ms | 3.218 ms | 3.214 ms | 1.664 ms | 3.593 ms | 1.657 ms | 2.912 ms | 2.307 ms | 7.782 ms | 6.845 ms | 2.589 ms | 6.845 ms | 2.207 ms | 2.992 ms | 2.206 ms | 1.673 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 0.391 ms | 0.391 ms | 0.429 ms | 0.515 ms | 0.544 ms | 0.371 ms | 0.376 ms | 0.376 ms | 0.515 ms | 0.373 ms | 0.491 ms | 0.371 ms | 0.400 ms | 0.375 ms | 0.374 ms | 0.498 ms | 0.374 ms | 0.526 ms | 0.372 ms | 0.524 ms | 0.543 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **340.5**,`h20_96gb` = **340.5**,后者高 **1.00×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `h20_96gb` ms(占比) |
|---|---|---|
| MoE 计算 | 26.261  (52.6%) | 26.261  (52.6%) |
| Attention | 14.841  (29.7%) | 14.841  (29.7%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.813  (11.6%) | 5.813  (11.6%) |
| GEMM | 2.614  (5.2%) | 2.614  (5.2%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **26.26 ms**,占 53%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`h20_96gb` = 4.100e+12(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 26.26 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **14.84 ms**,占 30%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 14.84 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **5.81 ms**,占 12%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 5.81 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**17**
- **全局 batch**(DP=1 × per-DP):**17**

### 在 max_bs=17 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.919 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.03 |
| **tokens/s/gpu(单卡吞吐)** | **340.5** |
| tokens/s(整集群 / 单 decode worker) | 2724.4 |
| seq/s(请求速率) | 13.690 |
| seq/s/gpu | 1.7110 |

### 在 max_bs=17 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 2.34 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **92.65** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=17 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=17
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
| 单 decode step 延时(= TPOT) | **49.919 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.921 ms |
| TPOT(decode 平均每 token) | 49.919 ms |
| tokens/s/gpu | 340.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 16.285 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.948 ms |
| MFU(Σ sol_math / 每步实测) | 32.62% |
| MBU(Σ sol_mem / 每步实测)  | 59.99% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.34 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **92.65** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 26.261 | 52.6% | 8 |
| Attention | 14.841 | 29.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.813 | 11.6% | 8 |
| GEMM | 2.614 | 5.2% | 32 |
| Elementwise / Norm | 0.391 | 0.8% | 24 |
| **合计** | **49.921** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0193351` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0721118` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0166304` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**17**
- **全局 batch**(DP=1 × per-DP):**17**

### 在 max_bs=17 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.919 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.03 |
| **tokens/s/gpu(单卡吞吐)** | **340.5** |
| tokens/s(整集群 / 单 decode worker) | 2724.4 |
| seq/s(请求速率) | 13.690 |
| seq/s/gpu | 1.7110 |

### 在 max_bs=17 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 2.34 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **92.65** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=17 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=17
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
| 单 decode step 延时(= TPOT) | **49.919 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.921 ms |
| TPOT(decode 平均每 token) | 49.919 ms |
| tokens/s/gpu | 340.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 16.285 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.948 ms |
| MFU(Σ sol_math / 每步实测) | 32.62% |
| MBU(Σ sol_mem / 每步实测)  | 59.99% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.34 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **92.65** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 26.261 | 52.6% | 8 |
| Attention | 14.841 | 29.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.813 | 11.6% | 8 |
| GEMM | 2.614 | 5.2% | 32 |
| Elementwise / Norm | 0.391 | 0.8% | 24 |
| **合计** | **49.921** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0193351` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0721118` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0166304` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**54**
- **全局 batch**(DP=1 × per-DP):**54**

### 在 max_bs=54 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.899 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.04 |
| **tokens/s/gpu(单卡吞吐)** | **1082.2** |
| tokens/s(整集群 / 单 decode worker) | 8657.5 |
| seq/s(请求速率) | 43.505 |
| seq/s/gpu | 5.4380 |

### 在 max_bs=54 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 7.42 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **97.73** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=54 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=54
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
| 单 decode step 延时(= TPOT) | **49.899 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.900 ms |
| TPOT(decode 平均每 token) | 49.899 ms |
| tokens/s/gpu | 1082.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 10.281 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.708 ms |
| MFU(Σ sol_math / 每步实测) | 20.60% |
| MBU(Σ sol_mem / 每步实测)  | 61.54% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 7.42 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **97.73** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 22.528 | 45.1% | 8 |
| Attention | 16.666 | 33.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.843 | 15.7% | 8 |
| GEMM | 2.434 | 4.9% | 32 |
| Elementwise / Norm | 0.429 | 0.9% | 24 |
| **合计** | **49.900** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0503748` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.169483` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0435703` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**219**
- **全局 batch**(DP=1 × per-DP):**219**

### 在 max_bs=219 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.921 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.03 |
| **tokens/s/gpu(单卡吞吐)** | **4387.0** |
| tokens/s(整集群 / 单 decode worker) | 35095.6 |
| seq/s(请求速率) | 176.360 |
| seq/s/gpu | 22.0450 |

### 在 max_bs=219 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 30.10 |
| 激活 activations | 0.20 |
| NCCL / 其他       | 4.20 |
| **合计**          | **83.64** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=219 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=219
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
| 单 decode step 延时(= TPOT) | **49.921 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.923 ms |
| TPOT(decode 平均每 token) | 49.921 ms |
| tokens/s/gpu | 4387.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15.514 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 27.046 ms |
| MFU(Σ sol_math / 每步实测) | 31.08% |
| MBU(Σ sol_mem / 每步实测)  | 54.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 30.10 |
| 激活 activations  | 0.20 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.64** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.108 | 58.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 10.888 | 21.8% | 8 |
| MoE 计算 | 7.748 | 15.5% | 8 |
| GEMM | 1.664 | 3.3% | 32 |
| Elementwise / Norm | 0.515 | 1.0% | 24 |
| **合计** | **49.923** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.112431` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.316347` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0983441` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**263**
- **全局 batch**(DP=1 × per-DP):**263**

### 在 max_bs=263 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.994 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **5260.6** |
| tokens/s(整集群 / 单 decode worker) | 336681.6 |
| seq/s(请求速率) | 1691.867 |
| seq/s/gpu | 26.4350 |

### 在 max_bs=263 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 36.15 |
| 激活 activations | 0.24 |
| NCCL / 其他       | 4.20 |
| **合计**          | **50.32** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=263 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=263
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
| 单 decode step 延时(= TPOT) | **49.994 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.997 ms |
| TPOT(decode 平均每 token) | 49.994 ms |
| tokens/s/gpu | 5260.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 16.475 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 25.386 ms |
| MFU(Σ sol_math / 每步实测) | 32.95% |
| MBU(Σ sol_mem / 每步实测)  | 50.77% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 36.15 |
| 激活 activations  | 0.24 |
| NCCL / 其他        | 4.20 |
| **合计**           | **50.32** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.203 | 68.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12.095 | 24.2% | 8 |
| GEMM | 1.673 | 3.3% | 32 |
| MoE 计算 | 1.480 | 3.0% | 8 |
| Elementwise / Norm | 0.544 | 1.1% | 24 |
| **合计** | **49.997** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.131312` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.351945` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.115256` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **25.532 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 25.533 ms |
| TPOT(decode 平均每 token) | 25.532 ms |
| tokens/s/gpu | 39.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.620 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.230 ms |
| MFU(Σ sol_math / 每步实测) | 10.26% |
| MBU(Σ sol_mem / 每步实测)  | 55.73% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **90.45** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 9.224 | 36.1% | 7 |
| MoE 计算 | 8.023 | 31.4% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.003 | 19.6% | 7 |
| GEMM | 2.912 | 11.4% | 28 |
| Elementwise / Norm | 0.371 | 1.5% | 21 |
| **合计** | **25.533** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00142393` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00566546` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**2**
- **全局 batch**(DP=1 × per-DP):**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.363 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.68 |
| **tokens/s/gpu(单卡吞吐)** | **41.4** |
| tokens/s(整集群 / 单 decode worker) | 330.8 |
| seq/s(请求速率) | 1.662 |
| seq/s/gpu | 0.2080 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 0.27 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **53.71** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=2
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
| 单 decode step 延时(= TPOT) | **48.363 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.363 ms |
| TPOT(decode 平均每 token) | 48.363 ms |
| tokens/s/gpu | 41.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.393 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.700 ms |
| MFU(Σ sol_math / 每步实测) | 7.02% |
| MBU(Σ sol_mem / 每步实测)  | 63.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 0.27 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **53.71** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19.927 | 41.2% | 8 |
| MoE 计算 | 18.933 | 39.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.909 | 12.2% | 8 |
| GEMM | 3.218 | 6.7% | 32 |
| Elementwise / Norm | 0.376 | 0.8% | 24 |
| **合计** | **48.363** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00594012` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0232427` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00509694` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**2**
- **全局 batch**(DP=1 × per-DP):**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.658 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.98 |
| **tokens/s/gpu(单卡吞吐)** | **42.0** |
| tokens/s(整集群 / 单 decode worker) | 167.9 |
| seq/s(请求速率) | 0.844 |
| seq/s/gpu | 0.2110 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 94.17 |
| KV cache         | 0.27 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **98.75** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=200, BS=2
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
| 单 decode step 延时(= TPOT) | **47.658 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.658 ms |
| TPOT(decode 平均每 token) | 47.658 ms |
| tokens/s/gpu | 42.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.131 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.642 ms |
| MFU(Σ sol_math / 每步实测) | 6.57% |
| MBU(Σ sol_mem / 每步实测)  | 64.30% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 94.17 |
| KV cache          | 0.27 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **98.75** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19.890 | 41.7% | 8 |
| MoE 计算 | 18.898 | 39.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.280 | 11.1% | 8 |
| GEMM | 3.214 | 6.7% | 32 |
| Elementwise / Norm | 0.376 | 0.8% | 24 |
| **合计** | **47.658** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `4` |
| `domain_size` | `4` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00592906` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0232004` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00508744` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**219**
- **全局 batch**(DP=1 × per-DP):**219**

### 在 max_bs=219 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.921 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.03 |
| **tokens/s/gpu(单卡吞吐)** | **4387.0** |
| tokens/s(整集群 / 单 decode worker) | 35095.6 |
| seq/s(请求速率) | 176.360 |
| seq/s/gpu | 22.0450 |

### 在 max_bs=219 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 30.10 |
| 激活 activations | 0.20 |
| NCCL / 其他       | 4.20 |
| **合计**          | **83.64** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=219 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=219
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
| 单 decode step 延时(= TPOT) | **49.921 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.923 ms |
| TPOT(decode 平均每 token) | 49.921 ms |
| tokens/s/gpu | 4387.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15.116 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 27.046 ms |
| MFU(Σ sol_math / 每步实测) | 30.28% |
| MBU(Σ sol_mem / 每步实测)  | 54.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 30.10 |
| 激活 activations  | 0.20 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.64** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.108 | 58.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 10.888 | 21.8% | 8 |
| MoE 计算 | 7.748 | 15.5% | 8 |
| GEMM | 1.664 | 3.3% | 32 |
| Elementwise / Norm | 0.515 | 1.0% | 24 |
| **合计** | **49.923** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.112431` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.316347` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0983441` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 43.598 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.94 |
| **tokens/s/gpu(单卡吞吐)** | **22.9** |
| tokens/s(整集群 / 单 decode worker) | 183.5 |
| seq/s(请求速率) | 0.922 |
| seq/s/gpu | 0.1150 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 0.14 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **53.57** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **43.598 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 43.598 ms |
| TPOT(decode 平均每 token) | 43.598 ms |
| tokens/s/gpu | 22.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.075 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.993 ms |
| MFU(Σ sol_math / 每步实测) | 7.05% |
| MBU(Σ sol_mem / 每步实测)  | 61.91% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **53.57** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 22.989 | 52.7% | 8 |
| MoE 计算 | 11.249 | 25.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.394 | 12.4% | 8 |
| GEMM | 3.593 | 8.2% | 32 |
| Elementwise / Norm | 0.373 | 0.9% | 24 |
| **合计** | **43.598** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00353982` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0139738` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00303605` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**183**
- **全局 batch**(DP=1 × per-DP):**183**

### 在 max_bs=183 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.889 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.05 |
| **tokens/s/gpu(单卡吞吐)** | **3668.2** |
| tokens/s(整集群 / 单 decode worker) | 29345.3 |
| seq/s(请求速率) | 147.464 |
| seq/s/gpu | 18.4330 |

### 在 max_bs=183 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 25.15 |
| 激活 activations | 0.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **78.66** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=183 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=183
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
| 单 decode step 延时(= TPOT) | **49.889 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.891 ms |
| TPOT(decode 平均每 token) | 49.889 ms |
| tokens/s/gpu | 3668.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15.067 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.077 ms |
| MFU(Σ sol_math / 每步实测) | 30.20% |
| MBU(Σ sol_mem / 每步实测)  | 48.26% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 25.15 |
| 激活 activations  | 0.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **78.66** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 24.939 | 50.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 15.088 | 30.2% | 8 |
| MoE 计算 | 7.716 | 15.5% | 8 |
| GEMM | 1.657 | 3.3% | 32 |
| Elementwise / Norm | 0.491 | 1.0% | 24 |
| **合计** | **49.891** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0961712` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.282723` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0838728` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **25.464 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 25.465 ms |
| TPOT(decode 平均每 token) | 25.464 ms |
| tokens/s/gpu | 39.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.585 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.230 ms |
| MFU(Σ sol_math / 每步实测) | 10.15% |
| MBU(Σ sol_mem / 每步实测)  | 55.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **90.45** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 9.224 | 36.2% | 7 |
| MoE 计算 | 8.023 | 31.5% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.935 | 19.4% | 7 |
| GEMM | 2.912 | 11.4% | 28 |
| Elementwise / Norm | 0.371 | 1.5% | 21 |
| **合计** | **25.465** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00142393` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00566546` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**31**
- **全局 batch**(DP=1 × per-DP):**31**

### 在 max_bs=31 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.739 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.11 |
| **tokens/s/gpu(单卡吞吐)** | **623.3** |
| tokens/s(整集群 / 单 decode worker) | 4986.0 |
| seq/s(请求速率) | 25.055 |
| seq/s/gpu | 3.1320 |

### 在 max_bs=31 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 4.26 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.57** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=31 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=31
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
| 单 decode step 延时(= TPOT) | **49.739 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.741 ms |
| TPOT(decode 平均每 token) | 49.739 ms |
| tokens/s/gpu | 623.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 21.263 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.924 ms |
| MFU(Σ sol_math / 每步实测) | 42.75% |
| MBU(Σ sol_mem / 每步实测)  | 50.11% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 4.26 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.57** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 20.348 | 40.9% | 8 |
| Attention | 19.731 | 39.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.955 | 14.0% | 8 |
| GEMM | 2.307 | 4.6% | 32 |
| Elementwise / Norm | 0.400 | 0.8% | 24 |
| **合计** | **49.741** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0270071` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0980938` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0232611` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **80.893 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 80.896 ms |
| TPOT(decode 平均每 token) | 80.893 ms |
| tokens/s/gpu | 12.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.422 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 55.175 ms |
| MFU(Σ sol_math / 每步实测) | 4.23% |
| MBU(Σ sol_mem / 每步实测)  | 68.21% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **90.45** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 35.763 | 44.2% | 7 |
| MoE 计算 | 31.108 | 38.5% | 7 |
| GEMM | 7.782 | 9.6% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.868 | 7.3% | 7 |
| Elementwise / Norm | 0.375 | 0.5% | 21 |
| **合计** | **80.896** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00549289` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0215281` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **70.296 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 70.299 ms |
| TPOT(decode 平均每 token) | 70.296 ms |
| tokens/s/gpu | 14.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.234 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 47.293 ms |
| MFU(Σ sol_math / 每步实测) | 4.60% |
| MBU(Σ sol_mem / 每步实测)  | 67.27% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **90.45** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 30.654 | 43.6% | 7 |
| MoE 计算 | 26.664 | 37.9% | 7 |
| GEMM | 6.845 | 9.7% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.762 | 8.2% | 7 |
| Elementwise / Norm | 0.374 | 0.5% | 21 |
| **合计** | **70.299** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**58**
- **全局 batch**(DP=1 × per-DP):**58**

### 在 max_bs=58 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.740 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.11 |
| **tokens/s/gpu(单卡吞吐)** | **1166.1** |
| tokens/s(整集群 / 单 decode worker) | 74628.7 |
| seq/s(请求速率) | 375.019 |
| seq/s/gpu | 5.8600 |

### 在 max_bs=58 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 7.97 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **22.00** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=58 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=58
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
| 单 decode step 延时(= TPOT) | **49.740 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.742 ms |
| TPOT(decode 平均每 token) | 49.740 ms |
| tokens/s/gpu | 1166.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 28.629 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.266 ms |
| MFU(Σ sol_math / 每步实测) | 57.55% |
| MBU(Σ sol_mem / 每步实测)  | 56.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 7.97 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **22.00** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.877 | 70.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.460 | 17.0% | 8 |
| MoE 计算 | 3.318 | 6.7% | 8 |
| GEMM | 2.589 | 5.2% | 32 |
| Elementwise / Norm | 0.498 | 1.0% | 24 |
| **合计** | **49.742** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.100917` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.292843` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0880873` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **70.296 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 70.299 ms |
| TPOT(decode 平均每 token) | 70.296 ms |
| tokens/s/gpu | 14.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.234 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 47.293 ms |
| MFU(Σ sol_math / 每步实测) | 4.60% |
| MBU(Σ sol_mem / 每步实测)  | 67.27% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **90.45** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 30.654 | 43.6% | 7 |
| MoE 计算 | 26.664 | 37.9% | 7 |
| GEMM | 6.845 | 9.7% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.762 | 8.2% | 7 |
| Elementwise / Norm | 0.374 | 0.5% | 21 |
| **合计** | **70.299** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**100**
- **全局 batch**(DP=1 × per-DP):**100**

### 在 max_bs=100 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.996 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **2000.1** |
| tokens/s(整集群 / 单 decode worker) | 128009.3 |
| seq/s(请求速率) | 643.263 |
| seq/s/gpu | 10.0510 |

### 在 max_bs=100 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 13.74 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **27.78** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=100 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=100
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
| 单 decode step 延时(= TPOT) | **49.996 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.999 ms |
| TPOT(decode 平均每 token) | 49.996 ms |
| tokens/s/gpu | 2000.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 28.913 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.102 ms |
| MFU(Σ sol_math / 每步实测) | 57.83% |
| MBU(Σ sol_mem / 每步实测)  | 56.21% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 13.74 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **27.78** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36.063 | 72.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.966 | 15.9% | 8 |
| MoE 计算 | 3.237 | 6.5% | 8 |
| GEMM | 2.207 | 4.4% | 32 |
| Elementwise / Norm | 0.526 | 1.1% | 24 |
| **合计** | **49.999** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.119546` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.33017` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.104703` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **34.322 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 34.324 ms |
| TPOT(decode 平均每 token) | 34.322 ms |
| tokens/s/gpu | 29.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.944 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 20.155 ms |
| MFU(Σ sol_math / 每步实测) | 8.58% |
| MBU(Σ sol_mem / 每步实测)  | 58.72% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 0.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **53.57** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17.166 | 50.0% | 7 |
| MoE 计算 | 8.399 | 24.5% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.394 | 15.7% | 7 |
| GEMM | 2.992 | 8.7% | 28 |
| Elementwise / Norm | 0.372 | 1.1% | 21 |
| **合计** | **34.324** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00264603` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0104801` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0022691` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**99**
- **全局 batch**(DP=1 × per-DP):**99**

### 在 max_bs=99 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.926 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.03 |
| **tokens/s/gpu(单卡吞吐)** | **1982.9** |
| tokens/s(整集群 / 单 decode worker) | 126907.0 |
| seq/s(请求速率) | 637.723 |
| seq/s/gpu | 9.9640 |

### 在 max_bs=99 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 13.61 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **27.64** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=99 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=99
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
| 单 decode step 延时(= TPOT) | **49.926 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.929 ms |
| TPOT(decode 平均每 token) | 49.926 ms |
| tokens/s/gpu | 1982.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 30.710 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 27.908 ms |
| MFU(Σ sol_math / 每步实测) | 61.51% |
| MBU(Σ sol_mem / 每步实测)  | 55.90% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 13.61 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **27.64** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 35.791 | 71.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.936 | 15.9% | 8 |
| MoE 计算 | 3.472 | 7.0% | 8 |
| GEMM | 2.206 | 4.4% | 32 |
| Elementwise / Norm | 0.524 | 1.0% | 24 |
| **合计** | **49.929** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.118528` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.328223` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.103792` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**261**
- **全局 batch**(DP=1 × per-DP):**261**

### 在 max_bs=261 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.932 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.03 |
| **tokens/s/gpu(单卡吞吐)** | **5227.1** |
| tokens/s(整集群 / 单 decode worker) | 334531.8 |
| seq/s(请求速率) | 1681.064 |
| seq/s/gpu | 26.2670 |

### 在 max_bs=261 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 35.87 |
| 激活 activations | 0.24 |
| NCCL / 其他       | 4.20 |
| **合计**          | **50.04** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=261 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=261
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
| 单 decode step 延时(= TPOT) | **49.932 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.935 ms |
| TPOT(decode 平均每 token) | 49.932 ms |
| tokens/s/gpu | 5227.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 16.821 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 25.221 ms |
| MFU(Σ sol_math / 每步实测) | 33.69% |
| MBU(Σ sol_mem / 每步实测)  | 50.51% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 35.87 |
| 激活 activations  | 0.24 |
| NCCL / 其他        | 4.20 |
| **合计**           | **50.04** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 33.972 | 68.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12.041 | 24.1% | 8 |
| MoE 计算 | 1.707 | 3.4% | 8 |
| GEMM | 1.673 | 3.4% | 32 |
| Elementwise / Norm | 0.543 | 1.1% | 24 |
| **合计** | **49.935** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.130477` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.350441` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.114505` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b200_sxm | h20_96gb | gb200 | b300_sxm | h800_sxm | h200_sxm | h100_sxm | gb300 | rtx_pro_5000 | ascend_950pr | l20 | mi308x | rtx_pro_6000 | mi355x | rtx4090_48gb | ppu_m890p | ppu_m890l | rtx4090 | ppu_m530 | rtx5090 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 180 GiB | 96 GiB | 185 GiB | 288 GiB | 80 GiB | 141 GiB | 80 GiB | 278 GiB | 72 GiB | 128 GiB | 48 GiB | 192 GiB | 96 GiB | 288 GiB | 48 GiB | 144 GiB | 96 GiB | 24 GiB | 64 GiB | 32 GiB | b200_sxm=1.28×, h20_96gb=0.68×, gb200=1.31×, b300_sxm=2.04×, h800_sxm=0.57×, h200_sxm=1.00×, h100_sxm=0.57×, gb300=1.97×, rtx_pro_5000=0.51×, ascend_950pr=0.91×, l20=0.34×, mi308x=1.36×, rtx_pro_6000=0.68×, mi355x=2.04×, rtx4090_48gb=0.34×, ppu_m890p=1.02×, ppu_m890l=0.68×, rtx4090=0.17×, ppu_m530=0.45×, rtx5090=0.23× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 4.8 TB/s | 3.4 TB/s | 8.0 TB/s | 1.3 TB/s | 1.6 TB/s | 0.9 TB/s | 5.3 TB/s | 1.6 TB/s | 8.0 TB/s | 1.0 TB/s | 3.4 TB/s | 3.4 TB/s | 1.0 TB/s | 2.4 TB/s | 1.8 TB/s | b200_sxm=1.95×, h20_96gb=1.00×, gb200=1.95×, b300_sxm=1.95×, h800_sxm=0.82×, h200_sxm=1.17×, h100_sxm=0.82×, gb300=1.95×, rtx_pro_5000=0.33×, ascend_950pr=0.39×, l20=0.21×, mi308x=1.29×, rtx_pro_6000=0.39×, mi355x=1.95×, rtx4090_48gb=0.25×, ppu_m890p=0.83×, ppu_m890l=0.83×, rtx4090=0.25×, ppu_m530=0.59×, rtx5090=0.44× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 989 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 274 TFLOPS | 425 TFLOPS | 239 TFLOPS | 203 TFLOPS | 468 TFLOPS | 2517 TFLOPS | 330 TFLOPS | 415 TFLOPS | 383 TFLOPS | 330 TFLOPS | 246 TFLOPS | 419 TFLOPS | b200_sxm=15.20×, h20_96gb=1.00×, gb200=16.89×, b300_sxm=15.20×, h800_sxm=6.68×, h200_sxm=6.68×, h100_sxm=6.68×, gb300=16.89×, rtx_pro_5000=1.85×, ascend_950pr=2.87×, l20=1.61×, mi308x=1.37×, rtx_pro_6000=3.16×, mi355x=17.00×, rtx4090_48gb=2.23×, ppu_m890p=2.80×, ppu_m890l=2.59×, rtx4090=2.23×, ppu_m530=1.66×, rtx5090=2.83× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 1979 TFLOPS | 1978 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 549 TFLOPS | 800 TFLOPS | 478 TFLOPS | 406 TFLOPS | 1000 TFLOPS | 5033 TFLOPS | 661 TFLOPS | 830 TFLOPS | 766 TFLOPS | 661 TFLOPS | 491 TFLOPS | 838 TFLOPS | b200_sxm=15.20×, h20_96gb=1.00×, gb200=16.89×, b300_sxm=15.20×, h800_sxm=6.69×, h200_sxm=6.68×, h100_sxm=6.68×, gb300=16.89×, rtx_pro_5000=1.85×, ascend_950pr=2.70×, l20=1.61×, mi308x=1.37×, rtx_pro_6000=3.38×, mi355x=17.00×, rtx4090_48gb=2.23×, ppu_m890p=2.80×, ppu_m890l=2.59×, rtx4090=2.23×, ppu_m530=1.66×, rtx5090=2.83× |
| FP4 TFLOPS | — | 9000 TFLOPS | — | 10000 TFLOPS | 13125 TFLOPS | — | — | — | 15000 TFLOPS | 1098 TFLOPS | 1600 TFLOPS | — | — | 2000 TFLOPS | 10066 TFLOPS | — | 1660 TFLOPS | 1532 TFLOPS | — | 982 TFLOPS | 1678 TFLOPS | b200_sxm=—, h20_96gb=—, gb200=—, b300_sxm=—, h800_sxm=—, h200_sxm=—, h100_sxm=—, gb300=—, rtx_pro_5000=—, ascend_950pr=—, l20=—, mi308x=—, rtx_pro_6000=—, mi355x=—, rtx4090_48gb=—, ppu_m890p=—, ppu_m890l=—, rtx4090=—, ppu_m530=—, rtx5090=— |
| TDP | 400 W | 1000 W | 500 W | 1200 W | 1400 W | 700 W | 700 W | 700 W | 1400 W | 250 W | 600 W | 275 W | 650 W | 600 W | 750 W | 450 W | 1000 W | 850 W | 450 W | 450 W | 575 W | b200_sxm=2.50×, h20_96gb=1.25×, gb200=3.00×, b300_sxm=3.50×, h800_sxm=1.75×, h200_sxm=1.75×, h100_sxm=1.75×, gb300=3.50×, rtx_pro_5000=0.62×, ascend_950pr=1.50×, l20=0.69×, mi308x=1.62×, rtx_pro_6000=1.50×, mi355x=1.88×, rtx4090_48gb=1.12×, ppu_m890p=2.50×, ppu_m890l=2.12×, rtx4090=1.12×, ppu_m530=1.12×, rtx5090=1.44× |
| SM 架构版本 | 90 | 100 | 90 | 100 | 103 | 90 | 90 | 90 | 103 | 100 | 0 | 89 | 0 | 100 | 0 | 89 | 0 | 0 | 89 | 0 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 64 | 64 | 8 | 64 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 200 GB/s | 450 GB/s | 450 GB/s | 900 GB/s | 48 GB/s | 150 GB/s | 25 GB/s | 448 GB/s | 48 GB/s | 538 GB/s | 28 GB/s | 800 GB/s | 800 GB/s | 28 GB/s | 400 GB/s | 48 GB/s | b200_sxm=2.00×, h20_96gb=1.00×, gb200=2.00×, b300_sxm=2.00×, h800_sxm=0.44×, h200_sxm=1.00×, h100_sxm=1.00×, gb300=2.00×, rtx_pro_5000=0.11×, ascend_950pr=0.33×, l20=0.06×, mi308x=1.00×, rtx_pro_6000=0.11×, mi355x=1.19×, rtx4090_48gb=0.06×, ppu_m890p=1.78×, ppu_m890l=1.78×, rtx4090=0.06×, ppu_m530=0.89×, rtx5090=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 800 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | b200_sxm=2.00×, h20_96gb=1.00×, gb200=18.00×, b300_sxm=2.00×, h800_sxm=1.00×, h200_sxm=1.00×, h100_sxm=1.00×, gb300=18.00×, rtx_pro_5000=1.00×, ascend_950pr=1.00×, l20=1.00×, mi308x=1.00×, rtx_pro_6000=1.00×, mi355x=1.00×, rtx4090_48gb=1.00×, ppu_m890p=16.00×, ppu_m890l=16.00×, rtx4090=1.00×, ppu_m530=8.00×, rtx5090=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | fullmesh | pcie | fullmesh | pcie | fullmesh | pcie | icn_switch | icn_switch | pcie | icn_switch | pcie | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 128 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | b200_sxm=2.00×, h20_96gb=1.00×, gb200=1.00×, b300_sxm=2.00×, h800_sxm=1.00×, h200_sxm=1.00×, h100_sxm=1.00×, gb300=1.00×, rtx_pro_5000=1.00×, ascend_950pr=1.00×, l20=0.50×, mi308x=1.00×, rtx_pro_6000=1.00×, mi355x=1.00×, rtx4090_48gb=0.50×, ppu_m890p=2.00×, ppu_m890l=2.00×, rtx4090=0.50×, ppu_m530=2.00×, rtx5090=1.00× |

## 端到端对比

| 指标 | h20 | b200_sxm | h20_96gb | gb200 | b300_sxm | h800_sxm | h200_sxm | h100_sxm | gb300 | rtx_pro_5000 | ascend_950pr | l20 | mi308x | rtx_pro_6000 | mi355x | rtx4090_48gb | ppu_m890p | ppu_m890l | rtx4090 | ppu_m530 | rtx5090 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **3** | **37** | **3** | **44** | **37** | **1** | **9** | **1** | **44** | **1** | **1** | **1** | **5** | **1** | **36** | **1** | **15** | **15** | **1** | **9** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 24 | 296 | 24 | 2816 | 296 | 8 | 72 | 8 | 2816 | 8 | 4 | 8 | 40 | 8 | 288 | 8 | 960 | 960 | 8 | 576 | 8 | — |
| 单 decode step 延时(= TPOT) | 44.083 ms | 49.535 ms | 44.083 ms | 49.162 ms | 49.535 ms | 27.211 ms | 49.091 ms | 27.142 ms | 49.162 ms | 47.781 ms | 40.939 ms | 87.400 ms | 48.089 ms | 41.318 ms | 49.707 ms | 75.873 ms | 48.162 ms | 48.162 ms | 75.873 ms | 48.597 ms | 37.445 ms | b200_sxm=1.12×, h20_96gb=1.00×, gb200=1.12×, b300_sxm=1.12×, h800_sxm=0.62×, h200_sxm=1.11×, h100_sxm=0.62×, gb300=1.12×, rtx_pro_5000=1.08×, ascend_950pr=0.93×, l20=1.98×, mi308x=1.09×, rtx_pro_6000=0.94×, mi355x=1.13×, rtx4090_48gb=1.72×, ppu_m890p=1.09×, ppu_m890l=1.09×, rtx4090=1.72×, ppu_m530=1.10×, rtx5090=0.85×  (越低越好) |
| tokens/s/gpu | 68.054 | 746.954 | 68.054 | 894.996 | 746.954 | 36.750 | 183.332 | 36.843 | 894.996 | 20.929 | 24.427 | 11.442 | 103.974 | 24.203 | 724.240 | 13.180 | 311.446 | 311.446 | 13.180 | 185.197 | 26.706 | b200_sxm=10.98×, h20_96gb=1.00×, gb200=13.15×, b300_sxm=10.98×, h800_sxm=0.54×, h200_sxm=2.69×, h100_sxm=0.54×, gb300=13.15×, rtx_pro_5000=0.31×, ascend_950pr=0.36×, l20=0.17×, mi308x=1.53×, rtx_pro_6000=0.36×, mi355x=10.64×, rtx4090_48gb=0.19×, ppu_m890p=4.58×, ppu_m890l=4.58×, rtx4090=0.19×, ppu_m530=2.72×, rtx5090=0.39×  (越高越好) |
| Σ sol_math(SDK 口径) | 14.526 ms | 12.472 ms | 14.526 ms | 13.237 ms | 12.405 ms | 3.101 ms | 8.076 ms | 3.066 ms | 13.161 ms | 4.811 ms | 3.905 ms | 5.412 ms | 17.193 ms | 3.933 ms | 11.729 ms | 4.676 ms | 23.606 ms | 25.355 ms | 4.676 ms | 23.908 ms | 4.080 ms | b200_sxm=0.86×, h20_96gb=1.00×, gb200=0.91×, b300_sxm=0.85×, h800_sxm=0.21×, h200_sxm=0.56×, h100_sxm=0.21×, gb300=0.91×, rtx_pro_5000=0.33×, ascend_950pr=0.27×, l20=0.37×, mi308x=1.18×, rtx_pro_6000=0.27×, mi355x=0.81×, rtx4090_48gb=0.32×, ppu_m890p=1.63×, ppu_m890l=1.75×, rtx4090=0.32×, ppu_m530=1.65×, rtx5090=0.28×  (越低越好) |
| Σ sol_mem(SDK 口径) | 25.314 ms | 30.237 ms | 25.314 ms | 28.969 ms | 30.237 ms | 15.405 ms | 31.851 ms | 15.405 ms | 28.969 ms | 29.921 ms | 25.134 ms | 59.730 ms | 25.374 ms | 25.181 ms | 29.663 ms | 51.197 ms | 28.970 ms | 28.970 ms | 51.197 ms | 29.554 ms | 22.342 ms | b200_sxm=1.19×, h20_96gb=1.00×, gb200=1.14×, b300_sxm=1.19×, h800_sxm=0.61×, h200_sxm=1.26×, h100_sxm=0.61×, gb300=1.14×, rtx_pro_5000=1.18×, ascend_950pr=0.99×, l20=2.36×, mi308x=1.00×, rtx_pro_6000=0.99×, mi355x=1.17×, rtx4090_48gb=2.02×, ppu_m890p=1.14×, ppu_m890l=1.14×, rtx4090=2.02×, ppu_m530=1.17×, rtx5090=0.88×  (越低越好) |
| MFU | 32.95 % | 25.18 % | 32.95 % | 26.93 % | 25.04 % | 11.39 % | 16.45 % | 11.30 % | 26.77 % | 10.07 % | 9.54 % | 6.19 % | 35.75 % | 9.52 % | 23.60 % | 6.16 % | 49.01 % | 52.64 % | 6.16 % | 49.20 % | 10.89 % | b200_sxm=0.76×, h20_96gb=1.00×, gb200=0.82×, b300_sxm=0.76×, h800_sxm=0.35×, h200_sxm=0.50×, h100_sxm=0.34×, gb300=0.81×, rtx_pro_5000=0.31×, ascend_950pr=0.29×, l20=0.19×, mi308x=1.09×, rtx_pro_6000=0.29×, mi355x=0.72×, rtx4090_48gb=0.19×, ppu_m890p=1.49×, ppu_m890l=1.60×, rtx4090=0.19×, ppu_m530=1.49×, rtx5090=0.33×  (越高越好) |
| MBU | 57.42 % | 61.04 % | 57.42 % | 58.92 % | 61.04 % | 56.61 % | 64.88 % | 56.76 % | 58.92 % | 62.62 % | 61.39 % | 68.34 % | 52.76 % | 60.94 % | 59.68 % | 67.47 % | 60.15 % | 60.15 % | 67.47 % | 60.81 % | 59.66 % | b200_sxm=1.06×, h20_96gb=1.00×, gb200=1.03×, b300_sxm=1.06×, h800_sxm=0.99×, h200_sxm=1.13×, h100_sxm=0.99×, gb300=1.03×, rtx_pro_5000=1.09×, ascend_950pr=1.07×, l20=1.19×, mi308x=0.92×, rtx_pro_6000=1.06×, mi355x=1.04×, rtx4090_48gb=1.18×, ppu_m890p=1.05×, ppu_m890l=1.05×, rtx4090=1.18×, ppu_m530=1.06×, rtx5090=1.04×  (越高越好) |
| 显存合计 / 容量 | 93.5 / 141 GiB (✅) | 92.4 / 180 GiB (✅) | 93.5 / 96 GiB (✅) | 60.4 / 185 GiB (✅) | 92.4 / 288 GiB (✅) | 91.4 / 80 GiB (❌ OOM) | 99.8 / 141 GiB (✅) | 91.4 / 80 GiB (❌ OOM) | 60.4 / 278 GiB (✅) | 54.5 / 72 GiB (✅) | 99.5 / 128 GiB (✅) | 91.4 / 48 GiB (❌ OOM) | 95.6 / 192 GiB (✅) | 54.5 / 96 GiB (✅) | 91.4 / 288 GiB (✅) | 91.4 / 48 GiB (❌ OOM) | 29.8 / 144 GiB (✅) | 29.8 / 96 GiB (✅) | 91.4 / 24 GiB (❌ OOM) | 23.5 / 64 GiB (✅) | 54.5 / 32 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | h20 | b200_sxm | h20_96gb | gb200 | b300_sxm | h800_sxm | h200_sxm | h100_sxm | gb300 | rtx_pro_5000 | ascend_950pr | l20 | mi308x | rtx_pro_6000 | mi355x | rtx4090_48gb | ppu_m890p | ppu_m890l | rtx4090 | ppu_m530 | rtx5090 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | max_bs=3  TPOT=44.08ms  tok/s/gpu=68.1 | — | — | max_bs=37  TPOT=49.53ms  tok/s/gpu=747.0 | max_bs=3  TPOT=44.08ms  tok/s/gpu=68.1 | max_bs=44  TPOT=49.16ms  tok/s/gpu=895.0 | max_bs=37  TPOT=49.53ms  tok/s/gpu=747.0 | — | max_bs=9  TPOT=49.09ms  tok/s/gpu=183.3 | — | max_bs=44  TPOT=49.16ms  tok/s/gpu=895.0 | max_bs=1  TPOT=47.78ms  tok/s/gpu=20.9 | max_bs=1  TPOT=40.94ms  tok/s/gpu=24.4 | — | max_bs=5  TPOT=48.09ms  tok/s/gpu=104.0 | max_bs=1  TPOT=41.32ms  tok/s/gpu=24.2 | max_bs=36  TPOT=49.71ms  tok/s/gpu=724.2 | — | max_bs=15  TPOT=48.16ms  tok/s/gpu=311.4 | max_bs=15  TPOT=48.16ms  tok/s/gpu=311.4 | — | max_bs=9  TPOT=48.60ms  tok/s/gpu=185.2 | — |

## 大类耗时对比

| 算子大类 | h20 | b200_sxm | h20_96gb | gb200 | b300_sxm | h800_sxm | h200_sxm | h100_sxm | gb300 | rtx_pro_5000 | ascend_950pr | l20 | mi308x | rtx_pro_6000 | mi355x | rtx4090_48gb | ppu_m890p | ppu_m890l | rtx4090 | ppu_m530 | rtx5090 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 16.395 ms | 34.032 ms | 16.395 ms | 39.762 ms | 34.032 ms | 10.902 ms | 18.522 ms | 10.902 ms | 39.762 ms | 27.172 ms | 22.825 ms | 42.270 ms | 19.922 ms | 22.868 ms | 33.213 ms | 36.231 ms | 37.704 ms | 37.704 ms | 36.231 ms | 37.044 ms | 20.290 ms | +17.637 ms | 2.08× |
| MoE 计算 | 19.666 ms | 7.588 ms | 19.666 ms | 1.288 ms | 7.588 ms | 8.023 ms | 22.411 ms | 8.023 ms | 1.288 ms | 11.249 ms | 9.449 ms | 31.108 ms | 20.287 ms | 9.467 ms | 7.587 ms | 26.664 ms | 2.558 ms | 2.558 ms | 26.664 ms | 3.175 ms | 8.399 ms | -12.078 ms | 0.39× |
| GEMM | 2.604 ms | 1.626 ms | 2.604 ms | 1.628 ms | 1.626 ms | 2.912 ms | 2.406 ms | 2.912 ms | 1.628 ms | 3.593 ms | 3.213 ms | 7.782 ms | 2.292 ms | 3.217 ms | 1.626 ms | 6.845 ms | 2.165 ms | 2.165 ms | 6.845 ms | 2.554 ms | 2.992 ms | -0.978 ms | 0.62× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.045 ms | 5.895 ms | 5.045 ms | 6.087 ms | 5.895 ms | 5.003 ms | 5.374 ms | 4.935 ms | 6.087 ms | 5.394 ms | 5.080 ms | 5.868 ms | 5.215 ms | 5.394 ms | 6.888 ms | 5.762 ms | 5.343 ms | 5.343 ms | 5.762 ms | 5.436 ms | 5.394 ms | +0.850 ms | 1.17× |
| Elementwise / Norm | 0.373 ms | 0.394 ms | 0.373 ms | 0.398 ms | 0.394 ms | 0.371 ms | 0.379 ms | 0.371 ms | 0.398 ms | 0.373 ms | 0.372 ms | 0.375 ms | 0.374 ms | 0.372 ms | 0.393 ms | 0.374 ms | 0.393 ms | 0.393 ms | 0.374 ms | 0.389 ms | 0.372 ms | +0.021 ms | 1.06× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **68.1**,`b200_sxm` = **747.0**,后者高 **10.98×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| MoE 计算 | 19.666  (44.6%) | 7.588  (15.3%) |
| Attention | 16.395  (37.2%) | 34.032  (68.7%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.045  (11.4%) | 5.895  (11.9%) |
| GEMM | 2.604  (5.9%) | 1.626  (3.3%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **19.67 ms**,占 45%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`b200_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 10.08 ms(省 9.59 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **16.39 ms**,占 37%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 1.08 ms(省 15.32 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **5.04 ms**,占 11%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 0.33 ms(省 4.71 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**3**
- **全局 batch**(DP=1 × per-DP):**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 44.083 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.68 |
| **tokens/s/gpu(单卡吞吐)** | **68.1** |
| tokens/s(整集群 / 单 decode worker) | 544.4 |
| seq/s(请求速率) | 2.736 |
| seq/s/gpu | 0.3420 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 3.16 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **93.47** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=3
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
| 单 decode step 延时(= TPOT) | **44.083 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 44.083 ms |
| TPOT(decode 平均每 token) | 44.083 ms |
| tokens/s/gpu | 68.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 14.526 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 25.314 ms |
| MFU(Σ sol_math / 每步实测) | 32.95% |
| MBU(Σ sol_mem / 每步实测)  | 57.42% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 3.16 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **93.47** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 19.666 | 44.6% | 8 |
| Attention | 16.395 | 37.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.045 | 11.4% | 8 |
| GEMM | 2.604 | 5.9% | 32 |
| Elementwise / Norm | 0.373 | 0.8% | 24 |
| **合计** | **44.083** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00348137` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.013746` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00298589` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**37**
- **全局 batch**(DP=1 × per-DP):**37**

### 在 max_bs=37 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.535 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.19 |
| **tokens/s/gpu(单卡吞吐)** | **747.0** |
| tokens/s(整集群 / 单 decode worker) | 5975.6 |
| seq/s(请求速率) | 30.028 |
| seq/s/gpu | 3.7540 |

### 在 max_bs=37 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 38.99 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **92.42** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=37 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=37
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
| 单 decode step 延时(= TPOT) | **49.535 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.535 ms |
| TPOT(decode 平均每 token) | 49.535 ms |
| tokens/s/gpu | 747.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12.472 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.237 ms |
| MFU(Σ sol_math / 每步实测) | 25.18% |
| MBU(Σ sol_mem / 每步实测)  | 61.04% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 38.99 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **92.42** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.032 | 68.7% | 8 |
| MoE 计算 | 7.588 | 15.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.895 | 11.9% | 8 |
| GEMM | 1.626 | 3.3% | 32 |
| Elementwise / Norm | 0.394 | 0.8% | 24 |
| **合计** | **49.535** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0215072` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0796081` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0185058` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**3**
- **全局 batch**(DP=1 × per-DP):**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 44.083 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.68 |
| **tokens/s/gpu(单卡吞吐)** | **68.1** |
| tokens/s(整集群 / 单 decode worker) | 544.4 |
| seq/s(请求速率) | 2.736 |
| seq/s/gpu | 0.3420 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 3.16 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **93.47** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=3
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
| 单 decode step 延时(= TPOT) | **44.083 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 44.083 ms |
| TPOT(decode 平均每 token) | 44.083 ms |
| tokens/s/gpu | 68.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 14.526 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 25.314 ms |
| MFU(Σ sol_math / 每步实测) | 32.95% |
| MBU(Σ sol_mem / 每步实测)  | 57.42% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 3.16 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **93.47** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 19.666 | 44.6% | 8 |
| Attention | 16.395 | 37.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.045 | 11.4% | 8 |
| GEMM | 2.604 | 5.9% | 32 |
| Elementwise / Norm | 0.373 | 0.8% | 24 |
| **合计** | **44.083** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00348137` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.013746` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00298589` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**44**
- **全局 batch**(DP=1 × per-DP):**44**

### 在 max_bs=44 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.162 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.34 |
| **tokens/s/gpu(单卡吞吐)** | **895.0** |
| tokens/s(整集群 / 单 decode worker) | 57279.7 |
| seq/s(请求速率) | 287.838 |
| seq/s/gpu | 4.4970 |

### 在 max_bs=44 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 46.36 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **60.39** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=44 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=44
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
| 单 decode step 延时(= TPOT) | **49.162 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.163 ms |
| TPOT(decode 平均每 token) | 49.162 ms |
| tokens/s/gpu | 895.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 13.237 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.969 ms |
| MFU(Σ sol_math / 每步实测) | 26.93% |
| MBU(Σ sol_mem / 每步实测)  | 58.92% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 46.36 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **60.39** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 39.762 | 80.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.087 | 12.4% | 8 |
| GEMM | 1.628 | 3.3% | 32 |
| MoE 计算 | 1.288 | 2.6% | 8 |
| Elementwise / Norm | 0.398 | 0.8% | 24 |
| **合计** | **49.163** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0254467` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0929198` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.021911` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**37**
- **全局 batch**(DP=1 × per-DP):**37**

### 在 max_bs=37 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.535 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.19 |
| **tokens/s/gpu(单卡吞吐)** | **747.0** |
| tokens/s(整集群 / 单 decode worker) | 5975.6 |
| seq/s(请求速率) | 30.028 |
| seq/s/gpu | 3.7540 |

### 在 max_bs=37 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 38.99 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **92.42** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=37 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=37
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
| 单 decode step 延时(= TPOT) | **49.535 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.535 ms |
| TPOT(decode 平均每 token) | 49.535 ms |
| tokens/s/gpu | 747.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12.405 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.237 ms |
| MFU(Σ sol_math / 每步实测) | 25.04% |
| MBU(Σ sol_mem / 每步实测)  | 61.04% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 38.99 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **92.42** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.032 | 68.7% | 8 |
| MoE 计算 | 7.588 | 15.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.895 | 11.9% | 8 |
| GEMM | 1.626 | 3.3% | 32 |
| Elementwise / Norm | 0.394 | 0.8% | 24 |
| **合计** | **49.535** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0215072` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0796081` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0185058` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **27.211 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 27.211 ms |
| TPOT(decode 平均每 token) | 27.211 ms |
| tokens/s/gpu | 36.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.101 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.405 ms |
| MFU(Σ sol_math / 每步实测) | 11.39% |
| MBU(Σ sol_mem / 每步实测)  | 56.61% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **91.37** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 10.902 | 40.1% | 7 |
| MoE 计算 | 8.023 | 29.5% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.003 | 18.4% | 7 |
| GEMM | 2.912 | 10.7% | 28 |
| Elementwise / Norm | 0.371 | 1.4% | 21 |
| **合计** | **27.211** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00142393` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00566546` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**9**
- **全局 batch**(DP=1 × per-DP):**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.091 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.37 |
| **tokens/s/gpu(单卡吞吐)** | **183.3** |
| tokens/s(整集群 / 单 decode worker) | 1466.7 |
| seq/s(请求速率) | 7.370 |
| seq/s/gpu | 0.9210 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 9.48 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **99.79** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=9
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
| 单 decode step 延时(= TPOT) | **49.091 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.091 ms |
| TPOT(decode 平均每 token) | 49.091 ms |
| tokens/s/gpu | 183.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8.076 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.851 ms |
| MFU(Σ sol_math / 每步实测) | 16.45% |
| MBU(Σ sol_mem / 每步实测)  | 64.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 9.48 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **99.79** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 22.411 | 45.7% | 8 |
| Attention | 18.522 | 37.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.374 | 10.9% | 8 |
| GEMM | 2.406 | 4.9% | 32 |
| Elementwise / Norm | 0.379 | 0.8% | 24 |
| **合计** | **49.091** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00886076` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0343032` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00760697` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **27.142 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 27.143 ms |
| TPOT(decode 平均每 token) | 27.142 ms |
| tokens/s/gpu | 36.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.066 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.405 ms |
| MFU(Σ sol_math / 每步实测) | 11.30% |
| MBU(Σ sol_mem / 每步实测)  | 56.76% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **91.37** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 10.902 | 40.2% | 7 |
| MoE 计算 | 8.023 | 29.6% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.935 | 18.2% | 7 |
| GEMM | 2.912 | 10.7% | 28 |
| Elementwise / Norm | 0.371 | 1.4% | 21 |
| **合计** | **27.143** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00142393` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00566546` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**44**
- **全局 batch**(DP=1 × per-DP):**44**

### 在 max_bs=44 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.162 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.34 |
| **tokens/s/gpu(单卡吞吐)** | **895.0** |
| tokens/s(整集群 / 单 decode worker) | 57279.7 |
| seq/s(请求速率) | 287.838 |
| seq/s/gpu | 4.4970 |

### 在 max_bs=44 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 46.36 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **60.39** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=44 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=44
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
| 单 decode step 延时(= TPOT) | **49.162 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.163 ms |
| TPOT(decode 平均每 token) | 49.162 ms |
| tokens/s/gpu | 895.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 13.161 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.969 ms |
| MFU(Σ sol_math / 每步实测) | 26.77% |
| MBU(Σ sol_mem / 每步实测)  | 58.92% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 46.36 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **60.39** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 39.762 | 80.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.087 | 12.4% | 8 |
| GEMM | 1.628 | 3.3% | 32 |
| MoE 计算 | 1.288 | 2.6% | 8 |
| Elementwise / Norm | 0.398 | 0.8% | 24 |
| **合计** | **49.163** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0254467` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0929198` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.021911` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.781 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.93 |
| **tokens/s/gpu(单卡吞吐)** | **20.9** |
| tokens/s(整集群 / 单 decode worker) | 167.4 |
| seq/s(请求速率) | 0.841 |
| seq/s/gpu | 0.1050 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 1.05 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **54.49** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **47.781 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.781 ms |
| TPOT(decode 平均每 token) | 47.781 ms |
| tokens/s/gpu | 20.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.811 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.921 ms |
| MFU(Σ sol_math / 每步实测) | 10.07% |
| MBU(Σ sol_mem / 每步实测)  | 62.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **54.49** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.172 | 56.9% | 8 |
| MoE 计算 | 11.249 | 23.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.394 | 11.3% | 8 |
| GEMM | 3.593 | 7.5% | 32 |
| Elementwise / Norm | 0.373 | 0.8% | 24 |
| **合计** | **47.781** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00353982` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0139738` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00303605` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 40.939 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.43 |
| **tokens/s/gpu(单卡吞吐)** | **24.4** |
| tokens/s(整集群 / 单 decode worker) | 97.7 |
| seq/s(请求速率) | 0.491 |
| seq/s/gpu | 0.1230 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 94.17 |
| KV cache         | 1.05 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **99.53** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **40.939 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.939 ms |
| TPOT(decode 平均每 token) | 40.939 ms |
| tokens/s/gpu | 24.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.905 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 25.134 ms |
| MFU(Σ sol_math / 每步实测) | 9.54% |
| MBU(Σ sol_mem / 每步实测)  | 61.39% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 94.17 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **99.53** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 22.825 | 55.8% | 8 |
| MoE 计算 | 9.449 | 23.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.080 | 12.4% | 8 |
| GEMM | 3.213 | 7.8% | 32 |
| Elementwise / Norm | 0.372 | 0.9% | 24 |
| **合计** | **40.939** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `4` |
| `domain_size` | `4` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00297556` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0117709` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00255183` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **87.400 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 87.403 ms |
| TPOT(decode 平均每 token) | 87.400 ms |
| tokens/s/gpu | 11.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.412 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 59.730 ms |
| MFU(Σ sol_math / 每步实测) | 6.19% |
| MBU(Σ sol_mem / 每步实测)  | 68.34% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **91.37** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 42.270 | 48.4% | 7 |
| MoE 计算 | 31.108 | 35.6% | 7 |
| GEMM | 7.782 | 8.9% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.868 | 6.7% | 7 |
| Elementwise / Norm | 0.375 | 0.4% | 21 |
| **合计** | **87.403** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00549289` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0215281` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**5**
- **全局 batch**(DP=1 × per-DP):**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.089 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.80 |
| **tokens/s/gpu(单卡吞吐)** | **104.0** |
| tokens/s(整集群 / 单 decode worker) | 831.8 |
| seq/s(请求速率) | 4.180 |
| seq/s/gpu | 0.5220 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 5.27 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.58** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=5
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
| 单 decode step 延时(= TPOT) | **48.089 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.089 ms |
| TPOT(decode 平均每 token) | 48.089 ms |
| tokens/s/gpu | 104.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 17.193 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 25.374 ms |
| MFU(Σ sol_math / 每步实测) | 35.75% |
| MBU(Σ sol_mem / 每步实测)  | 52.76% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 5.27 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.58** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 20.287 | 42.2% | 8 |
| Attention | 19.922 | 41.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.215 | 10.8% | 8 |
| GEMM | 2.292 | 4.8% | 32 |
| Elementwise / Norm | 0.374 | 0.8% | 24 |
| **合计** | **48.089** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00448291` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0176352` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00384558` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 41.318 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.20 |
| **tokens/s/gpu(单卡吞吐)** | **24.2** |
| tokens/s(整集群 / 单 decode worker) | 193.6 |
| seq/s(请求速率) | 0.973 |
| seq/s/gpu | 0.1220 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 1.05 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **54.49** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **41.318 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 41.318 ms |
| TPOT(decode 平均每 token) | 41.318 ms |
| tokens/s/gpu | 24.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.933 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 25.181 ms |
| MFU(Σ sol_math / 每步实测) | 9.52% |
| MBU(Σ sol_mem / 每步实测)  | 60.94% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **54.49** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 22.868 | 55.3% | 8 |
| MoE 计算 | 9.467 | 22.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.394 | 13.1% | 8 |
| GEMM | 3.217 | 7.8% | 32 |
| Elementwise / Norm | 0.372 | 0.9% | 24 |
| **合计** | **41.318** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00298113` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0117927` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00255661` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**36**
- **全局 batch**(DP=1 × per-DP):**36**

### 在 max_bs=36 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.707 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.12 |
| **tokens/s/gpu(单卡吞吐)** | **724.2** |
| tokens/s(整集群 / 单 decode worker) | 5793.9 |
| seq/s(请求速率) | 29.115 |
| seq/s/gpu | 3.6390 |

### 在 max_bs=36 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 37.93 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **91.37** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=36 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=36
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
| 单 decode step 延时(= TPOT) | **49.707 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.708 ms |
| TPOT(decode 平均每 token) | 49.707 ms |
| tokens/s/gpu | 724.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11.729 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.663 ms |
| MFU(Σ sol_math / 每步实测) | 23.60% |
| MBU(Σ sol_mem / 每步实测)  | 59.68% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 37.93 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **91.37** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 33.213 | 66.8% | 8 |
| MoE 计算 | 7.587 | 15.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.888 | 13.9% | 8 |
| GEMM | 1.626 | 3.3% | 32 |
| Elementwise / Norm | 0.393 | 0.8% | 24 |
| **合计** | **49.708** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0209411` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0776654` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0180169` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **75.873 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 75.876 ms |
| TPOT(decode 平均每 token) | 75.873 ms |
| tokens/s/gpu | 13.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.676 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 51.197 ms |
| MFU(Σ sol_math / 每步实测) | 6.16% |
| MBU(Σ sol_mem / 每步实测)  | 67.47% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **91.37** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36.231 | 47.8% | 7 |
| MoE 计算 | 26.664 | 35.1% | 7 |
| GEMM | 6.845 | 9.0% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.762 | 7.6% | 7 |
| Elementwise / Norm | 0.374 | 0.5% | 21 |
| **合计** | **75.876** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**15**
- **全局 batch**(DP=1 × per-DP):**15**

### 在 max_bs=15 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.162 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.76 |
| **tokens/s/gpu(单卡吞吐)** | **311.4** |
| tokens/s(整集群 / 单 decode worker) | 19932.5 |
| seq/s(请求速率) | 100.164 |
| seq/s/gpu | 1.5650 |

### 在 max_bs=15 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 15.81 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **29.84** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=15 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=15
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
| 单 decode step 延时(= TPOT) | **48.162 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.163 ms |
| TPOT(decode 平均每 token) | 48.162 ms |
| tokens/s/gpu | 311.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 23.606 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.970 ms |
| MFU(Σ sol_math / 每步实测) | 49.01% |
| MBU(Σ sol_mem / 每步实测)  | 60.15% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 15.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **29.84** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 37.704 | 78.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.343 | 11.1% | 8 |
| MoE 计算 | 2.558 | 5.3% | 8 |
| GEMM | 2.165 | 4.5% | 32 |
| Elementwise / Norm | 0.393 | 0.8% | 24 |
| **合计** | **48.163** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.020541` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0762878` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0176714` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**15**
- **全局 batch**(DP=1 × per-DP):**15**

### 在 max_bs=15 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.162 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.76 |
| **tokens/s/gpu(单卡吞吐)** | **311.4** |
| tokens/s(整集群 / 单 decode worker) | 19932.5 |
| seq/s(请求速率) | 100.164 |
| seq/s/gpu | 1.5650 |

### 在 max_bs=15 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 15.81 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **29.84** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=15 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=15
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
| 单 decode step 延时(= TPOT) | **48.162 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.163 ms |
| TPOT(decode 平均每 token) | 48.162 ms |
| tokens/s/gpu | 311.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 25.355 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.970 ms |
| MFU(Σ sol_math / 每步实测) | 52.64% |
| MBU(Σ sol_mem / 每步实测)  | 60.15% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 15.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **29.84** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 37.704 | 78.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.343 | 11.1% | 8 |
| MoE 计算 | 2.558 | 5.3% | 8 |
| GEMM | 2.165 | 4.5% | 32 |
| Elementwise / Norm | 0.393 | 0.8% | 24 |
| **合计** | **48.163** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.020541` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0762878` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0176714` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **75.873 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 75.876 ms |
| TPOT(decode 平均每 token) | 75.873 ms |
| tokens/s/gpu | 13.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.676 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 51.197 ms |
| MFU(Σ sol_math / 每步实测) | 6.16% |
| MBU(Σ sol_mem / 每步实测)  | 67.47% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **91.37** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36.231 | 47.8% | 7 |
| MoE 计算 | 26.664 | 35.1% | 7 |
| GEMM | 6.845 | 9.0% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.762 | 7.6% | 7 |
| Elementwise / Norm | 0.374 | 0.5% | 21 |
| **合计** | **75.876** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**9**
- **全局 batch**(DP=1 × per-DP):**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.597 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.58 |
| **tokens/s/gpu(单卡吞吐)** | **185.2** |
| tokens/s(整集群 / 单 decode worker) | 11852.6 |
| seq/s(请求速率) | 59.561 |
| seq/s/gpu | 0.9310 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 9.48 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **23.51** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=9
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
| 单 decode step 延时(= TPOT) | **48.597 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.597 ms |
| TPOT(decode 平均每 token) | 48.597 ms |
| tokens/s/gpu | 185.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 23.908 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.554 ms |
| MFU(Σ sol_math / 每步实测) | 49.20% |
| MBU(Σ sol_mem / 每步实测)  | 60.81% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 9.48 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **23.51** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 37.044 | 76.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.436 | 11.2% | 8 |
| MoE 计算 | 3.175 | 6.5% | 8 |
| GEMM | 2.554 | 5.3% | 32 |
| Elementwise / Norm | 0.389 | 0.8% | 24 |
| **合计** | **48.597** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0175274` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0657856` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0150706` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **37.445 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 37.447 ms |
| TPOT(decode 平均每 token) | 37.445 ms |
| tokens/s/gpu | 26.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.080 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.342 ms |
| MFU(Σ sol_math / 每步实测) | 10.89% |
| MBU(Σ sol_mem / 每步实测)  | 59.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 1.05 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **54.49** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 20.290 | 54.2% | 7 |
| MoE 计算 | 8.399 | 22.4% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.394 | 14.4% | 7 |
| GEMM | 2.992 | 8.0% | 28 |
| Elementwise / Norm | 0.372 | 1.0% | 21 |
| **合计** | **37.447** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00264603` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0104801` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0022691` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h20_96gb | ascend_950pr | gb300 | b200_sxm | mi355x | gb200 | h200_sxm | b300_sxm | mi308x | h800_sxm | h100_sxm | l20 | rtx4090 | rtx_pro_6000 | ppu_m530 | ppu_m890l | rtx4090_48gb | rtx_pro_5000 | ppu_m890p | rtx5090 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 128 GiB | 278 GiB | 180 GiB | 288 GiB | 185 GiB | 141 GiB | 288 GiB | 192 GiB | 80 GiB | 80 GiB | 48 GiB | 24 GiB | 96 GiB | 64 GiB | 96 GiB | 48 GiB | 72 GiB | 144 GiB | 32 GiB | h20_96gb=0.68×, ascend_950pr=0.91×, gb300=1.97×, b200_sxm=1.28×, mi355x=2.04×, gb200=1.31×, h200_sxm=1.00×, b300_sxm=2.04×, mi308x=1.36×, h800_sxm=0.57×, h100_sxm=0.57×, l20=0.34×, rtx4090=0.17×, rtx_pro_6000=0.68×, ppu_m530=0.45×, ppu_m890l=0.68×, rtx4090_48gb=0.34×, rtx_pro_5000=0.51×, ppu_m890p=1.02×, rtx5090=0.23× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 1.6 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 4.8 TB/s | 8.0 TB/s | 5.3 TB/s | 3.4 TB/s | 3.4 TB/s | 0.9 TB/s | 1.0 TB/s | 1.6 TB/s | 2.4 TB/s | 3.4 TB/s | 1.0 TB/s | 1.3 TB/s | 3.4 TB/s | 1.8 TB/s | h20_96gb=1.00×, ascend_950pr=0.39×, gb300=1.95×, b200_sxm=1.95×, mi355x=1.95×, gb200=1.95×, h200_sxm=1.17×, b300_sxm=1.95×, mi308x=1.29×, h800_sxm=0.82×, h100_sxm=0.82×, l20=0.21×, rtx4090=0.25×, rtx_pro_6000=0.39×, ppu_m530=0.59×, ppu_m890l=0.83×, rtx4090_48gb=0.25×, rtx_pro_5000=0.33×, ppu_m890p=0.83×, rtx5090=0.44× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 425 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 2517 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 203 TFLOPS | 989 TFLOPS | 989 TFLOPS | 239 TFLOPS | 330 TFLOPS | 468 TFLOPS | 246 TFLOPS | 383 TFLOPS | 330 TFLOPS | 274 TFLOPS | 415 TFLOPS | 419 TFLOPS | h20_96gb=1.00×, ascend_950pr=2.87×, gb300=16.89×, b200_sxm=15.20×, mi355x=17.00×, gb200=16.89×, h200_sxm=6.68×, b300_sxm=15.20×, mi308x=1.37×, h800_sxm=6.68×, h100_sxm=6.68×, l20=1.61×, rtx4090=2.23×, rtx_pro_6000=3.16×, ppu_m530=1.66×, ppu_m890l=2.59×, rtx4090_48gb=2.23×, rtx_pro_5000=1.85×, ppu_m890p=2.80×, rtx5090=2.83× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 800 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 5033 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 406 TFLOPS | 1979 TFLOPS | 1978 TFLOPS | 478 TFLOPS | 661 TFLOPS | 1000 TFLOPS | 491 TFLOPS | 766 TFLOPS | 661 TFLOPS | 549 TFLOPS | 830 TFLOPS | 838 TFLOPS | h20_96gb=1.00×, ascend_950pr=2.70×, gb300=16.89×, b200_sxm=15.20×, mi355x=17.00×, gb200=16.89×, h200_sxm=6.68×, b300_sxm=15.20×, mi308x=1.37×, h800_sxm=6.69×, h100_sxm=6.68×, l20=1.61×, rtx4090=2.23×, rtx_pro_6000=3.38×, ppu_m530=1.66×, ppu_m890l=2.59×, rtx4090_48gb=2.23×, rtx_pro_5000=1.85×, ppu_m890p=2.80×, rtx5090=2.83× |
| FP4 TFLOPS | — | — | 1600 TFLOPS | 15000 TFLOPS | 9000 TFLOPS | 10066 TFLOPS | 10000 TFLOPS | — | 13125 TFLOPS | — | — | — | — | — | 2000 TFLOPS | 982 TFLOPS | 1532 TFLOPS | — | 1098 TFLOPS | 1660 TFLOPS | 1678 TFLOPS | h20_96gb=—, ascend_950pr=—, gb300=—, b200_sxm=—, mi355x=—, gb200=—, h200_sxm=—, b300_sxm=—, mi308x=—, h800_sxm=—, h100_sxm=—, l20=—, rtx4090=—, rtx_pro_6000=—, ppu_m530=—, ppu_m890l=—, rtx4090_48gb=—, rtx_pro_5000=—, ppu_m890p=—, rtx5090=— |
| TDP | 400 W | 500 W | 600 W | 1400 W | 1000 W | 750 W | 1200 W | 700 W | 1400 W | 650 W | 700 W | 700 W | 275 W | 450 W | 600 W | 450 W | 850 W | 450 W | 250 W | 1000 W | 575 W | h20_96gb=1.25×, ascend_950pr=1.50×, gb300=3.50×, b200_sxm=2.50×, mi355x=1.88×, gb200=3.00×, h200_sxm=1.75×, b300_sxm=3.50×, mi308x=1.62×, h800_sxm=1.75×, h100_sxm=1.75×, l20=0.69×, rtx4090=1.12×, rtx_pro_6000=1.50×, ppu_m530=1.12×, ppu_m890l=2.12×, rtx4090_48gb=1.12×, rtx_pro_5000=0.62×, ppu_m890p=2.50×, rtx5090=1.44× |
| SM 架构版本 | 90 | 90 | 0 | 103 | 100 | 0 | 100 | 90 | 103 | 0 | 90 | 90 | 89 | 89 | 100 | 0 | 0 | 89 | 100 | 0 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 64 | 8 | 8 | 64 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 150 GB/s | 900 GB/s | 900 GB/s | 538 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 448 GB/s | 200 GB/s | 450 GB/s | 25 GB/s | 28 GB/s | 48 GB/s | 400 GB/s | 800 GB/s | 28 GB/s | 48 GB/s | 800 GB/s | 48 GB/s | h20_96gb=1.00×, ascend_950pr=0.33×, gb300=2.00×, b200_sxm=2.00×, mi355x=1.19×, gb200=2.00×, h200_sxm=1.00×, b300_sxm=2.00×, mi308x=1.00×, h800_sxm=0.44×, h100_sxm=1.00×, l20=0.06×, rtx4090=0.06×, rtx_pro_6000=0.11×, ppu_m530=0.89×, ppu_m890l=1.78×, rtx4090_48gb=0.06×, rtx_pro_5000=0.11×, ppu_m890p=1.78×, rtx5090=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | h20_96gb=1.00×, ascend_950pr=1.00×, gb300=18.00×, b200_sxm=2.00×, mi355x=1.00×, gb200=18.00×, h200_sxm=1.00×, b300_sxm=2.00×, mi308x=1.00×, h800_sxm=1.00×, h100_sxm=1.00×, l20=1.00×, rtx4090=1.00×, rtx_pro_6000=1.00×, ppu_m530=8.00×, ppu_m890l=16.00×, rtx4090_48gb=1.00×, rtx_pro_5000=1.00×, ppu_m890p=16.00×, rtx5090=1.00× |
| 互联拓扑 | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | pcie | pcie | pcie | icn_switch | icn_switch | pcie | pcie | icn_switch | pcie | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | h20_96gb=1.00×, ascend_950pr=1.00×, gb300=1.00×, b200_sxm=2.00×, mi355x=1.00×, gb200=1.00×, h200_sxm=1.00×, b300_sxm=2.00×, mi308x=1.00×, h800_sxm=1.00×, h100_sxm=1.00×, l20=0.50×, rtx4090=0.50×, rtx_pro_6000=1.00×, ppu_m530=2.00×, ppu_m890l=2.00×, rtx4090_48gb=0.50×, rtx_pro_5000=1.00×, ppu_m890p=2.00×, rtx5090=1.00× |

## 端到端对比

| 指标 | h20 | h20_96gb | ascend_950pr | gb300 | b200_sxm | mi355x | gb200 | h200_sxm | b300_sxm | mi308x | h800_sxm | h100_sxm | l20 | rtx4090 | rtx_pro_6000 | ppu_m530 | ppu_m890l | rtx4090_48gb | rtx_pro_5000 | ppu_m890p | rtx5090 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **2** | **2** | **1** | **23** | **19** | **18** | **23** | **4** | **19** | **3** | **1** | **1** | **1** | **1** | **1** | **4** | **8** | **1** | **1** | **8** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 16 | 16 | 4 | 1472 | 152 | 144 | 1472 | 32 | 152 | 24 | 8 | 8 | 8 | 8 | 8 | 256 | 512 | 8 | 8 | 512 | 8 | — |
| 单 decode step 延时(= TPOT) | 42.501 ms | 42.501 ms | 44.955 ms | 49.832 ms | 49.535 ms | 48.394 ms | 49.832 ms | 47.328 ms | 49.535 ms | 46.388 ms | 29.128 ms | 29.060 ms | 94.836 ms | 82.247 ms | 45.341 ms | 45.325 ms | 49.553 ms | 82.247 ms | 52.561 ms | 49.553 ms | 41.015 ms | h20_96gb=1.00×, ascend_950pr=1.06×, gb300=1.17×, b200_sxm=1.17×, mi355x=1.14×, gb200=1.17×, h200_sxm=1.11×, b300_sxm=1.17×, mi308x=1.09×, h800_sxm=0.69×, h100_sxm=0.68×, l20=2.23×, rtx4090=1.94×, rtx_pro_6000=1.07×, ppu_m530=1.07×, ppu_m890l=1.17×, rtx4090_48gb=1.94×, rtx_pro_5000=1.24×, ppu_m890p=1.17×, rtx5090=0.97×  (越低越好) |
| tokens/s/gpu | 47.057 | 47.057 | 22.245 | 461.551 | 383.568 | 371.944 | 461.551 | 84.516 | 383.568 | 64.672 | 34.331 | 34.412 | 10.545 | 12.158 | 22.055 | 88.251 | 161.442 | 12.158 | 19.025 | 161.442 | 24.381 | h20_96gb=1.00×, ascend_950pr=0.47×, gb300=9.81×, b200_sxm=8.15×, mi355x=7.90×, gb200=9.81×, h200_sxm=1.80×, b300_sxm=8.15×, mi308x=1.37×, h800_sxm=0.73×, h100_sxm=0.73×, l20=0.22×, rtx4090=0.26×, rtx_pro_6000=0.47×, ppu_m530=1.88×, ppu_m890l=3.43×, rtx4090_48gb=0.26×, rtx_pro_5000=0.40×, ppu_m890p=3.43×, rtx5090=0.52×  (越高越好) |
| Σ sol_math(SDK 口径) | 17.845 ms | 17.845 ms | 5.184 ms | 13.046 ms | 12.183 ms | 10.973 ms | 13.086 ms | 7.144 ms | 12.148 ms | 19.327 ms | 3.650 ms | 3.616 ms | 7.687 ms | 6.323 ms | 5.095 ms | 20.822 ms | 26.018 ms | 6.323 ms | 6.796 ms | 24.209 ms | 5.377 ms | h20_96gb=1.00×, ascend_950pr=0.29×, gb300=0.73×, b200_sxm=0.68×, mi355x=0.61×, gb200=0.73×, h200_sxm=0.40×, b300_sxm=0.68×, mi308x=1.08×, h800_sxm=0.20×, h100_sxm=0.20×, l20=0.43×, rtx4090=0.35×, rtx_pro_6000=0.29×, ppu_m530=1.17×, ppu_m890l=1.46×, rtx4090_48gb=0.35×, rtx_pro_5000=0.38×, ppu_m890p=1.36×, rtx5090=0.30×  (越低越好) |
| Σ sol_mem(SDK 口径) | 21.144 ms | 21.144 ms | 27.945 ms | 29.837 ms | 30.580 ms | 29.444 ms | 29.837 ms | 30.806 ms | 30.580 ms | 22.129 ms | 16.747 ms | 16.747 ms | 64.935 ms | 55.659 ms | 27.997 ms | 27.477 ms | 30.092 ms | 55.659 ms | 33.268 ms | 30.092 ms | 24.840 ms | h20_96gb=1.00×, ascend_950pr=1.32×, gb300=1.41×, b200_sxm=1.45×, mi355x=1.39×, gb200=1.41×, h200_sxm=1.46×, b300_sxm=1.45×, mi308x=1.05×, h800_sxm=0.79×, h100_sxm=0.79×, l20=3.07×, rtx4090=2.63×, rtx_pro_6000=1.32×, ppu_m530=1.30×, ppu_m890l=1.42×, rtx4090_48gb=2.63×, rtx_pro_5000=1.57×, ppu_m890p=1.42×, rtx5090=1.17×  (越低越好) |
| MFU | 41.99 % | 41.99 % | 11.53 % | 26.18 % | 24.59 % | 22.67 % | 26.26 % | 15.09 % | 24.52 % | 41.66 % | 12.53 % | 12.44 % | 8.11 % | 7.69 % | 11.24 % | 45.94 % | 52.50 % | 7.69 % | 12.93 % | 48.85 % | 13.11 % | h20_96gb=1.00×, ascend_950pr=0.27×, gb300=0.62×, b200_sxm=0.59×, mi355x=0.54×, gb200=0.63×, h200_sxm=0.36×, b300_sxm=0.58×, mi308x=0.99×, h800_sxm=0.30×, h100_sxm=0.30×, l20=0.19×, rtx4090=0.18×, rtx_pro_6000=0.27×, ppu_m530=1.09×, ppu_m890l=1.25×, rtx4090_48gb=0.18×, rtx_pro_5000=0.31×, ppu_m890p=1.16×, rtx5090=0.31×  (越高越好) |
| MBU | 49.75 % | 49.75 % | 62.16 % | 59.88 % | 61.73 % | 60.84 % | 59.88 % | 65.09 % | 61.73 % | 47.70 % | 57.49 % | 57.63 % | 68.47 % | 67.67 % | 61.75 % | 60.62 % | 60.73 % | 67.67 % | 63.29 % | 60.73 % | 60.56 % | h20_96gb=1.00×, ascend_950pr=1.25×, gb300=1.20×, b200_sxm=1.24×, mi355x=1.22×, gb200=1.20×, h200_sxm=1.31×, b300_sxm=1.24×, mi308x=0.96×, h800_sxm=1.16×, h100_sxm=1.16×, l20=1.38×, rtx4090=1.36×, rtx_pro_6000=1.24×, ppu_m530=1.22×, ppu_m890l=1.22×, rtx4090_48gb=1.36×, rtx_pro_5000=1.27×, ppu_m890p=1.22×, rtx5090=1.22×  (越高越好) |
| 显存合计 / 容量 | 94.5 / 141 GiB (✅) | 94.5 / 96 GiB (✅) | 100.6 / 128 GiB (✅) | 62.4 / 278 GiB (✅) | 93.4 / 180 GiB (✅) | 91.3 / 288 GiB (✅) | 62.4 / 185 GiB (✅) | 98.7 / 141 GiB (✅) | 93.4 / 288 GiB (✅) | 96.6 / 192 GiB (✅) | 92.4 / 80 GiB (❌ OOM) | 92.4 / 80 GiB (❌ OOM) | 92.4 / 48 GiB (❌ OOM) | 92.4 / 24 GiB (❌ OOM) | 55.5 / 96 GiB (✅) | 22.4 / 64 GiB (✅) | 30.8 / 96 GiB (✅) | 92.4 / 48 GiB (❌ OOM) | 55.5 / 72 GiB (✅) | 30.8 / 144 GiB (✅) | 55.5 / 32 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | ascend_950pr | gb300 | b200_sxm | mi355x | gb200 | h200_sxm | b300_sxm | mi308x | h800_sxm | h100_sxm | l20 | rtx4090 | rtx_pro_6000 | ppu_m530 | ppu_m890l | rtx4090_48gb | rtx_pro_5000 | ppu_m890p | rtx5090 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=2  TPOT=42.50ms  tok/s/gpu=47.1 | max_bs=2  TPOT=42.50ms  tok/s/gpu=47.1 | max_bs=1  TPOT=44.95ms  tok/s/gpu=22.2 | max_bs=23  TPOT=49.83ms  tok/s/gpu=461.6 | max_bs=19  TPOT=49.53ms  tok/s/gpu=383.6 | max_bs=18  TPOT=48.39ms  tok/s/gpu=371.9 | max_bs=23  TPOT=49.83ms  tok/s/gpu=461.6 | max_bs=4  TPOT=47.33ms  tok/s/gpu=84.5 | max_bs=19  TPOT=49.53ms  tok/s/gpu=383.6 | max_bs=3  TPOT=46.39ms  tok/s/gpu=64.7 | — | — | — | — | max_bs=1  TPOT=45.34ms  tok/s/gpu=22.1 | max_bs=4  TPOT=45.33ms  tok/s/gpu=88.3 | max_bs=8  TPOT=49.55ms  tok/s/gpu=161.4 | — | — | max_bs=8  TPOT=49.55ms  tok/s/gpu=161.4 | — |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | ascend_950pr | gb300 | b200_sxm | mi355x | gb200 | h200_sxm | b300_sxm | mi308x | h800_sxm | h100_sxm | l20 | rtx4090 | rtx_pro_6000 | ppu_m530 | ppu_m890l | rtx4090_48gb | rtx_pro_5000 | ppu_m890p | rtx5090 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 21.426 ms | 21.426 ms | 26.840 ms | 41.044 ms | 34.557 ms | 32.936 ms | 41.044 ms | 17.055 ms | 34.557 ms | 23.431 ms | 12.820 ms | 12.820 ms | 49.706 ms | 42.605 ms | 26.891 ms | 34.110 ms | 39.340 ms | 42.605 ms | 31.954 ms | 39.340 ms | 23.859 ms | 0.000 ms | 1.00× |
| MoE 计算 | 13.111 ms | 13.111 ms | 9.449 ms | 1.270 ms | 7.572 ms | 7.571 ms | 1.270 ms | 22.398 ms | 7.572 ms | 15.213 ms | 8.023 ms | 8.023 ms | 31.108 ms | 26.664 ms | 9.467 ms | 3.160 ms | 2.544 ms | 26.664 ms | 11.249 ms | 2.544 ms | 8.399 ms | 0.000 ms | 1.00× |
| GEMM | 2.604 ms | 2.604 ms | 3.213 ms | 1.623 ms | 1.622 ms | 1.622 ms | 1.623 ms | 2.403 ms | 1.622 ms | 2.291 ms | 2.912 ms | 2.912 ms | 7.782 ms | 6.845 ms | 3.217 ms | 2.551 ms | 2.161 ms | 6.845 ms | 3.593 ms | 2.161 ms | 2.992 ms | 0.000 ms | 1.00× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.990 ms | 4.990 ms | 5.080 ms | 5.511 ms | 5.401 ms | 5.884 ms | 5.511 ms | 5.099 ms | 5.401 ms | 5.081 ms | 5.003 ms | 4.935 ms | 5.868 ms | 5.762 ms | 5.394 ms | 5.127 ms | 5.127 ms | 5.762 ms | 5.394 ms | 5.127 ms | 5.394 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 0.372 ms | 0.372 ms | 0.372 ms | 0.384 ms | 0.382 ms | 0.381 ms | 0.384 ms | 0.373 ms | 0.382 ms | 0.372 ms | 0.371 ms | 0.371 ms | 0.375 ms | 0.374 ms | 0.372 ms | 0.378 ms | 0.382 ms | 0.374 ms | 0.373 ms | 0.382 ms | 0.372 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **47.1**,`h20_96gb` = **47.1**,后者高 **1.00×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `h20_96gb` ms(占比) |
|---|---|---|
| Attention | 21.426  (50.4%) | 21.426  (50.4%) |
| MoE 计算 | 13.111  (30.8%) | 13.111  (30.8%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.990  (11.7%) | 4.990  (11.7%) |
| GEMM | 2.604  (6.1%) | 2.604  (6.1%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **21.43 ms**,占 50%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 21.43 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **13.11 ms**,占 31%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`h20_96gb` = 4.100e+12(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 13.11 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **4.99 ms**,占 12%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 4.99 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**2**
- **全局 batch**(DP=1 × per-DP):**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 42.501 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.53 |
| **tokens/s/gpu(单卡吞吐)** | **47.1** |
| tokens/s(整集群 / 单 decode worker) | 376.5 |
| seq/s(请求速率) | 1.892 |
| seq/s/gpu | 0.2360 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 4.20 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.51** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=2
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
| 单 decode step 延时(= TPOT) | **42.501 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 42.501 ms |
| TPOT(decode 平均每 token) | 42.501 ms |
| tokens/s/gpu | 47.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 17.845 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 21.144 ms |
| MFU(Σ sol_math / 每步实测) | 41.99% |
| MBU(Σ sol_mem / 每步实测)  | 49.75% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 4.20 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.51** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 21.426 | 50.4% | 8 |
| MoE 计算 | 13.111 | 30.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.990 | 11.7% | 8 |
| GEMM | 2.604 | 6.1% | 32 |
| Elementwise / Norm | 0.372 | 0.9% | 24 |
| **合计** | **42.501** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00232428` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0092168` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00199307` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**2**
- **全局 batch**(DP=1 × per-DP):**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 42.501 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.53 |
| **tokens/s/gpu(单卡吞吐)** | **47.1** |
| tokens/s(整集群 / 单 decode worker) | 376.5 |
| seq/s(请求速率) | 1.892 |
| seq/s/gpu | 0.2360 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 4.20 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.51** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=2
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
| 单 decode step 延时(= TPOT) | **42.501 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 42.501 ms |
| TPOT(decode 平均每 token) | 42.501 ms |
| tokens/s/gpu | 47.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 17.845 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 21.144 ms |
| MFU(Σ sol_math / 每步实测) | 41.99% |
| MBU(Σ sol_mem / 每步实测)  | 49.75% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 4.20 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.51** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 21.426 | 50.4% | 8 |
| MoE 计算 | 13.111 | 30.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.990 | 11.7% | 8 |
| GEMM | 2.604 | 6.1% | 32 |
| Elementwise / Norm | 0.372 | 0.9% | 24 |
| **合计** | **42.501** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00232428` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0092168` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00199307` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 44.955 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.25 |
| **tokens/s/gpu(单卡吞吐)** | **22.2** |
| tokens/s(整集群 / 单 decode worker) | 89.0 |
| seq/s(请求速率) | 0.447 |
| seq/s/gpu | 0.1120 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 94.17 |
| KV cache         | 2.10 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **100.57** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **44.955 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 44.955 ms |
| TPOT(decode 平均每 token) | 44.955 ms |
| tokens/s/gpu | 22.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.184 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 27.945 ms |
| MFU(Σ sol_math / 每步实测) | 11.53% |
| MBU(Σ sol_mem / 每步实测)  | 62.16% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 94.17 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **100.57** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 26.840 | 59.7% | 8 |
| MoE 计算 | 9.449 | 21.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.080 | 11.3% | 8 |
| GEMM | 3.213 | 7.1% | 32 |
| Elementwise / Norm | 0.372 | 0.8% | 24 |
| **合计** | **44.955** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `4` |
| `domain_size` | `4` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00297556` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0117709` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00255183` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**23**
- **全局 batch**(DP=1 × per-DP):**23**

### 在 max_bs=23 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.832 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.07 |
| **tokens/s/gpu(单卡吞吐)** | **461.6** |
| tokens/s(整集群 / 单 decode worker) | 29539.3 |
| seq/s(请求速率) | 148.439 |
| seq/s/gpu | 2.3190 |

### 在 max_bs=23 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 48.32 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **62.35** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=23 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=23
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
| 单 decode step 延时(= TPOT) | **49.832 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.832 ms |
| TPOT(decode 平均每 token) | 49.832 ms |
| tokens/s/gpu | 461.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 13.046 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.837 ms |
| MFU(Σ sol_math / 每步实测) | 26.18% |
| MBU(Σ sol_mem / 每步实测)  | 59.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 48.32 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **62.35** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 41.044 | 82.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.511 | 11.1% | 8 |
| GEMM | 1.623 | 3.3% | 32 |
| MoE 计算 | 1.270 | 2.5% | 8 |
| Elementwise / Norm | 0.384 | 0.8% | 24 |
| **合计** | **49.832** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0135067` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0514223` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0116052` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**19**
- **全局 batch**(DP=1 × per-DP):**19**

### 在 max_bs=19 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.535 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.19 |
| **tokens/s/gpu(单卡吞吐)** | **383.6** |
| tokens/s(整集群 / 单 decode worker) | 3068.5 |
| seq/s(请求速率) | 15.420 |
| seq/s/gpu | 1.9270 |

### 在 max_bs=19 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 39.92 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **93.35** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=19 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **49.535 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.535 ms |
| TPOT(decode 平均每 token) | 49.535 ms |
| tokens/s/gpu | 383.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12.183 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.580 ms |
| MFU(Σ sol_math / 每步实测) | 24.59% |
| MBU(Σ sol_mem / 每步实测)  | 61.73% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 39.92 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **93.35** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.557 | 69.8% | 8 |
| MoE 计算 | 7.572 | 15.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.401 | 10.9% | 8 |
| GEMM | 1.622 | 3.3% | 32 |
| Elementwise / Norm | 0.382 | 0.8% | 24 |
| **合计** | **49.535** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0111906` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0429595` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00961113` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**18**
- **全局 batch**(DP=1 × per-DP):**18**

### 在 max_bs=18 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.394 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.66 |
| **tokens/s/gpu(单卡吞吐)** | **371.9** |
| tokens/s(整集群 / 单 decode worker) | 2975.6 |
| seq/s(请求速率) | 14.953 |
| seq/s/gpu | 1.8690 |

### 在 max_bs=18 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 37.81 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **91.25** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=18 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=18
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
| 单 decode step 延时(= TPOT) | **48.394 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.395 ms |
| TPOT(decode 平均每 token) | 48.394 ms |
| tokens/s/gpu | 371.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 10.973 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.444 ms |
| MFU(Σ sol_math / 每步实测) | 22.67% |
| MBU(Σ sol_mem / 每步实测)  | 60.84% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 37.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **91.25** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 32.936 | 68.1% | 8 |
| MoE 计算 | 7.571 | 15.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.884 | 12.2% | 8 |
| GEMM | 1.622 | 3.4% | 32 |
| Elementwise / Norm | 0.381 | 0.8% | 24 |
| **合计** | **48.395** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0106094` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0408138` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00911104` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**23**
- **全局 batch**(DP=1 × per-DP):**23**

### 在 max_bs=23 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.832 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.07 |
| **tokens/s/gpu(单卡吞吐)** | **461.6** |
| tokens/s(整集群 / 单 decode worker) | 29539.3 |
| seq/s(请求速率) | 148.439 |
| seq/s/gpu | 2.3190 |

### 在 max_bs=23 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 48.32 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **62.35** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=23 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=23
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
| 单 decode step 延时(= TPOT) | **49.832 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.832 ms |
| TPOT(decode 平均每 token) | 49.832 ms |
| tokens/s/gpu | 461.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 13.086 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.837 ms |
| MFU(Σ sol_math / 每步实测) | 26.26% |
| MBU(Σ sol_mem / 每步实测)  | 59.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 48.32 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **62.35** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 41.044 | 82.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.511 | 11.1% | 8 |
| GEMM | 1.623 | 3.3% | 32 |
| MoE 计算 | 1.270 | 2.5% | 8 |
| Elementwise / Norm | 0.384 | 0.8% | 24 |
| **合计** | **49.832** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0135067` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0514223` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0116052` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**4**
- **全局 batch**(DP=1 × per-DP):**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.328 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.13 |
| **tokens/s/gpu(单卡吞吐)** | **84.5** |
| tokens/s(整集群 / 单 decode worker) | 676.1 |
| seq/s(请求速率) | 3.398 |
| seq/s/gpu | 0.4250 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 8.40 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **98.71** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=4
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
| 单 decode step 延时(= TPOT) | **47.328 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.328 ms |
| TPOT(decode 平均每 token) | 47.328 ms |
| tokens/s/gpu | 84.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.144 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.806 ms |
| MFU(Σ sol_math / 每步实测) | 15.09% |
| MBU(Σ sol_mem / 每步实测)  | 65.09% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 8.40 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **98.71** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 22.398 | 47.3% | 8 |
| Attention | 17.055 | 36.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.099 | 10.8% | 8 |
| GEMM | 2.403 | 5.1% | 32 |
| Elementwise / Norm | 0.373 | 0.8% | 24 |
| **合计** | **47.328** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0039625` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0156179` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00339883` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**19**
- **全局 batch**(DP=1 × per-DP):**19**

### 在 max_bs=19 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.535 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.19 |
| **tokens/s/gpu(单卡吞吐)** | **383.6** |
| tokens/s(整集群 / 单 decode worker) | 3068.5 |
| seq/s(请求速率) | 15.420 |
| seq/s/gpu | 1.9270 |

### 在 max_bs=19 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 39.92 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **93.35** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=19 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=19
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
| 单 decode step 延时(= TPOT) | **49.535 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.535 ms |
| TPOT(decode 平均每 token) | 49.535 ms |
| tokens/s/gpu | 383.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12.148 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.580 ms |
| MFU(Σ sol_math / 每步实测) | 24.52% |
| MBU(Σ sol_mem / 每步实测)  | 61.73% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 39.92 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **93.35** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.557 | 69.8% | 8 |
| MoE 计算 | 7.572 | 15.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.401 | 10.9% | 8 |
| GEMM | 1.622 | 3.3% | 32 |
| Elementwise / Norm | 0.382 | 0.8% | 24 |
| **合计** | **49.535** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0111906` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0429595` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00961113` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**3**
- **全局 batch**(DP=1 × per-DP):**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 46.388 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.56 |
| **tokens/s/gpu(单卡吞吐)** | **64.7** |
| tokens/s(整集群 / 单 decode worker) | 517.4 |
| seq/s(请求速率) | 2.600 |
| seq/s/gpu | 0.3250 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 6.30 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **96.61** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=3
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
| 单 decode step 延时(= TPOT) | **46.388 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 46.388 ms |
| TPOT(decode 平均每 token) | 46.388 ms |
| tokens/s/gpu | 64.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 19.327 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.129 ms |
| MFU(Σ sol_math / 每步实测) | 41.66% |
| MBU(Σ sol_mem / 每步实测)  | 47.70% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 6.30 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **96.61** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.431 | 50.5% | 8 |
| MoE 计算 | 15.213 | 32.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.081 | 11.0% | 8 |
| GEMM | 2.291 | 4.9% | 32 |
| Elementwise / Norm | 0.372 | 0.8% | 24 |
| **合计** | **46.388** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00269579` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0106752` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00231179` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **29.128 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 29.129 ms |
| TPOT(decode 平均每 token) | 29.128 ms |
| tokens/s/gpu | 34.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.650 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16.747 ms |
| MFU(Σ sol_math / 每步实测) | 12.53% |
| MBU(Σ sol_mem / 每步实测)  | 57.49% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **92.41** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 12.820 | 44.0% | 7 |
| MoE 计算 | 8.023 | 27.5% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.003 | 17.2% | 7 |
| GEMM | 2.912 | 10.0% | 28 |
| Elementwise / Norm | 0.371 | 1.3% | 21 |
| **合计** | **29.129** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00142393` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00566546` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **29.060 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 29.061 ms |
| TPOT(decode 平均每 token) | 29.060 ms |
| tokens/s/gpu | 34.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.616 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16.747 ms |
| MFU(Σ sol_math / 每步实测) | 12.44% |
| MBU(Σ sol_mem / 每步实测)  | 57.63% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **92.41** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 12.820 | 44.1% | 7 |
| MoE 计算 | 8.023 | 27.6% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.935 | 17.0% | 7 |
| GEMM | 2.912 | 10.0% | 28 |
| Elementwise / Norm | 0.371 | 1.3% | 21 |
| **合计** | **29.061** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00142393` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00566546` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **94.836 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 94.839 ms |
| TPOT(decode 平均每 token) | 94.836 ms |
| tokens/s/gpu | 10.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.687 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 64.935 ms |
| MFU(Σ sol_math / 每步实测) | 8.11% |
| MBU(Σ sol_mem / 每步实测)  | 68.47% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **92.41** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 49.706 | 52.4% | 7 |
| MoE 计算 | 31.108 | 32.8% | 7 |
| GEMM | 7.782 | 8.2% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.868 | 6.2% | 7 |
| Elementwise / Norm | 0.375 | 0.4% | 21 |
| **合计** | **94.839** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00549289` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0215281` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **82.247 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 82.250 ms |
| TPOT(decode 平均每 token) | 82.247 ms |
| tokens/s/gpu | 12.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.323 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 55.659 ms |
| MFU(Σ sol_math / 每步实测) | 7.69% |
| MBU(Σ sol_mem / 每步实测)  | 67.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **92.41** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 42.605 | 51.8% | 7 |
| MoE 计算 | 26.664 | 32.4% | 7 |
| GEMM | 6.845 | 8.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.762 | 7.0% | 7 |
| Elementwise / Norm | 0.374 | 0.5% | 21 |
| **合计** | **82.250** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 45.341 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.05 |
| **tokens/s/gpu(单卡吞吐)** | **22.1** |
| tokens/s(整集群 / 单 decode worker) | 176.4 |
| seq/s(请求速率) | 0.887 |
| seq/s/gpu | 0.1110 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 2.10 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **55.54** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **45.341 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 45.341 ms |
| TPOT(decode 平均每 token) | 45.341 ms |
| tokens/s/gpu | 22.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.095 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 27.997 ms |
| MFU(Σ sol_math / 每步实测) | 11.24% |
| MBU(Σ sol_mem / 每步实测)  | 61.75% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **55.54** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 26.891 | 59.3% | 8 |
| MoE 计算 | 9.467 | 20.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.394 | 11.9% | 8 |
| GEMM | 3.217 | 7.1% | 32 |
| Elementwise / Norm | 0.372 | 0.8% | 24 |
| **合计** | **45.341** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00298113` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0117927` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00255661` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**4**
- **全局 batch**(DP=1 × per-DP):**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 45.325 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.06 |
| **tokens/s/gpu(单卡吞吐)** | **88.3** |
| tokens/s(整集群 / 单 decode worker) | 5648.1 |
| seq/s(请求速率) | 28.382 |
| seq/s/gpu | 0.4430 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 8.40 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **22.43** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=4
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
| 单 decode step 延时(= TPOT) | **45.325 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 45.325 ms |
| TPOT(decode 平均每 token) | 45.325 ms |
| tokens/s/gpu | 88.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 20.822 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 27.477 ms |
| MFU(Σ sol_math / 每步实测) | 45.94% |
| MBU(Σ sol_mem / 每步实测)  | 60.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 8.40 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **22.43** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.110 | 75.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.127 | 11.3% | 8 |
| MoE 计算 | 3.160 | 7.0% | 8 |
| GEMM | 2.551 | 5.6% | 32 |
| Elementwise / Norm | 0.378 | 0.8% | 24 |
| **合计** | **45.325** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00788594` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0306377` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00676891` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**8**
- **全局 batch**(DP=1 × per-DP):**8**

### 在 max_bs=8 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.553 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.18 |
| **tokens/s/gpu(单卡吞吐)** | **161.4** |
| tokens/s(整集群 / 单 decode worker) | 10332.3 |
| seq/s(请求速率) | 51.921 |
| seq/s/gpu | 0.8110 |

### 在 max_bs=8 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 16.81 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **30.84** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=8 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=8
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
| 单 decode step 延时(= TPOT) | **49.553 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.554 ms |
| TPOT(decode 平均每 token) | 49.553 ms |
| tokens/s/gpu | 161.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 26.018 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.092 ms |
| MFU(Σ sol_math / 每步实测) | 52.50% |
| MBU(Σ sol_mem / 每步实测)  | 60.73% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 16.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **30.84** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 39.340 | 79.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.127 | 10.3% | 8 |
| MoE 计算 | 2.544 | 5.1% | 8 |
| GEMM | 2.161 | 4.4% | 32 |
| Elementwise / Norm | 0.382 | 0.8% | 24 |
| **合计** | **49.554** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0110881` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0425818` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00952292` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **82.247 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 82.250 ms |
| TPOT(decode 平均每 token) | 82.247 ms |
| tokens/s/gpu | 12.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.323 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 55.659 ms |
| MFU(Σ sol_math / 每步实测) | 7.69% |
| MBU(Σ sol_mem / 每步实测)  | 67.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **92.41** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 42.605 | 51.8% | 7 |
| MoE 计算 | 26.664 | 32.4% | 7 |
| GEMM | 6.845 | 8.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.762 | 7.0% | 7 |
| Elementwise / Norm | 0.374 | 0.5% | 21 |
| **合计** | **82.250** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **52.561 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 52.563 ms |
| TPOT(decode 平均每 token) | 52.561 ms |
| tokens/s/gpu | 19.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.796 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.268 ms |
| MFU(Σ sol_math / 每步实测) | 12.93% |
| MBU(Σ sol_mem / 每步实测)  | 63.29% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **55.54** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 31.954 | 60.8% | 7 |
| MoE 计算 | 11.249 | 21.4% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.394 | 10.3% | 7 |
| GEMM | 3.593 | 6.8% | 28 |
| Elementwise / Norm | 0.373 | 0.7% | 21 |
| **合计** | **52.563** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00353982` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0139738` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00303605` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**8**
- **全局 batch**(DP=1 × per-DP):**8**

### 在 max_bs=8 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.553 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.18 |
| **tokens/s/gpu(单卡吞吐)** | **161.4** |
| tokens/s(整集群 / 单 decode worker) | 10332.3 |
| seq/s(请求速率) | 51.921 |
| seq/s/gpu | 0.8110 |

### 在 max_bs=8 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 16.81 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **30.84** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=8 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=8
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
| 单 decode step 延时(= TPOT) | **49.553 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.554 ms |
| TPOT(decode 平均每 token) | 49.553 ms |
| tokens/s/gpu | 161.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 24.209 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.092 ms |
| MFU(Σ sol_math / 每步实测) | 48.85% |
| MBU(Σ sol_mem / 每步实测)  | 60.73% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 16.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **30.84** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 39.340 | 79.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.127 | 10.3% | 8 |
| MoE 计算 | 2.544 | 5.1% | 8 |
| GEMM | 2.161 | 4.4% | 32 |
| Elementwise / Norm | 0.382 | 0.8% | 24 |
| **合计** | **49.554** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0110881` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0425818` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00952292` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V3`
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
| 单 decode step 延时(= TPOT) | **41.015 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 41.016 ms |
| TPOT(decode 平均每 token) | 41.015 ms |
| tokens/s/gpu | 24.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.377 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.840 ms |
| MFU(Σ sol_math / 每步实测) | 13.11% |
| MBU(Σ sol_mem / 每步实测)  | 60.56% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **55.54** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.859 | 58.2% | 7 |
| MoE 计算 | 8.399 | 20.5% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.394 | 13.2% | 7 |
| GEMM | 2.992 | 7.3% | 28 |
| Elementwise / Norm | 0.372 | 0.9% | 21 |
| **合计** | **41.016** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/generation_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00264603` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0104801` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0022691` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

